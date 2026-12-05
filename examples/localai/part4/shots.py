# Local AI tutorial, Part 4 (timeline 311.08s - 423.28s, frames 7777-10582 @ 25 fps): Step 5 voice + Step 6 offline + uses + recap + outro.
# "at" phrases copied from audio/words.json. Real footage: new chat, mic permission, recording, processing, transcribed words,
# tray network icon flip, offline question + answer. No airplane-mode toggle exists in the recording (tray "no internet" icon instead).
import sys, pathlib
_HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(_HERE.parents[1] / "kinds"))
VOICE = "voice.wav"
END_AT = 2805 / 25

ROAD = ["Install Ollama", "Download the AI brain", "The Windows fix", "Set up Open WebUI", "Talk with your voice", "Cut the internet"]
ROADSUB = ["free installer · ollama.com", "Qwen 2.5 model", "one line: mkdir C:\\tmp", "ChatGPT-style screen", "Whisper, runs locally", "prove it still works"]

SECTIONS = [("Step 5. Talk to", "s1_voice"), ("Step 6. Cut", "s2_offline"), ("This AI lives on", "s3_uses"), ("Quick recap. We", "s4_outro")]

VC = dict(cw=1400, ch=436, width=1400, top=300, label="localhost:8080  ·  Open WebUI")
WEB = dict(cw=1600, ch=726, width=1440, top=170, label="localhost:8080  ·  Open WebUI")

