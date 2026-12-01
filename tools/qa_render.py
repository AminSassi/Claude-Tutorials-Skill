"""Check the ENCODED render before cutting/placing it (never trust the preview alone).
1. exact frame count == round(duration * 25)
2. tile frames at every shot boundary (-1 / +10 frames) and two frames inside every screen-recording shot
   (proves the recordings actually play inside their windows and no flash/black frame sits on a cut)

usage: python qa_render.py <video folder> <render.mp4> <expected_frames>
"""
import json, math, os, pathlib, shutil, subprocess, sys
FF = os.environ.get("FFMPEG", shutil.which("ffmpeg") or "ffmpeg"); FP = os.environ.get("FFPROBE", shutil.which("ffprobe") or "ffprobe")
V, R, N = pathlib.Path(sys.argv[1]), sys.argv[2], int(sys.argv[3])
n = int(subprocess.run([FP, "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", R],
                       capture_output=True, text=True, check=True).stdout.strip())
print(f"frames: {n} (expected {N})", "OK" if n == N else "!! MISMATCH")
S = json.loads((V / "shot_times.json").read_text(encoding="utf8")); fr = {0, N - 1}
for x in S[1:]:
    f = math.ceil(x["t"] * 25 - 1e-6); fr |= {f - 1, f + 10}
for s in S:
    if s["kind"] in ("frame", "screen"): fr |= {math.ceil(s["t"] * 25) + 5, math.floor(s["e"] * 25) - 3}
sel = "+".join(f"eq(n\\,{f})" for f in sorted(fr))
out = V / "qa_render.jpg"; rows = math.ceil(len(fr) / 8)
subprocess.run([FF, "-hide_banner", "-v", "error", "-y", "-i", R, "-vf", f"select='{sel}',scale=384:-1,tile=8x{rows}", "-fps_mode", "passthrough", "-frames:v", "1", str(out)], check=True)
print("read:", out)
