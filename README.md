# Claude Tutorials Skill

A reusable skill for making **short (~2 min) and long (7-8 min) "Creamy Gold" motion-graphics YouTube tutorials** with Claude Code:
word-locked HTML/GSAP motion graphics (HyperFrames + ytb-edit-kit) blended with cleaned, privacy-blurred, framed screen
recordings, rendered frame-exact and placed gaplessly on Video 1 of a live Premiere Pro project through the Premiere MCP.

Built and proven on a full 8:26 Proton tutorial (4 parts, 89 shots, 23 scene clips, 0 gaps, keyed Subscribe overlays).
Second proof: a 7:03 Local AI tutorial (Ollama + Open WebUI + Whisper, 4 parts, 17 scene clips, 0 gaps, logo + 2 centred Subscribe cards).

## Start here
1. **`SKILL.md`** - the 10-step loop for building one part (the agent follows this).
2. **`docs/09_spontaneous_script_rule.md` - CRITICAL: write spontaneous, human-sounding scripts (never formal AI-speak).**
3. **`docs/08_thumbnail_system.md` + `docs/thumbnails/` - CRITICAL: our Dark 3D Frosted-Glass / Neon Studio & Creamy Gold thumbnail system (with visual references + copy-paste prompts).**
4. **`docs/07_creativity_rule.md` - CRITICAL: same clean style, but new opener, roadmap, shots and zooms every video.**
5. `docs/06_formats_short_long.md` - SHORT vs LONG: words, parts, roadmap, shots, overlays.
6. `docs/01_new_tutorial_prompt.md` - copy-paste prompts per part and for the final polish.
7. `docs/02_design_system.md` - colours, fonts, building blocks, layout rules.
8. `docs/03_kinds_reference.md` - every custom motion kind and its options.
9. `docs/05_lessons_learned.md` - the gotchas that cost time (read before starting).
10. `docs/04_case_study_proton.md` + `examples/proton/` - the real shot plans of the reference video.

## Layout
```
SKILL.md                     pipeline (Claude Code skill)
kinds/                       custom motion kinds (proton_kinds -> p2 -> p3 -> p4)
tools/                       audit_recording, check_premiere_audio, prep_recs_template, qa_preview, qa_render, cut_scenes
tools/premiere/              ExtendScript for the Premiere MCP: inspect, import+place by ticks, overlay+Ultra Key, export frames
patches/                     one-line ytb-edit-kit patch (END_AT) + kit gotchas
examples/proton/partN/       shots.py + prep_recs.py of the reference video
examples/localai/            shots.py per part + prep scripts of the Local AI tutorial (kinds/ai_kinds.py, ai2_kinds.py)
docs/                        design system, thumbnail system, spontaneous script rule, creativity rule, kinds reference, prompts, lessons
docs/thumbnails/             compact 16:9 visual reference thumbnails (Dark 3D Glass, Dark Neon Beam, Creamy Gold)
```

## Requirements
Windows, Premiere Pro + Premiere MCP, Python 3.12 (faster-whisper, numpy, Pillow), Node 22, FFmpeg **with ffprobe**,
[ytb-edit-kit](https://github.com/Mohcen56/ytb-edit-kit) (MIT) with the `END_AT` patch, HyperFrames 0.8.226 via npx.

## Install as a Claude Code skill
Copy (or clone) this repo to `~/.claude/skills/claude-tutorials/` - Claude Code picks up `SKILL.md` automatically.
Put the `kinds/*.py` next to each video's `shots.py`, or keep the `sys.path` lines used in `examples/`.

Media (voiceovers, recordings, renders, logos) is intentionally not in the repo - see `.gitignore`.
