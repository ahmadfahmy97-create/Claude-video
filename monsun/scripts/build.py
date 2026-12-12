"""Render the film from monsun/scripts/edl.py.

1. every SHOT is trimmed from the raw clip, speed-conformed (48p source -> 30p, so speed 0.625 = clean slow motion),
   reframed, white-balance matched and graded, then cut together              -> work/picture.mp4
2. audio is mixed in numpy: natural sound per shot, dialogue (J/L cuts, placed independently of picture),
   original score with automatic ducking under speech, a few SFX              -> work/mix.wav
3. subtitles + on-screen text are written as ASS (Montserrat, libass)        -> monsun/out/subtitles.ass / .srt
4. final mux: picture + ASS burn-in + mix, loudness -14 LUFS, H.264 + AAC     -> monsun/out/<name>.mp4

Usage: python3 scripts/build.py [--preview] [--only-audio] [--only-subs]
"""
import json, os, subprocess, sys, shutil
from concurrent.futures import ThreadPoolExecutor
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
import edl  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.environ.get("RAW_DIR", "/home/user/raw")
WORK = os.environ.get("WORK_DIR", "/home/user/work_monsun")
OUT = f"{ROOT}/out"
FPS, SR, W, H = 30, 48000, 1080, 1920
PREVIEW = "--preview" in sys.argv
os.makedirs(WORK, exist_ok=True); os.makedirs(OUT, exist_ok=True)
CS = json.load(open(f"{ROOT}/colorstats.json"))


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(" ".join(cmd)); print(r.stderr[-3000:]); raise SystemExit(1)
    return r.stdout


# ------------------------------------------------------------------ timeline
def timeline():
    t, out = 0.0, []
    for i, s in enumerate(edl.SHOTS):
        d = round(s["dur"] * FPS) / FPS
        out.append(dict(s, idx=i, t0=t, t1=t + d, dur=d, speed=s.get("speed", 1.0)))
        t += d
    return out, t


SH, TOTAL = timeline()


# ------------------------------------------------------------------ picture
def grade_chain(s):
    c = CS[s["clip"]]
    # gentle neutral-balance toward the shared look (capped: a stat is a hint, not a truth)
    kr = float(np.clip(1 / c["rg"], 0.96, 1.04)); kb = float(np.clip(1 / c["bg"], 0.96, 1.04))
    t = getattr(edl, "CLIP_TRIM", {}).get(s["clip"], {})
    kr *= s.get("wr", t.get("wr", 1.0)); kb *= s.get("wb", t.get("wb", 1.0))
    exp = s.get("exp", 0.0)
    g = [
        f"colorchannelmixer=rr={kr:.3f}:bb={kb:.3f}",
        f"eq=brightness={exp:.3f}:contrast=1.05:saturation={s.get('sat', t.get('sat', 1.04)):.2f}:gamma=0.97",
        # filmic curve: lifted black point, soft shoulder for the harsh tropical sun
        "curves=master='0/0.025 0.18/0.15 0.5/0.5 0.82/0.86 1/0.965'",
        # warm documentary look: warm highlights & mids, faint teal in the deep shadows
        "colorbalance=rs=-0.02:bs=0.025:rm=0.025:gm=0.005:bm=-0.025:rh=0.03:bh=-0.035",
        "vibrance=intensity=0.06",
        "unsharp=5:5:0.35",
        "vignette=angle=PI/7:mode=forward",
    ]
    return g


def shot_filter(s):
    z = s.get("zoom", 1.0); cx = s.get("cx", 0.5); cy = s.get("cy", 0.5)
    z1 = s.get("zoom_to", z)
    f = [f"setpts=(PTS-STARTPTS)/{s['speed']}", f"fps={FPS}"]
    if s.get("stab"):
        f.append(f"vidstabtransform=input={WORK}/stab_{s['idx']}.trf:smoothing=18:zoom=4:optzoom=0")
    if z != 1.0 or z1 != 1.0:
        # slow push-in/out (z -> z1) around (cx, cy); computed per frame, then scaled back to 1080x1920
        n = max(1, round(s["dur"] * FPS) - 1)
        zexpr = f"({z}+({z1}-{z})*n/{n})"
        f.append("scale=2160:3840:flags=bicubic")
        f.append(f"crop=w='2160/{zexpr}':h='3840/{zexpr}':x='(2160-2160/{zexpr})*{cx}':y='(3840-3840/{zexpr})*{cy}'")
        f.append(f"scale={W}:{H}:flags=lanczos")
    else:
        f.append(f"scale={W}:{H}:flags=lanczos")
    if s.get("hflip"):
        f.append("hflip")
    f += grade_chain(s)
    f.append("format=yuv420p")
    return ",".join(f)


