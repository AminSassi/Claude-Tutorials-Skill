"""Part 1 screen clips (Local AI tutorial). Audited: r3 = 2026-12-05 01-18-39.mp4 (60 fps OBS, 1920x1080).
Cuts avoid: OBS, Claude Code windows, bookmarks bar (Chrome chrome cropped at y<124), the Windows quick-settings
flyout (Stremio card), Settings pages with name/e-mail/photo, the Ethernet details page (IP/MAC).
Each clip: (name, source, raw_start, raw_dur, crop, out_width, blur_patches, out_dur)
"""
import os, pathlib, shutil, subprocess, sys

FF = os.environ.get("FFMPEG", shutil.which("ffmpeg") or "ffmpeg")
SRC = pathlib.Path(r"C:\Users\USER\Videos")
R3 = SRC / "2026-12-05 01-18-39.mp4"
OUT = pathlib.Path(__file__).parent / "assets" / "rec"; OUT.mkdir(parents=True, exist_ok=True)
B = 99
VIEW = (0, 124, 1920, 872)          # Open WebUI viewport: below tabs + bookmarks bar, above user-name row (y 996+)
TRAY = (1640, 1034, 280, 46)        # taskbar tray: mic, ENG, network icon, volume, clock (no flyout: it ends at y~1020)

CLIPS = [
    # hook: question sent offline -> answer appears (enter ~531.2, answer 535.5)
    ("h1_answer", R3, 530.6, 7.0, VIEW, 1600, [(940, 284, 280, 60, 0, 0.75)], 4.80),
    # hook: network icon flips from cable to "no internet" globe at ~500.5
    ("h2_tray", R3, 498.6, 2.9, TRAY, 1120, [], 2.12),
    # the offline answer, static, for "it still writes, explains..."
    ("h3_answer", R3, 537.2, 4.1, VIEW, 1600, [], 4.06),
    # Open WebUI chat with a full poem answer (sidebar collapsed)
    ("o1_poem", R3, 198.0, 4.9, VIEW, 1600, [], 9.00),
]

def blur_chain(patches, last="base"):
    g = ""
    for k, (x, y, w, h, a, b) in enumerate(patches):
        g += (f";[{last}]split[s{k}a][s{k}b];[s{k}b]crop={w}:{h}:{x}:{y},"
              f"boxblur=luma_radius='min(24,min(w,h)/2-1)':luma_power=6:chroma_radius='min(10,min(cw,ch)/2-1)':chroma_power=6[bl{k}]"
              f";[s{k}a][bl{k}]overlay={x}:{y}:enable='between(t,{a},{b})'[o{k}]"); last = f"o{k}"
    return g, last

only = set(sys.argv[1:])
for name, src, ss, dur, (cx, cy, cw, ch), ow, patches, od in CLIPS:
    if only and name not in only: continue
    od = od or dur; sp = dur / od
    g = f"[0:v]crop={cw}:{ch}:{cx}:{cy},setsar=1,setpts=PTS/{sp:.4f},fps=25[base]"
    bg, last = blur_chain(patches); g += bg
    oh = round(ch * ow / cw / 2) * 2
    g += f";[{last}]scale={ow}:{oh}:flags=lanczos" + (f",tpad=stop_mode=clone:stop_duration={od - dur:.2f}" if od > dur else "") + "[out]"
    subprocess.run([FF, "-hide_banner", "-v", "error", "-y", "-ss", f"{ss}", "-t", f"{dur}", "-i", str(src), "-filter_complex", g,
                    "-map", "[out]", "-t", f"{od}", "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p",
                    str(OUT / f"{name}.mp4")], check=True)
    print(name, f"{ow}x{oh}", f"{od}s")
