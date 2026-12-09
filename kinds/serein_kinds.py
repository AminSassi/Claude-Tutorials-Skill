# Serein short tutorial: custom kinds for the Creamy Gold kit. Builds on proton_kinds (CSS, icons, pill/pop) and
# p2_kinds (frame window). Brand accent = Serein blue #506DDC. Text stays at y <= 920; bottom-right (x>1268, y>836)
# is kept clear for the Subscribe overlay. Every reveal lands on its spoken word.
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import kinds as K
import proton_kinds as PK
import p2_kinds  # noqa: F401  (frame kind + window CSS)
from proton_kinds import ic, pill, pop, E, INK, MUTED, RED, GREEN

BLUE, BLUES = "#506DDC", "#E6ECFF"
PK.IC.update({
    "download": '<path d="M32 8v32M18 28l14 14 14-14"/><path d="M10 48v8h44v-8"/>',
    "gear": '<circle cx="32" cy="32" r="9"/><path d="M32 6v8M32 50v8M6 32h8M50 32h8M13.6 13.6l5.7 5.7M44.7 44.7l5.7 5.7M13.6 50.4l5.7-5.7M44.7 19.3l5.7-5.7"/>',
    "plug": '<path d="M24 6v14M40 6v14M16 20h32v10a16 16 0 0 1-32 0z"/><path d="M32 46v12"/>',
    "thumb": '<path d="M22 28l10-20c5 0 8 3 7 8l-2 8h14c4 0 6 4 5 7l-5 17c-1 3-3 4-6 4H22z"/><rect x="8" y="28" width="12" height="28" rx="2"/>',
    "bell": '<path d="M16 44V30a16 16 0 0 1 32 0v14l5 6H11z"/><path d="M27 54a5 5 0 0 0 10 0"/>',
    "mic": '<rect x="24" y="6" width="16" height="30" rx="8"/><path d="M14 30a18 18 0 0 0 36 0M32 48v10"/>',
    "screen": '<rect x="6" y="10" width="52" height="34" rx="4"/><path d="M22 56h20M32 44v12"/>',
    "chip": '<rect x="16" y="16" width="32" height="32" rx="4"/><path d="M24 8v8M32 8v8M40 8v8M24 48v8M32 48v8M40 48v8M8 24h8M8 32h8M8 40h8M48 24h8M48 32h8M48 40h8"/>',
    "trash": '<path d="M10 16h44M24 16V9h16v7M15 16l3 40h28l3-40"/><path d="M27 26v20M37 26v20"/>',
    "file": '<path d="M18 6h20l10 10v42H18z"/><path d="M38 6v10h10"/>',
})
def slogo(size, extra=""):
    return f'<img src="assets/logos/serein_mark.png" alt="" style="width:{size}px;height:{size}px;border-radius:{int(size * .23)}px;display:block;flex:none;{extra}" />'

