"""Per-clip colour statistics (neutral-pixel white balance + exposure) to match clips before the common grade."""
import subprocess, numpy as np, json, os, sys
RAW = os.environ.get("RAW_DIR", "/home/user/raw")
out = {}
for f in sorted(os.listdir(RAW)):
    n = f[:-4]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{RAW}/{f}", "-vf", "fps=1/4,scale=135:240", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, 240, 135, 3).astype(np.float32) / 255
    px = a.reshape(-1, 3)
    mx, mn = px.max(1), px.min(1)
    lum = px @ [0.2126, 0.7152, 0.0722]
    neu = px[((mx - mn) / (mx + 1e-6) < 0.18) & (lum > 0.25) & (lum < 0.85)]
    m = neu.mean(0)
    out[n] = dict(rg=float(m[0] / m[1]), bg=float(m[2] / m[1]), luma=float(lum.mean()), p95=float(np.percentile(lum, 95)), p5=float(np.percentile(lum, 5)), neutral_frac=float(len(neu) / len(px)))
    print(n, ' '.join(f'{k}={v:.3f}' for k, v in out[n].items()))
json.dump(out, open(os.path.join(os.path.dirname(__file__), "..", "colorstats.json"), "w"), indent=1)
