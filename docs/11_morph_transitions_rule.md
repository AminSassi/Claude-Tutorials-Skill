# CRITICAL - The whole video is ONE connected morph (creator rule, 26 Dec 2026)

Keep the same clean Apple style. What changes is how scenes connect: **never hide one scene and then show the next one.**
One object (the "hero") lives from the first second to the last and changes shape into every new scene.

Creator's example: the Mac-style window with the screen recording shrinks, turns into a ball or an icon, and then the
other items of the next scene appear from it.

## The rules
1. **One hero, always on screen.** At every scene change it morphs: position, size, corner radius and colour move together.
2. **No hard cuts, no fade to empty.** No moment with an empty background between two scenes.
3. **The next shape means something.** Window -> shield (a driver), window -> play button (start the test),
   ball -> score, ball -> chapter number. Not a random circle every time.
4. **Everything else is born from the hero** and goes back into it before the next morph. Nothing appears from nowhere.
   Big spoken titles may still come in word by word.
5. **Window to window:** the window resizes and the new picture covers the old one. No white flash in the middle.
6. **Splitting and joining are allowed:** one ball becomes two cards, two cards become one window again.
7. **Timing:** a morph takes about 0.8 s and starts on the spoken cue. Soft spring, very small overshoot, no bounce.
8. **The recording must stay readable.** Finish the morph before the click or text the viewer must see, and hold it.
9. **Vary the shapes.** Do not use window -> ball -> window at every change (see `07_creativity_rule.md`).
10. Logo and Subscribe card stay as they are. They are not part of the morph.

## Plan it before building
Add a **morph chain** to `CREATIVE_BRIEF.md`, one line per scene change:
`time | hero is | becomes | why this shape | what comes out of it`

## Check it (preview gate)
For every scene change, look at 5 frames: just before, +0.15 s, +0.3 s, +0.5 s and +0.8 s. The hero must be visible in
all five, with no leftovers from the old scene, no flash and no overlap with titles.

## Code
`tools/morph/morph.js`: `HERO([...states])` (the object), `WIN` (recording window), `BALL` (ball with icon), `CARD`,
and `EMIT(hero, {...})` (items that come out of the hero and go back in). It is driven by time, `seek(t)`, so the render
is frame-exact. It needs the helpers of the seek engine: `mix`, `cl`, `eio`, `add`, `EL`, `CL` (clips), `ic` (icons).
In HyperFrames/GSAP scenes, follow the same rules with one shared element across the shots.
