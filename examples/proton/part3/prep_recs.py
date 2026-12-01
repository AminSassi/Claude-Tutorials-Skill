# Clean, privacy-safe segments from the raw OBS recordings -> assets/rec/*.mp4 (25 fps, no audio).
# (name, source, raw start, duration, crop (x,y,w,h), out width, [blur patches (x,y,w,h,t0,t1) in CROP coords, clip-relative s])
import subprocess, pathlib, sys
FF = r"C:\Users\PC\tools\ffmpeg_dl\ffmpeg-9.1-essentials_build\bin\ffmpeg.exe"
SRC = pathlib.Path(r"C:\Users\PC\Downloads\Proton\Screen_Recordings")
OUT = pathlib.Path(__file__).parent / "assets" / "rec"; OUT.mkdir(parents=True, exist_ok=True)
PASS, DRIVE = SRC / "03_ProtonPass_Aliases.mp4", SRC / "04_ProtonDrive_Docs_Share.mp4"
PV = (0, 202, 1920, 816)     # Pass web app below tabs/bookmarks/"install extension" bar
DV = (0, 150, 1920, 868)     # Drive / Docs viewport below tabs/bookmarks
B = 99
ACC_P = (14, 736, 340, 64, 0, B)                  # Pass sidebar: account e-mail
ACC_D = (1690, 6, 230, 56, 0, B)                  # Drive header: account name + e-mail
FOLD = (392, 196, 270, 92, 0, B)                  # Drive list: "google-drive-<username>" folder rows
CLIPS = [
    ("p1_import",   PASS, 3.80, 8.6, PV, 1600, [ACC_P]),
    ("p2_newalias", PASS, 24.30, 4.6, PV, 1600, [ACC_P, (1080, 150, 240, 36, 2.3, B), (1082, 236, 230, 36, 2.3, B)]),   # alias local part + forwards-to
    ("p3_alias",    PASS, 31.00, 6.6, PV, 1600, [ACC_P, (1080, 150, 240, 36, 0, B), (1082, 236, 230, 36, 0, B),       # form
                                                  (462, 198, 180, 34, 0, B), (1082, 176, 238, 36, 0, B), (1082, 278, 230, 38, 0, B)]),  # created item
    ("p4_monitor",  PASS, 54.00, 6.5, PV, 1600, [ACC_P]),
    ("d1_upload",   DRIVE, 17.45, 2.0, DV, 1600, [ACC_D, FOLD]),
    ("d2_uploaded", DRIVE, 25.10, 3.7, DV, 1600, [ACC_D, FOLD]),
    ("d3_share",    DRIVE, 44.80, 5.3, DV, 1600, [ACC_D, FOLD, (1330, 196, 260, 92, 0, B), (676, 350, 250, 66, 0, B), (626, 600, 520, 56, 0, B)]),  # rows behind dialog, owner name+email, public URL
    ("d4_settings", DRIVE, 69.30, 3.3, DV, 1600, [ACC_D, FOLD, (1330, 196, 260, 92, 0, B)]),
    ("d5_newdoc",   DRIVE, 87.40, 2.4, DV, 1600, [ACC_D, FOLD]),
    ("d6_docs",     DRIVE, 114.40, 3.4, DV, 1600, []),
]
only = set(sys.argv[1:])
for name, src, ss, dur, (cx, cy, cw, ch), ow, patches in CLIPS:
    if only and name not in only: continue
    g = f"[0:v]fps=25,crop={cw}:{ch}:{cx}:{cy},setsar=1[base]"; last = "base"
    for k, (x, y, w, h, a, b) in enumerate(patches):
        g += (f";[{last}]split[s{k}a][s{k}b];[s{k}b]crop={w}:{h}:{x}:{y},boxblur=luma_radius='min(24,min(w,h)/2-1)':luma_power=6:chroma_radius='min(10,min(cw,ch)/2-1)':chroma_power=6[bl{k}]"
              f";[s{k}a][bl{k}]overlay={x}:{y}:enable='between(t,{a},{b})'[o{k}]"); last = f"o{k}"
    oh = round(ch * ow / cw / 2) * 2
    g += f";[{last}]scale={ow}:{oh}:flags=lanczos[out]"
    subprocess.run([FF, "-hide_banner", "-v", "error", "-y", "-ss", f"{ss}", "-t", f"{dur}", "-i", str(src), "-filter_complex", g, "-map", "[out]", "-an",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p", str(OUT / f"{name}.mp4")], check=True)
    print(name, f"{ow}x{oh}", dur)
