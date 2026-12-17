"""Build the Hari Integriti FAMA 2026 highlight from scripts/edl.py.

Outputs
  public/footage/base.mp4   picture only (cut, cropped to 9:16, graded, 30 fps)
  public/audio/mix.wav      full mix: cleaned dialogue + natural sound + ducked music + SFX
  src/timeline.json         captions, graphics, zooms, sections (for Remotion)
  deliverables/subtitles.srt, deliverables/edl.csv, deliverables/edl_audio.csv

Usage: python3 scripts/build.py [--skip-video]
"""
import csv
import difflib
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
import edl  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.environ.get("RAW_DIR", "/home/user/raw_int")
WORK = os.environ.get("WORK_DIR", "/home/user/work_int/build")
FACES = f"{ROOT}/data"
FPS, SR = 30, 48000
DSC_OFF = 38.1055  # DSC_7098 time = 0532 time - DSC_OFF
SKIP_VIDEO = "--skip-video" in sys.argv
for d in (WORK, f"{ROOT}/public/footage", f"{ROOT}/public/audio", f"{ROOT}/deliverables"):
    os.makedirs(d, exist_ok=True)

FILES = {"DSC": "DSC_7098.MOV"}
DRIVE = {'0525': 'DJI_20261217091545_0525_D.MP4', '0526': 'DJI_20261217091903_0526_D.MP4', '0527': 'DJI_20261217092224_0527_D.MP4', '0528': 'DJI_20261217092355_0528_D.MP4', '0529': 'DJI_20261217092551_0529_D.MP4', '0530': 'DJI_20261217092614_0530_D.MP4', '0531': 'DJI_20261217092647_0531_D.MP4', '0532': 'DJI_20261217092749_0532_D.MP4', '0534': 'DJI_20261217094056_0534_D.MP4', '0535': 'DJI_20261217094324_0535_D.MP4', '0536': 'DJI_20261217094413_0536_D.MP4', '0537': 'DJI_20261217094748_0537_D.MP4', '0547': 'DJI_20261217095427_0547_D.MP4', '0548': 'DJI_20261217095744_0548_D.MP4', '0549': 'DJI_20261217100448_0549_D.MP4', 'DSC': 'DSC_7098.MOV'}
SIZE = {"DSC": (3840, 2160), "0532": (1080, 1920)}


def path(clip):
    return f"{RAW}/{FILES.get(clip, clip + '.MP4')}"


def size(clip):
    if clip in SIZE:
        return SIZE[clip]
    return (1512, 2688) if clip <= "0531" else (1080, 1920)


# ------------------------------------------------------------------ words (for caption timing)
TURBO = {}
for f in os.listdir(f"{ROOT}/transcripts"):
    if f.endswith(".json") and f != "words_v3.json":
        d = json.load(open(f"{ROOT}/transcripts/{f}"))
        TURBO[d["clip"]] = [(w["s"], w["e"], w["w"]) for s in d["segments"] for w in s["words"]]
V3 = json.load(open(f"{ROOT}/transcripts/words_v3.json"))


def words_in(clip, i, o):
    for key, ws in V3.items():
        c, s = key.split("_")
        if c == clip and ws and float(s) <= i and ws[-1][1] >= o - 0.3:
            return [(a, b, w) for a, b, w, _ in ws if a >= i - 0.3 and b <= o + 0.3]
    return [w for w in TURBO.get(clip, []) if w[0] >= i - 0.3 and w[1] <= o + 0.3]


# ------------------------------------------------------------------ music beat grid
def load_audio(file, ss=None, t=None, ch=1, sr=SR):
    cmd = ["ffmpeg", "-v", "error"]
    if ss is not None:
        cmd += ["-ss", f"{max(ss, 0):.4f}"]
    if t is not None:
        cmd += ["-t", f"{t:.4f}"]
    cmd += ["-i", file, "-vn", "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"]
    a = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32)
    return a.reshape(-1, ch) if ch > 1 else a


MUSIC_FILE = f"{ROOT}/public/music/{edl.MUSIC}.mp3"
# Measured on the kick pattern (2-bar loop = 5.108 s): 93.97 BPM, first downbeat 0.34 s.
PERIOD, PHASE = 5.108 / 8, 0.34
print(f"music beat period {PERIOD:.4f}s ({60 / PERIOD:.2f} BPM) phase {PHASE:.3f}s")