K.KIT_CSS += r'''
.xpill.bl { border-color: #506DDC; } .xpill.bl > i { background: #506DDC; }
.xpill.ok { border-color: #16A34A; } .xpill.ok > i { background: #16A34A; }
.sline { position: absolute; left: 300px; top: 327px; height: 6px; border-radius: 3px; }
.sline.d { width: 1320px; background: repeating-linear-gradient(90deg, #CFCBC0 0 4px, transparent 4px 18px); }
.sline.g { width: 0; background: #E8B000; }
.snode { position: absolute; width: 110px; height: 110px; margin: -55px 0 0 -55px; border-radius: 50%; background: #FFFFFF; border: 6px solid #CFCBC0; box-shadow: 0 10px 26px rgba(31,30,29,.12); display: flex; align-items: center; justify-content: center; }
.snode .xchk { right: -8px; top: -8px; width: 40px; height: 40px; }
.slab { position: absolute; width: 420px; margin-left: -210px; text-align: center; font: 800 34px/1.12 "Montserrat"; color: #73726C; }
.slab b { display: block; font: 600 24px "JetBrains Mono", monospace; color: #B98500; margin-bottom: 6px; }
.swin { left: 460px; top: 230px; width: 1000px; height: 560px; overflow: hidden; }
.swin .tb { height: 56px; background: #2B2D31; display: flex; align-items: center; padding: 0 22px; gap: 12px; font: 700 24px "Montserrat"; color: #DBDEE1; }
.swin .tb i { width: 14px; height: 14px; border-radius: 50%; background: #4E5058; display: block; }
.swin .bd { position: absolute; left: 0; right: 0; top: 56px; bottom: 0; background: #313338; display: flex; }
.swin .rail { width: 90px; background: #1E1F22; display: flex; flex-direction: column; align-items: center; gap: 16px; padding-top: 18px; }
.swin .rail u { width: 52px; height: 52px; border-radius: 16px; background: #3A3C42; display: block; }
.swin .smgs { flex: 1; padding: 30px 34px; display: flex; flex-direction: column; gap: 26px; }
.swin .smg { display: flex; gap: 18px; align-items: center; } .swin .smg s { width: 54px; height: 54px; border-radius: 50%; background: #4E5058; display: block; flex: none; }
.swin .smg div { display: flex; flex-direction: column; gap: 10px; } .swin .smg u { display: block; height: 14px; border-radius: 7px; background: #4E5058; }
.sbrow { position: absolute; left: 0; right: 0; top: 0; height: 120px; background: #DEE1E6; transform-origin: 50% 0; }
.sbrow .tabs { height: 54px; display: flex; align-items: flex-end; padding-left: 24px; gap: 8px; }
.sbrow .tab { height: 42px; width: 300px; background: #FFFFFF; border-radius: 12px 12px 0 0; display: flex; align-items: center; padding: 0 18px; gap: 12px; font: 700 20px "Montserrat"; color: #3C4043; }
.sbrow .url { margin: 10px 24px 0; height: 46px; border-radius: 23px; background: #FFFFFF; display: flex; align-items: center; padding: 0 20px; font: 600 21px "JetBrains Mono", monospace; color: #5F6368; }
.scard { position: absolute; background: #FFFFFF; border-radius: 26px; box-shadow: 0 30px 70px rgba(31,30,29,.13), 0 0 0 1px rgba(31,30,29,.05); padding: 40px 30px 34px; display: flex; flex-direction: column; align-items: center; text-align: center; }
.scard b { font: 900 40px/1.1 "Montserrat"; color: #1F1E1D; margin-top: 22px; text-transform: uppercase; letter-spacing: -.01em; }
.scard em { font: 600 24px "JetBrains Mono", monospace; font-style: normal; color: #73726C; margin-top: 12px; }
.scard .ci { width: 120px; height: 120px; border-radius: 50%; display: flex; align-items: center; justify-content: center; }
.scard.gold { box-shadow: 0 0 0 6px #F2C200, 0 30px 80px rgba(242,194,0,.25); }
.sbig { font: 900 120px/1 "Montserrat"; color: #1F1E1D; letter-spacing: -.03em; }
.sslab { position: absolute; left: 560px; width: 800px; height: 128px; padding: 0 40px; display: flex; align-items: center; gap: 30px; }
.sslab b { font: 900 54px "Montserrat"; color: #1F1E1D; } .sslab em { margin-left: auto; font: 600 26px "JetBrains Mono", monospace; font-style: normal; color: #73726C; }
.szero { width: 380px; height: 330px; position: absolute; }
.szero .z { font: 900 150px/1 "Montserrat"; color: #DC2626; }
.szero .st { position: absolute; left: 40px; right: 40px; top: 36%; height: 10px; margin-top: -5px; border-radius: 5px; background: #DC2626; transform-origin: 0 50%; transform: scaleX(0); }
.sbar { width: 700px; position: absolute; padding: 40px 44px 36px; }
.sbar .hd { display: flex; align-items: center; gap: 20px; margin-bottom: 18px; }
.sbar .hd b { font: 900 42px "Montserrat"; color: #1F1E1D; text-transform: uppercase; }
.sbar .hd em { font: 600 24px "JetBrains Mono", monospace; font-style: normal; color: #73726C; display: block; margin-top: 4px; text-transform: none; }
.sbar .rw { margin-top: 26px; } .sbar .rw .lb { display: flex; justify-content: space-between; align-items: baseline; font: 700 28px "Montserrat"; color: #73726C; }
.sbar .rw .lb span { font: 900 54px "Montserrat"; color: #1F1E1D; } .sbar .rw .tr { height: 22px; border-radius: 11px; background: #ECE9E1; margin-top: 12px; overflow: hidden; }
.sbar .rw .tr i { display: block; height: 100%; border-radius: 11px; transform-origin: 0 50%; transform: scaleX(0); }
.sacc { width: 520px; height: 380px; position: absolute; }
.skey { position: absolute; width: 230px; height: 230px; border-radius: 34px; background: #FFFFFF; border: 4px solid #E3DFD4; box-shadow: 0 16px 0 #D9D4C7, 0 36px 60px rgba(31,30,29,.16); display: flex; align-items: center; justify-content: center; }
.sbub { position: absolute; padding: 26px 34px; border-radius: 24px; background: #FFFFFF; box-shadow: 0 24px 60px rgba(31,30,29,.13), 0 0 0 1px rgba(31,30,29,.05); font: 700 34px "Montserrat"; color: #1F1E1D; display: flex; align-items: center; gap: 18px; }
.sbub .ed { font: 600 22px "JetBrains Mono", monospace; color: #506DDC; padding: 6px 14px; border-radius: 10px; background: #E6ECFF; }
.scaret { display: inline-block; width: 4px; height: 38px; background: #506DDC; }
.schat { left: 380px; top: 190px; width: 880px; height: 600px; overflow: hidden; background: #313338; }
.schat .col { position: absolute; left: 0; right: 0; top: 0; padding: 30px 40px; display: flex; flex-direction: column; gap: 30px; }
.schat .smg { display: flex; gap: 18px; } .schat .smg s { width: 56px; height: 56px; border-radius: 50%; display: block; flex: none; }
.schat .smg > div { display: flex; flex-direction: column; gap: 11px; padding-top: 4px; } .schat .smg u { display: block; height: 15px; border-radius: 8px; background: #4E5058; }
.sreact { display: flex; gap: 10px; margin-top: 6px; } .sreact span { padding: 6px 14px; border-radius: 12px; background: #3A3C66; border: 2px solid #5865F2; font: 700 26px "Montserrat"; color: #DBDEE1; }
.sphoto { position: absolute; border-radius: 22px; overflow: hidden; box-shadow: 0 30px 70px rgba(31,30,29,.18), 0 0 0 1px rgba(31,30,29,.06); }
.sphoto img { display: block; width: 100%; height: 100%; object-fit: cover; }
.svault { left: 1040px; top: 250px; width: 520px; height: 420px; }
.stok { position: absolute; padding: 18px 28px; border-radius: 18px; background: #FBF0CC; border: 3px solid #F2C200; font: 700 30px "JetBrains Mono", monospace; color: #1F1E1D; display: flex; align-items: center; gap: 14px; }
.stxt { left: 300px; top: 300px; width: 460px; height: 320px; }
'''

