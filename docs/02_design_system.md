# Design system - "Creamy Gold" editorial (+ brand accent)

Tokens (also `docs/design.json`, the ytb-edit-kit `brand/design.json`):

| Token | Value | Use |
|---|---|---|
| Canvas | `#F5F4EE` + soft gold glow top-right | every frame background (never dark full-screen) |
| Card | `#FFFFFF`, radius 22-28 px, shadow `0 30px 70px rgba(31,30,29,.13), 0 0 0 1px rgba(31,30,29,.05)` | all content sits on floating cards |
| Ink | `#1F1E1D`; muted `#4A4945` `#73726C` `#A3A199` | text |
| Gold | `#F2C200` (deep `#E8B000`, text-gold `#B98500`, soft fill `#FBF0CC`) | **one** focal element per frame: progress line, highlight box, $0 badge, the key word |
| Brand accent | `#6D4AFF` (Proton purple, soft `#EEEAFF`) | encryption/privacy states, "good" product pills, active outlines |
| Signals | green `#16A34A` (soft `#DCFCE7`), red `#DC2626` (soft `#FEE2E2`) | check / cross, danger, scanning, breach |
| Fonts | Montserrat 900 titles, Montserrat 700-800 body, JetBrains Mono 600 labels/URLs/code | auto-downloaded as woff2 by the kit |

## Recurring building blocks (style references, NOT templates)
> The blocks below are how the Proton video looked. Keep their cleanliness, but per `07_creativity_rule.md` every new
> video invents its own opener, roadmap form, signature shots and zooms. Never paste these as-is into a new video.

- **Wavy 6-step roadmap** (`road`): dotted sine path, numbered nodes, gold progress line. Intro reveals the 6 steps,
  each chapter callback lights its node with the official logo + a detail panel with chips on cue words; done steps
  get green check badges (`checks=True`); the finale `mode="recap"` checks all six then shows the CTA card.
- **Pills** (`xpill`): self-sizing (inline-flex + padding) - `pu` purple, `gd` gold, `rd` red, `sm` small.
- **Framed screen window** (`frame`): white window chrome over cream, label in mono, gold highlight boxes on cue,
  optional chips row above, side callouts, smooth zoom to the exact target.
- **Kinetic words** (`words`): rare (2-3 per video), one gold word.
- **Explainer cards**: before/after (`versus`, `vs2`), flows with moving envelopes/packets, receipts, counters,
  ciphertext scramble, toggles.

## Layout rules
- Text at y <= 920 (player bar); keep the bottom-right corner (x>1268, y>836) clear where a Subscribe overlay will play.
- Size every box from its text; nothing overlaps (icons vs titles, tags vs roadmap labels).
- No empty canvas while the voice talks: the first element lands within ~0.2 s of the shot start.
- Real logos only (official logomarks; trim transparent padding - the Proton SVGs have huge margins, use trimmed PNGs).
