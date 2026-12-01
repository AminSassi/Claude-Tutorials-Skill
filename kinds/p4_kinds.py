# Proton Part 4 kinds (Free vs Unlimited math, 3 mistakes, Lumo, outro CTA). Builds on Parts 1-3.
import html as H
import kinds as K
import proton_kinds as PK
import p2_kinds as P2
import p3_kinds as P3
from proton_kinds import ic, logo, mark, pill, pop, E, INK, MUTED, PURPLE, RED, GREEN

PK.IC.update({
    "headset": '<path d="M12 36v-6a20 20 0 0 1 40 0v6"/><rect x="8" y="34" width="10" height="16" rx="4"/><rect x="46" y="34" width="10" height="16" rx="4"/><path d="M52 50c0 6-6 8-14 8"/>',
    "paper": '<rect x="14" y="6" width="36" height="52" rx="4"/><path d="M22 18h20M22 26h20M22 34h20M22 42h12"/>',
    "wifioff": '<path d="M6 24c15-14 37-14 52 0M14 33c10-9 26-9 36 0M22 42c6-5 14-5 20 0"/><circle cx="32" cy="51" r="3"/><path d="M10 10l44 44"/>',
    "robot": '<rect x="12" y="20" width="40" height="30" rx="8"/><circle cx="24" cy="35" r="4"/><circle cx="40" cy="35" r="4"/><path d="M32 20v-8M28 10h8M6 32v8M58 32v8"/>',
    "ad": '<rect x="6" y="14" width="52" height="36" rx="6"/><path d="M16 42l7-20 7 20M19 35h8M38 22v20h5a8 8 0 0 0 0-20z"/>',
})
K.KIT_CSS += r'''
.zero { left: 560px; top: 200px; width: 800px; padding: 44px 50px; display: flex; flex-direction: column; align-items: center; text-align: center; }
.zero .big { font: 900 200px/1 "Montserrat"; color: #1F1E1D; letter-spacing: -.03em; }
.zero .big small { font: 800 56px "Montserrat"; color: #73726C; letter-spacing: 0; }
.zero b { font: 900 44px "Montserrat"; color: #1F1E1D; margin-top: 10px; }
.appc { width: 340px; padding: 34px 24px 30px; display: flex; flex-direction: column; align-items: center; text-align: center; position: relative; }
.appc b { font: 800 32px/1.15 "Montserrat"; color: #1F1E1D; margin-top: 18px; } .appc em { font: 600 22px "JetBrains Mono", monospace; font-style: normal; color: #73726C; margin-top: 8px; }
.appc .z { position: absolute; right: -16px; top: -16px; padding: 8px 16px; border-radius: 999px; background: #FBF0CC; border: 3px solid #F2C200; font: 900 26px "Montserrat"; color: #1F1E1D; }
.rc2 { left: 560px; top: 120px; width: 800px; padding: 44px 50px 50px; font: 600 32px "JetBrains Mono", monospace; color: #1F1E1D; }
.rc2 h4 { margin: 0 0 24px; font: 900 40px "Montserrat"; text-transform: uppercase; letter-spacing: .04em; text-align: center; }
.rc2 .rl2 { display: flex; align-items: center; gap: 18px; padding: 18px 0; border-bottom: 2px dashed #E3DFD4; opacity: 0; }
.rc2 .rl2 em { margin-left: auto; font-style: normal; color: #73726C; white-space: nowrap; }
.rc2 .tt { display: flex; justify-content: space-between; align-items: center; margin-top: 24px; font: 900 50px "Montserrat"; opacity: 0; position: relative; }
.rc2 .tt span:last-child { color: #DC2626; }
.rc2 .sl { position: absolute; left: 0; right: 0; top: 50%; height: 8px; margin-top: -4px; background: #DC2626; border-radius: 4px; transform-origin: 0 50%; transform: scaleX(0); }
.unl { left: 610px; top: 190px; width: 700px; padding: 44px 50px; display: flex; flex-direction: column; align-items: center; text-align: center; }
.unl b { font: 900 54px "Montserrat"; color: #1F1E1D; margin-top: 22px; } .unl em { font: 600 26px "JetBrains Mono", monospace; font-style: normal; color: #6D4AFF; margin-top: 10px; }
.unl .lgs { display: flex; gap: 26px; }
.bar3 { position: absolute; left: 330px; display: flex; flex-direction: column; gap: 14px; }
.bar3 .lb { display: flex; align-items: center; gap: 16px; font: 800 36px "Montserrat"; color: #1F1E1D; }
.bar3 .tr { width: 1260px; height: 96px; border-radius: 48px; background: #ECE9E1; overflow: hidden; }
.bar3 .fl { height: 100%; border-radius: 48px; transform-origin: 0 50%; transform: scaleX(0); display: flex; align-items: center; justify-content: flex-end; padding: 0 34px; font: 900 40px "Montserrat"; color: #FFFFFF; white-space: nowrap; }
.mis { position: absolute; left: 0; right: 0; top: 110px; display: flex; justify-content: center; }
.mis div { display: inline-flex; align-items: center; gap: 16px; padding: 14px 30px; border-radius: 999px; background: #1F1E1D; font: 900 34px "Montserrat"; color: #F5F4EE; text-transform: uppercase; letter-spacing: .02em; }
.mis div i { font-style: normal; color: #F2C200; }
.sform { left: 460px; top: 250px; width: 1000px; padding: 40px 46px 44px; }
.sform .ttl { font: 900 44px "Montserrat"; color: #1F1E1D; }
.sform .fld { margin-top: 26px; height: 92px; border-radius: 18px; border: 3px solid #E3DFD4; display: flex; align-items: center; padding: 0 28px; gap: 18px; font: 600 36px "JetBrains Mono", monospace; color: #1F1E1D; position: relative; }
.sform .fld .st { position: absolute; left: 90px; right: 300px; top: 50%; height: 7px; background: #DC2626; border-radius: 4px; transform-origin: 0 50%; transform: scaleX(0); }
.phr { left: 300px; top: 230px; width: 760px; padding: 40px 46px 44px; }
.phr .hd { display: flex; align-items: center; gap: 18px; font: 900 40px "Montserrat"; color: #1F1E1D; margin-bottom: 20px; }
.phr .gr { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; }
.phr .gr span { padding: 14px 16px; border-radius: 12px; background: #F7F5EF; font: 700 26px "JetBrains Mono", monospace; color: #1F1E1D; white-space: nowrap; }
.phr .gr span i { font-style: normal; color: #A3A199; margin-right: 8px; }
.sup { left: 250px; top: 230px; width: 620px; padding: 40px 44px; display: flex; flex-direction: column; align-items: center; text-align: center; }
.sup b { font: 900 42px "Montserrat"; color: #1F1E1D; margin-top: 16px; }
.sup .kz { margin-top: 18px; font: 700 28px "JetBrains Mono", monospace; color: #6D4AFF; padding: 10px 18px; border-radius: 12px; background: #EEEAFF; }
.sup .rb { margin-top: 24px; padding: 18px 40px; border-radius: 16px; background: #1F1E1D; color: #F5F4EE; font: 800 32px "Montserrat"; position: relative; }
.lost { left: 1040px; top: 260px; width: 640px; padding: 36px 40px; }
.lost .rw { display: flex; align-items: center; gap: 18px; padding: 18px 20px; border-radius: 16px; background: #F7F5EF; margin-top: 14px; font: 800 34px "Montserrat"; color: #1F1E1D; opacity: 0; }
.lost .rw .x { margin-left: auto; width: 50px; height: 50px; border-radius: 50%; background: #FEE2E2; display: flex; align-items: center; justify-content: center; }
.chatw { left: 230px; top: 230px; width: 760px; padding: 0 0 34px; overflow: hidden; }
.chatw .bb { height: 60px; background: #EFECE4; display: flex; align-items: center; gap: 14px; padding: 0 24px; font: 800 26px "Montserrat"; color: #1F1E1D; }
.chatw .q { margin: 30px 34px 0 auto; max-width: 560px; padding: 20px 26px; border-radius: 20px 20px 4px 20px; background: #F1EEE6; font: 700 30px/1.35 "Montserrat"; color: #1F1E1D; width: fit-content; margin-left: auto; }
.chatw .a { margin: 20px 34px 0; display: flex; align-items: center; gap: 16px; }
.chatw .a u { display: block; height: 16px; border-radius: 8px; background: #ECE9E1; }
.trk { position: absolute; left: 0; top: 0; opacity: 0; }
.lumo { left: 1130px; top: 250px; width: 560px; padding: 44px 40px; display: flex; flex-direction: column; align-items: center; text-align: center; }
.lumo b { font: 900 56px "Montserrat"; color: #1F1E1D; margin-top: 18px; } .lumo em { font: 600 26px "JetBrains Mono", monospace; font-style: normal; color: #6D4AFF; margin-top: 10px; }
.ctac { width: 1180px; padding: 30px 40px 26px; background: #FFFFFF; border-radius: 28px; box-shadow: 0 30px 70px rgba(31,30,29,.14), 0 0 0 4px #6D4AFF; position: relative; display: flex; flex-direction: column; align-items: center; gap: 16px; }
.ctac .tg { position: absolute; left: 50%; top: -24px; transform: translateX(-50%); padding: 8px 20px; background: #1F1E1D; color: #F5F4EE; font: 700 22px "JetBrains Mono", monospace; letter-spacing: .08em; border-radius: 10px; white-space: nowrap; }
.ctac .hl { display: flex; align-items: center; gap: 20px; font: 900 46px "Montserrat"; color: #1F1E1D; white-space: nowrap; }
.ctac .cps { display: flex; gap: 22px; }
'''

