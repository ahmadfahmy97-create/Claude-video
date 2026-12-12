"""EDIT DECISION LIST — "Di Sebalik Sebuah Kit, Ada Sebuah Harapan" (FAMA, Monsun Timur Laut 2026/2027)

SHOTS play back to back (timeline = running sum of `dur`, output seconds at 30 fps).
  clip/in : raw source file DJI_..._<clip>_D.MP4 and source IN (seconds); OUT = in + dur*speed
  speed   : 0.625 = 48p source conformed to 30p (clean slow motion); 1.0 = real time
  zoom/zoom_to, cx, cy : reframe / slow push-in (1.0 = full frame)
  nat     : natural sound of this shot, dB relative to the -26 dBFS bed (None = silent, voice carries it)
  exp, sat, wr, wb : per-shot grade trims
VOICES are dialogue placed on the timeline independently of picture (J-cuts / L-cuts).
SUBS / TEXT are in timeline seconds. *word* = FAMA-green keyword.
"""
NAME = "FAMA_Monsun2026_Kit_Harapan_9x16"
TAIL = 4.0          # closing sting (Pejabat Pengerusi FAMA) after the picture
END_FADE = 1.0      # dip to black before the sting
MUSIC_DB = -3.5     # score level (mastered -16 LUFS) before ducking
DUCK_DB = -13.0     # music under speech
NAT_DB = 0.0
VOICE_DB = 0.0
# music automation (timeline s, dB)
MUSIC_AUTO = [(0, 0), (57.5, 0), (58.5, -3), (71.5, -3), (72.5, 0), (200, 0)]