def show(js, sel, at, P, y=50, dur=.45):
    js.append(f'gsap.set("{sel}",{{opacity:0}});tl.fromTo("{sel}",{{opacity:0,y:{y}}},{{opacity:1,y:0,duration:{dur},ease:"expo.out"}},{P(at)});')

# ---------------------------------------------------------------- 3-step roadmap (intro on the first callback, recap at the end)
NX3 = [460, 960, 1460]; NY3 = 330
RICON = ["download", "chat", "plug"]
def k_road3(s, t, e, d, I, W, P, R, fx, t0):
    road = K._S.ROAD; subs = K._S.ROADSUB
    act = s.get("act", -1); mode = s.get("mode", "step")
    h = f'<div class="sline d" id="{I("dl")}"></div><div class="sline g" id="{I("gl")}"></div>'
    for q in range(3):
        done = (mode == "step" and q < act)
        h += (f'<div class="snode" id="{I(f"n{q}")}" style="left:{NX3[q]}px;top:{NY3}px">{ic(RICON[q], 54, INK if (done or q == act) else "#A3A199", 5)}'
              + (f'<span class="xchk">{ic("check", 24, "#FFFFFF", 9)}</span>' if done else "")
              + (f'<span class="xchk" id="{I(f"ck{q}")}" style="opacity:0">{ic("check", 24, "#FFFFFF", 9)}</span>' if mode == "recap" else "") + '</div>')
        blur = "" if (done or q == act or mode == "recap") else "filter:blur(8px);"
        h += f'<div class="slab" id="{I(f"l{q}")}" style="left:{NX3[q]}px;top:{NY3 + 82}px;{blur}"><b>STEP {q + 1:02d}</b>{E(road[q])}</div>'
    js = []
    if s.get("intro"):
        js.append(f'tl.fromTo("#{I("dl")}",{{scaleX:0,transformOrigin:"0 50%"}},{{scaleX:1,duration:.5,ease:"power2.out"}},{P(t)});')
        for q in range(3):
            js.append(f'gsap.set(["#{I(f"n{q}")}","#{I(f"l{q}")}"],{{opacity:0}});tl.fromTo(["#{I(f"n{q}")}","#{I(f"l{q}")}"],{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.32,ease:"back.out(2)"}},{P(t + .05 + q * .12)});')
        fx(t + .05, "pop")
    if mode == "step":
        x0 = NX3[act - 1] - 300 if act > 0 else 0
        la = t + (.45 if s.get("intro") else .15)
        js.append(f'gsap.set("#{I("gl")}",{{width:{x0}}});tl.to("#{I("gl")}",{{width:{NX3[act] - 300},duration:.55,ease:"power2.inOut"}},{P(la - .2)});')
        js.append(f'tl.to("#{I(f"n{act}")}",{{borderColor:"#E8B000",boxShadow:"0 0 0 14px rgba(242,194,0,.22), 0 10px 26px rgba(31,30,29,.12)",scale:1.18,duration:.35,ease:"back.out(2)"}},{P(la + .3)});')
        js.append(f'tl.to("#{I(f"l{act}")}",{{color:"#1F1E1D",scale:1.08,duration:.35}},{P(la + .3)});')
        for k in range(3):
            if k > act: js.append(f'tl.to(["#{I(f"n{k}")}","#{I(f"l{k}")}"],{{opacity:.45,duration:.3}},{P(la + .3)});')
        fx(la + .3, "whoosh")
        chips = s.get("chips", [])
        cp = "".join(pill(I(f"c{k}"), tx, "sm" + (" bl" if k == len(chips) - 1 else ""), None) for k, (tx, _) in enumerate(chips))
        h += (f'<div class="xpanelw" style="top:560px"><div class="xpanel" id="{I("pn")}"><div class="hd">{slogo(60)}<b>{act + 1:02d} &nbsp;{E(road[act])}</b><em>{E(subs[act])}</em></div>'
              f'<div class="cps">{cp}</div></div></div>')
        js.append(f'gsap.set("#{I("pn")}",{{opacity:0}});tl.fromTo("#{I("pn")}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(la + .4)});')
        last = la + .5
        for k, (_, cue) in enumerate(chips):
            at = max(W(cue, last + .5) if cue else last + .4, last + .25); last = at
            pop(js, "#" + I(f"c{k}"), at - .05, P, 18, .85, .3); fx(at, "pop")
        return h, js
    # recap: line completes, each step gets its check on its cue, then the comment / like / subscribe row
    js.append(f'gsap.set("#{I("gl")}",{{width:{NX3[2] - 300}}});tl.to("#{I("gl")}",{{width:1320,duration:.6}},{P(t)});')
    last = t + .1
    for q, cue in enumerate(s.get("ats", [None] * 3)):
        at = max(W(cue, last + .4) if cue else last + .4, last + .25); last = at
        js.append(f'tl.fromTo("#{I(f"ck{q}")}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.5)"}},{P(at)});'
                  f'tl.fromTo("#{I(f"n{q}")}",{{scale:1}},{{scale:1.15,duration:.18,yoyo:true,repeat:1}},{P(at)});'); fx(at, "pop")
    cta = [("Drop a comment", "comment", "", "chat"), ("Hit like", "like", "gd", "thumb"), ("Subscribe", "subscribe", "rd", "bell")]
    h += '<div class="xrow" style="top:600px;left:200px;right:560px">' + "".join(pill(I(f"t{q}"), tx, cl, icn, RED if cl == "rd" else INK) for q, (tx, _, cl, icn) in enumerate(cta)) + '</div>'
    last = t + .3
    for q, (_, cue, _, _) in enumerate(cta):
        at = max(W(cue, last + .6), last + .3); last = at; pop(js, "#" + I(f"t{q}"), at - .05, P); fx(at, "pop")
    return h, js

