---
name: claude-tutorials
description: Build a SHORT (~2 min) or LONG (7-8 min) "Creamy Gold" motion-graphics YouTube tutorial part by part - word-locked HTML/GSAP motion graphics (HyperFrames, ytb-edit-kit) blended with cleaned, privacy-blurred, framed screen recordings - rendered frame-exact and placed gaplessly on Video 1 of an open Premiere Pro project via the Premiere MCP, with green-screen overlays keyed on Video 3. Use when the creator says "build Part N", "edit this part onto the timeline", or starts a new tutorial in this concept.
---

# Claude Tutorials Skill - motion-graphics tutorial pipeline

Proven end-to-end on an 8:26 Proton tutorial (4 parts, 89 word-locked shots, 23 Video-1 clips, 0 gaps, 2 keyed overlays).
Read this file, then **`docs/11_morph_transitions_rule.md` (CRITICAL - every scene morphs into the next)**, **`docs/10_value_over_features_rule.md` (CRITICAL - big viewer profit over boring feature tours)**, **`docs/09_spontaneous_script_rule.md` (CRITICAL - spontaneous human scripts)**, **`docs/08_thumbnail_system.md` (CRITICAL - 3D Dark Glass & Creamy Gold thumbnail system + visual refs in `docs/thumbnails/`)**, **`docs/07_creativity_rule.md` (CRITICAL)**, `docs/06_formats_short_long.md`, `docs/02_design_system.md`, `docs/03_kinds_reference.md`, `docs/05_lessons_learned.md`.

## Step 0 - pick the format (SHORT or LONG)
The client orders two lengths. Ask (or read from the brief) which one, then follow `docs/06_formats_short_long.md`:
- **SHORT ~2:00** - 300-360 words, 1 part, 3 steps (or no roadmap), ~30-40 shots, 1 Subscribe overlay at the outro.
- **LONG 7:00-8:00** - 1,150-1,350 words, 4 parts, 5-6 step roadmap, ~75-90 shots, 2 Subscribe overlays,
  every step shown from zero (download page -> install -> first launch -> proof).
The 10-step loop below is the same for both; only the counts change.

## Step 0.2 - one Desktop folder per video FIRST (SHORT and LONG)
**Everything about a video lives in `Desktop\<Tool> Tutorial\`.** Create it before writing the script, and never hand over
a script only in chat or in a temporary folder. Pre-production is done only when the folder holds:
1. `VOICEOVER_FULL.txt` - the raw spoken text only, ready to paste into ElevenLabs (no headings, no notes).
2. `SCRIPT - <Tool> Tutorial.md` - each voice section matched to what is on screen and to its recording.
3. `FACT SHEET - <Tool>.md` - test results, sources, the tool's licence (is a monetised video allowed?), what is not verified yet.
4. `README - <Tool> Tutorial (OBS Recording Guide).txt` - numbered recordings matched to voice lines, plus privacy traps.
5. `THUMBNAIL PROMPTS - <Tool>.txt` - 2 prompts (docs/08), with the tool's real logo saved beside it as a PNG.
6. `YOUTUBE METADATA - <Tool>.txt` - a draft; chapters are filled in after the edit. No chevrons.

**Claude does the recording prep, never the creator.** The README has no "BEFORE YOU START" to-do list. Before handing it
over, make the demo files (real, playable, nothing private, never overwriting anything), sample text, test folders and
anything else the shots need, and check them. The README opens with `ALREADY DONE FOR YOU` (what was made and where),
then goes straight to Recording 1.
- When the creator says they are about to record, do the last-minute prep too: check open windows, notifications and
  leftovers. Ask once before closing apps with possible unsaved work, changing a Windows setting or deleting real files.
- Only what Claude truly cannot do (a sign-in, a phone, a payment) goes to the creator, as a step inside the recording that needs it.

Later the same folder gets the recordings, the voiceover MP3, `edit\` and the final MP4.
Check: list the folder and confirm all 6 files (and the logo) exist before saying pre-production is done.

## Step 0.5 - channel branding FIRST (big rule, before any part is placed)
Every video of the channel carries the same two branding layers. Put them on the timeline before Part 1, and check
them again in the final report.
1. **Logo, top-right, the whole video** - `JustTheFix_logo_circle.png` on **Video 2**, from frame 0 to the last frame of
   the voiceover (extend it if the video grows). Motion **Scale 15**, **Position (0.963, 0.0685)** normalised
   (= 1849, 74 px on 1920x1080), **Opacity 62 %**. Script: `tools/premiere/05_logo_top_right.jsx`.
   Read the creator's own logo clip first and copy its values exactly if they differ.
2. **Subscribe card, twice, in the middle of the screen** - `JustTheFix_Subscribe_Glass_GreenScreen.mp4` (1920x1080,
   30 fps, 8.4 s, green #00B13E, no audio) on **Video 3**, Motion untouched (centred, Scale 100), Ultra Key
   Key Color #00B13E, Transparency 75, Pedestal 45. LONG: once at ~45-55 % on a calm card beat, once on the
   "hit subscribe" line of the outro. SHORT: once, on the outro line. Script: `tools/premiere/03_overlay_ultra_key.jsx`.
   Never substitute another subscribe animation (e.g. a bottom-right or another channel's button).
All 3 channel branding files are **bundled directly inside this repo under `branding/`** (so every PC has them immediately after `git clone` — no external folder needed):
- `branding/JustTheFix_logo_circle.png` (Video 2 top-right logo)
- `branding/JustTheFix_Subscribe_Glass_GreenScreen.mp4` (Video 3 centred Subscribe card, key `#00B13E`)
- `branding/JustTheFix_Subscribe_BottomRight_Animated.mp4` (Video 3 bottom-right Subscribe card, key `#00AF3D`)
Verify: export frames while the card plays, 0 leftover key-green pixels, logo visible top-right in every frame.