S = dict
SHOTS = [
    # ---------------- SCENE 1 · HOOK 0:00–0:04  (fast cuts, impact)
    S(clip="0501", **{"in": 0.30}, dur=0.90, nat=-2, zoom=1.08, zoom_to=1.0, note="macro: NADMA / Jalur Gemilang label on kit"),
    S(clip="0488", **{"in": 7.60}, dur=0.70, nat=-2, zoom=1.12, cy=0.75, note="hands over open kits"),
    S(clip="0495", **{"in": 1.00}, dur=0.70, nat=-2, note="crew loading kits into container"),
    S(clip="0498", **{"in": 37.00}, dur=0.70, nat=-2, note="crew pushing cartons into container"),
    S(clip="0501", **{"in": 9.00}, dur=1.00, speed=0.625, nat=-4, note="rows of stacked kits"),
    # ---------------- SCENE 2 · MISSION 0:04–0:12
    S(clip="0479", **{"in": 0.00}, dur=2.40, nat=-4, zoom=1.0, zoom_to=1.05, cy=0.3, note="event banner on the container truck"),
    S(clip="0480", **{"in": 3.40}, dur=1.60, nat=-4, note="official car arrives"),
    S(clip="0480", **{"in": 15.30}, dur=1.60, nat=-4, note="Pengerusi FAMA steps out"),
    S(clip="0481", **{"in": 0.20}, dur=2.40, nat=-2, note="handshakes in front of the banner"),
    # ---------------- SCENE 3 · PREPARATION 0:12–0:26
    S(clip="0487", **{"in": 0.40}, dur=2.00, nat=-4, note="walk into the kit-packing tent"),
    S(clip="0501", **{"in": 4.00}, dur=2.00, speed=0.625, nat=-6, zoom=1.0, zoom_to=1.04, note="stacks of kits, slow"),
    S(clip="0488", **{"in": 8.60}, dur=2.20, nat=-2, note="inspection: hands checking kit contents"),
    S(clip="0489", **{"in": 38.00}, dur=2.40, nat=-2, note="Pengerusi picks a Kari Ayam pack"),
    S(clip="0482", **{"in": 60.50}, dur=2.00, nat=-4, note="cans and kicap shown under the canopy"),
    S(clip="0489", **{"in": 44.50}, dur=3.40, nat=-2, note="holding the packs, smiling"),
    # ---------------- SCENE 4 · VOICE 0:26–0:44  (officer's briefing, J/L-cuts)
    S(clip="0485", **{"in": 44.75 - 0.30}, dur=3.60, nat=None, note="SYNC: officer briefing, VIPs listening"),
    S(clip="0484", **{"in": 1.00}, dur=2.40, nat=None, zoom=1.0, zoom_to=1.05, cy=0.35, note="Pengerusi listening"),
    S(clip="0489", **{"in": 50.50}, dur=2.60, nat=None, note="Pengerusi with kit products"),
    S(clip="0487", **{"in": 14.60}, dur=2.40, nat=None, note="rows of open kits"),
    S(clip="0485", **{"in": 44.75 + (37.00 - 26.30)}, dur=2.60, nat=None, note="SYNC: '...mengedarkan kit makanan ini'"),
    S(clip="0491", **{"in": 2.00}, dur=2.60, nat=None, zoom=1.0, zoom_to=1.05, note="warehouse, packs stacked high"),
    S(clip="0501", **{"in": 12.00}, dur=1.80, speed=0.625, nat=None, note="rows of kits (24,200)"),
    # ---------------- SCENE 5 · PEOPLE 0:44–0:58  (beat cuts)
    S(clip="0495", **{"in": 24.50}, dur=2.00, nat=0, note="crew stacking kits inside container"),
    S(clip="0498", **{"in": 0.50}, dur=1.50, nat=0, note="crew lifting carton panel"),
    S(clip="0492", **{"in": 14.50}, dur=2.00, nat=-2, note="Pengerusi hands-on: carrying a kit to the lorry"),
    S(clip="0498", **{"in": 24.00}, dur=1.50, nat=0, note="crewman on chair, stacking"),
    S(clip="0496", **{"in": 4.00}, dur=1.50, nat=-4, note="officers watching"),
    S(clip="0492", **{"in": 17.50}, dur=2.00, nat=-2, note="kits held up before the loaded lorry"),
    S(clip="0498", **{"in": 36.50}, dur=1.50, nat=0, note="two crewmen bracing the cartons"),
    S(clip="0486", **{"in": 0.00}, dur=2.00, nat=0, note="laughter during the briefing"),
    # ---------------- SCENE 6 · PRAYER 0:58–1:12  (quiet)
    S(clip="0482", **{"in": 150.50}, dur=2.00, nat=None, note="doa reader at the microphone"),
    S(clip="0483", **{"in": 4.50}, dur=3.20, nat=None, zoom=1.0, zoom_to=1.06, cy=0.35, note="VIPs, hands raised in prayer"),
    S(clip="0483", **{"in": 31.00}, dur=3.00, nat=None, zoom=1.04, zoom_to=1.0, note="officers praying"),
    S(clip="0483", **{"in": 16.50}, dur=2.80, nat=None, zoom=1.0, zoom_to=1.05, cy=0.4, note="Pengerusi in prayer"),
    S(clip="0483", **{"in": 41.80}, dur=3.00, nat=None, note="staff praying"),
    # ---------------- SCENE 7 · CLIMAX 1:12–1:30
    S(clip="0498", **{"in": 46.00}, dur=1.80, nat=0, note="final cartons pushed into place"),
    S(clip="0497", **{"in": 9.50}, dur=1.60, nat=-2, note="climbing up to the container doors"),
    S(clip="0497", **{"in": 63.70}, dur=2.20, nat=4, note="doors swung shut (sync clang)"),
    S(clip="0499", **{"in": 16.30}, dur=2.40, nat=0, note="container sealed – thumbs up"),
    S(clip="0500", **{"in": 15.70 - 0.15}, dur=2.55, nat=None, note="SYNC: 'Bismillahirrahmanirrahim' – flags ready"),
    S(clip="0496", **{"in": 13.30}, dur=1.75, nat=None, note="officials look on"),
    S(clip="0500", **{"in": 15.70 + (84.30 - 80.15)}, dur=6.00, nat=None, zoom=1.0, zoom_to=1.12, cx=0.45, cy=0.5, note="SYNC: countdown 3-2-1, flag-off, horn"),
    # ---------------- SCENE 8 · ENDING 1:30–1:42
    S(clip="0500", **{"in": 37.60}, dur=2.40, nat=2, note="the convoy rolls out"),
    S(clip="0500", **{"in": 56.80}, dur=2.00, nat=0, note="Pengerusi waves the trucks off"),
    S(clip="0500", **{"in": 64.00}, dur=2.40, nat=0, note="FAMA lorry leaves, staff lined up"),
    S(clip="0501", **{"in": 14.00}, dur=5.60, speed=0.625, nat=-8, zoom=1.0, zoom_to=1.06, note="slow tracking along the kits – closing line"),
]

