"""Validate the Day 20 inputs and set up annotation tasks in CVAT."""
import argparse
import csv
import hashlib
import ipaddress
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

from dotenv import load_dotenv
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def local_host(host):
    name = (urlparse(host).hostname or "").lower()
    if name == "localhost":
        return True
    try:
        ip = ipaddress.ip_address(name)
        return ip.is_loopback or any(ip in ipaddress.ip_network(net) for net in (
            "10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16", "fc00::/7"))
    except ValueError:
        return False


def validate(root, labels, assignments, shared_user=False):
    errors, sources, seen_hashes = [], {}, {}
    for row in rows(root / "sources.csv"):
        clip = row.get("clip_id", "").strip()
        if not re.fullmatch(r"c\d{2}", clip) or clip in sources:
            errors.append(f"Invalid or duplicate clip ID: {clip!r}")
            continue
        sources[clip] = row
        if not all(row.get(k, "").strip() for k in ("source_type", "url_or_owner", "licence_or_consent")):
            errors.append(f"{clip}: missing source or licence/consent")
        if row.get("overlap", "").strip().lower() not in ("yes", "no"):
            errors.append(f"{clip}: overlap must be yes or no")
        folder = root / "frames" / clip
        files = sorted(folder.glob("*.jpg")) if folder.is_dir() else []
        expected = [f"team_{clip}_{i:03}.jpg" for i in range(1, 21)]
        if [p.name for p in files] != expected:
            errors.append(f"{clip}: expected exactly {expected[0]} through {expected[-1]}")
        for path in files:
            try:
                with Image.open(path) as image:
                    if image.width != 1280:
                        errors.append(f"{path}: width is {image.width}, expected 1280")
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
                if digest in seen_hashes:
                    errors.append(f"Duplicate frames: {seen_hashes[digest]} and {path}")
                seen_hashes[digest] = path
            except (OSError, ValueError) as exc:
                errors.append(f"{path}: {exc}")
    if len(sources) != 10:
        errors.append(f"Expected 10 source clips, found {len(sources)}")
    overlap = {c for c, r in sources.items() if r.get("overlap", "").strip().lower() == "yes"}
    if len(overlap) != 2:
        errors.append(f"Expected exactly 2 overlap clips, found {len(overlap)}")
    names = set()
    for label in labels:
        name = label.get("name")
        if not name or name in names or label.get("type") not in ("rectangle", "polygon", "polyline", "points"):
            errors.append(f"Invalid or duplicate label: {name!r}")
        names.add(name)
        attrs = set()
        for attr in label.get("attributes", []):
            if not attr.get("name") or attr["name"] in attrs or attr.get("input_type") not in ("select", "radio", "checkbox", "text", "number"):
                errors.append(f"{name}: invalid or duplicate attribute")
            attrs.add(attr.get("name"))
            if attr.get("input_type") in ("select", "radio") and attr.get("default_value") not in attr.get("values", []):
                errors.append(f"{name}.{attr.get('name')}: default is not among values")
    if not labels:
        errors.append("Label schema is empty")
    by_clip = {c: [] for c in sources}
    for a in assignments:
        c, ann, user = (a.get(k, "").strip() for k in ("clip_id", "annotator", "cvat_user"))
        if c not in sources or not re.fullmatch(r"(?:ann\d+|gold)", ann) or not user:
            errors.append(f"Invalid assignment: {a}")
        else:
            by_clip[c].append((ann, user))
    for c, group in by_clip.items():
        anns = [a for a, _ in group]
        users = [u for a, u in group if a != "gold"]
        if len(set(anns)) != len(anns) or (not shared_user and len(set(users)) != len(users)):
            errors.append(f"{c}: duplicate annotator or CVAT user")
        if c in overlap:
            # --allow-shared-user: ann1/ann2 may point at one account until teammates are reassigned in CVAT.
            if len(users) < 2 or anns.count("gold") != 1:
                errors.append(f"{c}: overlap needs at least two distinct annotators and one gold")
        elif len(group) != 1 or "gold" in anns:
            errors.append(f"{c}: non-overlap needs exactly one annotator")
    return errors, sources, overlap