def snap_beat(src):
    return PHASE + round((src - PHASE) / PERIOD) * PERIOD


# ------------------------------------------------------------------ layout
pieces, shots, sfx, gfx, zooms, sections, music_cues, nat = [], [], [], [], [], [], [], []
t = 0.0
for sec in edl.SECTIONS:
    s0 = t
    ps = []
    cur = s0 + sec.get("lead", 0.0)
    for k, a in enumerate(sec["audio"]):
        if k:
            cur += a["gap"]
        p = dict(a, t0=cur, t1=cur + a["o"] - a["i"], sec=sec["id"])
        ps.append(p)
        cur = p["t1"]
    if ps:
        end = cur + sec.get("dur_after", sec.get("tail", 0.0))
    else:
        end = s0 + sec["dur_beats"] * PERIOD
    # keep every section boundary on a frame
    end = round(end * FPS) / FPS

    def anchor(a, ps=ps, s0=s0, end=end):
        if isinstance(a, (int, float)):
            return s0 + a
        if a[0] == "a":
            return ps[a[1]]["t0"] + a[2]
        if a[0] == "ae":
            return ps[a[1]]["t1"] + a[2]
        if a[0] == "b":
            return s0 + a[1] * PERIOD
        if a[0] == "end":
            return end + a[1]
        raise ValueError(a)

    if "music" in sec:
        music_cues.append((s0, snap_beat(sec["music"])))
    if "music_anchor" in sec:
        anc, src = sec["music_anchor"]
        ta = anchor(anc)
        music_cues.append((s0, snap_beat(src) - (ta - s0)))

    vs = sorted(sec["video"], key=lambda v: anchor(v["at"]))
    starts = [max(s0, min(end, anchor(v["at"]))) for v in vs]
    assert abs(starts[0] - s0) < 1e-6, f"{sec['id']}: first shot must start at 0"
    for j, v in enumerate(vs):
        st, en = starts[j], starts[j + 1] if j + 1 < len(vs) else end
        if en - st < 1 / FPS:
            continue
        if v["src"] is None:  # lip-sync to the dialogue
            spk = [p for p in ps if p["clip"] == "0532"]
            def smap(t):
                ref = [p for p in spk if p["t0"] <= t + 1e-6] or spk[:1]
                return ref[-1]["i"] + (t - ref[-1]["t0"])

            # cut only where the source really jumps (a jump cut), not where it simply continues
            cuts = [st] + [p["t0"] for p in spk if st + 0.05 < p["t0"] < en - 0.05
                           and abs(smap(p["t0"] - 0.001) + 0.001 - p["i"]) > 0.08] + [en]
            for n in range(len(cuts) - 1):
                a, b = cuts[n], cuts[n + 1]
                ref = [p for p in spk if p["t0"] <= a + 1e-6] or spk[:1]
                p = ref[-1]
                src = p["i"] + (a - p["t0"])
                if v["clip"] == "DSC":
                    src -= DSC_OFF
                z = v["z"]
                if v["clip"] == "DSC":
                    # tighter 4K framing (1.4x+) so the head sits lower and the top of the frame stays
                    # free for captions/stickers; still >= 1285 source px per 1920 output px
                    z = 1.4 + (z - 1.0) * 0.25
                z *= (1.04 if v["clip"] == "DSC" else 1.12) if n % 2 else 1.0
                shots.append(dict(v, src=src, t0=a, t1=b, z=z, sp=1.0, ramp=None, sec=sec["id"], sync=True))
        else:
            shots.append(dict(v, t0=st, t1=en, sec=sec["id"], sync=False))
            if v["nat"] > 0:
                nat.append(dict(clip=v["clip"], src=v["src"], t0=st, t1=en, gain=v["nat"]))
    for a_, name, vol in sec.get("sfx", []):
        sfx.append(dict(start=anchor(a_), name=name, volume=vol))
    for a_, typ, props in sec.get("gfx", []):
        gfx.append(dict(props, type=typ, start=anchor(a_)))
    for a_, sc in sec.get("zoom", []):
        zooms.append(dict(start=anchor(a_), scale=sc, sec=sec["id"]))
    sections.append(dict(id=sec["id"], start=s0, end=end, duck=sec["duck"], open=sec["open"]))
    pieces += ps
    t = end