# dialogue (source seconds) placed at timeline t
VOICES = [
    # officer's briefing (0485) — the meaningful explanation (J-cut in over sync picture)
    dict(clip="0485", **{"in": 44.75}, out=59.42, t=26.30, gain=0, duck=True),
    dict(clip="0485", **{"in": 68.92}, out=72.05, t=41.05, gain=0, duck=True),     # L-cut into the people montage
    # doa (0483)
    dict(clip="0483", **{"in": 30.30}, out=36.05, t=58.20, gain=-1, duck=True),
    dict(clip="0483", **{"in": 37.65}, out=44.75, t=64.25, gain=-1, duck=True, fo=0.35),
    # flag-off (0500): emcee + countdown, then the horn/cheer as natural sound
    dict(clip="0500", **{"in": 16.50}, out=26.00, t=80.95, gain=0, duck=True, fi=0.03),
    dict(clip="0500", **{"in": 26.00}, out=28.60, t=90.45, gain=-8, duck=False, fi=0.01, fo=0.6, raw_level=True),
]

# subtitles (timeline seconds)
o1 = 26.30 - 44.75   # 0485 A
o2 = 41.05 - 68.92   # 0485 B
o3 = 58.20 - 30.30   # 0483 A
o4 = 64.25 - 37.65   # 0483 B
o5 = 80.15 - 15.70   # 0500
SUBS = [
    (44.80 + o1, 47.65 + o1, "Alhamdulillah, terima kasih\\Nkepada pihak *NADMA*, Datuk,"),
    (47.95 + o1, 51.25 + o1, "atas kepercayaan yang tinggi\\Nkepada *FAMA* untuk meneruskan,"),
    (51.40 + o1, 54.20 + o1, "bagi tahun yang *ke-12*,"),
    (54.75 + o1, 59.40 + o1, "untuk FAMA membekalkan dan\\nmengedarkan *kit makanan* ini.".replace("\\n", "\\N")),
    (68.95 + o2, 72.05 + o2, "…sebanyak *24,200 kit makanan.*"),
    (30.45 + o3, 33.95 + o3, "Jadikanlah usaha ini sebagai\\N*amal kebajikan* yang ikhlas"),
    (34.15 + o3, 36.05 + o3, "demi membantu\\Nmereka yang memerlukan."),
    (37.75 + o4, 41.45 + o4, "Lindungilah negara kami daripada\\Nsegala musibah dan bencana,"),
    (41.70 + o4, 44.75 + o4, "kurniakanlah *keselamatan*\\Nkepada seluruh rakyat."),
    (16.55 + o5, 18.05 + o5, "Bismillahirrahmanirrahim."),
    (18.70 + o5, 22.00 + o5, "Marilah kita bersama-sama\\Nmembuat kiraan."),
    (22.70 + o5, 26.00 + o5, "Tiga… dua… *satu!*"),
]

# on-screen text: (t0, t1, kind, text, y)
TEXT = [
    (0.35, 3.95, "title", "Ini bukan sekadar\\N*bantuan makanan.*", 900),
    (4.45, 8.80, "kicker", "MAJLIS PELEPASAN KIT BANTUAN MAKANAN", 1110),
    (4.70, 8.80, "title", "Misi Bantuan\\N*Monsun Timur Laut*\\N2026/2027", 1300),
    (9.75, 12.00, "lower", "Abang Ahmad Kerdee Abang Masagus|Pengerusi FAMA", 1330),
    (12.40, 16.40, "title", "Setiap persediaan\\N*membawa makna.*", 400),
    (41.30, 44.10, "stat", "*24,200*", 430),
    (41.45, 44.10, "kicker", "KIT MAKANAN", 545),
    (44.60, 48.80, "title", "Ramai tangan.\\N*Satu misi.*", 1240),
    (65.40, 71.60, "title", "Semoga dipermudahkan\\N*setiap perjalanan.*", 400),
    (72.40, 76.60, "title", "Bersedia\\N*menghulurkan bantuan.*", 420),
    (96.40, 101.70, "title", "Di sebalik sebuah kit,\\N*ada sebuah harapan.*", 520),
]

# per-clip grade trims: the yellow canopy tints everything under it
CLIP_TRIM = {c: dict(wb=1.06, wr=0.975, sat=0.95) for c in ("0482", "0483", "0484", "0485", "0486")}

SFX = [
    (3.92, "whoosh_cine", -14),
    (102.45, "impact_logo", -12),
]