def _c(cls, iid, inner, style=""):
    return f'<div class="xcard {cls}" id="{iid}" style="{style}">{inner}</div>'
def _rise(js, sel, at, P, y=50):
    js.append(f'gsap.set("{sel}",{{opacity:0}});tl.fromTo("{sel}",{{opacity:0,y:{y}}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(at)});')

# ---------------------------------------------------------------- Step 5: free
def k_freecard(s, t, e, d, I, W, P, R, fx, t0):
    h = _c("zero", I("c"), f'<div class="big"><span id="{I("n")}">$0</span><small> / forever</small></div><b>One free Proton account</b>', "")
    h += f'<div class="xrow" style="top:640px;gap:30px">{pill(I("p0"), "$0 budget", "gd", None)}{pill(I("p1"), "Link below", "pu", "link2", PURPLE)}</div>'
    js = []; _rise(js, "#" + I("c"), t, P)
    pop(js, "#" + I("p0"), W("budget", t + .5), P); fx(W("budget", t + .5), "pop")
    pop(js, "#" + I("p1"), W("link", t + 5), P)
    js.append(f'tl.fromTo("#{I("c")}",{{scale:1}},{{scale:1.03,duration:{d:.2f},ease:"none"}},{P(t)});')
    return h, js

def k_freeapps(s, t, e, d, I, W, P, R, fx, t0):
    apps = [("mail", "Encrypted Proton Mail", "mail", "inbox"), ("vpn", "Unlimited-data Proton VPN", "vpn", "no data cap"),
            ("pass", "Proton Pass", "pass", "for your logins"), ("drive", "Encrypted Proton Drive", "drive", "free storage")]
    h = f'<div class="xmono" id="{I("hd")}" style="top:190px">one free login · immediately get</div>'
    h += '<div style="position:absolute;left:0;right:0;top:330px;display:flex;justify-content:center;gap:34px">'
    h += "".join(f'<div class="xcard appc" id="{I(f"a{q}")}" style="position:relative">{logo(k, 110)}<b>{E(nm)}</b><em>{E(sub)}</em><div class="z">$0</div></div>' for q, (k, nm, _, sub) in enumerate(apps)) + '</div>'
    js = []; pop(js, "#" + I("hd"), t + .05, P, 12, 1, .3, "power2.out")
    last = t + .3
    for q, (_, _, cue, _) in enumerate(apps):
        at = max(W(cue, last + 1), last + .35); last = at
        js.append(f'gsap.set("#{I(f"a{q}")}",{{opacity:0}});tl.fromTo("#{I(f"a{q}")}",{{opacity:0,y:60,rotation:{[-2, 1.5, -1, 2][q]}}},{{opacity:1,y:0,rotation:0,duration:.45,ease:"back.out(1.6)"}},{P(at - .15)});'); fx(at, "pop")
    return h, js

