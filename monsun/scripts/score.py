"""Original score for 'Di Sebalik Sebuah Kit, Ada Sebuah Harapan' (composed for this edit).

120 BPM, 4/4, one bar = 2.0 s, so every scene boundary of the edit falls on a bar line:
  hook 0-4 | mission 4-12 | preparation 12-26 | leadership voice 26-42 | people 42-58 |
  prayer 58-72 | climax 72-90 | resolution 90-106
Writes monsun/music/score.mid; render with FluidSynth (FluidR3_GM) via monsun/scripts/render_score.sh.
"""
import mido, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PPQ = 480
B = PPQ           # one beat (0.5 s)
BAR = 4 * B      # 2.0 s
ev = []          # (tick, order, msg)

PIANO, STR, CELLO, BASS, PAD, CHOIR, HORN, TIMP, DR = 0, 1, 2, 3, 4, 5, 6, 7, 9
PROG = {PIANO: 0, STR: 49, CELLO: 42, BASS: 43, PAD: 89, CHOIR: 52, HORN: 60, TIMP: 47}


def note(ch, beat, dur, pitch, vel):
    t0, t1 = int(beat * B), int((beat + dur) * B) - 4
    ev.append((t0, 1, mido.Message('note_on', channel=ch, note=pitch, velocity=max(1, min(127, int(vel))))))
    ev.append((t1, 0, mido.Message('note_off', channel=ch, note=pitch, velocity=0)))


def cc(ch, beat, ctl, val):
    ev.append((int(beat * B), 0, mido.Message('control_change', channel=ch, control=ctl, value=max(0, min(127, int(val))))))


def ramp(ch, b0, b1, v0, v1, ctl=11, steps=None):
    steps = steps or max(2, int((b1 - b0) * 4))
    for i in range(steps + 1):
        cc(ch, b0 + (b1 - b0) * i / steps, ctl, v0 + (v1 - v0) * i / steps)


# chord voicings (MIDI note numbers)
CH = {
    'D':  dict(root=38, low=[50, 57], mid=[62, 66, 69], top=[74, 78]),
    'A':  dict(root=33, low=[45, 52], mid=[61, 64, 69], top=[73, 76]),
    'Bm': dict(root=35, low=[47, 54], mid=[62, 66, 71], top=[74, 78]),
    'G':  dict(root=31, low=[43, 50], mid=[62, 67, 71], top=[74, 79]),
    'Em': dict(root=40, low=[40, 47], mid=[59, 64, 67], top=[71, 76]),
    'Asus': dict(root=33, low=[45, 52], mid=[62, 64, 69], top=[74, 76]),
    'Dsus': dict(root=38, low=[50, 57], mid=[62, 67, 69], top=[74, 79]),
}
# one chord per bar, 53 bars (0..106 s)
PLAN = (['D', 'D'] +                                   # 0-4 hook
        ['D', 'A', 'Bm', 'G'] +                        # 4-12 mission
        ['D', 'A', 'Bm', 'G', 'D', 'A', 'G'] +         # 12-26 preparation
        ['Bm', 'G', 'D', 'A', 'Bm', 'G', 'D', 'Asus'] +  # 26-42 voice
        ['D', 'A', 'Bm', 'G', 'D', 'A', 'G', 'Asus'] +   # 42-58 people
        ['Bm', 'G', 'D', 'A', 'Bm', 'G', 'Asus'] +     # 58-72 prayer
        ['G', 'A', 'Bm', 'D', 'G', 'A', 'D', 'D', 'Asus'] +  # 72-90 climax
        ['D', 'G', 'Em', 'A', 'G', 'Dsus', 'D', 'D'])  # 90-106 resolution
assert len(PLAN) == 53, len(PLAN)