def render_shot(s):
    out = f"{WORK}/shot_{s['idx']:03d}.mp4"
    key = json.dumps({k: v for k, v in s.items() if k not in ("t0", "t1")}, sort_keys=True) + shot_filter(s)
    if os.path.exists(out) and os.path.exists(out + ".key") and open(out + ".key").read() == key:
        return out
    src_len = s["dur"] * s["speed"] + 0.1
    if s.get("stab"):
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s['in']:.3f}", "-t", f"{src_len:.3f}", "-i", f"{RAW}/{s['clip']}.MP4",
             "-vf", f"setpts=(PTS-STARTPTS)/{s['speed']},fps={FPS},vidstabdetect=shakiness=6:accuracy=12:result={WORK}/stab_{s['idx']}.trf",
             "-f", "null", "-"])
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s['in']:.3f}", "-t", f"{src_len:.3f}", "-i", f"{RAW}/{s['clip']}.MP4",
         "-vf", shot_filter(s), "-frames:v", str(round(s["dur"] * FPS)), "-an",
         "-c:v", "libx264", "-preset", "veryfast" if PREVIEW else "medium", "-crf", "20" if PREVIEW else "12",
         "-pix_fmt", "yuv420p", "-r", str(FPS), out])
    open(out + ".key", "w").write(key)
    return out


def picture():
    with ThreadPoolExecutor(3) as ex:
        files = list(ex.map(render_shot, SH))
    lst = f"{WORK}/concat.txt"
    open(lst, "w").write("".join(f"file '{f}'\n" for f in files))
    out = f"{WORK}/picture.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out])
    # end card: append closing sting (landscape asset centred on black) if requested
    return out


# ------------------------------------------------------------------ audio
_cache = {}


def clean_audio(clip):
    if clip not in _cache:
        npy = f"{WORK}/{clip}_clean.npy"
        if not os.path.exists(npy):
            raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{RAW}/{clip}.MP4", "-vn", "-ac", "1", "-ar", str(SR),
                                  "-af", "highpass=f=80,afftdn=nf=-28:nr=10:tn=1,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3000:t=q:w=1.2:g=2",
                                  "-f", "f32le", "-"], capture_output=True, check=True).stdout
            np.save(npy, np.frombuffer(raw, np.float32))
        _cache[clip] = np.load(npy)
    return _cache[clip]


