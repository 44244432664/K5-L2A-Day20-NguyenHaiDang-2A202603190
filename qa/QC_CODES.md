# QC codes

Keep QC1-01…QC1-12 and QC2-13…QC2-20 from Day 11 / Day 20. Video additions:

| Code | Group | Check | Severity |
|---|---|---|---|
| QCV-21 | ID | One ID per object across the clip; never merge two objects | major |
| QCV-22 | Attribute | No flicker; change only on real change | major |
| QCV-23 | Geometry | No jump > 10 px between adjacent frames (not caused by motion) | minor |
| QCV-24 | Track lifecycle | Track starts/ends when object enters/leaves; use `occluded` | major |

Decision: sample < 60 → check more; ≥ 1 severe → Rework; major errors > 5% → Rework; unresolved ambiguity → Hold; else Release.