for ch, p in PROG.items():
    ev.append((0, 0, mido.Message('program_change', channel=ch, program=p)))
    cc(ch, 0, 91, 70)   # reverb send
    cc(ch, 0, 93, 10)   # chorus
    cc(ch, 0, 7, 100)
    cc(ch, 0, 11, 0 if ch in (STR, CHOIR, HORN, PAD) else 100)
cc(PIANO, 0, 91, 85)
cc(STR, 0, 91, 95); cc(CHOIR, 0, 91, 110); cc(PAD, 0, 91, 100); cc(HORN, 0, 91, 90)
cc(DR, 0, 7, 105); cc(DR, 0, 91, 60)


def bars(a, b):
    return range(a, b)


def sec(s):
    return s * 2  # seconds -> beats


# ---------------------------------------------------------------- HOOK (bars 0-1)
note(DR, 0, 1, 35, 120); note(DR, 0, 1, 52, 70)       # deep kick + crash = cinematic impact
note(TIMP, 0, 3, 38, 120)
note(BASS, 0, 8, 26, 110); note(CELLO, 0, 8, 38, 100)
for i in range(16):                                    # driving cello 8ths, crescendo into 4 s
    note(CELLO, i * 0.5, 0.45, 50 if i % 4 else 38, 70 + i * 3)
cc(STR, 0, 11, 30); ramp(STR, 0, 8, 30, 105)
for p in [50, 57, 62, 69]:
    note(STR, 0, 8, p, 85)
note(DR, 4, 0.5, 45, 70); note(DR, 6, 0.5, 45, 80); note(DR, 7, 0.5, 45, 85); note(DR, 7.5, 0.5, 45, 95)

# ---------------------------------------------------------------- piano engine
MOTIF = {  # top-line melody per chord (beat offset, dur, pitch)
    'D':  [(0, 1.5, 78), (1.5, 0.5, 76), (2, 2, 74)],
    'A':  [(0, 1.5, 76), (1.5, 0.5, 73), (2, 2, 69)],
    'Bm': [(0, 1, 74), (1, 1, 78), (2, 1.5, 81), (3.5, 0.5, 79)],
    'G':  [(0, 3, 78), (3, 1, 74)],
    'Em': [(0, 2, 79), (2, 2, 76)],
    'Asus': [(0, 2, 76), (2, 2, 74)],
    'Dsus': [(0, 2, 79), (2, 2, 78)],
}


def piano_bar(bar, chord, vel=62, arps=True, melody=True, sparse=False):
    c = CH[chord]; b0 = bar * 4
    note(PIANO, b0, 4, c['root'] + 12, vel - 6)
    if arps:
        seq = (c['low'] + c['mid'])[:5]
        pat = [seq[0], seq[2], seq[3], seq[4], seq[2], seq[3]]
        step = 1.0 if sparse else 0.5
        n = int(4 / step)
        for i in range(n):
            note(PIANO, b0 + i * step, step * 1.6, pat[i % len(pat)], vel - 14 + (6 if i % 4 == 0 else 0))
    if melody:
        for off, d, p in MOTIF[chord]:
            note(PIANO, b0 + off, d, p, vel + 6)


def pad_bar(ch, bar, chord, vel, parts=('low', 'mid')):
    c = CH[chord]
    for part in parts:
        for p in c[part]:
            note(ch, bar * 4, 4, p, vel)


# ---------------------------------------------------------------- MISSION (bars 2-5, 4-12 s)
for bar in bars(2, 6):
    piano_bar(bar, PLAN[bar], vel=60, melody=True, sparse=True)
    pad_bar(PAD, bar, PLAN[bar], 45)
ramp(PAD, 8, 10, 0, 70); cc(STR, 8, 11, 20)
ramp(STR, 8, 24, 20, 55)
for bar in bars(2, 6):
    note(BASS, bar * 4, 4, CH[PLAN[bar]]['root'], 70)
    pad_bar(STR, bar, PLAN[bar], 60, parts=('low',))

