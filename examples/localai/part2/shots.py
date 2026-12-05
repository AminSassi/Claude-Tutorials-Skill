# Local AI tutorial, Part 2 (timeline 97.68s - 202.20s, frames 2442-5055 @ 25 fps): Step 1 install Ollama + Step 2 download the brain.
# Every "at" is copied from audio/words.json. Terminal commands are animated terminals (the real ones show the username
# and the 1.5b model); everything else on screen is real footage where it exists.
import sys, pathlib
_HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(_HERE.parents[1] / "kinds"))
VOICE = "voice.wav"
END_AT = 2613 / 25

ROAD = ["Install Ollama", "Download the AI brain", "The Windows fix", "Set up Open WebUI", "Talk with your voice", "Cut the internet"]
ROADSUB = ["free installer · ollama.com", "Qwen 2.5 model", "one line: mkdir C:\\tmp", "ChatGPT-style screen", "Whisper, runs locally", "prove it still works"]

SECTIONS = [("Step one, install", "s1_install"), ("When it's done, an", "s2_apps"), ("Step two, download", "s3_brain"),
            ("When you see send", "s4_test")]

WEB = dict(cw=1600, ch=726, width=1440, top=170)
TERMW = dict(cw=1400, ch=790, width=1300, top=190, label="Command Prompt  ·  ollama")

SHOTS = [
    # ---- STEP 1: install Ollama
    dict(at="Step one, install Olama", kind="road", act=0, checks=True, chips=[("ollama.com", "olama")]),
    dict(at="Open your browser and", kind="frame", src="rec/p2_home.mp4", **WEB, label="ollama.com",
         chips=[("Open your browser", "browser", "", "globe"), ("ollama.com", "com", "pu", None)]),
    dict(at="Click download, then", kind="frame", src="rec/p2_dlpage.mp4", **WEB, label="ollama.com/download",
         marks=[(1252, 14, 104, 34, "click", .9), (712, 254, 84, 30, "windows"), (690, 352, 112, 28, "windows")],
         chips=[("Download", "download", "", "download"), ("Windows", "windows", "pu", None)]),
    dict(at="The file is about", kind="cards", items=[dict(big="2 GB", t="OllamaSetup.exe", s="about two gigabytes")],
         cw=620, pills=[("Give it a few minutes", "few", "gd", "clock")]),
    dict(at="Once it's downloaded", kind="folder", fcue="downloads", ccue="double",
         pills=[("Double-click Ollama Setup", "double", "gd", None)]),
    dict(at="If Windows asks for", kind="dialog", title="User Account Control", icon="shield",
         msg="Do you want to allow this app to make changes to your device?", sub="Ollama Setup", btns=["Yes", "No"], hl=0, hcue="yes"),
    dict(at="Then click install", kind="frame", src="rec/p2_install.mp4", cw=1200, ch=884, width=800, top=180, label="Setup  ·  Ollama",
         chips=[("Install", "install", "", None), ("Let the bar fill up", "bar", "gd", None)]),
    dict(at="When it's done, an", kind="frame", src="rec/p2_apps.mp4", cw=1100, ch=852, width=740, top=200, label="Ollama  ·  Apps",
         chips=[("A page called Apps", "apps", "", None), ("Buttons for coding tools", "coding", "", "code")]),
    dict(at="Olama can even plug", kind="frame", src="rec/p2_apps.mp4", cw=1100, ch=852, width=740, top=200, label="Ollama  ·  Apps",
         cont=True, mstart=6.06, chips=[("Plugs into tools like these", "plug", "", None), ("Today: keep it simple", "simple", "gd", None)]),
    dict(at="Just close the window", kind="taskbar", ccue="close", lcue="llama",
         pills=[("Runs quietly in the background", "background", "", None), ("Your AI engine, ready", "ready", "gd", None)]),
    # ---- STEP 2: download the AI brain
    dict(at="Step two, download the", kind="road", act=1, checks=True, chips=[("Qwen 2.5", "brain")]),
    dict(at="The engine needs a", kind="cards", join="plus",
         items=[dict(k="ollama", t="Engine", s="Ollama", cue="engine"), dict(k="brain", t="Model", s="the brain", cue="model", st="gd", xcue="brain")]),
    dict(at="Press the Windows key", kind="frame", src="rec/p2_start.mp4", cw=1100, ch=926, width=620, top=200, label="Windows search",
         chips=[("Windows key", "windows", "", None), ("cmd", "cmd", "pu", "term"), ("Enter", "enter", "", "enter")]),
    dict(at="This black window is", kind="frame", src="rec/p2_cmdwin.mp4", cw=1400, ch=792, width=1200, top=190, label="Command Prompt",
         chips=[("The terminal", "terminal", "pu", "term"), ("Only a few commands", "few", "gd", None)]),
    dict(at="Type olama run qwen", kind="cmd", lines=[("ollama run qwen2.5:7b", "olama", "cmd")],
         pills=[("Press Enter", "enter", "", "enter")]),
    dict(at="Olama starts pulling the", kind="cmd", lines=[("ollama run qwen2.5:7b", None, "cmd0"), ("pulling manifest", "pulling", "out"),
                                                       ("pulling model|4.7 GB", "4", "bar")],
         pills=[("About 4.7 gigabytes", "gigabytes", "gd", "download")]),
    dict(at="Qwen 2 .5 is a", kind="cards", items=[dict(k="brain", t="Qwen 2.5 · 7B", s="strong · free", cue="qwen"),
                                                   dict(k="gpu", t="8 GB video memory", s="graphics card, or more", cue="graphics", st="ok", xcue="memory")],
         pills=[("Runs smoothly", "smoothly", "gn", "check")]),
    dict(at="If your PC is older", kind="cmd", lines=[("ollama run qwen2.5:1.5b", "older", "cmd")],
         pills=[("Older PC · no graphics card", None, "", None), ("Only 1 GB", "gigabyte", "gd", "download"), ("Lighter", "lighter", "", None), ("Simpler answers", "simpler", "", None)]),
    dict(at="When you see send", kind="frame", src="rec/p2_sendmsg.mp4", **TERMW, zoom=(1.7, 330, 70, None),
         chips=[("\"Send a message\" = ready", "ready", "gd", "check")]),
    dict(at="Let's test it", kind="frame", src="rec/p2_type.mp4", **TERMW, cont=True, zoom=(1.7, 330, 70, None),
         chips=[("A short poem about coffee", "coffee", "pu", "chat")]),
    dict(at="And there it is", kind="frame", src="rec/p2_poem.mp4", **TERMW, cont=True, zoom=(1.3, 420, 260, None),
         chips=[("Answering on your own machine", "machine", "gd", "monitor")]),
    dict(at="To leave the chat", kind="cmd", lines=[("/bye", "leave", "chat"), ("", None, "cmd0")],
         pills=[("It works", "works", "gn", "check")]),
    dict(at="But let's be honest", kind="cards", join="arrow",
         items=[dict(k="term", t="Black window", s="works, not pretty", st="dim"), dict(k="owui", t="Chat screen", s="Open WebUI · next", cue="fix", st="gd", xcue="fix")]),
]

import proton_kinds  # noqa: E402,F401
import p2_kinds      # noqa: E402,F401
import ai_kinds      # noqa: E402,F401
import ai2_kinds     # noqa: E402,F401
