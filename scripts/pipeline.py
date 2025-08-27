from __future__ import annotations

import argparse
import os
import subprocess
import sys


def main() -> None:
	ap = argparse.ArgumentParser(description="Translate_to_Dafny Pipeline Driver")
	sub = ap.add_subparsers(dest="cmd", required=True)

	# run
	ap_run = sub.add_parser("run", help="Run a specific stage")
	ap_run.add_argument("--stage", required=True, choices=["0", "1", "2", "3", "4"], help="Stage to run")
	# Single-dataset (preferred for stage 0)
	ap_run.add_argument("--src", required=False, help="Path to a cleaned dataset root (APPS or HumanEval) for single-dataset runs")
	ap_run.add_argument("--dataset", required=False, choices=["APPS", "HumanEval"], help="Dataset name if not inferable from --src")
	# Back-compat dual-source flags
	ap_run.add_argument("--src-apps", required=False)
	ap_run.add_argument("--src-he", required=False)
	ap_run.add_argument("--results-root", required=True)
	# Let run-id be optional; when omitted for stage 0 we will auto-generate it in the stage script or orchestrator
	ap_run.add_argument("--run-id", required=False, default=None)
	ap_run.add_argument("--config", required=True)
	ap_run.add_argument("--only-ids", default=None)
	# Optional passthroughs
	ap_run.add_argument("--max-problems", type=int, default=None)
	ap_run.add_argument("--workers", type=int, default=None)
	ap_run.add_argument("--refine-attempts", type=int, default=None)
	ap_run.add_argument("--verify-attempts", type=int, default=None)
	# Stage 0 convenience: simple mode (tests-only, no LLM)
	ap_run.add_argument("--simple", action="store_true")

	args = ap.parse_args()

	if args.cmd == "run":
		stage = str(args.stage)
		root = os.path.join(os.path.dirname(__file__), "stages")
		if stage == "0":
			script = os.path.join(root, "stage0", "run.py")
		elif stage == "1":
			script = os.path.join(root, "stage1", "run.py")
		elif stage == "2":
			script = os.path.join(root, "stage2", "run.py")
		elif stage == "3":
			script = os.path.join(root, "stage3", "run.py")
		elif stage == "4":
			script = os.path.join(root, "stage4", "run.py")
		else:
			raise SystemExit(f"Unsupported stage: {stage}")
		cmd = [sys.executable, script, "--results-root", args.results_root, "--config", args.config]
		if args.run_id is not None:
			cmd.extend(["--run-id", args.run_id])
		# Stage-specific argument wiring
		if stage == "0":
			if args.src:
				cmd.extend(["--src", args.src])
				if args.dataset:
					cmd.extend(["--dataset", args.dataset])
			else:
				# Fallback to back-compat flags (must provide exactly one)
				if bool(args.src_apps) ^ bool(args.src_he):
					if args.src_apps:
						cmd.extend(["--src-apps", args.src_apps])
					else:
						cmd.extend(["--src-he", args.src_he])
				else:
					raise SystemExit("For stage 0, provide --src (preferred) or exactly one of --src-apps/--src-he")
			if args.max_problems is not None:
				cmd.extend(["--max-problems", str(args.max_problems)])
			if args.workers is not None:
				cmd.extend(["--workers", str(args.workers)])
			if args.refine_attempts is not None:
				cmd.extend(["--refine-attempts", str(args.refine_attempts)])
			if args.verify_attempts is not None:
				cmd.extend(["--verify-attempts", str(args.verify_attempts)])
			# passthrough simple mode
			if getattr(args, "simple", None):
				cmd.append("--simple")
		else:
			# Other stages keep legacy inputs
			if not args.src_apps or not args.src_he:
				raise SystemExit("--src-apps and --src-he are required for this stage")
			cmd.extend(["--src-apps", args.src_apps, "--src-he", args.src_he])
		if args.only_ids:
			cmd.extend(["--only-ids", args.only_ids])
		print("Running:", " ".join(cmd))
		cp = subprocess.run(cmd)
		if cp.returncode != 0:
			raise SystemExit(cp.returncode)


if __name__ == "__main__":
	main()


