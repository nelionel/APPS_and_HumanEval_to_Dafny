from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Tuple, Any, List
from concurrent.futures import ThreadPoolExecutor, as_completed
try:
	from tqdm import tqdm  # type: ignore
except Exception:
	tqdm = None  # pragma: no cover


def _read(path: str) -> str:
	with open(path, "r") as f:
		return f.read()


def _write(path: str, text: str) -> None:
	os.makedirs(os.path.dirname(path), exist_ok=True)
	with open(path, "w") as f:
		f.write(text)


def _load_yaml(path: str) -> Dict[str, Any]:
	try:
		import yaml  # type: ignore
	except Exception:
		raise SystemExit("pyyaml not installed; pip install pyyaml")
	with open(path, "r") as f:
		return yaml.safe_load(f) or {}


def _run_py_tests(problem_dir: str, timeout_seconds: float | None = None) -> Tuple[bool, str]:
	try:
		# Use absolute cwd and invoke the script by name to avoid duplicating relative paths
		abs_cwd = os.path.abspath(problem_dir)
		test_path = os.path.join(abs_cwd, "tests.py")
		if not os.path.exists(test_path):
			return True, "no tests present"
		kwargs = {"cwd": abs_cwd, "capture_output": True, "text": True}
		if timeout_seconds and timeout_seconds > 0:
			kwargs["timeout"] = timeout_seconds
		cp = subprocess.run([sys.executable, "tests.py"], **kwargs)
		return cp.returncode == 0, (cp.stdout or "") + ("\n" + cp.stderr if cp.stderr else "")
	except Exception as e:
		return False, f"exception: {e}"


def _select_provider(name: str):
	"""Load provider client module by file path to avoid package import issues when run as a script."""
	import importlib.util
	from pathlib import Path as _Path
	name = (name or "anthropic").lower()
	scripts_dir = _Path(__file__).resolve().parents[2]  # .../scripts
	providers_dir = scripts_dir / "providers"
	module_map = {
		"anthropic": providers_dir / "anthropic_client.py",
		"openrouter": providers_dir / "openrouter_client.py",
		"noop": providers_dir / "noop_client.py",
	}
	path = module_map.get(name)
	if not path or not path.exists():
		raise SystemExit(f"Unknown or missing provider module for: {name}")
	spec = importlib.util.spec_from_file_location(f"provider_{name}", str(path))
	if spec is None or spec.loader is None:
		raise SystemExit(f"Failed to load provider: {name}")
	mod = importlib.util.module_from_spec(spec)
	spec.loader.exec_module(mod)  # type: ignore
	return mod


def _hash_text(text: str) -> str:
	import hashlib
	return hashlib.sha256(text.encode("utf-8", errors="ignore")).hexdigest()


def _load_prompts(prompts_dir: str) -> Tuple[str, str, str, str, str]:
	"""Load system and user prompts for refiner and verifier.

	Returns (refine_system, refine_user, verify_system, verify_user).
	System prompts are optional; fall back to empty strings if missing.
	"""
	refine_user = _read(os.path.join(prompts_dir, "refine.txt")).strip()
	verify_user_path = os.path.join(prompts_dir, "verify.txt")
	verify_user = _read(verify_user_path).strip() if os.path.exists(verify_user_path) else ""
	refine_system_path = os.path.join(prompts_dir, "refine.system.txt")
	verify_system_path = os.path.join(prompts_dir, "verify.system.txt")
	refine_feedback_path = os.path.join(prompts_dir, "refine.feedback.txt")
	refine_system = _read(refine_system_path).strip() if os.path.exists(refine_system_path) else ""
	verify_system = _read(verify_system_path).strip() if os.path.exists(verify_system_path) else ""
	refine_feedback = _read(refine_feedback_path).strip() if os.path.exists(refine_feedback_path) else ""
	return refine_system, refine_user, verify_system, verify_user, refine_feedback


