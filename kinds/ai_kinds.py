# Local AI tutorial (Ollama + Open WebUI + Whisper): motion kinds on top of the Creamy Gold kit.
# Reuses proton_kinds (roadmap, pills, cards) and p2_kinds (framed screen window) and re-skins them:
# brand accent = ink (Ollama/Open WebUI are black-and-white brands), roadmap marks = the 6 steps of this video.
# Rules: first element by t+0.1, every reveal on its spoken cue word, text at y <= 920, size boxes from text.
import kinds as K
import proton_kinds as PK
import p2_kinds as P2  # frame, vs2, ...
from proton_kinds import ic, pill, pop, E, INK, MUTED, RED, GREEN

ACC = "#1F1E1D"                    # brand accent (replaces Proton purple in .pu pills)
PK.PURPLE = ACC; P2.PURPLE = ACC
PK.IC.update({
    "wifi": '<path d="M6 24c15-14 37-14 52 0M14 33c10-9 26-9 36 0M22 42c6-5 14-5 20 0"/><circle cx="32" cy="51" r="3"/>',
    "wifioff": '<path d="M6 24c15-14 37-14 52 0M14 33c10-9 26-9 36 0M22 42c6-5 14-5 20 0"/><circle cx="32" cy="51" r="3"/><path d="M10 8l44 48"/>',
    "cable": '<rect x="18" y="22" width="28" height="24" rx="3"/><path d="M24 22v-9h16v9M26 31v6M32 31v6M38 31v6M32 46v13"/>',
    "monitor": '<rect x="6" y="8" width="52" height="36" rx="4"/><path d="M24 56h16M32 44v12"/>',
    "laptop": '<rect x="12" y="12" width="40" height="28" rx="3"/><path d="M4 48h56l-4 6H8z"/>',
    "server": '<rect x="10" y="10" width="44" height="18" rx="4"/><rect x="10" y="36" width="44" height="18" rx="4"/><path d="M18 19h4M18 45h4M32 19h14M32 45h14"/>',
    "receipt": '<path d="M16 6h32v52l-6-4-5 4-5-4-5 4-5-4-6 4z"/><path d="M24 20h16M24 28h16M24 36h10"/>',
    "eye": '<path d="M6 32c7-11 16-17 26-17s19 6 26 17c-7 11-16 17-26 17S13 43 6 32z"/><circle cx="32" cy="32" r="7"/>',
    "mic": '<rect x="23" y="6" width="18" height="32" rx="9"/><path d="M14 30a18 18 0 0 0 36 0M32 48v10M22 58h20"/>',
    "wrench": '<path d="M40 8a14 14 0 0 0-13 19L8 46l10 10 19-19A14 14 0 0 0 56 24l-9 9-9-3-3-9 9-9a14 14 0 0 0-4-4z"/>',
    "code": '<path d="M22 18L8 32l14 14M42 18l14 14-14 14M36 12l-8 40"/>',
    "download": '<path d="M32 8v32M18 28l14 14 14-14M10 52h44"/>',
    "term": '<rect x="6" y="10" width="52" height="44" rx="5"/><path d="M16 26l8 6-8 6M30 40h14"/>',
})
LOGOS = {"ollama": "logos/ollama.png", "owui": "logos/openwebui.png"}
def mark(k, size):
    if k in LOGOS:
        return f'<img src="assets/{LOGOS[k]}" alt="" style="width:{size}px;height:{size}px;object-fit:contain;display:block;flex:none" />'
    return ic(k, size, INK, 5)
PK.mark = mark                                   # the roadmap looks marks up at call time
PK.ROADK = ["ollama", "brain", "wrench", "owui", "mic", "wifioff"]

_road = PK.k_road
def k_road(s, *a):
    h, js = _road(s, *a)
    return h.replace("parts on our roadmap", "steps on our roadmap"), js

