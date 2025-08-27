from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Any, Dict, List, Optional, Tuple
try:
	from tqdm import tqdm  # type: ignore
except Exception:
	tqdm = None  # pragma: no cover


def _load_yaml(path: str) -> Dict[str, Any]:
	try:
		import yaml  # type: ignore
	except Exception:
		raise SystemExit("pyyaml not installed; pip install pyyaml")
	with open(path, "r") as f:
		return yaml.safe_load(f) or {}


def _read(path: str) -> str:
	with open(path, "r") as f:
		return f.read()


def _write(path: str, content: str) -> None:
	os.makedirs(os.path.dirname(path), exist_ok=True)
	with open(path, "w") as f:
		f.write(content)


def _list_problems(te_root: str, datasets: List[str]) -> List[Tuple[str, str]]:
	problems: List[Tuple[str, str]] = []
	for ds in datasets:
		ds_dir = os.path.join(te_root, ds)
		if not os.path.isdir(ds_dir):
			continue
		for pid in sorted(os.listdir(ds_dir)):
			stage1_dir = os.path.join(ds_dir, pid, "stage_1")
			stage0_dir = os.path.join(ds_dir, pid, "stage_0")
			if os.path.isdir(stage1_dir) and os.path.isdir(stage0_dir):
				problems.append((ds, pid))
	return problems


def _extract_dafny(text: str) -> str:
	if not text:
		return ""
	m = re.search(r"```dafny\s*([\s\S]*?)```", text, flags=re.IGNORECASE)
	if m:
		return m.group(1).strip()
	m = re.search(r"```\s*([\s\S]*?)```", text)
	if m:
		return m.group(1).strip()
	# Heuristic fallback
	lines = text.splitlines()
	buf: List[str] = []
	in_code = False
	for ln in lines:
		if any(k in ln for k in ("method ", "function ", "ensures", "requires")):
			in_code = True
		if in_code:
			buf.append(ln)
	return "\n".join(buf).strip()


def _run_dafny_build(code: str, workdir: str, timeout: float) -> Tuple[bool, str, str, Optional[int]]:
	"""Write code to solution_build.dfy and run `dafny build --no-verify`."""
	os.makedirs(workdir, exist_ok=True)
	path = os.path.join(workdir, "solution_build.dfy")
	_write(path, code)
	cmd = ["dafny", "build", "--no-verify", os.path.basename(path)]
	try:
		cp = subprocess.run(cmd, cwd=workdir, capture_output=True, text=True, timeout=timeout)
		ok = (cp.returncode == 0)
		return ok, cp.stdout or "", cp.stderr or "", cp.returncode
	except Exception as e:
		return False, "", f"exception: {e}", None


def _parse_judge_response(text: str) -> Tuple[Optional[bool], str]:
	if not text:
		return None, ""
	lc = text.upper()
	has_ok = "THE SCRIPT HAS PROPER SPECS" in lc
	has_bad = "THE SCRIPT HAD NOT A PROPER SPEC" in lc
	verdict = (True if has_ok else (False if has_bad else None))
	code = _extract_dafny(text)
	return verdict, code



