# CRITICAL RULE - Be creative every video (same style, new ideas)

The creator's verdict after several videos: the editing is clean and good, but **the same things keep repeating**
(the same title opener, the same "I will teach you from zero" framing, the same wavy 6-step roadmap, the same shot
kinds in the same order, the same zooms). From now on every new video MUST feel fresh.

## What stays the same (the STYLE - never change)
- Creamy Gold design system (`02_design_system.md`): cream canvas, white floating cards, ink text, one gold focal
  element per frame, Montserrat + JetBrains Mono, real logos only.
- Clean, readable, word-locked timing; a new reveal every ~2 s; no empty canvas while the voice talks.
- Framed, cropped, privacy-blurred screen recordings; frame-exact placement; all non-negotiables in `SKILL.md`.

## What MUST change every video (the IDEAS)
1. **Opening / title.** Never reuse a previous opener or title card. No "I will teach you from zero" type template
   intro. Invent a cold open that comes from THIS topic (a problem shown in motion, a before/after, a surprising number
   from the fact sheet, the end result first, a mock "price tag" being torn, etc.).
2. **Roadmap.** The roadmap stays as the spine (intro -> callbacks -> recap) but its **form is new every video**.
   The wavy dotted 6-node path (`road`) is the Proton video's roadmap - do not reuse it as-is. Pick a metaphor that
   fits the topic, e.g. a subway/metro line, a build checklist on a clipboard, a progress bar that fills like an
   install, a folder tree, game levels, a recipe card, a staircase, a delivery/shipping tracker, a terminal log,
   a map with pins, cards stacking into a deck. Callbacks and the recap must use the same new metaphor.
3. **Shots.** Do not copy the previous video's shot plan or kind order. Write new kinds (or heavily re-skin old ones)
   for the topic's own visual metaphors. Re-use from `kinds/` only for neutral helpers (pills, frame chrome, text
   fitting), never a whole signature scene from an earlier video.
4. **Zooms and camera.** Vary how we move into the footage: push-in to a target, slow drift, split screen,
   picture-in-picture, a magnifier/lens on a line of code, cursor-follow, a rack from the full window to a detail,
   a step-by-step "spotlight" dim. No single zoom style more than ~3 times in a video.
5. **Transitions between chapters.** Invent a chapter transition tied to the roadmap metaphor (the train arrives at
   the next station, the checklist item ticks and slides up, the bar fills to the next notch...).

## Mandatory creative step before writing `shots.py`
Write `videos/<slug>/CREATIVE_BRIEF.md` and show it to the creator in chat (short) before building:
- **Big idea:** one sentence - the visual metaphor of this video and why it fits the topic.
- **Cold open:** what the first 5-10 s show (must differ from every entry in the log below).
- **Roadmap form:** the metaphor, how the intro, callbacks and recap look.
- **Signature shots:** 3-5 new shots that exist only in this video.
- **Camera palette:** the zoom/movement styles used and roughly where.
- **Chapter transition:** how we move from one step to the next.
- **Morph chain:** what the hero object becomes at every scene change (`docs/11_morph_transitions_rule.md`).
- **Avoid list:** copy the previous videos' openers, roadmaps and signature shots from the log and confirm none repeat.

## Repetition checks (add to the preview gate)
- No kind used twice in a row (screen-recording runs with `cont=True` excepted).
- No single non-recording kind used more than ~4 times in the whole video.
- Opener, roadmap form and chapter transition are not in the log below.
- At least 3 brand-new kinds were written for this video.

## Creative log (append one line per finished video - never reuse what is listed)
| Video | Cold open | Roadmap form | Signature shots |
|---|---|---|---|
| Proton (8:26) | scan / ad-profile feed, "leave Big Tech" kinetic words, juggling 5 apps, bills | wavy dotted sine path, 6 numbered nodes, gold progress line, chips panel, green checks, recap + CTA card | orbit of logos around a shield, cipher scramble, lock cards, versus, counter |
| Doory (7:06) | Canva-style paywall tag snaps open, feature tiles, "No paid plan" stickers, Doory wordmark built from letters | Design LAYERS panel: 6 locked layers unlock one by one and each drops an element onto a SUMMER SALE poster; camera dives into the layer thumbnail for the step title; recap = all layers visible + finished poster | coffee loader, Guest/Admin doors, empty template shelves, deal-out template cards, 3D layer stack, live resize, token keycard, Claude building the poster piece by piece |
| Luna Translator (6:24) | breathing voice waveform drops split-flap caption chips flipping EN -> AR/FR/DE and folding into a gold crescent | Subtitle CAPTION TRACK timeline: 5 cue blocks (00:01-00:05) + scrubbing gold playhead; callbacks expand cue into bilingual STEP 0n/05 card; recap renders finished .srt file | waveform, flipcap, cuetrack, samplestamp watermark peel, quotagauge "free quota only" switch, disappearing-ink API key (shown once), 5 physical .env switches, bilingual EN-AR translation beam, 30-day share-link ticket |
| Canva Cora (6:56) | one paper order ticket slides onto a steel rail, bell dings, real deck / posts / website fan out of it like plates from a pass-through, gold "NEW AI" stamp on a big Cora ticket | café ORDER RAIL: 6 paper tickets clipped on a steel rail; callbacks drift the rail and the next ticket flips into the step title card; done tickets get a gold SERVED stamp; recap = every ticket stamped as its line is spoken, caption card under the rail; CTA = "NEXT ORDER #07" ticket | bike gear lever (Standard/Premium/Ultra), WHAT/WHO/SAY/VIBE recipe card, 80/20 torn ticket, progress bar bending into a U-turn, café menu board of formats, DONE x3 served plates, flyer to menu card flip, app plug-in threads, laptop lid closing while a cloud keeps working, AI-features switch flipping OFF |
| WizTree (1:54, SHORT) | overstuffed yellow suitcase whose lid bounces and won't close on coloured blocks, red C: bar at 82.5% beside it | 3 LUGGAGE TAGS hanging on a rail: the rail slides in, tags swing, the active one gets a gold edge, finished ones a green check | the real WizTree map dropping into an open suitcase, 6 GB vs 47.5 MB blocks drawn to true scale, twin files flipping to show different insides, Recycle Bin handing the file back, barrier tape over the Windows / Program Files folders, with / without permission race bars |
