#!/usr/bin/env bash
# Render a composition, then loudness-normalise to -14 LUFS (TikTok / Reels) without touching the picture.
# Usage: scripts/render.sh preview|final [Composition]   (default composition: Main)
set -euo pipefail
cd "$(dirname "$0")/.."
mode=${1:-preview}
comp=${2:-Main}
tag=$([ "$comp" = Main ] && echo "" || echo "_$(echo "$comp" | tr '[:upper:]' '[:lower:]')")
mkdir -p out
if [ "$mode" = final ]; then
  npx remotion render "$comp" "out/_final_raw$tag.mp4" --crf=16 --concurrency=4 --log=error
  src="out/_final_raw$tag.mp4"; dst="out/final$tag.mp4"
else
  npx remotion render "$comp" "out/_preview_raw$tag.mp4" --scale=0.6666666666666666 --crf=24 --concurrency=4 --log=error
  src="out/_preview_raw$tag.mp4"; dst="out/preview$tag.mp4"
fi
ffmpeg -v error -y -i "$src" -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 256k -movflags +faststart "$dst"
rm -f "$src"
echo "wrote $dst"