def _refine_and_verify_once(
	provider_name: str,
	model: str,
	refine_system: str,
	refine_user_prompt: str,
	verify_system: str,
	verify_user_prompt: str,
	problem_txt: str,
	solution_py: str,
	tests_py: str,
	timeout: float,
	prev_refined: str = "",
	verifier_feedback: str = "",
	attempt_index: int = 1,
) -> Tuple[str, str, Dict[str, Any], str, str, str, Dict[str, Any]]:
	client = _select_provider(provider_name)
	# Refine (include conversational context when available)
	user_refine = refine_user_prompt.replace("{{PROBLEM}}", problem_txt).replace("{{SOLUTION}}", solution_py).replace("{{TESTS}}", tests_py)
	# Append structured feedback block when applicable
	if attempt_index > 1 and (prev_refined.strip() or verifier_feedback.strip()):
		try:
			feedback_tpl = _read(os.path.join(os.path.dirname(__file__), "prompts", "refine.feedback.txt"))
		except Exception:
			feedback_tpl = ""
		if feedback_tpl.strip():
			block = (
				feedback_tpl
				.replace("{{ATTEMPT_PREV}}", str(attempt_index - 1))
				.replace("{{PREV_REFINED}}", prev_refined.strip())
				.replace("{{VERIFIER_FEEDBACK}}", verifier_feedback.strip())
			)
		else:
			parts: List[str] = []
			if prev_refined.strip():
				parts.append(f"Previous refinement (attempt {attempt_index - 1}):\n{prev_refined.strip()}")
			if verifier_feedback.strip():
				parts.append("Verifier feedback from previous attempt:\n" + verifier_feedback.strip())
			block = "\n\n".join(["---"] + parts + ["---"]) if parts else ""
		if block:
			user_refine = user_refine + "\n\n" + block + "\n"
	refined, refine_tx, refine_usage = client.call(
		model,
		refine_system or "",
		user_refine,
		timeout=timeout,
		stage_label=f"STAGE 0 – Clean NL Rewrite (Attempt {attempt_index})",
	)
	cleaned = refined.strip()
	# Verify (optional)
	verdict = "UNKNOWN"
	verify_tx = ""
	verify_usage: Dict[str, Any] = {}
	verify_content = ""
	if verify_user_prompt.strip():
		user_verify = verify_user_prompt.replace("{{ORIGINAL}}", problem_txt).replace("{{REFINED}}", cleaned)
		v_content, v_tx, v_usage = client.call(
			model,
			verify_system or "",
			user_verify,
			timeout=timeout,
			stage_label=f"STAGE 0 – Equivalence Verification (Attempt {attempt_index})",
		)
		verify_tx = v_tx
		verify_usage = v_usage
		verify_content = v_content or ""
		first_line = v_content.splitlines()[0].strip().upper() if v_content.strip() else ""
		verdict = "TRUE" if first_line.startswith("TRUE") else ("FALSE" if first_line.startswith("FALSE") else "UNKNOWN")
	return cleaned, refine_tx, refine_usage, verdict, verify_content, verify_tx, verify_usage


def parse_args() -> argparse.Namespace:
	ap = argparse.ArgumentParser(description="Stage 0 runner: verify and formalize problem statements")
	# New, preferred single-dataset interface
	ap.add_argument("--src", type=str, required=False, help="Path to cleaned dataset root (APPS or HumanEval)")
	ap.add_argument("--dataset", type=str, choices=["APPS", "HumanEval"], required=False, help="Dataset name (if not inferable)")
	# Backward-compatible dual-source flags (deprecated)
	ap.add_argument("--src-apps", type=str, required=False)
	ap.add_argument("--src-he", type=str, required=False)
	# Common
	ap.add_argument("--results-root", type=str, required=True)
	# Make run-id optional; if omitted, auto-generate as run_<count>
	ap.add_argument("--run-id", type=str, required=False, default=None)
	ap.add_argument("--config", type=str, required=True)
	ap.add_argument("--only-ids", type=str, default=None)
	ap.add_argument("--max-problems", type=int, default=None)
	ap.add_argument("--workers", type=int, default=None)
	ap.add_argument("--refine-attempts", type=int, default=None)
	ap.add_argument("--verify-attempts", type=int, default=None)
	ap.add_argument("--simple", action="store_true")
	return ap.parse_args()


