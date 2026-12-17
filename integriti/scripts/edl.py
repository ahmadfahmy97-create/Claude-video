"""Edit decision list – Hari Integriti FAMA 2026 highlight (9:16, ~1:45).

Timeline is built section by section.

A(clip, in, out, text)  dialogue / natural-sound piece, placed one after another inside the section
                        (`gap` seconds before it). text=None -> no caption (e.g. applause).
                        *word* in text = keyword, highlighted yellow.
V(clip, src, at, ...)   picture. src=None -> lip-sync to the dialogue (clip must be the speaker clip).
                        `at` = anchor where the shot starts; it runs until the next shot.
                        z = crop zoom, cx/cy = crop centre (None = follow face), sp = speed
                        (0.626 = real slow motion from the 48 fps DJI clips), nat = gain of the
                        clip's own sound, ramp = [(timeline_seconds, speed), ...] speed ramp.
Anchors: number = seconds from section start; ('a', k, off) = start of piece k + off;
         ('ae', k, off) = end of piece k + off; ('b', n) = n beats from section start;
         ('end', off) = section end + off.

The KP's speech: best audio = 0532 (DJI near the PA), best picture = DSC_7098 (4K close-up),
synced at DSC = 0532 - 38.1055 s (audio cross-correlation).
"""


def A(clip, i, o, text=None, gap=0.12, gain=None):
    return dict(clip=clip, i=i, o=o, text=text, gap=gap, gain=gain)


def V(clip, src=None, at=0.0, z=1.0, cx=None, cy=None, sp=1.0, nat=0.0, ramp=None, grade=None):
    return dict(clip=clip, src=src, at=at, z=z, cx=cx, cy=cy, sp=sp, nat=nat, ramp=ramp, grade=grade)


SLOW = 0.626  # 48 fps DJI clips played at 30 fps = real slow motion, no frame interpolation

MUSIC = "739"  # Mixkit "Hip Hop 03" – 93.97 BPM (bar 2.554 s, downbeats at 0.34 + n*2.554)
MUSIC_DROP = 20.77     # bass + drums come in
MUSIC_REDROP = 76.96   # back in after the break (61.6–74.4)
MUSIC_LAST = 102.50    # last full bar before the outro hit / tail (ends ~107.6)

# closing logo sting (Pejabat Pengerusi FAMA), appended after the end card
CLOSING = 5.0

