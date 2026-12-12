"""Third, unprompted Whisper pass on short windows (<=15 s) to cross-check key lines (no prompt bias)."""
import json, os, subprocess
import numpy as np
from faster_whisper import WhisperModel
RAW = os.environ.get("RAW_DIR", "/home/user/raw")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = [("0483", 0, 8), ("0483", 7, 17), ("0483", 16, 24), ("0483", 23.5, 30.2), ("0483", 30, 37.6), ("0483", 37.5, 44.8), ("0483", 44.5, 49.5),
     ("0485", 44, 59.6), ("0485", 59.5, 72.2), ("0485", 71.8, 81), ("0485", 80.8, 91.2), ("0485", 0, 15), ("0485", 14, 28.2),
     ("0494", 33, 47), ("0494", 46.5, 59.5), ("0494", 59, 72), ("0491", 0, 13), ("0491", 12, 28), ("0491", 30, 45),
     ("0495", 0, 16), ("0495", 23, 31.5), ("0484", 11.8, 26.7), ("0497", 56, 66), ("0500", 12, 26), ("0482", 0, 14), ("0482", 14, 30), ("0482", 30, 50)]
model = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
res = []
for clip, a, b in W:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-to", str(b), "-i", f"{RAW}/{clip}.MP4", "-vn", "-ac", "1",
                          "-af", "highpass=f=90,lowpass=f=7500", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    au = np.frombuffer(raw, np.float32)
    segs, _ = model.transcribe(au, language="ms", word_timestamps=True, vad_filter=False, beam_size=5, temperature=0,
                               condition_on_previous_text=False)
    segs = list(segs)
    words = [{"w": w.word, "s": round(w.start + a, 2), "e": round(w.end + a, 2), "p": round(w.probability, 2)} for s in segs for w in s.words]
    txt = " ".join(s.text.strip() for s in segs)
    res.append(dict(clip=clip, a=a, b=b, text=txt, words=words))
    print(f"[{clip} {a:6.1f}-{b:6.1f}] {txt}", flush=True)
json.dump(res, open(f"{ROOT}/transcripts/pass3.json", "w"), ensure_ascii=False, indent=1)
