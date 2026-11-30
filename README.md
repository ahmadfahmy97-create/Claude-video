# Himpunan Semarak Tani Nelayan Bintulu bersama YB Menteri KPKM (Remotion edit)

Storyboard, VO script and hook options: `docs/STORYBOARD.md`.
(The earlier FAMA Pasar Tani Simpang 4 edit lives in git history, commit 7bb6aa3.)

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

Raw footage (39 DJI clips, symlinked by short id as `/home/user/rawl/0422.MP4` … `0460.MP4`; run build with `RAW_DIR=/home/user/rawl`) and `public/footage/` are not committed (too large).

## Layout rules
- Safe area: x 60–940, y 230–1480 (TikTok + IG Reels UI clear).
- Captions & graphics never overlap the largest face on screen.
- Music sits ~-22 dB under speech and rises in gaps.

## Assets
- SFX & music: Mixkit (free licence, commercial use, no attribution required). Music: "Motivating Mornings".
- Fonts: Montserrat, Anton (SIL Open Font Licence), bundled in `public/fonts`.

## Fetching footage from a shared Google Drive folder
- List files: `https://drive.google.com/embeddedfolderview?id=<folderId>` (parse `entry-<fileId>` + title).
- Download: `https://drive.usercontent.google.com/download?id=<fileId>&export=download&confirm=t`.
- When looping over clips in a shell `while read` loop, run ffmpeg/transcribe with `</dev/null`
  or ffmpeg swallows the loop's stdin and clips get skipped.
