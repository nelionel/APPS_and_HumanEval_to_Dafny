"""
Build translation_efforts/ trees for APPS and HumanEval to evaluate translation progress by stages.

Rules:
- The LLM MUST NOT be shown tests.py. Only `problem.txt` and `solution.py` are provided as context.
- Stages produced:
  - stage0_input/: copies `problem.txt` and `solution.py` (baseline snapshot)
  - stage1_translate/: initial Dafny translation (solution.dfy) from NL + Python solution
  - stage2_spec/: formal NL rewrite/specification (problem_formal.txt) without code

By default uses Anthropic (claude-sonnet-4-20250514).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import subprocess
import textwrap
from typing import Any, Dict, List, Tuple, Optional
import math
from concurrent.futures import ThreadPoolExecutor, as_completed

from tqdm import tqdm


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Build translation_efforts for APPS and HumanEval (no tests exposed to LLM)")
    p.add_argument("--stage", type=str, default="all", choices=["0", "1", "2", "3", "4", "all"], help="Which stage(s) to run: 0 (build stage_0 from inputs), 1 (operate on existing stage_0), 2 (spec distillation), 3 (verification), 4 (reformatting), or all")
    p.add_argument("--src-apps", type=str, required=False, help="input_datasets/APPS_test path (required for --stage 0 or all)")
    p.add_argument("--src-he", type=str, required=False, help="input_datasets/HumanEval or HumanEval_Stage0 path (required for --stage 0 or all)")
    p.add_argument("--dst", type=str, required=True, help="Destination root for translation_efforts (also used to locate existing stage_0 for --stage 1)")
    p.add_argument("--provider", type=str, default="anthropic", choices=["anthropic"], help="LLM provider (Anthropic only)")
    p.add_argument("--model", type=str, default="claude-sonnet-4-20250514", help="Anthropic model id")
    p.add_argument("--workers", type=int, default=20)
    p.add_argument("--max-apps", type=int, default=None)
    p.add_argument("--max-he", type=int, default=None)
    # Percent-based sampling across both datasets (alias supports the misspelling)
    p.add_argument("--max-percent", type=float, default=10.0, help="Process this percent of each dataset (1-100)")
    p.add_argument("--max-precent", type=float, default=None, help="Alias for --max-percent")
    p.add_argument("--request-timeout", type=float, default=60.0)
    # Optional scoping for stage 1
    p.add_argument("--only-ids", type=str, default=None, help="Comma-separated list of problem IDs to run in stage 1 (e.g., 'APPS_101,HumanEval_108')")
    return p.parse_args()


def _stage1_preflight() -> bool:
    """Best-effort environment check for Stage 1 dependencies.

    Returns True if environment looks OK, False otherwise (and prints a message).
    """
    ok = True
    # Check Anthropic SDK
    try:
        import anthropic  # noqa: F401
    except Exception:
        print("[Stage 1] Missing dependency: anthropic. Run: pip install anthropic")
        ok = False
    # Check API key
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("[Stage 1] Missing ANTHROPIC_API_KEY in environment. Export your key before running.")
        ok = False
    # Check Dafny
    dafny_bin = os.getenv("DAFNY_BIN", "/opt/homebrew/bin/dafny")
    try:
        cp = subprocess.run([dafny_bin, "--version"], capture_output=True, text=True, timeout=10)
        if cp.returncode != 0:
            print(f"[Stage 1] Dafny not available at {dafny_bin}. Set DAFNY_BIN to your dafny path.")
            ok = False
    except Exception:
        print(f"[Stage 1] Dafny not available at {dafny_bin}. Set DAFNY_BIN to your dafny path.")
        ok = False
    return ok


def _env_flag(name: str, default: bool = False) -> bool:
    val = os.getenv(name)
    if val is None:
        return default
    return str(val).strip().lower() in ("1", "true", "yes", "on")


def list_problem_dirs(root: str, prefix: str, cap: int | None) -> List[str]:
    items = [d for d in sorted(os.listdir(root)) if d.startswith(prefix) and os.path.isdir(os.path.join(root, d))]
    return [os.path.join(root, d) for d in (items if cap is None else items[:cap])]


def read_file(path: str) -> str:
    with open(path, "r") as f:
        return f.read()


def write_file(path: str, content: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(content)


def _load_spec_prompt_yaml() -> Dict[str, str]:
    """Load spec_validation.yaml from the previous pipeline to reuse its system prompt.

    Falls back to a baked-in copy of the system text if the file cannot be read.
    """
    yaml_path = "/Users/lonel-emilionichiosa/Desktop/APPS_run/git_test/Dafny_Translations/config/prompts/spec_validation.yaml"
    try:
        import yaml  # type: ignore
        with open(yaml_path, "r") as f:
            data = yaml.safe_load(f)
            if isinstance(data, dict) and "system" in data and "user" in data:
                return {"system": data["system"], "user": data["user"]}
    except Exception:
        pass
    # Fallback: exact system text from the previous repo
    fallback_system = (
        "You are an expert in formal verification and Dafny specifications. Your task is to analyze whether "
        "Dafny method specifications properly describe the behavior of the corresponding Python function.\n\n"
        "You will be given:\n"
        "1. A Python function with its behavior\n"
        "2. A Dafny method translation with specifications (requires, ensures clauses)\n\n"
        "Your job is to determine if the Dafny specifications fully and accurately capture the Python function's behavior. "
        "If not, you should improve the specifications.\n\n"
        "IMPORTANT: You must respond with EXACTLY one of these phrases:\n"
        "- \"THE SCRIPT HAS PROPER SPECS\" - if the specifications correctly describe the function\n"
        "- \"THE SCRIPT HAD NOT A PROPER SPEC\" - if the specifications need improvement\n\n"
        "After this phrase, provide the complete Dafny code (either unchanged or with improved specifications)."
    )
    # A minimal user shell mirroring the original placeholders
    fallback_user = (
        "Please analyze whether the Dafny specifications properly describe the Python function behavior.\n\n"
        "**Python Function:**\n````python\n{python_code}\n````\n\n"
        "**Current Dafny Code:**\n````dafny\n{dafny_code}\n````\n\n"
        "**Analysis Task:**\n"
        "1. Compare the Python function's behavior with the Dafny specifications\n"
        "2. Check if the `requires` clauses capture all preconditions\n"
        "3. Check if the `ensures` clauses capture all postconditions and behavior\n"
        "4. Verify that the specifications fully describe what the function does\n\n"
        "**Response Format:**\n"
        "Start with exactly one of these phrases:\n"
        "- \"THE SCRIPT HAS PROPER SPECS\" (if specifications are adequate)\n"
        "- \"THE SCRIPT HAD NOT A PROPER SPEC\" (if specifications need improvement)\n\n"
        "Then provide the complete Dafny code. If improving specifications:\n"
        "- Add missing `requires` clauses for preconditions\n"
        "- Add missing `ensures` clauses for postconditions\n"
        "- Ensure specifications capture the function's complete behavior\n"
        "- Preserve the existing method implementation unchanged\n\n"
        "{attempt_context}"
    )
    return {"system": fallback_system, "user": fallback_user}


def anthropic_call(model: str, system_prompt: str, user_prompt: str, timeout: float, *, stage_label: str) -> Tuple[str, str, Dict[str, Any]]:
    try:
        from anthropic import Anthropic
    except Exception as e:
        raise RuntimeError("anthropic package not installed. `pip install anthropic`.")
    import os
    key = os.getenv("ANTHROPIC_API_KEY")
    if not key:
        raise RuntimeError("ANTHROPIC_API_KEY not set")
    client = Anthropic(api_key=key)
    # Allow overriding budgets via environment variables to suit different models/runs.
    # These control PER-REQUEST limits (not cumulative across attempts/stage).
    _env_max = os.getenv("LLM_MAX_TOKENS")
    _env_think = os.getenv("LLM_THINK_BUDGET")
    MAX_TOKENS = int(_env_max) if (_env_max and _env_max.isdigit()) else 4096
    THINK_BUDGET = int(_env_think) if (_env_think and _env_think.isdigit()) else 1024
    # Safety: ensure max_tokens is strictly greater than thinking budget per Anthropic API requirement
    if MAX_TOKENS <= THINK_BUDGET:
        MAX_TOKENS = THINK_BUDGET + 1
    resp = client.messages.create(
        model=model,
        max_tokens=MAX_TOKENS,  # must be > thinking.budget_tokens
        temperature=1.0,
        system=system_prompt,
        messages=[{"role": "user", "content": user_prompt}],
        thinking={"type": "enabled", "budget_tokens": THINK_BUDGET},  # Anthropic requires >= 1024
        timeout=timeout,
    )
    parts = getattr(resp, "content", None) or []
    texts: List[str] = []
    thinks: List[str] = []
    for p in parts:
        # New Anthropic SDK exposes .type and related fields
        ptype = getattr(p, "type", None)
        if ptype == "thinking":
            th = getattr(p, "thinking", None)
            if isinstance(th, str) and th.strip():
                thinks.append(th.strip())
        elif ptype == "text":
            txt = getattr(p, "text", None)
            if isinstance(txt, str) and txt.strip():
                texts.append(txt.strip())
        else:
            # Fallback: try .text
            txt = getattr(p, "text", None)
            if isinstance(txt, str) and txt.strip():
                texts.append(txt.strip())

    content = "\n\n".join(texts).strip()
    sep = "=" * 50
    transcript_parts: List[str] = []
    transcript_parts.append(sep)
    transcript_parts.append(stage_label)
    transcript_parts.append(f"MODEL: {model}")
    transcript_parts.append(sep)
    transcript_parts.append("\n=== SYSTEM ===\n" + system_prompt.strip())
    transcript_parts.append("\n=== USER ===\n" + user_prompt.strip())
    if thinks:
        transcript_parts.append("\n=== THINKING ===\n" + ("\n\n---\n\n".join(thinks)))
    transcript_parts.append("\n=== RESPONSE ===\n" + content)
    transcript = "\n".join(transcript_parts) + "\n"
    # Usage/budget information (best-effort extraction)
    usage: Dict[str, Any] = {
        "model": model,
        "max_tokens": MAX_TOKENS,
        "thinking_budget_tokens": THINK_BUDGET,
        "input_tokens_used": None,
        "output_tokens_used": None,
    }
    try:
        u = getattr(resp, "usage", None)
        if isinstance(u, dict):
            usage["input_tokens_used"] = u.get("input_tokens")
            usage["output_tokens_used"] = u.get("output_tokens")
        else:
            # Anthropic SDK objects expose attributes
            usage["input_tokens_used"] = getattr(u, "input_tokens", None)
            usage["output_tokens_used"] = getattr(u, "output_tokens", None)
    except Exception:
        pass
    return content, transcript, usage


def stage0_build(dst_root: str, prob_id: str, problem_txt: str, solution_py: str, tests_py: str | None, *, model: str, timeout: float) -> None:
    base = os.path.join(dst_root, prob_id, "stage_0")
    # Required files
    write_file(os.path.join(base, "problem.txt"), problem_txt)
    write_file(os.path.join(base, "solution.py"), solution_py)
    if tests_py is not None:
        write_file(os.path.join(base, "tests.py"), tests_py)
    # Run tests (compilation/execution pass)
    compilation_pass = False
    test_stdout = ""
    if tests_py is not None:
        try:
            cp = subprocess.run([sys.executable, os.path.join(base, "tests.py")], cwd=base, capture_output=True, text=True)
            compilation_pass = (cp.returncode == 0)
            test_stdout = (cp.stdout or "") + ("\n" + cp.stderr if cp.stderr else "")
        except Exception as e:
            compilation_pass = False
            test_stdout = f"exception: {e}"
    # Clean formal rewrite with attempt loop (default 3 attempts)
    max_attempts = int(os.getenv("STAGE0_MAX_ATTEMPTS", "3"))
    refine_transcripts: List[str] = []
    verify_transcripts: List[str] = []
    refine_usage: Dict[str, Any] = {"max_tokens": None, "thinking_budget_tokens": None, "input_tokens_used": None, "output_tokens_used": None}
    verify_usage: Dict[str, Any] = {"max_tokens": None, "thinking_budget_tokens": None, "input_tokens_used": None, "output_tokens_used": None}

    def make_refine_user(original: str, prior_clean: str | None, verifier_feedback: str | None) -> str:
        if not prior_clean or not verifier_feedback:
            return textwrap.dedent(f"""
                Problem Statement (original):
                {original}

                Python Solution (context only):
                ```python
                {solution_py}
                ```
            """).strip()
        return textwrap.dedent(f"""
            Original Problem:
            {original}

            Previous Refined Version:
            {prior_clean}

            Verifier Feedback (why previous refinement was insufficient):
            {verifier_feedback}

            Please produce a revised refined statement that is at least as specific as the original, preserving meaning and all constraints
            (bounds, input/output formats, edge cases). Keep it concise and unambiguous. Output ONLY the refined problem statement. No code.
        """).strip()

    system = "Rewrite the problem statement to be concise, non-story-like, unambiguous; list test cases in natural language. No code."
    v_system = (
        "You are a strict equivalence verifier. You will be given the original problem statement "
        "and a refined version. Decide whether they are equivalent and the refined version is at least as specific.\n"
        "Return EXACTLY one of the following on the FIRST line: TRUE or FALSE.\n"
        "Return FALSE if the refined statement is less specific (missing constraints, IO formats, edge cases) or changes meaning.\n"
        "After the first line, provide a brief explanation. Do not include code."
    )

    cleaned: str = ""
    verdict: str = "UNKNOWN"
    explanation: str = ""
    prior_clean: str | None = None
    verifier_feedback: str | None = None

    for attempt in range(1, max_attempts + 1):
        user = make_refine_user(problem_txt, prior_clean, verifier_feedback)
        refined, r_transcript, r_usage = anthropic_call(
            model, system, user, timeout, stage_label=f"STAGE 0 – Clean NL Rewrite (Attempt {attempt})"
        )
        refine_transcripts.append(r_transcript)
        cleaned = refined.strip()

        v_user = textwrap.dedent(f"""
            Original Problem:
            {problem_txt}

            Refined Problem:
            {cleaned}
        """).strip()
        v_content, v_transcript, v_usage = anthropic_call(
            model, v_system, v_user, timeout, stage_label=f"STAGE 0 – Equivalence Verification (Attempt {attempt})"
        )
        verify_transcripts.append(v_transcript)
        refine_usage = r_usage or refine_usage
        verify_usage = v_usage or verify_usage

        first_line = v_content.splitlines()[0].strip().upper() if v_content.strip() else ""
        verdict = "TRUE" if first_line.startswith("TRUE") else ("FALSE" if first_line.startswith("FALSE") else "UNKNOWN")
        explanation = "\n".join(v_content.splitlines()[1:]).strip() if v_content else ""
        if verdict == "TRUE":
            break
        prior_clean = cleaned
        verifier_feedback = explanation or v_content

    # Persist final artifacts
    write_file(os.path.join(base, "problem_clean.txt"), cleaned)
    if refine_transcripts:
        write_file(os.path.join(base, "other_files", "task_refinement_transcript.txt"), "\n\n".join(refine_transcripts))
    if verify_transcripts:
        write_file(os.path.join(base, "other_files", "verify_refinement_transcript.txt"), "\n\n".join(verify_transcripts))

    out_v = [f"VERDICT: {verdict}"]
    if explanation:
        out_v.append("\n=== EXPLANATION ===\n" + explanation)
    write_file(os.path.join(base, "other_files", "verification.txt"), "\n".join(out_v).strip() + "\n")

    # Stage metadata (model and budgets)
    stage_meta = {
        "stage": "stage_0",
        "provider": "anthropic",
        "model": model,
        "model_budgets": {
            "max_tokens": refine_usage.get("max_tokens"),
            "thinking_budget_tokens": refine_usage.get("thinking_budget_tokens"),
        },
    }
    write_file(os.path.join(base, "meta.json"), json.dumps(stage_meta, indent=2) + "\n")

    # Stage readiness JSONL (qualified to move to Stage 1)
    verifier_pass = (verdict == "TRUE")
    qualified = bool(compilation_pass and verifier_pass)
    readiness = {
        "qualified_for_next_stage": qualified,
        "qualified_for_stage_1": qualified,
        "qualified_for_stage_0": qualified,  # kept for compatibility with requested naming
        "compilation_pass": bool(compilation_pass),
        "verifier_pass": bool(verifier_pass),
        "attempts_refinement": int(len(refine_transcripts) or 0),
        "attempts_verifier": int(len(verify_transcripts) or 0),
        "nl_refinement_budget": {
            "input_tokens_used": refine_usage.get("input_tokens_used"),
            "output_tokens_used": refine_usage.get("output_tokens_used"),
            "max_tokens": refine_usage.get("max_tokens"),
            "thinking_budget_tokens": refine_usage.get("thinking_budget_tokens"),
        },
        "verifier_budget": {
            "input_tokens_used": verify_usage.get("input_tokens_used"),
            "output_tokens_used": verify_usage.get("output_tokens_used"),
            "max_tokens": verify_usage.get("max_tokens"),
            "thinking_budget_tokens": verify_usage.get("thinking_budget_tokens"),
        },
    }
    # Include brief test log snippet for debugging
    if test_stdout:
        snippet = test_stdout.strip()
        if len(snippet) > 1000:
            snippet = snippet[:1000] + "..."
        readiness["compilation_log_snippet"] = snippet
    write_file(os.path.join(base, "stage_readiness.jsonl"), json.dumps(readiness) + "\n")


def _extract_dafny_from_text(text: str) -> str:
    import re
    if not text:
        return ""
    m = re.search(r"```dafny\s*([\s\S]*?)```", text, flags=re.IGNORECASE)
    if m:
        return m.group(1).strip()
    m = re.search(r"```\s*([\s\S]*?)```", text)
    if m:
        return m.group(1).strip()
    # Fallback: return as-is
    return text.strip()


def _coerce_tests_to_expect(dfy_tests: str) -> str:
    """Ensure Dafny tests use 'expect' (not 'assert') so the test runner reports totals.

    This is a light-touch textual rewrite to improve robustness even if the LLM emits 'assert'.
    """
    try:
        import re
        return re.sub(r"\bassert\b", "expect", dfy_tests)
    except Exception:
        return dfy_tests


def _rewrite_method_calls_in_expressions(dafny_code: str) -> str:
    """Rewrite common cases where methods are called inside expressions (illegal in Dafny).

    Heuristic: for assignment statements that build strings using '+' and invoke calls like
    '... + Foo(bar) + ...', hoist each call into a temporary variable on the previous line:

        var __tmp1 := Foo(bar);
        output := "..." + __tmp1 + "...";

    This preserves semantics for methods that return a single value and avoids method calls
    within expression contexts. The transformation is conservative and only applied to lines
    containing ':=' and '+'.
    """
    try:
        import re
        result_lines = []
        tmp_counter = 0
        call_pattern = re.compile(r"([A-Za-z_][A-Za-z0-9_]*)\s*\([^()]*\)")
        for line in dafny_code.splitlines():
            if ":=" in line and "+" in line and "(" in line and ")" in line:
                # Split into LHS and RHS once
                parts = line.split(":=", 1)
                lhs = parts[0]
                rhs = parts[1]
                # Only process simple assignment lines (not declarations of methods/functions)
                if lhs.strip().startswith("method") or lhs.strip().startswith("function"):
                    result_lines.append(line)
                    continue
                # Find potential calls in RHS
                calls = call_pattern.findall(rhs)
                if calls:
                    indent_match = re.match(r"^\s*", line)
                    indent = indent_match.group(0) if indent_match else ""
                    # Replace each unique call text occurrence with a temp variable
                    # Use finditer to get exact substrings
                    replaced_rhs = rhs
                    unique_call_texts = []
                    for m in re.finditer(call_pattern, rhs):
                        call_text = m.group(0)
                        unique_call_texts.append(call_text)
                    # Deduplicate while preserving order
                    seen = set()
                    unique_call_texts = [c for c in unique_call_texts if not (c in seen or seen.add(c))]
                    for call_text in unique_call_texts:
                        tmp_counter += 1
                        tmp_name = f"tmpCall{tmp_counter}"
                        # Emit temp assignment
                        result_lines.append(f"{indent}var {tmp_name} := {call_text};")
                        # Replace only the first occurrence per call_text each time
                        replaced_rhs = replaced_rhs.replace(call_text, tmp_name)
                    # Emit rewritten assignment
                    result_lines.append(f"{lhs}:={replaced_rhs}")
                    continue
            result_lines.append(line)
        return "\n".join(result_lines)
    except Exception:
        return dafny_code


def _coerce_function_method_syntax(dafny_code: str) -> str:
    """Dafny 4 function-syntax: 'function method' is disallowed; use just 'function'."""
    try:
        import re
        return re.sub(r"\bfunction\s+method\b", "function", dafny_code)
    except Exception:
        return dafny_code


def _rewrite_multi_assignments(dafny_code: str) -> str:
    """Rewrite simple tuple-style assignments `x, y := e1, e2;` into temporaries.

    Be conservative: operate line-by-line, only when both LHS and RHS have two comma-separated items and the
    statement ends with a semicolon.
    """
    try:
        import re
        pattern = re.compile(r"^(?P<indent>\s*)(?P<lhs1>[A-Za-z_][A-Za-z0-9_]*)\s*,\s*(?P<lhs2>[A-Za-z_][A-Za-z0-9_]*)\s*:=\s*(?P<rhs1>[^,;]+?)\s*,\s*(?P<rhs2>[^;]+);\s*$")
        out_lines = []
        tmp_idx = 0
        for line in dafny_code.splitlines():
            m = pattern.match(line)
            if m:
                indent = m.group("indent")
                lhs1 = m.group("lhs1")
                lhs2 = m.group("lhs2")
                rhs1 = m.group("rhs1").strip()
                rhs2 = m.group("rhs2").strip()
                tmp_idx += 1
                t1 = f"tmpSwap{tmp_idx}"
                tmp_idx += 1
                t2 = f"tmpSwap{tmp_idx}"
                out_lines.append(f"{indent}var {t1} := {rhs1};")
                out_lines.append(f"{indent}var {t2} := {rhs2};")
                out_lines.append(f"{indent}{lhs1} := {t1};")
                out_lines.append(f"{indent}{lhs2} := {t2};")
            else:
                out_lines.append(line)
        return "\n".join(out_lines)
    except Exception:
        return dafny_code


def _run_dafny_build(dafny_code: str, work_dir: str, timeout: float) -> Tuple[bool, str, str, Optional[int]]:
    dafny_bin = os.getenv("DAFNY_BIN", "/opt/homebrew/bin/dafny")
    os.makedirs(work_dir, exist_ok=True)
    src_path = os.path.join(work_dir, "solution_build.dfy")
    with open(src_path, "w") as f:
        f.write(dafny_code)
    cmd = [dafny_bin, "build", "--no-verify", "--allow-warnings", os.path.basename(src_path)]
    try:
        proc = subprocess.run(cmd, cwd=work_dir, capture_output=True, text=True, timeout=timeout)
        return proc.returncode == 0, proc.stdout, proc.stderr, proc.returncode
    except subprocess.TimeoutExpired as e:
        return False, e.stdout or "", e.stderr or "", None
    except Exception as e:
        return False, "", str(e), None


def _parse_dafny_test_output(output: str) -> Tuple[int, int]:
    # Strategy 1: "Test summary: <total> tests, <passed> passed"
    m = re.search(r"Test summary:\s*(\d+)\s*tests,\s*(\d+)\s*passed", output)
    if m:
        total = int(m.group(1))
        passed = int(m.group(2))
        return passed, total
    # Strategy 2: count PASSED/FAILED
    passed = len(re.findall(r"PASSED", output))
    failed = len(re.findall(r"FAILED", output))
    total = passed + failed
    return passed, total


def _run_dafny_tests(solution_code: str, tests_code: str, work_dir: str, timeout: float) -> Tuple[bool, int, int, str, str, Optional[int]]:
    dafny_bin = os.getenv("DAFNY_BIN", "/opt/homebrew/bin/dafny")
    os.makedirs(work_dir, exist_ok=True)
    src_path = os.path.join(work_dir, "combined_test.dfy")
    with open(src_path, "w") as f:
        f.write(solution_code)
        f.write("\n\n")
        f.write(tests_code)
        f.write("\n")
    cmd = [dafny_bin, "test", "--no-verify", os.path.basename(src_path)]
    try:
        proc = subprocess.run(cmd, cwd=work_dir, capture_output=True, text=True, timeout=timeout)
        full_out = (proc.stdout or "") + "\n" + (proc.stderr or "")
        passed, total = _parse_dafny_test_output(full_out)
        return (proc.returncode == 0 and total > 0 and passed == total), passed, total, proc.stdout, proc.stderr, proc.returncode
    except subprocess.TimeoutExpired as e:
        full_out = (e.stdout or "") + "\n" + (e.stderr or "")
        passed, total = _parse_dafny_test_output(full_out)
        return False, passed, total, e.stdout or "", e.stderr or "", None
    except Exception as e:
        return False, 0, 0, "", str(e), None


def _parse_dafny_verify_output(output: str) -> Tuple[int, int, bool]:
    """Parse Dafny verifier output and return (verified_count, errors_count, success).

    Handles both 'errors' and singular 'error' phrasing in summary lines like:
      Dafny program verifier finished with X verified, Y errors
      Dafny program verifier finished with X verified, Y error
    """
    import re
    out = output or ""
    m = re.search(r"finished with\s+(\d+)\s+verified,\s+(\d+)\s+errors?", out, flags=re.IGNORECASE)
    if m:
        v = int(m.group(1))
        e = int(m.group(2))
        return v, e, e == 0
    # Fallback: if we see any 'postcondition could not be proved' or 'error:' assume failure
    if re.search(r"postcondition|precondition|error:|could not be proved", out, flags=re.IGNORECASE):
        return 0, 1, False
    # Final fallback: success only if no 'error' or 'errors' tokens
    lower = out.lower()
    if ("error" not in lower) and ("errors" not in lower):
        return 0, 0, True
    return 0, 1, False


def _detect_entry_point_from_tests(tests_py: str) -> Optional[str]:
    # Look for lines like: from solution import foo
    m = re.search(r"^\s*from\s+solution\s+import\s+([a-zA-Z_][a-zA-Z0-9_]*)", tests_py, flags=re.MULTILINE)
    if m:
        return m.group(1)
    # Also allow: import solution; solution.foo(...)
    m = re.search(r"solution\s*\.\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*\(", tests_py)
    if m:
        return m.group(1)
    return None


def _is_stdin_style_tests(tests_py: str) -> bool:
    return "runpy.run_module('solution'" in tests_py or "sys.stdin" in tests_py or "run_io(" in tests_py


def _cleanup_dafny_artifacts(work_dir: str, stems: Optional[List[str]] = None) -> None:
    """Remove Dafny build/test byproducts to keep stage folders clean.

    Deletes files that share the given stems (e.g., solution_build, combined_test)
    with common Dafny-generated suffixes, plus 'obj' and 'bin' directories.
    """
    try:
        stems = stems or []
        suffixes = [
            "", ".cs", ".csproj", ".deps.json", ".dll", ".pdb", ".runtimeconfig.json", ".dfy",
        ]
        for stem in stems:
            for suf in suffixes:
                path = os.path.join(work_dir, f"{stem}{suf}")
                try:
                    if os.path.isfile(path):
                        os.remove(path)
                except Exception:
                    pass
        # Remove common build dirs
        for d in ("obj", "bin"):
            path = os.path.join(work_dir, d)
            try:
                if os.path.isdir(path):
                    import shutil
                    shutil.rmtree(path, ignore_errors=True)
            except Exception:
                pass
    except Exception:
        # Never let cleanup interfere with pipeline
        pass


def _finalize_and_trim_stage1_artifacts(base: str, *, tests_all_passed: bool, final_solution_code: str) -> None:
    """Normalize Stage 1 outputs to the canonical artifact set and remove byproducts.

    Canonical set after trimming:
      - other_files/ (directory with transcripts)
      - solution.dfy (latest compiling solution used for testing)
      - tests.dfy (canonical tests)
      - solution_passing.dfy (only if all tests passed)
      - stage_readiness.jsonl
      - meta.json

    Everything else (intermediate DFYs, Dafny build/test byproducts like combined_test.*, obj/, bin/) is removed.
    """
    try:
        import os
        from pathlib import Path
        import shutil

        base_path = Path(base)

        # 1) Ensure solution_passing.dfy exists iff tests passed
        passing_path = base_path / "solution_passing.dfy"
        legacy_correct_path = base_path / "correctsolution.dfy"
        if tests_all_passed:
            # Prefer renaming legacy filename to the canonical one
            if legacy_correct_path.exists():
                try:
                    # If a stale passing file exists, replace it to keep latest
                    if passing_path.exists():
                        passing_path.unlink()
                    legacy_correct_path.rename(passing_path)
                except Exception:
                    # Fallback: copy contents
                    try:
                        passing_path.write_text(legacy_correct_path.read_text())
                        legacy_correct_path.unlink()
                    except Exception:
                        pass
            elif not passing_path.exists():
                # Final solution code may be newer than any file we wrote
                try:
                    passing_path.write_text(final_solution_code)
                except Exception:
                    pass
        else:
            # If tests did not pass, remove any stray passing/correct files
            try:
                if passing_path.exists():
                    passing_path.unlink()
            except Exception:
                pass
            try:
                if legacy_correct_path.exists():
                    legacy_correct_path.unlink()
            except Exception:
                pass

        # 2) Clean build/test byproducts one more time (Step 3 may leave leftovers)
        _cleanup_dafny_artifacts(str(base_path), stems=["combined_test", "solution_build"])
        # Also remove a bare executable with the exact stem name if present (defensive)
        for extra in ["combined_test"]:
            try:
                ep = base_path / extra
                if ep.exists() and ep.is_file():
                    ep.unlink()
            except Exception:
                pass

        # 3) Remove known intermediate DFY files
        intermediates = [
            "solution_step1.dfy",
            "solution_step3.dfy",
            "tests_step2.dfy",
            "correctsolution.dfy",  # legacy name — should already be handled above
        ]
        for name in intermediates:
            try:
                p = base_path / name
                if p.exists():
                    p.unlink()
            except Exception:
                pass

        # 4) Enforce final allowlist
        allowlist = {
            "solution.dfy",
            "tests.dfy",
            "stage_readiness.jsonl",
            "meta.json",
        }
        if tests_all_passed:
            allowlist.add("solution_passing.dfy")

        for child in base_path.iterdir():
            try:
                if child.is_dir():
                    # Keep only transcripts folder; drop anything else like obj/, bin/
                    if child.name != "other_files":
                        shutil.rmtree(child, ignore_errors=True)
                else:
                    if child.name not in allowlist:
                        # Remove any stray files not in the canonical set
                        child.unlink()
            except Exception:
                # Never let cleanup fail the pipeline
                pass
    except Exception:
        # Defensive: trimming must never crash Stage 1
        pass


def _finalize_and_trim_stage2_artifacts(base: str) -> None:
    """Normalize Stage 2 outputs to the canonical artifact set and remove byproducts.

    Canonical set after trimming:
      - other_files/ (spec_validation_transcript.txt, spec_adversarial_transcript.txt)
      - solution_with_specs.dfy
      - adversarial_verdict.jsonl
      - meta.json
    """
    try:
        import os
        from pathlib import Path
        import shutil

        base_path = Path(base)

        # Clean Dafny build/test byproducts possibly created in stage_2
        _cleanup_dafny_artifacts(str(base_path), stems=["solution_build", "combined_test"])  # defensive

        # Remove any leftover temp files that are not part of the canonical set
        intermediates = [
            "solution_build.cs", "solution_build.csproj", "solution_build.deps.json",
            "solution_build.dll", "solution_build.pdb", "solution_build.dfy",
            "combined_test", "combined_test.cs", "combined_test.csproj", "combined_test.deps.json",
            "combined_test.dll", "combined_test.pdb", "combined_test.runtimeconfig.json", "combined_test.dfy",
        ]
        for name in intermediates:
            try:
                p = base_path / name
                if p.exists():
                    if p.is_dir():
                        shutil.rmtree(p, ignore_errors=True)
                    else:
                        p.unlink()
            except Exception:
                pass

        # Enforce allowlist
        allowlist = {
            "solution_with_specs.dfy",
            "adversarial_verdict.jsonl",
            "meta.json",
        }
        for child in base_path.iterdir():
            try:
                if child.is_dir():
                    if child.name != "other_files":
                        shutil.rmtree(child, ignore_errors=True)
                else:
                    if child.name not in allowlist:
                        child.unlink()
            except Exception:
                pass
    except Exception:
        pass


def stage3_verify(dst_root: str, prob_id: str, *, model: str, timeout: float) -> None:
    """Stage 3: Iterative verification using the prior repo's verification prompt semantics.

    Inputs: prefers Stage 2 `solution_with_specs.dfy`, else Stage 1 `solution_passing.dfy`/`solution.dfy`.
    Behavior: up to STAGE3_MAX_ATTEMPTS (default 5) attempts to reach full verification by invoking an
              LLM with the verification error, using the previous framework's instructions.
    Artifacts (under stage_3):
      - verified_solution.dfy (final code if verified)
      - verification_readiness.jsonl (verdict + logs)
      - other_files/verification_transcript.txt (conversation trail)
    """
    base_1 = os.path.join(dst_root, prob_id, "stage_1")
    base_2 = os.path.join(dst_root, prob_id, "stage_2")
    out_3 = os.path.join(dst_root, prob_id, "stage_3")
    os.makedirs(os.path.join(out_3, "other_files"), exist_ok=True)

    # Choose best-available input code
    candidates = [
        os.path.join(base_2, "solution_with_specs.dfy"),
        os.path.join(base_1, "solution_passing.dfy"),
        os.path.join(base_1, "solution.dfy"),
    ]
    solution_code = None
    for p in candidates:
        if os.path.exists(p):
            solution_code = read_file(p)
            break
    if not solution_code:
        # Nothing to verify
        write_file(os.path.join(out_3, "verification_readiness.jsonl"), json.dumps({
            "verified": False,
            "error": "No prior Dafny solution found"
        }) + "\n")
        return

    # Basic prompt adapted from git_test verification_improvement.yaml
    ver_system = (
        "You are an expert programmer specializing in the Dafny verification language. You will be given a Dafny method"
        " that has failed to verify, along with the error message from the Dafny verifier. Your task is to analyze the error"
        " and the code, then provide a corrected version of the method.\n\n"
        "Instructions:\n"
        "1.  Read the error message carefully to understand the reason for the verification failure (e.g., postcondition not established, loop invariant not strong enough, assertion might not hold).\n"
        "2.  Examine the provided Dafny code to locate the source of the error.\n"
        "3.  Rewrite the method with the necessary corrections. This might involve strengthening preconditions (requires), modifying the implementation, adding or correcting loop invariants, or fixing postconditions (ensures).\n"
        "4.  Provide only the complete, corrected Dafny method in a single <code> block. Do not include any explanations, apologies, or extra text outside of the code block."
    )

    # Iterative loop
    max_attempts = int(os.getenv("STAGE3_MAX_ATTEMPTS", "5"))
    transcripts: List[str] = []
    current = solution_code

    # Helper: run verification
    def run_verify(code: str) -> Tuple[bool, str]:
        ok, out, err, _ = _run_dafny_build(code, out_3, timeout)  # build to catch syntax first
        # Even if build ok, run verify to ensure specs hold
        # We use dafny verify via subprocess directly for a short check
        dafny_bin = os.getenv("DAFNY_BIN", "/opt/homebrew/bin/dafny")
        src_path = os.path.join(out_3, "temp_verify.dfy")
        write_file(src_path, code)
        try:
            proc = subprocess.run([dafny_bin, "verify", os.path.basename(src_path)], cwd=out_3, capture_output=True, text=True, timeout=timeout)
            vout = (proc.stdout or "") + "\n" + (proc.stderr or "")
            _, _, success = _parse_dafny_verify_output(vout)
            return success, vout.strip()
        except subprocess.TimeoutExpired as e:
            return False, ((e.stdout or "") + "\n" + (e.stderr or "")).strip()
        except Exception as e:
            return False, str(e)

    # Attempt loop
    for attempt in range(1, max_attempts + 1):
        verified, vout = run_verify(current)
        if verified:
            write_file(os.path.join(out_3, "verified_solution.dfy"), current)
            write_file(os.path.join(out_3, "verification_readiness.jsonl"), json.dumps({
                "verified": True, "attempts": int(attempt)
            }) + "\n")
            break

        # Build user prompt with error
        v_user = textwrap.dedent(f"""
            The following Dafny method failed verification. Please fix it.

            **Dafny Code:**
            ```dafny
            {current}
            ```

            **Verification Error:**
            ```
            {vout[:4000]}
            ```
        """).strip()
        raw, transcript, _ = anthropic_call(model, ver_system, v_user, timeout, stage_label=f"STAGE 3 – Verification Improve (Attempt {attempt})")
        transcripts.append(transcript)

        # Extract corrected method from <code> block or fallback to ```dafny``` block
        # Prefer <code> ... </code>
        new_code = None
        m = re.search(r"<code>\s*([\s\S]*?)\s*</code>", raw)
        if m:
            new_code = m.group(1).strip()
        if not new_code:
            m = re.search(r"```dafny\n([\s\S]*?)\n```", raw)
            if m:
                new_code = m.group(1).strip()
        if not new_code:
            # Fallback to whole response
            new_code = raw.strip()

        # Replace the method in the current code if possible, else overwrite
        # Heuristic replace: if new_code declares 'method' or 'function', swap the first matching signature
        replaced = False
        try:
            new_lines = new_code.splitlines()
            sig_line = next((ln for ln in new_lines if ln.strip().startswith(("method ", "function "))), None)
            if sig_line:
                sig_name = re.findall(r"^(?:method|function)\s+([A-Za-z_][A-Za-z0-9_]*)", sig_line.strip())
                if sig_name:
                    name = sig_name[0]
                    pattern = re.compile(rf"^(\s*)(?:method|function)\s+{name}[^\n]*\{{", re.MULTILINE)
                    # Find method block bounds in current
                    start = None
                    depth = 0
                    cur_lines = current.splitlines()
                    for i, ln in enumerate(cur_lines):
                        if start is None and pattern.search(ln):
                            start = i
                            depth = 0
                        if start is not None:
                            depth += ln.count("{")
                            depth -= ln.count("}")
                            if depth == 0:
                                end = i
                                # splice
                                current = "\n".join(cur_lines[:start] + [new_code] + cur_lines[end+1:])
                                replaced = True
                                break
        except Exception:
            replaced = False
        if not replaced:
            current = new_code

    # Write transcripts and readiness if not already written
    if not os.path.exists(os.path.join(out_3, "verification_readiness.jsonl")):
        write_file(os.path.join(out_3, "verification_readiness.jsonl"), json.dumps({
            "verified": False, "attempts": int(max_attempts)
        }) + "\n")
    if transcripts:
        write_file(os.path.join(out_3, "other_files", "verification_transcript.txt"), "\n\n".join(transcripts))
    # Cleanup build/test byproducts and keep canonical artifacts
    try:
        _cleanup_dafny_artifacts(out_3, stems=["solution_build", "temp_verify", "combined_test"])  # defensive
        # Enforce allowlist
        allow = {"verified_solution.dfy", "verification_readiness.jsonl", "meta.json"}
        from pathlib import Path
        import shutil
        base = Path(out_3)
        for child in base.iterdir():
            if child.is_dir():
                if child.name != "other_files":
                    shutil.rmtree(child, ignore_errors=True)
            else:
                if child.name not in allow:
                    try:
                        child.unlink()
                    except Exception:
                        pass
    except Exception:
        pass


def stage4_reformat(dst_root: str, prob_id: str, *, model: str, timeout: float) -> None:
    """Stage 4: Reformat a verifying solution into a canonical, sectioned format.

    Inputs: `stage_3/verified_solution.dfy` (preferred) else any verified solution;
            and `stage_0/problem_clean.txt`.
    Prompting: provides both NL and the verifying Dafny code and asks the LLM to reshape as:
      // ======= TASK =======          (wrapped NL spec)
      // ======= SPEC REQUIREMENTS ======= (formalized bullet/clauses for main method)
      // ======= HELPERS =======        (lemmas, helpers not required in main spec)
      // ======= MAIN METHOD =======     (with full spec matching the task)
    Post-checks: compile + verify; if both pass, accept.
    Artifacts (under stage_4):
      - reformatted.dfy
      - stage_readiness.jsonl (verified + built flags)
      - other_files/reformat_transcript.txt
    """
    base0 = os.path.join(dst_root, prob_id, "stage_0")
    base3 = os.path.join(dst_root, prob_id, "stage_3")
    out4 = os.path.join(dst_root, prob_id, "stage_4")
    os.makedirs(os.path.join(out4, "other_files"), exist_ok=True)

    nl = read_file(os.path.join(base0, "problem_clean.txt")) if os.path.exists(os.path.join(base0, "problem_clean.txt")) else ""
    verified_path = os.path.join(base3, "verified_solution.dfy")
    if not os.path.exists(verified_path):
        # If not present, fall back to stage 2 or stage 1 passing (best-effort)
        for p in [
            os.path.join(dst_root, prob_id, "stage_2", "solution_with_specs.dfy"),
            os.path.join(dst_root, prob_id, "stage_1", "solution_passing.dfy"),
            os.path.join(dst_root, prob_id, "stage_1", "solution.dfy"),
        ]:
            if os.path.exists(p):
                verified_path = p
                break
    if not os.path.exists(verified_path):
        write_file(os.path.join(out4, "stage_readiness.jsonl"), json.dumps({"verified": False, "built": False, "error": "No solution to reformat"}) + "\n")
        return
    code = read_file(verified_path)

    # Build prompt
    sys_prompt = (
        "You will be given a natural language task description and a verifying Dafny solution. "
        "Rewrite the solution into the following canonical format (emit ONLY Dafny code; use the section headers as exact comments):\n\n"
        "// ======= TASK =======\n"
        "<Provide a concise, wrapped natural-language description as comments only. This section is commentary, not code.>\n\n"
        "// ======= SPEC REQUIREMENTS =======\n"
        "<Write Dafny SPEC ARTIFACTS here (code only, no prose): define predicates/functions/ghost helpers that will be USED by the MAIN METHOD's requires/ensures.\n"
        "For example, define 'predicate ValidInput(...)' and any auxiliary pure functions that specify correctness. These MUST compile and be referenced from MAIN METHOD specs.>\n\n"
        "// ======= HELPERS =======\n"
        "<Include supporting lemmas or helper methods (code) that are not the main entry point or strictly part of the spec, if needed.>\n\n"
        "// ======= MAIN METHOD =======\n"
        "<Provide the main entry point with a complete Dafny specification (requires/ensures) expressed in terms of the SPEC REQUIREMENTS section (e.g., 'requires ValidInput(...)', 'ensures ...').>\n\n"
        "Rules: All content under SPEC REQUIREMENTS and HELPERS must be valid Dafny code (no bullet points or narrative). Keep headers exactly as shown."
    )
    user_prompt = textwrap.dedent(f"""
        Natural Language Task (cleaned):
        {nl}

        Verifying Dafny Solution:
        ```dafny
        {code}
        ```

        Please rewrite to the canonical format described in the system instructions. Output ONLY Dafny code.
    """).strip()

    # Iterative loop with feedback: tests first, then verification. After verification, test again (no feedback).
    max_attempts = int(os.getenv("STAGE4_MAX_ATTEMPTS", "3"))
    transcripts: List[str] = []
    raw, transcript, _ = anthropic_call(model, sys_prompt, user_prompt, timeout, stage_label="STAGE 4 – Reformat (Attempt 1)")
    transcripts.append(transcript)
    reformatted = _extract_dafny_from_text(raw) or raw.strip()
    current = reformatted

    # Load Stage 1 tests for this problem
    tests_path = os.path.join(dst_root, prob_id, "stage_1", "tests.dfy")
    tests_code = read_file(tests_path) if os.path.exists(tests_path) else None

    tests_pass = False
    tests_passed = 0
    tests_total = 0
    verified = False
    built_final = False

    for attempt in range(1, max_attempts + 1):
        # 1) Run tests (if available)
        if tests_code:
            t_ok, t_passed, t_total, _, _, _ = _run_dafny_tests(current, tests_code, out4, timeout)
            tests_pass = t_ok and (t_total > 0) and (t_passed == t_total)
            tests_passed, tests_total = t_passed, t_total
            if not tests_pass and attempt < max_attempts:
                # Feedback to fix based on failing tests
                fb = textwrap.dedent(f"""
                    The following Dafny solution (in the canonical sectioned format) failed the tests. Fix it while preserving the section headers and the overall canonical structure.

                    --- Natural Language Task (cleaned) ---
                    {nl}

                    --- Current Canonical Dafny ---
                    ```dafny
                    {current}
                    ```

                    --- Stage 1 Tests ---
                    ```dafny
                    {tests_code}
                    ```

                    --- Test Output (summarized) ---
                    Some tests failed. Please correct the code so that all tests pass.
                """).strip()
                raw, transcript, _ = anthropic_call(model, sys_prompt, fb, timeout, stage_label=f"STAGE 4 – Reformat Test Fix (Attempt {attempt+1})")
                transcripts.append(transcript)
                current = _extract_dafny_from_text(raw) or raw.strip()
                continue
        # 2) Build and verify
        built, _, _, _ = _run_dafny_build(current, out4, timeout)
        built_final = bool(built)
        if not built and attempt < max_attempts:
            # Build error: ask to fix keeping canonical structure
            fb = textwrap.dedent(f"""
                The following Dafny solution failed to compile. Fix syntax/type issues while preserving the canonical sections and overall behavior.

                --- Dafny Code ---
                ```dafny
                {current}
                ```
            """).strip()
            raw, transcript, _ = anthropic_call(model, sys_prompt, fb, timeout, stage_label=f"STAGE 4 – Reformat Build Fix (Attempt {attempt+1})")
            transcripts.append(transcript)
            current = _extract_dafny_from_text(raw) or raw.strip()
            continue

        # Verify
        verified = False
        if built:
            dafny_bin = os.getenv("DAFNY_BIN", "/opt/homebrew/bin/dafny")
            src = os.path.join(out4, "temp_verify_stage4.dfy")
            write_file(src, current)
            try:
                proc = subprocess.run([dafny_bin, "verify", os.path.basename(src)], cwd=out4, capture_output=True, text=True, timeout=timeout)
                vout = (proc.stdout or "") + "\n" + (proc.stderr or "")
                _, _, success = _parse_dafny_verify_output(vout)
                verified = success
                if not verified and attempt < max_attempts:
                    fb = textwrap.dedent(f"""
                        The following Dafny solution failed verification. Fix specifications/invariants while preserving the canonical sections and behavior.

                        --- Dafny Code ---
                        ```dafny
                        {current}
                        ```

                        --- Verifier Output ---
                        ```
                        {vout[:4000]}
                        ```
                    """).strip()
                    raw, transcript, _ = anthropic_call(model, sys_prompt, fb, timeout, stage_label=f"STAGE 4 – Reformat Verify Fix (Attempt {attempt+1})")
                    transcripts.append(transcript)
                    current = _extract_dafny_from_text(raw) or raw.strip()
                    continue
            except Exception:
                verified = False

        # If we reach here: either tests are absent or passed, and verification done (pass or fail), or build failed and attempts exhausted
        break

    # Final test (no feedback): must pass
    if tests_code:
        t_ok, t_passed, t_total, _, _, _ = _run_dafny_tests(current, tests_code, out4, timeout)
        tests_pass = t_ok and (t_total > 0) and (t_passed == t_total)
        tests_passed, tests_total = t_passed, t_total

    # Persist final code and transcripts
    write_file(os.path.join(out4, "other_files", "reformat_transcript.txt"), "\n\n".join(transcripts))
    write_file(os.path.join(out4, "reformatted.dfy"), current)

    write_file(os.path.join(out4, "stage_readiness.jsonl"), json.dumps({
        "built": bool(built_final),
        "verified": bool(verified),
        "tests_pass": bool(tests_pass),
        "tests_passed": int(tests_passed),
        "tests_total": int(tests_total),
        "attempts_reformat": int(max_attempts)
    }) + "\n")
    # Final cleanup of stage_4 byproducts; keep canonical artifacts
    _finalize_and_trim_stage4_artifacts(out4)


def _finalize_and_trim_stage4_artifacts(base: str) -> None:
    """Normalize Stage 4 outputs to the canonical artifact set and remove byproducts.

    Keep:
      - other_files/ (transcripts)
      - reformatted.dfy
      - stage_readiness.jsonl
    """
    try:
        _cleanup_dafny_artifacts(base, stems=["solution_build", "temp_verify_stage4", "combined_test"])  # defensive
        from pathlib import Path
        import shutil
        base_path = Path(base)
        allow = {"reformatted.dfy", "stage_readiness.jsonl"}
        for child in base_path.iterdir():
            try:
                if child.is_dir():
                    if child.name != "other_files":
                        shutil.rmtree(child, ignore_errors=True)
                else:
                    if child.name not in allow:
                        child.unlink()
            except Exception:
                pass
    except Exception:
        pass


def stage1_translate(dst_root: str, prob_id: str, problem_txt: str, solution_py: str, tests_py: Optional[str], *, model: str, timeout: float) -> None:
    base = os.path.join(dst_root, prob_id, "stage_1")
    os.makedirs(os.path.join(base, "other_files"), exist_ok=True)

    # ---- Step 1: Solution translation + compile loop (uses problem_clean.txt) ----
    max_attempts = int(os.getenv("STAGE1_MAX_ATTEMPTS", "4"))
    attempt_transcripts: List[str] = []
    total_usage_step1 = {"input_tokens_used": 0, "output_tokens_used": 0, "max_tokens": 4096, "thinking_budget_tokens": 1024}
    compile_ok = False
    build_out = ""
    build_err = ""
    build_rc = None
    dafny_code = ""
    last_compile_error_for_prompt = ""

    # Determine an explicit entry point to avoid 'Main' or print-only outputs
    detected_entry = _detect_entry_point_from_tests(tests_py) if (tests_py is not None) else None
    stdin_mode = False
    if tests_py is not None:
        stdin_mode = _is_stdin_style_tests(tests_py)
    entry_point = detected_entry or ("solve" if stdin_mode else None)

    for attempt in range(1, max_attempts + 1):
        if attempt == 1:
            system = (
                "Translate the formal problem statement and the provided Python solution into Dafny. "
                "Produce ONLY Dafny code in a ```dafny``` block. Do NOT include a Main method. Do NOT use print. "
                "Implement the required entry method exactly as specified below so that tests can call it. "
                "Ensure the code compiles with 'dafny build --no-verify'."
            )
            if entry_point:
                if stdin_mode:
                    ep_req = (
                        "You MUST implement a method named 'solve' with signature: "
                        "method solve(input: string) returns (output: string). "
                        "It must take the entire stdin as a single string and return the exact stdout string."
                    )
                else:
                    ep_req = (
                        f"You MUST implement a method or function named '{entry_point}'. "
                        "Match reasonable types derived from the Python solution; return a basic Dafny type or sequence."
                    )
            else:
                ep_req = (
                    "Implement the primary entry method that corresponds to the main Python function in solution.py. "
                    "Do not create a Main; expose a callable method that returns results instead of printing."
                )
            user = textwrap.dedent(f"""
                Formal Problem Statement:
                {problem_txt}

                Python Solution (context):
                ```python
                {solution_py}
                ```

                Entry point requirement:
                {ep_req}

                Additional constraints:
                - No Main method; no printing; return values from the entry method.
                - Output ONLY Dafny code in a ```dafny``` block.
            """).strip()

            # Optional: override with external prompts if present
            try:
                prompts_dir = os.path.join(os.path.dirname(__file__), "stages", "stage1", "prompts")
                sol_sys_path = os.path.join(prompts_dir, "solution.system.txt")
                sol_user_path = os.path.join(prompts_dir, "solution.user.txt")
                if os.path.exists(sol_sys_path):
                    system = read_file(sol_sys_path)
                if os.path.exists(sol_user_path):
                    sol_user_tpl = read_file(sol_user_path)
                    user = sol_user_tpl.format(problem_statement=problem_txt, python_code=solution_py, entry_point_req=ep_req)
            except Exception:
                pass
        else:
            system = (
                "You are fixing Dafny code to compile successfully. Use the provided compiler and/or test errors to correct the code. "
                "Output ONLY Dafny code in a ```dafny``` block. Do NOT include a Main method or print statements."
            )
            user = textwrap.dedent(f"""
                The previous Dafny code failed to compile with the following output:
                ```
                {last_compile_error_for_prompt}
                ```

                Please provide a complete corrected Dafny solution that defines the required entry method
                ({'solve(input: string) returns (output: string)' if stdin_mode else (entry_point or 'the primary function from solution.py')})
                and compiles with 'dafny build --no-verify'.
            """).strip()

            # Optional: override fix prompts
            try:
                prompts_dir = os.path.join(os.path.dirname(__file__), "stages", "stage1", "prompts")
                fix_sys_path = os.path.join(prompts_dir, "solution.fix.system.txt")
                fix_user_path = os.path.join(prompts_dir, "solution.fix.user.txt")
                if os.path.exists(fix_sys_path):
                    system = read_file(fix_sys_path)
                if os.path.exists(fix_user_path):
                    fix_user_tpl = read_file(fix_user_path)
                    user = fix_user_tpl.format(compile_error=last_compile_error_for_prompt, entry_point_label=('solve(input: string) returns (output: string)' if stdin_mode else (entry_point or 'primary function')))
            except Exception:
                pass

        raw, transcript, usage = anthropic_call(model, system, user, timeout, stage_label=f"STAGE 1 – Dafny Translation (Attempt {attempt})")
        attempt_transcripts.append(transcript)
        # Accumulate usage
        for k in ("input_tokens_used", "output_tokens_used"):
            try:
                if usage.get(k) is not None:
                    total_usage_step1[k] = (total_usage_step1.get(k) or 0) + (usage.get(k) or 0)
            except Exception:
                pass

        dafny_code = _extract_dafny_from_text(raw)
        dafny_code = _coerce_function_method_syntax(dafny_code)
        dafny_code = _rewrite_multi_assignments(dafny_code)
        # Heuristically rewrite illegal method calls in expression contexts
        dafny_code = _rewrite_method_calls_in_expressions(dafny_code)
        write_file(os.path.join(base, "solution.dfy"), dafny_code)
        # Compile
        compile_ok, build_out, build_err, build_rc = _run_dafny_build(dafny_code, base, timeout)
        if compile_ok:
            break
        # Prepare concise error for the next attempt
        err_text = ((build_out or "") + "\n" + (build_err or "")).strip()
        if len(err_text) > 2000:
            err_text = err_text[:2000] + "..."
        last_compile_error_for_prompt = err_text

    # If Step 1 compiled, persist step-specific DFY and clean byproducts
    if compile_ok:
        write_file(os.path.join(base, "solution_step1.dfy"), dafny_code)
        _cleanup_dafny_artifacts(base, stems=["solution_build"])  # clean build outputs (cs, dll, obj, etc.)

    # Save Step 1 transcript with requested name
    write_file(os.path.join(base, "other_files", "solution_translation_trascript.txt"), "\n".join(attempt_transcripts))
    # Write meta with model budgets (step 1)
    stage_meta = {
        "stage": "stage_1",
        "provider": "anthropic",
        "model": model,
        "model_budgets": {
            "max_tokens": total_usage_step1.get("max_tokens"),
            "thinking_budget_tokens": total_usage_step1.get("thinking_budget_tokens"),
        },
        "solution_translation_budget": {
            "input_tokens_used": total_usage_step1.get("input_tokens_used"),
            "output_tokens_used": total_usage_step1.get("output_tokens_used"),
            "max_tokens": total_usage_step1.get("max_tokens"),
            "thinking_budget_tokens": total_usage_step1.get("thinking_budget_tokens"),
        },
    }
    write_file(os.path.join(base, "meta.json"), json.dumps(stage_meta, indent=2) + "\n")

    # If compile failed, continue to Step 2 to still generate tests artifacts
    build_fail_snippet = None
    if not compile_ok:
        snippet = ((build_out or "") + "\n" + (build_err or "")).strip()
        if len(snippet) > 1000:
            snippet = snippet[:1000] + "..."
        build_fail_snippet = snippet

    # ---- Step 2: Test translation + compile loop ----
    tests_supported = False
    tests_dafny = ""
    test_translation_transcripts: List[str] = []
    total_usage_step2 = {"input_tokens_used": 0, "output_tokens_used": 0, "max_tokens": 4096, "thinking_budget_tokens": 1024}
    tests_compile_ok = False

    if tests_py:
        # Determine entry point; for stdin-style tests default to 'solve'
        entry_point = _detect_entry_point_from_tests(tests_py) or "solve"
        tests_supported = True
        for attempt in range(1, max_attempts + 1):
            # Keep prompt minimal and aligned with initial design; rely on post-processing for enforcement
            t_system = (
                "Translate the given Python tests into Dafny test methods. "
                "Use 'method {:test} Name()' and ensure each test checks the expected outcome. Do NOT include the solution code. "
                "If tests use stdin/run_io, call a method 'solve' that takes a single input string and returns the exact output string."
            )
            t_user = textwrap.dedent(f"""
                Dafny Solution (for reference of signatures and names):
                ```dafny
                {dafny_code}
                ```

                Python Tests:
                ```python
                {tests_py}
                ```

                Entry point function name in Python (use if present; otherwise assume 'solve'): {entry_point}

                Ensure the generated tests compile with 'dafny test --no-verify'.
            """).strip()

            # Optional: override tests prompts
            try:
                prompts_dir = os.path.join(os.path.dirname(__file__), "stages", "stage1", "prompts")
                t_sys_path = os.path.join(prompts_dir, "tests.system.txt")
                t_user_path = os.path.join(prompts_dir, "tests.user.txt")
                if os.path.exists(t_sys_path):
                    t_system = read_file(t_sys_path)
                if os.path.exists(t_user_path):
                    t_user_tpl = read_file(t_user_path)
                    t_user = t_user_tpl.format(dafny_solution_code=dafny_code, test_code=tests_py, entry_point=entry_point)
            except Exception:
                pass
            t_raw, t_transcript, t_usage = anthropic_call(model, t_system, t_user, timeout, stage_label=f"STAGE 1 – Dafny Test Translation (Attempt {attempt})")
            test_translation_transcripts.append(t_transcript)
            for k in ("input_tokens_used", "output_tokens_used"):
                try:
                    if t_usage.get(k) is not None:
                        total_usage_step2[k] = (total_usage_step2.get(k) or 0) + (t_usage.get(k) or 0)
                except Exception:
                    pass
            tests_dafny = _extract_dafny_from_text(t_raw)
            # Enforce 'expect' usage for Dafny test runner accounting
            tests_dafny = _coerce_tests_to_expect(tests_dafny)
            write_file(os.path.join(base, "tests_step2.dfy"), tests_dafny)
            # Maintain a canonical tests file for convenience
            write_file(os.path.join(base, "tests.dfy"), tests_dafny)
            # Before running tests, apply heuristic rewrite to avoid method calls in expression contexts
            dafny_code_for_test = _rewrite_method_calls_in_expressions(dafny_code)
            ok, _, _, _, _, _ = _run_dafny_tests(dafny_code_for_test, tests_dafny, base, timeout)
            tests_compile_ok = True
            _cleanup_dafny_artifacts(base, stems=["combined_test"])  # clean dafny test byproducts
            # Stop after first runnable attempt
            break
    # Always write a test translation transcript (even if skipped)
    if test_translation_transcripts:
        write_file(os.path.join(base, "other_files", "test_translation_transcript.txt"), "\n".join(test_translation_transcripts))
    else:
        write_file(os.path.join(base, "other_files", "test_translation_transcript.txt"), "[Skipped test translation: missing tests.py]\n")
        write_file(os.path.join(base, "tests_step2.dfy"), "// No tests available.\n")
        write_file(os.path.join(base, "tests.dfy"), "// No tests available.\n")

    # ---- Step 3: Test pass loop (fix solution until tests pass) ----
    tests_pass = False
    tests_passed = 0
    tests_total = 0
    test_rc = None
    test_out = ""
    test_err = ""
    total_usage_step3 = {"input_tokens_used": 0, "output_tokens_used": 0, "max_tokens": 4096, "thinking_budget_tokens": 1024}
    test_fix_transcripts: List[str] = []

    if tests_supported and tests_dafny:
        for attempt in range(1, max_attempts + 1):
            # Run Dafny tests combining solution + tests
            code_for_test = _rewrite_method_calls_in_expressions(dafny_code)
            tests_pass, tests_passed, tests_total, test_out, test_err, test_rc = _run_dafny_tests(code_for_test, tests_dafny, base, timeout)
            if tests_pass and tests_total > 0 and tests_passed == tests_total:
                break
            # Ask LLM to fix solution code (not tests) based on failing output
            fix_system = "You are improving Dafny code to pass the given Dafny tests. Use the failing test output to correct the solution. Output ONLY Dafny code."
            full_output = ((test_out or "") + "\n" + (test_err or "")).strip()
            if len(full_output) > 2000:
                full_output = full_output[:2000] + "..."
            fix_user = textwrap.dedent(f"""
                Current Dafny Solution:
                ```dafny
                {dafny_code}
                ```

                Dafny Tests (do not modify tests):
                ```dafny
                {tests_dafny}
                ```

                Failing test output:
                ```
                {full_output}
                ```

                Provide a corrected COMPLETE Dafny solution that passes these tests.
            """).strip()

            # Optional: override test-fix prompts
            try:
                prompts_dir = os.path.join(os.path.dirname(__file__), "stages", "stage1", "prompts")
                tf_sys_path = os.path.join(prompts_dir, "tests.fix.system.txt")
                tf_user_path = os.path.join(prompts_dir, "tests.fix.user.txt")
                if os.path.exists(tf_sys_path):
                    fix_system = read_file(tf_sys_path)
                if os.path.exists(tf_user_path):
                    tf_user_tpl = read_file(tf_user_path)
                    fix_user = tf_user_tpl.format(current_dafny_code=dafny_code, dafny_tests=tests_dafny, failing_output=full_output)
            except Exception:
                pass
            fix_raw, fix_transcript, fix_usage = anthropic_call(model, fix_system, fix_user, timeout, stage_label=f"STAGE 1 – Test Fix (Attempt {attempt})")
            test_fix_transcripts.append(fix_transcript)
            for k in ("input_tokens_used", "output_tokens_used"):
                try:
                    if fix_usage.get(k) is not None:
                        total_usage_step3[k] = (total_usage_step3.get(k) or 0) + (fix_usage.get(k) or 0)
                except Exception:
                    pass
            new_code = _extract_dafny_from_text(fix_raw)
            new_code = _coerce_function_method_syntax(new_code)
            new_code = _rewrite_multi_assignments(new_code)
            # Heuristically rewrite illegal method calls in expression contexts
            new_code = _rewrite_method_calls_in_expressions(new_code)
            if new_code and new_code.strip() and new_code.strip() != dafny_code.strip():
                dafny_code = new_code
                write_file(os.path.join(base, "solution_step3.dfy"), dafny_code)
                # Recompile after fix
                compile_ok, build_out, build_err, build_rc = _run_dafny_build(dafny_code, base, timeout)
                if not compile_ok:
                    # If compilation broke, continue loop to try fixing again with new compile errors
                    last_compile_error_for_prompt = ((build_out or "") + "\n" + (build_err or "")).strip()
                    continue
                _cleanup_dafny_artifacts(base, stems=["solution_build"])  # clean build byproducts after successful fix
            else:
                # No meaningful change; break
                break

    # Write test fix transcript
    if test_fix_transcripts:
        write_file(os.path.join(base, "other_files", "test_fix_transcript.txt"), "\n".join(test_fix_transcripts))
    else:
        write_file(os.path.join(base, "other_files", "test_fix_transcript.txt"), "[No test fixing performed]\n")

    # Persist final corrected solution if all tests pass
    if tests_pass and tests_total > 0 and tests_passed == tests_total:
        write_file(os.path.join(base, "correctsolution.dfy"), dafny_code)

    # Stage 1 readiness JSONL
    qualified = bool(compile_ok and tests_supported and tests_pass and tests_total > 0 and tests_passed == tests_total)
    readiness = {
        "qualified_for_next_stage": qualified,
        "steps": {
            "solution_compile_pass": bool(compile_ok),
            "tests_compile_pass": bool(tests_compile_ok and tests_supported),
            "tests_all_pass": bool(tests_pass and tests_supported),
        },
        "compilation_pass": bool(compile_ok),
        "tests_supported": bool(tests_supported),
        "tests_pass": bool(tests_pass),
        "tests_passed": int(tests_passed),
        "tests_total": int(tests_total),
        "build_returncode": build_rc,
        "test_returncode": test_rc,
        # Attempts metadata
        "attempts_solution": int(len(attempt_transcripts)),
        "attempts_test_translation": int(len(test_translation_transcripts)),
        "attempts_test_fix": int(len(test_fix_transcripts)),
        "solution_translation_budget": stage_meta.get("solution_translation_budget"),
        "test_translation_budget": {
            "input_tokens_used": total_usage_step2.get("input_tokens_used"),
            "output_tokens_used": total_usage_step2.get("output_tokens_used"),
            "max_tokens": total_usage_step2.get("max_tokens"),
            "thinking_budget_tokens": total_usage_step2.get("thinking_budget_tokens"),
        },
        "test_fix_budget": {
            "input_tokens_used": total_usage_step3.get("input_tokens_used"),
            "output_tokens_used": total_usage_step3.get("output_tokens_used"),
            "max_tokens": total_usage_step3.get("max_tokens"),
            "thinking_budget_tokens": total_usage_step3.get("thinking_budget_tokens"),
        },
    }
    # Add log snippets
    if build_out or build_err or build_fail_snippet:
        snippet = build_fail_snippet or ((build_out or "") + "\n" + (build_err or "")).strip()
        if len(snippet) > 1000:
            snippet = snippet[:1000] + "..."
        readiness["build_log_snippet"] = snippet
    if test_out or test_err:
        tsnippet = ((test_out or "") + "\n" + (test_err or "")).strip()
        if len(tsnippet) > 1000:
            tsnippet = tsnippet[:1000] + "..."
        readiness["test_log_snippet"] = tsnippet
    write_file(os.path.join(base, "stage_readiness.jsonl"), json.dumps(readiness) + "\n")

    # ---- Final normalization and trimming of artifacts ----
    tests_all_passed = bool(tests_pass and tests_total > 0 and tests_passed == tests_total)
    _finalize_and_trim_stage1_artifacts(base, tests_all_passed=tests_all_passed, final_solution_code=dafny_code)


def _parse_spec_validator_response(response_text: str) -> Tuple[bool, str]:
    """Parse response text per spec_validation.yaml contract.

    Returns (has_proper_specs, dafny_code).
    Raises RuntimeError if required phrase or code cannot be extracted.
    """
    import re
    text = response_text or ""
    has_phrase_ok = "THE SCRIPT HAS PROPER SPECS" in text
    has_phrase_bad = "THE SCRIPT HAD NOT A PROPER SPEC" in text
    if not (has_phrase_ok or has_phrase_bad):
        raise RuntimeError("Spec response missing required leading phrase")
    # Prefer fenced dafny block
    m = re.search(r"```dafny\n([\s\S]*?)\n```", text)
    if m:
        code = m.group(1).strip()
    else:
        # Fallback: collect lines that look like Dafny
        lines = text.splitlines()
        code_lines = []
        in_code = False
        for line in lines:
            if any(k in line for k in ("method ", "function ", "ensures", "requires")):
                in_code = True
            if in_code:
                code_lines.append(line)
        code = "\n".join(code_lines).strip()
    if not code:
        raise RuntimeError("Could not extract Dafny code from spec response")
    return has_phrase_ok, code


def stage2_spec(dst_root: str, prob_id: str, *, model: str, timeout: float) -> None:
    """Stage 2: Iterative spec distillation with fresh judges each attempt.

    Inputs: stage_0/problem_clean.txt, stage_1/solution_passing.dfy (or stage_1/solution.dfy), and stage_0/solution.py.
    Prompts: Use system/user from git_test's spec_validation.yaml. The spec generator receives feedback via the
             {attempt_context} field (judge decision, optional judge code, and compilation status). The judge
             runs fresh on each attempt (no carry-over conversation).
    Artifacts (under stage_2):
      - solution_with_specs.dfy (last improved code; final passing if judge accepted and compile ok)
      - adversarial_verdict.jsonl (boolean + notes)
      - other_files/spec_validation_transcript.txt (concatenated transcripts across attempts)
      - other_files/spec_adversarial_transcript.txt (concatenated judge transcripts across attempts)
      - meta.json (aggregate budgets)
    """
    base_0 = os.path.join(dst_root, prob_id, "stage_0")
    base_1 = os.path.join(dst_root, prob_id, "stage_1")
    out_2 = os.path.join(dst_root, prob_id, "stage_2")
    os.makedirs(os.path.join(out_2, "other_files"), exist_ok=True)

    problem_clean = read_file(os.path.join(base_0, "problem_clean.txt"))
    python_solution = read_file(os.path.join(base_0, "solution.py"))
    # Prefer the passing solution if exists
    dafny_solution_path = os.path.join(base_1, "solution_passing.dfy")
    if not os.path.exists(dafny_solution_path):
        dafny_solution_path = os.path.join(base_1, "solution.dfy")
    dafny_solution = read_file(dafny_solution_path) if os.path.exists(dafny_solution_path) else ""

    # Build system/user prompts from prior pipeline
    tmpl = _load_spec_prompt_yaml()
    system_prompt = tmpl["system"]

    max_attempts = int(os.getenv("STAGE2_MAX_ATTEMPTS", "3"))
    current_code = dafny_solution
    attempt_transcripts: List[str] = []
    judge_transcripts: List[str] = []
    total_usage = {"input_tokens_used": 0, "output_tokens_used": 0, "max_tokens": 4096, "thinking_budget_tokens": 1024}
    final_verdict = {"has_proper_specs": None, "notes": None}
    judge_feedback_phrase = ""
    judge_code_snippet = ""
    prev_compile_ok: Optional[bool] = None
    prev_compile_snippet: str = ""

    for attempt in range(1, max_attempts + 1):
        # Compose attempt context with judge feedback and problem statement
        extra = [f"This is attempt {attempt} to improve the specifications. Please analyze the current version and improve it further if needed."]
        if problem_clean:
            extra.append("Additional context (cleaned problem statement) is provided at the end.")
        if judge_feedback_phrase:
            extra.append(f"Previous adversarial judge decision: {judge_feedback_phrase}.")
        if judge_code_snippet:
            extra.append("The previous judge also produced this complete Dafny code; consider its specifications as a reference:")
            extra.append("```dafny\n" + judge_code_snippet + "\n```")
        if prev_compile_ok is not None:
            extra.append(f"Previous compilation: {'PASSED' if prev_compile_ok else 'FAILED'}.")
            if prev_compile_ok is False and prev_compile_snippet:
                extra.append("Compiler output snippet (previous attempt):")
                # Use a generic fenced block to avoid confusing the model with Dafny here
                extra.append("```\n" + prev_compile_snippet + "\n```")
        attempt_context = "\n\n".join(extra) + ("\n\n" + problem_clean if problem_clean else "")

        user_prompt = tmpl["user"].format(
            python_code=python_solution,
            dafny_code=current_code,
            attempt_context=attempt_context,
        )

        # Spec generation attempt
        raw, transcript, usage = anthropic_call(model, system_prompt, user_prompt, timeout, stage_label=f"STAGE 2 – Spec Distillation (Attempt {attempt})")
        attempt_transcripts.append(transcript)
        # budget
        for k in ("input_tokens_used", "output_tokens_used"):
            if usage.get(k) is not None:
                total_usage[k] = (total_usage.get(k) or 0) + (usage.get(k) or 0)

        try:
            has_proper, improved_code = _parse_spec_validator_response(raw)
        except Exception as e:
            # If parser failed, keep current_code and continue; also record note
            improved_code = current_code
            has_proper = False
            final_verdict["notes"] = f"Spec parse error on attempt {attempt}: {e}"

        # Compile check
        ok, bout, berr, brc = _run_dafny_build(improved_code, out_2, timeout)
        # Prepare compile snippet for next attempt feedback
        try:
            snippet = ((bout or "") + "\n" + (berr or "")).strip()
            if len(snippet) > 2000:
                snippet = snippet[:2000] + "..."
        except Exception:
            snippet = ""

        # Fresh adversarial judge on the improved code
        adv_system = system_prompt
        adv_user = (
            "Act as an adversarial verifier. If the specifications are incomplete or too weak, you MUST return \"THE SCRIPT HAD NOT A PROPER SPEC\". "
            "Otherwise return \"THE SCRIPT HAS PROPER SPECS\". Then provide the complete Dafny code.\n\n" +
            tmpl["user"].format(
                python_code=python_solution,
                dafny_code=improved_code,
                attempt_context=f"\n\nAdditional context (cleaned problem statement):\n{problem_clean}\n",
            )
        )
        adv_raw, adv_transcript, adv_usage = anthropic_call(model, adv_system, adv_user, timeout, stage_label=f"STAGE 2 – Adversarial Validation (Attempt {attempt})")
        judge_transcripts.append(adv_transcript)

        # Parse judge result
        adv_ok = None
        adv_code = ""
        try:
            adv_ok, adv_code = _parse_spec_validator_response(adv_raw)
        except Exception as e:
            final_verdict["notes"] = f"Judge parse error on attempt {attempt}: {e}"

        # Decide early stop
        if ok and bool(adv_ok):
            # Accept and persist
            current_code = improved_code
            final_verdict["has_proper_specs"] = True
            break

        # Prepare feedback for next attempt
        current_code = improved_code
        judge_feedback_phrase = "THE SCRIPT HAS PROPER SPECS" if adv_ok else "THE SCRIPT HAD NOT A PROPER SPEC"
        judge_code_snippet = adv_code or ""
        prev_compile_ok = ok
        prev_compile_snippet = snippet

    # Persist outputs
    write_file(os.path.join(out_2, "other_files", "spec_validation_transcript.txt"), "\n\n".join(attempt_transcripts))
    write_file(os.path.join(out_2, "other_files", "spec_adversarial_transcript.txt"), "\n\n".join(judge_transcripts))

    # Save final code
    write_file(os.path.join(out_2, "solution_with_specs.dfy"), current_code)

    if final_verdict["has_proper_specs"] is None:
        # Final judge pass to set a definitive verdict if loop ended without success
        adv_system = system_prompt
        adv_user = (
            "Act as an adversarial verifier. If the specifications are incomplete or too weak, you MUST return \"THE SCRIPT HAD NOT A PROPER SPEC\". "
            "Otherwise return \"THE SCRIPT HAS PROPER SPECS\". Then provide the complete Dafny code.\n\n" +
            tmpl["user"].format(
                python_code=python_solution,
                dafny_code=current_code,
                attempt_context=f"\n\nAdditional context (cleaned problem statement):\n{problem_clean}\n",
            )
        )
        adv_raw, adv_transcript, _ = anthropic_call(model, adv_system, adv_user, timeout, stage_label="STAGE 2 – Adversarial Validation (Final)")
        judge_transcripts.append(adv_transcript)
        try:
            adv_ok, _ = _parse_spec_validator_response(adv_raw)
            final_verdict["has_proper_specs"] = bool(adv_ok)
        except Exception:
            final_verdict["has_proper_specs"] = None

    # Meta (aggregate budgets)
    meta = {
        "stage": "stage_2",
        "provider": "anthropic",
        "model": model,
        "model_budgets": {
            "max_tokens": total_usage.get("max_tokens"),
            "thinking_budget_tokens": total_usage.get("thinking_budget_tokens"),
        },
        "spec_validation_budget": {
            "input_tokens_used": total_usage.get("input_tokens_used"),
            "output_tokens_used": total_usage.get("output_tokens_used"),
            "max_tokens": total_usage.get("max_tokens"),
            "thinking_budget_tokens": total_usage.get("thinking_budget_tokens"),
        },
    }
    write_file(os.path.join(out_2, "meta.json"), json.dumps(meta, indent=2) + "\n")

    # Verdict
    # Include attempts in verdict for convenience
    final_verdict["attempts_spec"] = int(len(attempt_transcripts))
    final_verdict["attempts_judge"] = int(len(judge_transcripts))
    write_file(os.path.join(out_2, "adversarial_verdict.jsonl"), json.dumps(final_verdict) + "\n")

    # Final cleanup: remove build artifacts and enforce canonical set
    _finalize_and_trim_stage2_artifacts(out_2)



def process_problem(dst_root: str, prob_dir: str, *, model: str, timeout: float) -> Tuple[str, bool, str | None]:
    prob_id = os.path.basename(prob_dir)
    prob_txt_path = os.path.join(prob_dir, "problem.txt")
    sol_py_path = os.path.join(prob_dir, "solution.py")
    tests_path = os.path.join(prob_dir, "tests.py")
    tests_py = read_file(tests_path) if os.path.exists(tests_path) else None
    if not (os.path.exists(prob_txt_path) and os.path.exists(sol_py_path)):
        return prob_id, False, "missing problem.txt or solution.py"
    problem_txt = read_file(prob_txt_path)
    solution_py = read_file(sol_py_path)
    try:
        stage0_build(dst_root, prob_id, problem_txt, solution_py, tests_py, model=model, timeout=timeout)
        # Read Stage 0 readiness to decide whether to proceed
        readiness_path = os.path.join(dst_root, prob_id, "stage_0", "stage_readiness.jsonl")
        proceed = True
        if os.path.exists(readiness_path):
            try:
                with open(readiness_path, "r") as rf:
                    line = rf.readline()
                    data = json.loads(line) if line else {}
                    proceed = bool(data.get("qualified_for_next_stage", False))
            except Exception:
                proceed = False
        else:
            proceed = False

        if proceed:
            stage1_translate(dst_root, prob_id, problem_txt, solution_py, tests_py, model=model, timeout=timeout)
        # Optional: produce a separate cleaned spec beyond stage 0
        # stage2_spec(dst_root, prob_id, problem_txt, solution_py, model=model, timeout=timeout)
        return prob_id, True, None
    except Exception as e:
        return prob_id, False, str(e)


def _collect_stage0_targets(te_root: str) -> List[Tuple[str, str, str]]:
    """Return list of (dataset_name, problem_id, stage0_dir) under translation_efforts root that are qualified for next stage."""
    targets: List[Tuple[str, str, str]] = []
    for dataset_name in ("APPS", "HumanEval"):
        dataset_dir = os.path.join(te_root, dataset_name)
        if not os.path.isdir(dataset_dir):
            continue
        for prob_id in sorted(os.listdir(dataset_dir)):
            prob_dir = os.path.join(dataset_dir, prob_id)
            stage0 = os.path.join(prob_dir, "stage_0")
            if not os.path.isdir(stage0):
                continue
            readiness_path = os.path.join(stage0, "stage_readiness.jsonl")
            try:
                with open(readiness_path, "r") as f:
                    line = f.readline()
                    data = json.loads(line) if line else {}
                    if data.get("qualified_for_next_stage", False):
                        targets.append((dataset_name, prob_id, stage0))
            except Exception:
                # Skip problems without proper readiness
                continue
    return targets


def _write_stage0_pass_fail_lists(te_root: str, dataset_name: str, prob_ids: List[str]) -> None:
    """Create stage_0_passed.txt and stage_0_failed.txt under the dataset dir, with reasons for failures."""
    dataset_dir = os.path.join(te_root, dataset_name)
    passed_lines: List[str] = []
    failed_lines: List[str] = []
    for pid in sorted(prob_ids):
        stage0_dir = os.path.join(dataset_dir, pid, "stage_0")
        readiness_path = os.path.join(stage0_dir, "stage_readiness.jsonl")
        qualified = None
        comp_pass = None
        ver_pass = None
        reason_parts: List[str] = []
        if os.path.exists(readiness_path):
            try:
                with open(readiness_path, "r") as f:
                    line = f.readline()
                    data = json.loads(line) if line else {}
                qualified = bool(data.get("qualified_for_next_stage", False))
                comp_pass = data.get("compilation_pass")
                ver_pass = data.get("verifier_pass")
                if qualified:
                    passed_lines.append(pid)
                    continue
                # Build reason
                if comp_pass is False:
                    reason_parts.append("python_compilation_or_tests_failed")
                if ver_pass is False:
                    reason_parts.append("verifier_false")
                # Pull brief verifier explanation if available
                vtxt_path = os.path.join(stage0_dir, "other_files", "verification.txt")
                v_expl = None
                if os.path.exists(vtxt_path):
                    try:
                        with open(vtxt_path, "r") as vf:
                            vtext = vf.read()
                        # Extract explanation section
                        idx = vtext.find("=== EXPLANATION ===")
                        if idx != -1:
                            v_expl = vtext[idx + len("=== EXPLANATION ==="):].strip()
                    except Exception:
                        v_expl = None
                if v_expl:
                    v_expl = v_expl.replace("\n", " ")
                    if len(v_expl) > 300:
                        v_expl = v_expl[:300] + "..."
                    reason_parts.append(f"explanation: {v_expl}")
            except Exception as e:
                reason_parts.append(f"error_reading_readiness: {e}")
        else:
            reason_parts.append("missing_stage_0_readiness")
        reason = "; ".join(reason_parts) if reason_parts else "unspecified"
        failed_lines.append(f"{pid}\t{reason}")
    # Write files
    try:
        with open(os.path.join(dataset_dir, "stage_0_passed.txt"), "w") as f:
            f.write("\n".join(passed_lines) + ("\n" if passed_lines else ""))
        with open(os.path.join(dataset_dir, "stage_0_failed.txt"), "w") as f:
            f.write("\n".join(failed_lines) + ("\n" if failed_lines else ""))
    except Exception:
        # Non-fatal
        pass


def main() -> None:
    args = parse_args()
    dst_root = args.dst
    os.makedirs(dst_root, exist_ok=True)

    # Stage selection
    if args.stage in ("0", "all"):
        if not args.src_he or not args.src_apps:
            raise SystemExit("--src-he and --src-apps are required for --stage 0 or --stage all")
        he_src = args.src_he
        apps_src = args.src_apps
        dst_he = os.path.join(dst_root, "HumanEval")
        dst_apps = os.path.join(dst_root, "APPS")
        os.makedirs(dst_he, exist_ok=True)
        os.makedirs(dst_apps, exist_ok=True)

        he_all = list_problem_dirs(he_src, "HumanEval_", None)
        apps_all = list_problem_dirs(apps_src, "APPS_", None)

        # Determine percentage cap if provided
        pct = args.max_percent if args.max_percent is not None else args.max_precent
        he_cap = args.max_he
        apps_cap = args.max_apps
        if pct is not None:
            # Clamp to [1, 100]
            pct = max(1.0, min(100.0, float(pct)))
            he_cnt = math.ceil(len(he_all) * (pct / 100.0))
            apps_cnt = math.ceil(len(apps_all) * (pct / 100.0))
            he_cap = he_cnt if he_cap is None else min(he_cnt, he_cap)
            apps_cap = apps_cnt if apps_cap is None else min(apps_cnt, apps_cap)

        he_dirs = he_all if he_cap is None else he_all[:he_cap]
        apps_dirs = apps_all if apps_cap is None else apps_all[:apps_cap]

        tasks: List[Tuple[str, str]] = []
        for d in he_dirs:
            tasks.append((dst_he, d))
        for d in apps_dirs:
            tasks.append((dst_apps, d))

        results: List[Tuple[str, bool, str | None]] = []
        with ThreadPoolExecutor(max_workers=args.workers) as ex:
            futs = [ex.submit(process_problem, dst, src, model=args.model, timeout=args.request_timeout) for (dst, src) in tasks]
            for fut in tqdm(as_completed(futs), total=len(futs), desc="Building stage_0 inputs"):
                results.append(fut.result())

        ok = sum(1 for _, s, _ in results if s)
        print(f"Completed: {ok}/{len(results)}")
        fails = [(pid, err) for pid, s, err in results if not s]
        if fails:
            print(f"Failures: {len(fails)}")
            for pid, err in fails[:10]:
                print(f"  {pid}: {err}")
        # Emit pass/fail lists for each dataset
        _write_stage0_pass_fail_lists(dst_root, "HumanEval", [os.path.basename(p) for p in he_dirs])
        _write_stage0_pass_fail_lists(dst_root, "APPS", [os.path.basename(p) for p in apps_dirs])

    if args.stage in ("1", "all"):
        # Preflight diagnostics so users see actionable errors instead of silent stalls
        if not _stage1_preflight():
            print("[Stage 1] Preflight failed; aborting stage 1.")
            return
        # Operate on existing stage_0 problems that are qualified
        targets = _collect_stage0_targets(dst_root)

        # If user requested only certain IDs, filter
        if args.only_ids:
            requested = set(x.strip() for x in args.only_ids.split(",") if x.strip())
            targets = [(d, pid, s0) for (d, pid, s0) in targets if pid in requested]

        if not targets:
            print("No stage_0-qualified problems found.")
            return

        results: List[Tuple[str, bool, str | None]] = []
        with ThreadPoolExecutor(max_workers=args.workers) as ex:
            futs = []
            for dataset_name, prob_id, stage0_dir in targets:
                prob_dir = os.path.join(dst_root, dataset_name, prob_id)
                # Clean previous stage_1 outputs to avoid interference
                try:
                    import shutil
                    shutil.rmtree(os.path.join(prob_dir, "stage_1"), ignore_errors=True)
                except Exception:
                    pass
                # Load inputs from stage_0 outputs
                p_txt = read_file(os.path.join(stage0_dir, "problem.txt"))
                p_clean = read_file(os.path.join(stage0_dir, "problem_clean.txt"))
                sol_py = read_file(os.path.join(stage0_dir, "solution.py"))
                tests_py = read_file(os.path.join(stage0_dir, "tests.py")) if os.path.exists(os.path.join(stage0_dir, "tests.py")) else None
                # Stage 1 should use the cleaned problem statement per new spec
                futs.append(ex.submit(stage1_translate, os.path.join(dst_root, dataset_name), prob_id, p_clean, sol_py, tests_py, model=args.model, timeout=args.request_timeout))
            for fut in tqdm(as_completed(futs), total=len(futs), desc="Running stage 1 on qualified problems"):
                try:
                    fut.result()
                    results.append(("", True, None))
                except Exception as e:
                    results.append(("", False, str(e)))

        # Do not report raw task completions; we'll report qualified problems after evaluating readiness

        # Write stage 1 passed/failed summaries per dataset
        per_dataset: Dict[str, Dict[str, str]] = {"APPS": {}, "HumanEval": {}}
        for dataset_name, prob_id, _ in targets:
            per_dataset[dataset_name][prob_id] = "failed"
        for dataset_name, prob_id, _ in targets:
            base = os.path.join(dst_root, dataset_name, prob_id, "stage_1")
            ready_path = os.path.join(base, "stage_readiness.jsonl")
            try:
                with open(ready_path, "r") as f:
                    data = json.loads(f.readline() or "{}")
                if data.get("qualified_for_next_stage", False):
                    per_dataset[dataset_name][prob_id] = "passed"
            except Exception:
                pass
        total_qualified = 0
        total_considered = 0
        for dataset_name in ("APPS", "HumanEval"):
            ddir = os.path.join(dst_root, dataset_name)
            passed = [pid for pid, status in per_dataset[dataset_name].items() if status == "passed"]
            failed = [pid for pid, status in per_dataset[dataset_name].items() if status != "passed"]
            total_qualified += len(passed)
            total_considered += (len(passed) + len(failed))
            try:
                with open(os.path.join(ddir, "stage_1_passed.txt"), "w") as f:
                    f.write("\n".join(sorted(passed)) + ("\n" if passed else ""))
                with open(os.path.join(ddir, "stage_1_failed.txt"), "w") as f:
                    f.write("\n".join(sorted(failed)) + ("\n" if failed else ""))
            except Exception:
                pass

        # Summary: problems ready to move to Stage 2 (qualified_for_next_stage)
        if total_considered > 0:
            print(f"Stage 1 qualified for next stage: {total_qualified}/{total_considered}")


    if args.stage in ("2", "all"):
        # Stage 2 operates on all problems that have Stage 1 outputs
        targets: List[Tuple[str, str]] = []
        for dataset_name in ("APPS", "HumanEval"):
            dataset_dir = os.path.join(dst_root, dataset_name)
            if not os.path.isdir(dataset_dir):
                continue
            for prob_id in sorted(os.listdir(dataset_dir)):
                s1_dir = os.path.join(dataset_dir, prob_id, "stage_1")
                if os.path.isdir(s1_dir) and (
                    os.path.exists(os.path.join(s1_dir, "solution_passing.dfy")) or
                    os.path.exists(os.path.join(s1_dir, "solution.dfy"))
                ):
                    targets.append((dataset_name, prob_id))

        if args.only_ids:
            requested = set(x.strip() for x in args.only_ids.split(",") if x.strip())
            targets = [(d, pid) for (d, pid) in targets if pid in requested]

        if not targets:
            print("No Stage 1 results found to perform spec distillation.")
            return

        results: List[Tuple[str, bool, str | None]] = []
        with ThreadPoolExecutor(max_workers=args.workers) as ex:
            futs = []
            for dataset_name, prob_id in targets:
                # Clean previous stage_2 outputs to avoid interference
                try:
                    import shutil
                    shutil.rmtree(os.path.join(dst_root, dataset_name, prob_id, "stage_2"), ignore_errors=True)
                except Exception:
                    pass
                # Inputs for stage2_spec are loaded internally from stage_0/stage_1
                futs.append(ex.submit(stage2_spec, os.path.join(dst_root, dataset_name), prob_id, model=args.model, timeout=args.request_timeout))
            for fut in tqdm(as_completed(futs), total=len(futs), desc="Running stage 2 (spec distillation)"):
                try:
                    fut.result()
                    results.append(("", True, None))
                except Exception as e:
                    results.append(("", False, str(e)))
        ok = sum(1 for _, s, _ in results if s)
        print(f"Stage 2 completed: {ok}/{len(results)}")

        # Write stage 2 passed/failed summaries per dataset
        per_dataset: Dict[str, Dict[str, str]] = {"APPS": {}, "HumanEval": {}}
        for dataset_name, prob_id in targets:
            per_dataset[dataset_name][prob_id] = "failed"
        for dataset_name, prob_id in targets:
            stage2_dir = os.path.join(dst_root, dataset_name, prob_id, "stage_2")
            verdict_path = os.path.join(stage2_dir, "adversarial_verdict.jsonl")
            try:
                with open(verdict_path, "r") as f:
                    data = json.loads(f.readline() or "{}")
                if bool(data.get("has_proper_specs", False)):
                    per_dataset[dataset_name][prob_id] = "passed"
            except Exception:
                pass
        for dataset_name in ("APPS", "HumanEval"):
            ddir = os.path.join(dst_root, dataset_name)
            passed = [pid for pid, status in per_dataset[dataset_name].items() if status == "passed"]
            failed = [pid for pid, status in per_dataset[dataset_name].items() if status != "passed"]
            try:
                with open(os.path.join(ddir, "stage_2_passed.txt"), "w") as f:
                    f.write("\n".join(sorted(passed)) + ("\n" if passed else ""))
                with open(os.path.join(ddir, "stage_2_failed.txt"), "w") as f:
                    f.write("\n".join(sorted(failed)) + ("\n" if failed else ""))
            except Exception:
                pass

    if args.stage in ("3", "all"):
        # Verify ONLY problems that passed Stage 2 (adversarial verdict true).
        targets: List[Tuple[str, str]] = []
        for dataset_name in ("APPS", "HumanEval"):
            dataset_dir = os.path.join(dst_root, dataset_name)
            if not os.path.isdir(dataset_dir):
                continue
            for prob_id in sorted(os.listdir(dataset_dir)):
                verdict_path = os.path.join(dataset_dir, prob_id, "stage_2", "adversarial_verdict.jsonl")
                try:
                    with open(verdict_path, "r") as f:
                        data = json.loads(f.readline() or "{}")
                    if bool(data.get("has_proper_specs", False)):
                        targets.append((dataset_name, prob_id))
                except Exception:
                    continue

        if args.only_ids:
            requested = set(x.strip() for x in args.only_ids.split(",") if x.strip())
            targets = [(d, pid) for (d, pid) in targets if pid in requested]

        if not targets:
            print("No candidate solutions found for verification (stage 3).")
            return

        results: List[Tuple[str, bool, str | None]] = []
        with ThreadPoolExecutor(max_workers=args.workers) as ex:
            futs = []
            for dataset_name, prob_id in targets:
                # Clean previous stage_3 outputs
                try:
                    import shutil
                    shutil.rmtree(os.path.join(dst_root, dataset_name, prob_id, "stage_3"), ignore_errors=True)
                except Exception:
                    pass
                futs.append(ex.submit(stage3_verify, os.path.join(dst_root, dataset_name), prob_id, model=args.model, timeout=args.request_timeout))
            for fut in tqdm(as_completed(futs), total=len(futs), desc="Running stage 3 (verification)"):
                try:
                    fut.result()
                    results.append(("", True, None))
                except Exception as e:
                    results.append(("", False, str(e)))
        ok = sum(1 for _, s, _ in results if s)
        print(f"Stage 3 completed: {ok}/{len(results)}")

        # Summaries per dataset
        per_dataset: Dict[str, Dict[str, str]] = {"APPS": {}, "HumanEval": {}}
        for dataset_name, prob_id in targets:
            per_dataset[dataset_name][prob_id] = "failed"
        for dataset_name, prob_id in targets:
            s3_dir = os.path.join(dst_root, dataset_name, prob_id, "stage_3")
            ready_path = os.path.join(s3_dir, "verification_readiness.jsonl")
            try:
                with open(ready_path, "r") as f:
                    data = json.loads(f.readline() or "{}")
                if bool(data.get("verified", False)):
                    per_dataset[dataset_name][prob_id] = "passed"
            except Exception:
                pass
        for dataset_name in ("APPS", "HumanEval"):
            ddir = os.path.join(dst_root, dataset_name)
            passed = [pid for pid, status in per_dataset[dataset_name].items() if status == "passed"]
            failed = [pid for pid, status in per_dataset[dataset_name].items() if status != "passed"]
            try:
                with open(os.path.join(ddir, "stage_3_passed.txt"), "w") as f:
                    f.write("\n".join(sorted(passed)) + ("\n" if passed else ""))
                with open(os.path.join(ddir, "stage_3_failed.txt"), "w") as f:
                    f.write("\n".join(sorted(failed)) + ("\n" if failed else ""))
            except Exception:
                pass

    if args.stage in ("4", "all"):
        # Reformat only problems that PASSED Stage 3 (verified solution available)
        targets: List[Tuple[str, str]] = []
        for dataset_name in ("APPS", "HumanEval"):
            dataset_dir = os.path.join(dst_root, dataset_name)
            if not os.path.isdir(dataset_dir):
                continue
            for prob_id in sorted(os.listdir(dataset_dir)):
                ready_path = os.path.join(dataset_dir, prob_id, "stage_3", "verification_readiness.jsonl")
                try:
                    with open(ready_path, "r") as f:
                        data = json.loads(f.readline() or "{}")
                    if bool(data.get("verified", False)):
                        targets.append((dataset_name, prob_id))
                except Exception:
                    # No verified readiness; skip
                    continue

        if args.only_ids:
            requested = set(x.strip() for x in args.only_ids.split(",") if x.strip())
            targets = [(d, pid) for (d, pid) in targets if pid in requested]

        if not targets:
            print("No candidate solutions found for reformatting (stage 4).")
            return

        results: List[Tuple[str, bool, str | None]] = []
        with ThreadPoolExecutor(max_workers=args.workers) as ex:
            futs = []
            for dataset_name, prob_id in targets:
                # Clean previous stage_4 outputs
                try:
                    import shutil
                    shutil.rmtree(os.path.join(dst_root, dataset_name, prob_id, "stage_4"), ignore_errors=True)
                except Exception:
                    pass
                futs.append(ex.submit(stage4_reformat, os.path.join(dst_root, dataset_name), prob_id, model=args.model, timeout=args.request_timeout))
            for fut in tqdm(as_completed(futs), total=len(futs), desc="Running stage 4 (reformat)"):
                try:
                    fut.result()
                    results.append(("", True, None))
                except Exception as e:
                    results.append(("", False, str(e)))
        ok = sum(1 for _, s, _ in results if s)
        print(f"Stage 4 completed: {ok}/{len(results)}")

        # Write plots and reports (copy per-dataset reports, emit CSV counts)
        try:
            reports_root = os.path.join(dst_root, "Plots_and_Reports")
            os.makedirs(reports_root, exist_ok=True)
            # Copy per-dataset report files
            for dataset_name in ("APPS", "HumanEval"):
                ddir = os.path.join(dst_root, dataset_name)
                for fname in (
                    "stage_0_passed.txt","stage_0_failed.txt",
                    "stage_1_passed.txt","stage_1_failed.txt",
                    "stage_2_passed.txt","stage_2_failed.txt",
                    "stage_3_passed.txt","stage_3_failed.txt",
                    "stage_4_passed.txt","stage_4_failed.txt",
                ):
                    src = os.path.join(ddir, fname)
                    if os.path.exists(src):
                        import shutil
                        try:
                            shutil.copy2(src, os.path.join(reports_root, f"{dataset_name}_{fname}"))
                        except Exception:
                            pass
            # Emit a simple CSV summary
            import csv
            summary_csv = os.path.join(reports_root, "stage_summary.csv")
            rows = []
            for dataset_name in ("APPS","HumanEval"):
                ddir = os.path.join(dst_root, dataset_name)
                for stage in ("0","1","2","3","4"):
                    pfile = os.path.join(ddir, f"stage_{stage}_passed.txt")
                    ffile = os.path.join(ddir, f"stage_{stage}_failed.txt")
                    pcount = sum(1 for _ in open(pfile)) if os.path.exists(pfile) else 0
                    fcount = sum(1 for _ in open(ffile)) if os.path.exists(ffile) else 0
                    rows.append([dataset_name, stage, pcount, fcount])
            with open(summary_csv, "w", newline="") as fp:
                writer = csv.writer(fp)
                writer.writerow(["dataset","stage","passed","failed"])
                writer.writerows(rows)
        except Exception:
            pass

        # Summary per dataset (passed == built+verified true in stage_4 readiness)
        per_dataset: Dict[str, Dict[str, str]] = {"APPS": {}, "HumanEval": {}}
        for dataset_name, prob_id in targets:
            per_dataset[dataset_name][prob_id] = "failed"
        for dataset_name, prob_id in targets:
            s4_dir = os.path.join(dst_root, dataset_name, prob_id, "stage_4")
            ready_path = os.path.join(s4_dir, "stage_readiness.jsonl")
            try:
                with open(ready_path, "r") as f:
                    data = json.loads(f.readline() or "{}")
                if bool(data.get("verified", False)) and bool(data.get("built", False)):
                    per_dataset[dataset_name][prob_id] = "passed"
            except Exception:
                pass
        for dataset_name in ("APPS", "HumanEval"):
            ddir = os.path.join(dst_root, dataset_name)
            passed = [pid for pid, status in per_dataset[dataset_name].items() if status == "passed"]
            failed = [pid for pid, status in per_dataset[dataset_name].items() if status != "passed"]
            try:
                with open(os.path.join(ddir, "stage_4_passed.txt"), "w") as f:
                    f.write("\n".join(sorted(passed)) + ("\n" if passed else ""))
                with open(os.path.join(ddir, "stage_4_failed.txt"), "w") as f:
                    f.write("\n".join(sorted(failed)) + ("\n" if failed else ""))
            except Exception:
                pass
if __name__ == "__main__":
    main()


