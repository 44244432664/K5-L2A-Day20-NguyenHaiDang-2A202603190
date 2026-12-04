# QC codes

Keep QC1-01…QC1-12 and QC2-13…QC2-20 from Day 11 / Day 20. Video additions:

| Code | Group | Check | Severity |
|---|---|---|---|
| QCV-21 | ID | One ID per object across the clip; never merge two objects | major |
| QCV-22 | Attribute | No flicker; change only on real change | major |
| QCV-23 | Geometry | No jump > 10 px between adjacent frames (not caused by motion) | minor |
| QCV-24 | Track lifecycle | Track starts/ends when object enters/leaves; use `occluded` | major |

| QCD-25 | Source | Every clip has a valid `sources.csv` row (source + license/consent). Missing info → Hold; disallowed source → drop clip | severe |
| QCD-26 | Privacy | Images leaving the team folder have plates/faces blurred, no GPS | major |
| QCD-27 | Format | Exactly 20 frames/clip, 1280 px wide, correct naming/order, no duplicate frames | minor |

## Decision rule (in order)
1. Sample < 60 labels → check more.
2. ≥ 1 severe → Rework (QCD-25 missing info → Hold).
3. Major errors > 5% of checked labels → Rework.
4. Ambiguous case awaiting coach → Hold.
5. Otherwise Release.
