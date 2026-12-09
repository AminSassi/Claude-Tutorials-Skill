"""One-command setup on ANY new PC so your Creamy Gold editing style works identically out of the box.

Usage:
  python tools/setup_new_pc.py                       # clones/configures ./ytb-edit-kit inside parent folder
  python tools/setup_new_pc.py C:\\path\\to\\ytb-edit-kit

What it does automatically:
  1. Clones https://github.com/Mohcen56/ytb-edit-kit.git (if target dir does not exist yet).
  2. Installs docs/design.json -> <ytb-edit-kit>/brand/design.json (activates our #F5F4EE Creamy Gold canvas,
     #FFFFFF cards, #F2C200 gold accent, and Montserrat + JetBrains Mono fonts; prevents dark default fallback).
  3. Applies the frame-exact END_AT Premiere timing patch to <ytb-edit-kit>/tools/edit_kit/build.py (idempotent).
  4. Copies all reusable kinds/*.py (proton, p2-p4, ai, serein road3/scard, mangayomi frame2) into
     <ytb-edit-kit>/videos/_shared_kinds/ so every new video can import them on any PC.
  5. Verifies Python packages (faster-whisper, pillow, numpy), Node/npx, FFmpeg + ffprobe, and bundled branding/.
"""
import pathlib, shutil, subprocess, sys

REPO = pathlib.Path(__file__).resolve().parent.parent
KIT = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else (REPO.parent / "ytb-edit-kit")

print(f"=== Claude-Tutorials-Skill New PC Bootstrap ===")
print(f"Skill repo : {REPO}")
print(f"ytb-edit-kit: {KIT}\n")

# 1. Clone ytb-edit-kit if missing
if not (KIT / "tools" / "edit_kit" / "build.py").exists():
    print("[1/5] Cloning Mohcen56/ytb-edit-kit...")
    subprocess.run(["git", "clone", "https://github.com/Mohcen56/ytb-edit-kit.git", str(KIT)], check=True)
else:
    print("[1/5] Found existing ytb-edit-kit.")

# 2. Copy Creamy Gold brand/design.json
brand_dir = KIT / "brand"
brand_dir.mkdir(parents=True, exist_ok=True)
shutil.copy2(REPO / "docs" / "design.json", brand_dir / "design.json")
print("[2/5] Installed Creamy Gold theme -> brand/design.json (#F5F4EE canvas + #F2C200 gold + Montserrat/JetBrains Mono).")

# 3. Apply idempotent END_AT patch to tools/edit_kit/build.py
build_py = KIT / "tools" / "edit_kit" / "build.py"
txt = build_py.read_text(encoding="utf-8")
old_line = 'a["e"] = b["t"] if b else VOICE_END + 1.2'
new_line = 'a["e"] = b["t"] if b else getattr(S, "END_AT", VOICE_END + 1.2)   # END_AT in shots.py: hold the last shot to an exact clip end'
if 'getattr(S, "END_AT"' in txt:
    print("[3/5] END_AT frame-exact patch already present in tools/edit_kit/build.py.")
elif old_line in txt:
    build_py.write_text(txt.replace(old_line, new_line, 1), encoding="utf-8")
    print("[3/5] Applied END_AT frame-exact Premiere patch to tools/edit_kit/build.py.")
else:
    print("[3/5] WARNING: Could not locate VOICE_END + 1.2 line in build.py — check patches/build_py_END_AT.md manually.")

# 4. Sync reusable kinds/*.py into <ytb-edit-kit>/videos/_shared_kinds/
shared = KIT / "videos" / "_shared_kinds"
shared.mkdir(parents=True, exist_ok=True)
copied = []
for f in sorted((REPO / "kinds").glob("*.py")):
    shutil.copy2(f, shared / f.name)
    copied.append(f.name)
print(f"[4/5] Synced {len(copied)} reusable motion-kind modules -> {shared} ({', '.join(copied)}).")

# 5. Check dependencies & bundled branding assets
print("[5/5] Checking dependencies & channel branding assets:")
missing = []
for mod, pip_name in [("faster_whisper", "faster-whisper"), ("PIL", "Pillow"), ("numpy", "numpy")]:
    try:
        __import__(mod)
        print(f"  [OK] Python package: {pip_name}")
    except ImportError:
        print(f"  [MISSING] Python package: {pip_name}  -> run: pip install {pip_name}")
        missing.append(pip_name)

for cmd in ["node", "npx", "ffmpeg", "ffprobe"]:
    p = shutil.which(cmd)
    if p:
        print(f"  [OK] CLI tool: {cmd} ({p})")
    else:
        print(f"  [MISSING] CLI tool: {cmd} (IMPORTANT: HyperFrames requires BOTH ffmpeg and ffprobe on PATH!)")
        missing.append(cmd)

for bf in ["JustTheFix_logo_circle.png", "JustTheFix_Subscribe_Glass_GreenScreen.mp4", "JustTheFix_Subscribe_BottomRight_Animated.mp4"]:
    bp = REPO / "branding" / bf
    print(f"  [{'OK' if bp.exists() else 'MISSING'}] Branding asset: branding/{bf}")

print("\nDONE! Your Creamy Gold editing & Dark 3D thumbnail pipeline is ready on this PC.")
if missing:
    print("Install the missing items marked above before running your first render.")
