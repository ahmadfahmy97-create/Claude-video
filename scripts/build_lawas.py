"""Build the Lawas edit from scripts/edl_lawas.py.

Writes
  public/lawas/base.mp4      picture (30 fps, 1080x1920) + natural-sound track (bites + light ambience)
  public/lawas/vo.wav        voice-over track on the same clock (recorded VO if present, else scratch TTS)
  src/lawas/timeline.json    captions, speech windows (music ducking), graphics, sfx, zooms, cuts, sections

Voice-over source, per line id (L1, L2, ...):
  lawas/vo_recorded/<id>.wav  – the real recording, used as is (drop the files in and re-run)
  otherwise WORK/vo/<id>_trim.wav (gTTS scratch) sped up by TTS_TEMPO.

Usage: python3 scripts/build_lawas.py [--skip-video]
"""
import difflib
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from edl_lawas import SEQ  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.environ.get("RAW_DIR", "/home/user/raw")
WORK = os.environ.get("WORK_DIR", "/home/user/work_lawas")
OUT_PUB = f"{ROOT}/public/lawas"
OUT_TL = f"{ROOT}/src/lawas/timeline.json"
MUSIC = f"{ROOT}/public/music/m160.mp3"
FPS, SR = 30, 48000
TTS_TEMPO = 1.5
GAP = 0.18
AMBIENCE = 0.10  # natural sound under the voice-over
SKIP_VIDEO = "--skip-video" in sys.argv
for d in (WORK, OUT_PUB, os.path.dirname(OUT_TL), f"{WORK}/cache"):
    os.makedirs(d, exist_ok=True)

VO_TEXT = dict(json.load(open(f"{ROOT}/lawas/vo_lines.json"))) if os.path.exists(f"{ROOT}/lawas/vo_lines.json") else {}


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, **kw)