# ---------------------------------------------------------------- Unlimited math
def k_separate(s, t, e, d, I, W, P, R, fx, t0):
    rows = [("shield", "Premium VPN", "vpn", "company 1"), ("key", "Password manager + unlimited aliases", "password", "company 2"), ("cloud", "500 GB encrypted cloud", "cloud", "company 3")]
    inner = '<h4>Paying separately</h4>' + "".join(f'<div class="rl2" id="{I(f"r{q}")}">{ic(icn, 40)}<span>{E(nm)}</span><em>{E(co)}</em></div>' for q, (icn, nm, _, co) in enumerate(rows))
    inner += f'<div class="tt" id="{I("tt")}"><span>Every month</span><span>$25–30</span><div class="sl" id="{I("sl")}"></div></div>'
    h = _c("rc2", I("c"), inner)
    js = [f'tl.fromTo("#{I("c")}",{{y:-500,opacity:1}},{{y:0,duration:.7,ease:"power2.out"}},{P(t)});']
    last = t + .5
    for q, (_, _, cue, _) in enumerate(rows):
        at = max(W(cue, last + .6), last + .3); last = at
        js.append(f'tl.fromTo("#{I(f"r{q}")}",{{opacity:0,x:-24}},{{opacity:1,x:0,duration:.3}},{P(at - .05)});'); fx(at, "pop")
    ta = W("25", last + 2.5)
    js.append(f'tl.to("#{I("tt")}",{{opacity:1,duration:.3}},{P(ta - .1)});tl.fromTo("#{I("tt")}",{{scale:1.15}},{{scale:1,duration:.35,ease:"back.out(2)"}},{P(ta - .1)});'); fx(ta, "bass_hit")
    js.append(f'tl.to("#{I("sl")}",{{scaleX:1,duration:.4,ease:"power2.out"}},{P(W("month", ta + .9))});')
    return h, js

