# Day 20 CVAT setup

Run commands from the repository root. The script creates one project and separate
tasks for each assignment, including a separate gold task for each overlap clip.
It does not import prelabels or perform annotation review.

## Prepare

1. Install the dependencies into the project's virtual environment:

   ```powershell
   .venv\Scripts\python.exe -m pip install -r personal\src\requirements.txt
   ```

   The pinned CVAT SDK is 2.84.0; confirm the actual server version and adjust the
   pin if necessary. The server version could not be verified during setup.
2. Copy `personal/src/.env.example` to `.env` in the repository root. Fill in
   `TEAM`, `CVAT_HOST`, and either `CVAT_USER` plus `CVAT_PASSWORD`, or
   `CVAT_TOKEN` (a CVAT personal access token). Set `CVAT_ORG` only when using an
   organization. `.env` is ignored by Git. Do not commit credentials.
3. Agree on the four classes and attributes with the team. `personal/src/labels.json`
   matches the local draft in `guideline/guideline_v0.md`. A different remote
   draft is preserved in `guideline/guideline_v0_remote_draft.md`; the team must
   reconcile their classes, attribute values and tracking rules before setup.
4. In `sources.csv`, choose exactly two overlap clips and set every `overlap`
   field to `yes` or `no`. Keep source and licence/consent fields filled in.
5. Fill `personal/src/assignments.csv` with `clip_id,annotator,cvat_user`.
   Use one `annN` row for each ordinary clip; for each overlap clip use at least
   two different annotators and CVAT users plus one `gold` row with its owner.
   With two annotators per overlap, this is 14 rows. Users must already exist in
   CVAT and be visible to the authenticated account.
6. Ensure each `frames/cNN/` contains exactly `team_cNN_001.jpg` through
   `team_cNN_020.jpg`, each 1280 pixels wide. The validator checks for duplicate
   image bytes across clips as well as missing and misnamed frames.

## Run

```powershell
.venv\Scripts\python.exe personal\src\cvat_setup.py --dry-run
.venv\Scripts\python.exe personal\src\cvat_setup.py
.venv\Scripts\python.exe personal\src\cvat_setup.py --update-labels
```

`--team` and `--host` override the environment; `--only c01,c02` limits tasks
created, but validation still checks all source clips and assignments. `--repo-root`
selects another repository data root. The schema and assignments remain beside the
script. Dry run performs local validation and lists planned tasks without connecting
or writing to CVAT. It cannot compare an existing project's labels.

For an external host, blur faces and plates and hide GPS overlays before upload,
then pass `--frames-blurred`. The flag is a human confirmation, not an automated
privacy check. Only localhost, loopback and RFC 1918/IPv6 ULA addresses bypass
the gate; other hostnames require the flag.

The script looks up project and task names before creating them. Existing tasks
are skipped only when they have 20 frames, one job, and the expected task and job
assignee; mismatches need manual inspection. A failure during upload can leave an
incomplete task in CVAT: inspect it before retrying. The script prints job links
and writes `personal/src/task_map.csv` (ignored by Git); subset runs retain earlier
map entries, so remove stale entries manually after changing projects or servers.
Exports should use CVAT for video 1.1.

`--update-labels` requests additions only: labels, attributes and attribute values.
It warns about removed or changed items without deleting them. Review renames and
deletions manually and record the change request in the guideline changelog. Test
schema updates on a separate project before applying them to annotated work.

## Verification and current blockers

Local synthetic validation passed for ten clips and 14 assignments, including a
missing-frame case and the local/external host check. The supplied frames passed
width, naming and duplicate checks, but current `sources.csv` has no overlap
choices and the assignment file is intentionally empty. No live CVAT project or
task has been created or tested: localhost did not respond in this environment.
Once the inputs are agreed and a server is reachable, check a test project's first
and last frames, labels, task/job assignees, rerun behavior, and label additions.

## Current local instance (2026-12-04)

- CVAT 2.84.0 in Docker (`C:\Users\PC\cvat`, `docker compose up -d`), <http://localhost:8080>.
- Script account `admin` (password only in the ignored `.env`); all tasks assigned to `Luma`.
- Project `teamA_road_day20` (id 5), 14 tasks (ids 26–39); overlap clips c02, c07
  (`sources.csv`); run with `--allow-shared-user` while ann1/ann2 share one account.

## SAM2.1 pre-label

```powershell
# one-time: separate GPU venv
python -m venv personal\.venv-prelabel
personal\.venv-prelabel\Scripts\python.exe -m pip install -r personal\src\requirements-prelabel.txt --extra-index-url https://download.pytorch.org/whl/cu128
# writes personal\prelabel\teamA_cNN_prelabel.xml (+ preview\*.jpg, summary.json); ~6 min for 10 clips on an RTX 3060
personal\.venv-prelabel\Scripts\python.exe personal\src\sam2_prelabel.py
# imports into every annN task; skips tasks that already have annotations (--force replaces)
.venv\Scripts\python.exe personal\src\cvat_import_prelabel.py
```

Pipeline and known weak spots: see `reports/prelabel_report.md`.
