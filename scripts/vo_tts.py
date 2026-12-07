"""Scratch voice-over (placeholder) with Meta MMS-TTS Malay, so the preview has real VO timing.

Replace public/vo/<id>.wav with your own recording (same file name) and re-run
    python3 scripts/vo_tts.py --align-only && python3 scripts/build.py --skip-video
to re-time captions to your read.
Usage: python3 scripts/vo_tts.py [--align-only]
"""
import json
import os
import subprocess
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from edl import VO  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f"{ROOT}/public/vo"
os.makedirs(OUT, exist_ok=True)

if "--align-only" not in sys.argv:
    import scipy.io.wavfile as wavfile
    import torch
    from transformers import AutoTokenizer, VitsModel
    model = VitsModel.from_pretrained("facebook/mms-tts-zlm")
    tok = AutoTokenizer.from_pretrained("facebook/mms-tts-zlm")
    model.speaking_rate = 1.06
    for vid, v in VO.items():
        torch.manual_seed(7)
        parts = []
        for phrase in v["tts"].split("|"):
            with torch.no_grad():
                w = model(**tok(phrase.strip().lower(), return_tensors="pt")).waveform[0].numpy()
            parts += [w, np.zeros(int(0.16 * model.config.sampling_rate), np.float32)]
        x = np.concatenate(parts[:-1])
        tmp = f"{OUT}/{vid}_16k.wav"
        wavfile.write(tmp, model.config.sampling_rate, x)
        # warm it up a little: 48 kHz, light EQ + compression, -16 LUFS-ish
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af",
                        "aresample=48000,highpass=f=70,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3500:t=q:w=1.2:g=2,"
                        "acompressor=threshold=-20dB:ratio=3:makeup=4,loudnorm=I=-16:TP=-1.5",
                        "-ar", "48000", "-ac", "1", f"{OUT}/{vid}.wav"], check=True)
        os.remove(tmp)
        print("tts", vid)

# word timings of whatever is in public/vo (TTS or your own recording)
from faster_whisper import WhisperModel  # noqa: E402
wm = WhisperModel("large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
for vid, v in VO.items():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{OUT}/{vid}.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    audio = np.frombuffer(raw, np.float32)
    segs, info = wm.transcribe(audio, language="ms", word_timestamps=True, beam_size=5,
                               initial_prompt=v["text"], condition_on_previous_text=False)
    data = [{"start": s.start, "end": s.end, "text": s.text.strip(),
             "words": [{"w": w.word, "s": round(w.start, 3), "e": round(w.end, 3), "p": round(w.probability, 3)} for w in s.words]}
            for s in segs]
    json.dump({"clip": vid, "duration": len(audio) / 16000, "segments": data},
              open(f"{ROOT}/transcripts/miri/{vid}.json", "w"), ensure_ascii=False, indent=1)
    print(vid, f"{len(audio) / 16000:.2f}s", " ".join(s["text"] for s in data))
