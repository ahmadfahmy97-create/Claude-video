"""Edit decision list – Himpunan Semarak Tani Nelayan Bintulu bersama YB Menteri KPKM (30 Nov 2026).

Version 2 (client notes): event coverage only, focused on the FAMA Chairman (red shirt, white fedora).
Only YB Menteri's voice is heard; every other clip (fishermen's questions included) is silent b-roll.

Every piece plays the speaker's audio from `clip` over the source `ranges` (seconds).
Pauses inside a range are tightened automatically by build.py (tighten = pause kept, None = untouched).
Pieces with voice_gain=0 are music-only (picture from `broll`, nobody speaking).

caption : corrected on-screen text (aligned to Whisper word timings by build.py).
broll   : list of (source_time_in_audio_clip, video_clip_or_None, video_in_seconds).
          From that moment the picture switches to the b-roll clip (None = back to the
          speaker in sync). B-roll pictures are always silent.
gfx     : list of (source_time, graphic_type, props) – motion graphics.
sfx     : list of (source_time, sound_name, volume).
zoom    : list of (source_time, scale) – punch-ins on the speaker (hides jump cuts).
"""

CHAIRMAN = dict(title="Abang Kerdee", sub="Pengerusi FAMA")
MINISTER = dict(title="YB Datuk Seri Hj. Mohamad Sabu", sub="Menteri Pertanian & Keterjaminan Makanan")