# ---------------------------------------------------------------- PREPARATION (bars 6-12, 12-26 s)
ramp(STR, 24, 52, 55, 85)
for bar in bars(6, 13):
    ch_ = PLAN[bar]
    piano_bar(bar, ch_, vel=64)
    pad_bar(STR, bar, ch_, 72)
    note(BASS, bar * 4, 4, CH[ch_]['root'], 80)
    for i in range(8):  # cello 8th pulse
        note(CELLO, bar * 4 + i * 0.5, 0.45, CH[ch_]['root'] + 12, 58 + (10 if i % 2 == 0 else 0))
    note(DR, bar * 4, 0.5, 35, 60)
note(DR, 50, 2, 52, 50)  # soft cymbal into the voice section

# ---------------------------------------------------------------- VOICE (bars 13-20, 26-42 s) – sits under speech
ramp(STR, 52, 56, 85, 60)
for bar in bars(13, 21):
    ch_ = PLAN[bar]
    piano_bar(bar, ch_, vel=52, melody=False, sparse=True)
    pad_bar(STR, bar, ch_, 60)
    pad_bar(PAD, bar, ch_, 45)
    note(BASS, bar * 4, 4, CH[ch_]['root'], 62)
ramp(STR, 76, 84, 60, 80)

# ---------------------------------------------------------------- PEOPLE (bars 21-28, 42-58 s) – rhythmic build
ramp(STR, 84, 116, 78, 100)
for bar in bars(21, 29):
    ch_ = PLAN[bar]; b0 = bar * 4
    piano_bar(bar, ch_, vel=68)
    pad_bar(STR, bar, ch_, 78)
    note(BASS, b0, 4, CH[ch_]['root'], 90)
    for i in range(16):  # 16th cello/strings spiccato motor
        p = CH[ch_]['root'] + (24 if i % 4 in (1, 3) else 12)
        note(CELLO, b0 + i * 0.25, 0.22, p, 62 + (14 if i % 4 == 0 else 0))
    # light cinematic percussion
    note(DR, b0, 0.5, 35, 85); note(DR, b0 + 2, 0.5, 35, 70); note(DR, b0 + 2.5, 0.5, 35, 55)
    note(DR, b0 + 1, 0.5, 39, 45); note(DR, b0 + 3, 0.5, 39, 50)   # soft hand clap on 2 & 4
    for i in range(8):
        note(DR, b0 + i * 0.5, 0.25, 70, 35 + (15 if i % 2 else 0))  # maracas/shaker
    if bar >= 25:
        note(TIMP, b0, 1, CH[ch_]['root'] + 12 if CH[ch_]['root'] < 36 else CH[ch_]['root'], 70)
ramp(HORN, 100, 112, 0, 70)
for bar in bars(25, 29):
    pad_bar(HORN, bar, PLAN[bar], 60, parts=('low',))
for i in range(8):  # snare-ish timp roll into the drop
    note(TIMP, 112 + i * 0.5, 0.45, 45, 50 + i * 8)
note(DR, 115.5, 0.5, 49, 60)

# ---------------------------------------------------------------- PRAYER (bars 29-35, 58-72 s) – near silence
ramp(STR, 116, 118, 100, 40); ramp(HORN, 116, 117, 70, 0)
cc(CHOIR, 116, 11, 0); ramp(CHOIR, 118, 136, 0, 55)
for bar in bars(29, 36):
    ch_ = PLAN[bar]
    piano_bar(bar, ch_, vel=48, melody=(bar % 2 == 1), sparse=True)
    pad_bar(PAD, bar, ch_, 40)
    pad_bar(CHOIR, bar, ch_, 50, parts=('mid',))
    note(BASS, bar * 4, 4, CH[ch_]['root'], 45)
    pad_bar(STR, bar, ch_, 45, parts=('low',))
ramp(CHOIR, 136, 144, 55, 20)

