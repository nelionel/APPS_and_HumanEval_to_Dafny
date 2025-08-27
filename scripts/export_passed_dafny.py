from __future__ import annotations

import argparse
from pathlib import Path
from typing import Dict, List, Set, Tuple
import shutil


def read_list(path: Path) -> List[str]:
    if not path.exists():
        return []
    return [ln.strip() for ln in path.read_text().splitlines() if ln.strip()]


def load_passed_ids(te_root: Path, dataset: str, stage: int, only_ids: Set[str] | None) -> List[str]:
    passed_file = te_root / dataset / f"stage_{stage}_passed.txt"
    ids = read_list(passed_file)
    if only_ids:
        ids = [pid for pid in ids if pid in only_ids]
    return ids


def source_file_for_stage(stage: int) -> str:
    if stage == 4:
        return "stage_4/reformatted.dfy"
    if stage == 3:
        return "stage_3/verified_solution.dfy"
    raise ValueError("Supported stages are 3 or 4")


def copy_passed_files(
    te_root: Path,
    out_dir: Path,
    stage: int,
    datasets: List[str],
    only_ids: Set[str] | None,
    flat: bool,
) -> Tuple[int, int]:
    out_dir.mkdir(parents=True, exist_ok=True)
    src_rel = source_file_for_stage(stage)
    copied = 0
    missing = 0

    for dataset in datasets:
        passed_ids = load_passed_ids(te_root, dataset, stage, only_ids)
        for pid in passed_ids:
            src = te_root / dataset / pid / src_rel
            if not src.exists():
                missing += 1
                continue
            if flat:
                # Single folder; prefix dataset to avoid collisions
                dst = out_dir / f"{dataset}_{pid}.dfy"
            else:
                # Nested by dataset; file is just the identifier
                subdir = out_dir / dataset
                subdir.mkdir(parents=True, exist_ok=True)
                dst = subdir / f"{pid}.dfy"
            shutil.copyfile(src, dst)
            copied += 1

    return copied, missing


def main() -> None:
    ap = argparse.ArgumentParser(description="Export Dafny files that passed the last check into a single folder")
    ap.add_argument("--te-root", required=True, help="translation_efforts root directory")
    ap.add_argument("--out", required=True, help="output directory for collected Dafny files")
    ap.add_argument("--stage", type=int, choices=[3, 4], default=4, help="stage to export from (3: verified_solution.dfy, 4: reformatted.dfy)")
    ap.add_argument("--datasets", default="APPS,HumanEval", help="comma-separated datasets to include (default: APPS,HumanEval)")
    ap.add_argument("--only-ids", default=None, help="optional comma-separated list of problem IDs to include")
    ap.add_argument("--flat", action="store_true", help="place all files in a single folder with dataset-prefixed names (e.g., APPS_APPS_116.dfy)")
    args = ap.parse_args()

    te_root = Path(args.te_root)
    out_dir = Path(args.out)
    datasets = [d.strip() for d in args.datasets.split(",") if d.strip()]
    only_ids = set([x.strip() for x in args.only_ids.split(",") if x.strip()]) if args.only_ids else None

    copied, missing = copy_passed_files(
        te_root=te_root,
        out_dir=out_dir,
        stage=args.stage,
        datasets=datasets,
        only_ids=only_ids,
        flat=args.flat,
    )

    print(f"Export complete: copied {copied} files; {missing} missing expected source files")


if __name__ == "__main__":
    main()



