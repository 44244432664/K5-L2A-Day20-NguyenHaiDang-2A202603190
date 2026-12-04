"""Import SAM2.1 pre-label XMLs (from sam2_prelabel.py) into the annotator tasks in CVAT.

Reads personal/src/task_map.csv (written by cvat_setup.py) and, for every annN task, imports
personal/prelabel/<team>_<clip>_prelabel.xml in "CVAT 1.1" format. Gold tasks stay empty:
team-gold is built in Task 6 from the reconciled annotations.

A task that already has annotations is skipped unless --force is given (import replaces them).
"""
import argparse
import csv
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--team", default=None)
    parser.add_argument("--prelabel-dir", type=Path, default=ROOT / "personal" / "prelabel")
    parser.add_argument("--only", help="comma-separated clip IDs")
    parser.add_argument("--force", action="store_true", help="replace existing annotations")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    load_dotenv(ROOT / ".env")
    team = args.team or os.getenv("TEAM")
    with (HERE / "task_map.csv").open(encoding="utf-8", newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["annotator"] != "gold"]
    if args.only:
        rows = [r for r in rows if r["clip_id"] in args.only.split(",")]
    plan = []
    for r in rows:
        xml = args.prelabel_dir / f"{team}_{r['clip_id']}_prelabel.xml"
        if not xml.exists():
            print(f"missing pre-label for {r['task_name']}: {xml}", file=sys.stderr)
            return 1
        plan.append((r, xml))
    if args.dry_run:
        for r, xml in plan:
            print(f"would import {xml.name} -> task {r['task_id']} {r['task_name']}")
        return 0
    from cvat_sdk import make_client
    token = os.getenv("CVAT_TOKEN")
    kwargs = {"access_token": token} if token else {"credentials": (os.getenv("CVAT_USER"), os.getenv("CVAT_PASSWORD"))}
    failed = False
    with make_client(os.getenv("CVAT_HOST"), **kwargs) as client:
        for r, xml in plan:
            name = r["task_name"]
            try:
                task = client.tasks.retrieve(int(r["task_id"]))
                ann = task.get_annotations()
                if (ann.tracks or ann.shapes or ann.tags) and not args.force:
                    print(f"skipped: {name} already has annotations (use --force to replace)")
                    continue
                task.import_annotations("CVAT 1.1", str(xml), pbar=None)
                ann = task.get_annotations()
                print(f"imported: {name} | {len(ann.tracks)} tracks | "
                      f"{os.getenv('CVAT_HOST').rstrip('/')}/tasks/{r['task_id']}/jobs/{r['job_id']}")
            except Exception as exc:  # keep going; report at the end
                failed = True
                print(f"failed: {name} | {exc}", file=sys.stderr)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
