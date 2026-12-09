"""Edit decision list – SUPER JIMAT RM2 | RM3 | RM5 (Pengerusi FAMA, Pasar Tani Seksyen 13, Shah Alam).

Storyboard (documentary, spontaneous, close to the people – 60-90 s), v4:
  intro "INISIATIF BARU DARI FAMA DIHIDUPKAN KEMBALI" (kinetic title card)
  open  poster "FAMA Super Baloi @ Pasar Tani" full frame
  hook  "Berapa harga jual? Ada untung lagi?"  over the Chairman's real conversation at the chicken stall
  01    turun padang & menyapa usahawan
  02    tanya terus: harga jual, kos & untung (real audio; price tag RM13 -> RM10;
        perbincangan bersama Pengarah FAMA Negeri Selangor; Chairman: RM5 -> RM3, "RM3" heard over the vegetables)
  03    produk, tanda harga & reaksi pelanggan
  04    Selangor negeri perintis Jualan Super RM2, RM3 & RM5
  v5: voices taken out (ambience kept) on the vendor's call, the first half of the Chairman's RM5 line
      and the two vegetable-stall lines; photo-session shot removed.
  end   gambar bersama masyarakat (Google Photos album) + "Harga Berpatutan, Usahawan Terbela"
  No emoji anywhere, no narration voice-over: only the real conversation.

Audio: the conversation is buried in crowd noise, so every clip plays from a voice-lifted mix
(demucs vocals + crowd at -8 dB, AUDIO_DIR). Subtitles only where the words were confirmed by
several transcription passes; the rest of the dialogue plays without subtitles.

Build:  npm run build:s13
"""

FPS = 30
BEAT = 60 / 140          # music/s13_hype.mp3, 140 BPM (grid fitted to onsets 16-178 s, phase 0.144 s)
DROP_IN_TRACK = 29.715   # beat 69: first full-energy beat (a phrase start)
HALF = BEAT / 2
B = BEAT

PIECES = []


def add(pid, clip, ranges, **kw):
    PIECES.append(dict(id=pid, clip=clip, ranges=ranges, tighten=kw.pop("tighten", None),
                       caption=kw.pop("caption", ""), **kw))


# ------------------------------------------------------------------ INTRO: title card
I = 90 / FPS   # 7 beats
add("intro", "0826_04", [(3.2, 3.2 + I)], flash=False, voice_gain=0.12,
    gfx=[(3.2, "intro", dict(lines=[["INISIATIF BARU", 0.10], ["DARI FAMA", 3 * B], ["DIHIDUPKAN KEMBALI", 5 * B]],
                             bg="campaign/super_baloi.jpg", dur=I))],
    sfx=[(3.2 + 0.10, "whoosh_cine", 0.25), (3.2 + 0.10, "pop_hard", 0.30), (3.2 + 3 * B, "pop_hard", 0.30),
         (3.2 + 5 * B, "impact_big", 0.32)])

# ------------------------------------------------------------------ OPENER: campaign poster, full frame
P = 96 / FPS   # 7.5 beats
add("poster", "0826_04", [(0.0, P)], flash=False, voice_gain=0.12,
    gfx=[(0.0, "poster", dict(src="campaign/super_baloi.jpg", w=1024, h=1536, dur=P))],
    sfx=[(0.0, "impact_big", 0.40), (0.02, "whoosh_cine", 0.26)])

# ------------------------------------------------------------------ HOOK (before the drop)
H = 135 / FPS  # 4.5 s of the Chairman talking with the chicken seller
add("hook", "0824_43", [(5.60, 5.60 + H)], flash=True, duck=True, voice_gain=1.25,
    gfx=[(5.62, "headline", dict(kicker="PENGERUSI FAMA TURUN PADANG", text="BERAPA HARGA JUAL? | ADA UNTUNG LAGI?", dur=4.4))],
    sfx=[(5.62, "pop_long", 0.35), (5.60 + H - 2.62, "riser", 0.14)],
    zoom=[(5.60, 1.0), (7.4, 1.08)])
START = I + P + H  # the drop lands here

# community photos (album "Lawatan Ke Pasar Tani Shah Alam"): [file, focus x, start (s, relative)]
PHOTOS = ["p005", "p027", "p040", "p053", "p061", "p079", "p088"]
FOCUS = [0.40, 0.47, 0.45, 0.62, 0.52, 0.50, 0.50]
PH_BEATS = [3, 3, 3, 3, 3, 3, 12]
ph, acc = [], 0
for f, x, n in zip(PHOTOS, FOCUS, PH_BEATS):
    ph.append([f"s13/photos/{f}.jpg", x, round(acc * B, 3)])
    acc += n
MONT = acc

