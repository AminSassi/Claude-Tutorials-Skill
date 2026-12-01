# ytb-edit-kit patch: `END_AT`

The kit (`tools/edit_kit/build.py`, MIT, github.com/Mohcen56/ytb-edit-kit) ends the last shot at `VOICE_END + 1.2`.
For Premiere placement every part must end on an **exact frame** (the next part's start), so add one optional override:

```diff
-    a["e"] = b["t"] if b else VOICE_END + 1.2
+    a["e"] = b["t"] if b else getattr(S, "END_AT", VOICE_END + 1.2)   # END_AT in shots.py: hold the last shot to an exact clip end
```

In `shots.py`: `END_AT = <part_frames> / 25` where `part_frames = timeline_end_frame - timeline_start_frame`
(e.g. Part 4: 12658 - 9087 = 3571 -> `END_AT = 3571 / 25`).

## Other kit gotchas
- The kit stores each shot's word list in `s["w"]` -> never use `w` as a custom shot key (use `width`).
- `dict(**PRESET, label=...)` fails when PRESET already has `label` -> use `**dict(PRESET, label="...")`.
- `words` shots auto-start on their first displayed word; the previous shot holds until then.
- HyperFrames needs **ffprobe** on PATH, otherwise `render` prints an error and still exits 0 without a file.
  Prepend an FFmpeg build's `bin` to PATH for the render command.
- Use `npx hyperframes@0.8.226` (the version the kit pins). Render with `--fps 25 -q delivery --video-frame-format png`
  (png extraction keeps UI recordings crisp).
