"""Original upbeat Sarawak-style instrumental (sape riffs + drums + tawak gong + bass).

Fully synthesised here, so the background music is copyright-free (no claims on TikTok / Facebook).
A major pentatonic like a sape, 118 BPM, 48 bars (~97.6 s):
  bars 0-1   intro: solo sape + drone, gong, shaker, riser
  bars 2-17  A: full groove (kick, clap, shaker, bamboo, bass), riff call & answer
  bars 18-25 B: high riff + octave harmony, busier percussion
  bars 26-33 C: lighter (half-time kick) – sits under the speech
  bars 34-47 A': full groove + harmony, tom fill, final gong

Usage: python3 scripts/compose_sape.py public/music/sape_rancak.mp3
"""
import subprocess
import sys

import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
BPM = 118
BEAT = 60 / BPM
BAR = 4 * BEAT
STEP = BEAT / 4  # 16th note
NBARS = 48
N = int((NBARS * BAR + 4) * SR)
rng = np.random.default_rng(7)

L = np.zeros(N)
R = np.zeros(N)


def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], btype="band", fs=SR, output="sos"), x)


def hp(x, f, order=2):
    return sosfilt(butter(order, f, btype="high", fs=SR, output="sos"), x)


def lp(x, f, order=2):
    return sosfilt(butter(order, f, btype="low", fs=SR, output="sos"), x)


def add(sig, t, gain=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N:
        return
    sig = sig[: N - i] * gain
    L[i:i + len(sig)] += sig * np.sqrt(0.5 * (1 - pan))
    R[i:i + len(sig)] += sig * np.sqrt(0.5 * (1 + pan))


NOTE = {n: i for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}


def hz(name):
    o = int(name[-1])
    return 440.0 * 2 ** ((NOTE[name[:-1]] + 12 * (o + 1) - 69) / 12)


# ------------------------------------------------------------------ instruments
_cache = {}


def sape(f0, dur=0.9, bright=1.0):
    """Plucked lute: inharmonic partials with fast high-partial decay, twangy onset bend, body formants."""
    key = (round(f0, 2), dur, bright)
    if key in _cache:
        return _cache[key]
    n = int(dur * SR)
    t = np.arange(n) / SR
    bend = 1 + 0.012 * np.exp(-t * 38)  # hammered/plucked string settles into pitch
    phase = 2 * np.pi * f0 * np.cumsum(bend) / SR
    out = np.zeros(n)
    for k in range(1, 16):
        inh = k * np.sqrt(1 + 0.0004 * k * k)
        amp = (np.sin(np.pi * k * 0.17) ** 2 + 0.05) / k ** (1.15 - 0.25 * bright)
        dec = 2.2 + 0.9 * k ** 1.25
        out += amp * np.sin(phase * inh + k) * np.exp(-t * dec)
    att = np.minimum(1, t / 0.0015)
    out *= att
    noise = hp(rng.standard_normal(n), 1800) * np.exp(-t * 90) * 0.18  # pick noise
    out = out + noise
    body = 0.6 * out + 0.9 * bp(out, 180, 420) + 0.7 * bp(out, 900, 2600)
    body = np.tanh(body * 1.6) / 1.6  # slight buzz
    body *= np.minimum(1, (n - np.arange(n)) / (0.02 * SR))
    _cache[key] = body / (np.abs(body).max() + 1e-9)
    return _cache[key]


def kick():
    n = int(0.45 * SR)
    t = np.arange(n) / SR
    f = 46 + 95 * np.exp(-t * 28)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7.5)
    x += hp(rng.standard_normal(n), 2500) * np.exp(-t * 220) * 0.25
    return np.tanh(x * 1.8)


def clap():
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    env = np.zeros(n)
    for d in (0, 0.009, 0.018):
        env += np.where(t >= d, np.exp(-(t - d) * 160), 0)
    env += np.exp(-t * 22) * 0.35
    return bp(rng.standard_normal(n), 900, 4200) * env


def shaker(acc=1.0):
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    env = np.minimum(1, t / 0.012) * np.exp(-t * 55)
    return hp(rng.standard_normal(n), 6000) * env * acc


def bamboo(f=820):
    """Hollow bamboo knock (like a tongkeng / bamboo stamp)."""
    n = int(0.18 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t * 40) + 0.5 * np.sin(2 * np.pi * f * 2.7 * t) * np.exp(-t * 70)
    x += bp(rng.standard_normal(n), f, f * 3) * np.exp(-t * 120) * 0.6
    return x


