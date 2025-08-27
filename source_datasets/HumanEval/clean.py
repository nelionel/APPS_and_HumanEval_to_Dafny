from __future__ import annotations

import os
import sys
import json
import subprocess
from pathlib import Path
import argparse
import gzip
import argparse


def parse_args() -> argparse.Namespace:
	p = argparse.ArgumentParser(description="Export HumanEval to _export/{problems,failed_problems} and build clean_datasets/HumanEval")
	p.add_argument("--max-problems", type=int, default=None, help="Optional cap on number of problems to convert")
	p.add_argument("--start", type=int, default=0, help="Optional start index in the jsonl stream")
	return p.parse_args()


def _stream_jsonl(filename: str):
	try:
		from human_eval.data import stream_jsonl as _he_stream_jsonl  # type: ignore
		for obj in _he_stream_jsonl(filename):
			yield obj
	except Exception:
		if filename.endswith(".gz"):
			with open(filename, "rb") as gzfp:
				with gzip.open(gzfp, 'rt') as fp:
					for line in fp:
						if line.strip():
							yield json.loads(line)
		else:
			with open(filename, "r") as fp:
				for line in fp:
					if line.strip():
						yield json.loads(line)


def _find_first_function_name(py_file: Path) -> str | None:
	try:
		import ast
		with open(py_file, "r") as f:
			tree = ast.parse(f.read(), filename=str(py_file))
		for node in tree.body:
			if isinstance(node, ast.FunctionDef):
				return node.name
	except Exception:
		return None
	return None


def _merge_prompt_with_canonical(prompt: str, canonical: str) -> str:
	"""Combine HumanEval prompt (contains def + docstring + placeholder) with
	canonical_solution (typically the function body) into a complete Python file.

	We replace the first placeholder line whose stripped content is either 'pass' or '...'
	with the canonical solution, preserving indentation.
	"""
	if not prompt:
		return canonical or ""
	if not canonical:
		return prompt
	lines = prompt.splitlines()
	placeholder_idx = -1
	indent = ""
	for i, line in enumerate(lines):
		strip = line.strip()
		if strip in ("pass", "..."):
			placeholder_idx = i
			indent = line[: len(line) - len(line.lstrip(" \t"))]
			break
	if placeholder_idx == -1:
		# Fallback: append canonical at end of prompt
		merged = prompt.rstrip("\n") + "\n\n" + canonical.strip("\n") + "\n"
		return merged
	# Indent canonical body under function indent
	canonical_body = canonical.strip("\n")
	indented_body = (indent + canonical_body.replace("\n", "\n" + indent)) if canonical_body else ""
	new_lines = lines[:placeholder_idx] + [indented_body] + lines[placeholder_idx + 1 :]
	return "\n".join(new_lines) + ("\n" if not new_lines[-1].endswith("\n") else "")


def _verify_problem(problem_dir: Path) -> tuple[bool, str]:
	# Create a small runner that imports tests and model_solution and calls check()
	func_name = _find_first_function_name(problem_dir / "model_solution.py") or "candidate"
	reason = ""
	runner = "\n".join([
		"import sys, importlib, traceback",
		"import os",
		"import importlib.util as _il",
		"sys.path.insert(0, '.')",
		f"sol_spec = _il.spec_from_file_location('model_solution', '{(problem_dir / 'model_solution.py').as_posix()}')",
		"sol = _il.module_from_spec(sol_spec); sol_spec.loader.exec_module(sol)",
		f"tests_spec = _il.spec_from_file_location('tests', '{(problem_dir / 'tests.py').as_posix()}')",
		"tests = _il.module_from_spec(tests_spec); tests_spec.loader.exec_module(tests)",
		"try:",
		f"    candidate = getattr(sol, {func_name!r})",
		"    if not hasattr(tests, 'check'):",
		"        print('NO_CHECK');",
		"        raise SystemExit(2)",
		"    tests.check(candidate)",
		"    print('OK')",
		"except SystemExit as e:",
		"    raise",
		"except Exception:",
		"    traceback.print_exc()",
		"    raise SystemExit(1)",
	])
	proc = subprocess.run([sys.executable, "-c", runner], cwd=problem_dir, capture_output=True, text=True)
	if proc.returncode == 0:
		return True, ""
	if "NO_CHECK" in (proc.stdout + proc.stderr):
		reason = "no_check"
	else:
		reason = "test_failed"
	return False, reason