# ---------------------------------------------------------------- hook: the official app is a web browser in disguise
def k_browserapp(s, t, e, d, I, W, P, R, fx, t0):
    msgs = "".join(f'<div class="smg"><s></s><div><u style="width:{w1}px"></u><u style="width:{w2}px"></u></div></div>' for w1, w2 in [(180, 420), (140, 520), (210, 330), (160, 470)])
    h = (f'<div class="xmono" id="{I("lb")}" style="top:150px">the official discord app</div>'
         f'<div class="xcard swin" id="{I("w")}"><div class="tb"><i></i><i></i><i></i><span style="margin-left:14px">Discord</span></div>'
         f'<div class="bd"><div class="rail"><u></u><u></u><u></u><u></u></div><div class="msgs">{msgs}</div></div>'
         f'<div class="sbrow" id="{I("br")}"><div class="tabs"><div class="tab">{ic("globe", 26, "#3C4043", 4)}Discord</div></div>'
         f'<div class="url">chromium · electron runtime</div></div></div>')
    h += (f'<div class="xrow" style="top:830px">{pill(I("p1"), "Web browser", "rd", "globe", RED)}'
          f'{pill(I("p2"), "pretending to be a desktop app", "", None)}</div>')
    js = []; show(js, "#" + I("w"), t, P); pop(js, "#" + I("lb"), t + .05, P, 14, 1)
    ba = W("browser", t + 2.3)
    js.append(f'gsap.set("#{I("br")}",{{scaleY:0}});tl.to("#{I("br")}",{{scaleY:1,duration:.45,ease:"expo.out"}},{P(ba - .1)});')
    js.append(f'tl.to("#{I("w")}",{{boxShadow:"0 0 0 6px #DC2626, 0 30px 80px rgba(220,38,38,.20)",duration:.35}},{P(ba)});')
    pop(js, "#" + I("p1"), ba, P); fx(ba, "whoosh")
    pa = W("pretending", ba + .4); pop(js, "#" + I("p2"), pa, P); fx(pa, "pop")
    js.append(f'tl.fromTo("#{I("w")}",{{scale:1}},{{scale:1.03,duration:{d:.2f},ease:"none"}},{P(t)});')
    return h, js