MAIN = t
MAIN_FRAMES = int(round(MAIN * FPS))
TOTAL = MAIN + edl.CLOSING  # audio runs on under the closing logo
NFRAMES = MAIN_FRAMES + int(round(edl.CLOSING * FPS))
print(f"total {TOTAL:.2f}s ({NFRAMES} frames), {len(shots)} shots, {len(pieces)} audio pieces")
for s in sections:
    print(f"  {s['id']:9s} {s['start']:6.2f} – {s['end']:6.2f}  ({s['end'] - s['start']:.1f}s)")

# ------------------------------------------------------------------ faces -> crop centres
_faces = {}


def face_at(clip, a, b):
    if clip not in _faces:
        fn = {"DSC": "dsc_faces.json", "0532": "f0532_faces.json"}[clip]
        _faces[clip] = [r for r in json.load(open(f"{FACES}/{fn}")) if r[1] is not None]
    rs = [r for r in _faces[clip] if a - 0.5 <= r[0] <= b + 0.5]
    if not rs:
        rs = sorted(_faces[clip], key=lambda r: abs(r[0] - a))[:3]
    return float(np.median([r[1] for r in rs])), float(np.median([r[2] for r in rs]))


GRADES = {
    "dji": "eq=contrast=1.06:saturation=1.10:gamma=0.98,colorbalance=rs=0.015:bs=-0.02:rm=0.01:bm=-0.01",
    "dsc": "eq=contrast=1.10:brightness=-0.03:saturation=1.07:gamma=0.92,colorbalance=rs=0.01:bs=-0.01",
    "lift": "curves=all='0/0 0.12/0.22 0.5/0.62 1/1',eq=contrast=1.04:saturation=1.15",
    "wide": "eq=contrast=1.06:saturation=1.08:gamma=1.12:brightness=0.015,hqdn3d=2:1.5:3:3,unsharp=5:5:0.7",
    "endcard": "eq=contrast=1.05:saturation=1.05:brightness=-0.02",
}


def crop_filter(s):
    W, H = size(s["clip"])
    z = s["z"]
    if s["clip"] in ("DSC", "0532"):
        fx, fy = face_at(s["clip"], s["src"], s["src"] + (s["t1"] - s["t0"]) * s["sp"])
        h = H / z
        w = h * 9 / 16
        cx = (s["cx"] if s["cx"] is not None else fx) * W
        top = fy * H - 0.42 * h  # face lower in frame: room for captions on top
    else:
        w, h = W / z, H / z
        cx = (s["cx"] if s["cx"] is not None else 0.5) * W
        top = (s["cy"] if s["cy"] is not None else 0.5) * H - h / 2
    w, h = int(w) // 2 * 2, int(h) // 2 * 2
    x = int(min(max(cx - w / 2, 0), W - w))
    y = int(min(max(top, 0), H - h))
    return f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos"


def render_shot(k):
    s = shots[k]
    out = f"{WORK}/shot_{k:03d}.mp4"
    f0, f1 = round(s["t0"] * FPS), round(s["t1"] * FPS)
    n = f1 - f0
    grade = GRADES[s["grade"] or ("dsc" if s["clip"] == "DSC" else "dji")]
    if s["clip"] == "0532" and not s["grade"]:
        grade = GRADES["wide"]
    parts = s["ramp"] or [(99, s["sp"])]
    # source span needed for each ramp part
    segs, done, src = [], 0, s["src"]
    for dur, sp in parts:
        nn = min(n - done, int(round(dur * FPS)))
        if nn <= 0:
            break
        segs.append((src, sp, nn))
        src += nn / FPS * sp
        done += nn
    tmp = []
    for j, (src, sp, nn) in enumerate(segs):
        o = out if len(segs) == 1 else f"{WORK}/shot_{k:03d}_{j}.mp4"
        vf = f"{crop_filter(s)},setpts=(PTS-STARTPTS)/{sp},fps={FPS},{grade},format=yuv420p"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{src:.4f}", "-i", path(s["clip"]), "-an", "-vf", vf,
                        "-frames:v", str(nn), "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-g", "30",
                        "-video_track_timescale", "15360", o], check=True)
        tmp.append(o)
    if len(tmp) > 1:
        lst = f"{WORK}/shot_{k:03d}.txt"
        open(lst, "w").write("".join(f"file '{p}'\n" for p in tmp))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out], check=True)
    return out


