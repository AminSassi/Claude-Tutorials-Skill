# Claude Tutorials Skill

A reusable skill for making **short (~2 min) and long (7-8 min) "Creamy Gold" motion-graphics YouTube tutorials** with Claude Code:
word-locked HTML/GSAP motion graphics (HyperFrames + ytb-edit-kit) blended with cleaned, privacy-blurred, framed screen
recordings, rendered frame-exact and placed gaplessly on Video 1 of a live Premiere Pro project through the Premiere MCP.

Built and proven on a full 8:26 Proton tutorial (4 parts, 89 shots, 23 scene clips, 0 gaps, keyed Subscribe overlays).
Second proof: a 7:03 Local AI tutorial (Ollama + Open WebUI + Whisper, 4 parts, 17 scene clips, 0 gaps, logo + 2 centred Subscribe cards).

## Start here
0. **`docs/11_morph_transitions_rule.md` - CRITICAL: every scene morphs into the next, never cut or hide.**
1. **`SKILL.md`** - the 10-step loop for building one part (the agent follows this).
2. **`docs/10_value_over_features_rule.md` - CRITICAL: give viewers big practical profit (real workflows & tricks) — mention features fast, never boring feature tours.**
3. **`docs/09_spontaneous_script_rule.md` - CRITICAL: write spontaneous, human-sounding scripts (never formal AI-speak).**
4. **`docs/08_thumbnail_system.md` + `docs/thumbnails/` - CRITICAL: our Dark 3D Frosted-Glass / Neon Studio & Creamy Gold thumbnail system (with visual references + copy-paste prompts).**
5. **`docs/07_creativity_rule.md` - CRITICAL: same clean style, but new opener, roadmap, shots and zooms every video.**
6. `docs/06_formats_short_long.md` - SHORT vs LONG: words, parts, roadmap, shots, overlays.
7. `docs/01_new_tutorial_prompt.md` - copy-paste prompts per part and for the final polish.
8. `docs/02_design_system.md` - colours, fonts, building blocks, layout rules.
9. `docs/03_kinds_reference.md` - every custom motion kind and its options.
10. `docs/05_lessons_learned.md` - the gotchas that cost time (read before starting).
11. `docs/04_case_study_proton.md` + `examples/proton/` - the real shot plans of the reference video.

## Layout
```
SKILL.md                     pipeline (Claude Code / Antigravity skill)
branding/                    bundled JustTheFix channel logo + green-screen Subscribe MP4 overlays (works on any PC)
kinds/                       reusable motion kinds: proton_kinds, p2-p4, ai/ai2, serein_kinds (road3/scard), mangayomi_kinds (frame2)
tools/                       setup_new_pc.py (1-cmd bootstrap), audit_recording, check_premiere_audio, mark_check, qa_preview, qa_render, cut_scenes
tools/premiere/              ExtendScript for Premiere MCP: inspect, import+place by ticks, overlay+Ultra Key, export frames, top-right logo
patches/                     one-line ytb-edit-kit patch (END_AT) + kit gotchas (auto-applied by tools/setup_new_pc.py)
examples/proton/partN/       shots.py + prep_recs.py of the 8:26 LONG reference video
examples/localai/            shots.py per part + prep scripts of the 7:03 Local AI LONG tutorial
examples/luna/               CREATIVE_BRIEF.md of the 6:24 Luna Translator LONG tutorial ("The Caption Track" metaphor)
examples/short_appinstaller/ prep_recs.py + appinstaller_kinds.py + shots.py of a complete ~2:40 SHORT tutorial
docs/                        design system (+ design.json), thumbnail system, spontaneous script rule, creativity rule, kinds reference
docs/thumbnails/             compact 16:9 visual reference thumbnails (Dark 3D Glass, Dark Neon Beam, Creamy Gold)
```

## Requirements
Windows, Premiere Pro + Premiere MCP, Python 3.12 (faster-whisper, numpy, Pillow), Node 22, FFmpeg **with ffprobe**,
[ytb-edit-kit](https://github.com/Mohcen56/ytb-edit-kit) (MIT) with the `END_AT` patch, HyperFrames 0.8.226 via npx.

## First-time setup on a new PC (1 command)
1. Clone this repository anywhere (or directly into `~/.claude/skills/claude-tutorials/` for Claude Code):
   ```bash
   git clone https://github.com/AminSassi/Claude-Tutorials-Skill.git
   cd Claude-Tutorials-Skill
   python tools/setup_new_pc.py
   ```
2. `setup_new_pc.py` automatically clones `Mohcen56/ytb-edit-kit`, installs our Creamy Gold `docs/design.json` into `ytb-edit-kit/brand/design.json` (so it never falls back to dark neutral mode), patches `tools/edit_kit/build.py` with `END_AT`, syncs all `kinds/*.py` into `ytb-edit-kit/videos/_shared_kinds/`, and verifies Python (`faster-whisper`, `Pillow`, `numpy`), Node 22, FFmpeg + `ffprobe`, and the bundled `branding/` assets.

Raw tutorial media (per-video voiceovers, raw OBS recordings, rendered MP4s) stays local - see `.gitignore`. Channel `branding/` and `docs/thumbnails/` references ARE committed so every PC has the full look immediately.
