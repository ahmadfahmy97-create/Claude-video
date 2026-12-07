"""[v1, with voice-over – kept for reference] Edit decision list – Pasar Tani Pekan Lawas (Jelajah Semarak Tani Menteri KPKM di Sarawak).

The edit is a sequence of audio "beats", laid end to end with a small gap:
  bite : natural sound from the footage (picture in sync with it)
  vo   : one voice-over line from lawas/vo_lines.json (picture = the listed b-roll shots)

shots  : [(clip, src_in_seconds[, speed])]  – b-roll under a VO line, cut evenly and snapped to the music beat.
         speed < 1 plays the 48 fps source as smooth slow motion.
gfx    : [(anchor, type, props)] – anchor is seconds from the beat start, or a word of the line
         (first match, case-insensitive) so graphics land exactly on what is said.
sfx    : [(anchor, sound, volume)]
zoom   : [(anchor, scale)] – punch-in on the main face (faces.py finds the origin).
section: storyboard section the beat belongs to (flash + push at every new section).
"""

SEQ = [
    # ================================================================ 1a. HOOK (0:00) – the selfie joke
    dict(
        id="hook", kind="bite", section="hook", clip="0426", ranges=[(13.72, 14.80), (16.85, 20.10)],
        caption="Boleh bergambar kah? Kalau selfie, dua ringgit!",
        gfx=[
            ("selfie", "sticker", dict(emoji="😂", dur=1.6)),
            ("ringgit", "stamp", dict(text="RM2 SEKALI SELFIE!", dur=1.2, size=84)),
        ],
        sfx=[(0.0, "pop_whoosh", 0.35), ("bergambar", "shutter", 0.55), ("selfie", "shutter", 0.5),
             ("ringgit", "coins", 0.5)],
        zoom=[(0.0, 1.0), ("Kalau", 1.12)],
    ),
    # ================================================================ 1b. PEMBUKAAN – morning atmosphere
    dict(
        id="L1", kind="vo", section="buka",
        shots=[("0429", 42.4, 0.7), ("0428", 58.3, 0.7), ("0425", 9.0, 0.7), ("0428", 80.0, 0.7)],
        gfx=[
            (0.0, "headline", dict(kicker="MENTERI KPKM DI SARAWAK", text="JELAJAH SEMARAK TANI", dur=2.6, hi=["SEMARAK"])),
            ("sapaan", "location", dict(title="Pasar Tani Pekan Lawas", sub="Lawas, Sarawak", dur=3.0)),
        ],
        sfx=[(0.0, "impact_logo", 0.45), (0.05, "whoosh_cine", 0.3), ("sapaan", "pop_long", 0.4)],
    ),
    # ================================================================ 2. KETIBAAN & SAMBUTAN
    dict(
        id="welcome", kind="bite", section="tiba", clip="0435", ranges=[(7.68, 10.25)],
        caption="Selamat datang ke Lawas! Pasar Tani Lawas.",
        gfx=[(0.0, "tag", dict(text="2 DIS 2026 • 7:30 PAGI", dur=2.4))],
        sfx=[(0.0, "whoosh_fast", 0.22), (0.0, "applause_small", 0.18)],
        zoom=[(0.0, 1.0), ("Pasar", 1.1)],
    ),
    dict(
        id="L2", kind="vo", section="tiba",
        shots=[("0434", 19.0), ("0431", 0.8), ("0433", 1.8), ("0424", 21.6)],
        gfx=[
            ("YB", "lowerthird", dict(name="YB MENTERI KPKM", role="Menteri Pertanian dan Keterjaminan Makanan", dur=3.2)),
            ("Pengerusi", "lowerthird", dict(name="PENGERUSI FAMA", role="Lembaga Pemasaran Pertanian Persekutuan", dur=3.0, accent="red")),
            ("turun", "stamp", dict(text="TURUN PADANG!", dur=1.5)),
        ],
        sfx=[("YB", "swoosh_accent", 0.3), ("Pengerusi", "swoosh_accent", 0.3), ("turun", "pop_hard", 0.4)],
    ),
    # ================================================================ 3. TERAS LAWATAN / WALKABOUT
    dict(
        id="L3a", kind="vo", section="jalan",
        shots=[("0425", 10.3), ("0427", 22.8), ("0430", 2.8), ("0435", 120.8), ("0439", 21.8)],
        gfx=[(0.0, "chips", dict(title="HASIL BUMI SARAWAK", items=[["🥬", "Sayur", "sayur-sayuran"], ["🐟", "Ikan", "ikan"],
                                                                   ["🍌", "Buah", "buah-buahan"], ["🫙", "Produk Desa", "produk"]], dur=5.6))],
        sfx=[(0.0, "whoosh_air", 0.25), ("sayur-sayuran", "pop_bubble", 0.5), ("ikan", "pop_bubble", 0.5),
             ("buah-buahan", "pop_bubble", 0.5), ("produk", "pop_bubble", 0.5), ("disapa", "click_select", 0.35)],
    ),
    dict(
        id="kantin", kind="bite", section="jalan", clip="0440", ranges=[(4.55, 7.95)],
        caption="Ini kat sekolah dulu jual ni. Macam ni lah, kat kantin sekolah.",
        gfx=[("kantin", "sticker", dict(emoji="🏫", dur=1.4))],
        sfx=[("kantin", "pop_long", 0.4)],
        zoom=[(0.0, 1.0), ("Macam", 1.14)],
    ),
    dict(
        id="L3b", kind="vo", section="jalan",
        shots=[("0430", 45.0), ("0438", 48.3)],
        gfx=[(0.0, "tag", dict(text="MENYANTUNI PENIAGA", dur=2.6))],
        sfx=[(0.0, "swoosh_accent", 0.25)],
    ),
    dict(
        id="nyaman", kind="bite", section="jalan", clip="0435", ranges=[(272.30, 273.25), (276.30, 277.45)],
        caption="Nang nyaman! Memang sedap.",
        gfx=[("Nang", "stamp", dict(text="NYAMAN!", dur=1.6))],
        sfx=[("Nang", "pop_hard", 0.4)],
        zoom=[(0.0, 1.06), ("Memang", 1.16)],
    ),
    dict(
        id="L3c", kind="vo", section="jalan",
        shots=[("0428", 59.6), ("0442", 2.2), ("0439", 48.4, 0.7), ("0441", 21.2)],
        gfx=[("petani", "checklist", dict(title="WIRA MAKANAN NEGARA", items=[["Petani", "petani"], ["Nelayan", "nelayan"],
                                                                                ["Usahawan", "usahawan"]], dur=3.4))],
        sfx=[("petani", "click_ui", 0.55), ("nelayan", "click_ui", 0.55), ("usahawan", "click_ui", 0.55)],
    ),
    # ================================================================ 4. IMPAK & SOKONGAN FAMA
    dict(
        id="L4a", kind="vo", section="impak",
        shots=[("0435", 86.0), ("0444", 0.9), ("0435", 155.8), ("0439", 34.8), ("0430", 54.0)],
        gfx=[
            ("Melalui", "flow", dict(steps=["PETANI", "PASAR TANI FAMA", "PENGGUNA"], dur=4.2)),
            ("harga", "checklist", dict(title="UNTUNG BERSAMA", items=[["Harga adil untuk peniaga", "adil"],
                                                                       ["Berpatutan untuk rakyat", "berpatutan"]], dur=3.8)),
        ],
        sfx=[(0.0, "whoosh_cine", 0.3), ("Melalui", "riser", 0.25), ("terus", "impact_whoosh", 0.3),
             ("adil", "correct", 0.35), ("berpatutan", "correct", 0.35)],
    ),
    dict(
        id="L4b", kind="vo", section="impak",
        shots=[("0437", 15.6), ("0438", 60.0), ("0440", 12.4)],
        gfx=[("komitmen", "headline", dict(kicker="KOMITMEN FAMA", text="MEMPERKASA USAHAWAN TANI", dur=3.6, hi=["USAHAWAN", "TANI"]))],
        sfx=[("komitmen", "impact_big", 0.3)],
    ),
    # ================================================================ 5. PENUTUP
    dict(
        id="L5", kind="vo", section="tutup",
        shots=[("0443", 0.8, 0.7), ("0444", 16.0), ("0434", 7.0), ("0443", 3.2, 0.7)],
        gfx=[
            (0.0, "headline", dict(kicker="KPKM • FAMA", text="PERTANIAN TERAS EKONOMI RAKYAT", dur=3.4, hi=["PERTANIAN"])),
            ("keterjaminan", "logocard", dict(dur=6.5)),
        ],
        sfx=[(0.0, "whoosh_cine", 0.3), ("keterjaminan", "impact_logo", 0.45), ("MADANI", "positive", 0.3)],
        tail=2.4,  # hold the end card after the last word
    ),
]
