# Cut clean, privacy-safe segments from the raw OBS recordings -> assets/rec/*.mp4 (25 fps, no audio).
# Each: (name, source, raw start, duration, crop (x,y,w,h), out width, [blur patches (x,y,w,h, t0, t1) in CROP coords, clip-relative seconds])
import subprocess, pathlib, sys
FF = r"C:\Users\PC\tools\ffmpeg_dl\ffmpeg-9.1-essentials_build\bin\ffmpeg.exe"
SRC = pathlib.Path(r"C:\Users\PC\Downloads\Proton\Screen_Recordings")
OUT = pathlib.Path(__file__).parent / "assets" / "rec"; OUT.mkdir(parents=True, exist_ok=True)
MAIL, VPN = SRC / "01_ProtonMail_EasySwitch.mp4", SRC / "02_ProtonVPN_Connect.mp4"
PAGE = (0, 152, 1693, 866)          # Proton web page viewport: no tabs/bookmarks/taskbar, account e-mail (x>=1696) cut off
COMP = (1044, 222, 800, 796)        # the composer window only (inbox rows behind it show the Gmail address)
APP = (334, 99, 1252, 813)          # Proton VPN Windows app window
BIG = 99
CLIPS = [
    ("m1_settings", MAIL, 140.60, 3.5, PAGE, 1600, [(330, 70, 1363, 796, 0, .9)]),          # addresses table blurred until the page switches
    ("m2_google",   MAIL, 151.90, 2.5, PAGE, 1600, []),
    ("m3_consent",  MAIL, 175.00, 3.0, PAGE, 1600, [(676, 448, 270, 52, 0, BIG)]),          # Gmail address on Google's consent screen
    ("m4_import",   MAIL, 189.45, 2.9, PAGE, 1600, [(498, 726, 230, 56, 0, BIG)]),  # imports row (modal closed at 189.4)
    ("c1_lock",     MAIL, 240.68, 3.4, COMP, 800, [(90, 70, 250, 44, 0, BIG)]),            # From: address
    ("c2_password", MAIL, 249.00, 1.9, COMP, 800, [(90, 70, 250, 44, 0, BIG)]),
    ("c3_expire",   MAIL, 271.34, 2.9, COMP, 800, [(90, 70, 250, 44, 0, BIG)]),
    ("v1_connect",  VPN,  20.90,  1.7, APP, 1252, [(375, 660, 880, 150, 0, BIG)]),          # real IP / country / ISP while unprotected
    ("v2_protected", VPN, 58.00,  2.3, APP, 1252, []),
    ("v3_killswitch", VPN, 62.00, 1.9, APP, 1252, []),
]
only = set(sys.argv[1:])
for name, src, ss, dur, (cx, cy, cw, ch), ow, patches in CLIPS:
    if only and name not in only: continue
    g = f"[0:v]fps=25,crop={cw}:{ch}:{cx}:{cy},setsar=1[base]"; last = "base"
    for k, (x, y, w, h, a, b) in enumerate(patches):
        g += f";[{last}]split[s{k}a][s{k}b];[s{k}b]crop={w}:{h}:{x}:{y},boxblur=luma_radius='min(24,min(w,h)/2-1)':luma_power=6:chroma_radius='min(10,min(cw,ch)/2-1)':chroma_power=6[bl{k}];[s{k}a][bl{k}]overlay={x}:{y}:enable='between(t,{a},{b})'[o{k}]"; last = f"o{k}"
    oh = round(ch * ow / cw / 2) * 2
    g += f";[{last}]scale={ow}:{oh}:flags=lanczos[out]"
    subprocess.run([FF, "-hide_banner", "-v", "error", "-y", "-ss", f"{ss}", "-t", f"{dur}", "-i", str(src), "-filter_complex", g, "-map", "[out]", "-an",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p", str(OUT / f"{name}.mp4")], check=True)
    print(name, f"{ow}x{oh}", dur)