if not SKIP_VIDEO:
    with ThreadPoolExecutor(4) as ex:
        outs = list(ex.map(render_shot, range(len(shots))))
    lst = f"{WORK}/shots.txt"
    open(lst, "w").write("".join(f"file '{p}'\n" for p in outs))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
                    "-movflags", "+faststart", f"{ROOT}/public/footage/base.mp4"], check=True)
    print("wrote public/footage/base.mp4")

# ------------------------------------------------------------------ audio
N = int(round(TOTAL * SR)) + SR
voice, natural, effects = np.zeros(N), np.zeros(N), np.zeros((N, 2))


def fade(x, ms):
    k = min(len(x) // 2, int(SR * ms / 1000))
    if k > 0:
        r = np.linspace(0, 1, k)
        x[:k] *= r
        x[-k:] *= r[::-1]
    return x


for p in pieces:
    x = load_audio(path(p["clip"]), p["i"], p["o"] - p["i"]).astype(np.float64)
    if p["gain"] is None:
        fr = x[: len(x) // 480 * 480].reshape(-1, 480)
        e = np.sqrt((fr ** 2).mean(1))
        act = e[e > np.percentile(e, 40)]
        rms = 20 * np.log10(np.sqrt((act ** 2).mean()) + 1e-9)
        g = float(np.clip(10 ** ((-19 - rms) / 20), 0.25, 10))
    else:
        g = p["gain"]
    p["applied_gain"] = g
    x = fade(x * g, 15)
    a = int(round(p["t0"] * SR))
    voice[a:a + len(x)] += x[: N - a]

for q in nat:
    x = load_audio(path(q["clip"]), q["src"], q["t1"] - q["t0"]).astype(np.float64)
    x = fade(x * q["gain"], 60)
    a = int(round(q["t0"] * SR))
    natural[a:a + len(x)] += x[: N - a]

# dialogue clean-up: rumble cut, gentle denoise, compression
_vw, _vc = f"{WORK}/voice_raw.wav", f"{WORK}/voice.wav"


def write_wav(fn, x, ch):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", str(ch), "-i", "-", fn],
                   input=x.astype(np.float32).tobytes(), check=True)


write_wav(_vw, voice, 1)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", _vw, "-af",
                "highpass=f=85,afftdn=nr=8:nf=-42,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120:makeup=1.5,"
                "equalizer=f=3000:t=q:w=1.2:g=2", "-ar", str(SR), _vc], check=True)
voice = load_audio(_vc).astype(np.float64)[:N]
voice = np.pad(voice, (0, N - len(voice)))

# music: cues (timeline, source) with short crossfades
mus = load_audio(MUSIC_FILE, ch=2).astype(np.float64)
music = np.zeros((N, 2))
xf = int(0.12 * SR)
for j, (ct, cs) in enumerate(music_cues):
    a = int(round(ct * SR))
    b = int(round(music_cues[j + 1][0] * SR)) if j + 1 < len(music_cues) else N
    s = int(round(cs * SR))
    seg = mus[s: s + (b - a) + xf].copy()
    if len(seg) == 0:
        continue
    if j:
        seg[:xf] *= np.linspace(0, 1, xf)[:, None]
    if j + 1 < len(music_cues) and len(seg) > b - a:
        seg[b - a:] *= np.linspace(1, 0, len(seg) - (b - a))[:, None]
    end = min(N, a + len(seg))
    music[a:end] += seg[: end - a]

# ducking envelope (10 ms resolution)
hop = SR // 100
nT = N // hop
tt = np.arange(nT) / 100
speech = np.zeros(nT, bool)
for p in pieces:
    speech[int(p["t0"] * 100):int(p["t1"] * 100)] = True
dist = np.full(nT, 99.0)
last = -99
for i in range(nT):  # distance to nearest speech (forward + backward pass)
    if speech[i]:
        last = i
    dist[i] = (i - last) / 100
last = 10 ** 9
for i in range(nT - 1, -1, -1):
    if speech[i]:
        last = i
    dist[i] = min(dist[i], (last - i) / 100)
env = np.zeros(nT)
for s in sections:
    m = (tt >= s["start"]) & (tt < s["end"] + 0.01)
    env[m] = np.interp(dist[m], [0, 0.12, 0.45], [s["duck"], s["duck"], s["open"]])