def load_wav(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def fade(x, fi, fo):
    n = len(x); fi = min(int(fi * SR), n // 2); fo = min(int(fo * SR), n // 2)
    if fi: x[:fi] *= np.linspace(0, 1, fi)
    if fo: x[-fo:] *= np.linspace(1, 0, fo)
    return x


def db(v):
    return 10 ** (v / 20)


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)


def place(buf, t, x):
    i = int(round(t * SR))
    if i < 0:
        x = x[-i:]; i = 0
    j = min(len(buf), i + len(x))
    if j > i:
        buf[i:j] += x[: j - i]


def mix():
    n = int((TOTAL + edl.TAIL) * SR) + SR
    nat = np.zeros(n, np.float32); voice = np.zeros(n, np.float32); sfx = np.zeros((n, 2), np.float32)
    speech = np.zeros(n, bool)
    # natural sound bed (per shot, short crossfades), level-matched
    for s in SH:
        if s.get("nat") is None:
            continue
        a = clean_audio(s["clip"]); i0 = int(s.get("nat_in", s["in"]) * SR)
        seg = a[i0: i0 + int((s["dur"] + 0.08) * SR)].copy()
        if len(seg) == 0:
            continue
        seg *= db(-26 - rms_db(seg) + s["nat"])  # normalise to -26 dBFS rms, then offset
        place(nat, s["t0"] - 0.04, fade(seg, 0.04, 0.06))
    # dialogue (independent of picture -> J/L cuts)
    for v in edl.VOICES:
        a = clean_audio(v["clip"])
        seg = a[int(v["in"] * SR): int(v["out"] * SR)].copy()
        seg *= db(-19 - rms_db(seg[np.abs(seg) > 0.003] if np.any(np.abs(seg) > 0.003) else seg) + v.get("gain", 0))
        place(voice, v["t"], fade(seg, v.get("fi", 0.06), v.get("fo", 0.12)))
        speech[int(v["t"] * SR): int((v["t"] + v["out"] - v["in"]) * SR)] = True
    # SFX
    for t, name, vol in edl.SFX:
        x = load_wav(f"{ROOT}/../public/sfx/{name}.mp3") * db(vol)
        i = int(t * SR); j = min(n, i + len(x)); sfx[i:j] += x[: j - i]
    # music with ducking under speech (attack 0.25 s, release 0.7 s), plus EDL automation
    mus = load_wav(f"{ROOT}/music/score.wav")
    mus = np.pad(mus, ((0, max(0, n - len(mus))), (0, 0)))[:n]
    duck = np.where(speech, db(edl.DUCK_DB), 1.0).astype(np.float32)
    k = int(0.01 * SR); d2 = duck[::k]
    sm = np.empty_like(d2); cur = 1.0
    for i, v in enumerate(d2):
        rate = 0.01 / (0.25 if v < cur else 0.7)
        cur += (v - cur) * min(1, rate * 3)
        sm[i] = cur
    duck = np.repeat(sm, k)[:n]
    auto = np.interp(np.arange(n) / SR, [p[0] for p in edl.MUSIC_AUTO], [db(p[1]) for p in edl.MUSIC_AUTO]).astype(np.float32)
    mus *= (duck * auto * db(edl.MUSIC_DB))[:, None]
    natv = (nat * db(edl.NAT_DB))[:, None]
    nat_duck = np.where(speech, db(-8), 1.0).astype(np.float32)[:, None]
    out = mus + natv * nat_duck * np.array([0.98, 1.0], np.float32) + voice[:, None] * db(edl.VOICE_DB) + sfx
    # fade the whole thing out at the very end
    end = int((TOTAL + edl.TAIL) * SR)
    out = out[:end]; out[-int(1.2 * SR):] *= np.linspace(1, 0, int(1.2 * SR))[:, None]
    peak = np.abs(out).max()
    if peak > 0.98:
        out *= 0.98 / peak
    path = f"{WORK}/mix.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", path],
                   input=out.astype(np.float32).tobytes(), check=True)
    np.save(f"{WORK}/speech.npy", speech[:: SR // 100])
    return path


# ------------------------------------------------------------------ subtitles & text (ASS)
def ts(t, srt=False):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    if srt:
        return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}"
    return f"{h:d}:{m:02d}:{s:05.2f}"


GREEN = "&H0064C83C&"   # FAMA green (#3CC864) in ASS BGR


def hl(text):
    """*word* -> FAMA green highlight."""
    out, on = "", False
    for ch in text:
        if ch == "*":
            out += ("{\\c" + GREEN + "}") if not on else "{\\c&HFFFFFF&}"; on = not on
        else:
            out += ch
    return out


def subs():
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Montserrat SemiBold,56,&H00FFFFFF,&H00FFFFFF,&H5A000000,&H8C000000,0,0,0,0,100,100,0,0,1,2.6,3.5,2,100,100,470,1
Style: Title,Montserrat ExtraBold,78,&H00FFFFFF,&H00FFFFFF,&H50000000,&H96000000,0,0,0,0,100,100,1,0,1,2.5,5,5,90,90,0,1
Style: Kicker,Montserrat Bold,38,&H00FFFFFF,&H00FFFFFF,&H50000000,&H96000000,0,0,0,0,100,100,6,0,1,1.5,3,5,90,90,0,1
Style: Lower,Montserrat Bold,46,&H00FFFFFF,&H00FFFFFF,&H50000000,&H96000000,0,0,0,0,100,100,1,0,1,1.8,3,1,90,90,0,1
Style: LowerSub,Montserrat SemiBold,34,&H00FFFFFF,&H00FFFFFF,&H50000000,&H96000000,0,0,0,0,100,100,1,0,1,1.4,3,1,90,90,0,1
Style: Card,Montserrat ExtraBold,70,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,0,0,5,90,90,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev, srt = [], []
    for i, (t0, t1, text) in enumerate(edl.SUBS):
        ev.append(f"Dialogue: 1,{ts(t0)},{ts(t1)},Sub,,0,0,0,,{{\\fad(90,90)}}{hl(text)}")
        srt.append(f"{len(srt) + 1}\n{ts(t0, True)} --> {ts(t1, True)}\n{text.replace('*', '').replace(chr(92) + 'N', chr(10))}\n")
    for t0, t1, kind, text, y in edl.TEXT:
        if kind == "title":
            # cinematic fade + slow rise + letter-spacing settle
            ev.append(f"Dialogue: 2,{ts(t0)},{ts(t1)},Title,,0,0,0,,{{\\an5\\move(540,{y + 18},540,{y},0,600)\\fad(350,400)\\fsp6\\t(0,900,\\fsp1)}}{hl(text)}")
        elif kind == "stat":
            ev.append(f"Dialogue: 2,{ts(t0)},{ts(t1)},Title,,0,0,0,,{{\\an5\\fs150\\pos(540,{y})\\fad(250,350)\\fscx80\\fscy80\\t(0,350,\\fscx100\\fscy100)}}{hl(text)}")
        elif kind == "kicker":
            ev.append(f"Dialogue: 2,{ts(t0)},{ts(t1)},Kicker,,0,0,0,,{{\\an5\\pos(540,{y})\\fad(300,300)}}{hl(text)}")
        elif kind == "lower":
            name, role = text.split("|")
            ev.append(f"Dialogue: 2,{ts(t0)},{ts(t1)},Lower,,0,0,0,,{{\\an1\\move(84,{y},96,{y},0,800)\\fad(300,300)}}{name}")
            ev.append(f"Dialogue: 2,{ts(t0)},{ts(t1)},LowerSub,,0,0,0,,{{\\an1\\move(84,{y + 46},96,{y + 46},0,800)\\fad(300,300)\\c{GREEN}}}{role}")
            ev.append(f"Dialogue: 2,{ts(t0)},{ts(t1)},LowerSub,,0,0,0,,{{\\an7\\pos(84,{y - 52})\\fad(300,300)\\p1\\c{GREEN}}}m 0 0 l 6 0 6 100 0 100{{\\p0}}")
        elif kind == "card":
            ev.append(f"Dialogue: 3,{ts(t0)},{ts(t1)},Card,,0,0,0,,{{\\an5\\pos(540,{y})\\fad(700,600)\\blur0.6}}{hl(text)}")
    open(f"{OUT}/subtitles.ass", "w").write(head + "\n".join(ev) + "\n")
    open(f"{OUT}/subtitles.srt", "w").write("\n".join(srt))
    return f"{OUT}/subtitles.ass"


# ------------------------------------------------------------------ final
def final(pic, aud, ass):
    name = edl.NAME + ("_preview" if PREVIEW else "")
    tmp = f"{WORK}/_final.mp4"
    fdir = f"{ROOT}/fonts"
    # end: dip to black + closing sting (landscape asset, centred) after the picture
    sting = f"{ROOT}/../public/closing/closing.mp4"
    vf = (f"[0:v]ass={ass}:fontsdir={fdir},fade=t=out:st={TOTAL - edl.END_FADE:.2f}:d={edl.END_FADE},format=yuv420p[main];"
          f"[1:v]scale=1000:-2,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2-60:black,fps={FPS},fade=t=in:st=0:d=0.6,fade=t=out:st={edl.TAIL - 0.9:.2f}:d=0.9,format=yuv420p,trim=0:{edl.TAIL},setpts=PTS-STARTPTS[sting];"
          f"[main][sting]concat=n=2:v=1:a=0[v]")
    run(["ffmpeg", "-v", "error", "-y", "-i", pic, "-i", sting, "-i", aud, "-filter_complex", vf, "-map", "[v]", "-map", "2:a",
         "-c:v", "libx264", "-preset", "veryfast" if PREVIEW else "slow", "-crf", "23" if PREVIEW else "17",
         "-profile:v", "high", "-level", "4.2", "-pix_fmt", "yuv420p", "-r", str(FPS), "-g", str(FPS * 2),
         "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-c:a", "aac", "-b:a", "256k", "-ar", str(SR),
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-movflags", "+faststart", "-shortest", tmp])
    dst = f"{OUT}/{name}.mp4"
    shutil.move(tmp, dst)
    return dst


if __name__ == "__main__":
    print(f"shots: {len(SH)}  picture: {TOTAL:.2f}s  + sting {edl.TAIL}s")
    ass = subs()
    if "--only-subs" in sys.argv:
        raise SystemExit
    aud = mix()
    if "--only-audio" in sys.argv:
        raise SystemExit
    pic = picture()
    print("wrote", final(pic, aud, ass))
