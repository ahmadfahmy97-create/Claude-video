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
CACHE = f"{ROOT}/data/base_faces.json"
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
        faces[n * STEP] = [[float(v) * 2 for v in r[:4]] for r in (f if f is not None else []) if r[3] > 22]
        n += 1
    json.dump(faces, open(CACHE, "w"))
faces = {int(k): v for k, v in json.load(open(CACHE)).items()}


def zoom_at(t):
    z = 1.0
    for k in tl["zooms"]:
        if k["start"] <= t:
            z = k["scale"]
    return z


CANDIDATES = [1290, 1400, 1180, 1060, 940, 820]
moved = 0
# one height per spoken sentence (piece) so captions do not jump around mid-sentence
groups = {}
for c in tl["captions"]:
    groups.setdefault(c["pid"], []).append(c)
for pid, cs in groups.items():
    chars = max(len(" ".join(w["text"] for w in c["words"])) for c in cs)
    h = (1 if chars <= 18 else 2) * 86 + 20
    f0, f1 = int(cs[0]["start"] * FPS), int(cs[-1]["end"] * FPS)
    boxes = []
    for f in range(f0 - f0 % STEP, f1 + 1, STEP):
        z = zoom_at(f / FPS)
        for x, y, w, hh in faces.get(f, []):
            # same transform as Remotion (scale about 50% / 38%)
            X0 = 540 + (x - 540) * z
            Y0 = 730 + (y - 730) * z
            boxes.append((X0 - 0.1 * w * z, Y0 - 0.15 * hh * z, X0 + 1.1 * w * z, Y0 + 1.25 * hh * z))

    def cost(cy):
        top, bot = cy - h / 2, cy + h / 2
        return sum(max(0, min(940, x1) - max(60, x0)) * max(0, min(bot, y1) - max(top, y0)) for x0, y0, x1, y1 in boxes)

    cands = [c for c in CANDIDATES if h < 120 or c + h / 2 <= 1480]
    base = cost(CANDIDATES[0])
    best = min(cands, key=lambda cy: (cost(cy), cands.index(cy))) if base > 3000 else CANDIDATES[0]
    for c in cs:
        c["y"] = best
    moved += best != CANDIDATES[0]
    if best != CANDIDATES[0]:
        print(f"  {cs[0]['start']:6.1f}s -> y={best}  ({' '.join(w['text'] for w in cs[0]['words'])} ...)")
json.dump(tl, open(f"{ROOT}/src/timeline.json", "w"), ensure_ascii=False, indent=1)
print(f"sentences moved off faces: {moved}/{len(groups)}")