## CRITICAL - Big viewer profit over boring feature tours
Whenever planning a roadmap or writing a script, follow **`docs/10_value_over_features_rule.md`** strictly:
- **Never drag out boring feature/tab/menu tours across the video.** Mention features **fast** (1-2 punchy lines inside the action) and spend the runtime on **real, practical workflows, stealable recipes, and money/time/quota-saving tricks** that give viewers huge immediate profit from watching.
- Every step on the roadmap must deliver a concrete viewer win (something useful they can actually do/automate/fix right away), never a dry product-manual chapter.

## CRITICAL - Spontaneous human scripts (never formal AI-speak)
Whenever writing or revising a voiceover script, follow **`docs/09_spontaneous_script_rule.md`** strictly:
- Sound like a real human friend showing a cool tool over their shoulder — natural contractions (`it's`, `you're`, `don't`, `here's`), punchy short spoken reactions (*"Now watch this."*, *"Don't worry, you'll only paste two lines."*, *"Here's the part most videos skip."*), and plain everyday pictures instead of jargon.
- **Zero formal/LLM phrasing** (*"In today's video we will explore"*, *"utilize"*, *"leverage"*, *"seamlessly"*, *"natively handles"*, *"monolithic"*), and never read ugly raw URLs or paths character-by-character out loud while the screen graphic already displays them.

## CRITICAL - Channel thumbnail system (Dark 3D Glass Studio & Creamy Gold)
Whenever generating thumbnails, follow **`docs/08_thumbnail_system.md`** and visually inspect **`docs/thumbnails/*.jpg`** first:
- Always deliver **2 16:9 thumbnails (`1920x1080`, JPEG `< 2 MB`)**: our flagship **Dark 3D Frosted-Glass / Dark Neon Studio** style (Style 1A Emerald-to-Gold Glass Hub or Style 1B Dark Neon Impact Box + 3D Object Beam) plus a second variation (either the other Dark 3D variant or Creamy Gold Editorial).
- **NEVER paste flat raw desktop screenshots** (tiny 12 px UI text is unreadable on mobile). Turn the UI into an oversized 3D frosted-glass sculpture with 3-4 giant mobile-readable rows/switches, the tool's real icon/mascot, and 3D glass medallions or a 3D physical metaphor object. Visually inspect every letter (including Arabic/non-Latin text) before saving.

## CRITICAL - Every scene morphs into the next
Follow **`docs/11_morph_transitions_rule.md`** in every new tutorial. Keep the clean Apple style, but never hide one scene and
show another: one object lives for the whole video and changes shape (the recording window shrinks into a ball or an icon,
the ball opens into the next window or card), and the other items come out of it. Plan the morph chain in the creative brief.