def k_bundle(s, t, e, d, I, W, P, R, fx, t0):
    h = _c("unl", I("c"), f'<div class="lgs">' + "".join(f'<span id="{I(f"g{q}")}">{logo(k, 110)}</span>' for q, k in enumerate(("mail", "vpn", "pass", "drive"))) + '</div>'
           f'<b>Proton Unlimited</b><em>all four Plus tiers · one login</em>')
    js = []; _rise(js, "#" + I("c"), t, P)
    fa = W("four", t + 1.5)
    for q in range(4):
        js.append(f'tl.fromTo("#{I(f"g{q}")}",{{y:-40,opacity:0}},{{y:0,opacity:1,duration:.35,ease:"back.out(2)"}},{P(t + .25 + q * .12)});')
    js.append(f'tl.to("#{I("c")}",{{boxShadow:"0 0 0 6px #6D4AFF, 0 30px 80px rgba(109,74,255,.25)",duration:.35}},{P(fa)});'); fx(fa, "pop")
    return h, js

def k_perks(s, t, e, d, I, W, P, R, fx, t0):
    items = [("mail", "Custom email domains", "custom"), ("shield", "Unlimited email aliases", "unlimited"), ("lock", "Proton Sentinel", "sentinel")]
    h = f'<div class="xmono" id="{I("hd")}" style="top:200px">also in Proton Unlimited</div><div style="position:absolute;left:0;right:0;top:320px;display:flex;justify-content:center;gap:34px">'
    h += "".join(f'<div class="xcard tcard2" id="{I(f"p{q}")}" style="position:relative;width:520px;padding:30px 32px"><div class="ti">{ic(icn, 60, PURPLE, 4)}</div><div><b>{E(nm)}</b></div></div>' for q, (icn, nm, _) in enumerate(items)) + '</div>'
    js = []; pop(js, "#" + I("hd"), t + .05, P, 12, 1, .3, "power2.out"); last = t
    for q, (_, _, cue) in enumerate(items):
        at = max(W(cue, last + .8), last + .3) if q else t + .2; last = at
        js.append(f'gsap.set("#{I(f"p{q}")}",{{opacity:0}});tl.fromTo("#{I(f"p{q}")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.4,ease:"back.out(1.5)"}},{P(at - .1)});'); fx(at, "pop")
    return h, js

def k_half(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="bar3" style="top:250px"><div class="lb">{ic("receipt", 44, RED, 4)}<span>Paying separately</span></div><div class="tr"><div class="fl" id="{I("a")}" style="width:100%;background:#DC2626">$25–30 / mo</div></div></div>'
         f'<div class="bar3" style="top:470px"><div class="lb">{logo("mail", 44)}<span>Proton Unlimited · one single login</span></div><div class="tr"><div class="fl" id="{I("b")}" style="width:46%;background:#6D4AFF">&lt; half</div></div></div>')
    h += f'<div class="xrow" style="top:720px">{pill(I("c"), "less than half the combined cost", "gd", "check")}</div>'
    js = [f'tl.to("#{I("a")}",{{scaleX:1,duration:.6,ease:"power2.out"}},{P(t + .1)});']
    la = W("less", t + 1.4)
    js.append(f'tl.to("#{I("b")}",{{scaleX:1,duration:.6,ease:"power2.out"}},{P(la - .3)});'); fx(la, "pop")
    pop(js, "#" + I("c"), W("combined", la + .8), P)
    return h, js