def load_audio(path, ss=None, t=None):
    cmd = ["ffmpeg", "-v", "error"]
    if ss is not None:
        cmd += ["-ss", f"{ss:.4f}"]
    if t is not None:
        cmd += ["-t", f"{t:.4f}"]
    cmd += ["-i", path, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(run(cmd, capture_output=True).stdout, dtype=np.float32).copy()


def fade(x, ms=10):
    n = min(len(x) // 2, int(ms / 1000 * SR))
    if n > 0:
        x[:n] *= np.linspace(0, 1, n)
        x[-n:] *= np.linspace(1, 0, n)
    return x


def loudnorm(x, target_db=-20.0):
    hop = SR // 100
    n = len(x) // hop
    fr = x[: n * hop].reshape(n, hop)
    rms = np.sqrt((fr ** 2).mean(1))
    act = rms > np.percentile(rms, 55)
    level = np.sqrt((fr[act] ** 2).mean()) if act.any() else 1e-3
    return x * min(10 ** (target_db / 20) / max(level, 1e-4), 10.0)


# ------------------------------------------------------------------ word timings (whisper, cached)
_model = None


def whisper_words(x, key, prompt):
    cache = f"{WORK}/cache/{key}.json"
    if os.path.exists(cache):
        return json.load(open(cache))
    global _model
    if _model is None:
        from faster_whisper import WhisperModel
        _model = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
    a16 = x[:: SR // 16000].astype(np.float32)
    segs, _ = _model.transcribe(a16, language="ms", word_timestamps=True, vad_filter=False, beam_size=5,
                                initial_prompt=prompt)
    words = [dict(w=w.word.strip(), s=round(w.start, 3), e=round(w.end, 3)) for s in segs for w in s.words]
    json.dump(words, open(cache, "w"), ensure_ascii=False)
    return words


def norm_tok(t):
    return re.sub(r"[^a-z0-9]", "", t.lower())


def align(text, words, total):
    """Give every token of `text` a (start, end) from whisper `words` (seconds from the beat start)."""
    toks = text.split()
    A = [norm_tok(w["w"]) for w in words]
    B = [norm_tok(t) for t in toks]
    times = [None] * len(toks)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(a=A, b=B, autojunk=False).get_opcodes():
        if tag == "equal":
            for k in range(j2 - j1):
                times[j1 + k] = (words[i1 + k]["s"], words[i1 + k]["e"])
        elif tag in ("replace", "insert"):
            s0 = words[i1]["s"] if i1 < len(words) else (words[-1]["e"] if words else 0)
            e0 = words[i2 - 1]["e"] if i2 > i1 else (words[i1]["s"] if i1 < len(words) else s0 + 0.3 * (j2 - j1))
            if tag == "insert" and i1 > 0:
                s0 = words[i1 - 1]["e"]
            step = max(0.08, (e0 - s0)) / max(1, j2 - j1)
            for k in range(j2 - j1):
                times[j1 + k] = (s0 + k * step, s0 + (k + 1) * step)
    last = 0.0
    for k in range(len(times)):
        if times[k] is None:
            times[k] = (last, last + 0.2)
        s, e = times[k]
        s = max(s, last)
        times[k] = (min(s, total), min(max(e, s + 0.08), total))
        last = times[k][0]
    return [dict(text=t, start=s, end=e) for t, (s, e) in zip(toks, times)]


# ------------------------------------------------------------------ music beat grid
def beat_grid():
    x = load_audio(MUSIC)[:: 4]  # 12 kHz is plenty
    sr, hop = SR // 4, 256
    n = len(x) // hop
    spec = np.log(np.abs(np.fft.rfft(x[: n * hop].reshape(n, hop) * np.hanning(hop), axis=1)) + 1e-6)
    on = np.maximum(0, np.diff(spec, axis=0)).sum(1)
    on = (on - on.mean()) / (on.std() + 1e-9)
    fr = sr / hop
    ac = np.correlate(on, on, "full")[len(on) - 1:]
    lags = np.arange(len(ac)) / fr
    m = (lags > 60 / 170) & (lags < 60 / 90)
    period = lags[m][np.argmax(ac[m])]
    # phase: shift that collects the most onset energy on the grid
    best = max(np.arange(0, period, 0.005),
               key=lambda ph: sum(on[int(round((ph + k * period) * fr))] for k in range(int((len(on) / fr - ph) / period))))
    return period, best


PERIOD, PHASE = beat_grid()
MUSIC_START = PHASE  # start the music on a beat so that output t=0 is a beat
print(f"music: {60 / PERIOD:.1f} bpm, first beat at {PHASE:.3f}s")


def snap(t, lo, hi):
    b = round(t / PERIOD) * PERIOD
    return b if lo < b < hi and abs(b - t) < PERIOD * 0.6 else t


# ------------------------------------------------------------------ 1. audio of every beat
beats = []
for it in SEQ:
    b = dict(it)
    if it["kind"] == "broll":
        b["audio"], b["text"], b["dur"], b["words"] = np.zeros(1, np.float32), "", sum(sh[2] for sh in it["shots"]), []
        beats.append(b)
        continue
    if it["kind"] == "bite":
        parts = [fade(load_audio(f"{RAW}/{it['clip']}.MP4", a, e - a)) for a, e in it["ranges"]]
        x = loudnorm(np.concatenate(parts), -17.0)
        # word timings per range (transcribed with 1.5 s of context each side), shifted to the beat clock
        words, off = [], 0.0
        for (a, e), px in zip(it["ranges"], parts):
            pad = min(1.5, a)
            ctx = load_audio(f"{RAW}/{it['clip']}.MP4", a - pad, e - a + 2 * pad)
            ws = whisper_words(ctx, f"bitectx_{it['clip']}_{a:.2f}_{e:.2f}", "Lawatan ke Pasar Tani Lawas, Sarawak. Berbual dengan peniaga.")
            ws = [w for w in ws if pad - 0.15 <= (w["s"] + w["e"]) / 2 <= pad + (e - a) + 0.15]
            words += [dict(w=w["w"], s=max(0.0, w["s"] - pad) + off, e=min(e - a, w["e"] - pad) + off) for w in ws]
            off += len(px) / SR
        b["audio"], b["text"] = x, it["caption"]
    else:
        rec = f"{ROOT}/lawas/vo_recorded/{it['id']}.wav"
        if os.path.exists(rec):
            x = load_audio(rec)
            b["scratch"] = False
        else:
            tts = f"{WORK}/vo/{it['id']}_trim.wav"
            out = f"{WORK}/vo/{it['id']}_x{TTS_TEMPO}.wav"
            if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(tts):
                run(["ffmpeg", "-v", "error", "-y", "-i", tts, "-af", f"atempo={TTS_TEMPO}", "-ar", str(SR), "-ac", "1", out])
            x = load_audio(out)
            b["scratch"] = True
        x = fade(loudnorm(x, -18.0), 6)
        words = whisper_words(x, f"vo_{it['id']}_{len(x)}", VO_TEXT[it["id"]])
        b["audio"], b["text"] = x, VO_TEXT[it["id"]]
    b["dur"] = len(b["audio"]) / SR
    b["words"] = align(b["text"], words, b["dur"])
    beats.append(b)

# ------------------------------------------------------------------ 2. lay the beats end to end
t = 0.0
for b in beats:
    b["start"] = t
    span = b["dur"] + b.get("tail", 0.0)
    t += span + GAP
    b["end"] = t  # picture runs until the next beat starts
TOTAL_S = beats[-1]["end"] - GAP
TOTAL = int(round(TOTAL_S * FPS))
print(f"total {TOTAL / FPS:.2f}s")


def anchor_time(b, a):
    if isinstance(a, (int, float)):
        return b["start"] + a
    key = norm_tok(a)
    for w in b["words"]:
        if norm_tok(w["text"]).startswith(key):
            return b["start"] + w["start"]
    raise ValueError(f"anchor word '{a}' not in beat {b['id']}: {[w['text'] for w in b['words']]}")


# ------------------------------------------------------------------ 3. picture schedule (frame accurate)
chunks = []  # (clip, src_in, nframes, speed, nat_gain)
cuts = []
for i, b in enumerate(beats):
    f0 = int(round(b["start"] * FPS))
    f1 = TOTAL if i == len(beats) - 1 else int(round(beats[i + 1]["start"] * FPS))
    if b["kind"] == "bite":
        # sync picture: range k starts at frame rs[k]; cover shots replace it from their anchor on
        rs, f = [], f0
        for (a, e) in b["ranges"]:
            rs.append((f, a))
            f += int(round((e - a) * FPS))
        covers = sorted((int(round(anchor_time(b, an) * FPS)), clip, src) for (an, clip, src) in b.get("cover", []))
        bounds = sorted(set([r[0] for r in rs] + [c[0] for c in covers] + [f1]))
        for g0, g1 in zip(bounds[:-1], bounds[1:]):
            if g1 <= g0:
                continue
            cov = None
            for c in covers:
                if c[0] <= g0:
                    cov = c
            if cov is not None and cov[1] is not None:
                chunks.append((cov[1], cov[2] + (g0 - cov[0]) / FPS, g1 - g0, 1.0, 0.0))
            else:
                rf, ra = [r for r in rs if r[0] <= g0][-1]
                chunks.append((b["clip"], ra + (g0 - rf) / FPS, g1 - g0, 1.0, 0.0))  # bite audio is laid separately
            if g0 > 0:
                cuts.append(g0 / FPS)
    elif b["kind"] == "broll":
        g0 = f0
        for k, sh in enumerate(b["shots"]):
            g1 = f1 if k == len(b["shots"]) - 1 else g0 + int(round(sh[2] * FPS))
            chunks.append((sh[0], sh[1], g1 - g0, sh[3] if len(sh) > 3 else 1.0, AMBIENCE))
            if g0 > 0:
                cuts.append(g0 / FPS)
            g0 = g1
    else:
        shots = b["shots"]
        bounds = [f0]
        for k in range(1, len(shots)):
            tt = (f0 + (f1 - f0) * k / len(shots)) / FPS
            bounds.append(int(round(snap(tt, bounds[-1] / FPS + 0.7, f1 / FPS - 0.7) * FPS)))
        bounds.append(f1)
        for (sh, g0, g1) in zip(shots, bounds[:-1], bounds[1:]):
            clip, src = sh[0], sh[1]
            speed = sh[2] if len(sh) > 2 else 1.0
            chunks.append((clip, src, g1 - g0, speed, AMBIENCE))
            if g0 > 0:
                cuts.append(g0 / FPS)
assert sum(c[2] for c in chunks) == TOTAL, (sum(c[2] for c in chunks), TOTAL)

# ------------------------------------------------------------------ 4. audio tracks
nat = np.zeros(int(TOTAL / FPS * SR) + SR, np.float32)
f = 0
for (clip, src, n, speed, gain) in chunks:
    if gain > 0:
        x = fade(load_audio(f"{RAW}/{clip}.MP4", src, n / FPS * speed), 30)
        if speed != 1.0:  # stretch ambience to the slowed picture (pitch is irrelevant for crowd noise)
            idx = np.linspace(0, len(x) - 1, int(n / FPS * SR)).astype(int)
            x = x[idx]
        x = fade(loudnorm(x, -26.0), 40) * gain / 0.1 * 0.5  # -26 dB ref x gain/0.1 x 0.5 ~ -32 dB bed
        s = int(f / FPS * SR)
        nat[s: s + len(x)] += x[: len(nat) - s]
    f += n
vo = np.zeros_like(nat)
for b in beats:
    s = int(b["start"] * SR)
    if b["kind"] == "bite":
        nat[s: s + len(b["audio"])] += b["audio"]
    elif b["kind"] == "vo":
        vo[s: s + len(b["audio"])] += b["audio"]
nat[:].tofile(f"{WORK}/nat.f32")
vo.tofile(f"{WORK}/vo.f32")
run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", f"{WORK}/nat.f32",
     "-af", "highpass=f=90,afftdn=nf=-30:nr=8,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=150:makeup=2,alimiter=limit=0.89",
     "-t", f"{TOTAL / FPS:.3f}", "-ar", str(SR), "-ac", "2", f"{WORK}/nat.wav"])
run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", f"{WORK}/vo.f32",
     "-af", "highpass=f=80,equalizer=f=3000:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=6:release=120:makeup=3,alimiter=limit=0.89",
     "-t", f"{TOTAL / FPS:.3f}", "-ar", str(SR), "-ac", "2", f"{OUT_PUB}/vo.wav"])


