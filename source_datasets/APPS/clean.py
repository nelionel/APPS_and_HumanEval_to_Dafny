from __future__ import annotations

import sys
import subprocess
from pathlib import Path
import argparse
import shutil


def parse_args() -> argparse.Namespace:
	p = argparse.ArgumentParser(description="Clean APPS raw data into clean_datasets/APPS using exporter + builder")
	p.add_argument("--split", choices=["train", "test"], default="test", help="Which APPS split to export")
	p.add_argument("--max-tests", type=int, default=20)
	p.add_argument("--max-solutions", type=int, default=5)
	p.add_argument("--max-problems", type=int, default=None)
	return p.parse_args()


def main() -> None:
	args = parse_args()
	repo_root = Path(__file__).resolve().parents[3]
	scripts_dir = repo_root / "Translate_to_Dafny" / "scripts"
	builder = scripts_dir / "build_input_datasets.py"
	export_script = repo_root / "apps" / "eval" / "export_apps_assert_bench.py"
	if not builder.exists():
		raise SystemExit(f"Missing builder at {builder}")
	if not export_script.exists():
		raise SystemExit(f"Missing export script at {export_script}")

	# APPS raw data directory
	apps_data = Path(__file__).resolve().parent / "data" / args.split
	if not apps_data.exists():
		raise SystemExit(f"Expected APPS data at {apps_data}")

	# Step 1: Export assert-based problems from APPS raw to a temp export/problems
	tmp_root = Path(__file__).resolve().parent / "_export"
	problems_dir = tmp_root / "problems"
	if problems_dir.exists():
		# Clean any prior content for idempotency
		for d in problems_dir.iterdir():
			if d.is_dir():
				for f in d.iterdir():
					if f.is_file():
						f.unlink()
					# ignore nested dirs in this simple cleaner
				d.rmdir()
	else:
		problems_dir.mkdir(parents=True, exist_ok=True)

	export_cmd = [
		sys.executable,
		str(export_script),
		"--out-base", str(tmp_root),
		"--split", args.split,
		"--max-tests", str(args.max_tests),
		"--max-solutions", str(args.max_solutions),
	]
	if args.max_problems is not None:
		export_cmd.extend(["--max-problems", str(args.max_problems)])
	print("Running:", " ".join(export_cmd))
	cp = subprocess.run(export_cmd)
	if cp.returncode != 0:
		raise SystemExit(cp.returncode)

	# Step 2: Use the builder to convert to clean_datasets/APPS
	out_base = repo_root / "Translate_to_Dafny" / "clean_datasets"
	out_base.mkdir(parents=True, exist_ok=True)

	build_cmd = [
		sys.executable,
		str(builder),
		"--apps-src", str(problems_dir),
		"--out-base", str(out_base),
		"--only", "apps",
	]
	print("Running:", " ".join(build_cmd))
	cp = subprocess.run(build_cmd)
	if cp.returncode != 0:
		raise SystemExit(cp.returncode)

	# Move APPS_test → APPS (merge), so cleaned problems live under clean_datasets/APPS
	src_clean = out_base / "APPS_test"
	dst_clean = out_base / "APPS"
	if src_clean.exists():
		dst_clean.mkdir(parents=True, exist_ok=True)
		for item in src_clean.iterdir():
			target = dst_clean / item.name
			if item.is_dir():
				# Replace/merge directory
				if target.exists():
					shutil.rmtree(target)
				shutil.copytree(item, target)
			else:
				shutil.copy2(item, target)
		shutil.rmtree(src_clean)

	# Remove unwanted split marker if present
	try:
		(out_base / "APPS_split.txt").unlink()
	except FileNotFoundError:
		pass

	# Write export summaries under _export
	summary_dir = tmp_root
	problems_dir = summary_dir / "problems"
	failed_dir = summary_dir / "failed_problems"
	n_problems = len([d for d in problems_dir.iterdir() if d.is_dir()]) if problems_dir.exists() else 0
	n_failed = len([d for d in failed_dir.iterdir() if d.is_dir()]) if failed_dir.exists() else 0
	with open(summary_dir / "summary.txt", "w") as f:
		f.write(f"split: {args.split}\n")
		f.write(f"exported_ok: {n_problems}\n")
		f.write(f"failed: {n_failed}\n")
		f.write(f"total_processed: {n_problems + n_failed}\n")
	# Remove exporter SPLIT.txt if present (info is in summary.txt)
	try:
		(summary_dir / "SPLIT.txt").unlink()
	except FileNotFoundError:
		pass

	# Failed details: write plain-text summary inside failed_problems/summary
	if failed_dir.exists():
		lines = []
		for d in sorted([p for p in failed_dir.iterdir() if p.is_dir()], key=lambda p: p.name):
			reason = "no_passing_solution"
			sol = d / "solution.py"
			if sol.exists():
				try:
					text = sol.read_text(errors="ignore")
					if "Export error:" in text:
						line = next((ln for ln in text.splitlines() if "Export error:" in ln), "")
						if "Timeout" in line or "TimeoutExpired" in line:
							reason = "timeout"
						else:
							reason = "export_error"
				except Exception:
					pass
			lines.append(f"{d.name} {reason}")
		# write/overwrite the summary file
		with open(failed_dir / "summary", "w") as f:
			f.write("\n".join(lines) + ("\n" if lines else ""))
		# remove any old CSV summary if present
		try:
			(summary_dir / "failed_problems_summary.csv").unlink()
		except FileNotFoundError:
			pass


if __name__ == "__main__":
	main()
