"""Thumbnail / cover: 9:16 (TikTok, Reels cover) and 4:5 (Facebook / Instagram feed) from 0489 @ 53.5 s."""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import build  # noqa  (grade chain + paths)
ROOT, OUT = build.ROOT, build.OUT
shot = dict(clip="0489", idx=999, dur=1, speed=1.0)
grade = ",".join(build.grade_chain(shot))
G = "&H0064C83C&"
ass = f"""[Script Info]
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: T,Montserrat ExtraBold,96,&H00FFFFFF,&H00FFFFFF,&H32000000,&H96000000,0,0,0,0,100,100,1,0,1,3,7,8,60,60,0,1
Style: K,Montserrat Bold,40,&H00FFFFFF,&H00FFFFFF,&H32000000,&H96000000,0,0,0,0,100,100,5,0,1,2,4,8,60,60,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,0:00:05.00,K,,0,0,0,,{{\\an8\\pos(540,360)\\c{G}}}MONSUN TIMUR LAUT 2026/2027
Dialogue: 0,0:00:00.00,0:00:05.00,T,,0,0,0,,{{\\an8\\pos(540,420)}}DI SEBALIK\\NSEBUAH KIT,\\N{{\\c{G}}}ADA SEBUAH\\NHARAPAN.
"""
p = f"{build.WORK}/thumb.ass"; open(p, "w").write(ass)
base = f"{build.WORK}/thumb_base.png"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "53.5", "-i", f"{build.RAW}/0489.MP4", "-frames:v", "1",
                "-vf", f"scale=1080:1920,{grade},drawbox=x=0:y=0:w=1080:h=900:color=black@0.0:t=fill", base], check=True)
# darken the top third softly so the title reads
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base, "-vf",
                f"geq=r='r(X,Y)*(0.55+0.45*min(1,Y/1150))':g='g(X,Y)*(0.55+0.45*min(1,Y/1150))':b='b(X,Y)*(0.55+0.45*min(1,Y/1150))',ass={p}:fontsdir={ROOT}/fonts",
                f"{OUT}/thumbnail_9x16.jpg"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{OUT}/thumbnail_9x16.jpg", "-vf", "crop=1080:1350:0:300", "-q:v", "2", f"{OUT}/thumbnail_4x5.jpg"], check=True)
print("wrote thumbnail_9x16.jpg, thumbnail_4x5.jpg")