env[tt >= MAIN] = 0.42  # music carries the closing logo
env = np.convolve(env, np.ones(15) / 15, mode="same")
env *= np.interp(tt, [TOTAL - 2.2, TOTAL], [1, 0])
env *= np.interp(tt, [0, 0.15], [0.5, 1])
music *= np.repeat(env, hop)[:N, None] if len(np.repeat(env, hop)) >= N else np.pad(np.repeat(env, hop), (0, N - nT * hop), mode="edge")[:, None]

sfx.append(dict(start=MAIN + 0.13, name="impact_logo", volume=0.4))
for e in sfx:
    x = load_audio(f"{ROOT}/public/sfx/{e['name']}.mp3", ch=2).astype(np.float64) * e["volume"]
    a = int(round(e["start"] * SR))
    b = min(N, a + len(x))
    effects[a:b] += x[: b - a]

mix = music + effects + (voice + natural)[:, None]
mix = mix[: int(round(TOTAL * SR))]
peak = np.abs(mix).max()
if peak > 0.98:
    mix *= 0.98 / peak
write_wav(f"{ROOT}/public/audio/mix.wav", mix, 2)
print(f"wrote public/audio/mix.wav (peak {peak:.2f})")

# ------------------------------------------------------------------ captions


def norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower().replace("*", ""))


captions = []
for pid, p in enumerate(pieces):
    if not p["text"]:
        continue
    toks = p["text"].split()
    ws = words_in(p["clip"], p["i"], p["o"])
    times = [None] * len(toks)
    sm = difflib.SequenceMatcher(a=[norm(x) for x in toks], b=[norm(w[2]) for w in ws], autojunk=False)
    for blk in sm.get_matching_blocks():
        for d in range(blk.size):
            w = ws[blk.b + d]
            times[blk.a + d] = [p["t0"] + w[0] - p["i"], p["t0"] + w[1] - p["i"]]
    # unmatched words: spread between known neighbours
    known = [i for i, x in enumerate(times) if x]
    if not known:
        times = [[p["t0"] + (p["t1"] - p["t0"]) * i / len(toks), p["t0"] + (p["t1"] - p["t0"]) * (i + 1) / len(toks)] for i in range(len(toks))]
    else:
        for i in range(len(toks)):
            if times[i]:
                continue
            lo = max([k for k in known if k < i], default=None)
            hi = min([k for k in known if k > i], default=None)
            a = times[lo][1] if lo is not None else p["t0"]
            b = times[hi][0] if hi is not None else p["t1"]
            lo_i = lo if lo is not None else -1
            hi_i = hi if hi is not None else len(toks)
            span = (b - a) / (hi_i - lo_i)
            times[i] = [a + span * (i - lo_i - 1) + 0.001, a + span * (i - lo_i)]
    for x in times:
        x[0] = min(max(x[0], p["t0"]), p["t1"])
        x[1] = min(max(x[1], x[0] + 0.05), p["t1"])
    hi, inside = [], False
    for tok in toks:
        opens = tok.startswith("*")
        closes = tok.rstrip(".,?!").endswith("*")
        hi.append(opens or closes or inside)
        inside = (inside or opens) and not closes
    words = [dict(text=tok.replace("*", ""), hi=h, s=round(tm[0], 3), e=round(tm[1], 3)) for tok, tm, h in zip(toks, times, hi)]
    # chunks of max 3 words / 20 chars, break after punctuation
    chunk = []
    chunks = []
    for w in words:
        chunk.append(w)
        txt = " ".join(x["text"] for x in chunk)
        if len(chunk) >= 3 or len(txt) >= 14 or re.search(r"[.,?!]$", w["text"]):
            chunks.append(chunk)
            chunk = []
    if chunk:
        if chunks and len(" ".join(x["text"] for x in chunks[-1] + chunk)) <= 21:
            chunks[-1] += chunk
        else:
            chunks.append(chunk)
    for j, c in enumerate(chunks):
        start = c[0]["s"] - 0.04
        end = chunks[j + 1][0]["s"] - 0.04 if j + 1 < len(chunks) else min(p["t1"] + 0.25, c[-1]["e"] + 0.45)
        captions.append(dict(start=round(start, 3), end=round(end, 3), words=c, sec=p["sec"], pid=pid))

