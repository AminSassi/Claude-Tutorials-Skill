# Proton Part 2 kinds (Mail + VPN). Builds on Part 1's proton_kinds (same CSS, icons, roadmap).
# Rule set: text at y <= 920, pills size from text, nothing animated relies on CSS translate.
import html as H, math, random
import kinds as K
import proton_kinds as PK
from proton_kinds import ic, logo, pill, pop, E, INK, MUTED, PURPLE, RED, GREEN

PK.IC.update({
    "receipt": '<path d="M16 6h32v52l-6-4-5 4-5-4-5 4-5-4-6 4z"/><path d="M24 20h16M24 28h16M24 36h10"/>',
    "calendar": '<rect x="8" y="12" width="48" height="44" rx="5"/><path d="M8 24h48M20 6v12M44 6v12M18 34h8M30 34h8M42 34h4M18 44h8M30 44h8"/>',
    "wifi": '<path d="M6 24c15-14 37-14 52 0M14 33c10-9 26-9 36 0M22 42c6-5 14-5 20 0"/><circle cx="32" cy="51" r="3"/>',
    "globe": '<circle cx="32" cy="32" r="24"/><path d="M8 32h48M32 8c8 8 8 40 0 48M32 8c-8 8-8 40 0 48"/>',
    "server": '<rect x="10" y="10" width="44" height="18" rx="4"/><rect x="10" y="36" width="44" height="18" rx="4"/><path d="M18 19h4M18 45h4M32 19h14M32 45h14"/>',
    "vault": '<rect x="8" y="10" width="48" height="44" rx="6"/><circle cx="32" cy="32" r="11"/><path d="M32 21v6M32 37v6M21 32h6M37 32h6M14 54v4M50 54v4"/>',
    "laptop": '<rect x="12" y="12" width="40" height="28" rx="3"/><path d="M4 48h56l-4 6H8z"/>',
    "game": '<path d="M14 22h36a10 10 0 0 1 10 12l-2 12a6 6 0 0 1-10 3l-6-7H22l-6 7a6 6 0 0 1-10-3L4 34a10 10 0 0 1 10-12z"/><path d="M18 30v8M14 34h8"/><circle cx="44" cy="31" r="2"/><circle cx="50" cy="37" r="2"/>',
    "play": '<rect x="6" y="12" width="52" height="40" rx="8"/><path d="M27 23v18l15-9z"/>',
    "bolt": '<path d="M36 4L12 36h18l-4 24 26-34H34z"/>',
    "env": '<rect x="8" y="16" width="48" height="34" rx="4"/><path d="M9 19l23 17 23-17"/>',
    "link2": '<path d="M27 37l10-10"/><path d="M24 30l-6 6a8 8 0 0 0 11 11l6-6"/><path d="M40 34l6-6a8 8 0 0 0-11-11l-6 6"/>',
})
FLAGS = {
    "ch": '<svg viewBox="0 0 32 32" width="{s}" height="{s}"><rect width="32" height="32" rx="6" fill="#DA291C"/><rect x="13" y="6" width="6" height="20" fill="#fff"/><rect x="6" y="13" width="20" height="6" fill="#fff"/></svg>',
    "is": '<svg viewBox="0 0 32 32" width="{s}" height="{s}"><rect width="32" height="32" rx="6" fill="#02529C"/><rect x="8" width="8" height="32" fill="#fff"/><rect y="12" width="32" height="8" fill="#fff"/><rect x="10" width="4" height="32" fill="#DC1E35"/><rect y="14" width="32" height="4" fill="#DC1E35"/></svg>',
    "se": '<svg viewBox="0 0 32 32" width="{s}" height="{s}"><rect width="32" height="32" rx="6" fill="#006AA7"/><rect x="9" width="6" height="32" fill="#FECC00"/><rect y="13" width="32" height="6" fill="#FECC00"/></svg>',
}
def flag(k, s=56): return FLAGS[k].format(s=s)

