"""Preview gate BEFORE rendering: snapshot 3 frames per shot (just landed / middle / last frame) and read every contact sheet.
Fix overlaps, overflow, empty screens, wrong highlight targets, then rebuild and re-snapshot only the changed times.

usage: python qa_preview.py <video folder> [--times 11.5,36.2]     (run build.py first; needs ffprobe on PATH)
"""
import json, os, pathlib, shutil, subprocess, sys
V = pathlib.Path(sys.argv[1]).resolve()
if "--times" in sys.argv:
    ats = sys.argv[sys.argv.index("--times") + 1]; out = V / "qa_fix"
else:
    shots = json.loads((V / "shot_times.json").read_text(encoding="utf8"))
    ats = ",".join(str(x) for s in shots for x in (round(s["t"] + .6, 2), round((s["t"] + s["e"]) / 2, 2), round(s["e"] - .1, 2)))
    out = V / "qa"
shutil.rmtree(out, ignore_errors=True)
npx = shutil.which("npx") or "npx"
subprocess.run([npx, "--yes", "hyperframes@0.8.226", "snapshot", str(V / "project"), "--at", ats, "--no-end", "-o", str(out)], check=True)
print("read:", *sorted(str(p) for p in out.glob("contact-sheet*.jpg")), sep="\n  ")
