"""Edit decision list – Lawatan Pengerusi FAMA ke Pasar Tani Seksyen 13, Shah Alam.

Same format as scripts/edl.py. The footage is mostly ambient (no talking to camera), so after the
spoken hook the edit is a music-driven montage: every cut lands on the beat of the music track
(Mixkit #474, 122.95 BPM, beat drop at 63.50 s in the file). The drop is placed exactly where the hook ends.

Build:
  RAW_DIR=/home/user/raw2 WORK_DIR=/home/user/work_s13 TRANSCRIPTS=transcripts/s13 EDL=edl_s13 \
  TIMELINE_OUT=src/s13/timeline.json FOOTAGE_OUT=public/s13/base.mp4 python3 scripts/build.py
  TIMELINE=src/s13/timeline.json FOOTAGE=public/s13/base.mp4 python3 scripts/faces.py
"""

FPS = 30
BEAT = 0.487988  # seconds per beat (122.95 BPM)
DROP_IN_TRACK = 63.50  # first downbeat after the breakdown in music/s13_474.mp3

# ------------------------------------------------------------------ HOOK (the Chairman's own voice)
# "Harga asal satu beg plastik RM5. Kita nak jual dengan harga RM3."  – pause 6.5-7.3 s removed.
HOOK_A = (2.60, 2.60 + 117 / FPS)
HOOK_B = (7.30, 7.30 + 70 / FPS)
HOOK_FRAMES = 117 + 70
H = HOOK_FRAMES / FPS  # 6.233 s – the drop hits here

PIECES = [
    dict(
        id="hook", clip="0826_29", ranges=[HOOK_A, HOOK_B], tighten=None, flash=False,
        caption="Harga asal satu beg plastik RM5. Kita nak jual dengan harga RM3.",
        gfx=[
            (2.60, "headline", dict(kicker="SUPER JIMAT @ PASAR TANI", text="SAYUR SEBEG CUMA RM3?!", dur=3.0)),
            (5.60, "price", dict(old="RM5", new="RM3", oldLabel="HARGA ASAL", newLabel="HARGA FAMA", strikeAt=2.05, dur=3.6)),
        ],
        sfx=[(2.60, "pop_long", 0.40), (6.25, "riser", 0.12), (8.45, "coins", 0.55), (8.45, "pop_hard", 0.35)],
        zoom=[(2.60, 1.0), (4.4, 1.08), (7.30, 1.16)],
    ),
]

