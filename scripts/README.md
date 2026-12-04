# Scripts

From the class repo `K5-L23-Day20-SVM-Student` (Python stdlib + ffmpeg):

| Script | Task | Purpose |
|---|---|---|
| `make_clips` | 0 | read `sources.csv`, cut 4 s → 20 frames @1280 px, contact sheet |
| `check_dataset` | 0, 6 | check 10×20 frames, naming, duplicates, `sources.csv` (QCD-25, 27) |
| `prelabel_acceptance` | 2 | count keep / edit / delete / missed per track |
| `iaa_video` | 4, 6 | F1, polyline deviation, kappa, ID switch, flicker |
| `check_tracks` | 3, 6 | partial auto-check of QCV-21…24 |
| `gold_compare` | 6 | compare annotators with team-gold, apply decision rule |

Manual frame cut (example, v01 starting at 00:01:23):

    mkdir -p frames/c01
    ffmpeg -ss 00:01:23 -i raw/v01.mp4 -vf "fps=5,scale=1280:-2" -frames:v 20 -q:v 2 frames/c01/teamA_c01_%03d.jpg