## CRITICAL - Be creative every video
Keep the Creamy Gold editing STYLE (clean, word-locked, framed recordings, one gold focal point), but never repeat the
IDEAS of earlier videos: a new cold open/title (no "I will teach you from zero" template), a new roadmap form/metaphor
(the wavy 6-node `road` belongs to the Proton video), new signature shots, new zoom/camera moves and new chapter
transitions every time. Before `shots.py`, write `CREATIVE_BRIEF.md` (see `docs/07_creativity_rule.md`), show it to the
creator, check it against the Creative log, and append the video to the log when it is finished.

## What the creator gives you (per part)
- The open Premiere project + active sequence (1920x1080, **25 fps** in the reference project - always read it, never assume).
- The part's voiceover MP3, already on `Audio 1` from `T0` to `T1`.
- Optional raw OBS screen recordings for the part.
- Official brand assets (logos, UI stills, offer cards) + a fact sheet (never invent features, numbers or prices).
- A beat plan in prose (which visual on which line).

## Toolchain (Windows)
- Python 3.12, `faster-whisper` (kit's `tools/transcribe.py`, model small.en), Pillow, numpy.
- Node 22 + `npx hyperframes@0.8.226` (HTML -> MP4, frame-accurate).
- FFmpeg **with ffprobe** (HyperFrames silently fails without ffprobe). If not on PATH, download the Gyan essentials zip,
  extract `ffmpeg.exe` + `ffprobe.exe`, and prepend that `bin` to PATH only for render commands.
- ytb-edit-kit (github.com/Mohcen56/ytb-edit-kit) configured via **`python tools/setup_new_pc.py`** (automatically clones `ytb-edit-kit`, installs `docs/design.json` -> `brand/design.json` so Creamy Gold `#F5F4EE` is active instead of the dark default fallback, applies the `END_AT` patch in `patches/build_py_END_AT.md`, and syncs `kinds/*.py` into `videos/_shared_kinds/`).
- Premiere Pro MCP (`execute_extendscript`, `import_media`, `save_project`) - placement is done with ExtendScript in ticks.
- This repo's `kinds/` (custom motion kinds) and `tools/`.

## The 10-step loop for ONE part

### 1. Read the timeline, transcribe, verify timing
- Run `tools/premiere/01_inspect_timeline.jsx` -> fps, Video 1 end frame, Audio 1 clip span.
  Part frames: `F0 = round(T0*25)`, `F1 = round(T1*25)`; Video 1 must currently end at `F0`.
- `python tools/edit_kit/new_video.py videos/<slug>_partN`, copy the MP3 to `audio/voice.mp3`, run `transcribe.py`
  (background). **Never run tighten.py** - Audio 1 is already on the timeline and must not be re-timed.
- Decode the MP3 with ffmpeg: Premiere often reports it ~1.3 s longer (silent end padding). Run
  `tools/check_premiere_audio.py voice.mp3` -> every lag must be 0.000. Then timeline time = `T0 + transcript time`.

### 2. Audit every raw recording (if any)
- `tools/audit_recording.py REC.mp4 out/` (1 frame / 1.5-2 s), then fine passes (`--step 1`, then `--step 0.2`) on each
  action window, then full-res frames of every candidate moment.
- Log: OBS start/stop, the creator's **script/teleprompter window** (appears many times), taskbar, bookmarks bar,
  pop-ups/toasts/upsell modals/"Discard changes?" dialogs, loading spinners, failed attempts (error toasts), dead pauses,
  and every piece of **personal data** (account e-mail, Gmail address, username-named folders, alias addresses,
  "forwards to", share URLs, owner lines, real IP/country/ISP on a disconnected VPN).

### 3. Cut clean segments (`tools/prep_recs_template.py` -> `prep_recs.py`)
- Crop to the app viewport (below tabs/bookmarks, above taskbar) or the app window; 25 fps; no audio.
- Blur personal data with timed patches in crop coordinates; **verify each blur at full resolution** (blurs often
  half-cover a line - widen and re-check).
- Segments are 1.5-4 s each, starting after any transition settles (check the sub-second sheet for layout jumps).
- Hold last frame (`out_dur > raw_dur`) to fill a slot; speed up (`out_dur < raw_dur`) to fit e.g. a streamed AI answer.
- If a page scrolls continuously where you need highlights, use a **still** frame (highlights must sit on their rows).
- Plus/paid-only features the creator's free account cannot show -> official UI stills or a motion graphic.

### 4. Write the creative brief, then the shot plan `shots.py`
- Make visuals look better.
- First write `CREATIVE_BRIEF.md` (big idea, cold open, roadmap form, signature shots, camera palette, chapter
  transition, avoid list) per `docs/07_creativity_rule.md`. Write the new kinds it needs.
- Copy only the file *structure* (not the shot ideas) from `examples/proton/partN/shots.py`. Set `VOICE="voice.mp3"`, `END_AT=(F1-F0)/25`,
  `ROAD`, `ROADSUB`, `SECTIONS` (one HyperFrames composition per ~10-30 s chapter), and import the kinds.
- One shot per visual beat, **2.5-4.5 s** each (a progressive reveal may run longer if something new lands every ~2 s).
- `at=` is the first words of the beat **exactly as transcribed** (e.g. `"500GB"`, `"ProtonMail"`, `"$0"`); every
  in-shot reveal also lands on its spoken cue word.
- Section opens with the **roadmap callback** in this video's own roadmap form (not a copy of an earlier video's); never two identical kinds in a row
  except a screen-recording sequence (`cont=True` keeps the window still across clips).