# ---------------------------------------------------------------- hook: what if it were native
def k_native(s, t, e, d, I, W, P, R, fx, t0):
    cards = [("gear", "Written natively in Rust", "rust", "rust", BLUES, BLUE), ("bolt", "Opens instantly", "zero wait", "instantly", "#FBF0CC", "#B98500"),
             (None, "less memory", "≈ 9× lighter", "nine", "#FFFFFF", INK)]
    h = f'<div class="xmono" id="{I("q")}" style="top:170px">what if your discord client was&hellip;</div>'
    js = []; pop(js, "#" + I("q"), t + .05, P, 14, 1)
    last = t
    for q, (icn, title, sub, cue, bg, col) in enumerate(cards):
        x = 170 + q * 540
        top = (f'<div class="ci" style="background:{bg}">{ic(icn, 70, col, 5)}</div>' if icn else '<div class="sbig">9×</div>')
        h += f'<div class="scard{" gold" if q == 2 else ""}" id="{I(f"c{q}")}" style="left:{x}px;top:290px;width:500px;height:400px">{top}<b>{E(title)}</b><em>{E(sub)}</em></div>'
        at = max(W(cue, last + 1.5), last + .4) if q else max(W("natively", t + 1.8) - .1, t + .2); last = at
        js.append(f'gsap.set("#{I(f"c{q}")}",{{opacity:0}});tl.fromTo("#{I(f"c{q}")}",{{opacity:0,y:60,scale:.94}},{{opacity:1,y:0,scale:1,duration:.45,ease:"back.out(1.5)"}},{P(at)});'); fx(at, "pop")
    return h, js

# ---------------------------------------------------------------- meet Serein
def k_meet(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xbarw" style="top:150px"><div id="{I("lg")}">{slogo(210, "box-shadow:0 30px 70px rgba(45,36,124,.30)")}</div></div>'
         f'<div class="xtitle" id="{I("tt")}" style="top:400px;font-size:120px">SEREIN</div>'
         f'<div class="xmono" id="{I("sb")}" style="top:540px">open-source desktop client for discord</div>')
    chips = [("Free", "free", "gd", None), ("Open source", "open", "bl", None), ("MIT + Apache", "mit", "", None)]
    h += '<div class="xrow" style="top:640px">' + "".join(pill(I(f"c{q}"), tx, cl, icn) for q, (tx, _, cl, icn) in enumerate(chips)) + '</div>'
    js = []
    js.append(f'gsap.set("#{I("lg")}",{{opacity:0}});tl.fromTo("#{I("lg")}",{{opacity:0,scale:.4,rotation:-12}},{{opacity:1,scale:1,rotation:0,duration:.6,ease:"back.out(1.8)"}},{P(t)});'); fx(t, "whoosh")
    sa = W("serein", t + .3); show(js, "#" + I("tt"), sa - .05, P, 40)
    show(js, "#" + I("sb"), W("desktop", sa + 1.5) - .1, P, 20, .35)
    last = sa + .5
    for q, (_, cue, _, _) in enumerate(chips):
        at = max(W(cue, last + .8), last + .3); last = at; pop(js, "#" + I(f"c{q}"), at - .05, P); fx(at, "pop")
    return h, js

# ---------------------------------------------------------------- built with Rust, egui, wgpu
def k_stack(s, t, e, d, I, W, P, R, fx, t0):
    rows = [("Rust", "the language", "rust", "gear"), ("egui", "immediate-mode UI", "egui", "screen"), ("wgpu", "GPU rendering", "wgpu", "chip")]
    h = f'<div class="xmono" id="{I("hd")}" style="top:170px">built with</div>'
    js = []; pop(js, "#" + I("hd"), t + .05, P, 14, 1)
    last = t
    for q, (nm, sub, cue, icn) in enumerate(rows):
        h += f'<div class="xcard sslab" id="{I(f"r{q}")}" style="top:{260 + q * 160}px">{ic(icn, 64, BLUE, 5)}<b>{nm}</b><em>{sub}</em></div>'
        at = max(W(cue, last + .6), last + .25); last = at
        js.append(f'gsap.set("#{I(f"r{q}")}",{{opacity:0}});tl.fromTo("#{I(f"r{q}")}",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:.4,ease:"expo.out"}},{P(at - .05)});'); fx(at, "pop")
    return h, js

