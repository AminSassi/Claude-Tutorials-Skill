# Proton video, Part 1 (0.00s - 118.02s): hook -> $0 Swiss reveal -> why Proton -> 6-step roadmap + partner-link CTA.
# Every "at" is copied from audio/words.json (the untightened voice: Audio 1 in Premiere is never re-timed).
import os, sys, pathlib
_HERE = pathlib.Path(__file__).resolve().parent
for _K in (os.environ.get("CLAUDE_TUTORIALS_KINDS"), _HERE / "kinds", _HERE.parents[2] / "kinds" if len(_HERE.parents) > 2 else None):
    if _K and pathlib.Path(_K, "proton_kinds.py").exists(): sys.path.insert(0, str(_K)); break   # repo kinds/ or a copy next to shots.py
VOICE = "voice.mp3"
END_AT = 2951 / 25          # Audio 1 ends at 118.018s -> the video holds to frame 2951 at 25 fps (118.04s)

ROAD = ["Proton Mail", "Proton VPN", "Proton Pass", "Proton Drive", "Free vs Unlimited", "3 Mistakes + Lumo AI"]
ROADSUB = ["Gmail & Calendar Easy Switch", "Free tier, NetShield & Secure Core", "Vault & Hide-My-Email aliases",
           "Encrypted files & Docs", "Honest cost breakdown", "Mistakes to avoid & private AI"]

SECTIONS = [("Every single day", "s1_hook"), ("What if you could", "s2_reveal"),
            ("Today I am walking", "s3_why_proton"), ("In this video", "s4_roadmap")]

SHOTS = [
    # 1 · HOOK: Big Tech scanning
    dict(at="Every single day", kind="scan"),
    dict(at="build an advertising profile", kind="feed"),
    dict(at="Most people want to leave", kind="words", lines=[["LEAVE", "BIG", "TECH"], ["BEHIND"], ["BUT", "THEY", "GET", "STUCK"]], gold={"STUCK"}, size=124),
    dict(at="because switching five different apps", kind="juggle"),
    dict(at="and paying for a separate", kind="bills"),
    # 2 · REVEAL: one $0 Swiss ecosystem
    dict(at="What if you could replace", kind="converge"),
    dict(at="with one open source", kind="orbit"),
    # 3 · WHY PROTON
    dict(at="Today I am walking", kind="logobar"),
    dict(at="Founded in 2014", kind="origin"),
    dict(at="proton is now used", kind="count"),
    dict(at="Unlike Silicon Valley", kind="versus"),
    dict(at="Every app uses", kind="cipher"),
    dict(at="which means not even", kind="lockcards"),
    # 4 · 6-STEP ROADMAP
    dict(at="In this video", kind="road", mode="intro"),
    dict(at="First moving your Gmail", kind="road", act=0, chips=[("Gmail inbox", "gmail"), ("Calendar", "calendar"), ("Not a single message lost", "single")]),
    dict(at="Second locking down", kind="road", act=1, chips=[("Lock down your connection", "internet"), ("Unlimited free tier", "unlimited"), ("NetShield ad blocking", "netshield"), ("Secure Core routing", "secure")]),
    dict(at="Third replacing your browser", kind="road", act=2, chips=[("Browser password manager out", "password"), ("Encrypted vault", "pass"), ("Hide-my-email aliases", "hide")]),
    dict(at="Fourth moving sensitive files", kind="road", act=3, chips=[("Sensitive files", "files"), ("Documents", "documents"), ("Encrypted Proton Drive", "encrypted")]),
    dict(at="Fifth an honest breakdown", kind="road", act=4, chips=[("Completely free", "free"), ("Proton Unlimited", "unlimited"), ("When it makes financial sense", "financial")]),
    dict(at="And sixth the three", kind="road", act=5, chips=[("3 privacy mistakes", "three"), ("After switching", "switching"), ("Lumo private AI assistant", "lumo")]),
    dict(at="If you want to follow", kind="road", mode="cta"),
]

import proton_kinds  # noqa: E402,F401  registers the custom kinds + CSS into the kit
