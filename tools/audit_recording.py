"""Audit a raw screen recording with timestamped contact sheets (step 2 of the pipeline).

usage:
  python audit_recording.py REC.mp4 OUTDIR                      # whole file, 1 frame / 1.5 s, 6x8 sheets
  python audit_recording.py REC.mp4 OUTDIR --step 1 --from 40 --to 70 --crop 0,150,1920,868   # fine pass on an action window
  python audit_recording.py REC.mp4 OUTDIR --step 0.2 --from 17 --to 20                       # sub-second pass to find a clean cut

Read every sheet. Note: OBS start/stop frames, the creator's script/teleprompter window, taskbar, bookmarks bar,
pop-ups/toasts, upsell modals, account e-mails / IPs / usernames (need blur), loading spinners, dead pauses.
"""
import argparse, glob, os, pathlib, shutil, subprocess
from PIL import Image, ImageDraw, ImageFont

FF = os.environ.get("FFMPEG", shutil.which("ffmpeg") or "ffmpeg")
ap = argparse.ArgumentParser()
ap.add_argument("rec"); ap.add_argument("out")
ap.add_argument("--step", type=float, default=1.5); ap.add_argument("--from", dest="t0", type=float, default=0)
ap.add_argument("--to", dest="t1", type=float, default=None); ap.add_argument("--crop", default=None, help="x,y,w,h")
ap.add_argument("--cols", type=int, default=6); ap.add_argument("--per", type=int, default=48)
a = ap.parse_args()
out = pathlib.Path(a.out); tmp = out / "_frames"; shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir(parents=True)
vf = []
if a.crop:
    x, y, w, h = a.crop.split(","); vf.append(f"crop={w}:{h}:{x}:{y}")
vf += [f"fps=1/{a.step}", "scale=480:-1"]
cmd = [FF, "-v", "error", "-ss", str(a.t0)] + (["-t", str(a.t1 - a.t0)] if a.t1 else []) + ["-i", a.rec, "-vf", ",".join(vf), str(tmp / "f_%04d.jpg")]
subprocess.run(cmd, check=True)
fs = sorted(glob.glob(str(tmp / "f_*.jpg")))
try: font = ImageFont.truetype("arial.ttf", 24)
except OSError: font = ImageFont.load_default()
stem = pathlib.Path(a.rec).stem
for p in range(0, len(fs), a.per):
    ch = fs[p:p + a.per]; im0 = Image.open(ch[0]); W, H = im0.size; rows = (len(ch) + a.cols - 1) // a.cols
    sheet = Image.new("RGB", (a.cols * W, rows * H)); d = ImageDraw.Draw(sheet)
    for i, f in enumerate(ch):
        X, Y = (i % a.cols) * W, (i // a.cols) * H; sheet.paste(Image.open(f).resize((W, H)), (X, Y))
        t = a.t0 + (p + i) * a.step; d.rectangle((X, Y, X + 100, Y + 30), fill=(0, 0, 0)); d.text((X + 5, Y + 3), f"{t:g}s", fill=(255, 220, 0), font=font)
    path = out / f"{stem}_sheet_{p // a.per + 1}.jpg"; sheet.save(path, quality=85); print(path)
shutil.rmtree(tmp)
