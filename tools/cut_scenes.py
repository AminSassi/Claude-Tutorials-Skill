"""Cut one long render into frame-exact scene clips (video only) and prove the frame counts add up.

usage: python cut_scenes.py RENDER.mp4 OUTDIR  P2_S1_MailIntro=0  P2_S2_EasySwitch=15.32  ...  END=127.36
   times are seconds inside the render (shot start times from shot_times.json); END = total length.
   Prints each clip's frame range; place clip k on the timeline at (part_start_frame + start_frame_k).
"""
import math, os, pathlib, shutil, subprocess, sys
FF = os.environ.get("FFMPEG", shutil.which("ffmpeg") or "ffmpeg"); FP = os.environ.get("FFPROBE", shutil.which("ffprobe") or "ffprobe")
src, out = sys.argv[1], pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
pairs = [a.split("=") for a in sys.argv[3:]]
names = [p[0] for p in pairs[:-1]]; fr = [math.ceil(float(p[1]) * 25 - 1e-6) for p in pairs]
tot = 0
for k, nm in enumerate(names):
    a, b = fr[k], fr[k + 1]
    subprocess.run([FF, "-hide_banner", "-v", "error", "-y", "-i", src, "-vf", f"trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS", "-an", "-r", "25",
                    "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out / f"{nm}.mp4")], check=True)
    n = int(subprocess.run([FP, "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", str(out / f"{nm}.mp4")],
                           capture_output=True, text=True).stdout.strip()); tot += n
    print(f"{nm}: frames {a}-{b} expect {b - a} got {n}" + ("" if n == b - a else "  !!"))
print("total", tot, "expected", fr[-1] - fr[0])
