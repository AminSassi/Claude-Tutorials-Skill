# Proton video, Part 2 (timeline 118.04s - 245.40s): Step 1 Proton Mail + Step 2 Proton VPN.
# Times here are seconds into the Part 2 MP3 (verified: Premiere's conformed audio matches the source with 0.000s lag;
# Premiere only pads 1.35s of silence at the end). Timeline = 118.04 + t.  Screen clips: assets/rec (prep_recs.py).
import os, sys, pathlib
_HERE = pathlib.Path(__file__).resolve().parent
for _K in (os.environ.get("CLAUDE_TUTORIALS_KINDS"), _HERE / "kinds", _HERE.parents[2] / "kinds" if len(_HERE.parents) > 2 else None):
    if _K and pathlib.Path(_K, "proton_kinds.py").exists(): sys.path.insert(0, str(_K)); break   # repo kinds/ or a copy next to shots.py
VOICE = "voice.mp3"
END_AT = 3184 / 25          # 127.36s -> ends exactly at 245.40s on the timeline (frame 6135)

ROAD = ["Proton Mail", "Proton VPN", "Proton Pass", "Proton Drive", "Free vs Unlimited", "3 Mistakes + Lumo AI"]
ROADSUB = ["Gmail & Calendar Easy Switch", "Free tier, NetShield & Secure Core", "Vault & Hide-My-Email aliases",
           "Encrypted files & Docs", "Honest cost breakdown", "Mistakes to avoid & private AI"]

SECTIONS = [("Step one on our", "s1_mail_intro"), ("Inside settings", "s2_easyswitch"), ("and even forwards", "s3_mail_privacy"),
            ("just click the lock", "s4_composer"), ("Step two is protecting", "s5_vpn_free"), ("When you step up", "s6_vpn_plus"),
            ("And when you are on hotel", "s7_secure_core")]

PG = dict(cw=1693, ch=866, width=1440, top=150, label="account.proton.me  ·  Settings")     # Proton web page clips
CM = dict(cw=800, ch=796, width=640, top=170, label="Proton Mail  ·  New message")           # composer clips
VP = dict(cw=1252, ch=812, width=1100, top=150, label="Proton VPN  ·  Windows app (Free)")  # VPN app clips
L, Rt = 600, 1320                                                                          # composer callout anchors

SHOTS = [
    # ---- STEP 1 · PROTON MAIL
    dict(at="Step one on our roadmap", kind="road", act=0, checks=True, chips=[("Fix your inbox", "fixing"), ("Proton Mail", "protonmail")]),
    dict(at="Usually switching email", kind="trapped"),
    dict(at="Proton solves this", kind="easyswitch"),
    dict(at="Inside settings open", kind="frame", src="rec/m1_settings.mp4", **PG, marks=[(15, 340, 270, 44, "import")],
         chips=[("Settings", None, "", None), ("Import via Easy Switch", "import", "pu", "arrowright")]),
    dict(at="select Google and connect", kind="frame", src="rec/m2_google.mp4", **PG, cont=True, marks=[(826, 385, 131, 45, "google", .75)],
         chips=[("Settings", None, "", None), ("Import via Easy Switch", None, "pu", "arrowright"), ("Google", "google", "gd", None)]),
    dict(at="In a couple of clicks", kind="frame", src="rec/m3_consent.mp4", **PG, cont=True, marks=[(688, 588, 150, 40, "clicks")],
         chips=[("A couple of clicks", "couple", "pu", "check")]),
    dict(at="existing emails contacts", kind="frame", src="rec/m4_import.mp4", **PG, cont=True, marks=[(1112, 741, 140, 38, "existing")],
         chips=[("Emails", "emails", "", "mail"), ("Contacts", "contacts", "", "user"), ("Calendar events", "calendar", "", "calendar")]),
    dict(at="and even forwards", kind="forward"),
    dict(at="Inside ProtonMail every", kind="e2e"),
    dict(at="and incoming emails from", kind="zeroacc"),
    dict(at="It also strips", kind="spypixel"),
    dict(at="so marketers cannot", kind="marketers"),
    dict(at="And if you need to send", kind="sendfile"),
    dict(at="just click the lock", kind="frame", src="rec/c1_lock.mp4", **CM, marks=[(86, 732, 48, 48, "lock")],
         callouts=[("Lock icon", "pu", "lock", L, 520, "L", "lock")]),
    dict(at="send a password protected", kind="frame", src="rec/c2_password.mp4", **CM, cont=True, marks=[(212, 386, 375, 44, "password")],
         callouts=[("Lock icon", "pu", "lock", L, 520, "L", None), ("Password-protected", "pu", "key", Rt, 430, "R", "password")]),
    dict(at="with an automatic expiration", kind="frame", src="rec/c3_expire.mp4", **CM, cont=True, marks=[(212, 374, 375, 44, "expiration")],
         callouts=[("Lock icon", "pu", "lock", L, 520, "L", None), ("Password-protected", "pu", "key", Rt, 430, "R", None),
                   ("Expiration timer", "gd", "clock", Rt, 520, "R", "expiration")]),
    # ---- STEP 2 · PROTON VPN
    dict(at="Step two is protecting", kind="road", act=1, checks=True, chips=[("Protect your live traffic", "protecting"), ("Proton VPN", "protonvpn")]),
    dict(at="Here is why ProtonVPN", kind="frame", src="rec/v1_connect.mp4", **VP, marks=[(501, 159, 455, 50, "here")],
         chips=[("Quick Connect", "here", "pu", "bolt")]),
    dict(at="stands out immediately", kind="frame", src="rec/v2_protected.mp4", **VP, cont=True, marks=[(384, 623, 180, 30, "stands")],
         chips=[("Quick Connect", None, "pu", "bolt"), ("Protected", "stands", "", "check")]),
    dict(at="Most free VPNs cap", kind="vs2", right_at="protonvpn", nth={"zero": 0},
         left=("Most free VPNs", [("500", "500 MB / month cap"), ("sell", "Sell your browsing history"), (None, "Ads")]),
         right=("Proton VPN Free", [("zero", "0 data limits"), ("speed", "0 speed throttling"), ("ads", "0 ads")])),
    dict(at="subsidized by paid", kind="frame", src="rec/v3_killswitch.mp4", **VP, marks=[(1113, 147, 121, 80, "paid")],
         chips=[("Kill Switch", "paid", "pu", "shield")]),
    dict(at="When you step up", kind="stats"),
    dict(at="powered by their rewritten", kind="tech"),
    dict(at="Flip on NetShield", kind="frame", src="stills/netshield.png", still=True, cw=1900, ch=1300, width=980, top=170,
         label="Proton VPN  ·  NetShield (Plus)", marks=[(80, 1098, 512, 136, "netshield")], chips=[("NetShield", "netshield", "pu", "shield")]),
    dict(at="and Proton blocks malware", kind="dns"),
    dict(at="And when you are on hotel", kind="hotel"),
    dict(at="Instead of jumping", kind="securecore"),
]

import proton_kinds  # noqa: E402,F401  Part 1 kinds + CSS (roadmap, pills, cards)
import p2_kinds      # noqa: E402,F401  Part 2 kinds (frame, mail + VPN explainers)
