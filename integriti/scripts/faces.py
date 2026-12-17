"""Move captions off faces: detect every face in public/footage/base.mp4 (YuNet) and give each
caption page the first candidate height that does not cover anybody's face.
Updates src/timeline.json in place (adds `y` to captions).

Usage: python3 scripts/faces.py
"""
import json
import os
import subprocess

import cv2
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL = os.environ.get("YUNET", "/home/user/models/yunet.onnx")
W, H, STEP = 540, 960, 3  # half resolution, 10 fps
CACHE = f"{ROOT}/data/base_faces_v2.json"
VIDEO = f"{ROOT}/public/footage/base.mp4"

tl = json.load(open(f"{ROOT}/src/timeline.json"))
FPS = tl["fps"]

if not os.path.exists(CACHE) or os.path.getmtime(CACHE) < os.path.getmtime(VIDEO):
    det = cv2.FaceDetectorYN.create(MODEL, "", (W, H), 0.6)
    proc = subprocess.Popen(["ffmpeg", "-v", "error", "-i", VIDEO, "-vf", f"select='not(mod(n\\,{STEP}))',scale={W}:{H}",
                             "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    faces, n = {}, 0
    while True:
        b = proc.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        _, f = det.detect(np.frombuffer(b, np.uint8).reshape(H, W, 3))
        faces[n * STEP] = [[float(v) * 2 for v in r[:4]] for r in (f if f is not None else []) if r[3] > 12]
        n += 1
    json.dump(faces, open(CACHE, "w"))
faces = {int(k): v for k, v in json.load(open(CACHE)).items()}


def zoom_at(t):
    z = 1.0
    for k in tl["zooms"]:
        if k["start"] <= t:
            z = k["scale"]
    return z




def face_boxes(t0, t1):
    out = []
    f0, f1 = int(t0 * FPS), int(t1 * FPS)
    for f in range(f0 - f0 % STEP, f1 + 1, STEP):
        z = zoom_at(f / FPS) * 1.02  # + drift margin
        for x, y, w, hh in faces.get(f, []):
            # same transform as Remotion (scale about 50% / 38%)
            X0 = 540 + (x - 540) * z
            Y0 = 730 + (y - 730) * z
            out.append((X0 - 0.05 * w * z, Y0 - 0.12 * hh * z, X0 + 1.05 * w * z, Y0 + 1.05 * hh * z))
    return out


def overlap(boxes, cy, h, x0=60, x1=940):
    top, bot = cy - h / 2, cy + h / 2
    return sum(max(0, min(x1, b[2]) - max(x0, b[0])) * max(0, min(bot, b[3]) - max(top, b[1])) for b in boxes)


# Everything goes to the TOP of the safe area (y 230+) unless that would cover a face;
# then the next free height further down is used.
TOP = [y for y in range(300, 1441, 20)]
placed = []  # (t0, t1, top, bottom) already used by graphics/captions
GFX_H = {"kicker": 64, "sticker": 150, "stamp": 160, "question": 250}
WIDTH = {"kicker": (300, 700), "sticker": (250, 750), "stamp": (220, 780)}


def place(t0, t1, h, xr=(60, 940), prefer=300):
    boxes = face_boxes(t0, t1)
    for b in placed:
        if b[0] < t1 and t0 < b[1]:
            boxes.append((60, b[2], 940, b[3]))
            boxes.append((60, b[2], 940, b[3]))  # count other overlays double
    cands = [y for y in TOP if y - h / 2 >= 232 and y + h / 2 <= 1480 and y >= prefer]
    scored = [(overlap(boxes, y, h, *xr), abs(y - prefer), y) for y in cands]
    free = [x for x in scored if x[0] < 1500]
    best = min(free)[2] if free else min(scored)[2]
    placed.append((t0, t1, best - h / 2, best + h / 2))
    return best, (min(scored)[0] if not free else 0)


report = []
for g in sorted(tl["gfx"], key=lambda g: ["question", "stamp", "sticker", "kicker"].index(g["type"]) if g["type"] in GFX_H else 9):
    if g["type"] not in GFX_H:
        continue
    g["y"], bad = place(g["start"], g["start"] + g["dur"], GFX_H[g["type"]], WIDTH.get(g["type"], (60, 940)))
    report.append(f"  gfx {g['type']:8s} {g['start']:6.1f}s -> y={g['y']}" + (" (best possible)" if bad else ""))

# one height per sentence *per shot*: the caption only moves when the picture cuts
import bisect
cuts = tl["cuts"]
groups = {}
for c in tl["captions"]:
    groups.setdefault((c["pid"], bisect.bisect_right(cuts, (c["start"] + c["end"]) / 2)), []).append(c)
for pid, cs in groups.items():
    chars = max(len(" ".join(w["text"] for w in c["words"])) for c in cs)
    h = (1 if chars <= 21 else 2) * 76 + 20
    y, bad = place(cs[0]["start"], cs[-1]["end"], h)
    for c in cs:
        c["y"] = y
    report.append(f"  cap {cs[0]['start']:6.1f}s -> y={y}  ({' '.join(w['text'] for w in cs[0]['words'])} ...)" + (" (best possible)" if bad else ""))
json.dump(tl, open(f"{ROOT}/src/timeline.json", "w"), ensure_ascii=False, indent=1)
print("\n".join(report))
