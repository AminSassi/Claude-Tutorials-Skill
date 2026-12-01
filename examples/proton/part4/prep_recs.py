# Part 4 recording segments -> assets/rec (25 fps, no audio). Viewport crop below the browser chrome (no tabs/bookmarks/taskbar).
# (name, source, raw start, raw duration, out duration (pad by holding last frame / speed-up), still?)
import subprocess, pathlib
FF = r"C:\Users\PC\tools\ffmpeg_dl\ffmpeg-9.1-essentials_build\bin\ffmpeg.exe"
SRC = pathlib.Path(r"C:\Users\PC\Downloads\Proton\Screen_Recordings")
OUT = pathlib.Path(__file__).parent / "assets" / "rec"; OUT.mkdir(parents=True, exist_ok=True)
PL, LU = SRC / "05_ProtonUnlimited_Plans.mp4", SRC / "06_ProtonLumo_AI.mp4"
CROP = "crop=1920:870:0:150,setsar=1"
CLIPS = [
    ("u1_cards", PL, 4.60, 2.80, 6.3),     # pricing cards (Free / Mail Plus / Unlimited), hold last frame for the zoom
    ("u2_table", PL, 15.40, 3.60, 3.6),    # comparison highlights (500 GB storage row)
    ("l1_prompt", LU, 4.30, 2.40, 2.4),    # prompt pasted + sent
    ("l2_stream", LU, 16.40, 5.20, 3.8),   # streamed 3-bullet answer, 1.37x
]
for name, src, ss, dur, od in CLIPS:
    sp = dur / od if od < dur else 1.0
    vf = f"{CROP},setpts=PTS/{sp:.4f},fps=25" + (f",tpad=stop_mode=clone:stop_duration={od - dur:.2f}" if od > dur else "")
    subprocess.run([FF, "-hide_banner", "-v", "error", "-y", "-ss", f"{ss}", "-t", f"{dur}", "-i", str(src), "-vf", vf, "-t", f"{od}", "-an",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p", str(OUT / f"{name}.mp4")], check=True)
    print(name, od)
# VPN section of the comparison table as a still (the page scrolls continuously there)
subprocess.run([FF, "-hide_banner", "-v", "error", "-y", "-ss", "45.0", "-i", str(PL), "-frames:v", "1", "-vf", CROP, str(OUT.parent / "stills" / "u3_vpn.png")]
               if (OUT.parent / "stills").mkdir(exist_ok=True) is None else [], check=True)
print("u3_vpn.png")