# ---------------------------------------------------------------- zero Electron / Node JS / telemetry
def k_zeros(s, t, e, d, I, W, P, R, fx, t0):
    items = [("Electron", "electron"), ("Node JS", "node"), ("Telemetry", "telemetry")]
    h = ""; js = []; last = t - .3
    for q, (nm, cue) in enumerate(items):
        x = 210 + q * 520
        h += (f'<div class="xcard szero" id="{I(f"z{q}")}" style="left:{x}px;top:300px"><div style="display:flex;flex-direction:column;align-items:center;padding-top:40px">'
              f'<div class="z">0</div><b style="font:900 46px Montserrat;color:#1F1E1D;margin-top:16px;text-transform:uppercase">{nm}</b></div><div class="st" id="{I(f"s{q}")}"></div></div>')
        at = max(W(cue, last + 1), last + .3) if q else t + .05; last = at
        js.append(f'gsap.set("#{I(f"z{q}")}",{{opacity:0}});tl.fromTo("#{I(f"z{q}")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.4,ease:"back.out(1.6)"}},{P(at - .1)});')
        js.append(f'tl.to("#{I(f"s{q}")}",{{scaleX:1,duration:.3,ease:"power2.out"}},{P(at + .25)});'); fx(at + .25, "pop")
    return h, js

# ---------------------------------------------------------------- benchmark bars (developers' figures, macOS, VC + 60 fps stream)
def k_bars(s, t, e, d, I, W, P, R, fx, t0):
    def card(cid, x, title, sub, icon, col, rows):
        rr = "".join(f'<div class="rw" id="{cid}w{q}"><div class="lb">{lb}<span id="{cid}v{q}">0</span></div><div class="tr"><i id="{cid}b{q}" style="background:{col};width:{wd}%"></i></div></div>'
                     for q, (lb, wd) in enumerate(rows))
        return f'<div class="xcard sbar" id="{cid}" style="left:{x}px;top:190px"><div class="hd">{icon}<div><b>{E(title)}</b><em>{E(sub)}</em></div></div>{rr}</div>'
    L, Rr = I("L"), I("R")
    h = card(L, 160, "Official Discord", "Electron · 7 helper processes", ic("globe", 64, RED, 5), RED, [("RAM", 100), ("CPU", 100)])
    h += card(Rr, 1060, "Serein", "one single process", slogo(64), BLUE, [("RAM", 11), ("CPU", 35)])
    h += f'<div class="xmono" id="{I("ft")}" style="top:780px;font-size:24px">developers&rsquo; benchmark &middot; voice channel + 60 fps screen stream</div>'
    js = [f'gsap.set(["#{L}","#{Rr}"],{{opacity:0}});tl.fromTo("#{L}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(t)});']
    pop(js, "#" + I("ft"), t + .2, P, 10, 1)
    def count(cid, q, to, suf, at, dec=0):
        js.append(f'(function(){{var o={{v:0}},el=document.getElementById("{cid}v{q}");tl.fromTo(o,{{v:0}},{{v:{to},duration:.9,ease:"power2.out",onUpdate:()=>{{el.textContent=Math.round(o.v).toLocaleString("en-US")+"{suf}";}}}},{P(at)});}})();')
        js.append(f'tl.to("#{cid}b{q}",{{scaleX:1,duration:.9,ease:"power2.out"}},{P(at)});'); fx(at, "pop")
    count(L, 0, 1180, " MB", W("1", t + 1.4) - .1)
    count(L, 1, 23, "%", W("23", t + 5) - .1)
    sa = W("serein", t + 7.3)
    js.append(f'tl.fromTo("#{Rr}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(sa - .1)});'); fx(sa, "whoosh")
    js.append(f'tl.to("#{Rr}",{{boxShadow:"0 0 0 6px #F2C200, 0 30px 80px rgba(242,194,0,.25)",duration:.4}},{P(W("single", sa + 1.6))});')
    count(Rr, 0, 130, " MB", W("130", sa + 3) - .1)
    count(Rr, 1, 8, "%", W("8", sa + 5) - .1)
    return h, js

