"""Second, careful Whisper pass over the speech segments that matter for the edit.
Clean voice band (highpass/lowpass + FFT denoise), beam 5, no VAD, domain prompt.
Writes monsun/transcripts/pass2/<clip>_<start>.json with word timings in SOURCE seconds."""
import json, os, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.environ.get("RAW_DIR", "/home/user/raw")
OUT = f"{ROOT}/transcripts/pass2"; os.makedirs(OUT, exist_ok=True)
SEGS = [("0482", 0, 52), ("0482", 125, 158.2), ("0483", 0, 49.5), ("0484", 0, 26.7), ("0485", 0, 98.2),
        ("0486", 0, 36.5), ("0491", 0, 52.3), ("0494", 30, 79.2), ("0495", 0, 35), ("0497", 38, 80),
        ("0500", 0, 45), ("0488", 0, 18.2), ("0481", 0, 25.8), ("0489", 30, 60)]
PROMPT = ("Majlis Pelepasan Penghantaran Kit Bantuan Makanan Bencana Negara Monsun Timur Laut 2026/2027. "
          "Pengerusi FAMA, Abang Ahmad Kerdee bin Abang Masagus. Ketua Pengarah NADMA. FAMA, NADMA, JKM, APM, ATM. "
          "Kit makanan, kontena, usahawan tempatan. Ya Allah, amin.")
model = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
for clip, a, b in SEGS:
    out = f"{OUT}/{clip}_{int(a)}.json"
    if os.path.exists(out):
        continue
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-to", str(b), "-i", f"{RAW}/{clip}.MP4", "-vn", "-ac", "1",
                          "-af", "highpass=f=90,lowpass=f=7000,afftdn=nf=-30", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    audio = np.frombuffer(raw, np.float32)
    segs, _ = model.transcribe(audio, language="ms", word_timestamps=True, vad_filter=False, beam_size=5,
                               temperature=0, condition_on_previous_text=True, initial_prompt=PROMPT,
                               no_speech_threshold=0.5, compression_ratio_threshold=2.2)
    data = [{"start": round(s.start + a, 2), "end": round(s.end + a, 2), "text": s.text.strip(), "nsp": round(s.no_speech_prob, 2),
             "words": [{"w": w.word, "s": round(w.start + a, 2), "e": round(w.end + a, 2), "p": round(w.probability, 2)} for w in s.words]}
            for s in segs]
    json.dump(data, open(out, "w"), ensure_ascii=False, indent=1)
    print(f"\n=== {clip} {a}-{b}", flush=True)
    for s in data:
        print(f"[{s['start']:7.2f}-{s['end']:7.2f}] nsp={s['nsp']} {s['text']}", flush=True)
