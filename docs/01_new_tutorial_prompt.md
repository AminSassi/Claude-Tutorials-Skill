# Prompt templates

## Start a new tutorial (pre-production)
Use the ytb-edit-kit master prompt for the script (8-9 min, 1,350-1,550 words, 6-step roadmap, 4 ElevenLabs blocks)
and the 4-6 short screen recordings checklist. Record each part's VO as one MP3 and drop it on Audio 1 back-to-back.

## Build one part (paste per part)
```
Continue in my open Premiere Pro project (<path>.prproj).
Part <N> of the voiceover is on Audio 1 from <T0>s to <T1>s (<voice mp3 path>).
Raw screen recordings: <paths> (or: none - 100% motion graphics).
Official assets: <folder>. Facts: <fact sheet>.

Follow the Claude-Tutorials-Skill (SKILL.md): transcribe + verify timing, audit and clean the recordings
(crop chrome, blur personal data), build word-locked Creamy Gold motion graphics + framed recordings,
preview gate, one render, QA the encode, cut scenes into Rendered_Scenes/Part<N>, place gaplessly on Video 1
from <T0>s to <T1>s in a "Part <N>" bin, export verification frames, save the project.

Beat plan:
1. Roadmap callback - Step <0n> <name> ("<first words>")
2. ...
```

## Final polish (last part)
```
Place <overlay.mp4> twice on Video 3 (mid-video ~<t>s and on "<outro line>"), Motion untouched,
Ultra Key key colour #00AF3D, Transparency 75, Pedestal 45. Verify 0 gaps 0..<end>s, nothing on Audio 2+,
export a frame while each overlay is on screen, save.
```
