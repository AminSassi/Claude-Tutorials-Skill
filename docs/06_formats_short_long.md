# Formats - SHORT (~2 min) and LONG (7-8 min)

The client now orders two lengths. **Ask which one before anything else** (or read it from the brief), then use the
matching column everywhere: script, parts, roadmap, shot count, overlays. The pipeline (SKILL.md steps 1-10), the
Creamy Gold design system and every non-negotiable are identical for both.

| | SHORT tutorial | LONG tutorial |
|---|---|---|
| Final length | **~2:00** (1:45-2:15) | **7:00-8:00** |
| Script (VO ~165 wpm) | **300-360 words** | **1,150-1,350 words** |
| ElevenLabs blocks / Premiere parts | **1 part** (2 only if the VO comes in 2 blocks) | **4 parts**, ~1:45-2:00 each |
| Hook | 0-5 s, straight into the payoff visual | 0-20 s, proof shot + promise |
| Roadmap (`road`) | **3 steps** or none - see note below | **5-6 steps**: intro, callback per chapter, recap |
| Chapters (`SECTIONS`) | 3-4 compositions | 12-20 compositions (3-5 per part) |
| Word-locked shots | ~30-40 (2.5-3.5 s each, faster pace) | ~75-90 (2.5-4.5 s each) |
| Screen recordings | 2-3 short clips, only the decisive clicks | 4-6 recordings, full walkthrough of every step |
| Recap | one line + CTA card | roadmap recap (`mode="recap"`) + CTA |
| Subscribe card (Video 3, green screen, centred, 8.4 s) | **once**, on the outro line | **twice**: mid-video (~45-55 %) and on the outro "hit subscribe" line |
| Channel logo (Video 2, top-right, Scale 15, Opacity 62 %) | whole video | whole video |
| Partner / link banner | in the last 15 s | after the roadmap intro, again in the outro |

## Rules that change with the length
- **Short = one idea, zero padding.** Skip "why this matters" sections, background stories and second examples.
  Every line is either the hook, a step, or the CTA. No two-beat reveals where one will do.
- **Long = complete from zero.** The viewer must be able to follow with nothing installed: show the download page,
  the installer, first launch, every setting, and the "it works" proof. Long waits (downloads, installs) are cut or
  sped up in the edit, never skipped.
- Shot length scales with format: short tutorials stay at the low end (2.5-3.5 s), long ones may hold a recording
  up to 4.5 s, and a progressive reveal longer, as long as something new lands every ~2 s.
- Part math (long): `F0/F1` per part exactly as in SKILL.md; the 4 parts must butt together with 0 gaps over the whole
  7-8 min. Short with 1 part: `F0 = 0`, `F1 = round(T_end * fps)`.

## Roadmap note (kinds/proton_kinds.py `k_road`)
`k_road` is currently built for **exactly 6 nodes** (`range(6)`, the `NX/NY` node positions, `ROADK` logos and the
"6 parts on our roadmap" pill). For a long tutorial with 5 steps, or a short one with 3, generalise it to
`n = len(ROAD)` (space the nodes evenly along the wave, size the pill text from `n`) and preview it before use.
Until then, short tutorials open each chapter with a big step pill (`words` / a one-line step card) instead of the road.

## Script prompts (MUST follow `docs/10_value_over_features_rule.md` + `docs/09_spontaneous_script_rule.md` - big practical profit, fast feature mentions, spontaneous human tone)
- Short: "Write a spontaneous, casual, human-sounding ~2-minute (300-360 words) tutorial script per `docs/10_value_over_features_rule.md` and `docs/09_spontaneous_script_rule.md`: 5-second relatable hook, 3 high-value practical wins (mention features fast inside the action — zero boring feature tours), one-line recap + CTA. Contractions, punchy spoken reactions, zero corporate AI words, no character-by-character URLs. One ElevenLabs block + 2 thumbnails per `docs/08_thumbnail_system.md`."
- Long: "Write a spontaneous, casual, human-sounding 7-8 minute (1,150-1,350 words) tutorial script per `docs/10_value_over_features_rule.md` and `docs/09_spontaneous_script_rule.md`: 20-second hook with proof, 5-6 high-profit practical steps from zero (mention features fast inside real workflows, stealable setups, and money/quota-saving tricks — never drag out boring menu/feature lectures), recap + CTA. Split into 4 ElevenLabs blocks at chapter boundaries + 2 thumbnails per `docs/08_thumbnail_system.md`."