K.KIT_CSS += r'''
.xpill.pu { border-color: #1F1E1D; } .xpill.pu > i { background: #1F1E1D; }
.xpill.gn { border-color: #16A34A; color: #15803D; } .xpill.gn > i { background: #16A34A; }
.ac { position: absolute; display: flex; flex-direction: column; align-items: center; text-align: center; padding: 40px 30px 36px; }
.ac b { font: 900 46px/1.1 "Montserrat"; color: #1F1E1D; margin-top: 22px; }
.ac em { font: 600 26px/1.2 "JetBrains Mono", monospace; font-style: normal; color: #73726C; margin-top: 12px; }
.ac .lw { width: 150px; height: 150px; border-radius: 34px; background: #F7F5EF; display: flex; align-items: center; justify-content: center; }
.ac.dim > *:not(.rx) { opacity: .35; }
.rx { position: absolute; right: -26px; top: -26px; width: 104px; height: 104px; border-radius: 50%; background: #DC2626; display: flex; align-items: center; justify-content: center; box-shadow: 0 12px 28px rgba(220,38,38,.38); opacity: 0; }
.gx { position: absolute; right: -22px; top: -22px; min-width: 92px; height: 92px; padding: 0 18px; border-radius: 46px; background: #F2C200; color: #1F1E1D; font: 900 40px/92px "Montserrat"; text-align: center; box-shadow: 0 12px 28px rgba(232,176,0,.4); opacity: 0; }
.big0 { position: absolute; font: 900 300px/1 "Montserrat"; color: #1F1E1D; letter-spacing: 0; }
.big0 span { color: #E8B000; margin-right: 18px; }
.bub { position: absolute; left: 0; top: 0; width: 110px; height: 110px; margin: -55px 0 0 -55px; border-radius: 50%; background: #FFFFFF; box-shadow: 0 16px 36px rgba(31,30,29,.18); display: flex; align-items: center; justify-content: center; opacity: 0; }
.tw { position: absolute; left: 460px; top: 220px; width: 1000px; height: 420px; border-radius: 22px; background: #16171B; box-shadow: 0 40px 100px rgba(31,30,29,.22); overflow: hidden; }
.tw .tb { height: 52px; background: #26272C; display: flex; align-items: center; gap: 10px; padding: 0 20px; }
.tw .tb i { width: 14px; height: 14px; border-radius: 50%; display: block; background: #4A4B52; }
.tw .tb span { margin-left: 16px; font: 600 22px "JetBrains Mono", monospace; color: #A3A199; }
.tw .ln { padding: 40px 44px; font: 600 40px "JetBrains Mono", monospace; color: #E9E7E1; white-space: nowrap; }
.tw .cu { display: inline-block; width: 22px; height: 44px; background: #F2C200; vertical-align: -8px; margin-left: 8px; }
.strike { position: absolute; left: -10px; right: -10px; top: 50%; height: 6px; margin-top: -3px; border-radius: 3px; background: #DC2626; transform-origin: 0 50%; transform: scaleX(0); }
'''

def _in(js, sel, at, P, y=50, dur=.45):
    js.append(f'gsap.set("{sel}",{{opacity:0}});tl.fromTo("{sel}",{{opacity:0,y:{y}}},{{opacity:1,y:0,duration:{dur},ease:"expo.out"}},{P(at)});')

def _rx(js, I, cid, at, P, fx):
    js.append(f'tl.fromTo("#{I(cid + "x")}",{{opacity:0,scale:.3,rotate:-40}},{{opacity:1,scale:1,rotate:0,duration:.32,ease:"back.out(2.4)"}},{P(at)});'
              f'tl.to("#{I(cid)}",{{boxShadow:"0 0 0 5px rgba(220,38,38,.5), 0 30px 70px rgba(31,30,29,.13)",duration:.2}},{P(at)});'
              f'tl.to("#{I(cid)} > *:not(.rx)",{{opacity:.35,duration:.25}},{P(at + .1)});'); fx(at, "pop")

def _card(I, cid, x, y, w, inner, h=None):
    hh = f"height:{h}px;" if h else ""
    return f'<div class="xcard ac" id="{I(cid)}" style="left:{x}px;top:{y}px;width:{w}px;{hh}">{inner}<div class="rx" id="{I(cid + "x")}">{ic("x", 60, "#FFFFFF", 9)}</div></div>'

# ---------------------------------------------------------------- "No Wi-Fi, no cable"
def k_nonet(s, t, e, d, I, W, P, R, fx, t0):
    h = f'<div class="xmono" id="{I("hd")}" style="top:170px">no internet</div>'
    h += _card(I, "a", 500, 280, 420, f'<div class="lw">{ic("wifi", 110, INK, 5)}</div><b>Wi-Fi</b><em>off</em>', 400)
    h += _card(I, "b", 1000, 280, 420, f'<div class="lw">{ic("cable", 110, INK, 5)}</div><b>Cable</b><em>unplugged</em>', 400)
    js = []; pop(js, "#" + I("hd"), t + .05, P, 14, 1, .3, "power2.out")
    _in(js, "#" + I("a"), t + .08, P); _in(js, "#" + I("b"), t + .2, P)
    _rx(js, I, "a", W("wi", t + .25), P, fx); _rx(js, I, "b", W("cable", t + 1.2), P, fx)
    return h, js

