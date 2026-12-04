# K5-L2A-Day20 — Road/SVM Video Labeling Workshop

Team submission for Lab Day 20 (AI20K K5, VinUni): collect 10 Vietnamese dashcam clips, pre-label,
independent annotation, inter-annotator agreement (IAA), controlled guideline change, QA and Release / Hold / Rework.

- Author: Nguyen Hai Dang (2A202603190)
- Team: _TBD_ · Date: _TBD_

## Layout (follows the lab's "Gói nộp" package)

| Path | Content | Task |
|---|---|---|
| `raw/` | source videos `v01.mp4`… (git-ignored, keep in team Drive) | 0 |
| `frames/c01…c10/` | 10 clips × 20 JPG, 1280 px wide, `team_cNN_%03d.jpg` | 0 |
| `sources.csv` | source, license/consent, start_time, scene, overlap flag per clip | 0 |
| `contact_sheet.jpg` | contact sheet of all clips (add after `make_clips`) | 0 |
| `guideline/` | `guideline_v0.md`, `guideline_v1.md` (+ PDFs), `changelog.md` (each line has a CR ID) | 1, 5 |
| `reports/prelabel_report.md` | model, keep / edit / delete / missed, 3 misses | 2 |
| `cvat_export/overlap/` | 2 overlap clips: one CVAT video 1.1 per annotator + team-gold | 3, 6 |
| `cvat_export/individual/` | own clips, `team_clip_annotator.xml` | 3 |
| `reports/iaa_report.md` | F1, polyline deviation, kappa, ID switch, flicker (v0 and v1) | 4, 6 |
| `edge_cases.csv` | ≥ 5 cases, triage class A–D | 5 |
| `forms/` | ≥ 3 guideline-change proposals (`CR-team-n`) | 5 |
| `qa/` | `qc2_sheet.csv` (≥ 60 labels), `QC_CODES.md`, `decision.md` | 6 |
| `scripts/` | make_clips, check_dataset, prelabel_acceptance, iaa_video, check_tracks, gold_compare | 0–6 |

## Conventions

- Data: exactly 10 clips × 20 frames (5 fps, 4 s), 2 overlap clips, 8 own clips; no clip without a valid `sources.csv` row.
- CVAT export names: `team_cNN_annN.xml` (e.g. `teamA_c01_ann1.xml`); gold: `teamA_c01_gold.xml`.
- No verbal guideline changes: every change goes through a form (`CR-team-number`).
- Privacy: blur plates/faces and hide GPS in any image leaving the team folder; raw videos are not committed.
- Labels follow Guideline Road v2.0 (road elements only, no vehicles/pedestrians).