PIECES = [
    # ---------------------------------------------------------------- HOOK: the crowd
    dict(
        id="hook", clip="0451", ranges=[(28.10, 33.95)], tighten=0.10,
        caption="Di sini yang hadir pada hari ini lebih kurang 150 orang nelayan.",
        broll=[(28.10, "0459", 20.6), (30.10, "0458", 2.6), (31.90, "0457", 0.6)],
        gfx=[
            (28.12, "headline", dict(kicker="BINTULU, SARAWAK", text="150 NELAYAN SAMBUT MENTERI & PENGERUSI FAMA",
                                     hi=["150", "FAMA"], dur=3.6)),
            (32.05, "bigstat", dict(bottom="LEBIH KURANG", value="150", top="NELAYAN HADIR", dur=1.9)),
        ],
        sfx=[(28.10, "impact_intro", 0.3), (28.12, "fair_ambience", 0.16), (32.05, "trailer_impact", 0.4),
             (32.10, "shutter_hard", 0.3)],
    ),
    # ---------------------------------------------------------------- ARRIVAL (music only)
    dict(
        id="montage_tiba", clip="0422", ranges=[(1.00, 7.00)], tighten=None, voice_gain=0.0,
        caption="",
        broll=[(1.00, "0422", 1.0), (3.30, "0423", 34.0), (5.20, "0432", 3.2)],
        gfx=[
            (1.10, "tag", dict(text="KETIBAAN PENGERUSI FAMA", dur=2.2)),
            (5.25, "location", dict(title="Himpunan Semarak Tani Nelayan", sub="Kg. Sebuan Besar Jepak, Bintulu", dur=1.75)),
        ],
        sfx=[(1.00, "whoosh_cinematic_fast", 0.2), (5.25, "pop_long", 0.35)],
    ),
    # ---------------------------------------------------------------- OPENING GREETING
    dict(
        id="salam", clip="0435", ranges=[(0.00, 3.25)], tighten=None,
        caption="Assalamualaikum warahmatullahi wabarakatuh.",
        gfx=[(0.10, "nameplate", dict(MINISTER, dur=3.1))],
        sfx=[(0.10, "click_select", 0.3)],
        zoom=[(0.0, 1.0)],
    ),
    # ---------------------------------------------------------------- A RELAXED VISIT
    dict(
        id="santai", clip="0451", ranges=[(50.70, 62.24)], tighten=0.12,
        caption="Hari ini bukan program rasmi, hanya program lawatan biasa. Dipanggil apa? Santai. Santai. Santai saja.",
        broll=[(50.70, "0426", 7.0), (55.20, "0429", 3.0), (57.60, "0430", 2.0), (59.40, "0445", 4.2)],
        gfx=[
            (50.75, "nameplate", dict(CHAIRMAN, dur=3.4)),
            (55.25, "tag", dict(text="SARAPAN SANTAI BERSAMA NELAYAN", dur=3.0)),
            (61.20, "sticker", dict(emoji="\U0001F60A", dur=1.1)),
        ],
        sfx=[(55.20, "whoosh_hit", 0.14), (61.20, "pop_bubble", 0.5)],
    ),
    # ---------------------------------------------------------------- THE MINISTER'S STORY
    dict(
        id="kisah", clip="0435", ranges=[(59.30, 70.40), (75.70, 79.45), (89.90, 101.65)], tighten=0.12,
        caption="Saya bila saya masuk tadi, saya tengok rumah-rumah lama. Ada tiang, saya ingatlah rumah saya dulu "
                "macam tu lah. Sebab dulu bila banjir, kita duduk di atas tu lah. Kita pun dulu bukan asal orang kaya. "
                "Kalau sebulan dua bulan sebelum musim padi itu, kita bersama makan bubur kerana beras tak cukup.",
        broll=[(62.10, "0434", 1.6), (66.80, None, 0), (75.70, "0436", 6.0), (89.90, None, 0),
               (93.25, "0428", 3.6), (97.50, None, 0)],
        gfx=[
            (59.35, "tag", dict(text="KISAH HIDUP YB MENTERI", dur=2.7)),
            (89.95, "quote", dict(text="“Kita pun dulu bukan asal orang kaya.”", dur=3.3)),
        ],
        sfx=[(59.30, "whoosh_hit", 0.14), (97.50, "bass_rumble", 0.2)],
        zoom=[(59.30, 1.0), (66.80, 1.08), (89.90, 1.04), (97.50, 1.2)],
    ),
    # ---------------------------------------------------------------- DIALOGUE SESSION (fishermen silent)
    dict(
        id="dialog", clip="0451", ranges=[(64.45, 75.25)], tighten=0.12,
        caption="Apa yang mereka memohon, tidaklah luar biasa. Mohon perkara yang amat perlu kepada nelayan.",
        broll=[(64.45, "0449", 1.0), (67.40, "0447", 20.0), (70.20, "0441", 30.0), (72.60, "0442", 2.0)],
        gfx=[(64.50, "tag", dict(text="SESI DIALOG BERSAMA NELAYAN", dur=2.8))],
        sfx=[(64.45, "whoosh_cinematic_fast", 0.18)],
    ),
    dict(
        id="bantu", clip="0452", ranges=[(14.80, 21.95)], tighten=0.12,
        caption="Untuk meringankan bebanan B40 yang kita cuba bantu.",
        broll=[(14.80, "0454", 32.0), (18.20, "0455", 19.0)],
        gfx=[(14.85, "tag", dict(text="PENGERUSI FAMA TURUN PADANG", dur=2.8))],
        sfx=[],
    ),
    # ---------------------------------------------------------------- AQUACULTURE (head table, chairman beside the minister)
    dict(
        id="tilapia", clip="0449", ranges=[(144.40, 146.45), (150.68, 152.95), (155.42, 158.25)], tighten=0.12,
        caption="Di rumah saya, kurami dengan tilapia. Saya harvest, dah kali yang ke-6. 1,200 ekor dalam satu kolam.",
        gfx=[
            (144.45, "tag", dict(text="\U0001F41F KOLAM DI RUMAH YB MENTERI", dur=2.2)),
            (155.50, "bigstat", dict(bottom="SATU KOLAM", value="1,200", top="EKOR TILAPIA", dur=2.6)),
        ],
        sfx=[(155.50, "coin_win", 0.28), (155.55, "pop_hard", 0.32)],
        zoom=[(144.40, 1.04), (155.42, 1.16)],
    ),
    dict(
        id="bioflok", clip="0449", ranges=[(193.90, 195.70), (196.60, 203.50)], tighten=0.12,
        caption="Siapa yang ada tanah, atau dia boleh dapat tanah, maka kita boleh bimbing untuk membuat ternakan bioflok.",
        gfx=[(199.40, "headline", dict(kicker="PELUANG NELAYAN DARAT", text="TERNAKAN IKAN BIOFLOK", hi=["BIOFLOK"], dur=4.0))],
        sfx=[(199.40, "positive", 0.28)],
        zoom=[(193.90, 1.04), (199.40, 1.14)],
    ),
    # ---------------------------------------------------------------- MONTAGE (music only)
    dict(
        id="montage_akhir", clip="0450", ranges=[(14.00, 24.40)], tighten=None, voice_gain=0.0,
        caption="",
        broll=[(14.00, "0450", 14.0), (16.40, "0450", 36.6), (18.40, "0456", 17.0), (20.40, "0453", 18.2),
               (22.40, "0460", 1.6)],
        gfx=[(14.10, "tag", dict(text="PENYERAHAN CENDERAHATI", dur=2.2))],
        sfx=[(14.00, "whoosh_cinematic_fast", 0.18), (16.40, "shutter_hard", 0.35), (20.40, "shutter_hard", 0.35),
             (22.40, "applause_medium", 0.14)],
    ),
    # ---------------------------------------------------------------- CLOSER (press scrum, chairman beside the minister)
    dict(
        id="outro", clip="0452", ranges=[(0.00, 6.25)], tighten=0.12,
        caption="Dapat membantu dan sedikit menaikkan taraf nelayan di Bintulu ini.",
        gfx=[(3.00, "endcard", dict(line1="Himpunan Semarak Tani Nelayan Bintulu", line2="Bersama YB Menteri & Pengerusi FAMA",
                                    cta="Kongsi video ni!", dur=3.3))],
        sfx=[(0.00, "reporters_flash", 0.12), (3.00, "positive", 0.26)],
        zoom=[(0.00, 1.0), (2.6, 1.1)],
    ),
]