# ---------------------------------------------------------------- use an account you are willing to risk
def k_risk(s, t, e, d, I, W, P, R, fx, t0):
    def acc(cid, x, title, sub, col, mark, soft):
        return (f'<div class="xcard sacc" id="{cid}" style="left:{x}px;top:260px"><div style="display:flex;flex-direction:column;align-items:center;padding-top:46px">'
                f'<div style="width:130px;height:130px;border-radius:50%;background:{soft};display:flex;align-items:center;justify-content:center">{ic("user", 76, col, 5)}</div>'
                f'<b style="font:900 44px Montserrat;color:#1F1E1D;margin-top:26px;text-transform:uppercase">{title}</b>'
                f'<em style="font:600 24px JetBrains Mono,monospace;font-style:normal;color:#73726C;margin-top:10px">{sub}</em></div>'
                f'<span class="xbadge" id="{cid}k" style="background:{col};right:-20px;top:-20px;width:76px;height:76px;padding:0;display:flex;align-items:center;justify-content:center">{ic(mark, 40, "#FFFFFF", 8)}</span></div>')
    h = acc(I("a"), 360, "Main account", "keep it safe", RED, "x", "#FEE2E2") + acc(I("b"), 1040, "Spare account", "willing to risk", GREEN, "check", "#DCFCE7")
    js = []; show(js, "#" + I("a"), t, P)
    js.append(f'tl.fromTo("#{I("a")}k",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.5)"}},{P(t + .5)});')
    js.append(f'tl.to("#{I("a")}",{{opacity:.6,scale:.96,duration:.35}},{P(W("use", t + 1.2))});')
    wa = W("willing", t + 2); show(js, "#" + I("b"), W("account", wa - .6) - .1, P)
    js.append(f'tl.fromTo("#{I("b")}k",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.5)"}},{P(wa)});'); fx(wa, "pop")
    return h, js

# ---------------------------------------------------------------- token locked in Windows Credential Manager, not a plain-text file
def k_vault(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xcard stxt" id="{I("f")}"><div style="display:flex;flex-direction:column;align-items:center;padding-top:50px">{ic("file", 110, MUTED, 4)}'
         f'<b style="font:900 36px Montserrat;color:#1F1E1D;margin-top:20px;text-transform:uppercase">Plain text file</b>'
         f'<em style="font:600 24px JetBrains Mono,monospace;font-style:normal;color:#73726C;margin-top:8px">token.txt</em></div>'
         f'<span class="xbadge" id="{I("fx")}" style="right:-20px;top:-20px;width:76px;height:76px;padding:0;display:flex;align-items:center;justify-content:center">{ic("x", 40, "#FFFFFF", 8)}</span></div>'
         f'<div class="xcard svault" id="{I("v")}"><div style="display:flex;flex-direction:column;align-items:center;padding-top:44px">'
         f'<div id="{I("lk")}" style="width:150px;height:150px;border-radius:50%;background:{BLUES};display:flex;align-items:center;justify-content:center">{ic("vault", 90, BLUE, 4)}</div>'
         f'<b style="font:900 36px Montserrat;color:#1F1E1D;margin-top:24px;text-transform:uppercase;text-align:center">Windows<br>Credential Manager</b></div></div>'
         f'<div class="stok" id="{I("tk")}" style="left:820px;top:140px">{ic("key", 40, INK, 5)}session token</div>')
    js = []
    pop(js, "#" + I("tk"), t + .05, P, 20, .8, .35); fx(t + .05, "pop")
    la = W("locked", t + 1.2)
    show(js, "#" + I("v"), t + .25, P)
    js.append(f'tl.to("#{I("tk")}",{{x:350,y:190,scale:.5,duration:.6,ease:"power2.inOut"}},{P(la)});tl.to("#{I("tk")}",{{opacity:0,duration:.2}},{P(la + .55)});')
    js.append(f'tl.fromTo("#{I("lk")}",{{scale:1}},{{scale:1.15,duration:.18,yoyo:true,repeat:1}},{P(la + .6)});'); fx(la + .6, "ding_sparkle")
    js.append(f'tl.to("#{I("v")}",{{boxShadow:"0 0 0 6px #506DDC, 0 30px 80px rgba(80,109,220,.25)",duration:.35}},{P(la + .6)});')
    ia = W("instead", la + 2); show(js, "#" + I("f"), ia - .1, P)
    pa = W("plain", ia + 1)
    js.append(f'tl.fromTo("#{I("fx")}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.5)"}},{P(pa)});tl.to("#{I("f")}",{{opacity:.55,duration:.3}},{P(pa + .2)});'); fx(pa, "pop")
    return h, js

