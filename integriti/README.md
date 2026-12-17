# Hari Integriti FAMA 2026 – highlight 9:16 (Remotion + ffmpeg)

Report, storyboard, transcripts, EDL, SRT and music licences: [`deliverables/LAPORAN.md`](deliverables/LAPORAN.md).

Pipeline: `scripts/transcribe.py` → `scripts/edl.py` (the edit) → `scripts/build.py` (cut, crop, grade, audio mix,
captions, SRT/EDL) → `scripts/faces.py` (captions off faces) → `scripts/render.sh final` (Remotion + −14 LUFS).
Raw footage (`/home/user/raw_int`) and rendered media are not committed.
