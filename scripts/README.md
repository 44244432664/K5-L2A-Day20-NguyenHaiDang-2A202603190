# Scripts

Coach/student helpers (Python stdlib, ffmpeg): `iaa_video`, `prelabel_acceptance`, `check_tracks`, `gold_compare`, `make_clips`.
Source: Lab-K5/K5-L23-Day20-SVM-Student. Cut clips:

    ffmpeg -ss START -t 10 -i input.mp4 -vf "fps=5,scale=1280:-2" -an -c:v libx264 -crf 20 clip_01.mp4
