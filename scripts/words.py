"""Print word timings of a clip between two times. Usage: python3 scripts/words.py <clip|seq> <t0> <t1> [transcripts_dir]"""
import glob, json, sys
clip, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
d = sys.argv[4] if len(sys.argv) > 4 else "transcripts"
f = (glob.glob(f"{d}/{clip}.json") + glob.glob(f"{d}/*_{clip}_D.json"))[0]
for s in json.load(open(f))["segments"]:
    for w in s["words"]:
        if t0 <= w["s"] <= t1:
            print(f"{w['s']:7.2f} {w['e']:7.2f} {w['p']:.2f} {w['w']}")