# ------------------------------------------------------------------ 5. render picture
def render_chunk(i_c):
    i, (clip, src, n, speed, _) = i_c
    out = f"{WORK}/chunk_{i:03d}.mp4"
    key = f"{clip}|{src:.4f}|{n}|{speed}|v2"
    if os.path.exists(out) and os.path.exists(out + ".key") and open(out + ".key").read() == key:
        return out
    vf = (f"setpts=PTS/{speed},fps=30,scale=1080:1920:flags=lanczos,"
          "eq=contrast=1.05:saturation=1.12:gamma=0.98,format=yuv420p")
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{src:.4f}", "-i", f"{RAW}/{clip}.MP4", "-map", "0:v:0", "-an",
         "-vf", vf, "-frames:v", str(n), "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-g", "30",
         "-threads", "2", out])
    open(out + ".key", "w").write(key)
    return out


if not SKIP_VIDEO:
    with ThreadPoolExecutor(3) as ex:
        files = list(ex.map(render_chunk, enumerate(chunks)))
    with open(f"{WORK}/concat.txt", "w") as fh:
        fh.writelines(f"file '{fn}'\n" for fn in files)
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{WORK}/concat.txt", "-i", f"{WORK}/nat.wav",
         "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", f"{OUT_PUB}/base.mp4"])
    print("wrote public/lawas/base.mp4")

