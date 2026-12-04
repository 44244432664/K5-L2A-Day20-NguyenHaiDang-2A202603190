> **Team decision needed:** The remote draft in [guideline_v0_remote_draft.md](guideline_v0_remote_draft.md) differs in classes, attributes, and tracking rules. This local draft matches the current CVAT label schema, but neither draft has been confirmed as the team standard. Reconcile them before annotation or CVAT setup.

# Guideline v0 (one page)

Scope: road elements only (Guideline Road v2.0). Vehicles, pedestrians and cyclists are **never** labeled;
when they hide a road element, that element gets `occluded`. CVAT schema: `scripts/cvat/labels.json`.

## Core classes (4 from Road v2.0) and why
| Class | Geometry | Required attributes | Reason |
|---|---|---|---|
| `traffic_light` | box | `color`: red / yellow / green / off / unknown — **mutable** | ≥ 2 clips must be signalized intersections; light color is the attribute most likely to flicker, so it tests our video rules. Pre-label YOLO-COCO finds lights but gives no color. |
| `traffic_sign` | box | `sign_group`: prohibitory / warning / mandatory / informational / auxiliary / unknown | ≥ 2 clips must be sign-heavy; VN has old + new signs mixed. Pre-label YOLO-COCO only knows `stop sign`, so this measures what the model misses. |
| `drivable` | polygon | — | ≥ 2 clips are alleys / faded / no-marking roads where `lane` gives nothing; drivable area is the only road-shape label there. |
| `lane` | polyline | `line_type`: solid / dashed / double_solid / solid_dashed / unknown · `line_color`: white / yellow / unknown | ≥ 2 clips have clear markings; motorbikes covering lanes is the main VN ID-switch risk. Pre-label from YOLOP / UFLD. |

Not chosen in v0: `road_curb`, `crosswalk`, `stop_line`, `road_arrow`, `road_text` — fewer per clip, and
`drivable` already covers most of the road edge. Revisit in v1 only through a CR form.

**Drawing rules per class**
- **Boxes** (`traffic_light`, `traffic_sign`): tight around the housing / sign face incl. its border; not the pole.
  Only label objects facing our direction and ≥ 12 px on the shorter side. A light's countdown display is
  **not** part of the light box. An auxiliary plate under a sign is its own box with `sign_group=auxiliary`.
- **`lane`**: one polyline per painted line, points from the bottom of the image upward to where the line is
  no longer distinguishable. A dashed line is **one** polyline across its gaps. A double line is one polyline
  (`double_solid` / `solid_dashed`), drawn along its center.
- **`drivable`**: one polygon for the paved surface a car could legally drive on, both directions, without
  crossing a curb, barrier or median. Exclude sidewalks. Include the road under vehicles (do not cut holes).
- `unknown` only when the value truly cannot be read (too small, blurred, back-lit); never as a shortcut.

## Five key video rules
1. **Stable ID:** one object = one track for the whole clip. Never reuse an ID for another object; never merge
   two lines into one track.
2. **Occlusion handling:** while a vehicle/person hides **≥ 20 %** of an object, set `occluded` on those frames
   and keep the track. If the object is fully hidden for **≤ 5 frames (1 s)** and reappears where expected,
   keep the old ID (mark the hidden frames `outside`). Hidden > 5 frames, or not sure it is the same object →
   new track + one row in `edge_cases.csv`.
3. **When a track ends:** at the first frame the object leaves the image, drops below 12 px, or passes the
   no-label zones below — set `outside` there. Do not keep a shrinking box on an object that is gone.
4. **When a new track starts:** at the first frame the object is visible and meets the minimum size — not
   when it first becomes easy to read. Unreadable attributes start as `unknown` and are updated when readable.
5. **Attributes over time:** only `traffic_light.color` may change inside a track, and only at the exact frame
   the lamp really changes. Everything else is set once per track. Draw at keyframes and let CVAT interpolate;
   fix only frames that drift (no redrawing every frame).

## No-label zones
Overlay text (time, speed, GPS), hood, windshield dirt:
- **Dashcam overlay** (time, date, speed, GPS, logo): do not draw inside it. A `lane` / `drivable` running
  under the overlay stops at the overlay edge (not `occluded`). GPS is blurred in any image leaving the team.
- **Hood / dashboard:** everything below the hood line is excluded; `drivable` and `lane` end at the hood line.
- **Windshield dirt, wipers, reflections, phone mount:** never label reflections. If dirt or a wiper hides an
  object, treat it like occlusion (`occluded`, same rule 2).
- Plates and faces are not labeled, only blurred for privacy.

## Open cases
- Light with two lamps lit (e.g. red + green arrow) — which `color`? (v0: the round lamp; log the case)
- Flashing yellow / blinking lamp captured "off" on some frames — `off` or keep `yellow`?
- Faded lane line visible on some frames only — one track with gaps or separate tracks?
- Alley with no curb: where does `drivable` end (parked motorbikes, shop fronts, dirt shoulder)?
- Temporary / hand-made signs and banners — `traffic_sign` or not?
- Old and new sign of the same meaning on one pole — two boxes or one?
