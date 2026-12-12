#!/usr/bin/env bash
# Render the MIDI score with FluidSynth (FluidR3_GM soundfont, MIT licence) and master it.
set -euo pipefail
cd "$(dirname "$0")/.."
fluidsynth -ni -g 0.6 -r 48000 -o synth.reverb.room-size=0.85 -o synth.reverb.width=1.0 \
  -o synth.reverb.level=0.75 -o synth.reverb.damp=0.35 -o synth.chorus.active=1 \
  -F music/_score_raw.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 music/score.mid >/dev/null
# warm cinematic master: gentle low shelf, tame harsh highs, glue compression, extra hall tail, loudness
ffmpeg -v error -y -i music/_score_raw.wav -af "highpass=f=30,equalizer=f=120:t=q:w=1:g=2,equalizer=f=3500:t=q:w=1.5:g=-2.5,highshelf=f=9000:g=-2,acompressor=threshold=-20dB:ratio=2.5:attack=30:release=400:makeup=2,aecho=0.8:0.6:60|120:0.25|0.15,loudnorm=I=-16:TP=-1.5:LRA=14" -ar 48000 music/score.wav
rm -f music/_score_raw.wav
echo wrote music/score.wav