# ------------------------------------------------------------------ 6. timeline
pages = []
speech = []
for b in beats:
    ws = [dict(text=w["text"], start=round(b["start"] + w["start"], 3), end=round(b["start"] + w["end"], 3)) for w in b["words"]]
    page = []
    for w in ws:
        page.append(w)
        chars = sum(len(x["text"]) + 1 for x in page)
        if len(page) >= 4 or chars >= 22 or re.search(r"[.,!?—]$", w["text"]) or w["text"] == "—":
            pages.append(dict(kind=b["kind"], words=page))
            page = []
    if page:
        pages.append(dict(kind=b["kind"], words=page))
    if b["kind"] != "broll":
        speech.append([round(b["start"], 3), round(b["start"] + b["dur"], 3), b["kind"]])
for p in pages:  # a lone dash is not a word on screen
    p["words"] = [w for w in p["words"] if w["text"] != "—"]
pages = [p for p in pages if p["words"]]
for k, p in enumerate(pages):
    p["start"] = p["words"][0]["start"]
    p["end"] = p["words"][-1]["end"] + 0.3
    if k + 1 < len(pages):
        p["end"] = min(p["end"], pages[k + 1]["words"][0]["start"])
    p["end"] = round(p["end"], 3)

gfx, sfx, zooms, sections = [], [], [], []
for i, b in enumerate(beats):
    if not sections or sections[-1]["id"] != b["section"]:
        sections.append(dict(id=b["section"], start=round(b["start"], 3)))
    for (a, typ, props) in b.get("gfx", []):
        g = dict(type=typ, start=round(anchor_time(b, a), 3), beat=b["id"], **props)
        if "items" in g and typ in ("chips", "checklist"):
            g["items"] = [it[:-1] + [round(anchor_time(b, it[-1]), 3)] for it in g["items"]]
        g["dur"] = round(min(g["dur"], TOTAL / FPS - g["start"]), 3)
        gfx.append(g)
    for (a, name, vol) in b.get("sfx", []):
        sfx.append(dict(name=name, start=round(anchor_time(b, a), 3), volume=vol))
    for (a, scale) in b.get("zoom", []):
        zooms.append(dict(start=round(anchor_time(b, a), 3), scale=scale, piece=b["id"]))
gfx.sort(key=lambda g: g["start"])
for s in sections:
    s["end"] = None
for a, c in zip(sections, sections[1:]):
    a["end"] = c["start"]
sections[-1]["end"] = round(TOTAL / FPS, 3)

tl = dict(fps=FPS, durationInFrames=TOTAL, musicStart=round(MUSIC_START, 3), beat=round(PERIOD, 4),
          scratchVO=any(b.get("scratch") for b in beats), captions=pages, speech=speech, gfx=gfx, sfx=sfx,
          zooms=sorted(zooms, key=lambda z: z["start"]), cuts=[round(c, 3) for c in cuts], pieces=sections,
          beats=[dict(id=b["id"], kind=b["kind"], start=round(b["start"], 3), end=round(b["start"] + b["dur"], 3)) for b in beats])
json.dump(tl, open(OUT_TL, "w"), ensure_ascii=False, indent=1)
print(f"wrote {OUT_TL}: {len(pages)} caption pages, {len(gfx)} graphics, {len(sfx)} sfx, {len(cuts)} cuts")
for b in beats:
    print(f"  {b['id']:8s} {b['kind']:4s} {b['start']:6.2f} -> {b['start'] + b['dur']:6.2f}")