# ---------------------------------------------------------------- "No subscription, no cloud account, no company reading your chats"
NOS = [("receipt", "Subscription", "monthly bill", "subscription"), ("cloud", "Cloud account", "sign-up", "cloud"),
       ("eye", "Company reading your chats", "", "company")]
def k_nos(s, t, e, d, I, W, P, R, fx, t0):
    h, js, last = "", [], t - .2
    for q, (icn, nm, sub, cue) in enumerate(NOS):
        x = 260 + q * 480
        h += _card(I, f"c{q}", x, 300, 440, f'<div class="lw">{ic(icn, 100, INK, 5)}</div><b>{E(nm)}</b>' + (f'<em>{E(sub)}</em>' if sub else ""), 420)
        at = max(W(cue, last + .6), last + .25, t + .05); last = at
        _in(js, "#" + I(f"c{q}"), at - .15, P, 40, .35); _rx(js, I, f"c{q}", at + .35, P, fx)
    return h, js

# ---------------------------------------------------------------- "It runs entirely on your own PC, and it costs $0"
def k_pc0(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xcard ac" id="{I("pc")}" style="left:330px;top:250px;width:620px;height:470px;justify-content:center">'
         f'{ic("monitor", 230, INK, 4)}<b>Your own PC</b><em>runs 100% locally</em></div>')
    h += f'<div class="xmono" id="{I("ct")}" style="left:1040px;right:auto;width:600px;top:300px">it costs</div>'
    h += f'<div class="big0" id="{I("z")}" style="left:1040px;width:600px;top:360px;text-align:center"><span>$</span>0</div>'
    js = []; _in(js, "#" + I("pc"), t + .05, P)
    js.append(f'tl.fromTo("#{I("pc")}",{{scale:1}},{{scale:1.04,duration:.25,yoyo:true,repeat:1}},{P(W("pc", t + 1.6))});'); fx(W("pc", t + 1.6), "pop")
    ca = W("costs", t + 2.6); pop(js, "#" + I("ct"), ca - .05, P, 14, 1, .3, "power2.out")
    za = W("0", ca + .3); pop(js, "#" + I("z"), za - .05, P, 60, .6, .45, "back.out(2)"); fx(za, "ding_sparkle")
    return h, js

# ---------------------------------------------------------------- online chatbot -> someone else's server  /  here it never leaves your desk
def k_travel(s, t, e, d, I, W, P, R, fx, t0):
    desk = s.get("mode") == "desk"
    L, Rx, Y = 300, 1260, 380
    h = _card(I, "me", L, Y, 360, f'<div class="lw">{ic("laptop", 110, INK, 5)}</div><b>You</b><em>your desk</em>', 360)
    h += _card(I, "sv", Rx, Y, 360, f'<div class="lw">{ic("server", 110, INK, 5)}</div><b>Their server</b><em>someone else\'s</em>', 360)
    h += (f'<svg style="position:absolute;left:0;top:0" width="1920" height="1080"><path id="{I("pa")}" d="M690 560 C 860 440, 1060 440, 1230 560" '
          f'fill="none" stroke="#CFCBC0" stroke-width="6" stroke-linecap="round" stroke-dasharray="2 18"/></svg>')
    h += f'<div class="bub" id="{I("bb")}">{ic("chat", 62, INK, 5)}</div>'
    js = []
    if not desk:
        h += f'<div class="xrow" style="top:250px">{pill(I("ob"), "online chatbot", "rd", "chat", RED)}</div>'
        _in(js, "#" + I("me"), t + .05, P); _in(js, "#" + I("sv"), t + .18, P)
        pop(js, "#" + I("ob"), W("chatbot", t + 1.2), P); fx(W("chatbot", t + 1.2), "pop")
        ta = W("travel", t + 2.6)
        js.append(f'tl.set("#{I("bb")}",{{opacity:1,x:690,y:560}},{P(W("words", ta - .3) - .05)});')
        js.append(f'tl.fromTo("#{I("bb")}",{{x:690,y:560}},{{keyframes:[{{x:960,y:470,duration:.5,ease:"sine.out"}},{{x:1230,y:560,duration:.5,ease:"sine.in"}}]}},{P(ta)});'); fx(ta, "whoosh")
        sa = W("server", ta + 1)
        js.append(f'tl.to("#{I("sv")}",{{boxShadow:"0 0 0 6px rgba(220,38,38,.55), 0 30px 70px rgba(31,30,29,.13)",duration:.25}},{P(sa)});'
                  f'tl.fromTo("#{I("sv")}",{{x:0}},{{x:8,duration:.06,yoyo:true,repeat:5}},{P(sa + .05)});'); fx(sa, "pop")
    else:
        js.append(f'gsap.set("#{I("sv")}",{{opacity:.3}});tl.fromTo("#{I("me")}",{{scale:1}},{{scale:1.05,duration:.35,ease:"back.out(2)"}},{P(t + .05)});')
        js.append(f'tl.set("#{I("bb")}",{{opacity:1,x:960,y:470}},{P(t)});'
                  f'tl.to("#{I("bb")}",{{keyframes:[{{x:690,y:560,duration:.5,ease:"sine.inOut"}},{{x:652,y:392,scale:.7,duration:.3}}]}},{P(t + .05)});')
        js.append(f'tl.fromTo("#{I("svx")}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.4)"}},{P(t + .3)});'); fx(t + .3, "pop")
        js.append(f'tl.to("#{I("me")}",{{boxShadow:"0 0 0 6px rgba(242,194,0,.6), 0 30px 70px rgba(31,30,29,.13)",duration:.3}},{P(t + .6)});')
        h += f'<div class="xrow" style="top:800px">{pill(I("dk"), "Never leaves your desk", "gd", "lock")}</div>'
        da = W("desk", t + 1.4); pop(js, "#" + I("dk"), da - .1, P); fx(da, "ding_sparkle")
    return h, js

