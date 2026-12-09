# Luna Translator - Creative Brief

Style: Creamy Gold (same clean palette, type and framing). Everything below is new for this video, checked against the creative log (Proton: sine-path roadmap; Doory: layers-panel roadmap).

## Concept: "The Caption Track"
The whole video is built like a subtitle editor. Speech becomes captions, captions become translations. Each step is a caption cue on a timeline.

- **Cold open:** a voice waveform breathes in the middle of the frame. The narrator's words fall out of it as caption chips, and each chip flips, split-flap style, into Arabic, then French, then German, settling on bilingual English + Arabic. The Luna logo appears as the waveform folds into a crescent.
- **Roadmap form:** a subtitle timeline. One track, five cue blocks (00:01 to 00:05), and a gold playhead. Intro: the cues drop onto the track one by one, each with its English label and the Arabic translation under it, right to left.
  - **Callback per step:** the playhead scrubs to the next cue. The cue expands into a big bilingual caption card, "STEP 0n / 05" with the step name, then slides off as the footage comes in.
  - **Recap:** the track renders out as a finished .srt file, five cues with timestamps and both languages.
- **Signature shots (new kinds):**
  1. `waveform` - live audio wave that drives caption chips.
  2. `flipcap` - split-flap caption that flips between languages.
  3. `cuetrack` - the subtitle timeline roadmap (intro / act / recap).
  4. `samplestamp` - "SAMPLE" watermark stamped over demo-mode captions, then peeled away for real mode.
  5. `quotagauge` - free-quota fuel gauge with a "stop at zero" switch (free quota only).
  6. `onceink` - the API key appears and fades like disappearing ink: "shown once".
  7. `envswitch` - the five .env lines as physical switches flipping from demo to real.
  8. `bilingual` - English captions left, Arabic right, linked by a translation beam; voice bars under the Arabic.
  9. `sharelink` - a link ticket with a 30-day countdown and a revoke scissor.
- **Camera palette:**
  - Slow push-ins on the terminal (password reveal).
  - A whip-pan between the English and Arabic panes for the live demo.
  - A rack-focus blur on the Model Studio region menu ("Singapore").
  - A 3D card turn for the share link.
- **Chapter transition:** a playhead scrub along the cue track (never the layers dive or the path travel).
- **CTA:** the Subscribe word flips through several languages and lands on English.

## Footage
- Docker step: reuse the privacy-checked Doory Docker clips (docs page, installer, terms, welcome, engine running), framed differently.
- VO is the ORIGINAL script, unchanged (Alibaba key path).
- Take 1: GitHub to Luna demo mode, plus extra Settings and History shots of the local UI.
- Take 2: .env edit (3 lines changed, key lines left empty; I add a blurred placeholder key overlay), Ctrl+S, start command. Cut any error.
- Take 3: real English to Arabic in the official web app (simultrans.vuilabs.ai), used for the "Look at this" live moment.
- Motion graphics only (no recording): Part 3 first half, the Alibaba Model Studio steps (Singapore region, activate, free quota only, create API key, shown once, workspace ID llm-). Built as clean schematic cards using only labels from Alibaba's docs; obviously placeholder key (sk-•••• blurred), never a real-looking value. Also Part 4 "choose Qwen LiveTranslate", WAV input, history/export/share link, conversation mode: animated on top of Take 1 Settings/History footage.
- Optional audio: a few seconds of the translated Arabic voice from Take 3, on its own audio track under the VO. The VO itself is never edited.

## Privacy
Blur the Alibaba account name and email, the API key, most of the workspace ID, the Luna password, and anything in My_Values.txt. Never show the signup, card or phone screens, OBS, the taskbar, the bookmarks bar or the script window.