def main() -> None:
	args = parse_args()
	repo_root = Path(__file__).resolve().parents[3]
	scripts_dir = repo_root / "Translate_to_Dafny" / "scripts"
	builder = scripts_dir / "build_input_datasets.py"
	if not builder.exists():
		raise SystemExit(f"Missing builder at {builder}")

	# HumanEval data file (raw benchmark format)
	data_file = Path(__file__).resolve().parent / "data" / "HumanEval.jsonl.gz"
	if not data_file.exists():
		raise SystemExit(f"Expected HumanEval.jsonl.gz at {data_file}")

	# Prepare _export layout mirroring APPS: problems/ and failed_problems/
	export_root = Path(__file__).resolve().parent / "_export"
	problems_dir = export_root / "problems"
	failed_dir = export_root / "failed_problems"
	import shutil as _shutil
	# Clean previous export for idempotency
	if problems_dir.exists():
		for d in problems_dir.iterdir():
			if d.is_dir():
				_shutil.rmtree(d, ignore_errors=True)
	else:
		problems_dir.mkdir(parents=True, exist_ok=True)
	if failed_dir.exists():
		for d in failed_dir.iterdir():
			if d.is_dir():
				_shutil.rmtree(d, ignore_errors=True)
	else:
		failed_dir.mkdir(parents=True, exist_ok=True)

	# Export from jsonl to problems/, then verify and relocate failures
	count = 0
	idx = 0
	for task in _stream_jsonl(str(data_file)):
		if idx < int(args.start):
			idx += 1
			continue
		raw_tid = str(task.get("task_id", count))
		idx_str = raw_tid.split("/")[-1]
		pid = f"HumanEval_{idx_str}"
		pdir = problems_dir / pid
		pdir.mkdir(parents=True, exist_ok=True)
		prompt_text = task.get("prompt", "")
		canonical_text = task.get("canonical_solution", "")
		merged_solution = _merge_prompt_with_canonical(prompt_text, canonical_text)
		(pdir / "problem_statement.txt").write_text(prompt_text)
		(pdir / "model_solution.py").write_text(merged_solution)
		(pdir / "tests.py").write_text(task.get("test", ""))
		# Verify
		ok, reason = _verify_problem(pdir)
		if not ok:
			# Move under failed_problems and annotate with reason marker file
			dst = failed_dir / pid
			if dst.exists():
				_shutil.rmtree(dst, ignore_errors=True)
			_shutil.move(str(pdir), str(dst))
			try:
				(dst / "REASON.txt").write_text(reason)
			except Exception:
				pass
			else:
				pass
		count += 1
		idx += 1
		if args.max_problems is not None and count >= int(args.max_problems):
			break

	# Write export summaries
	(n_ok, n_failed) = (
		len([d for d in problems_dir.iterdir() if d.is_dir()]) if problems_dir.exists() else 0,
		len([d for d in failed_dir.iterdir() if d.is_dir()]) if failed_dir.exists() else 0,
	)
	with open(export_root / "summary.txt", "w") as f:
		f.write("dataset: HumanEval\n")
		f.write(f"exported_ok: {n_ok}\n")
		f.write(f"failed: {n_failed}\n")
		f.write(f"total_processed: {n_ok + n_failed}\n")
	# Failed details summary
	if failed_dir.exists():
		lines = []
		for d in sorted([p for p in failed_dir.iterdir() if p.is_dir()], key=lambda p: p.name):
			reason = ""
			try:
				reason = (d / "REASON.txt").read_text().strip() or "unknown"
			except Exception:
				reason = "unknown"
			lines.append(f"{d.name} {reason}")
		with open(failed_dir / "summary", "w") as f:
			f.write("\n".join(lines) + ("\n" if lines else ""))

	# Build clean_datasets/HumanEval from _export/problems using the shared builder
	out_base = repo_root / "Translate_to_Dafny" / "clean_datasets"
	out_base.mkdir(parents=True, exist_ok=True)
	build_cmd = [
		sys.executable,
		str(builder),
		"--he-src", str(problems_dir),
		"--out-base", str(out_base),
		"--only", "humaneval",
	]
	print("Running:", " ".join(build_cmd))
	cp = subprocess.run(build_cmd)
	if cp.returncode != 0:
		raise SystemExit(cp.returncode)


if __name__ == "__main__":
	main()


