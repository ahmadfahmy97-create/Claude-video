"""Edit decision list – Pasar Tani Pekan Lawas (Jelajah Semarak Tani Menteri KPKM di Sarawak).

v2: no voice-over. The story is told by the real conversations with the traders, with short music-only
b-roll moments between the chapters (title, arrival, FAMA message, close).

Beats are laid end to end with a small gap:
  bite  : natural sound from the footage, picture in sync with it.
          ranges  [(src_in, src_out)] of one clip, joined (pauses / repeats removed)
          cover   [(anchor, clip | None, src_in)] – cut away to another shot while the sound carries on
                  (None = back to the speaker in sync)
  broll : music only. shots [(clip, src_in, seconds[, speed])]; speed < 1 = smooth slow motion (48 fps source)
gfx [(anchor, type, props)], sfx [(anchor, sound, volume)], zoom [(anchor, scale)]
anchor = seconds from the beat start, or a word of the caption (first match).
"""

SEQ = [
    # ================================================================ HOOK – the selfie joke
    dict(
        id="hook", kind="bite", section="hook", clip="0426", ranges=[(13.72, 14.80), (16.85, 20.10)],
        caption="Boleh bergambar kah? Kalau selfie, dua ringgit!",
        gfx=[("selfie", "sticker", dict(emoji="😂", dur=1.6)),
             ("ringgit", "stamp", dict(text="RM2 SEKALI SELFIE!", dur=1.2, size=84))],
        sfx=[(0.0, "pop_whoosh", 0.35), ("bergambar", "shutter", 0.55), ("selfie", "shutter", 0.5), ("ringgit", "coins", 0.5)],
        zoom=[(0.0, 1.0), ("Kalau", 1.12)],
    ),
    # ================================================================ TITLE
    dict(
        id="title", kind="broll", section="buka",
        shots=[("0429", 42.4, 1.5, 0.7), ("0428", 80.0, 1.5, 0.7)],
        gfx=[(0.0, "headline", dict(kicker="MENTERI KPKM DI SARAWAK", text="JELAJAH SEMARAK TANI", dur=2.9, hi=["SEMARAK"])),
             (0.9, "location", dict(title="Pasar Tani Pekan Lawas", sub="Lawas, Sarawak", dur=2.1))],
        sfx=[(0.0, "impact_logo", 0.45), (0.05, "whoosh_cine", 0.3), (0.9, "pop_long", 0.35)],
    ),
    # ================================================================ ARRIVAL
    dict(
        id="welcome", kind="bite", section="tiba", clip="0435", ranges=[(7.68, 10.25)],
        caption="Selamat datang ke Lawas! Pasar Tani Lawas.",
        gfx=[(0.0, "tag", dict(text="2 DIS 2026 • 7:30 PAGI", dur=2.4))],
        sfx=[(0.0, "whoosh_fast", 0.22), (0.0, "applause_small", 0.18)],
        zoom=[(0.0, 1.0), ("Pasar", 1.1)],
    ),
    dict(
        id="arrive", kind="broll", section="tiba",
        shots=[("0434", 19.0, 1.2), ("0431", 0.8, 1.9), ("0433", 1.8, 1.9)],
        gfx=[(1.2, "lowerthird", dict(name="YB MENTERI KPKM", role="Menteri Pertanian dan Keterjaminan Makanan", dur=1.9)),
             (3.1, "lowerthird", dict(name="PENGERUSI FAMA", role="Lembaga Pemasaran Pertanian Persekutuan", dur=1.9, accent="red"))],
        sfx=[(1.2, "swoosh_accent", 0.3), (3.1, "swoosh_accent", 0.3)],
    ),
    # ================================================================ INDOOR – fish & kuih
    dict(
        id="sila", kind="bite", section="dalam", clip="0427", ranges=[(49.40, 51.60)],
        caption="Oh, ada lagi, ada lagi. Sila, sila.",
        gfx=[(0.0, "tag", dict(text="JALAN-JALAN PASAR TANI", dur=2.2))],
        sfx=[(0.0, "whoosh_air", 0.22)],
        zoom=[(0.0, 1.0), ("Sila", 1.1)],
    ),
    dict(
        id="rm10", kind="bite", section="dalam", clip="0428", ranges=[(59.70, 63.50)],
        caption="Oh, yang ni RM10. Ini yang besar tadi.",
        gfx=[("RM10", "stamp", dict(text="RM10", dur=1.6))],
        sfx=[("RM10", "coins", 0.45)],
        zoom=[(0.0, 1.0), ("besar", 1.12)],
    ),
    dict(
        id="kelupis", kind="bite", section="dalam", clip="0432", ranges=[(62.15, 63.35), (65.00, 66.40), (80.00, 82.45)],
        caption="Kelupis? Kelupis. Oh, daun lain tau. Kuih pulut dia dalam air gula tu.",
        gfx=[(0.0, "tag", dict(text="KUIH KELUPIS", dur=2.4)), ("Kuih", "sticker", dict(emoji="🍙", dur=1.4))],
        sfx=[(0.0, "swoosh_accent", 0.25), ("Kuih", "pop_long", 0.4)],
        zoom=[(0.0, 1.0), ("Kuih", 1.1)],
    ),
    # ================================================================ OUTDOOR – talking to the traders
    dict(
        id="bisnes", kind="bite", section="luar", clip="0435",
        ranges=[(12.00, 13.05), (17.20, 19.55), (20.40, 21.60), (189.10, 190.45), (197.90, 199.15)],
        caption="Bagaimana bisnis, okey? Ini kena ribut kemarin kan? 6 kemah habis. Eh, 7. Minggu lepas kena ribut. Semua kedai kena?",
        cover=[("Minggu", "0436", 0.5), ("Semua", "0435", 17.6)],
        gfx=[(0.0, "tag", dict(text="BERTANYA KHABAR PENIAGA", dur=2.6))],
        sfx=[(0.0, "whoosh_cine", 0.25)],
        zoom=[(0.0, 1.0), ("ribut", 1.1)],
    ),
    dict(
        id="udang", kind="bite", section="luar", clip="0435", ranges=[(63.40, 64.00), (71.50, 73.30), (75.80, 76.60)],
        caption="Udang kering. 20 ringgit, sudah kopek bagus. Ini yang kecil kah?",
        gfx=[("20", "stamp", dict(text="RM20", dur=1.6))],
        sfx=[("20", "coins", 0.45)],
        zoom=[(0.0, 1.05), ("20", 1.14)],
    ),
    dict(
        id="brownies", kind="bite", section="luar", clip="0435", ranges=[(212.25, 215.80), (217.30, 218.35)],
        caption="Oh, brownies. Brownies pun dia buat kecil-kecil macam ni lah. One bite, one bite.",
        gfx=[("One", "sticker", dict(emoji="🍫", dur=1.2))],
        sfx=[("One", "pop_bubble", 0.5)],
        zoom=[(0.0, 1.0), ("One", 1.12)],
    ),
    dict(
        id="nyaman", kind="bite", section="luar", clip="0435",
        ranges=[(259.55, 260.50), (262.15, 265.60), (272.05, 272.85), (275.95, 277.20)],
        caption="Nyaman, nyaman. Kami rasa di Semenanjung bila sebut sedap. Nang nyaman! Nyaman, memang sedap.",
        gfx=[(0.0, "tag", dict(text="NYAMAN = SEDAP (bahasa Sarawak)", dur=3.0)),
             ("Nang", "stamp", dict(text="NANG NYAMAN!", dur=1.8))],
        sfx=[("Nang", "pop_hard", 0.4)],
        zoom=[(0.0, 1.0), ("Nang", 1.14)],
    ),
    dict(
        id="kantin", kind="bite", section="luar", clip="0440", ranges=[(4.55, 7.95), (10.70, 11.80)],
        caption="Ini kat sekolah dulu jual ni. Macam ni lah, kat kantin sekolah. Lama tak jumpa ni.",
        gfx=[("kantin", "sticker", dict(emoji="🏫", dur=1.4))],
        sfx=[("kantin", "pop_long", 0.4)],
        zoom=[(0.0, 1.0), ("Macam", 1.14)],
    ),
    # ================================================================ FAMA MESSAGE (music)
    dict(
        id="fama", kind="broll", section="fama",
        shots=[("0435", 86.0, 1.6), ("0439", 34.8, 1.6), ("0430", 54.0, 1.6)],
        gfx=[(0.1, "flow", dict(steps=["PETANI", "PASAR TANI FAMA", "PENGGUNA"], dur=4.7))],
        sfx=[(0.0, "whoosh_cine", 0.3), (0.1, "riser", 0.25), (1.0, "impact_whoosh", 0.3)],
    ),
    dict(
        id="daun", kind="bite", section="fama", clip="0438", ranges=[(18.50, 20.95), (28.20, 31.60)],
        caption="Oh, tinggal satu lah. Oh, sikit tiga ringgit. Ini daun halus. Boleh bungkus lah?",
        gfx=[("tiga", "stamp", dict(text="RM3", dur=1.5))],
        sfx=[("tiga", "coins", 0.45)],
        zoom=[(0.0, 1.0), ("Ini", 1.1)],
    ),
    dict(
        id="nangka", kind="bite", section="fama", clip="0439", ranges=[(0.00, 3.10), (44.40, 47.75)],
        caption="Apa itu? Nangka. Oh, nangka. Nangka muda. Pakai kilo. Pakai kilo, lima ringgit.",
        gfx=[("lima", "stamp", dict(text="RM5 SEKILO", dur=1.6))],
        sfx=[("lima", "coins", 0.45)],
        zoom=[(0.0, 1.0), ("Pakai", 1.1)],
    ),
    dict(
        id="nona", kind="bite", section="fama", clip="0444", ranges=[(0.00, 3.05), (7.20, 10.35)],
        caption="Buah nona, isinya macam ni? Oh, durian Belanda. Spesies durian.",
        gfx=[("durian", "tag", dict(text="BUAH NONA • DURIAN BELANDA", dur=2.8))],
        sfx=[("durian", "pop_bubble", 0.45)],
        zoom=[(0.0, 1.0), ("durian", 1.12)],
    ),
    # ================================================================ CLOSE (music)
    dict(
        id="tutup", kind="broll", section="tutup",
        shots=[("0443", 0.8, 2.0, 0.7), ("0444", 16.0, 1.8), ("0443", 3.2, 2.4, 0.7)],
        gfx=[(0.0, "headline", dict(kicker="KPKM • FAMA", text="PERTANIAN TERAS EKONOMI RAKYAT", dur=2.2, hi=["PERTANIAN"])),
             (2.2, "logocard", dict(dur=4.0))],
        sfx=[(0.0, "whoosh_cine", 0.3), (2.2, "impact_logo", 0.45), (2.6, "positive", 0.3)],
    ),
]