# ------------------------------------------------------------------ timeline.json
timeline = dict(
    fps=FPS, durationInFrames=NFRAMES, beat=PERIOD,
    sections=sections, captions=captions, gfx=gfx, zooms=sorted(zooms, key=lambda z: z["start"]),
    cuts=sorted({round(s["t0"], 3) for s in shots}),
    sfx=sfx, mainFrames=MAIN_FRAMES, closingFrames=NFRAMES - MAIN_FRAMES,
)
json.dump(timeline, open(f"{ROOT}/src/timeline.json", "w"), ensure_ascii=False, indent=1)
print("wrote src/timeline.json")

# ------------------------------------------------------------------ deliverables: SRT + EDL


def tc(x, sep=","):
    ms = int(round(x * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d}{sep}{ms % 1000:03d}"


srt, n = [], 0
for pid, p in enumerate(pieces):
    if not p["text"]:
        continue
    text = p["text"].replace("*", "")
    # split long sentences into cues of <= 2 lines x ~38 chars
    words = [c for c in captions if c["pid"] == pid]
    flat = [w for c in words for w in c["words"]]
    cues, cur = [], []
    for w in flat:
        if cur and len(" ".join(x["text"] for x in cur + [w])) > 74:
            cues.append(cur)
            cur = []
        cur.append(w)
    if cur:
        cues.append(cur)
    for j, c in enumerate(cues):
        s = c[0]["s"]
        e = cues[j + 1][0]["s"] - 0.02 if j + 1 < len(cues) else p["t1"] + 0.2
        nxt = [q["t0"] for q in pieces[pid + 1:] if q["text"]]
        if nxt:
            e = min(e, nxt[0] - 0.02)
        line = " ".join(x["text"] for x in c)
        if len(line) > 38:
            ws_ = line.split()
            best = min(range(1, len(ws_)), key=lambda k: abs(len(" ".join(ws_[:k])) - len(line) / 2))
            line = " ".join(ws_[:best]) + "\n" + " ".join(ws_[best:])
        n += 1
        srt.append(f"{n}\n{tc(s)} --> {tc(e)}\n{line}\n")
open(f"{ROOT}/deliverables/subtitles.srt", "w").write("\n".join(srt))

with open(f"{ROOT}/deliverables/edl.csv", "w", newline="") as f:
    wr = csv.writer(f)
    wr.writerow(["#", "section", "record_in", "record_out", "file", "source_in", "source_out", "speed", "crop_zoom", "lipsync", "grade"])
    for k, s in enumerate(shots):
        d = s["t1"] - s["t0"]
        sp = s["sp"] if not s["ramp"] else "ramp " + "→".join(f"{x[1]}x" for x in s["ramp"])
        srcd = d * (s["sp"] if not s["ramp"] else 1)
        wr.writerow([k + 1, s["sec"], tc(s["t0"], "."), tc(s["t1"], "."), DRIVE[s["clip"]],
                     tc(s["src"], "."), tc(s["src"] + srcd, "."), sp, round(s["z"], 2), "yes" if s["sync"] else "",
                     s["grade"] or ("dsc" if s["clip"] == "DSC" else "dji")])
with open(f"{ROOT}/deliverables/edl_audio.csv", "w", newline="") as f:
    wr = csv.writer(f)
    wr.writerow(["section", "record_in", "record_out", "file", "source_in", "source_out", "gain_db", "text"])
    for p in pieces:
        wr.writerow([p["sec"], tc(p["t0"], "."), tc(p["t1"], "."), DRIVE[p["clip"]],
                     tc(p["i"], "."), tc(p["o"], "."), round(20 * np.log10(p["applied_gain"]), 1),
                     (p["text"] or "(tepukan sebenar hadirin)").replace("*", "")])
    for q in nat:
        wr.writerow(["nat", tc(q["t0"], "."), tc(q["t1"], "."), DRIVE[q["clip"]], tc(q["src"], "."),
                     tc(q["src"] + q["t1"] - q["t0"], "."), round(20 * np.log10(q["gain"]), 1), "(bunyi suasana)"])
    for ct, cs in music_cues:
        wr.writerow(["music", tc(ct, "."), "", f"mixkit-{edl.MUSIC}.mp3", tc(cs, "."), "", "", "muzik (ducked)"])
    for e in sfx:
        wr.writerow(["sfx", tc(e["start"], "."), "", f"{e['name']}.mp3", "", "", round(20 * np.log10(e["volume"]), 1), "sound effect"])
print("wrote deliverables/subtitles.srt, edl.csv, edl_audio.csv")
