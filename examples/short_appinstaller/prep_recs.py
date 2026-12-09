"""Application Installer: clean cropped video clips, stills, and logo mark.
Excludes: OBS/desktop, Antigravity script chat (8-11s, 196-237s), Telegram (12s), IDM popups (42-55s),
Downloads folder thumbnails (56-65s), browser tabs/bookmarks/avatar (y<145), Windows taskbar (y>1020),
Explorer Quick Access sidebar (x<334) & breadcrumb bar (y<145), and failed placeholder runs.
"""
import os, pathlib, shutil, subprocess
import numpy as np
from PIL import Image

FF = r"C:\Users\PC\tools\ffmpeg_dl\ffmpeg-9.1-essentials_build\bin\ffmpeg.exe"
SRC = pathlib.Path(r"C:\Users\PC\Videos\2026-12-07 17-00-18.mp4")
REPO_IMG = pathlib.Path(r"C:\Users\PC\Downloads\Application-Installer-2.3.5g\Application-Installer-2.3.5g\images")
ICON_SRC = pathlib.Path(r"C:\Users\PC\Downloads\Application_Installer\assets\icon.png")

HERE = pathlib.Path(__file__).parent
REC = HERE / "assets" / "rec"; REC.mkdir(parents=True, exist_ok=True)
STL = HERE / "assets" / "stills"; STL.mkdir(parents=True, exist_ok=True)
LOG = HERE / "assets" / "logos"; LOG.mkdir(parents=True, exist_ok=True)

# 1. Copy / trim official logo mark
im_logo = Image.open(ICON_SRC).convert("RGBA")
bbox = im_logo.getbbox()
if bbox:
    im_logo = im_logo.crop(bbox)
im_logo.save(LOG / "app_mark.png")
print("logo:", im_logo.size)

# Crop boxes (cx, cy, cw, ch) - all even dimensions, zero browser chrome, zero taskbar, zero personal paths
WEB_HERO = (180, 145, 1560, 680)
WEB_FULL = (180, 145, 1560, 854)
GH_REL   = (180, 145, 1560, 740)
GH_REPO  = (180, 145, 1560, 860)
EXP_CLEAN = (334, 146, 796, 740)   # strictly inside white file table (no Quick Access, no Users\PC path)
CE_WIN   = (269, 24, 1382, 964)    # exact Config Editor window
AI_WIN   = (307, 49, 1306, 914)    # exact Application Installer window

# Measure exact horizontal bounds of intro.mp4 UI above y=732
tmp_intro = STL / "_intro_probe.png"
subprocess.run([FF, "-v", "error", "-y", "-ss", "46", "-i", str(REPO_IMG / "intro.mp4"), "-frames:v", "1", str(tmp_intro)], check=True)
arr = np.array(Image.open(tmp_intro).convert("RGB"))
tmp_intro.unlink()
# UI sidebar starts around x=96, right edge around x=1184; verify where brightness changes from outer frame [22,22,30]
row = arr[300]
bg = row[10].astype(int)
xs = [x for x in range(1280) if np.abs(row[x].astype(int) - bg).max() > 6]
ix0 = (min(xs) // 2) * 2
ix1 = ((max(xs) + 1) // 2) * 2
INTRO_WIN = (ix0, 0, ix1 - ix0, 732)
print("INTRO_WIN:", INTRO_WIN)

STILLS = [
    ("site_hero", SRC, 15.4, WEB_HERO),
    ("gh_release", SRC, 22.0, GH_REL),
    ("gh_repo", SRC, 30.0, GH_REPO),
    ("explorer_kit", SRC, 405.2, EXP_CLEAN),
    ("ce_detect_vc", SRC, 322.0, CE_WIN),
    ("ce_settings", SRC, 156.5, CE_WIN),
    ("ce_check_ok", SRC, 335.0, CE_WIN),
    ("launcher_ready", SRC, 347.5, AI_WIN),
    ("intro_done", REPO_IMG / "intro.mp4", 57.5, INTRO_WIN),
]

for name, src_file, ts, (cx, cy, cw, ch) in STILLS:
    tmp = STL / f"_{name}.png"
    subprocess.run([FF, "-v", "error", "-y", "-ss", f"{ts}", "-i", str(src_file), "-frames:v", "1", str(tmp)], check=True)
    im = Image.open(tmp).convert("RGB").crop((cx, cy, cx + cw, cy + ch))
    tmp.unlink()
    im.save(STL / f"{name}.png")
    print("still:", name, im.size)

# Also copy official crisp high-res README screenshots (1200x800, zero personal data)
for dst_name, src_name in [
    ("ce_detect_7z.png", "editor-detect.png"),
    ("ce_presets.png", "editor-presets.png"),
    ("ce_tasks.png", "editor-preview.png"),
    ("launcher_full.png", "launcher-preview.png"),
]:
    im = Image.open(REPO_IMG / src_name).convert("RGB")
    im.save(STL / dst_name)
    print("official still:", dst_name, im.size)

CLIPS = [
    # (name, src_file, ss, dur, crop, out_width, out_dur)
    ("c1_site", SRC, 14.6, 2.8, WEB_FULL, 1560, 4.9),
    ("c2_detect_vc", SRC, 319.6, 2.55, CE_WIN, 1382, 7.2),
    ("c3_check", SRC, 331.4, 4.8, CE_WIN, 1382, 5.7),
    ("c4_launch", SRC, 346.45, 1.80, AI_WIN, 1306, 5.1),
    ("c5_install_green", REPO_IMG / "intro.mp4", 41.0, 17.5, INTRO_WIN, INTRO_WIN[2], 3.55),
]

for name, src_file, ss, dur, (cx, cy, cw, ch), ow, od in CLIPS:
    sp = dur / od if od < dur else 1.0
    oh = round(ch * ow / cw / 2) * 2
    pad = f",tpad=stop_mode=clone:stop_duration={od - dur:.2f}" if od > dur else ""
    vf = f"[0:v]crop={cw}:{ch}:{cx}:{cy},setsar=1,setpts=PTS/{sp:.4f},fps=25,scale={ow}:{oh}:flags=lanczos{pad}[out]"
    subprocess.run([
        FF, "-hide_banner", "-v", "error", "-y",
        "-ss", f"{ss}", "-t", f"{dur}", "-i", str(src_file),
        "-filter_complex", vf, "-map", "[out]", "-t", f"{od}",
        "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p",
        str(REC / f"{name}.mp4")
    ], check=True)
    print("clip:", name, f"{ow}x{oh}", f"{od}s")
