"""Parts 2-4 screen clips (Local AI tutorial). Audited recordings (60 fps OBS, 1920x1080):
  r1 = 00-49-29 (ollama.com, installer, Apps window, start menu, terminal + coffee poem, pip install)
  r2 = 01-09-42 (pip end, crash traceback, helper-model download)
  r3 = 01-18-39 (Scheduler started, Open WebUI welcome/sign-up, voice input, offline question)
Cuts avoid: OBS, Claude Code windows, bookmarks bar (has a "Cracks" folder), omnibox history (auth URLs), Google sign-in,
IDM download popup, autofill with real name/e-mail (r3 >= 26.9 s), gpt-4o / gpt-5-nano entries, quick-settings flyout,
Settings pages. Username "USER" in terminal paths: commands are shown as clean animated terminals instead; real terminal
footage is cropped below the prompt line or fully blurred (pip / helper download = scrolling texture only).
Each clip: (name, rec, raw_start, raw_dur, crop, out_width, blur_patches(x,y,w,h,a,b in crop px), out_dur, gblur_sigma)
usage: python prep_p234.py [part] [clip ...]
"""
import os, pathlib, shutil, subprocess, sys

FF = os.environ.get("FFMPEG", shutil.which("ffmpeg") or "ffmpeg")
SRC = pathlib.Path(r"C:\Users\USER\Videos")
R = {"r1": SRC / "2026-12-05 00-49-29.mp4", "r2": SRC / "2026-12-05 01-09-42.mp4", "r3": SRC / "2026-12-05 01-18-39.mp4"}
VIEW = (0, 124, 1920, 872)            # browser viewport below tabs + bookmarks, above the user-name row
TERM = (0, 230, 1100, 620)            # maximised terminal, below the command line (which shows the username + 1.5b)
FULL = (0, 40, 1920, 1000)            # whole terminal (only used fully blurred)
VOICE = (640, 400, 900, 280)          # Open WebUI home: greeting + message box
GREET_V = (290, 0, 330, 96, 0, 99)   # greeting with the user name inside VOICE
GREET = (940, 284, 280, 60, 0, 99)    # same greeting inside VIEW
B = 99
CLIPS = {
    2: [
        ("p2_home", "r1", 105.4, 2.8, VIEW, 1600, [], 2.88, 0),
        ("p2_dlpage", "r1", 165.4, 4.1, VIEW, 1600, [], 2.80, 0),
        ("p2_install", "r1", 57.0, 37.0, (542, 200, 836, 616), 1200, [(46, 142, 730, 34, 0, B)], 2.44, 0),   # path has the username
        ("p2_apps", "r1", 188.0, 4.0, (560, 110, 800, 620), 1100, [], 10.40, 0),
        ("p2_start", "r1", 266.36, 0.12, (544, 160, 832, 700), 1100, [(14, 388, 350, 304, 0, B)], 3.65, 0),
        ("p2_cmdwin", "r1", 267.2, 2.6, (150, 150, 1130, 640), 1400, [(4, 106, 168, 30, 0, B)], 4.55, 0),  # prompt = username
        ("p2_sendmsg", "r1", 613.5, 3.0, TERM, 1400, [], 2.68, 0),
        ("p2_type", "r1", 616.4, 4.0, TERM, 1400, [], 3.70, 0),
        ("p2_poem", "r1", 651.4, 6.0, TERM, 1400, [], 4.38, 0),
    ],
    3: [
        ("p3_pip", "r1", 681.0, 12.0, FULL, 1600, [], 6.62, 4),
        ("p3_crash", "r2", 149.3, 1.5, (0, 834, 1100, 96), 1300, [], 3.10, 0),
        ("p3_helper", "r2", 184.0, 13.0, FULL, 1600, [], 6.42, 4),
        ("p3_ready", "r3", 2.0, 2.0, (0, 860, 1720, 140), 1500, [], 4.44, 0),
        ("p3_signup", "r3", 22.6, 2.6, VIEW, 1600, [], 4.24, 0),
    ],
    4: [
        ("p4_newchat", "r3", 357.2, 1.1, VOICE, 1400, [GREET_V, (520, 126, 200, 34, 0, B)], 3.84, 0),   # gpt-5-nano pill blurred
        ("p4_allow", "r3", 312.2, 2.3, (100, 84, 860, 480), 1100, [(0, 0, 860, 34, 0, B)], 2.92, 0),   # bookmarks row blurred
        ("p4_rec", "r3", 315.4, 3.3, VOICE, 1400, [GREET_V], 3.30, 0),
        ("p4_proc", "r3", 319.2, 16.0, VOICE, 1400, [GREET_V], 4.56, 0),
        ("p4_words", "r3", 375.2, 2.3, VOICE, 1400, [GREET_V], 2.50, 0),
        ("p4_ask", "r3", 508.4, 22.2, VIEW, 1600, [GREET], 3.10, 0),
        ("p4_ans", "r3", 534.8, 2.8, VIEW, 1600, [], 1.50, 0),
    ],
}

def blur_chain(patches, last="base"):
    g = ""
    for k, (x, y, w, h, a, b) in enumerate(patches):
        g += (f";[{last}]split[s{k}a][s{k}b];[s{k}b]crop={w}:{h}:{x}:{y},"
              f"boxblur=luma_radius='min(24,min(w,h)/2-1)':luma_power=6:chroma_radius='min(10,min(cw,ch)/2-1)':chroma_power=6[bl{k}]"
              f";[s{k}a][bl{k}]overlay={x}:{y}:enable='between(t,{a},{b})'[o{k}]"); last = f"o{k}"
    return g, last

part = int(sys.argv[1]) if len(sys.argv) > 1 else 0
only = set(sys.argv[2:])
for p, clips in CLIPS.items():
    if part and p != part: continue
    out = pathlib.Path(__file__).parent / f"localai_part{p}" / "assets" / "rec"; out.mkdir(parents=True, exist_ok=True)
    for name, rec, ss, dur, (cx, cy, cw, ch), ow, patches, od, gb in clips:
        if only and name not in only: continue
        sp = dur / od
        g = f"[0:v]crop={cw}:{ch}:{cx}:{cy},setsar=1" + (f",gblur=sigma={gb}" if gb else "") + f",setpts=PTS/{sp:.4f},fps=25[base]"
        bg, last = blur_chain(patches); g += bg
        oh = round(ch * ow / cw / 2) * 2
        g += f";[{last}]scale={ow}:{oh}:flags=lanczos" + (f",tpad=stop_mode=clone:stop_duration={od - dur:.2f}" if od > dur else "") + "[out]"
        subprocess.run([FF, "-hide_banner", "-v", "error", "-y", "-ss", f"{ss}", "-t", f"{dur}", "-i", str(R[rec]), "-filter_complex", g,
                        "-map", "[out]", "-t", f"{od}", "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p",
                        str(out / f"{name}.mp4")], check=True)
        print(p, name, f"{ow}x{oh}", f"{od}s")
