"""Cut clean, privacy-safe segments out of raw OBS recordings -> <video>/assets/rec/*.mp4 (25 fps, no audio).
Copy this file into the video folder as prep_recs.py and fill CLIPS after auditing the recordings (audit_recording.py).

Each clip: (name, source, raw_start, raw_dur, crop, out_width, blur_patches, out_dur)
  crop          (x, y, w, h) in source pixels - always crop BELOW the browser chrome (tabs/bookmarks) and ABOVE the taskbar,
                or to the app window. Typical Chrome viewport on 1080p: (0, 150, 1920, 868); with an extension banner (0, 202, 1920, 816).
  blur_patches  [(x, y, w, h, t0, t1)] in CROP coordinates, t in clip seconds (use 99 for "until the end").
                Blur every account e-mail, username-named folder, alias address, IP/ISP, share URL, owner line.
  out_dur       None = raw_dur.  > raw_dur: hold the last frame (tpad).  < raw_dur: speed up (setpts) - e.g. fit a streamed AI answer.
Verify every blur at FULL resolution on a frame from each clip before building.

usage: python prep_recs.py [name ...]        (no names = all)
"""
import os, pathlib, shutil, subprocess, sys

FF = os.environ.get("FFMPEG", shutil.which("ffmpeg") or "ffmpeg")
SRC = pathlib.Path(r"C:\path\to\Screen_Recordings")
OUT = pathlib.Path(__file__).parent / "assets" / "rec"; OUT.mkdir(parents=True, exist_ok=True)
B = 99
VIEWPORT = (0, 150, 1920, 868)
ACCOUNT = (1690, 6, 230, 56, 0, B)          # example: header account name/e-mail inside the crop

CLIPS = [
    # ("a1_settings", SRC / "01_App.mp4", 140.60, 3.5, VIEWPORT, 1600, [ACCOUNT], None),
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
