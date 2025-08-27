"""
Build input_datasets/ tree with assert-based problem instances.

Layout:
  input_datasets/
    APPS_test/
      APPS_<idx>/
        problem.txt
        solution.py
        tests.py
    HumanEval/
      HumanEval_<idx>/
        problem.txt
        solution.py  (copied from model_solution.py)
        tests.py      (original tests with an added main calling check())

HumanEval filtering: we keep only instances where model_solution passes the tests.

Usage:
  python3 apps/eval/build_input_datasets.py \
      --apps-src /Users/.../git_test/Dafny_Translations/runs/APPS/test/problems \
      --he-src /Users/.../git_test/Dafny_Translations/runs/10/claude-sonnet-4-20250514 \
      --out-base /Users/.../input_datasets
"""

from __future__ import annotations

import argparse
import ast
import os
import shutil
import subprocess
import sys
from typing import Optional

from tqdm import tqdm


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Build input_datasets from APPS export and HumanEval runs")
    p.add_argument("--apps-src", type=str, required=False, help="Source APPS problems folder (problems/, not failed_problems)")
    p.add_argument("--he-src", type=str, required=False, help="Source HumanEval run folder containing HumanEval_* dirs")
    p.add_argument("--out-base", type=str, required=True, help="Destination base folder for input_datasets")
    p.add_argument("--max-he", type=int, default=None, help="Optional cap for number of HumanEval problems processed")
    p.add_argument("--only", type=str, choices=["apps","humaneval","both"], default="both", help="Limit to a specific dataset branch")
    return p.parse_args()


def ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def copy_apps(apps_src: str, out_base: str) -> int:
    dest_root = os.path.join(out_base, "APPS_test")
    ensure_dir(dest_root)
    entries = [d for d in sorted(os.listdir(apps_src)) if d.startswith("APPS_")]
    for d in tqdm(entries, desc="Copying APPS_test"):
        src_dir = os.path.join(apps_src, d)
        dst_dir = os.path.join(dest_root, d)
        ensure_dir(dst_dir)
        # problem_statement.txt -> problem.txt
        src_problem = os.path.join(src_dir, "problem_statement.txt")
        dst_problem = os.path.join(dst_dir, "problem.txt")
        if os.path.exists(src_problem):
            shutil.copyfile(src_problem, dst_problem)
        # solution.py, tests.py copy as-is
        for fname in ["solution.py", "tests.py"]:
            sp = os.path.join(src_dir, fname)
            dp = os.path.join(dst_dir, fname)
            if os.path.exists(sp):
                shutil.copyfile(sp, dp)
    return len(entries)


def find_first_function_name(py_file: str) -> Optional[str]:
    try:
        with open(py_file, "r") as f:
            tree = ast.parse(f.read(), filename=py_file)
        for node in tree.body:
            if isinstance(node, ast.FunctionDef):
                return node.name
    except Exception:
        return None
    return None


def build_humaneval(he_src: str, out_base: str, max_he: Optional[int]) -> int:
    dest_root = os.path.join(out_base, "HumanEval")
    ensure_dir(dest_root)
    # collect dirs
    dirs = [d for d in sorted(os.listdir(he_src)) if d.startswith("HumanEval_")]
    if max_he is not None:
        dirs = dirs[:max_he]
    kept = 0
    for d in tqdm(dirs, desc="Processing HumanEval"):
        src_dir = os.path.join(he_src, d)
        prob_txt = os.path.join(src_dir, "problem_statement.txt")
        tests_py = os.path.join(src_dir, "tests.py")
        model_sol = os.path.join(src_dir, "model_solution.py")
        if not (os.path.exists(prob_txt) and os.path.exists(tests_py) and os.path.exists(model_sol)):
            continue
        # Build destination dir
        dst_dir = os.path.join(dest_root, d)
        ensure_dir(dst_dir)
        # Copy problem
        shutil.copyfile(prob_txt, os.path.join(dst_dir, "problem.txt"))
        # Copy solution.py (rename model_solution.py)
        dst_solution = os.path.join(dst_dir, "solution.py")
        shutil.copyfile(model_sol, dst_solution)
        # Compose tests.py by appending a main that imports solution function and calls check()
        with open(tests_py, "r") as f:
            tests_content = f.read()
        func_name = find_first_function_name(dst_solution) or "candidate"
        wrapper = (
            f"\nfrom solution import {func_name} as __candidate\n\n"
            "def main():\n"
            "    check(__candidate)\n"
            "    print('OK')\n\n"
            "if __name__ == '__main__':\n"
            "    main()\n"
        )
        with open(os.path.join(dst_dir, "tests.py"), "w") as f:
            f.write(tests_content)
            if "def check(" not in tests_content:
                # If no check() present, fail this instance by skipping
                f.write("\n# WARNING: no check() found; this test may not run.\n")
            f.write(wrapper)
        # Verify tests pass
        cp = subprocess.run([sys.executable, os.path.join(dst_dir, "tests.py")], cwd=dst_dir, capture_output=True, text=True)
        if cp.returncode == 0:
            kept += 1
        else:
            # Remove failing dir
            shutil.rmtree(dst_dir, ignore_errors=True)
    return kept


def main() -> None:
    args = parse_args()
    ensure_dir(args.out_base)
    n_apps = 0
    n_he = 0
    if args.only in ("apps","both") and args.apps_src:
        n_apps = copy_apps(args.apps_src, args.out_base)
        print(f"APPS_test copied: {n_apps}")
    if args.only in ("humaneval","both") and args.he_src:
        n_he = build_humaneval(args.he_src, args.out_base, args.max_he)
        print(f"HumanEval kept (passing): {n_he}")


if __name__ == "__main__":
    main()


