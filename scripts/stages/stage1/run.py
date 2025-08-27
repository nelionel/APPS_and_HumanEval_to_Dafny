from __future__ import annotations

import argparse
import os
import subprocess
import sys


def _load_yaml(path: str):
	try:
		import yaml  # type: ignore
	except Exception:
		raise SystemExit("pyyaml not installed; pip install pyyaml")
	import io
	with open(path, "r") as f:
		return yaml.safe_load(io.StringIO(f.read())) or {}


def parse_args() -> argparse.Namespace:
	ap = argparse.ArgumentParser(description="Stage 1: Dafny translation (solution + tests) using externalized prompts when present")
	ap.add_argument("--src-apps", required=True)
	ap.add_argument("--src-he", required=True)
	ap.add_argument("--results-root", required=True)
	ap.add_argument("--run-id", required=True)
	ap.add_argument("--config", required=True)
	ap.add_argument("--only-ids", default=None)
	# Optional: allow overriding prompts directory (defaults to stages/stage1/prompts alongside this script)
	ap.add_argument("--prompts-dir", default=None, help="Directory containing solution/tests prompt files for stage 1")
	return ap.parse_args()


def main() -> None:
	args = parse_args()
	cfg = _load_yaml(args.config)
	model = cfg.get("model")
	workers = cfg.get("workers")
	out_root = os.path.join(args.results_root, args.run_id)
	legacy = os.path.join(os.path.dirname(__file__), "..", "..", "..", "build_translation_efforts.py")
	legacy = os.path.abspath(legacy)
	cmd = [
		sys.executable,
		legacy,
		"--stage", "1",
		"--src-apps", args.src_apps,
		"--src-he", args.src_he,
		"--dst", out_root,
	]
	if workers:
		cmd.extend(["--workers", str(workers)])
	if model:
		cmd.extend(["--model", str(model)])
	if args.only_ids:
		cmd.extend(["--only-ids", args.only_ids])
	print("Running:", " ".join(cmd))
	env = os.environ.copy()
	if args.prompts_dir:
		env["STAGE1_PROMPTS_DIR"] = os.path.abspath(args.prompts_dir)
	cp = subprocess.run(cmd, env=env)
	if cp.returncode != 0:
		raise SystemExit(cp.returncode)


if __name__ == "__main__":
	main()