# ------------------------------------------------------------------ MONTAGE (beat-locked)
# (id, clip, source_in, beats, extra)   – graphic / sfx / zoom times are source seconds of that clip
B = BEAT
SHOTS = [
    # --- the drop: campaign reveal (poster over a blurred close-up of vegetables, no faces behind it)
    ("kempen", "0826_04", 28.90, 8, dict(flash=False,
        gfx=[(28.90, "campaign", dict(prices=[["RM2", 28.90 + 3 * B], ["RM3", 28.90 + 4 * B], ["RM5", 28.90 + 5 * B]],
                                       note="Barangan terpilih di Pasar Tani FAMA", noteAt=28.90 + 6 * B, dur=8 * B))],
        sfx=[(28.90, "impact_big", 0.45), (28.92, "whoosh_cine", 0.30),
             (28.90 + 3 * B, "pop_hard", 0.40), (28.90 + 4 * B, "pop_hard", 0.40), (28.90 + 5 * B, "pop_hard", 0.40),
             (28.90 + 5 * B, "coin_win", 0.35)],
        zoom=[(28.90, 1.0)])),
    # --- arrival
    ("tiba", "0826_24", 0.30, 8, dict(voice_gain=0.55,
        gfx=[(0.30, "location", dict(title="Pasar Tani Seksyen 13", sub="Shah Alam, Selangor", dur=3.9)),
             (0.75, "lowerthird", dict(name="PENGERUSI FAMA", role="Turun padang \u2022 Tanya terus usahawan", dur=3.5))],
        sfx=[(0.30, "swoosh_accent", 0.35), (0.75, "click_ui", 0.45)],
        zoom=[(0.30, 1.0), (2.25, 1.06)])),
    # --- 01 turun padang: asking the vendors about prices
    ("tanya1", "0825_06", 4.00, 4, dict(
        gfx=[(4.00, "chapter", dict(num="01", title="TURUN PADANG", sub="Tanya sendiri harga dengan usahawan", emoji="\U0001F5E3\uFE0F", fixY=1060, dur=2.4))],
        sfx=[(4.00, "swoosh_accent", 0.35)],
        zoom=[(4.00, 1.0), (5.0, 1.12)])),
    ("tanya2", "0824_43", 19.0, 4, dict(flash=False, zoom=[(19.0, 1.0), (20.0, 1.08)])),
    ("tanya3", "0824_52", 2.80, 4, dict(flash=False, zoom=[(2.80, 1.05)])),
    ("tanya4", "0824_48", 1.00, 4, dict(flash=False,
        gfx=[(1.25, "question", dict(text="MASIH UNTUNG?", dur=1.6))],
        sfx=[(1.25, "pop_bubble", 0.5)],
        zoom=[(1.00, 1.0), (2.0, 1.07)])),
    ("tanya5", "0825_19", 13.0, 4, dict(flash=False, zoom=[(13.0, 1.04)])),
    # --- 02 jimat & untung: win-win
    ("jimat1", "0826_07", 0.40, 4, dict(
        gfx=[(0.40, "chapter", dict(num="02", title="JIMAT & UNTUNG", sub="Ringankan beban rakyat", emoji="\U0001F4B0", dur=2.4))],
        sfx=[(0.40, "swoosh_accent", 0.35)],
        zoom=[(0.40, 1.04)])),
    ("jimat2", "0826_21", 0.40, 8, dict(flash=False,
        gfx=[(0.40 + 0.5 * B, "checklist", dict(title="MENANG-MENANG", items=[["Rakyat jimat", 0.40 + 1 * B], ["Usahawan untung", 0.40 + 3 * B]], dur=7 * B))],
        sfx=[(0.40 + 1 * B, "correct", 0.35), (0.40 + 3 * B, "correct", 0.35)],
        zoom=[(0.40, 1.0), (0.40 + 4 * B, 1.06)])),
    ("jimat3", "0826_19", 18.2, 4, dict(flash=False, zoom=[(18.2, 1.0), (19.2, 1.08)])),
    ("jimat4", "0826_48", 0.90, 4, dict(flash=False, zoom=[(0.90, 1.0), (1.9, 1.06)])),
    ("jimat5", "0827_05", 7.00, 4, dict(flash=False, zoom=[(7.00, 1.05)])),
    # --- 03 Selangor perintis
    ("perintis1", "0827_09", 0.30, 4, dict(
        gfx=[(0.30, "chapter", dict(num="03", title="SELANGOR PERINTIS", sub="Kempen Super Jimat 2, 3 & 5", emoji="\U0001F680", dur=2.4))],
        sfx=[(0.30, "swoosh_accent", 0.35)],
        zoom=[(0.30, 1.0), (1.3, 1.06)])),
    ("perintis2", "0826_41", 0.30, 6, dict(flash=False,
        gfx=[(0.30, "rollout", dict(lead="SELANGOR", follow="Diikuti negeri & lokasi lain", dur=6 * B))],
        sfx=[(0.30, "impact_logo", 0.35), (0.30 + 14 / 30, "pop_bubble", 0.35), (0.30 + 20 / 30, "pop_bubble", 0.35),
             (0.30 + 26 / 30, "pop_bubble", 0.35), (0.30 + 32 / 30, "pop_bubble", 0.35)],
        zoom=[(0.30, 1.04)])),
    ("perintis3", "0826_38", 0.40, 4, dict(flash=False,
        sfx=[(1.40, "coins", 0.35)],
        zoom=[(0.40, 1.0), (1.4, 1.08)])),
    ("gambar", "0826_35", 0.20, 6, dict(flash=False, voice_gain=0.45,
        gfx=[(0.20, "photo", dict(label="SESI BERGAMBAR", shots=[0.95, 1.93], dur=2.9))],
        sfx=[(1.15, "shutter", 0.6), (2.13, "shutter", 0.6)],
        zoom=[(0.20, 1.0), (1.15, 1.05), (2.13, 1.10)])),
    ("akhir", "0827_13", 0.40, 8, dict(flash=False,
        gfx=[(0.70, "endcard", dict(line1="Super Jimat 2, 3 & 5 @ Pasar Tani", line2="Selangor Perintis!", cta="Jom ke Pasar Tani berhampiran!", dur=3.6))],
        sfx=[(0.70, "positive", 0.30), (0.75, "applause_small", 0.18)],
        zoom=[(0.40, 1.0)])),
]

# frame-exact beat grid: shot k ends at H + (cumulative beats) * BEAT
_beats = 0
_prev_end = HOOK_FRAMES
for sid, clip, t_in, beats, extra in SHOTS:
    _beats += beats
    end_f = round((H + _beats * BEAT) * FPS)
    n = end_f - _prev_end
    _prev_end = end_f
    gain = extra.pop("voice_gain", 0.30)  # ambient market sound sits low under the music
    PIECES.append(dict(id=sid, clip=clip, ranges=[(t_in, t_in + n / FPS)], tighten=None,
                       caption="", voice_gain=gain, **extra))

# music: start the track so that its drop lands on the first montage frame
META = dict(
    music=dict(src="music/s13_474.mp3", fromSec=round(DROP_IN_TRACK - H, 3), open=0.42, under=0.085,
               loud=["kempen", "tiba"]),
)