# ---------------------------------------------------------------- Step 6: mistakes
def _mis(I, no, txt): return f'<div class="mis"><div id="{I("mn")}"><i>Mistake #{no}</i>{E(txt)}</div></div>'

def k_mistake1(s, t, e, d, I, W, P, R, fx, t0):
    h = _mis(I, 1, "your real address")
    h += _c("sform", I("c"), f'<div class="ttl">Sign up to download</div><div class="fld" id="{I("f")}">{ic("mail", 44)}<span id="{I("v")}">name@proton.me</span><div class="st" id="{I("st")}"></div></div>')
    h += f'<div class="xrow" style="top:640px">{pill(I("al"), "Proton Pass hide-my-email alias", "", "shield", GREEN)}</div>'
    js = []; pop(js, "#" + I("mn"), t + .05, P, 20, .9, .35); _rise(js, "#" + I("c"), t + .15, P)
    ra = W("real", t + 2.2)
    js.append(f'tl.to("#{I("f")}",{{borderColor:"#DC2626",duration:.25}},{P(ra)});tl.to("#{I("st")}",{{scaleX:1,duration:.35,ease:"power2.out"}},{P(ra + .5)});'); fx(ra + .5, "error_buzz")
    aa = W("alias", ra + 2.5)
    js.append(f'tl.set("#{I("v")}",{{textContent:"x7k2.lake@passinbox.com"}},{P(aa - .4)});tl.to("#{I("st")}",{{scaleX:0,duration:.2}},{P(aa - .45)});tl.to("#{I("f")}",{{borderColor:"#16A34A",duration:.25}},{P(aa - .4)});')
    pop(js, "#" + I("al"), aa - .3, P); fx(aa, "ding_sparkle")
    return h, js

def k_phrase(s, t, e, d, I, W, P, R, fx, t0):
    words = ["orbit", "maple", "lantern", "velvet", "canyon", "pixel", "harbor", "quartz", "meadow", "falcon", "ember", "tundra"]
    h = _mis(I, 2, "no offline recovery phrase")
    inner = f'<div class="hd">{ic("paper", 54)}<span>Recovery phrase</span></div><div class="gr">' + "".join(f'<span><i>{q + 1:02d}</i>{w}</span>' for q, w in enumerate(words)) + '</div>'
    h += _c("phr", I("c"), inner)
    h += (f'<div style="position:absolute;left:1150px;top:300px;display:flex;flex-direction:column;gap:26px;align-items:flex-start">'
          f'{pill(I("o"), "Save it offline", "gd", "download")}{pill(I("z"), "True zero-access encryption", "pu", "eyeoff", PURPLE)}</div>')
    js = []; pop(js, "#" + I("mn"), t + .05, P, 20, .9, .35); _rise(js, "#" + I("c"), t + .2, P)
    pop(js, "#" + I("o"), W("offline", t + 3.3), P); fx(W("offline", t + 3.3), "pop")
    pop(js, "#" + I("z"), W("zero", t + 6), P); fx(W("zero", t + 6), "pop")
    return h, js

def k_support(s, t, e, d, I, W, P, R, fx, t0):
    h = _c("sup", I("s"), f'{ic("headset", 100)}<b>Customer support</b><div class="kz">0 decryption keys</div><div class="rb" id="{I("rb")}">Reset key</div>')
    rows = [("key", "Password", "password"), ("paper", "Recovery phrase", "recovery")]
    h += _c("lost", I("l"), f'<div style="font:900 36px Montserrat;color:#1F1E1D">If you lose both</div>' + "".join(f'<div class="rw" id="{I(f"r{q}")}">{ic(icn, 40)}<span>{E(nm)}</span><span class="x">{ic("x", 26, RED, 7)}</span></div>' for q, (icn, nm, _) in enumerate(rows)))
    h += f'<div class="xrow" style="top:760px">{pill(I("nr"), "nobody can reset it", "rd", "lock", RED)}</div>'
    js = []; _rise(js, "#" + I("s"), t + .05, P)
    ra = W("reset", t + 1.6)
    js.append(f'tl.to("#{I("rb")}",{{background:"#DAD6CB",color:"#A3A199",duration:.3}},{P(ra)});tl.fromTo("#{I("rb")}",{{x:0}},{{x:10,duration:.06,yoyo:true,repeat:5}},{P(ra)});'); fx(ra, "error_buzz")
    pop(js, "#" + I("nr"), ra + .3, P)
    la = W("lose", ra + 1.2); _rise(js, "#" + I("l"), la - .3, P)
    last = la
    for q, (_, _, cue) in enumerate(rows):
        at = max(W(cue, last + .4), last + .3); last = at
        js.append(f'tl.fromTo("#{I(f"r{q}")}",{{opacity:0,x:-24}},{{opacity:1,x:0,duration:.3}},{P(at - .05)});'); fx(at, "pop")
    return h, js