# ---------------------------------------------------------------- "Even if you've never opened a terminal..."
def k_termnew(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="tw" id="{I("w")}"><div class="tb"><i></i><i></i><i></i><span>Terminal</span></div>'
         f'<div class="ln">C:\\Users\\you&gt;<span class="cu" id="{I("cu")}"></span></div></div>')
    h += f'<div class="xrow" style="top:700px">{pill(I("p1"), "Never opened a terminal?", "", "term")}{pill(I("p2"), "You can follow along", "gn", "check", GREEN)}</div>'
    js = []; _in(js, "#" + I("w"), t + .05, P)
    js.append(f'tl.fromTo("#{I("cu")}",{{opacity:1}},{{opacity:0,duration:.3,repeat:{max(int(d / .6), 1)},yoyo:true,ease:"steps(1)"}},{P(t + .3)});')
    a1 = W("terminal", t + 1.2); pop(js, "#" + I("p1"), a1 - .05, P); fx(a1, "pop")
    a2 = W("follow", a1 + 1.2); pop(js, "#" + I("p2"), a2 - .05, P); fx(a2, "pop")
    return h, js

# ---------------------------------------------------------------- three tools
TOOLS = [("ollama", "Ollama", "the engine", "olama", "engine"), ("owui", "Open WebUI", "the screen", "openwebui", "screen"),
         ("mic", "Whisper", "voice → text", "whisper", "voice")]
def k_tools3(s, t, e, d, I, W, P, R, fx, t0):
    h = f'<div class="xcap" id="{I("hd")}" style="top:150px">3 free tools</div>'
    js = []; pop(js, "#" + I("hd"), W("three", t + .2) - .05, P, 20, .9)
    last = t
    for q, (k, nm, role, cue, rcue) in enumerate(TOOLS):
        x = 250 + q * 490
        h += (f'<div class="xcard ac" id="{I(f"c{q}")}" style="left:{x}px;top:270px;width:440px;height:440px">'
              f'<div class="lw">{mark(k, 120)}</div><b>{E(nm)}</b><em id="{I(f"r{q}")}">{E(role)}</em></div>')
        at = max(W(cue, last + 1.2), last + .3); last = at
        _in(js, "#" + I(f"c{q}"), at - .1, P, 60, .45); fx(at, "whoosh")
        ra = W(rcue, at + .8); js.append(f'gsap.set("#{I(f"r{q}")}",{{opacity:0}});tl.fromTo("#{I(f"r{q}")}",{{opacity:0,y:12}},{{opacity:1,y:0,duration:.3}},{P(ra - .05)});')
        js.append(f'tl.to("#{I(f"c{q}")}",{{boxShadow:"0 0 0 6px rgba(242,194,0,.55), 0 30px 70px rgba(31,30,29,.13)",duration:.25}},{P(at)});')
        if q: js.append(f'tl.to("#{I(f"c{q-1}")}",{{boxShadow:"0 30px 70px rgba(31,30,29,.13), 0 0 0 1px rgba(31,30,29,.05)",duration:.25}},{P(at)});')
    return h, js

