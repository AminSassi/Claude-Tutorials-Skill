# Prompt templates

## Start a new tutorial (pre-production: script + recording guide + thumbnails)
Pick the format first (`docs/06_formats_short_long.md`), then follow **`docs/10_value_over_features_rule.md`** (CRITICAL: big practical profit for the viewer — real workflows & stealable tricks, mention features fast inside the action, never boring feature tours), **`docs/09_spontaneous_script_rule.md`** (CRITICAL: spontaneous, casual, human-sounding voiceover — contractions, punchy reactions, zero formal AI-speak, never read raw URLs character-by-character), and **`docs/08_thumbnail_system.md`** (inspect `docs/thumbnails/*.jpg` first and generate 2 verified `1920x1080` `< 2 MB` thumbnails in our Dark 3D Frosted-Glass / Dark Neon Studio & Creamy Gold styles — never flat pasted desktop screenshots):
- **BOTH formats: create `Desktop\<Tool> Tutorial\` first and put everything in it** (voiceover, script, fact sheet, README OBS guide, thumbnail prompts + logo, metadata draft). Full list: SKILL.md Step 0.2. Claude makes the demo files and does all the recording prep; the README never gives the creator a "BEFORE YOU START" list.
- SHORT ~2 min: 300-360 words, 3 steps, 1 ElevenLabs block (1 part).
- LONG 7-8 min: 1,150-1,350 words, 5-6 step roadmap, ONE paste-ready VOICEOVER_FULL.txt (no "Part" headings; I split it into 4 parts myself after transcription). Ship the README OBS step-by-step recording guide in Desktop\<Tool> Tutorial\ with it.

Use the ytb-edit-kit 4-6 short screen recordings checklist (SHORT: 2-3 clips). Record each part's VO as one MP3 and drop it on Audio 1 back-to-back.

## Build one part (paste per part)
```
Continue in my open Premiere Pro project (<path>.prproj).
Part <N> of the voiceover is on Audio 1 from <T0>s to <T1>s (<voice mp3 path>).
Raw screen recordings: <paths> (or: none - 100% motion graphics).
Official assets: <folder>. Facts: <fact sheet>.

Follow the Claude-Tutorials-Skill (SKILL.md) and its CRITICAL creativity rule (docs/07_creativity_rule.md:
new opener, new roadmap form, new signature shots/zooms - same clean style; show me CREATIVE_BRIEF.md first): transcribe + verify timing, audit and clean the recordings
(crop chrome, blur personal data), build word-locked Creamy Gold motion graphics + framed recordings,
preview gate, one render, QA the encode, cut scenes into Rendered_Scenes/Part<N>, place gaplessly on Video 1
from <T0>s to <T1>s in a "Part <N>" bin, export verification frames, save the project.

Make visuals look better.

Beat plan:
1. Roadmap callback (this video's own roadmap form) - Step <0n> <name> ("<first words>")
2. ...
```

## Final polish (last part)
```
Place <overlay.mp4> twice on Video 3 (mid-video ~<t>s and on "<outro line>"), Motion untouched,
Ultra Key key colour #00AF3D, Transparency 75, Pedestal 45. Verify 0 gaps 0..<end>s, nothing on Audio 2+,
export a frame while each overlay is on screen, save.
```
