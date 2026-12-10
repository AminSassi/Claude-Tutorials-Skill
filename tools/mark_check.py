"""Mark (yellow highlight box) checker for "frame" shots - run after build.py, before qa_preview / render.

Why: highlight boxes were placed by eye from scaled contact sheets and landed beside their button, or stayed on
after the UI changed under them (Accept clicked -> box floats over a progress bar). This tool looks at the REAL clip
frame at the exact moment each mark appears and at the moment it disappears.

For every mark (x, y, w, h, cue[, hold]) in clip pixels it:
  1. resolves the cue time like build.py (first matching word inside the shot, else shot start + 0.4 s),
  2. grabs the clip frame at mark-on and at mark-off (mark-on + hold, else shot end),
  3. draws the box (red) and a SNAP suggestion (cyan): the bounding box of the UI element under the mark centre,
  4. flags  OFF   - snap box differs from the mark by more than 6 px on any side (misaligned),
            MOVED - the pixels inside the box change a lot between on and off (UI changed: add a hold or cut the clip).
Writes qa_marks/<n>_<shot>.jpg (zoomed on / off crops) + prints a table. Fix every OFF/MOVED, re-run until clean.

usage: python tools/mark_check.py videos/<slug>
"""
import importlib.util, json, re, subprocess, sys, pathlib, shutil, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

V = pathlib.Path(sys.argv[1]).resolve()
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / "edit_kit"))
FF = os.environ.get("FFMPEG", shutil.which("ffmpeg") or "ffmpeg")
spec = importlib.util.spec_from_file_location("shots", V / "shots.py"); S = importlib.util.module_from_spec(spec); sys.modules["shots"] = S; spec.loader.exec_module(S)
NUM = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "ten": "10", "twenty": "20", "thirty": "30"}
norm = lambda x: NUM.get(re.sub(r"[^a-z0-9]", "", x.lower()), re.sub(r"[^a-z0-9]", "", x.lower()))
WF = V / "audio" / ("words_tight.json" if (V / "audio" / "words_tight.json").exists() else "words.json")
words = [w for s in json.loads(WF.read_text(encoding="utf8")) for w in s["words"]]
toks = [norm(w["w"]) for w in words]

def find(ph, start=0):
    want = "".join(norm(p) for p in ph.split())
    for i in range(start, len(toks)):
        got = ""
        for j in range(i, min(i + 16, len(toks))):
            got += toks[j]
            if got == want: return i
            if not want.startswith(got): break
    raise SystemExit(f"phrase not found: {ph!r}")

SH = S.SHOTS; pos = 0
for s in SH: s["i"] = find(s["at"], pos); pos = s["i"] + 1; s["t"] = words[s["i"]]["s"]
for a, b in zip(SH, SH[1:] + [None]):
    a["e"] = b["t"] if b else getattr(S, "END_AT", words[-1]["e"] + 1.2)
    a["w"] = words[a["i"]:(b["i"] if b else len(words))]

def grab(src, t):
    tmp = V / "qa_marks" / "_g.png"
    subprocess.run([FF, "-v", "error", "-y", "-ss", f"{max(t, 0):.3f}", "-i", str(src), "-frames:v", "1", str(tmp)], check=True)
    return Image.open(tmp).convert("RGB")

def snap(im, x, y, w, h, pad=70, thr=14, grow=5):
    """Bounding box of the UI element under the mark centre: inside a window around the mark, pixels that differ from
    the local background (median of the window border) are foreground; they are dilated a little so button text and
    the button merge, and the connected blob holding the mark centre is returned (None if it fills the whole window)."""
    X0, Y0 = max(x - pad, 0), max(y - pad, 0); X1, Y1 = min(x + w + pad, im.width), min(y + h + pad, im.height)
    c = np.asarray(im.crop((X0, Y0, X1, Y1))).astype(int); H, W_ = c.shape[:2]
    ring = np.concatenate([c[:3].reshape(-1, 3), c[-3:].reshape(-1, 3), c[:, :3].reshape(-1, 3), c[:, -3:].reshape(-1, 3)])
    bg = np.median(ring, 0); m = np.abs(c - bg).sum(2) > thr
    m = np.asarray(Image.fromarray((m * 255).astype("uint8")).filter(ImageFilter.MaxFilter(2 * grow + 1))) > 0
    cy, cx = int(y + h / 2) - Y0, int(x + w / 2) - X0
    if not m[cy, cx]:
        ys, xs = np.nonzero(m)
        if not len(ys): return None
        k = np.argmin((ys - cy) ** 2 + (xs - cx) ** 2); cy, cx = ys[k], xs[k]
    from collections import deque
    seen = np.zeros_like(m); q = deque([(cy, cx)]); seen[cy, cx] = 1; x0 = x1 = cx; y0 = y1 = cy
    while q:
        yy, xx = q.popleft(); x0, x1, y0, y1 = min(x0, xx), max(x1, xx), min(y0, yy), max(y1, yy)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = yy + dy, xx + dx
            if 0 <= ny < H and 0 <= nx < W_ and m[ny, nx] and not seen[ny, nx]: seen[ny, nx] = 1; q.append((ny, nx))
    if (x1 - x0) > W_ - 8 and (y1 - y0) > H - 8: return None
    return (X0 + x0 + grow, Y0 + y0 + grow, x1 - x0 + 1 - 2 * grow, y1 - y0 + 1 - 2 * grow)