# ------------------------------------------------------------------ AFTER THE DROP – every cut on the beat grid
# Each entry: (id, clip, source_in, length) where length is beats (int) for b-roll, or a source end time
# ("end", t) for dialogue – dialogue pieces are extended to the next half-beat so the cut stays on the grid.
SEQ = [
    # --- 01 turun padang & menyapa
    ("sapa1", "0826_24", 0.00, ("end", 4.45), dict(voice_gain=1.0, mute="all",
        gfx=[(0.05, "chapter", dict(num="01", title="TURUN PADANG", sub="Menyapa usahawan & pengunjung", dur=2.4)),
             (2.50, "lowerthird", dict(name="PENGERUSI FAMA", role="Pasar Tani Seksyen 13, Shah Alam", dur=2.2))],
        sfx=[(0.0, "impact_big", 0.30), (0.05, "swoosh_accent", 0.35), (2.50, "click_ui", 0.4)],
        zoom=[(0.0, 1.0), (2.4, 1.06)])),
    ("sapa2", "0826_21", 0.30, 4, dict(flash=False, zoom=[(0.3, 1.05)])),
    ("sapa4", "0825_19", 13.0, 4, dict(flash=False, zoom=[(13.0, 1.0), (14.0, 1.06)])),

    # --- 02 tanya terus: harga jual, kos & untung
    ("tanya1", "0824_43", 15.0, ("end", 21.0), dict(duck=True, voice_gain=1.25,
        gfx=[(15.0, "chapter", dict(num="02", title="TANYA TERUS", sub="Harga jual, kos & untung", dur=2.3)),
             (17.4, "checklist", dict(title="PENGERUSI BERTANYA", icon="q", items=[["Harga jual?", 17.6], ["Kos?", 18.4], ["Untung?", 19.2]], dur=3.6))],
        sfx=[(15.0, "swoosh_accent", 0.35), (17.6, "pop_bubble", 0.4), (18.4, "pop_bubble", 0.4), (19.2, "pop_bubble", 0.4)],
        zoom=[(15.0, 1.0), (17.4, 1.07)])),
    ("tanya2", "0825_06", 3.00, ("end", 7.2), dict(duck=True, voice_gain=1.2, flash=False,
        gfx=[(3.40, "price", dict(old="RM13", new="RM10", oldLabel="HARGA ASAL", newLabel="HARGA PASAR TANI", strikeAt=1.3, fixY=1000, dur=3.6))],
        sfx=[(4.70, "coins", 0.45)],
        zoom=[(3.0, 1.0), (4.2, 1.10)])),
    ("tanya3", "0824_52", 2.80, 4, dict(flash=False, voice_gain=0.5, zoom=[(2.8, 1.05)])),
    ("tanya4", "0824_48", 1.00, ("end", 5.9), dict(duck=True, voice_gain=1.2, flash=False,
        gfx=[(1.2, "lowerthird", dict(name="PERBINCANGAN TERUS", role="Bersama Pengarah FAMA Negeri Selangor", dur=3.4))],
        sfx=[(1.2, "click_ui", 0.35)],
        zoom=[(1.0, 1.0), (3.4, 1.08)])),
    # L-cut: after "...RM5," the picture moves to the vegetables while the Chairman says "kita nak jual dengan harga RM3"
    ("tanya5", "0826_29", 0.85, ("end", 9.63), dict(flash=False, voice_gain=1.0, cut=[(6.50, 7.30)],
        broll=[(5.46, "0826_04", 28.0)], mute=[(0.85, 5.44)],
        caption="Kita nak jual dengan harga RM3.", caption_from=5.40,
        gfx=[(4.10, "price", dict(old="RM5", new="RM3", oldLabel="HARGA ASAL", newLabel="HARGA FAMA", strikeAt=3.55, dur=5.0))],
        sfx=[(5.46, "whoosh_cine", 0.18), (8.45, "coins", 0.5), (8.45, "pop_hard", 0.3)],
        zoom=[(0.85, 1.0), (4.1, 1.08), (5.46, 1.0), (7.3, 1.08)])),

    # --- 03 produk, tanda harga & reaksi pelanggan
    ("produk2", "0826_07", 0.40, 6, dict(voice_gain=0.4,
        gfx=[(0.40, "chapter", dict(num="03", title="RAKYAT JIMAT", sub="Produk segar, harga mesra", dur=2.4))],
        sfx=[(0.40, "swoosh_accent", 0.35)],
        zoom=[(0.4, 1.0), (1.4, 1.05)])),
    ("produk3", "0826_52", 2.25, ("end", 4.40), dict(flash=False, voice_gain=1.0, mute="all",
        zoom=[(2.25, 1.05)])),
    ("produk4", "0827_05", 9.90, ("end", 14.95), dict(flash=False, voice_gain=1.0, mute="all",
        gfx=[(13.50, "stamp", dict(text="SAYUR RM3", dur=1.6))],
        sfx=[(13.50, "pop_hard", 0.4)],
        zoom=[(9.9, 1.0), (12.3, 1.08)])),
    ("produk5", "0826_19", 18.2, 4, dict(flash=False, voice_gain=0.5, zoom=[(18.2, 1.0), (19.2, 1.08)])),
    ("produk6", "0826_48", 0.90, 4, dict(flash=False, voice_gain=0.4, zoom=[(0.9, 1.0), (1.9, 1.06)])),

    # --- 04 Selangor negeri perintis
    ("perintis1", "0827_09", 0.30, 6, dict(voice_gain=0.45,
        gfx=[(0.30, "chapter", dict(num="04", title="SELANGOR PERINTIS", sub="Jualan Super RM2, RM3 & RM5", dur=2.5))],
        sfx=[(0.30, "swoosh_accent", 0.35), (0.35, "impact_logo", 0.3)],
        zoom=[(0.3, 1.0), (1.8, 1.06)])),
    ("perintis2", "0826_41", 0.30, 8, dict(flash=False, voice_gain=0.4,
        gfx=[(0.30, "rollout", dict(lead="SELANGOR", follow="Diperluas ke negeri & lokasi lain", dur=8 * B))],
        sfx=[(0.30, "impact_logo", 0.3), (0.30 + 14 / 30, "pop_bubble", 0.3), (0.30 + 20 / 30, "pop_bubble", 0.3),
             (0.30 + 26 / 30, "pop_bubble", 0.3), (0.30 + 32 / 30, "pop_bubble", 0.3)],
        zoom=[(0.3, 1.04)])),

    # --- penutup: gambar bersama masyarakat, mesej akhir
    ("masyarakat", "0826_04", 0.0, MONT, dict(flash=False, voice_gain=0.15,
        gfx=[(0.0, "montage", dict(photos=ph, title="BERSAMA MASYARAKAT", sub="Pasar Tani Seksyen 13, Shah Alam", dur=MONT * B)),
             (ph[-1][2] + 0.35, "endcard", dict(line1="Super Jimat RM2 | RM3 | RM5", line2="Harga Berpatutan, Usahawan Terbela",
                                                cta="Diperluas ke negeri & lokasi lain", fixY=1250, dur=MONT * B - ph[-1][2] - 0.35))],
        sfx=[(0.0, "whoosh_cine", 0.25)] + [(x[2], "shutter", 0.45) for x in ph[1:]] +
            [(ph[-1][2] + 0.35, "positive", 0.30), (ph[-1][2] + 0.4, "applause_small", 0.18)])),
]