SHOTS = [
    # ---- STEP 5: voice
    dict(at="Step 5. Talk to", kind="road", act=4, checks=True, chips=[("Whisper", "voice")]),
    dict(at="Good news! There's nothing", kind="cards",
         items=[dict(k="check", t="Nothing to set up", s="good news"),
                dict(k="mic", t="Voice input", s="built in", cue="voice"),
                dict(k="monitor", t="Runs locally", s="with Whisper", cue="locally", st="gd", xcue="whisper")]),
    dict(at="Click new chat. Then", kind="frame", src="rec/p4_newchat.mp4", **VC, marks=[(1150, 196, 54, 54, "microphone")],
         chips=[("New chat", "new", "", None), ("The little microphone", "microphone", "pu", "mic")]),
    dict(at="If your browser asks", kind="frame", src="rec/p4_allow.mp4", cw=1100, ch=614, width=900, top=200, label="Microphone access",
         marks=[(58, 278, 362, 50, "access", 1.4)], chips=[("Click Allow", "allow", "gd", "check")]),
    dict(at="Ask your question out", kind="frame", src="rec/p4_rec.mp4", **VC, marks=[(1208, 168, 58, 58, "stop")],
         chips=[("Ask out loud", "loud", "", "mic"), ("Then click stop", "stop", "pu", None)]),
    dict(at="The first time, whisper", kind="frame", src="rec/p4_proc.mp4", **VC,
         chips=[("Whisper downloads a small voice model", "voice", "", "download"), ("A few seconds", "few", "gd", "clock")]),
    dict(at="And there are my", kind="frame", src="rec/p4_words.mp4", **VC, marks=[(18, 140, 640, 54, "words")],
         chips=[("My words, typed out", "typed", "gd", "check")]),
    dict(at="Press enter, and the", kind="owchat", q="Hello, can you hear me?", qcue="press", acue="answers",
         pills=[("The AI answers", "answers", "gd", None)]),
    dict(at="Do this test once", kind="cards", join="arrow",
         items=[dict(k="globe", t="Test once online", s="first time only"),
                dict(k="mic", t="Voice model saved", s="on your PC", cue="saved", st="ok", xcue="pc")]),
    # ---- STEP 6: cut the internet
    dict(at="Step 6. Cut", kind="road", act=5, checks=True, chips=[("Moment of truth", "internet")]),
    dict(at="This is the moment", kind="words", lines=[["MOMENT", "OF"], ["TRUTH"]], gold={"TRUTH"}, size=170),
    dict(at="Click the Wi -Fi", kind="frame", src="rec/h2_tray.mp4", cw=1120, ch=184, width=1120, top=380, label="Taskbar  ·  by the clock",
         chips=[("Network icon by the clock", "clock", "", "wifi"), ("Internet off", "airplane", "gd", None)]),
    dict(at="No Wi -Fi, no", kind="cards",
         items=[dict(k="wifi", t="No Wi-Fi", s="off", st="x", xcue="internet"),
                dict(k="globe", t="No internet", s="disconnected", cue="internet", st="x", xcue="nothing"),
                dict(k="x", t="Nothing", s="fully offline", cue="nothing", st="gd", xcue="back")]),
    dict(at="Now, back to the", kind="frame", src="rec/p4_ask.mp4", **WEB, zoom=(1.9, 900, 330, None),
         chips=[("Something harder", "harder", "pu", "chat")]),
    dict(at="and it answers.", kind="frame", src="rec/p4_ans.mp4", **WEB, cont=True, zoom=(1.7, 900, 140, None),
         chips=[("It answers, offline", "answers", "gn", "check")]),
    dict(at="Let's try the voice", kind="cards", cw=620,
         items=[dict(k="mic", t="Voice still works", s="offline too", st="ok", xcue="works")]),
    dict(at="No internet, no subscription,", kind="cards",
         items=[dict(k="globe", t="No internet", s="needed", st="ok", xcue="internet"),
                dict(k="coin", t="No subscription", s="free", cue="subscription", st="ok", xcue="subscription"),
                dict(k="eye", t="No one reading", s="your chats", cue="reading", st="ok", xcue="chats")]),
    # ---- what to use it for
    dict(at="This AI lives on", kind="cards", cw=620,
         items=[dict(k="monitor", t="Lives on my computer", s="this AI", st="gd", xcue="computer")],
         pills=[("So what can you do with it?", "actually", "", "help")]),
    dict(at="Draft emails, summarize long", kind="cards", cw=300, ch=380, gap=36,
         items=[dict(k="comment", t="Draft emails", cue="draft"), dict(k="file", t="Summarize notes", cue="summarize"),
                dict(k="book", t="Homework help", cue="homework"), dict(k="bulb", t="Brainstorm ideas", cue="brainstorm"),
                dict(k="help", t="Explain things", cue="explain")]),
    dict(at="Private things too, like", kind="cards",
         items=[dict(k="heart", t="Your health", s="private questions"),
                dict(k="coin", t="Your money", s="private questions", cue="money"),
                dict(k="globe", t="A website", s="you'd never type it there", cue="website", st="x", xcue="website")],
         pills=[("Here, none of it leaves your computer", "none", "gd", None)]),
    # ---- recap + outro
    dict(at="Quick recap. We", kind="road", mode="recap", ats=["installed", "downloaded", "fixed", "set", "added", "proved"]),
    dict(at="And starting it again", kind="cards", cw=620,
         items=[dict(k="ollama", t="Ollama", s="starts with Windows on its own", st="ok", xcue="own")],
         pills=[("Tomorrow: easy", "easy", "", None)]),
    dict(at="Just open the terminal,", kind="cmd", lines=[("open-webui serve", None, "cmd")],
         pills=[("Wait a minute", "wait", "", "clock"), ("localhost:8080", "localhost", "gd", "globe")]),
    dict(at="If this saved you", kind="cards", join="arrow",
         items=[dict(k="coin", t="Monthly subscription", s="saved", st="x", xcue="subscription"),
                dict(k="sub", t="Subscribe", s="more tutorials like this", cue="subscribe", st="gd", xcue="tutorials")]),
    dict(at="And tell me in", kind="cards", join="arrow",
         items=[dict(k="comment", t="The comments", s="tell me", cue="comments"),
                dict(k="brain", t="Which model next?", s="I'll test it", cue="model", st="gd", xcue="next")]),
    dict(at="See you in the", kind="words", lines=[["SEE", "YOU"], ["IN", "THE", "NEXT", "ONE"]], gold={"NEXT"}, size=150),
]

import proton_kinds  # noqa: E402,F401
import p2_kinds      # noqa: E402,F401
import ai_kinds      # noqa: E402,F401
import ai2_kinds     # noqa: E402,F401