- Visuals are literal: show the exact thing the line says; on-screen text = the creator's words or the fact sheet.

### 5. Build
`python tools/edit_kit/build.py videos/<slug>_partN` -> read the shot table: each shot's start/length; fix any shot
that holds an empty or stale screen.

### 5.5 Mark gate - every yellow highlight box (NEVER place a mark by eye)
Highlight boxes (`marks=[(x, y, w, h, cue[, hold])]` on `frame` shots) are in **clip pixels** (`cw` x `ch` = the cut
clip's size). Guessing them from a scaled contact sheet put boxes beside their button in several videos, and boxes
stayed on after a click changed the screen (the Accept box floating over a progress bar).
- Measure each box on a **full-resolution frame of the cut clip** at the moment the mark appears (draw a 50 px grid), and
  box the whole control (button pill / whole row) with ~0-4 px margin.
- Find when the UI under the box changes (frame-diff the clip) and give the mark a `hold` that ends before it.
- Run `python tools/mark_check.py videos/<slug>_partN` -> it grabs the real clip frame at mark-on and mark-off, draws the
  mark (red) and a detected element box (cyan), and flags `OFF` (box more than 10 px away from the control) or `MOVED`
  (the screen under the box changed before the mark hides). Read every `qa_marks/*.jpg`; fix until `0 to fix`.
  A deliberately composite box (label + toggle row) that the detector can't see as one element: check the sheet, then
  list the shot's `at` in `MARK_OK = {...}` in shots.py.

### 6. Preview gate (NEVER encode to find errors)
`python tools/qa_preview.py videos/<slug>_partN` -> 3 frames per shot. Read every sheet. Check: text overflow, overlaps
(icons on titles, tags touching labels), cards running off-screen, empty canvas while the voice talks, highlight boxes on
the right target and not lingering after the UI changes (`tools/mark_check.py` must already report 0 to fix), zoom landing on the real content, blur coverage, text at
y <= 920, nothing under the logo (top-right, x 1780-1920, y 0-150); the Subscribe card plays centred for 8.4 s, so place it on
a calm card beat, not on a click the viewer must see. Also run the
repetition checks of `docs/07_creativity_rule.md` (no kind twice in a row, no kind > ~4 times, opener/roadmap/transition
not in the Creative log). Fix -> rebuild ->
re-snapshot only changed times (`--times`).

### 7. Render once
```
cd videos/<slug>_partN/project
PATH=<ffmpeg-bin>:$PATH npx --yes hyperframes@0.8.226 render . -o ../renders/<slug>_partN_v01.mp4 --fps 25 -q delivery --video-frame-format png --quiet
```

### 8. QA the encoded file
`python tools/qa_render.py videos/<slug>_partN renders/...mp4 <F1-F0>` -> exact frame count + a sheet of every shot
boundary and two frames inside every screen clip (recordings must be playing, not frozen/black).

### 9. Cut scenes + place in Premiere
- `python tools/cut_scenes.py render.mp4 Rendered_Scenes/PartN  PN_S1_Name=0 PN_S2_Name=<t> ... END=<(F1-F0)/25>`
  (scenes = the brief's sections; counts must add up exactly).
- `tools/premiere/02_import_and_place.jsx` (bin `Part N`, `PART_START=F0`, `REL`=scene start frames) -> must report
  `gaps: []`, Video 1 end == `F1`, Audio 2+ empty. Clips are video-only, so no raw audio ever reaches the timeline.

### 10. Verify in Premiere + save
- `tools/premiere/04_export_verify_frames.jsx` (~20-25 frames over the part), tile and read them.
- Final polish (Step 0.5 rules): logo on Video 2 for the full length, `JustTheFix_Subscribe_Glass_GreenScreen.mp4`
  twice on Video 3, centred, Ultra Key #00B13E, Transparency 75, Pedestal 45; count leftover key-green pixels in
  exported frames (design greens like #16A34A check badges are expected; the key itself must leave 0).
- `save_project`. Report what changed, every check with numbers, and anything that is not live footage.
- After the last part, append the video's cold open, roadmap form and signature shots to the Creative log.

## Non-negotiables (learned the hard way)
1. Audit before you build, preview before you render, QA the encode before you place.
2. Frame-exact everywhere: place by ticks, cut by frame numbers, `END_AT` per part.
3. Never show personal data, OBS, taskbars, bookmarks, the script window, or upsell/permission pop-ups.
4. Never touch Audio 1; never place raw recording audio.
5. Never invent facts; state on screen only what the voice or the official sheet says (flag mismatches, e.g. 120+ vs 122+).
6. One render per part; never overwrite (`_v01`, `_v02`).
7. Branding before everything: logo top-right on Video 2 for the whole video + the green-screen Subscribe card
   centred on Video 3 (twice in LONG). Remove the overlay's audio if any reaches Audio 2+.
8. **Be creative every video**: same clean style, new opener, new roadmap form, new signature shots, zooms and
   transitions. Never reuse an earlier video's ideas (`docs/07_creativity_rule.md`); log each finished video there.
9. **Spontaneous human scripts always**: casual, warm, contracted spoken English (`docs/09_spontaneous_script_rule.md`) - never stiff formal AI narration or character-by-character URL reading.
10. **3D Dark Glass thumbnail standard**: inspect `docs/thumbnails/*.jpg` and follow `docs/08_thumbnail_system.md` - never ship flat pasted desktop screenshots; deliver verified `1920x1080` (`< 2 MB`) JPGs.
11. **Marks are measured, never eyeballed**: every highlight box is checked on the real clip frame with
    `tools/mark_check.py` (0 OFF / 0 MOVED) before preview and render; a box that outlives its button gets a `hold`.
12. **Big viewer profit over boring feature tours**: follow `docs/10_value_over_features_rule.md` - mention features fast inside real, high-payoff workflows and stealable tricks; never pad a video with dry menu/feature lectures.
13. **One Desktop folder per video, from the first file** (Step 0.2): `Desktop\<Tool> Tutorial\` holds everything, for
    SHORT and LONG. A script that exists only in the chat is not a delivery.
14. **Scenes morph, they never cut**: one hero object connects the whole video, with no empty screen between scenes
    (`docs/11_morph_transitions_rule.md`, code in `tools/morph/morph.js`).

## YouTube metadata (after placement)
Write `YOUTUBE METADATA - [Title].txt` next to the README: title options, description with chapters, tags, pinned comment, settings.
**Never use `<` or `>` anywhere in it** (YouTube Studio rejects the description: "chevrons not allowed"). Write menu paths with
`→` ("Settings → Plugins"), never `>` or `->`. Check with `grep -n "[<>]" "YOUTUBE METADATA - *.txt"` = no hits before handing over.
Ship `THUMBNAIL PROMPTS - [Title].txt` with it, unasked: 2 prompts (docs/08 Style 1A + Style 1B) + the logo to attach.
