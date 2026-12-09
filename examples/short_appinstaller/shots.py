# Application Installer short tutorial: voiceover on Audio 2 from 0.00 to 164.12 s (Premiere pads ~1.43 s trailing silence;
# check_premiere_audio.py lag 0.000s across entire clip) -> timeline time = transcript time. 25 fps -> 4103 frames.
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))

VOICE = "voice.mp3"
END_AT = 4103 / 25  # 164.12s exact

ROAD = ["Grab & load your kit", "Silent switches & queues", "1-click offline install"]
ROADSUB = ["2 launchers, 5 native formats", "Offline detection, Sequential & Parallel", "Custom UI, pre-ISO check & logs"]

SECTIONS = [
    ("Every time you format", "s1_hook"),
    ("Today we are setting", "s2_meet"),
    ("Here is how to build", "s3_step1_kit"),
    ("Next, open zero", "s4_step2_config"),
    ("Finally, customize", "s5_step3_install"),
    ("Subscribe if this", "s6_outro"),
]

WEB = dict(cw=1560, ch=854, width=1240, top=160)
WBH = dict(cw=1560, ch=680, width=1260, top=175)
GHR = dict(cw=1560, ch=740, width=1240, top=165)
EXP = dict(cw=796,  ch=740, width=820,  top=145)
CE  = dict(cw=1382, ch=964, width=1120, top=145)
CEO = dict(cw=1104, ch=741, width=1140, top=150)
LCH = dict(cw=1306, ch=914, width=1120, top=148)
LCO = dict(cw=1044, ch=701, width=1140, top=150)
INT = dict(cw=1090, ch=732, width=1140, top=150)

