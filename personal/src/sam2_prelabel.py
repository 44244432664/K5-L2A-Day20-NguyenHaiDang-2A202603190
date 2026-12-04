"""Pre-label the Day 20 clips with Grounding DINO prompts + SAM2.1 video tracking.

For each clip (20 frames) the script:
1. detects `traffic light`, `traffic sign`, `road`, `lane marking` on keyframes with Grounding DINO;
2. tracks every new detection through all frames (forward and backward) with SAM2.1 video;
3. converts masks to the CVAT schema in labels.json: box (traffic_light, traffic_sign),
   polygon (drivable), polyline (lane);
4. writes one "CVAT for video 1.1" XML per clip to personal/prelabel/ (+ preview JPGs).

Attributes the model cannot know are left as "unknown" for the reviewer; light color and
lane color are estimated from pixel colors. Import with cvat_import_prelabel.py.

Run with the pre-label venv:  personal\\.venv-prelabel\\Scripts\\python.exe personal\\src\\sam2_prelabel.py
"""
import argparse
import json
import sys
import time
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

import cv2
import numpy as np
import torch
from PIL import Image
from skimage.morphology import skeletonize
from transformers import (AutoModelForZeroShotObjectDetection, AutoProcessor,
                          Sam2VideoModel, Sam2VideoProcessor)

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

# Grounding DINO phrase -> CVAT label
PROMPTS = {"traffic light": "traffic_light", "traffic sign": "traffic_sign",
           "road": "drivable", "lane marking": "lane"}
TEXT = ". ".join(PROMPTS) + "."
MIN_SIDE = 12          # guideline v0: boxes need >= 12 px on the shorter side
MIN_MASK_PX = 40       # smaller masks count as "not visible"
MAX_PER_CLASS = 12     # per keyframe, after NMS
KEY_STEP = 4           # emit a CVAT keyframe every N frames (CVAT interpolates between)
# Largest plausible box as a fraction of the frame; bigger = SAM leaked into sky/buildings.
MAX_BOX_FRAC = {"traffic_light": 0.02, "traffic_sign": 0.06}


def detect(det_proc, det_model, image, box_thr, text_thr, device):
    inputs = det_proc(images=image, text=TEXT, return_tensors="pt").to(device)
    with torch.no_grad():
        out = det_model(**inputs)
    res = det_proc.post_process_grounded_object_detection(
        out, inputs.input_ids, threshold=box_thr, text_threshold=text_thr,
        target_sizes=[image.size[::-1]])[0]
    dets = []
    for box, score, phrase in zip(res["boxes"].tolist(), res["scores"].tolist(), res["text_labels"]):
        label = next((lab for p, lab in PROMPTS.items() if p in phrase), None)
        if label is None:
            # Phrases can come back partial ("traffic", "lane"); map by keyword.
            label = ("traffic_light" if "light" in phrase else "traffic_sign" if "sign" in phrase
                     else "lane" if "lane" in phrase or "marking" in phrase else
                     "drivable" if "road" in phrase else None)
        if label is None:
            continue
        x1, y1, x2, y2 = box
        if label in ("traffic_light", "traffic_sign") and (
                min(x2 - x1, y2 - y1) < MIN_SIDE
                or (x2 - x1) * (y2 - y1) > MAX_BOX_FRAC[label] * image.size[0] * image.size[1]):
            continue
        dets.append({"label": label, "box": [x1, y1, x2, y2], "score": score})
    keep = []
    for label in set(d["label"] for d in dets):
        cls = sorted((d for d in dets if d["label"] == label), key=lambda d: -d["score"])
        chosen = []
        for d in cls:
            if all(iou(d["box"], c["box"]) < 0.5 for c in chosen):
                chosen.append(d)
        limit = 1 if label == "drivable" else MAX_PER_CLASS
        keep += chosen[:limit]
    return keep


def iou(a, b):
    ix = max(0, min(a[2], b[2]) - max(a[0], b[0]))
    iy = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    inter = ix * iy
    union = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter
    return inter / union if union > 0 else 0.0


def mask_box(mask):
    ys, xs = np.nonzero(mask)
    if len(xs) < MIN_MASK_PX:
        return None
    return [float(xs.min()), float(ys.min()), float(xs.max() + 1), float(ys.max() + 1)]