SECTIONS = [
    # ------------------------------------------------------------------ 00:00 HOOK
    dict(
        id="hook", lead=0.15, tail=0.35, music=8.4, duck=0.10, open=0.22,
        audio=[
            A("0532", 339.14, 341.86, "Kita nampak ada sesuatu di dalam *hidungnya*..."),
            A("0532", 343.98, 345.24, "Kita *berani* tak *tegur?*", gap=0.18),
            A("0532", 345.64, 346.70, "*Berani* kerana *benar*.", gap=0.10),
        ],
        video=[
            V("DSC", at=0, z=1.05),
            V("DSC", at=("a", 0, 1.55), z=1.25),
            V("0548", 50.6, at=("a", 1, -0.05), sp=SLOW),
            V("DSC", at=("a", 1, 0.62), z=1.22),
            V("DSC", at=("a", 2, 0), z=1.0),
        ],
        sfx=[(0.0, "impact_big", 0.55), (("a", 1, 0), "pop_hard", 0.25), (("end", -0.35), "whoosh_cine", 0.35)],
        zoom=[(0.0, 1.0), (("a", 0, 1.55), 1.06), (("a", 2, 0), 1.0)],
        gfx=[(0.1, "kicker", dict(text="HARI INTEGRITI FAMA 2026", dur=2.6))],
    ),
    # ------------------------------------------------------------------ 00:05 SET THE VIBE (beat cuts)
    dict(
        id="vibe", dur_beats=16, music=MUSIC_DROP, duck=0.5, open=0.5, snap=True,
        audio=[],
        video=[
            V("0528", 0.4, at=("b", 0), nat=0.10),
            V("0525", 0.6, at=("b", 2), nat=0.10),
            V("0525", 36.2, at=("b", 4), nat=0.10),
            V("0526", 3.2, at=("b", 6), sp=SLOW),
            V("0529", 6.6, at=("b", 8)),
            V("0530", 0.8, at=("b", 10), sp=SLOW),
            V("0527", 9.6, at=("b", 12), sp=SLOW),
            V("0531", 7.6, at=("b", 14)),
        ],
        sfx=[(0.0, "impact_logo", 0.45), (("b", 8), "whoosh_air", 0.18), (("b", 15.4), "swoosh_accent", 0.25)],
        zoom=[(("b", 0), 1.0), (("b", 4), 1.04), (("b", 8), 1.0), (("b", 12), 1.05), (("b", 14), 1.0)],
        gfx=[
            (("b", 2), "question", dict(lines=["KALAU TIADA SIAPA NAMPAK,", "KITA MASIH BUAT", "PERKARA YANG BETUL?"],
                                        hi=["BETUL?"], dur=6.3)),
        ],
    ),
    # ------------------------------------------------------------------ 00:15 THE REAL TALK
    dict(
        id="realtalk", lead=0.25, tail=0.3, duck=0.075, open=0.2,
        audio=[
            A("0532", 159.20, 162.56, "*Integriti* bukan sekadar bercakap tentang *rasuah*"),
            A("0532", 162.56, 165.98, "dan rasuah itu bukan hak milik *SPRM* saja yang mengawalnya.", gap=0.0),
            A("0532", 166.86, 169.26, "Rasuah dan integriti adalah *tugas kita semua*.", gap=0.12),
            A("0532", 260.86, 266.26, "Semalam pun ada satu surat, *40 minit* nak perbetulkan surat tu...", gap=0.35),
            A("0532", 273.54, 274.90, "Saya *tidak akan sign*."),
            A("0532", 275.44, 277.32, "Itu sebab background *lawyer* lah.", gap=0.15),
            A("0532", 315.26, 318.14, "Saya tidak mahu lagi *copy-paste* punya tandatangan.", gap=0.3),
            A("0532", 318.14, 319.36, "It's no, it's *big no*.", gap=0.0),
        ],
        video=[
            V("DSC", at=0, z=1.0),
            V("0548", 4.6, at=("a", 1, 0.35)),
            V("0530", 0.6, at=("a", 1, 1.9), sp=SLOW, z=1.3, cy=0.62),
            V("DSC", at=("a", 2, 0), z=1.3),
            V("DSC", at=("a", 3, -0.15), z=1.0),
            V("DSC", at=("a", 4, 0), z=1.35),
            V("DSC", at=("a", 5, 0), z=1.12),
            V("DSC", at=("a", 6, 0), z=1.0),
            V("DSC", at=("a", 7, 0), z=1.42),
        ],
        sfx=[(("a", 3, 1.0), "pop_long", 0.2), (("a", 4, 0.1), "click_select", 0.25), (("a", 7, 0.55), "impact_whoosh", 0.3)],
        zoom=[(0, 1.0), (("a", 2, 1.2), 1.06), (("a", 3, -0.15), 1.0), (("a", 5, 0), 1.0), (("a", 7, 0), 1.0), (("a", 7, 0.55), 1.08)],
        gfx=[
            (("a", 3, 1.35), "sticker", dict(text="40 MINIT", sub="untuk 1 surat", dur=2.6, rot=-4)),
            (("a", 5, 0.1), "sticker", dict(text="BACKGROUND LAWYER", sub="", dur=1.9, rot=3, color="white")),
            (("a", 7, 0.5), "stamp", dict(text="BIG NO", dur=1.5)),
        ],
    ),
    # ------------------------------------------------------------------ 00:38 HUMAN MOMENTS
    dict(
        id="human", lead=0.15, tail=0.15, duck=0.12, open=0.42,
        audio=[
            A("0532", 136.66, 139.20, "Alhamdulillah. Berikan *tepukan* kepada *SPRM*."),
            A("0532", 139.20, 140.66, None, gap=0.0, gain=1.0),           # real applause
            A("0525", 3.30, 4.75, "1, 2, *3!*", gap=3.4),
            A("0537", 19.50, 20.62, "Dua-dua *kidal*.", gap=2.45),
        ],
        video=[
            V("DSC", at=0, z=1.12),
            V("0530", 6.9, at=("a", 1, -0.15), sp=SLOW),
            V("0547", 2.2, at=("ae", 1, 0.05), nat=0.25),
            V("0547", 8.2, at=("ae", 1, 1.35), nat=0.25),
            V("0525", 1.85, at=("a", 2, -1.45), z=1.55, cy=0.47),
            V("0537", 17.35, at=("a", 3, -2.15), z=1.45, cy=0.55),
            V("0548", 50.2, at=("ae", 3, 0.2), sp=SLOW),
        ],
        dur_after=1.3,
        sfx=[(("a", 1, 0), "applause_small", 0.22), (("ae", 2, -0.05), "shutter", 0.55), (("ae", 3, 0.1), "pop_bubble", 0.25)],
        zoom=[(0, 1.0), (("a", 2, -1.45), 1.0), (("a", 2, 0.6), 1.05), (("a", 3, -2.15), 1.0), (("a", 3, -0.5), 1.08)],
        gfx=[(("ae", 2, -0.05), "flash", dict(dur=0.35))],
    ),
    # ------------------------------------------------------------------ 00:53 EPIC – ikrar + gimik + MoU
    dict(
        id="epic", lead=0.35, tail=0.0, duck=0.26, open=0.55, music_anchor=(("a", 1, 0), MUSIC_REDROP),
        audio=[
            A("0536", 0.0, 3.95, "Dengan suci hati, sesungguhnya *berikrar*..."),
            A("0536", 37.45, 39.70, "Saya akan *membenci*", gap=0.45),
            A("0536", 41.40, 43.90, "dan *menolak* perlakuan *rasuah*", gap=0.1),
            A("0536", 45.75, 48.00, "dan salah guna kuasa.", gap=0.1),
        ],
        video=[
            V("0536", 1.0, at=0),
            V("0536", 9.6, at=("a", 0, 1.9), sp=SLOW),
            V("0536", 21.6, at=("a", 1, 0), sp=SLOW),
            V("0536", 29.8, at=("a", 2, 0), sp=SLOW),
            V("0536", 45.6, at=("a", 2, 1.35)),
            V("0536", 79.5, at=("a", 3, 0), sp=SLOW, z=1.4, cy=0.56),
            V("0534", 10.6, at=("ae", 3, 0.15), ramp=[(0.55, 1.8), (9, SLOW)], grade="lift", z=1.45, cx=0.42, cy=0.56),
            V("0537", 50.2, at=("ae", 3, 2.0), z=1.3, cy=0.48),
            V("0537", 100.4, at=("ae", 3, 3.25), sp=SLOW),
            V("0547", 69.0, at=("ae", 3, 4.5), ramp=[(0.4, 2.0), (9, 1.0)]),
            V("0537", 93.6, at=("ae", 3, 5.75), sp=SLOW),
        ],
        dur_after=7.0,
        sfx=[(("a", 0, 0.5), "riser", 0.32), (("a", 1, 0), "impact_big", 0.5), (("ae", 3, 0.15), "whoosh_fast", 0.3),
             (("ae", 3, 4.5), "whoosh_air", 0.2)],
        zoom=[(0, 1.0), (("a", 1, 0), 1.08), (("a", 2, 0), 1.0), (("a", 2, 1.35), 1.05), (("a", 3, 0), 1.0),
              (("ae", 3, 0.15), 1.0), (("ae", 3, 2.0), 1.05), (("ae", 3, 3.25), 1.0)],
        gfx=[(("ae", 3, 0.3), "kicker", dict(text="GIMIK PERASMIAN", dur=1.6)),
             (("ae", 3, 2.1), "kicker", dict(text="FAMA × SPRM", dur=3.6))],
    ),
    # ------------------------------------------------------------------ 01:12 MEANINGFUL MESSAGE
    dict(
        id="message", lead=0.3, tail=0.25, duck=0.06, open=0.16, music=60.0,
        audio=[
            A("0532", 204.06, 211.52, "Bagi saya, *ukuran sebenar integriti* adalah apabila seorang itu mempunyai *peluang* untuk melakukan *kesalahan*."),
            A("0532", 222.90, 227.70, "Tapi tetap memilih untuk melakukan *perkara betul*. Itu *integriti*.", gap=0.3),
            A("0532", 227.70, 232.10, "Peluang ada di depan kita. Kiri atau kanan adalah *pilihan kita*.", gap=0.25),
            A("0532", 722.14, 726.40, "Jadikan integriti sebagai *identiti*, amanah sebagai *budaya*.", gap=0.35),
        ],
        video=[
            V("DSC", at=0, z=1.0),
            V("0535", 4.2, at=("a", 0, 3.6), sp=SLOW),
            V("DSC", at=("a", 0, 5.4), z=1.22),
            V("DSC", at=("a", 1, 0), z=1.0),
            V("DSC", at=("a", 1, 3.3), z=1.38),
            V("0549", 36.3, at=("a", 2, 0.2), sp=SLOW),
            V("0548", 45.0, at=("a", 2, 2.3), sp=SLOW),
            V("0526", 20.5, at=("a", 3, -0.2), sp=SLOW),
            V("0527", 2.6, at=("a", 3, 2.1), sp=SLOW),
        ],
        sfx=[(("a", 1, 3.3), "impact_logo", 0.18)],
        zoom=[(0, 1.0), (("a", 0, 5.4), 1.0), (("a", 1, 0), 1.0), (("a", 1, 3.3), 1.0)],
        gfx=[],
    ),
    # ------------------------------------------------------------------ 01:37 MEMORABLE ENDING
    dict(
        id="ending", lead=0.35, tail=0.0, duck=0.16, open=0.6, music_anchor=(("ae", 0, 0.45), MUSIC_LAST),
        audio=[
            A("0532", 688.14, 697.22, "Integriti bukan tentang siapa yang sedang *melihat kita*, tetapi tentang *siapa diri kita* apabila *tiada siapa yang melihat*."),
        ],
        video=[
            V("0528", 9.0, at=0, sp=SLOW),
            V("0536", 22.6, at=("a", 0, 1.7), sp=SLOW),
            V("0537", 101.2, at=("a", 0, 3.2), sp=SLOW),
            V("0547", 8.4, at=("a", 0, 4.6), sp=SLOW),
            V("0527", 23.4, at=("a", 0, 6.2), sp=SLOW),
            V("0528", 0.2, at=("ae", 0, 0.4), sp=SLOW, grade="endcard"),
        ],
        dur_after=5.6,
        sfx=[(("ae", 0, 0.35), "impact_logo", 0.4)],
        zoom=[(0, 1.0), (("a", 0, 1.7), 1.0), (("a", 0, 6.2), 1.0), (("a", 0, 7.4), 1.06), (("ae", 0, 0.4), 1.0)],
        gfx=[(("ae", 0, 0.45), "endcard", dict(dur=5.6))],
    ),
]
