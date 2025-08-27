"""
Stage 0 cleaner for HumanEval:
- Verifies solution passes tests
- Rewrites the natural-language problem statement into a concise, formal spec
  and clearly lists test cases using an LLM.

Input dataset layout (src):
  HumanEval/<id>/{problem.txt, solution.py, tests.py}

Output dataset layout (dst):
  HumanEval_Stage0/<id>/{problem.txt, problem_formal.txt, solution.py, tests.py}

Providers supported for rewriting: Anthropic (default) or OpenRouter.
"""

from __future__ import annotations

import argparse
import os
import sys
import subprocess
import textwrap
from typing import Optional, Tuple, Dict, Any
from concurrent.futures import ThreadPoolExecutor, as_completed

from tqdm import tqdm
import requests


SYSTEM_PROMPT = (
    "You will be provided with a programming task, its Python solution, and the original tests. "
    "Rewrite the problem statement so that it is clear, concise, non-story-like, and unambiguous. "
    "Then clearly list the test cases. Do not include any code in the output."
)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="HumanEval Stage 0 cleaner: verify and formalize problem statements")
    p.add_argument("--src", type=str, required=True, help="Source HumanEval dataset root (contains HumanEval_*/)")
    p.add_argument("--dst", type=str, required=True, help="Destination root (HumanEval_Stage0 will be created here)")
    p.add_argument("--provider", type=str, default="anthropic", choices=["openrouter", "anthropic", "noop"], help="LLM provider for rewriting")
    p.add_argument("--model", type=str, default="claude-sonnet-4-20250514", help="Anthropic model id or OpenRouter model id")
    p.add_argument("--workers", type=int, default=6)
    p.add_argument("--max-problems", type=int, default=None)
    p.add_argument("--request-timeout", type=float, default=60.0)
    p.add_argument("--temperature", type=float, default=0.2)
    p.add_argument("-d", "--debug", action="store_true")
    return p.parse_args()


def run_tests(problem_dir: str) -> Tuple[bool, str]:
    cp = subprocess.run([sys.executable, os.path.join(problem_dir, "tests.py")], cwd=problem_dir, capture_output=True, text=True)
    return cp.returncode == 0, (cp.stdout + "\n" + cp.stderr)


def openrouter_rewrite(*, model: str, system_prompt: str, problem_txt: str, solution_py: str, tests_py: str, timeout: float) -> str:
    api_key = os.getenv("OPENROUTER_API_KEY")
    base_url = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY not set")
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": os.getenv("OPENROUTER_SITE_URL", "http://localhost"),
        "X-Title": os.getenv("OPENROUTER_APP_NAME", "Stage0 Cleaner"),
    }
    user_prompt = textwrap.dedent(
        f"""
        Problem Statement (original):
        {problem_txt}

        Python Solution:
        ```python
        {solution_py}
        ```

        Original Python Tests:
        ```python
        {tests_py}
        ```

        Requirements:
        1) Rewrite the problem statement to be precise, non-story-like, and unambiguous.
        2) Clearly list the test cases.
        3) Do not include any code in the output.
        """
    ).strip()
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.2,
        "top_p": 0.95,
        "n": 1,
        "max_tokens": 800,
    }
    resp = requests.post(base_url.rstrip("/") + "/chat/completions", headers=headers, json=payload, timeout=timeout)
    data = resp.json()
    if resp.status_code >= 400:
        raise RuntimeError(f"OpenRouter error {resp.status_code}: {data}")
    choices = data.get("choices") or []
    content = (choices[0].get("message", {}).get("content", "") if choices else "").strip()
    return content


