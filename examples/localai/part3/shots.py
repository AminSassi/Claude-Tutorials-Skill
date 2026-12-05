# Local AI tutorial, Part 3 (timeline 202.20s - 311.08s, frames 5055-7777 @ 25 fps): Step 3 the Windows fix + Step 4 Open WebUI.
# "at" phrases copied from audio/words.json. Commands = animated terminals (real ones show the username).
# Python installer, model picker and the chat answer are motion graphics (not in the recordings / would show gpt-4o + 1.5b).
import sys, pathlib
_HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(_HERE.parents[1] / "kinds"))
VOICE = "voice.wav"
END_AT = 2722 / 25

ROAD = ["Install Ollama", "Download the AI brain", "The Windows fix", "Set up Open WebUI", "Talk with your voice", "Cut the internet"]
ROADSUB = ["free installer · ollama.com", "Qwen 2.5 model", "one line: mkdir C:\\tmp", "ChatGPT-style screen", "Whisper, runs locally", "prove it still works"]

SECTIONS = [("Step 3. The Windows", "s1_python"), ("Now, here's the fix", "s2_fix"), ("Step 4. Set up", "s3_serve"),
            ("Open your browser and", "s4_webui")]

TW = dict(cw=1600, ch=834, width=1300, top=190)

SHOTS = [
    # ---- STEP 3: the Windows fix
    dict(at="Step 3. The Windows", kind="road", act=2, checks=True, chips=[("Python + one fix", "screen")]),
    dict(at="we'll use Open Web", kind="cards", join="plus",
         items=[dict(k="owui", t="Open WebUI", s="the chat screen", cue="open"),
                dict(k="py", t="Python 3.11", s="it needs this", cue="python", st="gd", xcue="11")]),
    dict(at="If you don't have", kind="browser", url="python.org", logo="py", ptitle="Python 3.11", psub="python.org",
         btn="Download"),
    dict(at="And when you install", kind="dialog", title="Install Python 3.11", icon="py", msg="Install Now",
         check="Add python.exe to PATH", ccue="tick", btns=["Install Now"], hl=0, hcue="back", dh=520,
         pills=[("That one box matters", "matters", "gd", None)]),
    dict(at="type python -m pip", kind="cmd", lines=[("python -m pip install open-webui", "python", "cmd")],
         pills=[("Press Enter", "enter", "", "enter")]),
    dict(at="You'll see a lot", kind="frame", src="rec/p3_pip.mp4", **TW, label="Command Prompt  ·  pip install",
         chips=[("Lots of text = normal", "normal", "", None), ("A few gigabytes", "gigabytes", "pu", "download"),
                ("Good moment for a coffee", "coffee", "gd", None)]),
    dict(at="Now, here's the fix", kind="words", lines=[["THE", "FIX"], ["MOST", "TUTORIALS", "MISS"]], gold={"FIX"}, size=150),
    dict(at="On Windows, Open Web", kind="cards", cw=620,
         items=[dict(k="folder", t="C:\\tmp", s="Open WebUI looks for it", st="x", xcue="doesn't")],
         pills=[("Windows doesn't have it", "doesn't", "", None)]),
    dict(at="And without it, it", kind="frame", src="rec/p3_crash.mp4", cw=1300, ch=114, width=1600, top=420, label="Command Prompt",
         marks=[(4, 68, 1100, 30, "crashes")],
         chips=[("It crashes", "crashes", "", "warn"), ("Long, scary error", "scary", "", None)]),
    dict(at="So before we start", kind="cmd", lines=[("mkdir C:\\tmp", "mkdir", "cmd")],
         pills=[("C:\\tmp = the missing folder", "tmp", "gd", "folder"), ("Press Enter", "press", "", "enter")]),
    dict(at="That's it. One line,", kind="cards", join="arrow",
         items=[dict(k="term", t="mkdir C:\\tmp", s="one line"),
                dict(k="check", t="Crash gone", s="Open WebUI starts", cue="crash", st="ok", xcue="gone")]),
    # ---- STEP 4: set up Open WebUI
    dict(at="Step 4. Set up", kind="road", act=3, checks=True, chips=[("open-webui serve", "set")]),
    dict(at="Now type open -webui", kind="cmd", lines=[("open-webui serve", "type", "cmd")],
         pills=[("Press Enter", "enter", "", "enter")]),
    dict(at="The very first time,", kind="frame", src="rec/p3_helper.mp4", **TW, label="Command Prompt  ·  open-webui serve",
         chips=[("One more helper model", "helper", "pu", "download"), ("About 900 MB", "megabytes", "gd", None),
                ("Give it a few minutes", "few", "", "clock")]),
    dict(at="You might see some", kind="cmd", strike=True, scue="ignore",
         lines=[("open-webui serve", None, "cmd0"), ("WARNING ...", "warning", "warn"), ("WARNING ...", None, "warn")],
         pills=[("Ignore them", "ignore", "gd", None)]),
    dict(at="When the text stops,", kind="frame", src="rec/p3_ready.mp4", cw=1500, ch=122, width=1700, top=420, label="Command Prompt  ·  open-webui serve",
         marks=[(735, 92, 250, 26, "scheduler")],
         chips=[("\"Scheduler worker started\"", "scheduler", "", None), ("It's ready", "ready", "gn", "check")]),
    dict(at="And keep this black", kind="cards",
         items=[dict(k="term", t="Keep this window open", s="it runs the chat", cue="keep", st="ok", xcue="open"),
                dict(k="owui", t="Close it", s="the chat screen stops", cue="close", st="x", xcue="stops")]),
    dict(at="Open your browser and", kind="browser", url="localhost:8080", ucue="localhost", logo="owui", ptitle="Open WebUI",
         psub="running on your own PC"),
    dict(at="Here's open -webui. Click", kind="frame", src="rec/p3_signup.mp4", cw=1600, ch=726, width=1440, top=170,
         label="localhost:8080  ·  Open WebUI", marks=[(18, 676, 200, 40, "get", 1.0)],
         chips=[("Get started", "get", "", None), ("Create an account", "account", "pu", None)]),
    dict(at="And here's the best", kind="cards",
         items=[dict(k="monitor", t="Lives on your PC", s="this account", st="gd", xcue="computer"),
                dict(k="globe", t="Sent anywhere", s="nothing leaves", cue="nothing", st="x", xcue="anywhere"),
                dict(big="@", t="Made-up email", s="totally fine", cue="made", st="ok", xcue="email")]),
    dict(at="At the top left,", kind="picker", pick="qwen2.5:7b", ocue="select", pcue="pick",
         pills=[("Select a model", "select", "", None), ("qwen2.5:7b", "quen", "gd", None)]),
    dict(at="Type a question, press", kind="owchat", model="qwen2.5:7b", q="Make me a poem about winter days", qcue="type", acue="streams",
         pills=[("Just like ChatGPT", "just", "", None), ("Except it's yours", "yours", "gd", None)]),
]

import proton_kinds  # noqa: E402,F401
import p2_kinds      # noqa: E402,F401
import ai_kinds      # noqa: E402,F401
import ai2_kinds     # noqa: E402,F401