def track(sam_proc, sam_model, frames, prompt_frame, objs, device):
    """Track objs (prompted on prompt_frame with a box, or with positive points for lanes)
    through all frames, both directions."""
    masks = {o["id"]: [None] * len(frames) for o in objs}
    for reverse in (False, True):
        session = sam_proc.init_video_session(video=frames, inference_device=device, dtype=torch.float32)
        for o in objs:  # one object per call so box- and point-prompted objects can be mixed
            if "points" in o:
                sam_proc.add_inputs_to_inference_session(
                    inference_session=session, frame_idx=prompt_frame, obj_ids=o["id"],
                    input_points=[[o["points"]]], input_labels=[[[1] * len(o["points"])]])
            else:
                sam_proc.add_inputs_to_inference_session(
                    inference_session=session, frame_idx=prompt_frame, obj_ids=o["id"],
                    input_boxes=[[o["box"]]])
            with torch.no_grad():  # build this object's memory on the prompt frame before propagating
                sam_model(inference_session=session, frame_idx=prompt_frame)
        with torch.no_grad():
            for out in sam_model.propagate_in_video_iterator(session, start_frame_idx=prompt_frame, reverse=reverse):
                m = sam_proc.post_process_masks([out.pred_masks], original_sizes=[[session.video_height, session.video_width]],
                                                binarize=True)[0]
                ids = list(getattr(out, "object_ids", None) or [o["id"] for o in objs])
                for i, oid in enumerate(ids):
                    masks[oid][out.frame_idx] = m[i, 0].cpu().numpy().astype(np.uint8)
        del session
        torch.cuda.empty_cache()
    return masks


def lane_seeds(rgb, road_mask, max_lines=8):
    """Find lane-paint candidates (thin bright white/yellow strokes on the road) as SAM point prompts.

    Grounding DINO only returns whole-road boxes for "lane marking", so lanes are prompted with
    points instead: top-hat filter -> elongated, non-horizontal components -> collinear dashes
    grouped into one line (guideline v0: a dashed line is ONE polyline).
    """
    h, w = road_mask.shape
    region = cv2.dilate(road_mask, np.ones((15, 15), np.uint8))
    region[int(h * 0.92):, :] = 0                       # hood / bottom strip
    ys = np.nonzero(region.any(1))[0]
    if len(ys) == 0:
        return []
    region[: ys.min() + 5, :] = 0
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    tophat = cv2.morphologyEx(gray, cv2.MORPH_TOPHAT, cv2.getStructuringElement(cv2.MORPH_RECT, (25, 1)))
    paint = (tophat > 28) & (region > 0) & (hsv[..., 1] < 120) | (
        (region > 0) & (hsv[..., 0] >= 15) & (hsv[..., 0] <= 35) & (hsv[..., 1] > 90) & (hsv[..., 2] > 120))
    paint = cv2.morphologyEx(paint.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(paint, 8)
    segs = []
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] < 25:
            continue
        pts = np.stack(np.nonzero(lab == i)[::-1], 1).astype(np.float32)   # (x, y)
        c = pts.mean(0)
        _, sv, vt = np.linalg.svd(pts - c, full_matrices=False)
        length = 4 * sv[0] / np.sqrt(len(pts))
        width = 4 * sv[1] / np.sqrt(len(pts)) + 1e-6
        d = vt[0]
        angle = abs(np.degrees(np.arctan2(d[1], d[0])))
        angle = min(angle, 180 - angle)                 # 0 = horizontal
        if length < 18 or length / width < 3 or angle < 15:  # blobs, text, stop lines, crosswalk bars
            continue
        segs.append({"c": c, "d": d, "pts": pts, "len": length})
    # group collinear dashes
    segs.sort(key=lambda s: -s["len"])
    lines = []
    for s in segs:
        for ln in lines:
            ref = ln[0]
            cosang = abs(float(ref["d"] @ s["d"]))
            off = s["c"] - ref["c"]
            perp = abs(off[0] * ref["d"][1] - off[1] * ref["d"][0])
            if cosang > 0.97 and perp < 12:
                ln.append(s)
                break
        else:
            lines.append([s])
    out = []
    for ln in sorted(lines, key=lambda L: -sum(s["len"] for s in L))[:max_lines]:
        if sum(s["len"] for s in ln) < 40:
            continue
        pts = np.concatenate([s["pts"] for s in ln])
        order = np.argsort(pts[:, 1])
        picks = pts[order[np.linspace(0, len(order) - 1, 3).astype(int)]]
        x1, y1 = pts.min(0)
        x2, y2 = pts.max(0)
        out.append({"label": "lane", "points": picks.tolist(), "box": [float(x1), float(y1), float(x2), float(y2)],
                    "score": 1.0})
    return out


