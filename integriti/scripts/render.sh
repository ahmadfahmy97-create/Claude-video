#!/usr/bin/env bash
# Render, then loudness-normalise to -14 LUFS (TikTok / Reels) without touching the picture.
# Usage: integriti/scripts/render.sh preview|final|still <frame>
set -euo pipefail
cd "$(dirname "$0")/.."
REM="../node_modules/.bin/remotion"
mkdir -p out
mode=${1:-preview}
if [ "$mode" = still ]; then
  $REM still src/index.ts Main "out/still_${2}.png" --frame="$2" --public-dir="$PWD/public" --log=error
  exit 0
fi
if [ "$mode" = final ]; then
  $REM render src/index.ts Main out/_final_raw.mp4 --public-dir="$PWD/public" --codec=h264 --crf=17 --concurrency=4 --log=error
  src=out/_final_raw.mp4; dst=out/final.mp4
else
  $REM render src/index.ts Main out/_preview_raw.mp4 --public-dir="$PWD/public" --scale=0.5 --crf=26 --concurrency=4 --log=error
  src=out/_preview_raw.mp4; dst=out/preview.mp4
fi
ffmpeg -v error -y -i "$src" -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 256k -movflags +faststart "$dst"
rm -f "$src"
echo "wrote $dst"
