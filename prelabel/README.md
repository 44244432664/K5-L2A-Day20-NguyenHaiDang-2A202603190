# Pre-labels (Task 2) — for teammates

One file per clip, **CVAT for video 1.1** XML, no images (frames are in `frames/cNN/`).
Made with Grounding DINO + SAM2.1 (pipeline and known weak spots: `reports/prelabel_report.md`).

| File | Tracks | | File | Tracks |
|---|---|---|---|---|
| `teamA_c01_prelabel.xml` | 5 | | `teamA_c06_prelabel.xml` | 6 |
| `teamA_c02_prelabel.xml` (overlap) | 10 | | `teamA_c07_prelabel.xml` (overlap) | 7 |
| `teamA_c03_prelabel.xml` | 3 | | `teamA_c08_prelabel.xml` | 14 |
| `teamA_c04_prelabel.xml` | 6 | | `teamA_c09_prelabel.xml` | 3 |
| `teamA_c05_prelabel.xml` | 3 | | `teamA_c10_prelabel.xml` | 3 |

## Import into your CVAT task

1. Your task must hold the 20 frames of that clip (`team_cNN_001…020.jpg`, natural sort) and the 4 labels
   from `scripts/cvat/labels.json` (`traffic_light`, `traffic_sign`, `drivable`, `lane`) with the same names.
2. Task page → **Actions → Upload annotations** → format **CVAT 1.1** → pick the clip's XML.
   Uploading replaces anything already in the task.
3. Overlap clips (c02, c07): every annotator imports the same file into their own `annN` task and corrects it
   alone — no talking until Task 5. Do **not** import into the `gold` task.

## While reviewing (guideline v0)

- `sign_group` and `line_type` are `unknown` — set them. `traffic_light.color` and `lane.line_color` are guesses.
- Usual fixes: `drivable` cut around vehicles / over the hood; countdown displays boxed as `traffic_light`
  (delete); shop signs boxed as `traffic_sign` (delete); lanes missing or only one dash (c02, c10: none).
- Count every track as accept / edit / delete / missed for `reports/prelabel_report.md`.
