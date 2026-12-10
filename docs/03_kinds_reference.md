# Custom motion kinds (`kinds/`)

Each kind is `f(s, t, e, d, I, W, P, R, fx, t0) -> (html, [gsap js])` registered into the kit's `kinds.NEW`.
`W("word", fallback)` = time of that spoken word inside the shot; `P(x)` = section-relative time; `I("id")` = unique id.
Import order matters: `proton_kinds` (Part 1) -> `p2_kinds` -> `p3_kinds` -> `p4_kinds` (each extends icons/CSS).
Rename/re-skin for a new brand by editing `LOGO`, `ROADK`, colours and copy - the mechanics are brand-agnostic.

## proton_kinds.py (core + Part 1)
| kind | what it animates | key options |
|---|---|---|
| `road` | 6-step wavy roadmap | `mode="intro"` (draw-on, nodes on "step", pill on "six"), `act=n, checks=True, chips=[(text, cue)]`, `mode="recap", ats=[cue x6], cta=<builder>`, `mode="cta"` |
| `scan` | 4 app cards get red scanning beams | cues in code: every/single/day, email/cloud/browser/ai, scanning |
| `feed` | scanned cards feed data dots into ad-profile / ML boxes | advertising, machine |
| `juggle` | 5 jittering app tiles + badges | switching, five, overwhelming |
| `bills` | stacked monthly bills + growing bar | separate, password, cloud, adds |
| `converge` | tiles fly into "5 -> 1" card | replace, 15 |
| `orbit` | CSS-3D orbit of 4 logos around a Swiss shield + chips | one, ecosystem, open, swiss, zero |
| `logobar` | big title + floating logo bar | walking |
| `origin` | 3D push-in: founded year card + map pin | 2014, scientists, cern, geneva |
| `count` | counter to 100,000,000+ over a crowd | 100, people |
| `versus` | big-tech vs brand comparison cards | venture, proton, non, strict |
| `cipher` | e-mail text scrambles to ciphertext + lock | end, zero, encryption |
| `lockcards` | "NOT EVEN X CAN READ" + 3 eye-off cards | emails, files, passwords |

## p2_kinds.py (screen window + Mail/VPN)
| kind | what | options |
|---|---|---|
| `frame` | **framed screen recording or still** | `src, cw, ch` (crop size), `width, top, label, still, cont`, `marks=[(x,y,w,h,cue[,hold])]` in crop px (measure on a full-res clip frame, verify with `tools/mark_check.py`), `zoom=(scale,cx,cy,cue)`, `chips=[(text,cue|None,cls,icon)]`, `callouts=[(text,cls,icon,x,y,"L"|"R",cue)]` |
| `trapped` | Gmail card fills then padlocks | |
| `easyswitch` | rows fly through a "migration tool" pill into the product | |
| `forward` | envelopes forwarded + encrypted into an inbox | |
| `e2e` / `zeroacc` | end-to-end path / zero-access lock on arrival | |
| `spypixel` | spy pixel + tracking link stripped | |
| `marketers` | tracker dashboard showing "unknown" | |
| `sendfile` | sensitive docs to a Gmail/Outlook user | |
| `vs2` | generic two-column comparison with x/check rows | `left=(title,[(cue,text)])`, `right=...`, `right_at`, `nth` |
| `stats` | two counters (servers / countries) | |
| `tech` | two feature cards + two chips | |
| `dns` | DNS blocker bouncing malware/ads/trackers before a page loads | |
| `hotel` | public Wi-Fi card + feature toggle | |
| `securecore` | 3D floor + multi-hop route with flags and moving packets | |

## p3_kinds.py (Pass/Drive)
`stealer` (infostealer grabs browser passwords), `vaultsync` (vault syncing to 6 platforms), `siteask` (site demands an
e-mail), `aliasflow` (site -> alias -> inbox, breach, 1-click OFF, spam dies at alias), `passfeat` (2FA codes cycling +
passkeys), `cloudscan` (metadata scanned in red), `ondevice` (files/names/folders -> ciphertext before upload),
`noai` (never read / never trains AI), `revoke` (share link toggled to Revoked).

## p4_kinds.py (pricing/mistakes/outro)
`freecard` ($0 / forever), `freeapps` (4 free apps with $0 badges), `separate` (paying-separately receipt with struck
total), `bundle` (4 logos -> one plan), `perks` (3 feature cards), `half` (two bars: separate vs < half),
`mistake1` (real address struck -> alias), `phrase` (12-word recovery phrase + offline), `support` (support has 0 keys,
reset disabled, lose both), `adtrack` (AI chatbot + ad-tracking tags), `lumocard` (product logo card),
`cta_card` (builder for `road mode="recap"`: partner-link CTA with two chips).

## serein_kinds.py & mangayomi_kinds.py (SHORT-tutorial helpers & `frame2`)
- `serein_kinds.py`: `road3` (3-node horizontal roadmap with `intro=True`, `act=0..2`, `mode="recap"` — re-skin or replace with a fresh metaphor per `07_creativity_rule.md`), `show(js, sel, at, P)` slide-up helper, `scard` (white rounded icon card + `.gold` border variant), `sbar` (progress/benchmark bars), `szero` (giant `0` stat card). Override `SK.slogo` with the tool's trimmed PNG mark.
- `mangayomi_kinds.py`: `frame2` — identical to `p2_kinds.frame`, except cues in `marks`, `chips`, `zoom`, and `callouts` accept **either** a spoken word string (`"detect"`) **or** an exact timeline `float` second (`137.4`), which prevents cue collisions when a word repeats. See `examples/short_appinstaller/shots.py`.

## Writing a new kind (pattern)
```python
def k_mykind(s, t, e, d, I, W, P, R, fx, t0):
    h = f'<div class="xcard" id="{I("c")}" style="left:560px;top:220px;width:800px;padding:40px">...</div>'
    js = [f'gsap.set("#{I("c")}",{{opacity:0}});tl.fromTo("#{I("c")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(t)});']
    at = W("cueword", t + 1.0); pop(js, "#" + I("chip"), at, P); fx(at, "pop")
    return h, js
K.NEW.update({"mykind": k_mykind})
```
Rules: first element by `t + 0.1`; every reveal on a cue word; never animate CSS `translate` you also set in style
(use gsap x/y); size from text; add CSS via `K.KIT_CSS += r''' ... '''`.