# ---------------------------------------------------------------- smooth scrolling chat + reactions
def k_chatroll(s, t, e, d, I, W, P, R, fx, t0):
    cols = ["#F2C200", "#506DDC", "#16A34A", "#DC2626", "#9B59B6", "#E67E22"]
    rows = ""
    for q in range(12):
        w1, w2 = [(150, 420), (190, 520), (130, 300), (170, 460)][q % 4]
        react = f'<div class="sreact" id="{I("rc")}"><span>&#128077; 12</span><span>&#10084;&#65039; 8</span><span>&#128514; 5</span></div>' if q == 9 else ""
        rows += f'<div class="smg"><s style="background:{cols[q % 6]}"></s><div><u style="width:{w1}px;background:#6D6F78"></u><u style="width:{w2}px"></u>{react}</div></div>'
    h = (f'<div class="xcard schat" id="{I("w")}"><div class="col" id="{I("c")}">{rows}</div></div>'
         f'<div class="xrow" style="top:96px">{pill(I("p1"), "Smooth scrolling", "bl", None)}{pill(I("p2"), "Reactions", "gd", None)}</div>')
    js = []; show(js, "#" + I("w"), t, P)
    pop(js, "#" + I("p1"), W("scrolls", t + .4), P); fx(W("scrolls", t + .4), "pop")
    js.append(f'tl.fromTo("#{I("c")}",{{y:120}},{{y:-560,duration:{max(W("reactions", t + 2) - t, 1):.2f},ease:"power1.inOut"}},{P(t)});')
    ra = W("reactions", t + 2.1); pop(js, "#" + I("p2"), ra, P)
    js.append(f'tl.fromTo("#{I("rc")} span",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.3,stagger:.1,ease:"back.out(2.5)"}},{P(ra)});'); fx(ra, "pop")
    return h, js

# ---------------------------------------------------------------- GIF picker + multi-file uploads (official README screenshots)
def k_duo(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="sphoto" id="{I("g")}" style="left:330px;top:200px;width:430px;height:502px"><img src="assets/stills/gifs-and-emojis.png" /></div>'
         f'<div class="sphoto" id="{I("u")}" style="left:820px;top:300px;width:900px;height:225px"><img src="assets/stills/file-uploads.png" /></div>'
         f'<div class="xrow" style="top:96px">{pill(I("p0"), "Twemoji", "", None)}{pill(I("p1"), "GIF picker", "gd", None)}{pill(I("p2"), "Multi-file uploads", "bl", None)}{pill(I("p3"), "Thumbnails", "", None)}</div>')
    js = []
    pop(js, "#" + I("p0"), t + .05, P); fx(t + .05, "pop")
    ga = W("gif", t + 1); show(js, "#" + I("g"), ga - .1, P); pop(js, "#" + I("p1"), ga, P); fx(ga, "pop")
    ma = W("multi", ga + 1); show(js, "#" + I("u"), ma - .1, P); pop(js, "#" + I("p2"), ma, P); fx(ma, "pop")
    ta = W("thumbnails", ma + 1.2); pop(js, "#" + I("p3"), ta, P); fx(ta, "pop")
    js.append(f'tl.to("#{I("u")}",{{boxShadow:"0 0 0 6px #F2C200, 0 30px 80px rgba(242,194,0,.25)",duration:.35}},{P(ta)});')
    return h, js

# ---------------------------------------------------------------- press Up to edit the last message
def k_upkey(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="skey" id="{I("k")}" style="left:330px;top:300px">{ic("arrowup", 120, INK, 7)}</div>'
         f'<div class="xmono" id="{I("kl")}" style="top:610px;left:330px;right:auto;width:230px">up arrow</div>'
         f'<div class="sbub" id="{I("m")}" style="left:720px;top:360px">see you at 9 <span id="{I("cr")}" class="scaret" style="opacity:0"></span>'
         f'<span class="ed" id="{I("ed")}" style="opacity:0">editing</span></div>'
         f'<div class="xmono" id="{I("ml")}" style="top:520px;left:720px;right:auto;text-align:left;width:700px">your last message</div>')
    js = []; show(js, "#" + I("m"), t, P, 30); pop(js, "#" + I("ml"), t + .1, P, 10, 1); pop(js, "#" + I("k"), t + .15, P, 30, .8); pop(js, "#" + I("kl"), t + .2, P, 10, 1)
    ua = W("up", t + .4)
    js.append(f'tl.to("#{I("k")}",{{y:14,boxShadow:"0 2px 0 #D9D4C7, 0 10px 20px rgba(31,30,29,.12)",duration:.1,yoyo:true,repeat:1}},{P(ua)});'); fx(ua, "click_toggle")
    ea = W("edit", ua + .8)
    js.append(f'tl.to("#{I("m")}",{{boxShadow:"0 0 0 5px #506DDC, 0 24px 60px rgba(80,109,220,.25)",duration:.3}},{P(ea - .2)});')
    js.append(f'tl.to(["#{I("ed")}","#{I("cr")}"],{{opacity:1,duration:.2}},{P(ea - .2)});tl.fromTo("#{I("cr")}",{{opacity:1}},{{opacity:0,duration:.35,repeat:5,yoyo:true}},{P(ea)});'); fx(ea, "pop")
    return h, js

K.NEW.update({"road3": k_road3, "browserapp": k_browserapp, "native": k_native, "meet": k_meet, "stack": k_stack, "zeros": k_zeros,
              "bars": k_bars, "risk": k_risk, "vault": k_vault, "chatroll": k_chatroll, "duo": k_duo, "upkey": k_upkey})
