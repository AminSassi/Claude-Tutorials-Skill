# Local AI tutorial, Part 1 (timeline 0.00s - 97.68s, frames 0-2442 @ 25 fps): hook -> why local -> 3 tools -> 6-step roadmap.
# Every "at" is copied from audio/words.json (VO slice of the single ElevenLabs file; Audio is never re-timed).
import os, sys, pathlib
_HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(_HERE.parents[1] / "kinds"))
VOICE = "voice.wav"
END_AT = 2442 / 25          # part ends on frame 2442 = Part 2's first frame

ROAD = ["Install Ollama", "Download the AI brain", "The Windows fix", "Set up Open WebUI", "Talk with your voice", "Cut the internet"]
ROADSUB = ["free installer · ollama.com", "Qwen 2.5 model", "one line: mkdir C:\\tmp", "ChatGPT-style screen", "Whisper, runs locally", "prove it still works"]

SECTIONS = [("This AI is answering", "s1_hook"), ("No subscription", "s2_why_local"), ("Today, I'll show", "s3_promise"),
            ("We're using three tools", "s4_tools"), ("Here's the plan", "s5_roadmap")]

WEB = dict(cw=1600, ch=726, width=1440, top=170, label="localhost:8080  ·  Open WebUI")
TRAY = dict(cw=1120, ch=184, width=1120, top=380, label="Windows taskbar  ·  network")

SHOTS = [
    # 1 · HOOK: offline proof
    dict(at="This AI is answering", kind="frame", src="rec/h1_answer.mp4", **WEB, zoom=(1.8, 920, 175, "right"),
         chips=[("Answering right now", "answering", "pu", "chat"), ("No internet", "internet", "rd", "wifioff")]),
    dict(at="Look, airplane mode", kind="frame", src="rec/h2_tray.mp4", **TRAY, marks=[(520, 28, 124, 124, "airplane")],
         chips=[("Offline", "airplane", "rd", "wifioff")]),
    dict(at="No Wi -Fi, no cable", kind="nonet"),
    dict(at="And it still writes", kind="frame", src="rec/h3_answer.mp4", **WEB, zoom=(1.8, 920, 190, None),
         chips=[("Writes", "writes", "", "doc"), ("Explains", "explains", "", "chat"), ("Listens to your voice", "listens", "pu", "mic")]),
    # 2 · WHY LOCAL
    dict(at="No subscription", kind="nos"),
    dict(at="It runs entirely", kind="pc0"),
    dict(at="When you type into", kind="travel"),
    dict(at="Here, they never leave", kind="travel", mode="desk"),
    # 3 · PROMISE
    dict(at="Today, I'll show", kind="words", lines=[["FROM"], ["ABSOLUTE", "ZERO"]], gold={"ZERO"}, size=170),
    dict(at="Even if you've never", kind="termnew"),
    dict(at="By the end of this video", kind="frame", src="rec/o1_poem.mp4", **WEB,
         chips=[("Your own private assistant", "private", "pu", "lock")]),
    dict(at="with a clean chat screen", kind="frame", src="rec/o1_poem.mp4", **WEB, cont=True, mstart=4.52, zoom=(1.7, 620, 290, "clean"),
         chips=[("Clean chat screen", "clean", "", "chat"), ("Voice input", "voice", "", "mic"), ("100% offline", "offline", "gd", "wifioff")]),
    # 4 · THREE TOOLS
    dict(at="We're using three tools", kind="tools3"),
    dict(at="All three are free", kind="free3"),
    dict(at="No hidden fees", kind="nofees"),
    # 5 · 6-STEP ROADMAP
    dict(at="Here's the plan", kind="road", mode="intro"),
    dict(at="Step one, install", kind="road", act=0, chips=[("ollama.com", "install")]),
    dict(at="Step two, download", kind="road", act=1, chips=[("About 4.7 GB", "brain")]),
    dict(at="Step three, a quick", kind="road", act=2, chips=[("Saves you from a crash", "saves")]),
    dict(at="Step four, set up", kind="road", act=3, chips=[("localhost:8080", "up")]),
    dict(at="Step five, talk", kind="road", act=4, chips=[("Microphone input", "voice")]),
    dict(at="And step six", kind="road", act=5, chips=[("The fun part", "fun"), ("Prove it still works", "prove")]),
    dict(at="One quick note", kind="wifion"),
]

import proton_kinds  # noqa: E402,F401  roadmap, pills, cards + CSS
import p2_kinds      # noqa: E402,F401  framed screen window
import ai_kinds      # noqa: E402,F401  this video's kinds + re-skin