def _load_prompts(prompts_dir: str) -> Tuple[str, str, str, str]:
	"""Load Stage 2 prompts using 'formalizer' and 'judge' naming.

	Returns (gen_system, gen_user, ver_system, ver_user). Falls back to old names or embedded text.
	"""
	# Preferred names
	gen_sys_path = os.path.join(prompts_dir, "formalizer_system.txt")
	gen_user_path = os.path.join(prompts_dir, "formalizer_user.txt")
	ver_sys_path = os.path.join(prompts_dir, "judge_system.txt")
	ver_user_path = os.path.join(prompts_dir, "judge_user.txt")

	# Back-compat names
	old_sys_path = os.path.join(prompts_dir, "spec_system.txt")
	old_user_path = os.path.join(prompts_dir, "spec_user.txt")
	old_judge_user = os.path.join(prompts_dir, "judge_user.txt")

	gen_system = _read(gen_sys_path).strip() if os.path.exists(gen_sys_path) else (_read(old_sys_path).strip() if os.path.exists(old_sys_path) else "")
	gen_user = _read(gen_user_path).strip() if os.path.exists(gen_user_path) else (_read(old_user_path).strip() if os.path.exists(old_user_path) else "")
	ver_system = _read(ver_sys_path).strip() if os.path.exists(ver_sys_path) else gen_system
	ver_user = _read(ver_user_path).strip() if os.path.exists(ver_user_path) else (_read(old_judge_user).strip() if os.path.exists(old_judge_user) else "")

	if not (gen_system and gen_user):
		# Fallback to embedded copy from legacy
		gen_system = (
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
		gen_user = (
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
	if not ver_user:
		ver_user = (
			"Act as an adversarial verifier. If the specifications are incomplete or too weak, you MUST return \"THE SCRIPT HAD NOT A PROPER SPEC\". "
			"Otherwise return \"THE SCRIPT HAS PROPER SPECS\". Then provide the complete Dafny code.\n\n"
			"**Python Function:**\n````python\n{python_code}\n````\n\n"
			"**Current Dafny Code (with specifications):**\n````dafny\n{dafny_code}\n````\n\n"
			"Additional context (cleaned problem statement):\n{problem_clean}\n"
		)
	if not ver_system:
		ver_system = gen_system
	return gen_system, gen_user, ver_system, ver_user


def _provider_call(provider: str, model: str, system: str, user: str, timeout: float, stage_label: str) -> Tuple[str, str, Dict[str, Any]]:
	# Load client dynamically to avoid package import issues
	import importlib.util
	from pathlib import Path as _Path
	scripts_dir = _Path(__file__).resolve().parents[2]
	providers_dir = scripts_dir / "providers"
	name = provider.lower()
	module_map = {
		"anthropic": providers_dir / "anthropic_client.py",
		"openrouter": providers_dir / "openrouter_client.py",
		"noop": providers_dir / "noop_client.py",
	}
	path = module_map.get(name)
	if not path or not path.exists():
		raise SystemExit(f"Unknown provider: {provider}")
	spec = importlib.util.spec_from_file_location(f"provider_{name}", str(path))
	mod = importlib.util.module_from_spec(spec)  # type: ignore
	spec.loader.exec_module(mod)  # type: ignore
	return mod.call(model, system, user, timeout=timeout, stage_label=stage_label)  # type: ignore


def parse_args() -> argparse.Namespace:
	ap = argparse.ArgumentParser(description="Stage 2: Formal spec distillation and adversarial verification")
	ap.add_argument("--results-root", required=True)
	# Allow direct override of root for existing runs; otherwise use results-root and run-id
	ap.add_argument("--te-root", required=False, default=None)
	ap.add_argument("--run-id", required=False, default=None)
	ap.add_argument("--config", required=True)
	ap.add_argument("--only-ids", default=None)
	ap.add_argument("--datasets", default="APPS,HumanEval")
	ap.add_argument("--workers", type=int, default=None)
	ap.add_argument("--attempts", type=int, default=None)
	return ap.parse_args()


def main() -> None:
	args = parse_args()
	cfg = _load_yaml(args.config)
	provider = cfg.get("provider", "anthropic")
	model = cfg.get("model", "claude-sonnet-4-20250514")
	timeout = float(cfg.get("timeout_seconds", 120))
	workers = int(args.workers or cfg.get("workers", 10))
	attempts = int(args.attempts or cfg.get("attempts", 3))

	# Support new layout (results/<run-id>/...) and legacy (results/<run-id>/translation_efforts/...)
	# Determine root folder
	if args.te_root:
		te_root = args.te_root
	else:
		if not args.run_id:
			raise SystemExit("Provide --run-id or --te-root for stage 2")
		te_root = os.path.join(args.results_root, args.run_id)
		legacy_root = os.path.join(args.results_root, args.run_id, "translation_efforts")
		if not os.path.isdir(te_root) and os.path.isdir(legacy_root):
			te_root = legacy_root
	datasets = [s.strip() for s in (args.datasets or "").split(",") if s.strip()]
	problems = _list_problems(te_root, datasets)
	if args.only_ids:
		allow = set([s.strip() for s in args.only_ids.split(",") if s.strip()])
		problems = [(ds, pid) for (ds, pid) in problems if pid in allow]

	# Load prompts
	prompts_dir = os.path.join(os.path.dirname(args.config), "prompts")
	gen_system, gen_user, ver_system, ver_user = _load_prompts(prompts_dir)

	def process_one(ds: str, pid: str) -> Tuple[str, str, bool, Optional[str]]:
		base0 = os.path.join(te_root, ds, pid, "stage_0")
		base1 = os.path.join(te_root, ds, pid, "stage_1")
		out2 = os.path.join(te_root, ds, pid, "stage_2")
		os.makedirs(os.path.join(out2, "other_files"), exist_ok=True)

		problem_clean = _read(os.path.join(base0, "problem_clean.txt")) if os.path.exists(os.path.join(base0, "problem_clean.txt")) else _read(os.path.join(base0, "problem.txt"))
		python_solution = _read(os.path.join(base0, "solution.py")) if os.path.exists(os.path.join(base0, "solution.py")) else ""
		dfy_path = os.path.join(base1, "solution_passing.dfy")
		if not os.path.exists(dfy_path):
			dfy_path = os.path.join(base1, "solution.dfy")
		current_code = _read(dfy_path) if os.path.exists(dfy_path) else ""

		attempt_transcripts: List[str] = []
		judge_transcripts: List[str] = []
		total_usage: Dict[str, Any] = {"input_tokens_used": 0, "output_tokens_used": 0, "max_tokens": 4096, "thinking_budget_tokens": 1024}
		final_verdict: Dict[str, Any] = {"has_proper_specs": None, "notes": None}
		judge_feedback_phrase = ""
		judge_code_snippet = ""
		prev_compile_ok: Optional[bool] = None
		prev_compile_snippet = ""

		for attempt in range(1, max(1, attempts) + 1):
			extras: List[str] = [f"This is attempt {attempt} to improve the specifications."]
			if problem_clean:
				extras.append("Additional context (cleaned problem statement) is provided at the end.")
			if judge_feedback_phrase:
				extras.append(f"Previous adversarial judge decision: {judge_feedback_phrase}.")
			if judge_code_snippet:
				extras.append("The previous judge also produced this complete Dafny code; consider its specifications as a reference:")
				extras.append("```dafny\n" + judge_code_snippet + "\n```")
			if prev_compile_ok is not None:
				extras.append(f"Previous compilation: {'PASSED' if prev_compile_ok else 'FAILED'}.")
				if prev_compile_ok is False and prev_compile_snippet:
					extras.append("Compiler output snippet (previous attempt):")
					extras.append("```\n" + prev_compile_snippet + "\n```")
			attempt_context = "\n\n".join(extras) + ("\n\n" + problem_clean if problem_clean else "")

			user_prompt = gen_user.format(python_code=python_solution, dafny_code=current_code, attempt_context=attempt_context)
			raw, transcript, usage = _provider_call(provider, model, gen_system, user_prompt, timeout, stage_label=f"STAGE 2 – Spec Distillation (Attempt {attempt})")
			attempt_transcripts.append(transcript)
			for k in ("input_tokens_used", "output_tokens_used"):
				if usage.get(k) is not None:
					total_usage[k] = (total_usage.get(k) or 0) + (usage.get(k) or 0)

			improved_code = _extract_dafny(raw) or current_code
			ok, bout, berr, _ = _run_dafny_build(improved_code, out2, timeout)
			snippet = ((bout or "") + "\n" + (berr or "")).strip()
			if len(snippet) > 2000:
				snippet = snippet[:2000] + "..."

			adv_user = ver_user.format(python_code=python_solution, dafny_code=improved_code, problem_clean=problem_clean)
			adv_raw, adv_transcript, adv_usage = _provider_call(provider, model, ver_system, adv_user, timeout, stage_label=f"STAGE 2 – Adversarial Validation (Attempt {attempt})")
			judge_transcripts.append(adv_transcript)
			verdict, judge_code = _parse_judge_response(adv_raw)

			if ok and verdict is True:
				current_code = improved_code
				final_verdict["has_proper_specs"] = True
				break

			# Prepare feedback for next attempt
			current_code = improved_code
			judge_feedback_phrase = "THE SCRIPT HAS PROPER SPECS" if verdict is True else ("THE SCRIPT HAD NOT A PROPER SPEC" if verdict is False else "UNKNOWN")
			judge_code_snippet = judge_code or ""
			prev_compile_ok = ok
			prev_compile_snippet = snippet

		# Persist outputs
		_write(os.path.join(out2, "other_files", "spec_validation_transcript.txt"), "\n\n".join(attempt_transcripts))
		_write(os.path.join(out2, "other_files", "spec_adversarial_transcript.txt"), "\n\n".join(judge_transcripts))
		_write(os.path.join(out2, "solution_with_specs.dfy"), current_code)
		if final_verdict["has_proper_specs"] is None:
			# Final judge pass if none decided
			adv_user_final = ver_user.format(python_code=python_solution, dafny_code=current_code, problem_clean=problem_clean)
			adv_raw, adv_transcript, _ = _provider_call(provider, model, ver_system, adv_user_final, timeout, stage_label="STAGE 2 – Adversarial Validation (Final)")
			judge_transcripts.append(adv_transcript)
			verdict, _ = _parse_judge_response(adv_raw)
			final_verdict["has_proper_specs"] = (True if verdict is True else (False if verdict is False else None))

		# Meta and verdict
		meta = {
			"stage": "stage_2",
			"provider": provider,
			"model": model,
			"model_budgets": {
				"max_tokens": 4096,
				"thinking_budget_tokens": 1024,
			},
			"spec_validation_budget": {
				"input_tokens_used": total_usage.get("input_tokens_used"),
				"output_tokens_used": total_usage.get("output_tokens_used"),
				"max_tokens": 4096,
				"thinking_budget_tokens": 1024,
			},
		}
		_write(os.path.join(out2, "meta.json"), json.dumps(meta, indent=2) + "\n")
		final_verdict["attempts_spec"] = int(len(attempt_transcripts))
		final_verdict["attempts_judge"] = int(len(judge_transcripts))
		_write(os.path.join(out2, "adversarial_verdict.jsonl"), json.dumps(final_verdict) + "\n")
		return ds, pid, bool(final_verdict.get("has_proper_specs") is True), None

	# Parallel execution
	results: List[Tuple[str, str, bool, Optional[str]]] = []
	with ThreadPoolExecutor(max_workers=max(1, workers)) as ex:
		futs = [ex.submit(process_one, ds, pid) for (ds, pid) in problems]
		for fut in as_completed(futs):
			results.append(fut.result())

	# Summarize and write per-dataset pass/fail lists
	per_dataset: Dict[str, Dict[str, bool]] = {}
	for ds, pid, passed, _ in results:
		per_dataset.setdefault(ds, {})[pid] = bool(passed)
	qualified = sum(1 for _ds in per_dataset for _pid, ok in per_dataset[_ds].items() if ok)
	total = sum(len(per_dataset[_ds]) for _ds in per_dataset)
	print(f"Stage 2 completed: {qualified}/{total} with proper specs")
	for ds in datasets:
		dir_ds = os.path.join(te_root, ds)
		mapping = per_dataset.get(ds, {})
		passed_ids = sorted([pid for pid, ok in mapping.items() if ok])
		failed_ids = sorted([pid for pid, ok in mapping.items() if not ok])
		try:
			_write(os.path.join(dir_ds, "stage_2_passed.txt"), "\n".join(passed_ids) + ("\n" if passed_ids else ""))
			_write(os.path.join(dir_ds, "stage_2_failed.txt"), "\n".join(failed_ids) + ("\n" if failed_ids else ""))
		except Exception:
			pass


if __name__ == "__main__":
	main()