def k_adtrack(s, t, e, d, I, W, P, R, fx, t0):
    h = _mis(I, 3, "ad-tracked AI chatbots")
    h += _c("chatw", I("c"), f'<div class="bb">{ic("robot", 36)}<span>Free AI chatbot</span></div><div class="q">My medical results say… what does it mean?</div>'
            f'<div class="a">{ic("robot", 40, MUTED)}<div style="flex:1;display:flex;flex-direction:column;gap:10px"><u style="width:90%"></u><u style="width:70%"></u></div></div>')
    tags = [("Ad profile", 1080, 300), ("Stored chats", 1120, 420), ("Model training", 1080, 540)]
    for q, (nm, x, y) in enumerate(tags):
        h += f'<div class="trk" id="{I(f"t{q}")}" style="left:{x}px;top:{y}px">{pill(I(f"tp{q}"), nm, "rd", "eye", RED)}</div>'
    js = []; pop(js, "#" + I("mn"), t + .05, P, 20, .9, .35); _rise(js, "#" + I("c"), t + .2, P)
    ta = W("tracked", t + 3.4)
    for q in range(3):
        js.append(f'tl.fromTo("#{I(f"t{q}")}",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:.35,ease:"back.out(1.6)"}},{P(ta - .3 + q * .25)});')
    fx(ta, "error_buzz")
    return h, js

def k_lumocard(s, t, e, d, I, W, P, R, fx, t0):
    h = _c("lumo", I("c"), f'{mark("lumo", 150)}<b>Lumo</b><em>by Proton</em>', "left:680px;top:200px")
    h += f'<div class="xrow" style="top:700px">{pill(I("p"), "Private, zero-logging AI assistant", "pu", "eyeoff", PURPLE)}</div>'
    js = [f'gsap.set("#{I("c")}",{{opacity:0}});tl.fromTo("#{I("c")}",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.5,ease:"back.out(1.7)"}},{P(t + .1)});',
          f'tl.fromTo("#{I("c")}",{{boxShadow:"0 30px 70px rgba(31,30,29,.13)"}},{{boxShadow:"0 0 0 6px #6D4AFF, 0 30px 80px rgba(109,74,255,.25)",duration:.35}},{P(W("lumo", t + 1.3))});']
    fx(W("lumo", t + 1.3), "ding_sparkle"); pop(js, "#" + I("p"), W("private", t + 2.3), P)
    return h, js

def cta_card(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xpanelw" style="top:640px"><div class="ctac" id="{I("cta")}"><div class="tg">PARTNER LINK · TOP OF THE DESCRIPTION</div>'
         f'<div class="hl">{ic("link2", 50, PURPLE, 5)}<span>Check out Proton via the partner link</span></div>'
         f'<div class="cps">{pill(I("f"), "Start $0 free today", "", "check", GREEN)}{pill(I("g"), "Grab the Proton Unlimited discount", "gd", None)}</div></div></div>')
    js = []
    ca = W("check", t + 5)
    js.append(f'gsap.set("#{I("cta")}",{{opacity:0}});tl.fromTo("#{I("cta")}",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{P(ca - .2)});'); fx(ca, "whoosh")
    pop(js, "#" + I("f"), W("free", ca + 3), P); pop(js, "#" + I("g"), W("grab", ca + 5), P); fx(W("grab", ca + 5), "pop")
    js.append(f'tl.fromTo("#{I("cta")}",{{boxShadow:"0 30px 70px rgba(31,30,29,.14), 0 0 0 4px #6D4AFF"}},{{boxShadow:"0 30px 70px rgba(31,30,29,.14), 0 0 0 10px rgba(109,74,255,.35)",duration:.8,yoyo:true,repeat:{max(int((e - ca) / .8) - 1, 1)},ease:"sine.inOut"}},{P(ca + .6)});')
    return h, js

K.NEW.update({"freecard": k_freecard, "freeapps": k_freeapps, "separate": k_separate, "bundle": k_bundle, "perks": k_perks, "half": k_half,
              "mistake1": k_mistake1, "phrase": k_phrase, "support": k_support, "adtrack": k_adtrack, "lumocard": k_lumocard})