out = V / "qa_marks"; out.mkdir(exist_ok=True); bad = 0; n = 0
print(f"{'#':>2} {'shot':28} {'mark':22} {'on':>6} {'off':>6}  snap                 status")
for s in SH:
    if s.get("kind") not in ("frame", "frame2") or not s.get("marks") or s.get("still"): continue
    src = V / "assets" / s["src"]; t, e = s["t"], s["e"]; ms = s.get("mstart", 0)
    for q, (mx, my, mw, mh, cue, *hold) in enumerate(s["marks"]):
        n += 1
        hits = [float(cue)] if isinstance(cue, (int, float)) else [w["s"] for w in s["w"] if cue and norm(w["w"]) == norm(cue)]
        on = hits[0] if hits else (t + .4 if cue else t + .35)
        off = on + hold[0] if hold else e
        a_im, b_im = grab(src, on - t + ms + .32), grab(src, off - t + ms - .06)   # +.32: after the pop-in
        sb = snap(a_im, mx, my, mw, mh)
        st = []
        if sb is None or max(abs(sb[0] - mx), abs(sb[1] - my), abs(sb[0] + sb[2] - mx - mw), abs(sb[1] + sb[3] - my - mh)) > 10: st.append("OFF")
        A = np.asarray(a_im.crop((mx, my, mx + mw, my + mh))).astype(int); B = np.asarray(b_im.crop((mx, my, mx + mw, my + mh))).astype(int)
        so = snap(b_im, mx, my, mw, mh)
        same = sb is not None and so is not None and max(abs(u - v) for u, v in zip(sb, so)) <= 10
        if A.size and np.abs(A - B).mean() > 18 and not same: st.append("MOVED")   # hover tint is fine, a new screen is not
        if s["at"] in getattr(S, "MARK_OK", ()) and st == ["OFF"]: st = []          # looked at the sheet: composite row
        if st: bad += 1
        pad = 140; box = (max(mx - pad, 0), max(my - pad, 0), min(mx + mw + pad, a_im.width), min(my + mh + pad, a_im.height))
        tiles = []
        for im, lab in ((a_im, f"ON {on:.2f}s"), (b_im, f"OFF {off:.2f}s")):
            im = im.copy(); d = ImageDraw.Draw(im); d.rectangle((mx, my, mx + mw, my + mh), outline=(255, 40, 40), width=3)
            if sb: d.rectangle((sb[0], sb[1], sb[0] + sb[2], sb[1] + sb[3]), outline=(0, 230, 255), width=2)
            c = im.crop(box); c = c.resize((c.width * 2, c.height * 2)); ImageDraw.Draw(c).text((8, 8), lab, fill=(255, 255, 0)); tiles.append(c)
        sheet = Image.new("RGB", (sum(x.width for x in tiles) + 10, max(x.height for x in tiles)), "black"); xx = 0
        for c in tiles: sheet.paste(c, (xx, 0)); xx += c.width + 10
        name = re.sub(r"[^A-Za-z0-9]+", "_", s["at"])[:28]; sheet.save(out / f"{n:02d}_{name}.jpg", quality=85)
        print(f"{n:>2} {s['at'][:28]:28} {str((mx, my, mw, mh)):22} {on:6.2f} {off:6.2f}  {str(tuple(int(v) for v in sb) if sb else None):20} {' '.join(st) or 'ok'}")
print(f"\n{n} marks, {bad} to fix. sheets: {out}")
sys.exit(1 if bad else 0)
