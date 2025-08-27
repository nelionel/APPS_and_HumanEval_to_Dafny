from __future__ import annotations

import argparse
import os
import sys
import subprocess
from datetime import datetime


def _default_paths() -> dict:
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
    # Resolve to absolute paths under the repo for convenience
    return {
        "source_root": os.path.join(repo_root, "Translate_to_Dafny", "source_datasets"),
        "clean_root": os.path.join(repo_root, "Translate_to_Dafny", "clean_datasets"),
        "results_root": os.path.join(repo_root, "Translate_to_Dafny", "results"),
        "scripts_dir": os.path.join(repo_root, "Translate_to_Dafny", "scripts"),
        "input_apps": os.path.join(repo_root, "input_datasets", "APPS_test"),
        "input_he": os.path.join(repo_root, "input_datasets", "HumanEval"),
    }


def _auto_run_id(results_root: str) -> str:
    os.makedirs(results_root, exist_ok=True)
    try:
        entries = [d for d in os.listdir(results_root) if os.path.isdir(os.path.join(results_root, d))]
    except FileNotFoundError:
        entries = []
    next_id = len(entries)
    return f"run_{next_id}"


def run_pipeline(args: argparse.Namespace) -> None:
    paths = _default_paths()
    scripts_dir = paths["scripts_dir"]
    build_script = os.path.join(scripts_dir, "build_translation_efforts.py")
    if not os.path.exists(build_script):
        raise SystemExit(f"Missing build_translation_efforts.py at {build_script}")

    run_id = args.run_id or _auto_run_id(args.results_root or paths["results_root"])
    out_root = os.path.join(args.results_root or paths["results_root"], run_id)
    os.makedirs(out_root, exist_ok=True)

    cmd = [
        sys.executable,
        build_script,
        "--stage", args.stage,
        "--src-apps", args.src_apps or paths["input_apps"],
        "--src-he", args.src_he or paths["input_he"],
        "--dst", out_root,
        "--workers", str(args.workers),
        "--max-percent", str(args.max_percent),
    ]

    # Optional passthroughs
    if args.only_ids:
        cmd.extend(["--only-ids", args.only_ids])
    if args.model:
        cmd.extend(["--model", args.model])

    print("Running:", " ".join(cmd))
    cp = subprocess.run(cmd)
    if cp.returncode != 0:
        raise SystemExit(cp.returncode)


def report(args: argparse.Namespace) -> None:
    paths = _default_paths()
    scripts_dir = paths["scripts_dir"]
    plot_script = os.path.join(scripts_dir, "plot_reports.py")
    if not os.path.exists(plot_script):
        raise SystemExit(f"Missing plot_reports.py at {plot_script}")

    # Auto-detect translation efforts root: prefer new layout without 'translation_efforts'
    base_root = os.path.join(args.results_root or paths["results_root"], args.run_id)
    legacy_root = os.path.join(base_root, "translation_efforts")
    te_root = base_root if os.path.isdir(base_root) else legacy_root
    out_dir = os.path.join(args.results_root or paths["results_root"], args.run_id, "plots")
    os.makedirs(out_dir, exist_ok=True)

    cmd = [sys.executable, plot_script, "--te-root", te_root, "--out", out_dir]
    print("Running:", " ".join(cmd))
    cp = subprocess.run(cmd)
    if cp.returncode != 0:
        raise SystemExit(cp.returncode)


def export_dafny(args: argparse.Namespace) -> None:
    paths = _default_paths()
    scripts_dir = paths["scripts_dir"]
    export_script = os.path.join(scripts_dir, "export_passed_dafny.py")
    if not os.path.exists(export_script):
        raise SystemExit(f"Missing export_passed_dafny.py at {export_script}")

    # Auto-detect root like in report()
    base_root = os.path.join(args.results_root or paths["results_root"], args.run_id)
    legacy_root = os.path.join(base_root, "translation_efforts")
    te_root = base_root if os.path.isdir(base_root) else legacy_root
    out_dir = os.path.join(args.results_root or paths["results_root"], args.run_id, "exports")
    os.makedirs(out_dir, exist_ok=True)

    cmd = [
        sys.executable,
        export_script,
        "--te-root", te_root,
        "--out", out_dir,
        "--stage", str(args.stage),
        "--datasets", args.datasets,
    ]
    if args.only_ids:
        cmd.extend(["--only-ids", args.only_ids])
    if args.flat:
        cmd.append("--flat")

    print("Running:", " ".join(cmd))
    cp = subprocess.run(cmd)
    if cp.returncode != 0:
        raise SystemExit(cp.returncode)


def main() -> None:
    paths = _default_paths()
    ap = argparse.ArgumentParser(description="Translate_to_Dafny Orchestrator (wrappers; originals unchanged)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    # run-pipeline
    ap_run = sub.add_parser("run-pipeline", help="Run translation pipeline (Stages 0-4 or subset) using copied script")
    ap_run.add_argument("--src-apps", default=paths["input_apps"], help="APPS_test source root")
    ap_run.add_argument("--src-he", default=paths["input_he"], help="HumanEval source root")
    ap_run.add_argument("--results-root", default=paths["results_root"], help="Results root directory")
    ap_run.add_argument("--run-id", default=None, help="Run identifier (default: timestamp)")
    ap_run.add_argument("--stage", default="all", choices=["0","1","2","3","4","all"], help="Stage(s) to run")
    ap_run.add_argument("--workers", type=int, default=20)
    ap_run.add_argument("--max-percent", type=float, default=2.0)
    ap_run.add_argument("--only-ids", default=None, help="Comma-separated problem IDs to restrict")
    ap_run.add_argument("--model", default=None, help="Optional model override")
    ap_run.set_defaults(func=run_pipeline)

    # report
    ap_rep = sub.add_parser("report", help="Generate plots from a run's translation_efforts")
    ap_rep.add_argument("--results-root", default=paths["results_root"])
    ap_rep.add_argument("--run-id", required=True)
    ap_rep.set_defaults(func=report)

    # export
    ap_exp = sub.add_parser("export", help="Export .dfy files from Stage 3/4")
    ap_exp.add_argument("--results-root", default=paths["results_root"])
    ap_exp.add_argument("--run-id", required=True)
    ap_exp.add_argument("--stage", type=int, choices=[3,4], default=4)
    ap_exp.add_argument("--datasets", default="APPS,HumanEval")
    ap_exp.add_argument("--only-ids", default=None)
    ap_exp.add_argument("--flat", action="store_true")
    ap_exp.set_defaults(func=export_dafny)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()