def tom(f=150):
    n = int(0.4 * SR)
    t = np.arange(n) / SR
    ff = f * (1 + 0.5 * np.exp(-t * 25))
    x = np.sin(2 * np.pi * np.cumsum(ff) / SR) * np.exp(-t * 9)
    x += bp(rng.standard_normal(n), 300, 2000) * np.exp(-t * 60) * 0.3
    return x


def gong(f=98, dur=4.5):
    """Tawak / bossed gong: hum + inharmonic shimmer with slow beating."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for ratio, amp, dec in ((1.0, 1.0, 0.7), (1.005, 0.6, 0.75), (2.02, 0.45, 1.3), (2.76, 0.3, 1.8),
                            (3.9, 0.18, 2.6), (5.3, 0.1, 3.5)):
        x += amp * np.sin(2 * np.pi * f * ratio * t) * np.exp(-t * dec)
    x *= np.minimum(1, t / 0.006)
    x += bp(rng.standard_normal(n), 200, 1200) * np.exp(-t * 30) * 0.3
    return x / np.abs(x).max()


def bass(f0, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f0 * t) + 0.35 * np.sin(2 * np.pi * 2 * f0 * t) + 0.12 * np.sin(2 * np.pi * 3 * f0 * t)
    env = np.minimum(1, t / 0.004) * np.exp(-t * 2.2) * np.minimum(1, (n - np.arange(n)) / (0.03 * SR))
    return np.tanh(x * env * 1.4)


def riser(dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = rng.standard_normal(n)
    out = np.zeros(n)
    seg = n // 16
    for i in range(16):  # sweep a band upwards
        f = 400 * 2 ** (i / 3.5)
        s = bp(x[i * seg:(i + 1) * seg + seg], f, min(f * 2, 18000))
        s = s[: min(len(s), n - i * seg)]
        out[i * seg:i * seg + len(s)] += s * np.hanning(len(s))
    return out * (t / dur) ** 2


# ------------------------------------------------------------------ score
# sape riffs, 16 steps per bar, two bars each ("." = rest)
R1 = ["E5 . C#5 . B4 C#5 E5 . F#5 . E5 . C#5 . B4 .",
      "A4 . . . C#5 . B4 A4 F#4 . A4 . . . . ."]
R2 = ["A5 . F#5 . E5 F#5 A5 . F#5 . E5 . C#5 . E5 .",
      "F#5 . E5 C#5 B4 . A4 . B4 . C#5 . A4 . . ."]
R3 = ["C#6 . B5 . A5 . B5 C#6 E6 . C#6 . B5 . A5 .",
      "B5 . A5 F#5 E5 . F#5 . A5 . B5 . A5 . . ."]
R4 = ["E5 E5 . C#5 E5 . F#5 . A5 . F#5 E5 . C#5 . .",
      "B4 . C#5 . E5 . C#5 B4 A4 . . . A4 . B4 ."]
DRONE = "A3 . A3 A3 . A3 A3 . A3 . A3 A3 . A3 A3 ."
ROOTS = ["A1", "A1", "F#1", "F#1", "D2", "D2", "E2", "E2"]


def section(bar):
    if bar < 2:
        return "intro"
    if bar < 18:
        return "A"
    if bar < 26:
        return "B"
    if bar < 34:
        return "C"
    return "A2"


def play_riff(rows, bar0, gain, pan, octave_shift=0, bright=1.0):
    for b, row in enumerate(rows):
        for s, tok in enumerate(row.split()):
            if tok == ".":
                continue
            f = hz(tok) * 2 ** octave_shift
            t = (bar0 + b) * BAR + s * STEP
            t += rng.normal(0, 0.004)  # human timing
            add(sape(f, 0.95, bright), t, gain * rng.uniform(0.85, 1.0), pan)


riff_cycle = {"intro": [R1], "A": [R1, R2, R1, R4], "B": [R3, R2, R3, R4], "C": [R1, R4], "A2": [R2, R1, R3, R4]}
for bar in range(0, NBARS, 2):
    sec = section(bar)
    cyc = riff_cycle[sec]
    riff = cyc[(bar // 2) % len(cyc)]
    play_riff(riff, bar, 0.5, -0.15)
    if sec in ("B", "A2"):
        play_riff(riff, bar, 0.22, 0.45, octave_shift=-1, bright=0.6)  # harmony sape

for bar in range(NBARS):
    sec = section(bar)
    t0 = bar * BAR
    # sape drone string
    for s, tok in enumerate(DRONE.split()):
        if tok != ".":
            add(sape(hz(tok), 0.5, 0.5), t0 + s * STEP, 0.12 if sec != "intro" else 0.16, 0.25)
    # tawak gong every 4 bars (and on bar 0 / the drop)
    if bar % 4 == 0 or bar == 2:
        add(gong(98 if bar % 8 else 87), t0, 0.2, -0.3)
    if sec == "intro":
        for s in range(0, 16, 2):
            add(shaker(0.7 if s % 4 else 1.0), t0 + s * STEP, 0.05, 0.4)
        if bar == 1:
            add(riser(BAR), t0, 0.14, 0)
        continue
    full = sec in ("A", "B", "A2")
    # kick: four on the floor (half-time in C)
    for beat in range(4):
        if full or beat in (0, 2):
            add(kick(), t0 + beat * BEAT, 0.5, 0)
    if full and bar % 2 == 1:
        add(kick(), t0 + 3.5 * BEAT, 0.42, 0)  # syncopated push
    # clap on 2 & 4
    for beat in (1, 3):
        add(clap(), t0 + beat * BEAT, 0.26 if full else 0.16, 0.05)
    if sec == "B":
        add(clap(), t0 + 3.75 * BEAT, 0.14, -0.05)
    # shaker 16ths with accents
    for s in range(16):
        acc = 1.0 if s % 4 == 2 else (0.7 if s % 2 == 0 else 0.45)
        add(shaker(acc), t0 + s * STEP + rng.normal(0, 0.003), 0.07, 0.45)
    # bamboo knocks (syncopated)
    for s in (3, 6, 11, 14):
        add(bamboo(820 if s < 8 else 690), t0 + s * STEP, 0.11 if full else 0.07, -0.5)
    # bass follows the root pattern
    root = hz(ROOTS[bar % 8])
    for s in (0, 3, 6, 8, 11, 14):
        add(bass(root * (2 if s == 11 else 1), STEP * 2.6), t0 + s * STEP, 0.2 if full else 0.15, 0)
    # tom fill into each new section and every 8 bars
    if (bar + 1) % 8 == 0 or bar + 1 in (18, 26, 34) or bar == NBARS - 2:
        for i, s in enumerate((8, 10, 12, 13, 14, 15)):
            add(tom(190 - i * 18), t0 + s * STEP, 0.3, -0.2 + i * 0.08)

# ending: big gong + sape flourish
end = NBARS * BAR
add(gong(87, 4.0), end, 0.45, 0)
add(sape(hz("A4"), 1.6), end, 0.4, -0.1)
add(sape(hz("E5"), 1.6), end + 0.02, 0.3, 0.1)

# ------------------------------------------------------------------ mix: sidechain-ish pump, reverb, master
mix = np.stack([L, R])
pump = np.ones(N)
for bar in range(2, NBARS):
    if section(bar) in ("A", "B", "A2"):
        for beat in range(4):
            i = int((bar * BAR + beat * BEAT) * SR)
            k = np.arange(int(0.18 * SR))
            pump[i:i + len(k)] = np.minimum(pump[i:i + len(k)], 0.72 + 0.28 * (k / len(k)) ** 0.6)
# pump everything but the kick a little (the kick is already in; gentle overall groove)
mix *= 0.5 + 0.5 * pump

ir_n = int(1.6 * SR)
ir_t = np.arange(ir_n) / SR
ir = rng.standard_normal((2, ir_n)) * np.exp(-ir_t * 3.2)
ir = np.stack([lp(ir[0], 6000), lp(ir[1], 6000)])
wet = np.stack([fftconvolve(mix[c], ir[c])[:N] for c in range(2)])
wet /= np.abs(wet).max() + 1e-9
mix = mix / (np.abs(mix).max() + 1e-9) + 0.16 * wet
mix = np.tanh(mix * 1.3) / np.tanh(1.3)
fade = int(0.01 * SR)
mix[:, :fade] *= np.linspace(0, 1, fade)
tail = int(3.5 * SR)
mix[:, -tail:] *= np.linspace(1, 0, tail) ** 2

out = sys.argv[1] if len(sys.argv) > 1 else "public/music/sape_rancak.mp3"
raw = out + ".f32"
mix.T.astype(np.float32).tofile(raw)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", raw,
                "-af", "highpass=f=38,equalizer=f=180:t=q:w=1.2:g=-3,equalizer=f=1400:t=q:w=1.5:g=2,equalizer=f=3500:t=q:w=1.5:g=1.5,loudnorm=I=-11:TP=-1:LRA=9",
                "-ar", "44100", "-c:a", "libmp3lame", "-b:a", "256k", out], check=True)
subprocess.run(["rm", "-f", raw])
print("wrote", out, f"{N / SR:.1f}s", f"drop at {2 * BAR:.2f}s")
