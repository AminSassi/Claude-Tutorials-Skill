# Proton video, Part 3 (timeline 245.40s - 363.48s): Step 3 Proton Pass + Step 4 Proton Drive & Docs.
# Times are seconds into the Part 3 MP3 (Premiere's conformed audio matches with 0.000s lag; it pads ~1.3s at the end).
import os, sys, pathlib
_HERE = pathlib.Path(__file__).resolve().parent
for _K in (os.environ.get("CLAUDE_TUTORIALS_KINDS"), _HERE / "kinds", _HERE.parents[2] / "kinds" if len(_HERE.parents) > 2 else None):
    if _K and pathlib.Path(_K, "proton_kinds.py").exists(): sys.path.insert(0, str(_K)); break   # repo kinds/ or a copy next to shots.py
VOICE = "voice.mp3"
END_AT = 2952 / 25          # 118.08s -> ends exactly at 363.48s on the timeline (frame 9087)

ROAD = ["Proton Mail", "Proton VPN", "Proton Pass", "Proton Drive", "Free vs Unlimited", "3 Mistakes + Lumo AI"]
ROADSUB = ["Gmail & Calendar Easy Switch", "Free tier, NetShield & Secure Core", "Vault & Hide-My-Email aliases",
           "Encrypted files & Docs", "Honest cost breakdown", "Mistakes to avoid & private AI"]

SECTIONS = [("Step three is", "s1_pass_intro"), ("With Proton Pass you", "s2_pass_import"), ("My favorite feature", "s3_aliases"),
            ("Plus Proton Pass builds", "s4_pass_monitor"), ("Step four is", "s5_drive_intro"), ("You can sync", "s6_drive_docs"),
            ("Whenever you share", "s7_share")]

PA = dict(cw=1920, ch=816, width=1440, top=170, label="pass.proton.me")                 # Proton Pass web app clips
DR = dict(cw=1920, ch=868, width=1440, top=165, label="drive.proton.me  ·  My files")   # Proton Drive clips

SHOTS = [
    # ---- STEP 3 · PROTON PASS
    dict(at="Step three is fixing", kind="road", act=2, checks=True, chips=[("Your passwords", "passwords"), ("Your real email address", "real"), ("Proton Pass", "proton")]),
    dict(at="Keeping passwords inside", kind="stealer"),
    dict(at="With Proton Pass you can import", kind="frame", src="rec/p1_import.mp4", **PA,
         marks=[(440, 470, 195, 124, "chrome", .9), (859, 330, 195, 124, "bitwarden", .9), (440, 748, 195, 66, "lastpass", .9), (440, 330, 195, 124, "onepassword")],
         chips=[("Settings", None, "", None), ("Import", "import", "pu", "download"), ("In under a minute", "minute", "gd", "clock")]),
    dict(at="sync it end to end", kind="vaultsync"),
    dict(at="My favorite feature", kind="frame", src="rec/p2_newalias.mp4", **PA, marks=[(1782, 10, 128, 44, "feature", 1.0), (1720, 133, 180, 40, "hide", 1.0)],
         chips=[("Create item", "feature", "", None), ("Hide-my-email alias", "hide", "pu", "shield")]),
    dict(at="Every time a random", kind="siteask"),
    dict(at="Proton Pass generates", kind="frame", src="rec/p3_alias.mp4", **PA, marks=[(1040, 140, 860, 60, "generates", 3.0)],
         chips=[("Unique disposable alias", "unique", "pu", "shield"), ("Forwards to your real inbox", "forwards", "", "mail")]),
    dict(at="If that website ever", kind="aliasflow"),
    dict(at="Plus Proton Pass builds", kind="passfeat"),
    dict(at="dark web breach", kind="frame", src="rec/p4_monitor.mp4", **dict(PA, label="pass.proton.me  ·  Pass Monitor"),
         marks=[(440, 230, 635, 144, "dark", 2.4), (423, 360, 1340, 115, "takeover")],
         chips=[("Dark Web breach alerts", "dark", "rd", "alert"), ("Proton Sentinel", "sentinel", "pu", "shield")]),
    # ---- STEP 4 · PROTON DRIVE + DOCS
    dict(at="Step four is moving", kind="road", act=3, checks=True, chips=[("Documents & photos", "documents"), ("Out of Big Tech scanners", "scanners"), ("Proton Drive", "drive")]),
    dict(at="Mainstream cloud drives", kind="cloudscan"),
    dict(at="Proton Drive encrypts", kind="ondevice"),
    dict(at="ensuring your private", kind="noai"),
    dict(at="You can sync folders", kind="frame", src="rec/d1_upload.mp4", **DR, marks=[(1198, 622, 622, 207, None)],
         chips=[("Sync folders automatically", "folders", "", "folder2"), ("End-to-end encrypted", "automatically", "pu", "lock")]),
    dict(at="desktop back up", kind="frame", src="rec/d2_uploaded.mp4", **DR, cont=True, marks=[(1198, 622, 622, 207, "photos")],
         chips=[("Sync folders automatically", None, "", "folder2"), ("End-to-end encrypted", None, "pu", "lock"), ("Encrypted albums", "albums", "", "image2")]),
    dict(at="and collaborate in real", kind="frame", src="rec/d5_newdoc.mp4", **DR, marks=[(60, 310, 260, 40, "real")],
         chips=[("New document", "collaborate", "pu", "doc")]),
    dict(at="Proton Docs without", kind="frame", src="rec/d6_docs.mp4", **dict(DR, label="docs.proton.me  ·  Proton Docs"), cont=True, zoom=(2.0, 560, 250, None),
         chips=[("Proton Docs", None, "pu", "doc"), ("Real-time, private", "privacy", "", "lock")]),
    dict(at="Whenever you share", kind="frame", src="rec/d3_share.mp4", **DR, marks=[(650, 540, 440, 50, "need")],
         chips=[("Share a file link", "share", "pu", "link2"), ("No Proton account needed", "need", "", "check")]),
    dict(at="You just set", kind="frame", src="rec/d4_settings.mp4", **DR, cont=True, marks=[(615, 455, 690, 120, "password", 1.0), (615, 300, 690, 110, "expiration")],
         chips=[("Custom password", "password", "pu", "key"), ("Expiration date", "expiration", "gd", "clock")]),
    dict(at="and you can revoke", kind="revoke"),
]

import proton_kinds  # noqa: E402,F401
import p2_kinds      # noqa: E402,F401
import p3_kinds      # noqa: E402,F401