SHOTS = [
    # ---- HOOK (0.00 - 20.18s)
    dict(at="Every time you format", kind="wizards"),
    dict(at="Or worse, chasing", kind="runtimes"),
    dict(at="What if you could plug", kind="usbwalk"),

    # ---- MEET APPLICATION INSTALLER (20.18 - 44.22s)
    dict(at="Today we are setting up", kind="frame2", src="rec/c1_site.mp4", **WEB,
         label="application-installer.moein8668.xyz",
         chips=[("Free", "free", "ok", "check"), ("Open source · GPL-3.0", "open", "ai", None)]),
    dict(at="launcher for Windows 10", kind="frame2", src="stills/launcher_full.png", still=True, **LCO,
         label="Application Installer  ·  v2.3",
         marks=[(242, 140, 398, 52, "windows", 1.8), (850, 640, 165, 48, "one", 1.8)],
         chips=[("Windows 10 & 11", "windows", "ai", None), ("1-click fresh installs", "one", "gd", None)]),
    dict(at="Unlike bloated bundlers", kind="separate"),
    dict(at="So, updating Chrome", kind="swap"),

    # ---- STEP 1: GRAB & LOAD YOUR KIT (44.22 - 83.08s)
    dict(at="Here is how to build", kind="road3", act=0, intro=True,
         chips=[("Grab your kit", "grabbing"), ("Silent switches & queues", "switches"), ("1-click offline install", "offline")]),
    dict(at="First, download the release", kind="frame2", src="stills/site_hero.png", still=True, **WBH,
         label="application-installer.moein8668.xyz",
         marks=[(24, 518, 152, 58, "download", 2.5)],
         chips=[("Official release ZIP", "release", "ai", "download")]),
    dict(at="and extract it anywhere", kind="frame2", src="stills/gh_release.png", still=True, **GHR,
         label="GitHub Release  ·  v2.3.5g",
         marks=[(16, 442, 456, 42, "extract", 1.4)],
         chips=[("Extract anywhere", "extract", "gd", None)]),
    dict(at="Inside are two clean", kind="frame2", src="stills/explorer_kit.png", still=True, **EXP,
         label="Extracted Kit Folder",
         marks=[(10, 336, 770, 38, 63.5, 2.8), (10, 375, 770, 38, 67.2, 2.6)],
         chips=[("0.Application Installer.cmd", 63.5, "ok", None), ("0.Config Editor.cmd", 67.2, "ai", None)]),
    dict(at="Drop your everyday installers", kind="frame2", src="stills/explorer_kit.png", still=True, cont=True, **EXP,
         label="Installers  ·  Separate Setup Files",
         marks=[(10, 114, 770, 122, "installers", 2.4)],
         chips=[("Drop into Installers\\", "installers", "gd", "folder")]),
    dict(at="It natively handles five", kind="formats"),

    # ---- STEP 2: CONFIG EDITOR, SILENT SWITCHES & QUEUES (83.08 - 133.28s)
    dict(at="Next, open zero", kind="road3", act=1,
         chips=[("0.Config Editor.cmd", "configure"), ("Zero code needed", "code")]),
    dict(at="Select any setup file", kind="frame2", src="stills/ce_detect_7z.png", still=True, **CEO,
         label="Config Editor  ·  Tasks",
         marks=[(632, 198, 410, 78, "setup", 1.8), (634, 424, 146, 40, "detect", 2.0)],
         chips=[("Select setup file", "setup", "", None), ("Detect silent switch", "detect", "gd", None)]),
    dict(at="Application Installer inspects", kind="engine"),
    dict(at="So, installers like Seven Zip", kind="frame2", src="stills/ce_detect_7z.png", still=True, **CEO,
         label="Config Editor  ·  Known App Detected",
         marks=[(632, 472, 394, 108, "slash", 2.4)],
         chips=[("7-Zip -> /S detected", "slash", "ok", "check")]),
    dict(at="while .msi files get", kind="msiflags"),
    dict(at="For stubborn installers", kind="frame2", src="stills/ce_detect_vc.png", still=True, **CE,
         label="Config Editor  ·  Test Flags & Live Detection",
         marks=[(978, 574, 120, 46, "question", 1.6), (1106, 574, 146, 46, "help", 2.0)],
         chips=[("Run with /?", "question", "gd", None), ("Run with /help", "help", "ai", None)]),
    dict(at="Now, split apps between", kind="queues"),
    dict(at="You can also save presets", kind="frame2", src="stills/ce_presets.png", still=True, **CEO,
         label="Config Editor  ·  Presets",
         marks=[(248, 102, 254, 100, "presets", 3.6)],
         chips=[("Standard", "standard", "ai", None), ("Everything", "everything", "", None),
                ("Utilities", "utilities", "gd", None), ("Office PC", "office", "ok", None)]),

    # ---- STEP 3: CUSTOM UI, PRE-ISO CHECK & 1-CLICK INSTALL (133.28 - 158.40s)
    dict(at="Finally, customize", kind="road3", act=2,
         chips=[("Custom look", "settings")]),
    dict(at="by dropping a wallpaper", kind="frame2", src="stills/ce_settings.png", still=True, **CE,
         label="Config Editor  ·  Settings",
         marks=[(412, 536, 365, 98, "wallpaper", 1.8), (412, 480, 435, 38, "hide", 1.8)],
         chips=[("Custom wallpaper", "wallpaper", "ai", None), ("Hide console windows", "hide", "gd", None)]),
    dict(at="and hit the check tab", kind="frame2", src="rec/c3_check.mp4", **CE,
         label="Config Editor  ·  Pre-ISO Path Check",
         marks=[(412, 160, 896, 62, "verify", 3.0)],
         chips=[("0 errors, 0 warnings", "verify", "ok", "check"), ("Ready for ISO or USB", "iso", "gd", None)]),
    dict(at="On any fresh PC", kind="frame2", src="rec/c4_launch.mp4", **LCH,
         label="0.Application Installer.cmd  ·  Fresh PC",
         chips=[("Launch 0.Application Installer.cmd", "launch", "ai", None)]),
    dict(at="pick your preset", kind="frame2", src="rec/c5_install_green.mp4", **INT,
         label="Application Installer  ·  1-Click Unattended Run",
         chips=[("Pick preset & Install", "install", "gd", None), ("Every row turns green", "green", "ok", "check")]),
    dict(at="while logs saved", kind="logs"),

    # ---- OUTRO (158.40 - 164.12s)
    dict(at="Subscribe if this", kind="road3", mode="recap", ats=["subscribe", "saved", "fresh"]),
]

import appinstaller_kinds  # noqa: E402,F401