K.KIT_CSS += r'''
.fwin { position: absolute; background: #FFFFFF; border-radius: 22px; overflow: hidden; box-shadow: 0 40px 100px rgba(31,30,29,.20), 0 0 0 1px rgba(31,30,29,.06); }
.fwin .fb { height: 52px; background: #EFECE4; display: flex; align-items: center; gap: 10px; padding: 0 20px; position: relative; }
.fwin .fb i { width: 14px; height: 14px; border-radius: 50%; display: block; } .fwin .fb i:nth-child(1) { background: #FF5F57; } .fwin .fb i:nth-child(2) { background: #FEBC2E; } .fwin .fb i:nth-child(3) { background: #28C840; }
.fwin .fb span { position: absolute; left: 0; right: 0; text-align: center; font: 600 22px "JetBrains Mono", monospace; color: #4A4945; white-space: nowrap; }
.fwin .fc { position: relative; overflow: hidden; background: #0d0e11; }
.fwin .fz { position: absolute; left: 0; top: 0; transform-origin: 0 0; }
.fwin .fz video, .fwin .fz img { display: block; width: 100%; height: 100%; object-fit: fill; }
.fmark { position: absolute; border: 5px solid #F2C200; border-radius: 12px; box-shadow: 0 0 0 4px rgba(242,194,0,.25), 0 0 34px rgba(242,194,0,.55); opacity: 0; }
.fcall { position: absolute; display: flex; }
.gbox { width: 600px; padding: 34px 40px 36px; }
.gbox .hd { display: flex; align-items: center; gap: 18px; margin-bottom: 22px; }
.gbox .hd b { font: 900 46px "Montserrat"; color: #1F1E1D; }
.gbox .rw { display: flex; align-items: center; gap: 18px; padding: 14px 18px; margin-top: 12px; border-radius: 16px; background: #F7F5EF; font: 700 34px "Montserrat"; color: #1F1E1D; }
.gbox.trap { box-shadow: 0 0 0 5px rgba(220,38,38,.55), 0 30px 70px rgba(31,30,29,.13); }
.pmcard { width: 460px; padding: 36px 40px; display: flex; flex-direction: column; align-items: center; text-align: center; }
.pmcard b { font: 900 42px "Montserrat"; color: #1F1E1D; margin-top: 16px; } .pmcard em { font: 600 24px "JetBrains Mono", monospace; font-style: normal; color: #73726C; margin-top: 8px; }
.flyrow { position: absolute; display: flex; align-items: center; gap: 14px; padding: 12px 20px; border-radius: 14px; background: #FFFFFF; box-shadow: 0 14px 30px rgba(31,30,29,.14); font: 700 28px "Montserrat"; color: #1F1E1D; opacity: 0; white-space: nowrap; }
.envl { position: absolute; left: 0; top: 0; width: 84px; height: 62px; margin: -31px 0 0 -42px; border-radius: 12px; background: #FFFFFF; box-shadow: 0 10px 24px rgba(31,30,29,.18); display: flex; align-items: center; justify-content: center; opacity: 0; }
.envl .lk { position: absolute; right: -12px; top: -12px; width: 34px; height: 34px; border-radius: 50%; background: #6D4AFF; display: flex; align-items: center; justify-content: center; }
.inbx { width: 520px; padding: 28px 30px; }
.inbx .ih { display: flex; align-items: center; gap: 16px; font: 900 36px "Montserrat"; color: #1F1E1D; margin-bottom: 16px; }
.inbx .ir { display: flex; align-items: center; gap: 14px; padding: 14px 16px; border-radius: 14px; background: #F7F5EF; margin-top: 10px; font: 700 26px "Montserrat"; color: #1F1E1D; opacity: 0; }
.inbx .ir u { flex: 1; height: 12px; border-radius: 6px; background: #E3DFD4; display: block; }
.ucard { width: 380px; padding: 34px 30px; display: flex; flex-direction: column; align-items: center; text-align: center; }
.ucard b { font: 900 38px/1.1 "Montserrat"; color: #1F1E1D; margin-top: 16px; } .ucard em { font: 600 22px "JetBrains Mono", monospace; font-style: normal; color: #73726C; margin-top: 8px; }
.srvbox { width: 300px; padding: 26px 24px; display: flex; flex-direction: column; align-items: center; text-align: center; background: #FBFAF6; }
.srvbox b { font: 800 28px/1.15 "Montserrat"; color: #4A4945; margin-top: 12px; }
.nlc { left: 460px; top: 180px; width: 1000px; padding: 40px 50px 44px; }
.nlc .fr { font: 600 24px "JetBrains Mono", monospace; color: #73726C; }
.nlc .sj { font: 900 54px "Montserrat"; color: #1F1E1D; margin: 14px 0 22px; }
.nlc .ln { height: 16px; border-radius: 8px; background: #ECE9E1; margin-top: 16px; }
.nlc .lk2 { display: inline-flex; align-items: center; gap: 12px; margin-top: 30px; padding: 12px 20px; border-radius: 12px; background: #F7F5EF; font: 600 28px "JetBrains Mono", monospace; color: #4B2FD6; white-space: nowrap; }
.pxl { position: absolute; right: 70px; top: 54px; width: 10px; height: 10px; background: #A3A199; }
.ring { position: absolute; width: 120px; height: 120px; border-radius: 50%; border: 5px solid #DC2626; opacity: 0; }
.dash { left: 560px; top: 230px; width: 800px; padding: 36px 44px 38px; }
.dash .dh { display: flex; align-items: center; gap: 16px; font: 900 40px "Montserrat"; color: #1F1E1D; margin-bottom: 18px; }
.dash .dr { display: flex; align-items: center; justify-content: space-between; padding: 22px 24px; border-radius: 16px; background: #F7F5EF; margin-top: 14px; font: 700 34px "Montserrat"; color: #1F1E1D; }
.dash .dr span { display: inline-flex; align-items: center; gap: 12px; font: 700 30px "JetBrains Mono", monospace; color: #A3A199; opacity: 0; }
.docc { width: 330px; height: 250px; padding: 30px; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; }
.docc b { font: 800 32px/1.15 "Montserrat"; color: #1F1E1D; margin-top: 14px; }
.vs2 { top: 220px; width: 800px; padding: 40px 46px 40px; }
.vs2 .hd { display: flex; align-items: center; gap: 20px; margin-bottom: 24px; } .vs2 .hd b { font: 900 46px/1.08 "Montserrat"; color: #1F1E1D; text-transform: uppercase; }
.vs2 .rw { display: flex; align-items: center; gap: 20px; padding: 16px 0; font: 700 38px/1.2 "Montserrat"; color: #1F1E1D; opacity: 0; }
.vs2 .ok, .vs2 .no { width: 54px; height: 54px; border-radius: 50%; display: flex; align-items: center; justify-content: center; flex: none; }
.vs2 .ok { background: #DCFCE7; } .vs2 .no { background: #FEE2E2; }
.stat { display: flex; flex-direction: column; align-items: center; }
.stat b { font: 900 190px/1 "Montserrat"; color: #1F1E1D; letter-spacing: -.03em; } .stat em { font: 800 46px "Montserrat"; font-style: normal; color: #4A4945; text-transform: uppercase; margin-top: 10px; }
.tcard2 { width: 560px; padding: 36px 40px; display: flex; align-items: center; gap: 26px; }
.tcard2 .ti { width: 104px; height: 104px; border-radius: 26px; background: #EEEAFF; display: flex; align-items: center; justify-content: center; flex: none; }
.tcard2 b { display: block; font: 900 40px/1.1 "Montserrat"; color: #1F1E1D; } .tcard2 em { display: block; font: 600 24px "JetBrains Mono", monospace; font-style: normal; color: #73726C; margin-top: 8px; }
.brw { left: 150px; top: 230px; width: 720px; height: 520px; }
.brw .bb { height: 56px; background: #EFECE4; border-radius: 26px 26px 0 0; display: flex; align-items: center; gap: 10px; padding: 0 22px; }
.brw .bb i { width: 14px; height: 14px; border-radius: 50%; background: #CFCBC0; display: block; }
.brw .bb span { margin-left: 18px; flex: 1; height: 30px; border-radius: 15px; background: #FFFFFF; display: flex; align-items: center; padding: 0 16px; font: 600 20px "JetBrains Mono", monospace; color: #73726C; }
.brw .pg { padding: 36px 40px; }
.brw .pg u { display: block; height: 22px; border-radius: 11px; background: #ECE9E1; margin-top: 18px; transform-origin: 0 50%; }
.brw .pg .hero { height: 150px; border-radius: 18px; background: linear-gradient(135deg,#EEEAFF,#FBF0CC); margin-top: 0; }
.nsh { position: absolute; left: 1010px; top: 300px; width: 200px; display: flex; flex-direction: column; align-items: center; gap: 14px; }
.nsh b { font: 900 34px "Montserrat"; color: #1F1E1D; } .nsh em { font: 700 22px "JetBrains Mono", monospace; font-style: normal; color: #6D4AFF; padding: 6px 14px; border-radius: 10px; background: #EEEAFF; opacity: 0; white-space: nowrap; }
.req { position: absolute; left: 0; top: 0; opacity: 0; }
.hotel { left: 360px; top: 250px; width: 560px; padding: 40px; display: flex; flex-direction: column; align-items: center; text-align: center; }
.hotel b { font: 900 46px "Montserrat"; color: #1F1E1D; margin-top: 18px; }
.tgl { left: 1040px; top: 330px; width: 560px; padding: 36px 40px; display: flex; align-items: center; gap: 24px; }
.tgl b { flex: 1; font: 900 40px "Montserrat"; color: #1F1E1D; }
.tgl .sw { width: 130px; height: 70px; border-radius: 35px; background: #DAD6CB; position: relative; flex: none; }
.tgl .sw i { position: absolute; left: 7px; top: 7px; width: 56px; height: 56px; border-radius: 50%; background: #FFFFFF; box-shadow: 0 4px 10px rgba(0,0,0,.2); display: block; }
.scfloor { position: absolute; left: -200px; top: 380px; width: 2320px; height: 900px; transform-origin: 50% 0; background-image: radial-gradient(circle, #DAD6CB 2px, transparent 2.5px); background-size: 46px 46px; opacity: .8; }
.scn { position: absolute; display: flex; align-items: center; gap: 16px; padding: 18px 24px; background: #FFFFFF; border-radius: 20px; box-shadow: 0 22px 50px rgba(31,30,29,.16), 0 0 0 1px rgba(31,30,29,.05); white-space: nowrap; opacity: 0; }
.scn b { font: 900 32px "Montserrat"; color: #1F1E1D; display: block; } .scn em { font: 600 20px "JetBrains Mono", monospace; font-style: normal; color: #73726C; display: block; margin-top: 4px; }
.scn.vault { box-shadow: 0 0 0 4px #6D4AFF, 0 22px 50px rgba(109,74,255,.22); }
.pkt { position: absolute; left: 0; top: 0; width: 22px; height: 22px; margin: -11px 0 0 -11px; border-radius: 50%; background: #6D4AFF; box-shadow: 0 0 0 6px rgba(109,74,255,.22), 0 0 20px rgba(109,74,255,.6); opacity: 0; }
'''

