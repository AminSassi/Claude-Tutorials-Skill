# Lessons learned (Proton tutorial, 4 parts)

## Timing & Premiere
- Premiere reported every ElevenLabs MP3 **1.3-1.4 s longer** than the decoded audio (126.04 vs 127.39 s, 116.76 vs
  118.10 s, 141.47 vs 142.87 s). Cross-correlating against the `.cfa` cache showed 0.000 s lag every time: it is end
  padding only. Keep the part length = Premiere's clip span (so parts butt together) but plan shots on transcript time.
- Place clips with `overwriteClip(item, Time{ticks: frame*TPF})`; read TPF from `seq.timebase`. Seconds-based placement
  drifts by a frame.
- Each part's last frame = next part's first frame: `END_AT = (F1-F0)/25` in shots.py (kit patch).
- Overlay that must end at the video end: start = end_frame - overlay_frames (8.4 s @ 25 fps = 210 frames).
- QE `exportFramePNG` appends `.png`; output appears asynchronously (wait a few seconds before reading).
- `Ultra Key` is added with QE (`qe.project.getVideoEffectByName("Ultra Key")` -> `addVideoEffect`) and configured with
  the standard DOM (`setColorValue(a,r,g,b,true)`, `setValue(75,true)`).

## Raw recordings (the creator records in one take with OBS)
- Every take starts and ends on OBS, and the creator's **script window is alt-tabbed in 5-12 times** - audit the whole
  take at 1-2 s, then sub-second around each action to find clean in/out points (layout jumps, modals closing).
- Personal data appears everywhere: account e-mail in headers/sidebars, Gmail on Google consent screens, "From:" lines,
  alias "forwards to", folders named after the username, share-dialog owner lines and URLs, real IP/ISP on a VPN that
  is not connected yet. Blur with timed patches and verify at full res.
- Free accounts show upsells (Plus-only features): cut them, mark the free part, and show paid features with official
  stills or a motion graphic. Say so in the hand-off.
- Failed attempts (error toast, 30 s "Connecting" stall, permission dialogs) are cut, not shown.
- Typed text that is too small: zoom onto it (`frame zoom=(2.0, cx, cy, None)`) - find its exact position by
  thresholding a frame (dark pixels bbox) instead of guessing.
- Scrolling tables: use a still frame so highlight boxes stay on their rows.

## Motion design
- What got approved: literal visuals per line, a new reveal every ~2 s, the roadmap as the spine (intro -> callback
  per chapter with check badges -> recap + CTA), framed real footage with gold highlight boxes on the exact word,
  official logos, honest labels (no invented numbers).
- Frequent preview-gate catches: icon overlapping a title, tag touching roadmap labels, row overflowing the frame edge,
  a highlight box lingering after the UI changed (use the `hold` 6th value), zoom landing on blank page, a shot opening
  on an empty canvas while the voice already talks, kinetic text wrapping to 3 lines (lower `size`).
- Keep the bottom-right corner free when a Subscribe overlay will play there.
- When the brief and the voiceover disagree (e.g. "122+ countries" vs spoken "120"), show what is spoken and flag it.

## Tooling
- HyperFrames `render` without ffprobe prints "FFprobe not found" and still exits 0 with no file - always check the
  output exists and has the exact frame count.
- `winget` may be missing: download FFmpeg essentials from gyan.dev directly.
- ffmpeg `boxblur` radius must be < half the patch size: use expressions `min(24,min(w,h)/2-1)`.
- Inside a bash heredoc to Python, `\,` escaping for ffmpeg `select` expressions is fragile; build the string as
  `"eq(n\\,%d)"` in a real script (see tools/qa_render.py).