# ---------------------------------------------------------------- CLIMAX (bars 36-44, 72-90 s)
ramp(STR, 144, 176, 50, 120)
ramp(HORN, 152, 176, 30, 105)
ramp(CHOIR, 160, 176, 20, 85)
for bar in bars(36, 45):
    ch_ = PLAN[bar]; b0 = bar * 4; k = (bar - 36) / 8  # 0..1 intensity
    piano_bar(bar, ch_, vel=60 + 20 * k)
    pad_bar(STR, bar, ch_, 75 + 30 * k, parts=('low', 'mid', 'top'))
    pad_bar(HORN, bar, ch_, 70 + 30 * k, parts=('low',))
    if bar >= 39:
        pad_bar(CHOIR, bar, ch_, 70 + 20 * k, parts=('mid',))
    note(BASS, b0, 4, CH[ch_]['root'], 85 + 30 * k)
    note(TIMP, b0, 1.5, 38 if ch_ in ('D', 'Bm') else 45, 70 + 50 * k)
    n16 = 16 if bar >= 38 else 8
    for i in range(n16):
        st = 4 / n16
        note(CELLO, b0 + i * st, st * 0.9, CH[ch_]['root'] + (24 if i % 2 else 12), 70 + 35 * k)
    note(DR, b0, 0.5, 35, 90 + 30 * k); note(DR, b0 + 2, 0.5, 35, 80 + 30 * k)
    if bar >= 40:
        note(DR, b0 + 1, 0.5, 38, 50 + 20 * k); note(DR, b0 + 3, 0.5, 38, 60 + 20 * k)
# final pre-climax roll + swell (86-90 s)
for i in range(16):
    note(TIMP, 172 + i * 0.25, 0.24, 38, 60 + i * 4)
note(DR, 172, 4, 49, 70)

# ---------------------------------------------------------------- RESOLUTION (bars 45-52, 90-106 s)
note(DR, 180, 2, 35, 127); note(DR, 180, 4, 49, 110); note(TIMP, 180, 4, 38, 127)
ramp(STR, 180, 196, 120, 75); ramp(HORN, 180, 190, 105, 40); ramp(CHOIR, 180, 196, 85, 40)
for bar in bars(45, 53):
    ch_ = PLAN[bar]; b0 = bar * 4
    fade = max(0.0, 1 - (bar - 45) / 8)
    piano_bar(bar, ch_, vel=50 + 18 * fade, melody=True, sparse=bar >= 48)
    pad_bar(STR, bar, ch_, 70 + 30 * fade, parts=('low', 'mid', 'top') if bar < 48 else ('low', 'mid'))
    if bar < 49:
        pad_bar(HORN, bar, ch_, 60 + 30 * fade, parts=('low',))
    pad_bar(CHOIR, bar, ch_, 45 + 20 * fade, parts=('mid',))
    note(BASS, b0, 4, CH[ch_]['root'], 60 + 40 * fade)
# last chord rings: D major across the orchestra from 100 s, let it decay to 106 s+
for p in [38, 50, 57, 62, 66, 69, 74, 78]:
    note(STR, 200, 14, p, 70)
note(PIANO, 200, 12, 74, 55); note(PIANO, 200, 12, 66, 45); note(PIANO, 200, 12, 50, 50)
note(PIANO, 204, 8, 81, 40)
ramp(STR, 200, 214, 75, 0); ramp(CHOIR, 200, 212, 40, 0); ramp(PAD, 200, 214, 70, 0)

# ---------------------------------------------------------------- write
mid = mido.MidiFile(ticks_per_beat=PPQ)
tr = mido.MidiTrack(); mid.tracks.append(tr)
tr.append(mido.MetaMessage('set_tempo', tempo=500000, time=0))
ev.sort(key=lambda e: (e[0], e[1]))
last = 0
for t, _, m in ev:
    tr.append(m.copy(time=t - last)); last = t
out = f'{ROOT}/music/score.mid'
mid.save(out)
print('wrote', out, 'length', round(mid.length, 1), 's, events', len(ev))
