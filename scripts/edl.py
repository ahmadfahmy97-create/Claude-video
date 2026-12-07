"""Edit decision list – Jelajah Semarak Tani Menteri KPKM, Ning Plantation, Sungai Tukau, Miri (1 Dis 2026).

Two kinds of piece:

* soundbite piece  – plays `clip` audio over the source `ranges` (seconds). Pauses inside a range are
  tightened by build.py. Times in broll / gfx / sfx / zoom are SOURCE seconds of `clip`.
    caption : corrected on-screen text (aligned to Whisper word timings by build.py)
    broll   : (source_time, video_clip_or_None, video_in) – picture switches, anchored to the audio clock
* VO piece (has `vo`) – a montage of `shots` (clip, in, seconds) with the voice-over `public/vo/<vo>.wav`
  on top and the shots' own natural sound underneath at `nat` gain. Times in gfx / sfx are seconds
  from the start of the piece. `vo_at` = when the VO starts inside the piece.

gfx  : (time, graphic_type, props)     sfx : (time, sound_name, volume)     zoom : (time, scale)
"""

# Voice-over script. `text` = on-screen caption (and what you read when you record);
# `tts` = the same line spelled out for the scratch TTS ("|" = short breath).
VO = {
    "vo1": dict(
        text="1 Disember. Jelajah Semarak Tani Menteri Pertanian dan Keterjaminan Makanan tiba di Ning Plantation, Sungai Tukau, Miri.",
        tts="satu disember.|jelajah semarak tani menteri pertanian dan keterjaminan makanan,|tiba di ning plantation, sungai tukau, miri.",
    ),
    "vo2": dict(
        text="Ladang lebih 300 ekar ini mengusahakan nanas SG1, Sarawak Gold. Ditanam berplot, dituai bergilir sepanjang tahun.",
        tts="ladang lebih tiga ratus ekar ini mengusahakan nanas es ji wan, sarawak gold.|ditanam berplot, dituai bergilir sepanjang tahun.",
    ),
    "vo3": dict(
        text="Dalam majlis yang sama, insentif input pertanian diserahkan kepada pengusaha nanas Zon Utara.",
        tts="dalam majlis yang sama,|insentif input pertanian diserahkan kepada pengusaha nanas zon utara.",
    ),
    "vo4": dict(
        text="Dari ladang, ke kilang, hingga ke pasaran. FAMA terus memperkukuh rantaian bekalan agromakanan di Sarawak.",
        tts="dari ladang, ke kilang, hingga ke pasaran.|fama terus memperkukuh rantaian bekalan agromakanan di sarawak.",
    ),
}

MINISTER = dict(name="Datuk Seri Haji Mohamad Sabu", role="Menteri Pertanian dan Keterjaminan Makanan")
CHAIRMAN = dict(name="Abang Kerdee", role="Pengerusi FAMA")

