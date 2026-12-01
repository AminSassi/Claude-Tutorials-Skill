# Proton video, Part 4 (timeline 363.48s - 506.32s): Step 5 Free vs Unlimited, Step 6 mistakes + Lumo, recap + partner-link outro.
# Times are seconds into the Part 4 MP3 (Premiere's conformed audio matches with 0.000s lag; it pads ~1.4s at the end).
import os, sys, pathlib
_HERE = pathlib.Path(__file__).resolve().parent
for _K in (os.environ.get("CLAUDE_TUTORIALS_KINDS"), _HERE / "kinds", _HERE.parents[2] / "kinds" if len(_HERE.parents) > 2 else None):
    if _K and pathlib.Path(_K, "proton_kinds.py").exists(): sys.path.insert(0, str(_K)); break   # repo kinds/ or a copy next to shots.py
VOICE = "voice.mp3"
END_AT = 3571 / 25          # 142.84s -> ends exactly at 506.32s on the timeline (frame 12658)

ROAD = ["Proton Mail", "Proton VPN", "Proton Pass", "Proton Drive", "Free vs Unlimited", "3 Mistakes + Lumo AI"]
ROADSUB = ["Gmail & Calendar Easy Switch", "Free tier, NetShield & Secure Core", "Vault & Hide-My-Email aliases",
           "Encrypted files & Docs", "Honest $0 vs Unlimited math", "Mistakes to avoid & private AI"]

SECTIONS = [("Now for step", "s1_free"), ("Where Proton Unlimited", "s2_unlimited"), ("Finally step", "s3_mistakes"),
            ("And mistake number", "s4_lumo"), ("If you are ready", "s5_outro")]

PR = dict(cw=1920, ch=870, width=1440, top=165, label="proton.me/pricing")
LU = dict(cw=1920, ch=870, width=1440, top=165, label="lumo.proton.me")

import p4_kinds  # noqa: E402  (also registers Part 1-3 kinds)

SHOTS = [
    # ---- STEP 5 · FREE vs UNLIMITED
    dict(at="Now for step 5", kind="road", act=4, checks=True, chips=[("What this costs", "costs"), ("Do you need to pay at all?", "pay")]),
    dict(at="If you are on a $0", kind="freecard"),
    dict(at="and immediately get", kind="freeapps"),
    dict(at="Honestly for casual", kind="words", lines=[["CASUAL", "EVERYDAY", "PROTECTION"], ["FREE", "TIER", "BEATS", "ALMOST", "ANYTHING"]], gold={"FREE"}, size=88),
    dict(at="Where Proton Unlimited makes", kind="frame", src="rec/u1_cards.mp4", **PR, marks=[(1205, 170, 465, 365, "unlimited")],
         zoom=(1.22, 1437, 420, "compare"), chips=[("Proton Free", None, "", None), ("Proton Unlimited", "unlimited", "pu", None)]),
    dict(at="Buying a standalone", kind="separate"),
    dict(at="Proton Unlimited bundles", kind="bundle"),
    dict(at="gives you 500GB", kind="frame", src="rec/u2_table.mp4", **PR, marks=[(1387, 285, 433, 54, "500gb")],
         chips=[("500 GB shared encrypted storage", "500gb", "pu", "cloud")]),
    dict(at="10 high speed", kind="frame", src="stills/u3_vpn.png", still=True, **PR,
         marks=[(1386, 239, 434, 54, "10", 1.2), (80, 507, 1740, 54, "netshield", 1.0), (80, 561, 1740, 54, "securecore")],
         chips=[("10 VPN connections", "10", "pu", "shield"), ("NetShield", "netshield", "", None), ("Secure Core", "securecore", "", None)]),
    dict(at="custom email domains", kind="perks"),
    dict(at="under one single login", kind="half"),
    # ---- STEP 6 · MISTAKES + LUMO
    dict(at="Finally step 6", kind="road", act=5, checks=True, chips=[("3 classic mistakes", "three"), ("One hidden gem", "hidden")]),
    dict(at="Mistake number 1", kind="mistake1"),
    dict(at="Mistake number 2", kind="phrase"),
    dict(at="and nobody at customer", kind="support"),
    dict(at="And mistake number 3", kind="adtrack"),
    dict(at="when Proton also includes", kind="lumocard"),
    dict(at="private zero logging", kind="frame", src="rec/l1_prompt.mp4", **LU, zoom=(1.4, 960, 528, None),
         chips=[("Lumo · zero-logging", None, "pu", "eyeoff")]),
    dict(at="built with the exact", kind="frame", src="rec/l2_stream.mp4", **LU, cont=True, zoom=(1.45, 955, 330, None),
         chips=[("Lumo · zero-logging", None, "pu", "eyeoff"), ("Same privacy philosophy", "philosophy", "", "lock")]),
    # ---- RECAP + OUTRO
    dict(at="If you are ready to take", kind="road", mode="recap", ats=["inbox", "passwords", "connection", "files", None, None], cta=p4_kinds.cta_card),
]