def _list_problem_dirs(root: str, prefix: str) -> List[str]:
	if not os.path.isdir(root):
		return []
	return [os.path.join(root, d) for d in sorted(os.listdir(root)) if d.startswith(prefix) and os.path.isdir(os.path.join(root, d))]


def _copy_inputs(dst_dir: str, src_dir: str) -> Tuple[str, str, str]:
	problem = _read(os.path.join(src_dir, "problem.txt"))
	solution = _read(os.path.join(src_dir, "solution.py"))
	tests = _read(os.path.join(src_dir, "tests.py")) if os.path.exists(os.path.join(src_dir, "tests.py")) else ""
	_write(os.path.join(dst_dir, "problem.txt"), problem)
	_write(os.path.join(dst_dir, "solution.py"), solution)
	if tests:
		_write(os.path.join(dst_dir, "tests.py"), tests)
	return problem, solution, tests


def main() -> None:
	args = parse_args()
	cfg = _load_yaml(args.config)
	provider = cfg.get("provider", "anthropic")
	model = cfg.get("model", "claude-sonnet-4-20250514")
	timeout = float(cfg.get("timeout_seconds", 60))
	workers = int(args.workers or cfg.get("workers", 10))
	refine_attempts = int(args.refine_attempts or cfg.get("refine_attempts", 1))
	verify_attempts = int(args.verify_attempts or cfg.get("verify_attempts", 1))
	prompts_dir = os.path.join(os.path.dirname(args.config), "prompts")
	refine_system, refine_prompt, verify_system, verify_prompt, refine_feedback_tpl = _load_prompts(prompts_dir)

	# Write stage outputs directly under results/<run-id>/ (drop legacy 'translation_efforts' segment)
	# Auto-generate run_id if not provided: run_<count of subfolders under results_root>
	def _auto_run_id(base: str) -> str:
		os.makedirs(base, exist_ok=True)
		try:
			entries = [d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d))]
		except FileNotFoundError:
			entries = []
		return f"run_{len(entries)}"

	run_id = args.run_id or _auto_run_id(args.results_root)
	results_root = os.path.join(args.results_root, run_id)
	os.makedirs(results_root, exist_ok=True)

	# Determine single dataset root and name
	dataset_root = None
	dataset_name = args.dataset
	if args.src:
		dataset_root = args.src
		if not dataset_name:
			# Infer from entries
			entries = [d for d in os.listdir(dataset_root) if os.path.isdir(os.path.join(dataset_root, d))]
			if any(e.startswith("APPS_") for e in entries):
				dataset_name = "APPS"
			elif any(e.startswith("HumanEval_") for e in entries):
				dataset_name = "HumanEval"
			else:
				raise SystemExit("Unable to infer dataset name from --src; specify --dataset APPS or HumanEval")
	else:
		# Back-compat: if only one of the dual sources is provided, use it
		if args.src_apps and not args.src_he:
			dataset_root = args.src_apps
			dataset_name = dataset_name or "APPS"
		elif args.src_he and not args.src_apps:
			dataset_root = args.src_he
			dataset_name = dataset_name or "HumanEval"
		else:
			raise SystemExit("Provide --src (preferred) or exactly one of --src-apps/--src-he")

	# List problem dirs
	dirs = _list_problem_dirs(dataset_root, f"{dataset_name}_")
	if args.only_ids:
		allow = set([s.strip() for s in args.only_ids.split(",") if s.strip()])
		dirs = [p for p in dirs if os.path.basename(p) in allow]
	if args.max_problems is not None:
		dirs = dirs[: int(args.max_problems)]

	from datetime import datetime, timezone

	def process_one(dataset: str, src_dir: str) -> Tuple[str, bool, str | None, Dict[str, Any]]:
		prob_id = os.path.basename(src_dir)
		base = os.path.join(results_root, dataset, prob_id, "stage_0")
		os.makedirs(base, exist_ok=True)
		# Copy inputs
		problem_txt, solution_py, tests_py = _copy_inputs(base, src_dir)
		# Run tests with timeout (half of model timeout by default)
		try:
			pytest_timeout = max(5.0, float(timeout) / 2.0)
		except Exception:
			pytest_timeout = 30.0
		passed, log = _run_py_tests(base, timeout_seconds=pytest_timeout)
		# Simple mode: only test pass, copy problem_clean = problem.txt, skip LLMs
		if args.simple:
			_write(os.path.join(base, "problem_clean.txt"), (problem_txt or "").strip() + "\n")
			readiness: Dict[str, Any] = {
				"qualified_for_next_stage": bool(passed),
				"qualified_for_stage_1": bool(passed),
				"qualified_for_stage_0": bool(passed),
				"compilation_pass": bool(passed),
				"verifier_pass": True,
			}
			if log:
				snippet = log.strip()
				if len(snippet) > 1000:
					snippet = snippet[:1000] + "..."
				readiness["compilation_log_snippet"] = snippet
			_write(os.path.join(base, "stage_readiness.jsonl"), json.dumps(readiness) + "\n")
			# Meta and provenance
			meta = {
				"stage": "stage_0",
				"provider": provider,
				"model": model,
				"prompt_hashes": {
					"refine": _hash_text(refine_prompt),
					"verify": _hash_text(verify_prompt or ""),
				},
			}
			_write(os.path.join(base, "meta.json"), json.dumps(meta, indent=2) + "\n")
			from datetime import datetime, timezone
			provenance = {
				"dataset": dataset,
				"source_problem_dir": src_dir,
				"run_id": run_id,
				"provider": provider,
				"model": model,
				"config_path": args.config,
				"timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
			}
			_write(os.path.join(base, "input_provenance.json"), json.dumps(provenance, indent=2) + "\n")
			return prob_id, bool(passed), None, {"passed": passed, "verifier_pass": True}
		# Refine + verify with conversational attempts
		refine_tx_lines: List[str] = []
		verdict = "UNKNOWN"
		verify_tx = ""
		refine_usage: Dict[str, Any] = {}
		verify_usage: Dict[str, Any] = {}
		cleaned = ""
		prev_refined = ""
		verifier_feedback = ""
		tokens_used = 0
		# Header: one system section at the top
		sep = "=" * 50
		refine_tx_lines.append(sep)
		refine_tx_lines.append("STAGE 0 – Clean NL Rewrite (Conversational Transcript)")
		refine_tx_lines.append(sep)
		refine_tx_lines.append("\n=== SYSTEM ===\n" + (refine_system or "").strip())
		for r_attempt in range(1, max(1, refine_attempts) + 1):
			# Build true multi-turn messages for the refiner
			refine_messages: List[Dict[str, str]] = []
			first_user = refine_prompt.replace("{{PROBLEM}}", problem_txt).replace("{{SOLUTION}}", solution_py).replace("{{TESTS}}", tests_py)
			refine_messages.append({"role": "user", "content": first_user})
			# Append to transcript in our custom format
			refine_tx_lines.append(f"\n=== REFINEMENT (Attempt {r_attempt}) ===")
			refine_tx_lines.append("\n[USER]\n" + first_user.strip())
			if r_attempt > 1:
				# previous assistant message
				if prev_refined.strip():
					refine_messages.append({"role": "assistant", "content": prev_refined.strip()})
					refine_tx_lines.append("\n[ASSISTANT – previous refinement]\n" + prev_refined.strip())
				# verifier feedback as a new user turn, via template if available
				if verifier_feedback.strip():
					if refine_feedback_tpl.strip():
						vf = (
							refine_feedback_tpl
							.replace("{{ATTEMPT_PREV}}", str(r_attempt - 1))
							.replace("{{PREV_REFINED}}", prev_refined.strip())
							.replace("{{VERIFIER_FEEDBACK}}", verifier_feedback.strip())
						)
						refine_messages.append({"role": "user", "content": vf})
						refine_tx_lines.append("\n[USER – verifier feedback]\n" + vf.strip())
					else:
						refine_messages.append({"role": "user", "content": "Verifier feedback:\n" + verifier_feedback.strip()})
						refine_tx_lines.append("\n[USER – verifier feedback]\n" + verifier_feedback.strip())

			# Call provider with messages
			client = _select_provider(provider)
			try:
				raw_refine, _r_tx, r_usage = client.call_messages(model, refine_system or "", refine_messages, timeout=timeout, stage_label=f"STAGE 0 – Clean NL Rewrite (Attempt {r_attempt})")
			except Exception as e:
				raw_refine, r_usage = "", {"error": str(e)}
			cleaned = (raw_refine or "").strip()
			refine_usage = r_usage
			refine_tx_lines.append("\n[ASSISTANT – refiner response]\n" + cleaned)

			# Verify
			if not verify_prompt.strip():
				verdict = "TRUE"
				break
			v_user = verify_prompt.replace("{{ORIGINAL}}", problem_txt).replace("{{REFINED}}", cleaned)
			# Also include this constructed input in the refiner transcript, not as a conversation but as an input snapshot
			refine_tx_lines.append(f"\n====== VERIFIER INPUT (Attempt {r_attempt}) ======\n" + v_user)
			verify_messages = [{"role": "user", "content": v_user}]
			try:
				raw_ver, _v_tx, v_usage = client.call_messages(model, verify_system or "", verify_messages, timeout=timeout, stage_label=f"STAGE 0 – Equivalence Verification (Attempt {r_attempt})")
			except Exception as e:
				raw_ver, v_usage = "", {"error": str(e)}
			verify_usage = v_usage
			first_line = (raw_ver or "").splitlines()[0].strip().upper() if (raw_ver or "").strip() else ""
			verdict = "TRUE" if first_line.startswith("TRUE") else ("FALSE" if first_line.startswith("FALSE") else "UNKNOWN")
			if verdict == "TRUE":
				break
			# else continue with conversation state
			prev_refined = cleaned
			verifier_feedback = raw_ver or ""
			# track token budget if available
			try:
				if r_usage.get("input_tokens_used") is not None:
					tokens_used += int(r_usage.get("input_tokens_used") or 0)
			except Exception:
				pass
			# If no verify prompt, treat as pass
			if not verify_prompt.strip():
				verdict = "TRUE"
				break
			# Verify attempts already computed above
			try:
				if v_usage.get("input_tokens_used") is not None:
					tokens_used += int(v_usage.get("input_tokens_used") or 0)
			except Exception:
				pass
			if verdict == "TRUE":
				break
			# else continue next refine attempt with conversational context
			# stop if token budget exceeded (optional config key)
			try:
				max_tokens_cfg = int(cfg.get("max_input_tokens", 0) or 0)
			except Exception:
				max_tokens_cfg = 0
			if max_tokens_cfg and tokens_used >= max_tokens_cfg:
				break
		_write(os.path.join(base, "problem_clean.txt"), (cleaned or "").strip() + "\n")
		# Write custom transcripts
		if refine_tx_lines:
			_write(os.path.join(base, "other_files", "task_refinement_transcript.txt"), "\n".join(refine_tx_lines))
		# Verifier transcript: list attempts, non-conversational
		try:
			verify_log_lines: List[str] = []
			for attempt_idx in range(1, min(refine_attempts, 9999) + 1):
				# This is a placeholder; we only have last v_user/raw_ver in-scope. For clarity, we log the last attempt.
				pass
			# Log last attempt input/output for verifier
			if 'v_user' in locals() and 'raw_ver' in locals():
				verify_log_lines.append("Attempt: last")
				verify_log_lines.append("SYSTEM:\n" + (verify_system or "").strip())
				verify_log_lines.append("USER:\n" + (v_user or "").strip())
				verify_log_lines.append("RESPONSE:\n" + (raw_ver or "").strip())
			if verify_log_lines:
				_write(os.path.join(base, "other_files", "verify_refinement_transcript.txt"), "\n\n".join(verify_log_lines) + "\n")
		except Exception:
			pass
		# Verification verdict logging removed (was written to other_files/verification.txt)
		# Meta and readiness
		meta = {
			"stage": "stage_0",
			"provider": provider,
			"model": model,
			"prompt_hashes": {
				"refine": _hash_text(refine_prompt),
				"verify": _hash_text(verify_prompt or ""),
			},
		}
		_write(os.path.join(base, "meta.json"), json.dumps(meta, indent=2) + "\n")
		verifier_pass = (verdict == "TRUE") if verify_prompt.strip() else True
		readiness: Dict[str, Any] = {
			"qualified_for_next_stage": bool(passed and verifier_pass),
			"qualified_for_stage_1": bool(passed and verifier_pass),
			"qualified_for_stage_0": bool(passed and verifier_pass),
			"compilation_pass": bool(passed),
			"verifier_pass": bool(verifier_pass),
		}
		if log:
			snippet = log.strip()
			if len(snippet) > 1000:
				snippet = snippet[:1000] + "..."
			readiness["compilation_log_snippet"] = snippet
		_write(os.path.join(base, "stage_readiness.jsonl"), json.dumps(readiness) + "\n")
		# Provenance
		provenance = {
			"dataset": dataset,
			"source_problem_dir": src_dir,
			"run_id": run_id,
			"provider": provider,
			"model": model,
			"config_path": args.config,
			"timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
		}
		_write(os.path.join(base, "input_provenance.json"), json.dumps(provenance, indent=2) + "\n")
		return prob_id, readiness["qualified_for_next_stage"], None, {"passed": passed, "verifier_pass": verifier_pass}

	# Process datasets
	results: List[Tuple[str, bool, str | None, Dict[str, Any]]] = []
	bar = tqdm(total=len(dirs), desc=f"Stage 0 {dataset_name}") if tqdm else None
	with ThreadPoolExecutor(max_workers=max(1, workers)) as ex:
		futs = [ex.submit(process_one, dataset_name, src_dir) for src_dir in dirs]
		for fut in as_completed(futs):
			try:
				results.append(fut.result())
			except Exception as e:
				# Record a synthetic failure entry for robustness
				results.append(("unknown", False, str(e), {"passed": False, "verifier_pass": False}))
			if bar:
				bar.update(1)
	if bar:
		bar.close()

	# Write dataset pass/fail summaries
	def write_pass_fail(dataset_root: str, ids: List[str], details: Dict[str, Dict[str, Any]]) -> None:
		passed = []
		failed_lines = []
		for pid in sorted(ids):
			info = details.get(pid)
			if not info:
				failed_lines.append(f"{pid}\tmissing_stage_0_readiness")
				continue
			if info.get("passed") and info.get("verifier_pass", True):
				passed.append(pid)
			else:
				reasons = []
				if not info.get("passed"):
					reasons.append("python_compilation_or_tests_failed")
				if not info.get("verifier_pass", True):
					reasons.append("verifier_false")
				failed_lines.append(f"{pid}\t{'; '.join(reasons) if reasons else 'unspecified'}")
		_write(os.path.join(dataset_root, "stage_0_passed.txt"), "\n".join(passed) + ("\n" if passed else ""))
		_write(os.path.join(dataset_root, "stage_0_failed.txt"), "\n".join(failed_lines) + ("\n" if failed_lines else ""))

	ids = [os.path.basename(p) for p in dirs]
	details = {pid: info for pid, ok, _err, info in results if pid in ids}
	write_pass_fail(os.path.join(results_root, dataset_name), ids, details)

	# Console summary for operator feedback
	try:
		total = len(ids)
		qualified = sum(1 for pid in ids if (details.get(pid) or {}).get("passed") and (details.get(pid) or {}).get("verifier_pass", True))
		print(f"Stage 0 completed: {qualified}/{total} qualified for next stage → {os.path.join(results_root, dataset_name)}")
	except Exception:
		pass


if __name__ == "__main__":
	main()