# ---------------------------------------------------------------- "All three are free, and their code is public..."
def k_free3(s, t, e, d, I, W, P, R, fx, t0):
    h, js = "", []
    for q, (k, nm, *_) in enumerate(TOOLS):
        x = 480 + q * 360
        h += (f'<div class="xcard ac" id="{I(f"t{q}")}" style="left:{x}px;top:230px;width:240px;height:250px;padding:36px 20px">'
              f'{mark(k, 110)}<b style="font-size:32px">{E(nm)}</b><div class="gx" id="{I(f"g{q}")}">$0</div></div>')
        _in(js, "#" + I(f"t{q}"), t + .05 + q * .1, P, 40, .4)
    fa = W("free", t + .7)
    for q in range(3):
        js.append(f'tl.fromTo("#{I(f"g{q}")}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.4)"}},{P(fa + q * .1)});')
    fx(fa, "ding_sparkle")
    h += f'<div class="xrow" style="top:610px">{pill(I("p1"), "Public code", "pu", "code")}{pill(I("p2"), "Anyone can check it", "", "eye")}</div>'
    a1 = W("code", fa + 1); pop(js, "#" + I("p1"), a1 - .05, P); fx(a1, "pop")
    a2 = W("check", a1 + 1.2); pop(js, "#" + I("p2"), a2 - .05, P); fx(a2, "pop")
    return h, js

# ---------------------------------------------------------------- "No hidden fees, no trial that runs out after a week"
def k_nofees(s, t, e, d, I, W, P, R, fx, t0):
    items = [("receipt", "Hidden fees", "hidden"), ("clock", "Trial that runs out after a week", "trial")]
    h, js, last = "", [], t - .3
    for q, (icn, txt, cue) in enumerate(items):
        y = 340 + q * 200
        h += (f'<div class="xrow" style="top:{y}px"><div style="position:relative;display:inline-flex" id="{I(f"w{q}")}">'
              f'{pill(I(f"p{q}"), txt, "", icn).replace("class=\"xpill ", "style=\"font-size:52px;padding:26px 46px\" class=\"xpill ")}<i class="strike" id="{I(f"s{q}")}"></i></div></div>')
        at = max(W(cue, last + .6), last + .3, t + .05); last = at
        pop(js, "#" + I(f"w{q}"), at - .1, P, 30, .9)
        js.append(f'tl.to("#{I(f"s{q}")}",{{scaleX:1,duration:.3,ease:"power2.out"}},{P(at + .35)});'
                  f'tl.to("#{I(f"p{q}")}",{{opacity:.45,duration:.25}},{P(at + .45)});'); fx(at + .35, "pop")
    return h, js

# ---------------------------------------------------------------- "keep your internet on until step six. Let's go!"
def k_wifion(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xcard ac" id="{I("c")}" style="left:660px;top:200px;width:600px;height:400px;justify-content:center">'
         f'<div class="lw" style="background:#DCFCE7">{ic("wifi", 110, GREEN, 5)}</div><b>Internet: ON</b><em>for now</em></div>')
    h += f'<div class="xrow" style="top:660px">{pill(I("p0"), "Everything is free", "gn", "check", GREEN)}{pill(I("p1"), "A few gigabytes", "", "download")}{pill(I("p2"), "Keep it on until Step 06", "gd", None)}</div>'
    h += f'<div class="xcap" id="{I("go")}" style="top:790px;color:#B98500">let\'s go</div>'
    js = []; _in(js, "#" + I("c"), t + .05, P)
    a0 = W("free", t + 2.4); pop(js, "#" + I("p0"), a0 - .1, P); fx(a0, "pop")
    a1 = W("gigabytes", a0 + 1.5); pop(js, "#" + I("p1"), a1 - .1, P); fx(a1, "pop")
    a2 = W("keep", a1 + .8); pop(js, "#" + I("p2"), a2 - .05, P); fx(a2, "pop")
    ga = W("lets", a2 + 2); pop(js, "#" + I("go"), ga - .05, P, 30, .8); fx(ga, "whoosh")
    return h, js

K.NEW.update({"road": k_road, "nonet": k_nonet, "nos": k_nos, "pc0": k_pc0, "travel": k_travel, "termnew": k_termnew,
              "tools3": k_tools3, "free3": k_free3, "nofees": k_nofees, "wifion": k_wifion})
