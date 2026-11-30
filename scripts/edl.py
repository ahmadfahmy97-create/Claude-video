"""Edit decision list – Himpunan Semarak Tani Nelayan Bintulu bersama YB Menteri KPKM (30 Nov 2026).

Every piece plays the speaker's audio from `clip` over the source `ranges` (seconds).
Pauses inside a range are tightened automatically by build.py (tighten = pause kept, None = untouched).

caption : corrected on-screen text (aligned to Whisper word timings by build.py).
broll   : list of (source_time_in_audio_clip, video_clip_or_None, video_in_seconds).
          From that moment the picture switches to the b-roll clip (None = back to the
          speaker in sync). Anchored to the audio clock so they survive pause trimming.
gfx     : list of (source_time, graphic_type, props) – motion graphics.
sfx     : list of (source_time, sound_name, volume).
zoom    : list of (source_time, scale) – punch-ins on the speaker (hides jump cuts).
"""

PIECES = [
    # ---------------------------------------------------------------- HOOK (0451 press scrum)
    dict(
        id="hook", clip="0451", ranges=[(42.62, 48.95)], tighten=0.10,
        caption="Saya berkeyakinan majoriti mereka masih berada dalam keadaan B40.",
        gfx=[
            (42.62, "headline", dict(kicker="MENTERI TURUN PADANG", text="150 NELAYAN BINTULU, MAJORITI MASIH B40?",
                                     hi=["150", "B40?"], dur=3.4)),
            (48.05, "bigstat", dict(bottom="MAJORITI MASIH", value="B40", top="NELAYAN BINTULU", dur=1.6)),
        ],
        sfx=[(42.62, "impact_intro", 0.32), (48.05, "trailer_impact", 0.42), (48.1, "shutter_hard", 0.35)],
        zoom=[(42.62, 1.0), (45.9, 1.1), (48.05, 1.22)],
    ),
    # ---------------------------------------------------------------- ESTABLISH (arrival b-roll)
    dict(
        id="intro", clip="0451", ranges=[(26.90, 33.95)], tighten=0.12,
        caption="Dan di sini yang hadir pada hari ini lebih kurang 150 orang nelayan.",
        broll=[(26.90, "0422", 1.4), (28.95, "0458", 12.6), (31.10, "0433", 9.0)],
        gfx=[
            (27.00, "location", dict(title="Himpunan Semarak Tani Nelayan", sub="Kg. Sebuan Besar Jepak, Bintulu", dur=3.9)),
            (31.40, "bigstat", dict(bottom="LEBIH KURANG", value="150", top="NELAYAN HADIR", dur=2.6)),
        ],
        sfx=[(26.90, "whoosh_cinematic_fast", 0.22), (26.95, "fair_ambience", 0.12), (27.0, "pop_long", 0.4),
             (31.40, "impact_logo", 0.38)],
    ),
    # ---------------------------------------------------------------- HEART: the minister's own story
    dict(
        id="kisah", clip="0435", ranges=[(59.30, 70.40), (75.70, 79.45), (89.90, 101.65)], tighten=0.12,
        caption="Saya bila saya masuk tadi, saya tengok rumah-rumah lama. Ada tiang, saya ingatlah rumah saya dulu "
                "macam tu lah. Sebab dulu bila banjir, kita duduk di atas tu lah. Kita pun dulu bukan asal orang kaya. "
                "Kalau sebulan dua bulan sebelum musim padi itu, kita bersama makan bubur kerana beras tak cukup.",
        broll=[(62.10, "0434", 1.6), (66.80, None, 0), (93.25, "0428", 3.6), (97.50, None, 0)],
        gfx=[
            (59.35, "tag", dict(text="KISAH HIDUP YB MENTERI", dur=2.7)),
            (66.90, "nameplate", dict(title="YB Datuk Seri Hj. Mohamad Sabu", sub="Menteri Pertanian & Keterjaminan Makanan", dur=3.5)),
            (89.95, "quote", dict(text="“Kita pun dulu bukan asal orang kaya.”", dur=3.3)),
        ],
        sfx=[(59.30, "whoosh_hit", 0.16), (66.90, "click_select", 0.35), (97.50, "bass_rumble", 0.22)],
        zoom=[(59.30, 1.0), (66.80, 1.08), (75.70, 1.14), (89.90, 1.04), (97.50, 1.2)],
    ),
    # ---------------------------------------------------------------- VOICES OF THE FISHERMEN
    dict(
        id="aduan1", clip="0447", ranges=[(3.30, 13.40)], tighten=0.12,
        caption="Minta Menteri tambahkan kuota subsidi untuk nelayan Bintulu.",
        gfx=[
            (3.30, "tag", dict(text="SUARA NELAYAN BINTULU", dur=2.2)),
            (9.00, "issue", dict(num="1", title="KUOTA SUBSIDI DIESEL", sub="Minta ditambah untuk nelayan Bintulu", dur=3.4)),
        ],
        sfx=[(3.30, "whoosh_cinematic_fast", 0.2), (9.00, "pop_hard", 0.4)],
        zoom=[(3.30, 1.0), (9.0, 1.1)],
    ),
    dict(
        id="aduan2", clip="0448", ranges=[(15.45, 19.85)], tighten=None,
        caption="Apabila air cetek, kita tak boleh masuk. Kita tunggu sampai air pasang.",
        gfx=[(15.55, "issue", dict(num="2", title="KUALA CETEK", sub="Bot terpaksa tunggu air pasang", dur=4.2))],
        sfx=[(15.55, "pop_hard", 0.4)],
        zoom=[(15.45, 1.06), (18.25, 1.16)],
    ),
    dict(  # Abang Kerdee on the ground with the fishermen
        id="padang", clip="0454", ranges=[(40.45, 43.45), (46.95, 48.55), (68.40, 70.95)], tighten=None,
        caption="Dah lama ada isu ni? Dah lama ada isu. Kena tunggu air pasang. Dah lama dah. Berpuluh tahun dah, kan?",
        gfx=[
            (40.50, "tag", dict(text="TURUN PADANG BERSAMA NELAYAN", dur=2.6)),
            (69.90, "stamp", dict(text="BERPULUH TAHUN!", dur=1.5)),
        ],
        sfx=[(69.90, "pop_hard", 0.4)],
        zoom=[(40.45, 1.0), (46.95, 1.1), (68.40, 1.04), (69.90, 1.16)],
    ),
    dict(
        id="aduan3", clip="0441", ranges=[(41.20, 47.15)], tighten=0.12,
        caption="Kita tidak menolak pembangunan. Kita amat mengalu-alukan pembangunan. Tetapi haruslah pembangunan itu seimbang.",
        gfx=[(44.85, "issue", dict(num="3", title="PEMBANGUNAN SEIMBANG", sub="Nelayan tak tolak pembangunan", dur=3.0))],
        sfx=[(44.85, "pop_hard", 0.4)],
        zoom=[(41.20, 1.04), (44.85, 1.14)],
    ),
    # ---------------------------------------------------------------- THE MINISTER RESPONDS
    dict(
        id="serius", clip="0449", ranges=[(107.40, 110.12)], tighten=None,
        caption="Ini adalah aduan yang serius lah.",
        gfx=[
            (107.42, "tag", dict(text="RESPON YB MENTERI", dur=1.9)),
            (109.20, "stamp", dict(text="ADUAN SERIUS", dur=1.2)),
        ],
        sfx=[(107.40, "whoosh_hit", 0.16), (109.20, "impact_logo", 0.42)],
        zoom=[(107.40, 1.08), (109.20, 1.24)],
    ),
    dict(
        id="kerjasama", clip="0452", ranges=[(23.70, 28.70)], tighten=0.12,
        caption="Dan mesti ada kerjasama erat antara kerajaan federal dengan kerajaan negeri.",
        gfx=[(24.60, "duo", dict(left="KERAJAAN PERSEKUTUAN", right="KERAJAAN NEGERI", emoji="\U0001F91D", dur=4.0))],
        sfx=[(23.70, "reporters_flash", 0.14), (24.60, "correct", 0.3)],
        zoom=[(23.70, 1.0), (26.6, 1.1)],
    ),
    dict(  # the minister's own tilapia ponds – makes the aquaculture offer concrete
        id="tilapia", clip="0449", ranges=[(144.40, 146.45), (150.68, 152.95), (155.42, 158.25)], tighten=0.12,
        caption="Di rumah saya, kurami dengan tilapia. Saya harvest, dah kali yang ke-6. 1,200 ekor dalam satu kolam.",
        gfx=[
            (144.45, "tag", dict(text="\U0001F41F KOLAM DI RUMAH YB MENTERI", dur=2.2)),
            (155.50, "bigstat", dict(bottom="SATU KOLAM", value="1,200", top="EKOR TILAPIA", dur=2.6)),
        ],
        sfx=[(155.50, "coin_win", 0.3), (155.55, "pop_hard", 0.35)],
        zoom=[(144.40, 1.04), (155.42, 1.16)],
    ),
    dict(
        id="bioflok", clip="0449", ranges=[(193.90, 195.70), (196.60, 203.50)], tighten=0.12,
        caption="Siapa yang ada tanah, atau dia boleh dapat tanah, maka kita boleh bimbing untuk membuat ternakan bioflok.",
        drop_words=["mereka", "orang", "ni"],
        gfx=[(199.40, "headline", dict(kicker="PELUANG NELAYAN DARAT", text="TERNAKAN IKAN BIOFLOK", hi=["BIOFLOK"], dur=4.0))],
        sfx=[(199.40, "positive", 0.3)],
        zoom=[(193.90, 1.04), (199.40, 1.14)],
    ),
    # ---------------------------------------------------------------- LIGHT MOMENT + MONTAGE
    dict(
        id="nasilemak", clip="0430", ranges=[(1.15, 2.10), (4.75, 9.65)], tighten=0.12,
        caption="Bukan roti tadi? Ikan masin? Ikan masin. Nasi lemak Sarawak, mesti ada ikan masin.",
        broll=[(1.15, "0429", 5.0), (6.20, None, 0)],
        gfx=[
            (1.20, "tag", dict(text="SARAPAN BERSAMA NELAYAN", dur=2.6)),
            (8.90, "sticker", dict(emoji="\U0001F60B", dur=1.2)),
        ],
        sfx=[(1.15, "whoosh_cinematic_fast", 0.2), (8.90, "pop_bubble", 0.55)],
    ),
    dict(
        id="fama", clip="0459", ranges=[(8.05, 10.25)], tighten=None,
        caption="Usahawan FAMA, usahawan FAMA. Pasar Tani.",
        gfx=[],
        sfx=[],
        zoom=[(8.05, 1.06)],
    ),
    dict(  # music-led montage, location sound low
        id="montage", clip="0460", ranges=[(0.30, 6.70)], tighten=None, voice_gain=0.3,
        caption="",
        broll=[(0.30, "0450", 2.4), (2.30, "0453", 18.2), (4.30, None, 0)],
        gfx=[],
        sfx=[(0.30, "shutter_hard", 0.4), (2.30, "shutter_hard", 0.4), (4.30, "applause_medium", 0.14)],
    ),
    # ---------------------------------------------------------------- CLOSER
    dict(
        id="outro", clip="0451", ranges=[(64.45, 75.25)], tighten=0.12,
        caption="Apa yang mereka memohon, tidaklah luar biasa. Mohon perkara yang amat perlu kepada nelayan.",
        gfx=[(72.30, "endcard", dict(line1="Himpunan Semarak Tani Nelayan Bintulu", line2="Suara nelayan didengar",
                                     cta="Kongsi video ni!", dur=3.4))],
        sfx=[(72.30, "positive", 0.28)],
        zoom=[(64.45, 1.0), (70.90, 1.12)],
    ),
]