def callout(I, idn, txt, cls, icon, x, y, side):
    # side 'L': right edge anchored at x; 'R': left edge at x
    st = f"right:{1920 - x}px;justify-content:flex-end" if side == "L" else f"left:{x}px"
    return f'<div class="fcall" style="{st};top:{y}px;width:420px">{pill(I(idn), txt, cls, icon, PURPLE if "pu" in cls else INK)}</div>'

# ---------------------------------------------------------------- framed screen recording / official still
def k_frame(s, t, e, d, I, W, P, R, fx, t0):
    cw, ch = s["cw"], s["ch"]; w = s["width"]; sc = w / cw; h = round(ch * sc)
    top = s.get("top", 140); x = s.get("x", 960 - w // 2)
    if s.get("still"):
        inner = f'<img src="assets/{s["src"]}" alt="" />'
    else:
        inner = K.vid(I("v"), s["src"], t0, t, d, s.get("mstart", 0))
    mk = ""
    for q, (mx, my, mw, mh, cue, *_) in enumerate(s.get("marks", [])):
        mk += f'<div class="fmark" id="{I(f"m{q}")}" style="left:{mx * sc - 8:.0f}px;top:{my * sc - 8:.0f}px;width:{mw * sc + 16:.0f}px;height:{mh * sc + 16:.0f}px"></div>'
    h_ = (f'<div class="fwin" id="{I("w")}" style="left:{x}px;top:{top}px;width:{w}px"><div class="fb"><i></i><i></i><i></i><span>{E(s.get("label", ""))}</span></div>'
          f'<div class="fc" style="width:{w}px;height:{h}px"><div class="fz" id="{I("z")}" style="width:{w}px;height:{h}px">{inner}{mk}</div></div></div>')
    js = []
    if s.get("cont"):
        js.append(f'tl.fromTo("#{I("w")}",{{scale:1}},{{scale:1.015,duration:{d:.2f},ease:"none"}},{P(t)});')
    else:
        js.append(f'tl.fromTo("#{I("w")}",{{y:50,opacity:0,scale:.98}},{{y:0,opacity:1,scale:1,duration:.4,ease:"expo.out"}},{P(t)});'); fx(t, "whoosh")
    for q, (mx, my, mw, mh, cue, *hold) in enumerate(s.get("marks", [])):
        at = W(cue, t + .4) if cue else t + .35
        js.append(f'tl.fromTo("#{I(f"m{q}")}",{{opacity:0,scale:1.15}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{P(at)});'); fx(at, "ding_sparkle")
        if hold: js.append(f'tl.to("#{I(f"m{q}")}",{{opacity:0,duration:.2}},{P(at + hold[0])});')
    if s.get("zoom"):
        zs, zx, zy, zc = s["zoom"]; at = W(zc, t + .5) if zc else t + .3
        tx, ty = -(zx * sc * zs - w / 2), -(zy * sc * zs - h / 2)
        tx = max(min(tx, 0), w - w * zs); ty = max(min(ty, 0), h - h * zs)
        js.append(f'tl.to("#{I("z")}",{{scale:{zs},x:{tx:.0f},y:{ty:.0f},duration:.6,ease:"power2.inOut"}},{P(at)});')
    # chips row above the window (each on its word; cue None = already on screen)
    if s.get("chips"):
        h_ += f'<div class="xrow" style="top:{top - 92}px">' + "".join(pill(I(f"c{q}"), tx_, cl, icn, PURPLE if "pu" in cl else INK) for q, (tx_, cue, cl, icn) in enumerate(s["chips"])) + '</div>'
        last = t
        for q, (_, cue, _, _) in enumerate(s["chips"]):
            if cue is None: continue
            at = max(W(cue, last + .5), last + .2); last = at; pop(js, "#" + I(f"c{q}"), at, P); fx(at, "pop")
    for q, (txt, cls, icn, cx, cy, side, cue) in enumerate(s.get("callouts", [])):
        h_ += callout(I, f"k{q}", txt, cls, icn, cx, cy, side)
        if cue is not None: at = W(cue, t + .5); pop(js, "#" + I(f"k{q}"), at, P, 0, .8); fx(at, "pop")
    return h_, js

# ---------------------------------------------------------------- Mail: trapped history -> Easy Switch
GROWS = [("receipt", "Receipts", "receipts"), ("key", "Logins", "logins"), ("calendar", "Calendar invites", "calendar")]
def _gmail_card(I, x, y, w=600, trap=False, cid="g"):
    rows = "".join(f'<div class="rw" id="{I(f"{cid}r{q}")}">{ic(icn, 44)}<span>{E(nm)}</span></div>' for q, (icn, nm, _) in enumerate(GROWS))
    return f'<div class="xcard gbox{" trap" if trap else ""}" id="{I(cid)}" style="left:{x}px;top:{y}px;width:{w}px"><div class="hd">{ic("mail", 60, RED, 4)}<b>Gmail</b></div>{rows}</div>'

def k_trapped(s, t, e, d, I, W, P, R, fx, t0):
    h = f'<div class="xmono" id="{I("hd")}" style="top:130px">switching email providers</div>' + _gmail_card(I, 660, 220)
    h += f'<div class="xrow" style="left:1300px;right:auto;top:250px">{pill(I("nm"), "a nightmare", "rd", None)}</div>'
    h += f'<div id="{I("lk")}" style="position:absolute;left:1060px;top:166px;width:120px;height:120px;border-radius:50%;background:#FFFFFF;box-shadow:0 14px 34px rgba(220,38,38,.3);display:flex;align-items:center;justify-content:center;opacity:0">{ic("lock", 72, RED, 5)}</div>'
    h += f'<div class="xrow" style="top:720px">{pill(I("tp"), "trapped in Gmail", "rd", "lock", RED)}</div>'
    js = []; pop(js, "#" + I("hd"), t + .05, P, 14, 1, .3, "power2.out")
    js.append(f'gsap.set("#{I("g")}",{{opacity:0}});tl.fromTo("#{I("g")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(t + .1)});')
    for q in range(3): js.append(f'gsap.set("#{I(f"gr{q}")}",{{opacity:0}});')
    pop(js, "#" + I("nm"), W("nightmare", t + 1.5), P, 20, .8); fx(W("nightmare", t + 1.5), "pop")
    last = t + .5
    for q, (_, _, cue) in enumerate(GROWS):
        at = max(W(cue, last + .6), last + .3); last = at
        js.append(f'tl.fromTo("#{I(f"gr{q}")}",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.3,ease:"expo.out"}},{P(at - .05)});'); fx(at, "pop")
    ta = W("trapped", last + 1)
    js.append(f'tl.fromTo("#{I("lk")}",{{opacity:0,y:-120,scale:.6}},{{opacity:1,y:0,scale:1,duration:.45,ease:"bounce.out"}},{P(ta - .1)});'); fx(ta, "click_toggle")
    js.append(f'tl.to("#{I("g")}",{{boxShadow:"0 0 0 5px rgba(220,38,38,.55), 0 30px 70px rgba(31,30,29,.13)",duration:.25}},{P(ta + .2)});')
    js.append(f'tl.fromTo("#{I("g")}",{{x:0}},{{x:8,duration:.06,yoyo:true,repeat:5,ease:"sine.inOut"}},{P(ta + .25)});')
    pop(js, "#" + I("tp"), W("gmail", ta + .5), P)
    return h, js

def k_easyswitch(s, t, e, d, I, W, P, R, fx, t0):
    h = _gmail_card(I, 150, 260, 520, trap=True)
    h += f'<div class="xcard pmcard" id="{I("pm")}" style="left:1290px;top:290px">{logo("mail", 130)}<b>Proton Mail</b><em>encrypted inbox</em></div>'
    h += f'<div class="xrow" style="left:690px;right:auto;width:580px;top:350px"><div class="xpill pu" id="{I("es")}" style="font-size:40px;padding:22px 36px">{ic("arrowright", 40, PURPLE, 6)}<span>Easy Switch</span></div></div>'
    h += f'<div class="xmono" id="{I("bt")}" style="left:690px;right:auto;width:580px;top:300px;font-size:24px">built-in tool</div>'
    for q, (icn, nm, _) in enumerate(GROWS):
        h += f'<div class="flyrow" id="{I(f"f{q}")}" style="left:220px;top:{392 + q * 88}px">{ic(icn, 36)}<span>{E(nm)}</span></div>'
    js = [f'tl.fromTo(["#{I("g")}","#{I("pm")}"],{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"expo.out",stagger:.15}},{P(t)});']
    ba = W("built", t + 1)
    pop(js, "#" + I("bt"), ba - .1, P, 12, 1, .3, "power2.out"); pop(js, "#" + I("es"), W("easyswitch", ba + .8) - .3, P, 20, .7, .4)
    fa = W("easyswitch", ba + .8)
    js.append(f'tl.to("#{I("g")}",{{boxShadow:"0 30px 70px rgba(31,30,29,.13), 0 0 0 1px rgba(31,30,29,.05)",duration:.3}},{P(fa)});')
    for q in range(3):
        js.append(f'tl.set("#{I(f"f{q}")}",{{opacity:1}},{P(fa + q * .15)});tl.fromTo("#{I(f"f{q}")}",{{x:0,y:0}},{{x:{1120 + 60 - q * 20},y:{-40 + q * 10},opacity:0,scale:.6,duration:.75,ease:"power2.in"}},{P(fa + q * .15)});')
    js.append(f'tl.to("#{I("pm")}",{{boxShadow:"0 0 0 6px #6D4AFF, 0 30px 70px rgba(109,74,255,.25)",duration:.3}},{P(fa + .8)});'); fx(fa, "whoosh")
    return h, js

# ---------------------------------------------------------------- Mail privacy beats
def k_forward(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xcard ucard" id="{I("g")}" style="left:150px;top:280px">{ic("mail", 96, RED, 4)}<b>Gmail</b><em>new messages</em></div>'
         f'<div class="xcard inbx" id="{I("p")}" style="left:1250px;top:220px"><div class="ih">{logo("mail", 56)}<span>Proton inbox</span></div>'
         + "".join(f'<div class="ir" id="{I(f"r{q}")}">{ic("lock", 30, PURPLE, 5)}<u></u></div>' for q in range(5)) + '</div>')
    h += f'<svg class="hline" style="position:absolute;left:0;top:0" width="1920" height="1080"><path d="M560 430 C 800 330, 1000 330, 1240 430" fill="none" stroke="#CFCBC0" stroke-width="5" stroke-dasharray="3 14" stroke-linecap="round"/></svg>'
    h += f'<div class="xmono" style="left:640px;right:auto;width:520px;top:270px;font-size:24px" id="{I("fw")}">forwarded</div>'
    h += f'<div class="xrow" style="top:760px">{pill(I("au"), "automatically", "pu", "check", PURPLE)}</div>'
    js = [f'tl.fromTo(["#{I("g")}","#{I("p")}"],{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"expo.out",stagger:.15}},{P(t)});']
    fa = W("forwards", t + .5); pop(js, "#" + I("fw"), fa, P, 10, 1, .3, "power2.out")
    for k in range(6):
        eid = I(f"e{k}"); a = fa + k * .75
        h += f'<div class="envl" id="{eid}">{ic("env", 46)}<div class="lk" id="{eid}l" style="opacity:0">{ic("lock", 20, "#FFFFFF", 7)}</div></div>'
        js.append(f'tl.set("#{eid}",{{opacity:1}},{P(a)});tl.fromTo("#{eid}",{{x:570,y:430}},{{x:900,y:350,duration:.45,ease:"none"}},{P(a)});tl.to("#{eid}",{{x:1230,y:430,duration:.45,ease:"none"}},{P(a + .45)});tl.set("#{eid}",{{opacity:0}},{P(a + .92)});')
        js.append(f'tl.to("#{eid}l",{{opacity:1,duration:.12}},{P(a + .42)});tl.to("#{eid}",{{background:"#EEEAFF",duration:.12}},{P(a + .42)});')
        if k < 5: js.append(f'gsap.set("#{I(f"r{k}")}",{{opacity:0}});tl.fromTo("#{I(f"r{k}")}",{{opacity:0,x:-20}},{{opacity:1,x:0,duration:.25}},{P(a + .92)});')
        if k % 2 == 0: fx(a + .92, "pop")
    pop(js, "#" + I("au"), W("automatically", e - 1.2), P)
    return h, js

def k_e2e(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xmono" id="{I("hd")}" style="top:170px">between Proton users</div>'
         f'<div class="xcard ucard" id="{I("a")}" style="left:180px;top:300px">{ic("user", 90)}<b>Proton user</b><em>{E("you")}</em></div>'
         f'<div class="xcard ucard" id="{I("b")}" style="left:1360px;top:300px">{ic("user", 90)}<b>Proton user</b><em>friend</em></div>'
         f'<div class="xcard srvbox" id="{I("s")}" style="left:810px;top:540px">{ic("server", 70, MUTED, 4)}<b>Proton servers</b>{ic("eyeoff", 44, PURPLE, 5)}</div>'
         f'<svg class="hline" style="position:absolute;left:0;top:0" width="1920" height="1080"><line x1="560" y1="440" x2="1360" y2="440" stroke="#CFCBC0" stroke-width="5" stroke-dasharray="3 14" stroke-linecap="round"/></svg>')
    h += f'<div class="xrow" style="top:760px">{pill(I("c"), "End-to-end encrypted", "pu", "lock", PURPLE)}</div>'
    js = []; pop(js, "#" + I("hd"), t + .05, P, 12, 1, .3, "power2.out")
    js.append(f'tl.fromTo(["#{I("a")}","#{I("b")}","#{I("s")}"],{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"expo.out",stagger:.12}},{P(t + .1)});')
    ea = W("end", t + 2.5)
    for k in range(3):
        eid = I(f"e{k}"); a = t + .9 + k * 1.3
        h += f'<div class="envl" id="{eid}" style="background:#EEEAFF">{ic("env", 46, PURPLE)}<div class="lk">{ic("lock", 20, "#FFFFFF", 7)}</div></div>'
        js.append(f'tl.set("#{eid}",{{opacity:1}},{P(a)});tl.fromTo("#{eid}",{{x:580,y:440}},{{x:1340,y:440,duration:1.1,ease:"power1.inOut"}},{P(a)});tl.set("#{eid}",{{opacity:0}},{P(a + 1.12)});')
    pop(js, "#" + I("c"), ea, P); fx(ea, "pop")
    return h, js

def k_zeroacc(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xcard ucard" id="{I("a")}" style="left:170px;top:280px">{ic("globe", 90, MUTED, 4)}<b>Outside providers</b><em>Gmail · Outlook</em></div>'
         f'<div class="xcard inbx" id="{I("p")}" style="left:1230px;top:250px"><div class="ih">{logo("mail", 56)}<span>Your Proton inbox</span></div>'
         f'<div class="ir" id="{I("r")}" style="opacity:1"><span id="{I("u")}">{ic("unlock", 30, MUTED, 5)}</span><span id="{I("l")}" style="display:none">{ic("lock", 30, PURPLE, 5)}</span><span id="{I("tx")}" style="font:600 24px JetBrains Mono, monospace">Hi! Invoice attached</span></div></div>')
    h += f'<svg class="hline" style="position:absolute;left:0;top:0" width="1920" height="1080"><line x1="570" y1="440" x2="1220" y2="440" stroke="#CFCBC0" stroke-width="5" stroke-dasharray="3 14" stroke-linecap="round"/></svg>'
    h += f'<div class="xrow" style="top:740px">{pill(I("c"), "Zero-access encryption", "pu", "eyeoff", PURPLE)}{pill(I("m"), "the moment it arrives", "sm", "clock")}</div>'
    js = [f'tl.fromTo(["#{I("a")}","#{I("p")}"],{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"expo.out",stagger:.12}},{P(t)});', f'gsap.set("#{I("r")}",{{opacity:0}});']
    eid = I("e"); h += f'<div class="envl" id="{eid}">{ic("env", 46)}</div>'
    ia = W("incoming", t + .3)
    js.append(f'tl.set("#{eid}",{{opacity:1}},{P(ia)});tl.fromTo("#{eid}",{{x:580,y:440}},{{x:1210,y:440,duration:1.3,ease:"power1.inOut"}},{P(ia)});tl.set("#{eid}",{{opacity:0}},{P(ia + 1.32)});')
    js.append(f'tl.to("#{I("r")}",{{opacity:1,duration:.2}},{P(ia + 1.3)});')
    la = W("locked", ia + 1.6)
    js.append(f'tl.set("#{I("u")}",{{display:"none"}},{P(la)});tl.set("#{I("l")}",{{display:"inline"}},{P(la)});tl.fromTo("#{I("l")}",{{scale:1.8}},{{scale:1,duration:.3,ease:"back.out(2.5)"}},{P(la)});'); fx(la, "click_toggle")
    js.append(f'tl.set("#{I("tx")}",{{textContent:"x9#Lq@2vZ!Rk0pW8sT",color:"#6D4AFF"}},{P(la + .1)});tl.to("#{I("r")}",{{background:"#EEEAFF",duration:.3}},{P(la)});')
    pop(js, "#" + I("c"), W("zero", la + .3), P); fx(W("zero", la + .3), "pop")
    pop(js, "#" + I("m"), W("moment", la + 1.2), P)
    return h, js

def k_spypixel(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xcard nlc" id="{I("c")}"><div class="fr">From: newsletter@shop.example</div><div class="sj">This week: 50% off everything</div>'
         f'<div class="ln" style="width:92%"></div><div class="ln" style="width:78%"></div><div class="ln" style="width:85%"></div>'
         f'<div class="lk2" id="{I("lk")}">{ic("link2", 30, PURPLE, 5)}<span id="{I("lt")}">shop.example/sale?trk=a8f3e1c94</span></div>'
         f'<div class="pxl" id="{I("px")}"></div><div class="ring" id="{I("rg")}" style="right:15px;top:-1px"></div></div>')
    h += f'<div class="xrow" style="left:1060px;right:auto;width:700px;top:120px">{pill(I("t1"), "hidden spy pixel", "rd", "eyeoff", RED)}</div>'
    h += f'<div class="xrow" style="left:460px;right:auto;width:700px;top:720px">{pill(I("t2"), "tracking link", "rd", "link2", RED)}</div>'
    h += f'<div class="xrow" style="top:820px">{pill(I("ok"), "stripped automatically", "pu", "check", PURPLE)}</div>'
    js = [f'gsap.set("#{I("c")}",{{opacity:0}});tl.fromTo("#{I("c")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(t)});']
    sa = W("spy", t + 1.2)
    js.append(f'tl.fromTo("#{I("rg")}",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},{P(sa - .1)});'); pop(js, "#" + I("t1"), sa, P); fx(sa, "pop")
    ta = W("tracking", sa + .8)
    js.append(f'tl.to("#{I("lk")}",{{boxShadow:"0 0 0 4px #DC2626",duration:.25}},{P(ta - .05)});'); pop(js, "#" + I("t2"), ta, P); fx(ta, "pop")
    aa = W("automatically", ta + .5)
    js.append(f'tl.to(["#{I("px")}","#{I("rg")}","#{I("t1")}"],{{opacity:0,scale:.3,duration:.3}},{P(aa)});tl.set("#{I("lt")}",{{textContent:"shop.example/sale"}},{P(aa + .15)});'
              f'tl.to("#{I("lk")}",{{boxShadow:"0 0 0 4px #16A34A",duration:.25}},{P(aa + .15)});tl.to("#{I("t2")}",{{opacity:0,duration:.25}},{P(aa)});')
    pop(js, "#" + I("ok"), aa + .2, P); fx(aa, "whoosh")
    return h, js

def k_marketers(s, t, e, d, I, W, P, R, fx, t0):
    rows = [("Opened?", None), ("When?", "when"), ("Where?", "where")]
    h = f'<div class="xcard dash" id="{I("c")}"><div class="dh">{ic("target", 56, MUTED, 4)}<span>Marketer\'s tracker</span></div>'
    h += "".join(f'<div class="dr">{E(a)}<span id="{I(f"v{q}")}">{ic("eyeoff", 34, "#A3A199", 5)}unknown</span></div>' for q, (a, _) in enumerate(rows)) + '</div>'
    h += f'<div class="xmono" id="{I("hd")}" style="top:160px">marketers cannot tell</div>'
    js = []; pop(js, "#" + I("hd"), t + .05, P, 12, 1, .3, "power2.out")
    js.append(f'gsap.set("#{I("c")}",{{opacity:0}});tl.fromTo("#{I("c")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(t + .1)});')
    last = t + .5
    for q, (_, cue) in enumerate(rows):
        at = max(W(cue, last + .5) if cue else W("tell", t + .9), last + .3); last = at
        js.append(f'tl.fromTo("#{I(f"v{q}")}",{{opacity:0,x:20}},{{opacity:1,x:0,duration:.3}},{P(at)});'); fx(at, "pop")
    return h, js

def k_sendfile(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xmono" id="{I("hd")}" style="top:130px">if you need to send</div><div class="xcard docc" id="{I("d0")}" style="left:150px;top:300px;transform:rotate(-3deg)">{ic("doc", 90)}<b>Contract.pdf</b></div>'
         f'<div class="xcard docc" id="{I("d1")}" style="left:520px;top:330px;transform:rotate(2deg)">{ic("receipt", 90)}<b>Tax file</b></div>'
         f'<div style="position:absolute;left:900px;top:380px" id="{I("ar")}">{ic("arrowright", 150, "#E8B000", 5)}</div>'
         f'<div class="xcard ucard" id="{I("r")}" style="left:1180px;top:270px">{ic("user", 90)}<b>Someone still using</b>'
         f'<div style="display:flex;gap:14px;margin-top:18px">{pill(I("g"), "Gmail", "sm", None)}{pill(I("o"), "Outlook", "sm", None)}</div></div>')
    h += f'<div class="xrow" style="left:150px;right:auto;width:740px;top:210px">{pill(I("sn"), "sensitive", "rd", "lock", RED)}</div>'
    js = []; pop(js, "#" + I("hd"), t + .05, P, 12, 1, .3, "power2.out")
    pop(js, "#" + I("sn"), W("sensitive", t + .8), P); fx(W("sensitive", t + .8), "pop")
    js.append(f'gsap.set(["#{I("d0")}","#{I("d1")}","#{I("r")}","#{I("ar")}"],{{opacity:0}});')
    ca = W("contract", t + 1.2); js.append(f'tl.fromTo("#{I("d0")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.4,ease:"back.out(1.5)"}},{P(ca - .1)});'); fx(ca, "pop")
    ta = W("tax", ca + .6); js.append(f'tl.fromTo("#{I("d1")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.4,ease:"back.out(1.5)"}},{P(ta - .1)});'); fx(ta, "pop")
    ra = W("someone", ta + .6); js.append(f'tl.fromTo("#{I("ar")}",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.35}},{P(ra - .2)});tl.fromTo("#{I("r")}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{P(ra)});')
    pop(js, "#" + I("g"), W("gmail", ra + .6), P); pop(js, "#" + I("o"), W("outlook", ra + 1), P)
    return h, js

# ---------------------------------------------------------------- VPN
def k_vs2(s, t, e, d, I, W, P, R, fx, t0):
    L, Rr = s["left"], s["right"]
    def card(cid, x, icon, title, rows, good):
        rr = ""
        for q, (_, tx) in enumerate(rows):
            mk = f'<div class="ok">{ic("check", 30, GREEN, 7)}</div>' if good else f'<div class="no">{ic("x", 30, RED, 7)}</div>'
            rr += f'<div class="rw" id="{cid}r{q}">{mk}<span>{E(tx)}</span></div>'
        return f'<div class="xcard vs2" id="{cid}" style="left:{x}px">' f'<div class="hd">{icon}<b>{E(title)}</b></div>{rr}</div>'
    h = card(I("L"), 110, ic("shield", 70, MUTED, 4), L[0], L[1], False) + card(I("R"), 1010, logo("vpn", 70), Rr[0], Rr[1], True)
    js = [f'gsap.set(["#{I("L")}","#{I("R")}"],{{opacity:0}});tl.fromTo("#{I("L")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(t)});']
    last = t + .2
    for q, (cue, _) in enumerate(L[1]):
        at = max(W(cue, last + .7) if cue else last + .7, last + .3); last = at
        js.append(f'tl.fromTo("#{I("L")}r{q}",{{opacity:0,x:-24}},{{opacity:1,x:0,duration:.3}},{P(at - .05)});'); fx(at, "pop")
    ra = W(s["right_at"], last + 1)
    js.append(f'tl.fromTo("#{I("R")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(ra - .1)});tl.to("#{I("L")}",{{opacity:.55,scale:.97,duration:.4}},{P(ra)});'
              f'tl.to("#{I("R")}",{{boxShadow:"0 0 0 6px #F2C200, 0 30px 80px rgba(242,194,0,.25)",duration:.4}},{P(ra + .3)});'); fx(ra, "whoosh")
    last = ra
    for q, (cue, _) in enumerate(Rr[1]):
        at = max(W(cue, last + .7, s.get("nth", {}).get(cue, 0)) if cue else last + .7, last + .3); last = at
        js.append(f'tl.fromTo("#{I("R")}r{q}",{{opacity:0,x:-24}},{{opacity:1,x:0,duration:.3}},{P(at - .05)});'); fx(at, "pop")
    return h, js

def k_stats(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xrow" style="top:150px">{pill(I("p"), "Plus", "pu", None)}{pill(I("u"), "Unlimited", "pu", None)}</div>'
         f'<div class="xmono" id="{I("hd")}" style="top:90px">step up to</div>'
         f'<div style="position:absolute;left:0;right:0;top:330px;display:flex;justify-content:center;gap:200px">'
         f'<div class="stat" id="{I("s0")}"><b><span id="{I("n0")}">0</span>+</b><em>servers</em></div>'
         f'<div class="stat" id="{I("s1")}"><b><span id="{I("n1")}">0</span>+</b><em>countries</em></div></div>')
    js = []; pop(js, "#" + I("hd"), t + .05, P, 12, 1, .3, "power2.out")
    pop(js, "#" + I("p"), W("plus", t + .5), P); pop(js, "#" + I("u"), W("unlimited", t + 1), P); fx(W("plus", t + .5), "pop")
    for q, (cue, val, fb) in enumerate((("15", 15000, t + 3), ("120", 120, t + 5.5))):
        at = W(cue, fb)
        js.append(f'gsap.set("#{I(f"s{q}")}",{{opacity:0}});tl.fromTo("#{I(f"s{q}")}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{P(at - .2)});')
        js.append(f'(function(){{const o={{v:0}};const el=document.getElementById("{I(f"n{q}")}");tl.fromTo(o,{{v:0}},{{v:{val},duration:1.0,ease:"power3.out",onUpdate:()=>{{el.textContent=Math.round(o.v).toLocaleString("en-US");}}}},{P(at - .1)});}})();'); fx(at, "pop")
    return h, js

def k_tech(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div style="position:absolute;left:0;right:0;top:220px;display:flex;justify-content:center;gap:60px">'
         f'<div class="xcard tcard2" id="{I("a")}" style="position:relative">{"<div class=ti>" + ic("bolt", 60, PURPLE, 4) + "</div>"}<div><b>WireGuard engine</b><em>rewritten</em></div></div>'
         f'<div class="xcard tcard2" id="{I("b")}" style="position:relative">{"<div class=ti>" + ic("arrowup", 60, PURPLE, 5) + "</div>"}<div><b>VPN Accelerator</b><em>faster long-distance</em></div></div></div>'
         f'<div class="xrow" style="top:560px;gap:40px">{pill(I("c"), "4K streaming", "", "play")}{pill(I("g"), "Low-latency gaming", "", "game")}</div>')
    js = []
    for q, (cid, cue, fb) in enumerate((("a", "wireguard", t + 1.3), ("b", "accelerator", t + 3))):
        at = t + .3 if q == 0 else W(cue, fb); js.append(f'gsap.set("#{I(cid)}",{{opacity:0}});tl.fromTo("#{I(cid)}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.4,ease:"back.out(1.5)"}},{P(at - .2)});'); fx(at, "pop")
    pop(js, "#" + I("c"), W("4k", t + 4), P); pop(js, "#" + I("g"), W("low", t + 5), P); fx(W("4k", t + 4), "pop")
    return h, js

def k_dns(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xcard brw" id="{I("b")}"><div class="bb"><i></i><i></i><i></i><span>webpage.example</span></div>'
         f'<div class="pg"><div class="hero" id="{I("h")}" style="opacity:.25"></div>' + "".join(f'<u id="{I(f"u{q}")}" style="width:{w}%;opacity:.25"></u>' for q, w in enumerate((88, 72, 80, 60))) + '</div></div>'
         f'<div class="nsh" id="{I("ns")}">{ic("shield", 150, PURPLE, 4)}<b>NetShield</b><em id="{I("dl")}">DNS level</em></div>')
    reqs = [("Malware domains", "malware"), ("Ad networks", "ad"), ("Cross-site trackers", "cross")]
    js = [f'tl.fromTo(["#{I("b")}","#{I("ns")}"],{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"expo.out",stagger:.15}},{P(t)});']
    last = t + .4
    for q, (nm, cue) in enumerate(reqs):
        rid = I(f"r{q}"); y = 330 + q * 120
        h += f'<div class="req" id="{rid}">{pill(rid + "p", nm, "rd", "x", RED)}</div>'
        at = max(W(cue, last + .8), last + .4); last = at
        js.append(f'tl.set("#{rid}",{{opacity:1}},{P(at - .35)});tl.fromTo("#{rid}",{{x:1520,y:{y}}},{{x:1240,y:{y},duration:.4,ease:"power2.out"}},{P(at - .35)});')
        js.append(f'tl.to("#{rid}",{{x:1300,y:{y + 30},opacity:.0,rotation:8,duration:.4,ease:"power2.in"}},{P(at + .55)});'); fx(at, "error_buzz")
        js.append(f'tl.fromTo("#{I("ns")} svg",{{scale:1}},{{scale:1.08,duration:.12,yoyo:true,repeat:1}},{P(at + .05)});')
    da = W("dns", last + .6); js.append(f'tl.fromTo("#{I("dl")}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.3}},{P(da)});')
    la = W("loads", e - .9)
    js.append(f'tl.to(["#{I("h")}"] .concat([0,1,2,3].map(q=>"#{I("u")}"+q)),{{opacity:1,duration:.3,stagger:.06}},{P(la - .4)});')
    h += f'<div class="xrow" style="left:150px;right:auto;width:720px;top:790px">{pill(I("ok"), "loads clean", "", "check", GREEN)}</div>'
    pop(js, "#" + I("ok"), la, P); fx(la, "ding_sparkle")
    return h, js

def k_hotel(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xcard hotel" id="{I("c")}">{ic("wifi", 130, MUTED, 4)}<b>Hotel Wi-Fi</b>'
         f'<div style="margin-top:20px">{pill(I("w"), "public network", "rd sm", None)}</div></div>'
         f'<div class="xcard tgl" id="{I("g")}">{ic("shield", 70, PURPLE, 4)}<b>Secure Core</b><div class="sw" id="{I("sw")}"><i id="{I("kn")}"></i></div></div>'
         f'<div class="xrow" style="left:1040px;right:auto;width:560px;top:520px">{pill(I("m"), "maximum protection", "pu", "lock", PURPLE)}</div>')
    js = []; ha = W("hotel", t + .6)
    js.append(f'gsap.set(["#{I("c")}","#{I("g")}"],{{opacity:0}});tl.fromTo("#{I("c")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(t + .1)});')
    pop(js, "#" + I("w"), ha + .4, P); fx(ha, "pop")
    ma = W("maximum", ha + 1); pop(js, "#" + I("m"), ma, P)
    js.append(f'tl.fromTo("#{I("g")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(ma - .3)});')
    sa = W("securecore", ma + 1)
    js.append(f'tl.to("#{I("kn")}",{{x:60,duration:.3,ease:"back.out(2)"}},{P(sa)});tl.to("#{I("sw")}",{{background:"#6D4AFF",duration:.3}},{P(sa)});'
              f'tl.to("#{I("g")}",{{boxShadow:"0 0 0 6px #6D4AFF, 0 30px 70px rgba(109,74,255,.25)",duration:.3}},{P(sa + .1)});'); fx(sa, "click_toggle")
    return h, js

def k_securecore(s, t, e, d, I, W, P, R, fx, t0):
    YOU, SGL, NET, EXIT = (250, 560), (960, 250), (1690, 560), (1330, 560)
    VAULTS = [("ch", "Switzerland", "switzerland", (860, 380)), ("is", "Iceland", "iceland", (860, 560)), ("se", "Sweden", "sweden", (860, 740))]
    def node(nid, x, y, inner, cls=""):
        return f'<div class="scn {cls}" id="{nid}" style="left:{x}px;top:{y}px">{inner}</div>'
    lines = (f'<path id="{I("sp")}" d="M{YOU[0]} {YOU[1]} L{SGL[0]} {SGL[1]} L{NET[0]} {NET[1]}" fill="none" stroke="#CFCBC0" stroke-width="5" stroke-dasharray="4 14" stroke-linecap="round"/>'
             + "".join(f'<path id="{I(f"vp{q}")}" d="M{YOU[0]} {YOU[1]} C {YOU[0] + 250} {YOU[1]}, {p[0] - 250} {p[1]}, {p[0]} {p[1]}" fill="none" stroke="#6D4AFF" stroke-width="5" stroke-linecap="round" opacity="0"/>'
                       f'<path id="{I(f"vq{q}")}" d="M{p[0]} {p[1]} C {p[0] + 200} {p[1]}, {EXIT[0] - 200} {EXIT[1]}, {EXIT[0]} {EXIT[1]}" fill="none" stroke="#6D4AFF" stroke-width="5" stroke-linecap="round" opacity="0"/>' for q, (_, _, _, p) in enumerate(VAULTS))
             + f'<path id="{I("xp")}" d="M{EXIT[0]} {EXIT[1]} L{NET[0]} {NET[1]}" fill="none" stroke="#6D4AFF" stroke-width="5" stroke-linecap="round" opacity="0"/>')
    h = f'<div class="x3d"><div class="scfloor" id="{I("fl")}"></div></div>'
    h += f'<svg class="hline" style="position:absolute;left:0;top:0" width="1920" height="1080">{lines}</svg>'
    h += f'<div class="xrow" style="top:70px">{pill(I("tt"), "Secure Core · multi-hop", "pu", "shield", PURPLE)}</div>'
    h += "".join(f'<div class="pkt" id="{I(f"k{q}")}"></div>' for q in range(3))
    # node boxes are centred on their anchor: measured in JS (they size from their text)
    h += node(I("you"), 0, 0, f'{ic("laptop", 56)}<div><b>You</b><em>hotel Wi-Fi</em></div>')
    h += node(I("sg"), 0, 0, f'{ic("server", 52, MUTED, 4)}<div><b>Single server</b><em>one hop</em></div>')
    for q, (fk, nm, _, _) in enumerate(VAULTS):
        h += node(I(f"v{q}"), 0, 0, f'{flag(fk, 54)}<div><b>{nm}</b><em>hardened server</em></div>', "vault")
    h += node(I("ex"), 0, 0, f'{ic("server", 52, PURPLE, 4)}<div><b>Exit</b><em>destination</em></div>')
    h += node(I("nt"), 0, 0, f'{ic("globe", 56, INK, 4)}<div><b>Internet</b></div>')
    h += f'<div class="xrow" style="top:860px">{pill(I("hf"), "privacy-protected facilities", "sm", "vault")}</div>'
    pos = {"you": YOU, "sg": SGL, "nt": NET, "ex": EXIT, **{f"v{q}": p for q, (_, _, _, p) in enumerate(VAULTS)}}
    js = ['(function(){const P=' + str({I(k): v for k, v in pos.items()}).replace("'", '"').replace("(", "[").replace(")", "]") + ';for(const k in P){const el=document.getElementById(k);el.style.left=(P[k][0]-el.offsetWidth/2)+"px";el.style.top=(P[k][1]-el.offsetHeight/2)+"px";}})();']
    js.append(f'gsap.set("#{I("fl")}",{{rotationX:62,transformPerspective:1400}});tl.fromTo("#{I("fl")}",{{y:0}},{{y:-46,duration:{d:.2f},ease:"none"}},{P(t)});')
    pop(js, "#" + I("tt"), t + .05, P)
    js.append(f'tl.to(["#{I("you")}","#{I("sg")}","#{I("nt")}"],{{opacity:1,duration:.35,stagger:.12}},{P(t + .1)});')
    js.append(f'gsap.set("#{I("sp")}",{{strokeDasharray:"1600",strokeDashoffset:1600}});tl.to("#{I("sp")}",{{strokeDashoffset:0,duration:.8,ease:"power1.inOut"}},{P(W("single", t + .8) - .3)});')
    sc = W("securecore", t + 2.2)
    js.append(f'tl.to(["#{I("sg")}","#{I("sp")}"],{{opacity:.15,duration:.4}},{P(sc)});'); fx(sc, "whoosh")
    last = sc
    for q, (_, _, cue, _) in enumerate(VAULTS):
        at = max(W(cue, last + 1.2) if q else W("hardened", sc + 1.6), last + .3); last = at
        js.append(f'tl.fromTo("#{I(f"v{q}")}",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{P(at)});tl.to("#{I(f"vp{q}")}",{{opacity:1,duration:.4}},{P(at + .1)});'); fx(at, "pop")
    pop(js, "#" + I("hf"), W("facilities", last - .5), P)
    xa = W("exiting", last + .4)
    js.append(f'tl.fromTo("#{I("ex")}",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},{P(xa - .3)});tl.to(["#{I("xp")}","#{I("vq0")}","#{I("vq1")}","#{I("vq2")}"],{{opacity:1,duration:.4}},{P(xa - .2)});'); fx(xa, "pop")
    js.append(f'tl.to("#{I("nt")}",{{boxShadow:"0 0 0 5px #6D4AFF, 0 22px 50px rgba(109,74,255,.25)",duration:.3}},{P(W("internet", xa + .5))});')
    # data packets ride the Secure Core route (you -> vault -> exit -> internet), looping
    # bezier midpoints of the drawn curves (controls are horizontal), so packets stay on the purple lines
    pts = lambda p: [YOU, ((YOU[0] + p[0]) / 2, (YOU[1] + p[1]) / 2), p, ((p[0] + EXIT[0]) / 2, (p[1] + EXIT[1]) / 2), EXIT, (NET[0] - 120, NET[1])]
    for q, (_, _, _, p) in enumerate(VAULTS):
        kid = I(f"k{q}")
        st = max(W(VAULTS[q][2], sc + 2 + q) + .4, xa); path = pts(p); seg = .45   # packets start once the full route (exit) exists
        js.append(f'tl.set("#{kid}",{{opacity:1,x:{path[0][0]},y:{path[0][1]}}},{P(st)});')
        n = max(int((e - st) / (seg * 5 + .2)), 1)
        for r in range(n):
            base = st + r * (seg * 5 + .2)
            for a, b in zip(path, path[1:]):
                js.append(f'tl.fromTo("#{kid}",{{x:{a[0]:.0f},y:{a[1]:.0f}}},{{x:{b[0]:.0f},y:{b[1]:.0f},duration:{seg},ease:"none",immediateRender:false}},{P(base)});'); base += seg
    return h, js

K.NEW.update({"frame": k_frame, "trapped": k_trapped, "easyswitch": k_easyswitch, "forward": k_forward, "e2e": k_e2e, "zeroacc": k_zeroacc,
              "spypixel": k_spypixel, "marketers": k_marketers, "sendfile": k_sendfile, "vs2": k_vs2, "stats": k_stats, "tech": k_tech,
              "dns": k_dns, "hotel": k_hotel, "securecore": k_securecore})