# ------------------------------------------------------------------ place everything on the beat grid
t_out = START  # output seconds where the next piece starts (after the hook)
grid_beats = 0.0
for sid, clip, t_in, length, extra in SEQ:
    extra = dict(extra)
    cut = extra.pop("cut", [])
    if isinstance(length, int):
        grid_beats += length
    else:
        src_end = length[1]
        spoken = (src_end - t_in) - sum(b - a for a, b in cut)
        grid_beats += -(-spoken // HALF) * 0.5  # round up to the next half beat
    end_f = round((START + grid_beats * BEAT) * FPS)
    n = end_f - round(t_out * FPS)
    t_out = end_f / FPS
    # build source ranges of exactly n frames, skipping any cut-out pause
    ranges, a, left = [], t_in, n
    for c0, c1 in cut + [(1e9, 1e9)]:
        take = min(left, round((c0 - a) * FPS))
        ranges.append((a, a + take / FPS))
        left -= take
        if left <= 0:
            break
        a = c1
    gain = extra.pop("voice_gain", 0.35)
    PIECES.append(dict(id=sid, clip=clip, ranges=ranges, tighten=None,
                       caption=extra.pop("caption", ""), voice_gain=gain, **extra))

TOTAL = t_out

META = dict(
    music=dict(src="music/s13_hype.mp3", fromSec=round(DROP_IN_TRACK - START, 3), open=0.36, under=0.07,
               loud=["intro", "poster", "masyarakat"],
               # skip the quiet breakdown (beats 197-228): at the phrase start 128 beats after the drop jump to the second drop
               loop=dict(at=round(DROP_IN_TRACK + 128 * BEAT, 3), to=round(DROP_IN_TRACK + 160 * BEAT, 3))),
)

if __name__ == "__main__":
    for p in PIECES:
        d = sum(b - a for a, b in p["ranges"])
        print(f"{p['id']:10s} {p['clip']} {p['ranges'][0][0]:6.2f}..{p['ranges'][-1][1]:6.2f}  {d:5.2f}s")
    print(f"total {TOTAL:.2f}s")