def anthropic_rewrite(*, model: str, system_prompt: str, problem_txt: str, solution_py: str, tests_py: str, timeout: float) -> str:
    try:
        from anthropic import Anthropic
    except Exception:
        raise RuntimeError("anthropic package not installed; pip install anthropic")
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError("ANTHROPIC_API_KEY not set")
    client = Anthropic(api_key=api_key)
    user_prompt = textwrap.dedent(
        f"""
        Problem Statement (original):
        {problem_txt}

        Python Solution:
        ```python
        {solution_py}
        ```

        Original Python Tests:
        ```python
        {tests_py}
        ```

        Requirements:
        1) Rewrite the problem statement to be precise, non-story-like, and unambiguous.
        2) Clearly list the test cases.
        3) Do not include any code in the output.
        """
    ).strip()
    msg = client.messages.create(
        model=model,
        max_tokens=800,
        temperature=1.0,
        system=system_prompt,
        messages=[{"role": "user", "content": user_prompt}],
        timeout=timeout,
    )
    parts = getattr(msg, "content", None) or []
    out = []
    for p in parts:
        txt = getattr(p, "text", None)
        if isinstance(txt, str):
            out.append(txt)
    return "\n".join(out).strip()


def process_one(src_dir: str, dst_root: str, provider: str, model: str, timeout: float, debug: bool=False) -> Tuple[str, bool, Optional[str]]:
    """Returns (problem_id, kept, error)"""
    problem_id = os.path.basename(src_dir)
    # Verify tests
    ok, log = run_tests(src_dir)
    if not ok:
        return problem_id, False, f"tests failed: {log.splitlines()[-1:] }"

    # Read files
    with open(os.path.join(src_dir, "problem.txt"), "r") as f:
        problem_txt = f.read()
    with open(os.path.join(src_dir, "solution.py"), "r") as f:
        solution_py = f.read()
    with open(os.path.join(src_dir, "tests.py"), "r") as f:
        tests_py = f.read()

    # Rewrite
    if provider == "noop":
        rewritten = problem_txt
    elif provider == "openrouter":
        rewritten = openrouter_rewrite(model=model, system_prompt=SYSTEM_PROMPT, problem_txt=problem_txt, solution_py=solution_py, tests_py=tests_py, timeout=timeout)
    elif provider == "anthropic":
        rewritten = anthropic_rewrite(model=model, system_prompt=SYSTEM_PROMPT, problem_txt=problem_txt, solution_py=solution_py, tests_py=tests_py, timeout=timeout)
    else:
        raise RuntimeError(f"Unknown provider: {provider}")

    # Write outputs
    dst_dir = os.path.join(dst_root, problem_id)
    os.makedirs(dst_dir, exist_ok=True)
    # Keep originals
    for name in ("problem.txt", "solution.py", "tests.py"):
        src = os.path.join(src_dir, name)
        if os.path.exists(src):
            with open(src, "r") as f:
                content = f.read()
            with open(os.path.join(dst_dir, name), "w") as g:
                g.write(content)
    # Formal rewrite
    with open(os.path.join(dst_dir, "problem_formal.txt"), "w") as f:
        f.write(rewritten.strip() + "\n")
    return problem_id, True, None


def main() -> None:
    args = parse_args()
    src_root = args.src
    dst_root = os.path.join(args.dst, "HumanEval_Stage0")
    os.makedirs(dst_root, exist_ok=True)

    problem_dirs = [os.path.join(src_root, d) for d in sorted(os.listdir(src_root)) if d.startswith("HumanEval_")]
    if args.max_problems:
        problem_dirs = problem_dirs[: args.max_problems]

    results = []
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = [ex.submit(process_one, p, dst_root, args.provider, args.model, args.request_timeout, args.debug) for p in problem_dirs]
        for fut in tqdm(as_completed(futs), total=len(futs), desc="Stage0 HumanEval"):
            results.append(fut.result())

    kept = sum(1 for _, ok, _ in results if ok)
    print(f"Kept (verified + formalized): {kept}/{len(problem_dirs)}")
    failed = [(pid, err) for pid, ok, err in results if not ok]
    if failed:
        print(f"Failed: {len(failed)}")
        for pid, err in failed[:10]:
            print(f"  {pid}: {err}")


if __name__ == "__main__":
    main()