def label_diff(project, desired, update):
    current = {x.name: x.to_dict() for x in project.get_labels()}
    wanted = {x["name"]: x for x in desired}
    changes = []
    for name in current.keys() - wanted.keys():
        print(f"Warning: existing label {name} is absent from input; retained")
    for name, label in wanted.items():
        if name not in current:
            print(f"Add label: {name}")
            changes.append(label)
            continue
        old = current[name]
        if old.get("type") != label.get("type"):
            print(f"Warning: {name} type differs; retained")
        old_attrs = {a["name"]: a for a in old.get("attributes", [])}
        new_attrs = {a["name"]: a for a in label.get("attributes", [])}
        for attr in old_attrs.keys() - new_attrs.keys():
            print(f"Warning: {name}.{attr} is absent from input; retained")
        patches = []
        for attr, spec in new_attrs.items():
            if attr not in old_attrs:
                print(f"Add attribute: {name}.{attr}")
                patches.append(spec)
                continue
            existing = old_attrs[attr]
            if any(existing.get(k) != spec.get(k) for k in ("input_type", "mutable", "default_value")):
                print(f"Warning: {name}.{attr} properties differ; retained")
            values = existing.get("values", [])
            additions = [v for v in spec.get("values", []) if v not in values]
            if set(values) - set(spec.get("values", [])):
                print(f"Warning: {name}.{attr} has values absent from input; retained")
            if additions:
                print(f"Add values to {name}.{attr}: {', '.join(additions)}")
                patches.append({"id": existing["id"], "name": attr, "input_type": existing["input_type"], "mutable": existing["mutable"], "default_value": existing["default_value"], "values": values + additions})
        if patches:
            changes.append({"id": old["id"], "name": name, "attributes": patches})
    if not changes:
        print("No label additions")
    elif update:
        project.update({"labels": changes})
    else:
        print("No changes applied; use --update-labels for additions")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    parser.add_argument("--team")
    parser.add_argument("--host")
    parser.add_argument("--only", help="comma-separated clip IDs")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--update-labels", action="store_true")
    parser.add_argument("--frames-blurred", action="store_true")
    parser.add_argument("--allow-shared-user", action="store_true",
                        help="allow one CVAT user on several annotator tasks of an overlap clip")
    args = parser.parse_args()
    root = args.repo_root.resolve()
    load_dotenv(root / ".env")
    team, host = args.team or os.getenv("TEAM"), args.host or os.getenv("CVAT_HOST")
    if not team or not re.fullmatch(r"[A-Za-z0-9_-]+", team):
        parser.error("set TEAM or --team to a name containing letters, digits, _ or -")
    if not args.dry_run and (not host or not (os.getenv("CVAT_TOKEN") or (os.getenv("CVAT_USER") and os.getenv("CVAT_PASSWORD")))):
        parser.error("set CVAT_HOST and CVAT_TOKEN or CVAT_USER and CVAT_PASSWORD")
    try:
        labels = json.loads((HERE / "labels.json").read_text(encoding="utf-8"))
        assignments = rows(HERE / "assignments.csv")
        if not isinstance(labels, list) or any(not isinstance(label, dict) for label in labels):
            raise ValueError("labels.json must be a list of label objects")
        assignments = [{k: (v.strip() if isinstance(v, str) else v) for k, v in row.items()} for row in assignments]
        errors, sources, overlap = validate(root, labels, assignments, args.allow_shared_user)
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print(f"Input error: {exc}", file=sys.stderr)
        return 1
    selected = set(args.only.split(",")) if args.only else set(sources)
    if selected - sources.keys():
        errors.append(f"Unknown --only clips: {', '.join(sorted(selected - sources.keys()))}")
    if errors:
        print("Validation errors:\n- " + "\n- ".join(errors), file=sys.stderr)
        return 1
    planned = [a for a in assignments if a["clip_id"] in selected]
    if args.dry_run:
        print(f"Would create or reuse project {team}_road_day20; no server connection")
        for a in planned:
            print(f"  {team}_{a['clip_id']}_{a['annotator']} -> {a['cvat_user']}")
        if args.update_labels:
            print("Label differences require a live project; no changes applied")
        return 0
    if not local_host(host) and not args.frames_blurred:
        print("External host: blur faces and plates and hide GPS, then pass --frames-blurred", file=sys.stderr)
        return 1
    from cvat_sdk import __version__, make_client
    from cvat_sdk.core.proxies.tasks import ResourceType
    token = os.getenv("CVAT_TOKEN")
    kwargs = {"access_token": token} if token else {"credentials": (os.getenv("CVAT_USER"), os.getenv("CVAT_PASSWORD"))}
    failed, mapped = False, []
    with make_client(host, **kwargs) as client:
        if os.getenv("CVAT_ORG"):
            client.organization_slug = os.getenv("CVAT_ORG")
        version = client.get_server_version()
        print(f"SDK {__version__}; server {version}")
        if str(version) != __version__:
            print("Warning: SDK and server versions differ")
        users = {u.username: u.id for u in client.users.list()}
        missing = sorted({a["cvat_user"] for a in planned} - users.keys())
        if missing:
            print(f"Unknown CVAT users: {', '.join(missing)}", file=sys.stderr)
            return 1
        name = f"{team}_road_day20"
        projects = [p for p in client.projects.list() if p.name == name]
        if len(projects) > 1:
            raise RuntimeError(f"Multiple projects named {name}; resolve before continuing")
        project = projects[0] if projects else client.projects.create({"name": name, "labels": labels})
        label_diff(project, labels, args.update_labels)
        existing = {}
        for task in project.get_tasks():
            existing.setdefault(task.name, []).append(task)
        for a in planned:
            clip, ann, user = (a[k] for k in ("clip_id", "annotator", "cvat_user"))
            task_name = f"{team}_{clip}_{ann}"
            try:
                found = existing.get(task_name, [])
                if len(found) > 1:
                    raise RuntimeError("multiple matching tasks")
                if found:
                    task, status = found[0], "skipped"
                else:
                    task = client.tasks.create_from_data(spec={"name": task_name, "project_id": project.id, "segment_size": 20}, resources=[str(root / "frames" / clip / f"team_{clip}_{i:03}.jpg") for i in range(1, 21)], resource_type=ResourceType.LOCAL, data_params={"image_quality": 95, "sorting_method": "natural"})
                    status = "created"
                jobs = task.get_jobs()
                if len(jobs) != 1 or task.size != 20:
                    raise RuntimeError(f"task {task.id}: expected 20 frames and one job; inspect before retry")
                if status == "created":
                    task.update({"assignee_id": users[user]})
                    jobs[0].update({"assignee": users[user]})  # job PATCH field is "assignee", not "assignee_id"
                elif getattr(task.assignee, "id", None) == users[user] and jobs[0].assignee is None:
                    jobs[0].update({"assignee": users[user]})  # repair a task whose job assignment failed earlier
                    status = "repaired"
                elif getattr(task.assignee, "id", None) != users[user] or getattr(jobs[0].assignee, "id", None) != users[user]:
                    raise RuntimeError(f"task {task.id}: existing assignee differs; inspect manually")
                job_id = jobs[0].id
                export = f"cvat_export/{'overlap' if clip in overlap else 'individual'}/{task_name}.xml"
                mapped.append([task_name, task.id, job_id, clip, ann, export])
                print(f"{status}: {task_name} | {task.id} | {host.rstrip('/')}/tasks/{task.id}/jobs/{job_id} | {user}")
            except Exception as exc:
                failed = True
                print(f"failed: {task_name} | {exc} | inspect CVAT before retry", file=sys.stderr)
        map_path = HERE / "task_map.csv"
        # Merge subset runs so earlier task IDs are not lost.
        previous = {r["task_name"]: r for r in rows(map_path)} if map_path.exists() else {}
        for row in mapped:
            previous[row[0]] = dict(zip(("task_name", "task_id", "job_id", "clip_id", "annotator", "export_file"), row))
        with map_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=("task_name", "task_id", "job_id", "clip_id", "annotator", "export_file"))
            writer.writeheader()
            writer.writerows(previous.values())
    return int(failed)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(f"CVAT setup failed: {exc}", file=sys.stderr)
        sys.exit(1)