PIECES = [
    # ------------------------------------------------------------------ 1. HOOK (cold open)
    dict(
        id="hook", clip="0483", ranges=[(153.25, 158.95)], tighten=0.10,
        caption="Dan bila ada kilang nanti, saya yakin, pemasarannya tidak ada masalah.",
        broll=[(153.25, "0474", 158.2), (155.40, None, 0)],
        gfx=[(155.45, "headline", dict(kicker="MENTERI KPKM", text="“PEMASARAN TIDAK ADA MASALAH”", hi=["PEMASARAN"], dur=3.4))],
        sfx=[(153.25, "riser", 0.25), (155.45, "impact_big", 0.35)],
        zoom=[(153.25, 1.08), (155.40, 1.0), (157.19, 1.16)],
    ),
    # ------------------------------------------------------------------ 2. TITLE
    dict(
        id="title", vo=None, nat=0.35,
        shots=[("0465", 21.0, 1.4), ("0471", 3.0, 1.3)],
        gfx=[(0.0, "title", dict(kicker="JELAJAH SEMARAK TANI", text="NANAS SARAWAK GOLD", sub="Ning Plantation • Miri, Sarawak", dur=2.7))],
        sfx=[(0.0, "whoosh_cine", 0.35), (0.12, "impact_logo", 0.45)],
    ),
    # ------------------------------------------------------------------ 3. ARRIVAL (VO1)
    dict(
        id="arrive", vo="vo1", vo_at=0.25, nat=0.30,
        shots=[("0461", 52.5, 3.0), ("0462", 0.6, 2.6), ("0463", 0.4, 2.8), ("0475", 2.6, 3.4)],
        gfx=[(2.9, "location", dict(title="Ning Plantation", sub="Sungai Tukau, Miri, Sarawak", dur=4.2)),
             (0.3, "datechip", dict(text="1 DISEMBER 2026", dur=2.6))],
        sfx=[(2.9, "pop_long", 0.35)],
    ),
    # ------------------------------------------------------------------ 4. FARM (VO2)
    dict(
        id="farm", vo="vo2", vo_at=0.15, nat=0.30,
        shots=[("0471", 1.0, 2.8), ("0470", 18.4, 2.6), ("0466", 1.0, 2.4), ("0465", 40.0, 2.0), ("0473", 225.4, 2.2)],
        gfx=[(0.35, "bigstat", dict(top="EKAR", value="300+", bottom="LADANG NANAS", dur=2.6)),
             (5.2, "tag", dict(text="🍍 DITUAI BERGILIR SEPANJANG TAHUN", dur=3.4))],
        sfx=[(0.35, "impact_logo", 0.35), (5.2, "whoosh_fast", 0.15)],
    ),
    dict(
        id="sg1", clip="0473", ranges=[(235.75, 241.70)], tighten=0.10, voice_gain=1.15,
        caption="Ni nanas ni, ada banyak sulur dia. SG1. SG1. Kod SG1. Sarawak Gold.",
        gfx=[(238.45, "stamp", dict(text="SG1 • SARAWAK GOLD", dur=3.0))],
        sfx=[(238.45, "pop_hard", 0.4)],
        zoom=[(235.75, 1.0), (238.45, 1.15)],
    ),
    # ------------------------------------------------------------------ 5. TASTE
    dict(
        id="manis", clip="0474", ranges=[(54.15, 58.35)], tighten=None, voice_gain=1.25,
        caption="Manis kan? Kalau Datuk Seri dah cakap manis...",
        broll=[(54.15, "0474", 49.6), (56.30, None, 0)],
        gfx=[(54.30, "sticker", dict(emoji="🍍", dur=1.6)), (56.9, "stamp", dict(text="MANIS!", dur=1.5))],
        sfx=[(54.30, "pop_bubble", 0.5), (56.9, "pop_hard", 0.35)],
        zoom=[(54.15, 1.12)],
    ),
    dict(
        id="brix", clip="0474", ranges=[(153.25, 164.35), (164.45, 170.40)], tighten=0.10, voice_gain=1.1,
        caption="Kajian oleh Universiti Teknologi Malaysia, bahan buangan ini kita akan buat sebagai pemanis kepada minuman. Dalam kajian, dia dapat mencapai Brix 25. Cukup manis.",
        gfx=[(153.40, "lowerthird", dict(**CHAIRMAN, dur=4.0)),
             (158.55, "tag", dict(text="🔬 KAJIAN UTM: SISA NANAS → PEMANIS", dur=5.2)),
             (167.80, "bigstat", dict(top="CUKUP MANIS", value="BRIX 25", bottom="HASIL KAJIAN", dur=2.6))],
        sfx=[(153.40, "swoosh_accent", 0.3), (158.55, "click_ui", 0.45), (167.80, "impact_logo", 0.4)],
        zoom=[(153.25, 1.0), (158.5, 1.1), (164.45, 1.0), (167.8, 1.18)],
    ),
    # ------------------------------------------------------------------ 6. HANDOVER (VO3)
    dict(
        id="input", vo="vo3", vo_at=0.2, nat=0.35,
        shots=[("0476", 2.0, 2.4), ("0478", 27.2, 2.6), ("0478", 69.5, 2.5), ("0479", 3.0, 2.5), ("0481", 1.0, 2.2)],
        gfx=[(0.3, "tag", dict(text="MAJLIS PENYERAHAN INPUT PERTANIAN", dur=4.4)),
             (5.0, "chips", dict(items=[["RM92,500", 2.4], ["RM175,750", 4.9]], title="INSENTIF INPUT PERTANIAN", dur=4.9))],
        sfx=[(2.4, "coins", 0.35), (4.9, "coins", 0.35), (9.6, "applause_small", 0.35), (7.5, "shutter", 0.35)],
    ),
    # ------------------------------------------------------------------ 7. MINISTER
    dict(
        id="subur", clip="0483", ranges=[(121.60, 128.60)], tighten=0.10,
        caption="Dan ladang nanas ini bagi saya lihat amat berjaya. Amat subur.",
        broll=[(126.05, "0461", 12.0)],
        gfx=[(121.70, "lowerthird", dict(**MINISTER, dur=4.2)), (127.62, "stamp", dict(text="AMAT SUBUR", dur=1.6))],
        sfx=[(121.70, "swoosh_accent", 0.3), (127.62, "pop_hard", 0.35)],
        zoom=[(121.6, 1.0), (124.2, 1.1)],
    ),
    dict(
        id="kerja", clip="0483", ranges=[(101.10, 108.20), (109.50, 113.00)], tighten=0.10,
        caption="Terutama sekali melahirkan pekerjaan kepada penduduk-penduduk di sini. 80. Lebih kurang 80 lebihlah.",
        broll=[(103.95, "0471", 4.0), (106.75, None, 0)],
        gfx=[(109.55, "bigstat", dict(top="PEKERJA TEMPATAN", value="80+", bottom="PELUANG KERJA", dur=2.8))],
        sfx=[(109.55, "impact_logo", 0.4)],
        zoom=[(101.1, 1.06), (109.5, 1.18)],
    ),
    dict(
        id="belajar", clip="0483", ranges=[(139.10, 145.65)], tighten=0.10,
        caption="Kita harap penduduk-penduduk di sekitar boleh datang belajar daripada penjagaan nanas di sini.",
        broll=[(141.40, "0473", 252.0), (144.40, None, 0)],
        zoom=[(139.1, 1.0), (144.4, 1.12)],
    ),
    dict(
        id="eksport", clip="0483", ranges=[(249.60, 263.68)], tighten=0.10,
        caption="Kebelakangan ini, DOSM melaporkan nilai eksport kita meningkat. Terutama sekali nanas, durian, sarang burung, kopi dan produk kopi. Ini yang menggembirakan kita.",
        broll=[(253.70, "0490", 12.4), (260.95, None, 0)],
        gfx=[(251.70, "tag", dict(text="📈 NILAI EKSPORT AGRO MENINGKAT", dur=2.0)),
             (253.75, "checklist", dict(title="EKSPORT UTAMA", items=[["Nanas", 254.77], ["Durian", 255.73], ["Sarang burung", 257.37], ["Kopi", 258.79]], dur=7.0))],
        sfx=[(251.70, "whoosh_fast", 0.15), (254.77, "click_ui", 0.55), (255.73, "click_ui", 0.55), (257.37, "click_ui", 0.55), (258.79, "click_ui", 0.55)],
        zoom=[(249.6, 1.0), (260.95, 1.14)],
    ),
    # ------------------------------------------------------------------ 8. CLOSE (VO4)
    dict(
        id="close", vo="vo4", vo_at=0.2, nat=0.30,
        shots=[("0479", 10.5, 2.4), ("0465", 60.0, 2.6), ("0464", 84.0, 2.4), ("0461", 56.0, 5.0)],
        gfx=[(0.3, "journey", dict(steps=["LADANG", "KILANG", "PASARAN"], at=[0.3, 1.25, 2.3], dur=4.4)),
             (6.2, "endcard", dict(line1="Jelajah Semarak Tani • Sarawak", line2="Dari ladang ke pasaran", cta="Kongsi & sokong produk tani tempatan!", dur=6.2))],
        sfx=[(0.3, "pop_whoosh", 0.35), (1.25, "pop_whoosh", 0.35), (2.3, "pop_whoosh", 0.35), (6.2, "positive", 0.3)],
    ),
]
