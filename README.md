# Lawatan FAMA – Pasar Tani Kekal Simpang 4 (Remotion edit)

Vertical 1080×1920 / 30 fps short for TikTok & Instagram Reels, built with Remotion.

## Pipeline

1. `scripts/transcribe.py <raw_dir> transcripts` – faster-whisper (large-v3-turbo) with word timestamps.
2. `scripts/edl.py` – the edit: which sentences are used, b-roll, motion graphics, SFX and punch-ins
   (all anchored to source-audio timestamps).
3. `scripts/build.py` – trims pauses, cuts the footage + cleaned voice into `public/footage/base.mp4`
   and writes `src/timeline.json` (captions, graphics, SFX, zooms, speech intervals).
4. `scripts/faces.py` – face detection (YuNet) on the cut; moves captions/graphics off faces and
   anchors punch-in zooms on the main face.
5. Remotion (`src/`) – captions, graphics, music ducking, SFX.

```bash
npm install
python3 scripts/build.py && python3 scripts/faces.py
npm run studio        # live preview
npm run preview       # half-res preview render -> out/preview.mp4
npm run render        # full-res final -> out/final.mp4
```

Raw footage (`/home/user/raw/*.MP4`) and `public/footage/` are not committed (too large).

## Layout rules
- Safe area: x 60–940, y 230–1480 (TikTok + IG Reels UI clear).
- Captions & graphics never overlap the largest face on screen.
- Music sits ~-22 dB under speech and rises in gaps.

## Assets
- SFX & music: Mixkit (free licence, commercial use, no attribution required).
- Fonts: Montserrat, Anton (SIL Open Font Licence), bundled in `public/fonts`.

---

# Jelajah Semarak Tani – Pasar Tani Pekan Lawas, Sarawak (composition `Lawas`)

v2 (current): no voice-over – the real conversations with the traders carry the story, with short music-only
b-roll moments (title, arrival, FAMA message, close). The v1 voice-over EDL is kept in `scripts/edl_lawas_vo.py`.
Script, lower thirds, social captions and hashtags: [`lawas/SKRIP_LAWAS.md`](lawas/SKRIP_LAWAS.md).

1. `scripts/transcribe.py /home/user/raw_short transcripts_lawas` – clips symlinked as `04xx.MP4`.
2. `scripts/edl_lawas.py` – sequence of beats (bite / VO line), b-roll shots, graphics, SFX, punch-ins.
   Graphics and SFX can be anchored to a spoken word, so they land on it whatever the VO timing.
3. `scripts/build_lawas.py` – lays the beats end to end, cuts b-roll on the music beat (Mixkit #160, ~128 bpm),
   writes `public/lawas/base.mp4` (picture + natural sound), `public/lawas/vo.wav`, `src/lawas/timeline.json`.
4. `FACES_CACHE=/home/user/work_lawas/faces.json TIMELINE=src/lawas/timeline.json BASE_VIDEO=public/lawas/base.mp4 python3 scripts/faces.py`
5. `npm run preview:lawas` → `out/preview_lawas.mp4`; `npm run render:lawas` → `out/final_lawas.mp4`.

**Voice-over:** until the real VO is recorded, `vo.wav` is a scratch AI read (gTTS, sped up) and the video shows
a "PREVIEW • VO SEMENTARA (AI)" tag. Put the recordings in `lawas/vo_recorded/<line id>.wav`
(`L1`, `L2`, `L3a`, `L3b`, `L3c`, `L4a`, `L4b`, `L5` – text in `lawas/vo_lines.json`) and re-run steps 3–5:
timing, captions, ducking and graphics all follow the new read, and the tag disappears.
