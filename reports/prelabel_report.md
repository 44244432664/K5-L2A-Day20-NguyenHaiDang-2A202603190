# Pre-label report

- Model(s) / pipeline (mark if coach fallback): own pipeline, not the class fallback.
  Grounding DINO base (`IDEA-Research/grounding-dino-base`, text prompts `traffic light`, `traffic sign`, `road`)
  on frames 1/6/11/16 → boxes prompt **SAM2.1 hiera-small** video tracking (forward + backward) →
  box (`traffic_light`, `traffic_sign`), polygon (`drivable`). `lane`: Grounding DINO only returns whole-road
  boxes, so lanes are prompted with points from a paint detector (top-hat, white/yellow) inside the SAM road mask.
  Light `color` from HSV + 5-frame mode filter; `line_color` from HSV; `sign_group`, `line_type` = `unknown`.
  Script: `personal/src/sam2_prelabel.py`; imported into all `annN` tasks (gold tasks empty).
- Clip tested: all 10 clips pre-labeled (60 tracks); review table below uses c02 _(fill after review)_.

Known weak spots seen in previews (check first): `drivable` follows visible road around vehicles and can
include the hood (guideline: include road under vehicles, exclude hood); light countdown displays detected as
`traffic_light`; shop signs detected as `traffic_sign`; night/wet lanes found as single dashes or not at all
(c02, c10: no lanes).

| Class | Tracks reviewed | accept | edit | delete | missed | ID switch (before fix) |
|---|---|---|---|---|---|---|
| | | | | | | |

## 3 places the model missed (→ edge cases)
1.
2.
3.

## Decision for Round 1 (2 lines)