# ---- mask -> CVAT geometry ------------------------------------------------------------

def to_polygon(mask):
    cnts, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not cnts:
        return None
    c = max(cnts, key=cv2.contourArea)
    if cv2.contourArea(c) < MIN_MASK_PX * 10:
        return None
    approx = cv2.approxPolyDP(c, max(2.0, 0.004 * cv2.arcLength(c, True)), True).reshape(-1, 2)
    return approx.tolist() if len(approx) >= 3 else None


def to_polyline(mask):
    h, w = mask.shape
    if mask.sum() > 0.03 * h * w:  # SAM leaked into the road surface: not a painted line
        return None
    n, lab, stats, _ = cv2.connectedComponentsWithStats(mask, 8)
    if n < 2:
        return None
    # keep every dash of a dashed line, drop specks
    keep = np.isin(lab, [i for i in range(1, n) if stats[i, cv2.CC_STAT_AREA] >= 15])
    skel = skeletonize(keep)
    ys, xs = np.nonzero(skel)
    if len(xs) < 15:
        return None
    pts = np.stack([xs, ys], 1).astype(np.float32)
    center = pts.mean(0)
    axis = np.linalg.svd(pts - center, full_matrices=False)[2][0]
    proj = (pts - center) @ axis
    span = proj.max() - proj.min()
    if span < 30:
        return None
    nbins = int(min(10, max(2, span // 40)))
    edges = np.linspace(proj.min(), proj.max() + 1e-6, nbins + 1)
    line = [pts[(proj >= lo) & (proj < hi)].mean(0) for lo, hi in zip(edges[:-1], edges[1:])
            if ((proj >= lo) & (proj < hi)).any()]
    line = sorted(line, key=lambda p: -p[1])  # bottom of the image upward (guideline v0)
    return [[float(x), float(y)] for x, y in line] if len(line) >= 2 else None


def light_color(img_hsv, box):
    x1, y1, x2, y2 = (int(round(v)) for v in box)
    crop = img_hsv[max(0, y1):y2, max(0, x1):x2]
    if crop.size == 0:
        return "unknown"
    h, s, v = crop[..., 0], crop[..., 1], crop[..., 2]
    lit = (v > 150) & (s > 90)
    counts = {"red": int((lit & ((h <= 10) | (h >= 170))).sum()),
              "yellow": int((lit & (h >= 15) & (h <= 35)).sum()),
              "green": int((lit & (h >= 40) & (h <= 95)).sum())}
    best = max(counts, key=counts.get)
    return best if counts[best] >= max(4, 0.03 * crop.shape[0] * crop.shape[1]) else "unknown"


def lane_color(img_hsv, mask):
    px = img_hsv[mask > 0]
    if len(px) < 10:
        return "unknown"
    h, s = np.median(px[:, 0]), np.median(px[:, 1])
    return "yellow" if 15 <= h <= 40 and s > 70 else "white"


def smooth(values, window=5):
    """Mode filter so a mutable attribute does not flicker frame to frame (guideline rule 5)."""
    out = []
    for i in range(len(values)):
        win = [v for v in values[max(0, i - window // 2): i + window // 2 + 1] if v is not None]
        out.append(Counter(win).most_common(1)[0][0] if win else None)
    return out


# ---- CVAT XML ---------------------------------------------------------------------------

def shapes_for(label, masks, hsv_frames):
    """Per-frame geometry (None = not visible) and attributes for one track."""
    geo, attrs = [], []
    for f, m in enumerate(masks):
        g = None
        if m is not None and m.sum() >= MIN_MASK_PX:
            if label in ("traffic_light", "traffic_sign"):
                g = mask_box(m)
                if g and (min(g[2] - g[0], g[3] - g[1]) < MIN_SIDE
                          or (g[2] - g[0]) * (g[3] - g[1]) > MAX_BOX_FRAC[label] * m.size):
                    g = None
            elif label == "drivable":
                g = to_polygon(m)
            else:
                g = to_polyline(m)
        geo.append(g)
        if g is None:
            attrs.append(None)
        elif label == "traffic_light":
            attrs.append({"color": light_color(hsv_frames[f], g)})
        elif label == "traffic_sign":
            attrs.append({"sign_group": "unknown"})
        elif label == "lane":
            attrs.append({"line_type": "unknown", "line_color": lane_color(hsv_frames[f], m)})
        else:
            attrs.append({})
    if label == "traffic_light":
        colors = smooth([a["color"] if a else None for a in attrs])
        attrs = [{"color": c} if a else None for a, c in zip(attrs, colors)]
    elif label == "lane":  # immutable: one value per track
        vals = [a["line_color"] for a in attrs if a]
        color = Counter(vals).most_common(1)[0][0] if vals else "unknown"
        attrs = [{"line_type": "unknown", "line_color": color} if a else None for a in attrs]
    return geo, attrs


def write_xml(path, clip, size, tracks, n_frames):
    root = ET.Element("annotations")
    ET.SubElement(root, "version").text = "1.1"
    meta = ET.SubElement(ET.SubElement(root, "meta"), "task")
    ET.SubElement(meta, "name").text = clip
    ET.SubElement(meta, "size").text = str(n_frames)
    tag = {"traffic_light": "box", "traffic_sign": "box", "drivable": "polygon", "lane": "polyline"}
    tid = 0
    for t in tracks:
        visible = [i for i, g in enumerate(t["geo"]) if g is not None]
        if len(visible) < 2:  # single-frame blips are more likely noise than a track
            continue
        el = ET.SubElement(root, "track", id=str(tid), label=t["label"], source="auto")
        tid += 1
        last_geo, last_attr = None, None
        for f in range(visible[0], n_frames):
            g, a = t["geo"][f], t["attrs"][f]
            prev_vis = f > visible[0] and t["geo"][f - 1] is not None
            next_vis = f + 1 < n_frames and t["geo"][f + 1] is not None
            changed = a is not None and last_attr is not None and a != last_attr
            if g is None:
                if prev_vis:  # object left / hidden: close the segment
                    shape(el, tag[t["label"]], f, last_geo, last_attr, outside=True)
                continue
            key = (f == visible[0] or not prev_vis or not next_vis or changed
                   or (f - visible[0]) % KEY_STEP == 0 or f == n_frames - 1)
            if key:
                shape(el, tag[t["label"]], f, g, a, outside=False)
            last_geo, last_attr = g, a
    ET.indent(root)
    ET.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)
    return tid


def shape(track_el, tag, frame, geo, attrs, outside):
    common = {"frame": str(frame), "outside": str(int(outside)), "occluded": "0", "keyframe": "1", "z_order": "0"}
    if tag == "box":
        x1, y1, x2, y2 = geo
        el = ET.SubElement(track_el, "box", **common, xtl=f"{x1:.2f}", ytl=f"{y1:.2f}", xbr=f"{x2:.2f}", ybr=f"{y2:.2f}")
    else:
        el = ET.SubElement(track_el, tag, **common, points=";".join(f"{x:.2f},{y:.2f}" for x, y in geo))
    for k, v in (attrs or {}).items():
        ET.SubElement(el, "attribute", name=k).text = v


def preview(path, frame, tracks, f):
    img = cv2.cvtColor(np.array(frame), cv2.COLOR_RGB2BGR)
    colors = {"traffic_light": (48, 59, 255), "traffic_sign": (255, 122, 0), "drivable": (89, 199, 52), "lane": (0, 204, 255)}
    for t in tracks:
        g = t["geo"][f]
        if g is None:
            continue
        c = colors[t["label"]]
        if t["label"] in ("traffic_light", "traffic_sign"):
            cv2.rectangle(img, (int(g[0]), int(g[1])), (int(g[2]), int(g[3])), c, 2)
            txt = t["attrs"][f].get("color", "") if t["label"] == "traffic_light" else "sign"
            cv2.putText(img, txt, (int(g[0]), int(g[1]) - 3), cv2.FONT_HERSHEY_SIMPLEX, 0.5, c, 1)
        else:
            pts = np.array(g, np.int32).reshape(-1, 1, 2)
            cv2.polylines(img, [pts], t["label"] == "drivable", c, 2 if t["label"] == "drivable" else 3)
    cv2.imwrite(str(path), img, [cv2.IMWRITE_JPEG_QUALITY, 85])


def run_clip(clip, args, models, device):
    det_proc, det_model, sam_proc, sam_model = models
    paths = sorted((args.repo_root / "frames" / clip).glob("*.jpg"))
    frames = [Image.open(p).convert("RGB") for p in paths]
    hsv = [cv2.cvtColor(np.array(f), cv2.COLOR_RGB2HSV) for f in frames]
    n = len(frames)
    tracks, next_id = [], 1
    for kf in range(0, n, args.det_every):
        # "lane marking" from Grounding DINO is a whole-road box; lanes come from lane_seeds below.
        dets = [d for d in detect(det_proc, det_model, frames[kf], args.box_thr, args.text_thr, device)
                if d["label"] != "lane"]
        new = []
        for d in dets:
            # Skip detections already covered by an existing track at this keyframe.
            covered = any(t["label"] == d["label"] and t["masks"][kf] is not None
                          and (b := mask_box(t["masks"][kf])) is not None and iou(b, d["box"]) >= 0.3
                          for t in tracks)
            if d["label"] == "drivable" and any(t["label"] == "drivable" for t in tracks):
                covered = True
            if not covered:
                new.append({**d, "id": next_id})
                next_id += 1
        if new:
            masks = track(sam_proc, sam_model, frames, kf, new, device)
            for d in new:
                tracks.append({"label": d["label"], "masks": masks[d["id"]], "score": d["score"]})
        # Lanes: point prompts from paint candidates inside this keyframe's road mask.
        road = next((t["masks"][kf] for t in tracks if t["label"] == "drivable" and t["masks"][kf] is not None), None)
        if road is None:
            continue
        lanes = []
        for s in lane_seeds(np.array(frames[kf]), road):
            pts = np.array(s["points"], int)
            covered = any(t["label"] == "lane" and t["masks"][kf] is not None
                          and cv2.dilate(t["masks"][kf], np.ones((9, 9), np.uint8))[pts[:, 1], pts[:, 0]].sum() >= 2
                          for t in tracks)
            if not covered:
                lanes.append({**s, "id": next_id})
                next_id += 1
        if lanes:
            masks = track(sam_proc, sam_model, frames, kf, lanes, device)
            for d in lanes:
                tracks.append({"label": "lane", "masks": masks[d["id"]], "score": d["score"]})
    for t in tracks:
        t["geo"], t["attrs"] = shapes_for(t["label"], t["masks"], hsv)
    out_xml = args.out / f"{args.team}_{clip}_prelabel.xml"
    n_tracks = write_xml(out_xml, clip, frames[0].size, tracks, n)
    (args.out / "preview").mkdir(exist_ok=True)
    for f in (0, n // 2, n - 1):
        preview(args.out / "preview" / f"{clip}_{f + 1:03}.jpg", frames[f], tracks, f)
    counts = Counter(t["label"] for t in tracks if sum(g is not None for g in t["geo"]) >= 2)
    return n_tracks, dict(counts)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--repo-root", type=Path, default=ROOT)
    parser.add_argument("--out", type=Path, default=ROOT / "personal" / "prelabel")
    parser.add_argument("--team", default="teamA")
    parser.add_argument("--only", help="comma-separated clip IDs (default: all frames/cNN)")
    parser.add_argument("--det-model", default="IDEA-Research/grounding-dino-base")
    parser.add_argument("--sam-model", default="facebook/sam2.1-hiera-small")
    parser.add_argument("--det-every", type=int, default=5, help="run the detector every N frames")
    parser.add_argument("--box-thr", type=float, default=0.30)
    parser.add_argument("--text-thr", type=float, default=0.25)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    clips = args.only.split(",") if args.only else sorted(p.name for p in (args.repo_root / "frames").iterdir() if p.is_dir())
    print(f"device={device} detector={args.det_model} sam={args.sam_model} clips={','.join(clips)}")
    det_proc = AutoProcessor.from_pretrained(args.det_model)
    det_model = AutoModelForZeroShotObjectDetection.from_pretrained(args.det_model).to(device).eval()
    sam_proc = Sam2VideoProcessor.from_pretrained(args.sam_model)
    sam_model = Sam2VideoModel.from_pretrained(args.sam_model).to(device).eval()
    summary = {}
    for clip in clips:
        t0 = time.time()
        n_tracks, counts = run_clip(clip, args, (det_proc, det_model, sam_proc, sam_model), device)
        summary[clip] = counts
        print(f"{clip}: {n_tracks} tracks {counts} ({time.time() - t0:.0f}s)", flush=True)
    (args.out / "summary.json").write_text(json.dumps({"detector": args.det_model, "sam": args.sam_model,
                                                       "box_thr": args.box_thr, "text_thr": args.text_thr,
                                                       "clips": summary}, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
