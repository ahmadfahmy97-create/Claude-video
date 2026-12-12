"""Export the edit as (1) a readable EDL table (Markdown + CSV) and (2) a CMX3600 .edl for Premiere / Resolve.
Timeline times are output seconds (30 fps). Source TC = seconds into the raw DJI file."""
import csv, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import edl  # noqa
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f"{ROOT}/out"; FPS = 30
SCENES = [(0, "1 Hook"), (4, "2 Misi"), (12, "3 Persediaan"), (26, "4 Suara"), (44, "5 Insan"), (58, "6 Doa"), (72, "7 Klimaks"), (90.3, "8 Penutup")]
FILES = {c: f"DJI_2026120310{t}_{c}_D.MP4" for c, t in [
    ("0479", "0042"), ("0480", "0201"), ("0481", "0233"), ("0482", "0308"), ("0483", "0627"), ("0484", "0806"), ("0485", "0929"),
    ("0486", "1135"), ("0487", "1346"), ("0488", "1416"), ("0489", "1450"), ("0491", "1856"), ("0492", "2211"), ("0493", "2451"),
    ("0494", "2555"), ("0495", "2740"), ("0496", "2854"), ("0497", "3006"), ("0498", "3209"), ("0499", "3336"), ("0500", "3515"), ("0501", "3705")]}


def tc(s, fps=FPS):
    f = int(round(s * fps)); return f"{f // (3600 * fps):02d}:{f // (60 * fps) % 60:02d}:{f // fps % 60:02d}:{f % fps:02d}"


def mmss(s):
    cs = int(round(s * 100)); return f"{cs // 6000:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def scene(t):
    return [n for a, n in SCENES if t >= a - 1e-6][-1]


t = 0.0; rows = []
for i, s in enumerate(edl.SHOTS, 1):
    d = round(s["dur"] * FPS) / FPS; sp = s.get("speed", 1.0)
    src_in = s["in"]; src_out = src_in + d * sp
    voice = [v for v in edl.VOICES if v["t"] < t + d and v["t"] + (v["out"] - v["in"]) > t]
    subs = [x[2].replace("\\N", " ").replace("*", "") for x in edl.SUBS if x[0] < t + d and x[1] > t]
    text = [x[3].replace("\\N", " ").replace("*", "") for x in edl.TEXT if x[0] < t + d and x[1] > t and x[2] != "lower"]
    lower = [x[3].replace("|", " — ") for x in edl.TEXT if x[0] < t + d and x[1] > t and x[2] == "lower"]
    treat = []
    if sp != 1: treat.append(f"slow-mo {int(sp * 100)}% (48p→30p)")
    if s.get("zoom_to", s.get("zoom", 1)) != s.get("zoom", 1): treat.append(f"push {s.get('zoom', 1):.2f}→{s['zoom_to']:.2f}")
    elif s.get("zoom", 1) != 1: treat.append(f"reframe {s['zoom']:.2f}x")
    treat.append("warm doc grade")
    audio = []
    if voice: audio.append("DIALOG " + ", ".join(f"{v['clip']} {v['in']:.2f}-{v['out']:.2f}" for v in voice))
    if s.get("nat") is not None: audio.append(f"nat sound ({s['nat']:+.0f} dB)")
    rows.append(dict(no=i, scene=scene(t), tl_in=mmss(t), tl_out=mmss(t + d), file=FILES[s["clip"]], src_in=mmss(src_in), src_out=mmss(src_out),
                     shot=s.get("note", ""), treatment="; ".join(treat), transition="dip to black" if i == len(edl.SHOTS) else "cut",
                     audio="; ".join(audio) or "score only", dialogue=" / ".join(dict.fromkeys(subs)), text=" / ".join(dict.fromkeys(text + lower)),
                     _src_in=src_in, _src_out=src_out, _t=t, _d=d, _clip=s["clip"], _sp=sp))
    t += d

with open(f"{OUT}/EDL.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=[k for k in rows[0] if not k.startswith("_")])
    w.writeheader(); [w.writerow({k: v for k, v in r.items() if not k.startswith("_")}) for r in rows]

md = ["| # | Scene | Timeline IN–OUT | Source file | Src IN | Src OUT | Shot | Visual treatment | Transition | Audio | Dialogue (subtitle) | On-screen text |",
      "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for r in rows:
    md.append(f"| {r['no']} | {r['scene']} | {r['tl_in']}–{r['tl_out']} | `{r['file']}` | {r['src_in']} | {r['src_out']} | {r['shot']} | {r['treatment']} | {r['transition']} | {r['audio']} | {r['dialogue']} | {r['text']} |")
md.append(f"| {len(rows) + 1} | 8 Penutup | {mmss(t)}–{mmss(t + edl.TAIL)} | `public/closing/closing.mp4` | 00:00.00 | {mmss(edl.TAIL)} | Closing sting (Pejabat Pengerusi FAMA) | centred on black | fade in/out | score tail + soft logo impact | — | — |")
open(f"{OUT}/EDL.md", "w").write("\n".join(md) + "\n")

# CMX3600 (video track V; audio dialogue on A2 as separate events)
ev = ["TITLE: FAMA MONSUN 2026 KIT HARAPAN", "FCM: NON-DROP FRAME", ""]
n = 1
for r in rows:
    reel = f"C{r['_clip']}"
    ev.append(f"{n:03d}  {reel:<8} V     C        {tc(r['_src_in'])} {tc(r['_src_in'] + r['_d'] * r['_sp'])} {tc(r['_t'])} {tc(r['_t'] + r['_d'])}")
    if r["_sp"] != 1:
        ev.append(f"M2   {reel:<8}       {r['_sp'] * 30:05.1f}                {tc(r['_src_in'])}")
    ev.append(f"* FROM CLIP NAME: {FILES[r['_clip']]}")
    ev.append(f"* COMMENT: {r['shot']}"); ev.append(""); n += 1
for v in edl.VOICES:
    reel = f"C{v['clip']}"; d = v["out"] - v["in"]
    ev.append(f"{n:03d}  {reel:<8} A2    C        {tc(v['in'])} {tc(v['out'])} {tc(v['t'])} {tc(v['t'] + d)}")
    ev.append(f"* FROM CLIP NAME: {FILES[v['clip']]}"); ev.append("* COMMENT: dialogue (J/L cut)"); ev.append(""); n += 1
open(f"{OUT}/FAMA_Monsun2026.edl", "w").write("\n".join(ev))
print("wrote EDL.md, EDL.csv, FAMA_Monsun2026.edl;", len(rows), "shots, picture", round(t, 2), "s")

# complete SRT: dialogue + on-screen text, time-ordered (for CapCut/Premiere rebuilds or closed captions)
def srt_ts(s):
    ms = int(round(s * 1000)); return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
items = [(a, b, x.replace("*", "").replace("\\N", "\n")) for a, b, x in edl.SUBS]
items += [(a, b, ("[TEKS] " + x.replace("|", " — ").replace("*", "").replace("\\N", " "))) for a, b, k, x, y in edl.TEXT]
items.sort()
open(f"{OUT}/subtitles_complete.srt", "w").write("\n".join(f"{i}\n{srt_ts(a)} --> {srt_ts(b)}\n{t}\n" for i, (a, b, t) in enumerate(items, 1)))
print("wrote subtitles_complete.srt", len(items), "entries")
