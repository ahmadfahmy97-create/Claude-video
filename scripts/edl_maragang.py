"""Edit decision list – Maragang GreenValley Dairy, Lawas (Jelajah Semarak Tani KPKM, 2 Dis 2026).

Clips are DJI sequence numbers (0454-0477); build.py resolves them to /home/user/raw/DJI_*_<n>_D.MP4.
Same format as scripts/edl.py (see its docstring). Times are seconds in the source clip.

Story: HOOK (halal cheese, first in the world) -> tease (from buffalo milk?!) -> where we are ->
Pengerusi to camera (buffalo -> milk -> cheese, biggest in Malaysia) -> meet "Wan" the bull ->
welcome montage -> why buffalo milk -> cheese tasting -> "Cheese Sarawak!" -> end card.
"""

PIECES = [
    # ---------------------------------------------------------------- HOOK (0-3 s)
    dict(
        id="hook", clip="0467", ranges=[(40.45, 43.28)], tighten=None, voice_gain=1.1,
        caption="Halal ni, yang pertama di Malaysia dan di dunia!",
        broll=[(40.45, "0472", 6.2), (41.75, "0472", 16.6)],
        gfx=[(40.45, "headline", dict(kicker="DARI LAWAS, SARAWAK", text="KEJU SUSU KERBAU", dur=2.8))],
        sfx=[(40.45, "impact_whoosh", 0.45), (41.75, "whoosh_fast", 0.2)],
    ),
    # ---------------------------------------------------------------- TEASE (no speech)
    dict(
        id="tease", clip="0456", ranges=[(84.2, 85.9)], tighten=None, voice_gain=0.35,
        caption="",
        gfx=[(84.2, "question", dict(text="DARI SUSU KERBAU?", dur=1.7))],
        sfx=[(84.2, "pop_whoosh", 0.5)],
        zoom=[(84.2, 1.0), (84.25, 1.12)],
    ),
    # ---------------------------------------------------------------- WHERE (no speech)
    dict(
        id="where", clip="0455", ranges=[(0.4, 3.2)], tighten=None, voice_gain=0.4,
        caption="",
        gfx=[
            (0.4, "clock", dict(time="09:24", label="PAGI • 2 DIS", dur=2.8)),
            (0.6, "location", dict(title="Maragang GreenValley Dairy", sub="Lawas, Sarawak", dur=2.6)),
        ],
        sfx=[(0.4, "whoosh_cine", 0.3), (0.6, "pop_long", 0.4)],
    ),
    # ---------------------------------------------------------------- PENGERUSI TO CAMERA
    dict(
        id="chair", clip="0457", ranges=[(45.88, 47.62), (50.55, 60.88)], tighten=0.12,
        caption="Kerbau-kerbau ni, untuk menghasilkan susu, yang kemudiannya dalam perancangan Kerajaan Negeri Sarawak, tahun depan kita akan menghasilkan cheese antara yang terbesar di Malaysia.",
        broll=[(53.30, "0456", 84.0), (56.05, None, 0)],
        gfx=[
            (45.95, "tag", dict(text="LADANG KERBAU TENUSU", dur=2.6)),
            (51.30, "flow", dict(steps=[["🐃", "KERBAU"], ["🥛", "SUSU"], ["🧀", "KEJU"]], at=[0, 0.45, 0.9], dur=2.1)),
            (56.10, "tag", dict(text="TAHUN DEPAN • 2027", dur=1.9)),
            (59.38, "bigstat", dict(bottom="PENGELUAR KEJU", value="TERBESAR", top="DI MALAYSIA", dur=2.2)),
        ],
        sfx=[(45.95, "whoosh_fast", 0.2), (51.30, "pop_bubble", 0.5), (51.75, "pop_bubble", 0.5), (52.20, "pop_hard", 0.45),
             (53.30, "swoosh_accent", 0.25), (56.10, "click_select", 0.5), (59.38, "impact_logo", 0.45)],
        zoom=[(45.88, 1.0), (50.55, 1.12), (56.05, 1.0), (59.38, 1.2)],
    ),
    # ---------------------------------------------------------------- MEET "WAN"
    dict(
        id="wan", clip="0460",
        ranges=[(1.90, 3.32), (5.30, 6.45), (14.48, 17.40), (24.40, 27.55)],
        tighten=None, voice_gain=1.15,
        # on "warna merah" cut to the Pengerusi (red jacket) petting Wan
        broll=[(15.30, "0460", 20.5), (24.40, None, 0)],
        caption="Ha, kerbau ni nama ni Wan. Dia baik, dia jinak. Kerbau ni, dia attract yang warna merah. Dia tak pernah diikat. Hari ni kita ikat. Dia suka dibebas.",
        gfx=[
            (1.95, "tag", dict(text="KENALI 'WAN' 🐃", dur=2.4)),
            (16.10, "stamp", dict(text="WARNA MERAH! 😂", dur=1.3)),
        ],
        sfx=[(1.90, "whoosh_fast", 0.2), (16.10, "pop_hard", 0.4)],
        zoom=[(1.90, 1.0), (5.30, 1.1), (14.48, 1.0), (15.85, 1.18), (24.40, 1.06)],
    ),
    # ---------------------------------------------------------------- WELCOME MONTAGE (music)
    dict(
        id="welcome", clip="0462", ranges=[(3.4, 5.4)], tighten=None, voice_gain=0.45,
        caption="",
        broll=[(4.6, "0464", 26.0)],
        gfx=[(3.4, "tag", dict(text="SAMBUTAN MERIAH 🎉", dur=1.2)),
             (4.6, "tag", dict(text="BERSAMA YB MENTERI KPKM", dur=0.8))],
        sfx=[(3.4, "whoosh_air", 0.25), (4.6, "swoosh_accent", 0.25)],
    ),
    dict(
        id="photo", clip="0476", ranges=[(20.0, 21.6)], tighten=None, voice_gain=0.4,
        caption="",
        sfx=[(20.0, "whoosh_fast", 0.18), (20.6, "shutter", 0.6)],
        gfx=[(20.6, "flash", dict(dur=0.3))],
    ),
    # ---------------------------------------------------------------- WHY BUFFALO MILK
    dict(
        id="susu", clip="0468", ranges=[(0.15, 4.85)], tighten=None, voice_gain=1.1,
        caption="Susu kerbau ini memang pekat, terjamin sihat, mempunyai kalsium yang tinggi.",
        broll=[(0.15, "0457", 23.0), (2.05, "0456", 87.0)],
        gfx=[(0.6, "checklist", dict(title="SUSU KERBAU", items=[["Pekat", 1.37], ["Sihat", 2.9], ["Kalsium tinggi", 4.2]], dur=4.2))],
        sfx=[(0.15, "whoosh_fast", 0.18), (1.37, "click_ui", 0.6), (2.9, "click_ui", 0.6), (4.2, "click_ui", 0.6)],
    ),
    # ---------------------------------------------------------------- CHEESE TASTING
    dict(
        id="aging", clip="0473", ranges=[(6.00, 8.62), (18.45, 21.50)], tighten=None, voice_gain=1.2,
        caption="Ini adalah aging cheese dengan bawang putih. Kita tahan berapa lama? Kita tahan lama. 12 bulan.",
        broll=[(6.0, "0472", 3.4), (18.45, None, 0), (20.95, "0472", 8.2)],
        gfx=[
            (6.2, "cheese", dict(kicker="KEJU PERAM", text="AGING CHEESE", dur=2.3)),
            (20.95, "bigstat", dict(bottom="TAHAN SEHINGGA", value="12 BULAN", top="", dur=1.6)),
        ],
        sfx=[(6.0, "whoosh_fast", 0.2), (6.2, "pop_long", 0.45), (20.95, "impact_big", 0.3)],
        zoom=[(18.45, 1.0), (19.7, 1.1)],
    ),
    dict(  # quick label montage on the beat, no speech
        id="labels", clip="0472", ranges=[(12.7, 13.9), (17.3, 18.5), (21.1, 22.3), (25.0, 26.2)], tighten=None, voice_gain=0.35,
        caption="",
        gfx=[
            (12.75, "cheese", dict(kicker="KEJU SEGAR", text="MOZZARELLA", dur=1.15)),
            (17.35, "cheese", dict(kicker="KEJU SEGAR", text="BURRATA", dur=1.15)),
            (21.15, "cheese", dict(kicker="KEJU SEGAR", text="RICOTTA", dur=1.15)),
            (25.05, "cheese", dict(kicker="KEJU SEGAR", text="COTTAGE", dur=1.15)),
        ],
        sfx=[(12.75, "pop_hard", 0.4), (17.35, "pop_hard", 0.4), (21.15, "pop_hard", 0.4), (25.05, "pop_hard", 0.4)],
        zoom=[(12.7, 1.08), (17.3, 1.0), (21.1, 1.08), (25.0, 1.0)],
    ),
    dict(
        id="sarawak", clip="0474", ranges=[(21.88, 23.40), (25.55, 26.80)], tighten=None, voice_gain=1.25,
        caption="Ini cheese apa? Cheese Sarawak!",
        gfx=[(25.62, "stamp", dict(text="CHEESE SARAWAK! 🧀", dur=1.9, confetti=True))],
        sfx=[(21.88, "whoosh_fast", 0.18), (25.62, "impact_big", 0.35), (25.70, "applause_small", 0.35), (25.70, "achievement", 0.3)],
        zoom=[(21.88, 1.0), (25.55, 1.15)],
    ),
    # ---------------------------------------------------------------- OUTRO
    dict(
        id="outro", clip="0475", ranges=[(1.5, 5.3)], tighten=None, voice_gain=0.4,
        caption="",
        gfx=[(1.7, "endcard", dict(line1="Maragang GreenValley Dairy • Lawas", line2="Dari ladang kerbau ke keju halal Sarawak", cta="Sokong produk tempatan!", dur=3.6))],
        sfx=[(1.7, "positive", 0.3)],
    ),
]
