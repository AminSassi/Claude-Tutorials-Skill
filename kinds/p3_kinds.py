# Proton Part 3 kinds (Pass + Drive). Builds on Part 1 (proton_kinds) + Part 2 (p2_kinds: frame window, extra icons, CSS).
import html as H, random
import kinds as K
import proton_kinds as PK
import p2_kinds as P2
from proton_kinds import ic, logo, pill, pop, E, INK, MUTED, PURPLE, RED, GREEN

PK.IC.update({
    "bug": '<ellipse cx="32" cy="36" rx="12" ry="16"/><path d="M32 20v32M20 30H8M20 42H8M44 30h12M44 42h12M24 22l-6-8M40 22l6-8M22 52l-6 6M42 52l6 6"/>',
    "finger": '<path d="M20 30a12 12 0 0 1 24 0v8M26 30a6 6 0 0 1 12 0v12M32 30v18M16 38c0 10 4 16 8 20M48 38c0 8-2 14-6 18"/>',
    "brain2": '<path d="M24 12c-6 0-10 5-9 10-5 2-6 9-2 12-3 4 0 10 5 11 1 5 7 8 12 5V14c-1-1-3-2-6-2zM40 12c6 0 10 5 9 10 5 2 6 9 2 12 3 4 0 10-5 11-1 5-7 8-12 5"/><path d="M10 54L54 10"/>',
    "folder2": '<path d="M6 16h18l6 6h28v30H6z"/>',
    "image2": '<rect x="8" y="12" width="48" height="40" rx="4"/><circle cx="22" cy="25" r="5"/><path d="M8 46l14-12 10 8 10-10 14 14"/>',
    "download": '<path d="M32 8v32M18 28l14 14 14-14M10 52h44"/>',
    "article": '<rect x="12" y="8" width="40" height="48" rx="4"/><path d="M20 20h24M20 30h24M20 40h16"/>',
    "skull": '<path d="M32 8c-13 0-22 9-22 21 0 7 3 12 8 15v10h28V44c5-3 8-8 8-15C54 17 45 8 32 8z"/><circle cx="24" cy="30" r="5"/><circle cx="40" cy="30" r="5"/><path d="M28 54v-6M36 54v-6"/>',
    "eye": '<path d="M6 32c7-11 16-17 26-17s19 6 26 17c-7 11-16 17-26 17S13 43 6 32z"/><circle cx="32" cy="32" r="7"/>',
    "alert": '<path d="M32 8L4 56h56z"/><path d="M32 26v14M32 48h.01"/>',
    "file": '<path d="M18 6h20l10 10v42H18z"/><path d="M38 6v10h10"/>',
    "brokenlink": '<path d="M24 30l-6 6a8 8 0 0 0 11 11l6-6"/><path d="M40 34l6-6a8 8 0 0 0-11-11l-6 6"/><path d="M14 14l8 8M42 42l8 8"/>',
})

K.KIT_CSS += r'''
.brw2 { width: 640px; padding: 0 0 30px; overflow: hidden; }
.brw2 .bb { height: 56px; background: #EFECE4; display: flex; align-items: center; gap: 10px; padding: 0 22px; }
.brw2 .bb i { width: 14px; height: 14px; border-radius: 50%; background: #CFCBC0; display: block; }
.brw2 .bb span { margin-left: 14px; font: 700 24px "Montserrat"; color: #1F1E1D; }
.brw2 .hd { font: 800 30px "Montserrat"; color: #1F1E1D; padding: 26px 34px 6px; }
.pwr { display: flex; align-items: center; gap: 18px; margin: 12px 30px 0; padding: 14px 20px; border-radius: 14px; background: #F7F5EF; font: 700 28px "Montserrat"; color: #1F1E1D; }
.pwr em { margin-left: auto; font: 700 26px "JetBrains Mono", monospace; font-style: normal; color: #73726C; letter-spacing: .12em; }
.vault { width: 470px; padding: 40px; display: flex; flex-direction: column; align-items: center; text-align: center; }
.vault b { font: 900 42px/1.1 "Montserrat"; color: #1F1E1D; margin-top: 18px; } .vault em { font: 600 24px "JetBrains Mono", monospace; font-style: normal; color: #6D4AFF; margin-top: 10px; }
.devp { position: absolute; display: flex; }
.site { width: 760px; padding: 0 0 36px; overflow: hidden; }
.site .form { margin: 30px 44px 0; display: flex; gap: 16px; }
.site .form div { flex: 1; height: 72px; border-radius: 14px; border: 3px solid #E3DFD4; display: flex; align-items: center; padding: 0 22px; font: 600 28px "JetBrains Mono", monospace; color: #A3A199; }
.site .form u { width: 170px; height: 72px; border-radius: 14px; background: #1F1E1D; display: flex; align-items: center; justify-content: center; font: 800 28px "Montserrat"; color: #F5F4EE; text-decoration: none; }
.site .ttl { font: 900 46px/1.1 "Montserrat"; color: #1F1E1D; padding: 34px 44px 0; }
.anode { position: absolute; display: flex; flex-direction: column; align-items: center; gap: 14px; padding: 30px 34px; background: #FFFFFF; border-radius: 26px; box-shadow: 0 30px 70px rgba(31,30,29,.13), 0 0 0 1px rgba(31,30,29,.05); text-align: center; opacity: 0; }
.anode b { font: 900 36px/1.1 "Montserrat"; color: #1F1E1D; } .anode em { font: 600 22px "JetBrains Mono", monospace; font-style: normal; color: #73726C; white-space: nowrap; }
.anode .sw { width: 110px; height: 60px; border-radius: 30px; background: #6D4AFF; position: relative; margin-top: 6px; }
.anode .sw i { position: absolute; left: 56px; top: 6px; width: 48px; height: 48px; border-radius: 50%; background: #FFFFFF; display: block; box-shadow: 0 3px 8px rgba(0,0,0,.2); }
.fcard3 { width: 560px; padding: 38px 40px; display: flex; flex-direction: column; align-items: center; text-align: center; }
.fcard3 b { font: 900 42px "Montserrat"; color: #1F1E1D; margin-top: 18px; }
.code6 { display: flex; gap: 10px; margin-top: 22px; } .code6 span { width: 58px; height: 74px; border-radius: 12px; background: #F7F5EF; display: flex; align-items: center; justify-content: center; font: 800 40px "JetBrains Mono", monospace; color: #1F1E1D; }
.cloudc { left: 330px; top: 200px; width: 1260px; padding: 36px 44px 40px; }
.cloudc .hd { display: flex; align-items: center; gap: 20px; font: 900 44px "Montserrat"; color: #1F1E1D; margin-bottom: 18px; }
.mrow { display: flex; align-items: center; gap: 20px; padding: 18px 22px; border-radius: 16px; background: #F7F5EF; margin-top: 12px; font: 700 30px "Montserrat"; color: #1F1E1D; position: relative; overflow: hidden; }
.mrow em { margin-left: auto; font: 600 24px "JetBrains Mono", monospace; font-style: normal; color: #73726C; white-space: nowrap; }
.scanbar { position: absolute; left: 0; right: 0; top: 0; height: 100%; background: linear-gradient(90deg, rgba(220,38,38,0), rgba(220,38,38,.22), rgba(220,38,38,0)); width: 240px; opacity: 0; }
.dev3 { left: 150px; top: 210px; width: 760px; padding: 36px 40px 40px; }
.dev3 .hd { display: flex; align-items: center; gap: 18px; font: 900 40px "Montserrat"; color: #1F1E1D; margin-bottom: 14px; }
.erow { display: flex; align-items: center; gap: 18px; padding: 16px 20px; border-radius: 14px; background: #F7F5EF; margin-top: 12px; font: 700 28px "Montserrat"; color: #1F1E1D; }
.erow .v { margin-left: auto; font: 600 24px "JetBrains Mono", monospace; color: #4A4945; white-space: nowrap; }
.erow .lk { width: 40px; height: 40px; border-radius: 50%; background: #EEEAFF; display: flex; align-items: center; justify-content: center; opacity: 0; }
.blob { position: absolute; left: 0; top: 0; padding: 10px 16px; border-radius: 12px; background: #EEEAFF; font: 700 22px "JetBrains Mono", monospace; color: #6D4AFF; opacity: 0; white-space: nowrap; }
.lnk { left: 460px; top: 260px; width: 1000px; padding: 40px 46px; }
.lnk .hd { display: flex; align-items: center; gap: 20px; font: 900 44px "Montserrat"; color: #1F1E1D; }
.lnk .rw { display: flex; align-items: center; gap: 20px; margin-top: 26px; padding: 20px 24px; border-radius: 16px; background: #F7F5EF; font: 700 32px "Montserrat"; color: #1F1E1D; }
.lnk .rw em { margin-left: auto; font: 700 26px "JetBrains Mono", monospace; font-style: normal; color: #16A34A; }
.lnk .sw { width: 120px; height: 66px; border-radius: 33px; background: #16A34A; position: relative; flex: none; }
.lnk .sw i { position: absolute; left: 60px; top: 7px; width: 52px; height: 52px; border-radius: 50%; background: #FFFFFF; display: block; box-shadow: 0 3px 8px rgba(0,0,0,.2); }
.lnk .url { margin-top: 18px; font: 600 26px "JetBrains Mono", monospace; color: #73726C; padding: 16px 22px; border-radius: 14px; border: 2px dashed #E3DFD4; }
'''

def _card(cls, x, y, inner, iid, w=None):
    ws = f";width:{w}px" if w else ""
    return f'<div class="xcard {cls}" id="{iid}" style="left:{x}px;top:{y}px{ws}">{inner}</div>'

# ---------------------------------------------------------------- Pass
def k_stealer(s, t, e, d, I, W, P, R, fx, t0):
    rows = [("bank.example", "pw0"), ("mail.example", "pw1"), ("shop.example", "pw2")]
    inner = (f'<div class="bb"><i></i><i></i><i></i><span>Chrome · Edge</span></div><div class="hd">Saved passwords</div>'
             + "".join(f'<div class="pwr" id="{I(f"r{q}")}">{ic("key", 34)}<span>{E(nm)}</span><em>••••••••</em></div>' for q, (nm, _) in enumerate(rows)))
    h = _card("brw2", 230, 230, inner, I("b"))
    h += f'<div class="xrow" style="left:230px;right:auto;width:640px;top:150px">{pill(I("cv"), "convenient", "", "check", GREEN)}</div>'
    h += f'<div id="{I("bug")}" style="position:absolute;left:960px;top:420px;width:130px;height:130px;border-radius:50%;background:#FEE2E2;display:flex;align-items:center;justify-content:center;opacity:0">{ic("bug", 86, RED, 4)}</div>'
    h += _card("ucard", 1290, 290, f'{ic("skull", 96, RED, 4)}<b>Infostealer</b><em>malware script</em>', I("at"))
    h += f'<div class="xrow" style="left:1290px;right:auto;width:380px;top:640px">{pill(I("one"), "in one second", "rd", "clock", RED)}</div>'
    js = [f'gsap.set("#{I("b")}",{{opacity:0}});tl.fromTo("#{I("b")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(t)});',
          f'gsap.set("#{I("at")}",{{opacity:0}});']
    pop(js, "#" + I("cv"), W("convenient", t + 2), P); fx(W("convenient", t + 2), "pop")
    ma = W("info", t + 3.5)
    js.append(f'tl.fromTo("#{I("bug")}",{{opacity:0,x:200,rotation:30}},{{opacity:1,x:0,rotation:0,duration:.5,ease:"back.out(1.6)"}},{P(ma)});'); fx(ma, "error_buzz")
    js.append(f'tl.fromTo("#{I("at")}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{P(W("malware", ma + .4))});')
    ga = W("grabs", ma + 1.4)
    for q in range(3):
        js.append(f'tl.to("#{I(f"r{q}")}",{{x:1060,y:{90 - q * 90},opacity:0,scale:.6,duration:.55,ease:"power2.in"}},{P(ga + q * .12)});')
    js.append(f'tl.to("#{I("b")}",{{boxShadow:"0 0 0 5px rgba(220,38,38,.55), 0 30px 70px rgba(31,30,29,.13)",duration:.25}},{P(ga)});'); fx(ga, "whoosh")
    pop(js, "#" + I("one"), W("one", ga + 1.5), P)
    return h, js

def k_vaultsync(s, t, e, d, I, W, P, R, fx, t0):
    h = _card("vault", 725, 290, f'{logo("pass", 140)}<b>Proton Pass vault</b><em>end-to-end encrypted</em>', I("v"))
    devs = [("Windows", "windows", 300, 250), ("Mac", "mac", 300, 450), ("Linux", "linux", 300, 650),
            ("iPhone", "iphone", 1360, 250), ("Android", "android", 1360, 450), ("Every browser", "browser", 1360, 650)]
    lines = ""
    for q, (nm, cue, x, y) in enumerate(devs):
        h += f'<div class="devp" style="left:{x}px;top:{y}px;width:260px;justify-content:{"flex-end" if x < 960 else "flex-start"}">{pill(I(f"d{q}"), nm, "", "laptop" if q < 3 else ("globe" if q == 5 else "user"))}</div>'
        x1 = x + 260 if x < 960 else x; x2 = 725 if x < 960 else 1195
        lines += f'<line id="{I(f"l{q}")}" x1="{x1}" y1="{y + 36}" x2="{x2}" y2="490" stroke="#C9BEFF" stroke-width="4" stroke-dasharray="6 10" opacity="0"/>'
    h = f'<svg class="hline" style="position:absolute;left:0;top:0" width="1920" height="1080">{lines}</svg>' + h
    h += f'<div class="xmono" id="{I("hd")}" style="top:170px">synced across</div>'
    js = [f'gsap.set("#{I("v")}",{{opacity:0}});tl.fromTo("#{I("v")}",{{opacity:0,scale:.8}},{{opacity:1,scale:1,duration:.5,ease:"back.out(1.6)"}},{P(t)});']
    pop(js, "#" + I("hd"), W("across", t + 1.2), P, 12, 1, .3, "power2.out")
    last = t + .5
    for q, (nm, cue, x, y) in enumerate(devs):
        at = max(W(cue, last + .6), last + .25); last = at
        pop(js, "#" + I(f"d{q}"), at, P); js.append(f'tl.to("#{I(f"l{q}")}",{{opacity:1,duration:.3}},{P(at)});'); fx(at, "pop")
    js.append(f'tl.fromTo("#{I("v")}",{{boxShadow:"0 30px 70px rgba(31,30,29,.13)"}},{{boxShadow:"0 0 0 6px #6D4AFF, 0 30px 80px rgba(109,74,255,.25)",duration:.4}},{P(t + .6)});')
    return h, js

def k_siteask(s, t, e, d, I, W, P, R, fx, t0):
    inner = (f'<div class="bb" style="height:56px;background:#EFECE4;display:flex;align-items:center;gap:10px;padding:0 22px"><i style="width:14px;height:14px;border-radius:50%;background:#CFCBC0;display:block"></i><i style="width:14px;height:14px;border-radius:50%;background:#CFCBC0;display:block"></i><span style="margin-left:14px;font:600 22px JetBrains Mono,monospace;color:#73726C">random-website.example</span></div>'
             f'<div class="ttl">Enter your email to continue</div><div class="form"><div>you@email.com</div><u>Continue</u></div>')
    h = _card("site", 580, 250, inner, I("c"))
    h += f'<div class="xrow" style="top:640px;gap:40px">{pill(I("p0"), "download a file", "", "download")}{pill(I("p1"), "read an article", "", "article")}</div>'
    js = [f'gsap.set("#{I("c")}",{{opacity:0}});tl.fromTo("#{I("c")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(W("random", t + .5) - .2)});']
    js.append(f'tl.fromTo("#{I("c")} .form div",{{borderColor:"#E3DFD4"}},{{borderColor:"#F2C200",duration:.3}},{P(W("email", t + 2))});')
    pop(js, "#" + I("p0"), W("download", t + 3), P); pop(js, "#" + I("p1"), W("read", t + 4), P); fx(W("download", t + 3), "pop")
    return h, js

def k_aliasflow(s, t, e, d, I, W, P, R, fx, t0):
    W_, A_, R_ = (300, 330), (820, 330), (1340, 330)
    h = (f'<div class="anode" id="{I("w")}" style="left:{W_[0] - 40}px;top:{A_[1] - 10}px">{ic("globe", 86, MUTED, 4)}<b>Random website</b><em>random-website.example</em></div>'
         f'<div class="anode" id="{I("a")}" style="left:{A_[0] - 30}px;top:{A_[1] - 30}px">{logo("pass", 80)}<b>Hide-my-email alias</b><em>xyz123@passinbox.com</em><div class="sw" id="{I("sw")}"><i id="{I("kn")}"></i></div></div>'
         f'<div class="anode" id="{I("r")}" style="left:{R_[0] + 40}px;top:{A_[1] - 10}px">{logo("mail", 86)}<b>Your real inbox</b><em>stays private</em></div>')
    h += f'<svg class="hline" style="position:absolute;left:0;top:0" width="1920" height="1080"><line x1="590" y1="470" x2="790" y2="470" stroke="#CFCBC0" stroke-width="5" stroke-dasharray="3 14" stroke-linecap="round"/><line x1="1130" y1="470" x2="1370" y2="470" id="{I("l2")}" stroke="#CFCBC0" stroke-width="5" stroke-dasharray="3 14" stroke-linecap="round"/></svg>'
    h += (f'<div class="xrow" style="left:{W_[0] - 80}px;right:auto;width:420px;top:240px">{pill(I("br"), "breached", "rd", "alert", RED)}</div>'
          f'<div class="xrow" style="left:{A_[0] - 60}px;right:auto;width:480px;top:720px">{pill(I("of"), "off in one click", "pu", "check", PURPLE)}</div>'
          f'<div class="xrow" style="left:{R_[0] + 10}px;right:auto;width:420px;top:720px">{pill(I("ut"), "completely untouched", "", "check", GREEN)}</div>')
    js = [f'tl.to(["#{I("w")}","#{I("a")}","#{I("r")}"],{{opacity:1,duration:.4,stagger:.15}},{P(t)});']
    # normal forwarding first
    for k in range(2):
        eid = I(f"n{k}"); a = t + .5 + k * .7
        h += f'<div class="envl" id="{eid}">{ic("env", 46)}</div>'
        js.append(f'tl.set("#{eid}",{{opacity:1}},{P(a)});tl.fromTo("#{eid}",{{x:600,y:470}},{{x:1360,y:470,duration:1.0,ease:"none"}},{P(a)});tl.set("#{eid}",{{opacity:0}},{P(a + 1.02)});')
    ba = W("breached", t + 1.3); pop(js, "#" + I("br"), ba, P); fx(ba, "error_buzz")
    js.append(f'tl.to("#{I("w")}",{{boxShadow:"0 0 0 5px rgba(220,38,38,.55), 0 30px 70px rgba(31,30,29,.13)",duration:.25}},{P(ba)});')
    oa = W("off", ba + 2.3)
    for k in range(6):
        eid = I(f"s{k}"); a = W("spamming", ba + .8) + k * .3
        h += f'<div class="envl" id="{eid}" style="background:#FEE2E2">{ic("env", 46, RED)}</div>'
        if a + .55 < oa:   # before the switch: spam flows through the alias to the inbox
            js.append(f'tl.set("#{eid}",{{opacity:1}},{P(a)});tl.fromTo("#{eid}",{{x:600,y:470}},{{x:1360,y:470,duration:1.0,ease:"none"}},{P(a)});tl.set("#{eid}",{{opacity:0}},{P(a + 1.02)});')
    for k in range(6):   # after the switch: spam dies at the alias
        eid = I(f"x{k}"); a = oa + .4 + k * .45
        h += f'<div class="envl" id="{eid}" style="background:#FEE2E2">{ic("env", 46, RED)}</div>'
        js.append(f'tl.set("#{eid}",{{opacity:1}},{P(a)});tl.fromTo("#{eid}",{{x:600,y:470}},{{x:780,y:470,duration:.4,ease:"none"}},{P(a)});tl.to("#{eid}",{{opacity:0,scale:.3,rotation:30,duration:.25}},{P(a + .4)});')
    js.append(f'tl.to("#{I("kn")}",{{x:-50,duration:.3,ease:"back.out(2)"}},{P(oa)});tl.to("#{I("sw")}",{{background:"#DAD6CB",duration:.3}},{P(oa)});tl.to("#{I("l2")}",{{opacity:.2,duration:.3}},{P(oa)});'); fx(oa, "click_toggle")
    pop(js, "#" + I("of"), W("click", oa + .8), P)
    ua = W("untouched", oa + 3)
    js.append(f'tl.to("#{I("r")}",{{boxShadow:"0 0 0 6px #16A34A, 0 30px 70px rgba(22,163,74,.2)",duration:.35}},{P(ua - .3)});'); pop(js, "#" + I("ut"), ua - .3, P); fx(ua, "ding_sparkle")
    return h, js

def k_passfeat(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xmono" id="{I("hd")}" style="top:180px">built into Proton Pass</div>'
         f'<div style="position:absolute;left:0;right:0;top:280px;display:flex;justify-content:center;gap:70px">'
         f'<div class="xcard fcard3" id="{I("a")}" style="position:relative">{ic("lock", 90, PURPLE, 4)}<b>2FA codes</b><div class="code6">' + "".join(f'<span id="{I(f"c{q}")}">{n}</span>' for q, n in enumerate("482913")) + '</div></div>'
         f'<div class="xcard fcard3" id="{I("b")}" style="position:relative">{ic("finger", 90, PURPLE, 4)}<b>Passkeys</b><div class="code6"><span style="width:auto;padding:0 22px;font:700 26px JetBrains Mono,monospace;color:#6D4AFF">no password needed</span></div></div></div>')
    js = []; pop(js, "#" + I("hd"), t + .05, P, 12, 1, .3, "power2.out")
    for cid, cue, fb in (("a", "two", t + 1.5), ("b", "pass", t + 4)):
        at = W(cue, fb); js.append(f'gsap.set("#{I(cid)}",{{opacity:0}});tl.fromTo("#{I(cid)}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.4,ease:"back.out(1.5)"}},{P(at - .1)});'); fx(at, "pop")
    rnd = random.Random(3); a0 = W("two", t + 1.5) + 1.4
    for k in range(3):
        for q in range(6): js.append(f'tl.set("#{I(f"c{q}")}",{{textContent:"{rnd.randint(0, 9)}"}},{P(a0 + k * 1.1)});')
    return h, js

# ---------------------------------------------------------------- Drive
def k_cloudscan(s, t, e, d, I, W, P, R, fx, t0):
    files = [("doc", "tax_return_2026.pdf", "2.1 MB · Paris · 14:02"), ("image2", "IMG_4821.jpg", "4.8 MB · GPS: 48.85, 2.35"), ("doc", "contract_signed.docx", "88 KB · edited by you")]
    inner = f'<div class="hd">{ic("cloud", 64, MUTED, 4)}<span>Mainstream cloud drive</span><span style="margin-left:auto">{ic("eye", 54, RED, 4)}</span></div>'
    inner += "".join(f'<div class="mrow" id="{I(f"r{q}")}">{ic(icn, 40)}<span>{E(nm)}</span><em id="{I(f"m{q}")}">{E(md)}</em><div class="scanbar" id="{I(f"s{q}")}"></div></div>' for q, (icn, nm, md) in enumerate(files))
    h = f'<div class="xcard cloudc" id="{I("c")}">{inner}</div>'
    h += f'<div class="xrow" style="top:720px;gap:30px">{pill(I("p0"), "scans file metadata", "rd", "eye", RED)}{pill(I("p1"), "and documents on their servers", "rd", "server", RED)}</div>'
    js = [f'gsap.set("#{I("c")}",{{opacity:0}});tl.fromTo("#{I("c")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(t)});']
    sa = W("scan", t + 1.2)
    for q in range(3):
        js.append(f'tl.set("#{I(f"s{q}")}",{{opacity:1}},{P(sa + q * .15)});tl.fromTo("#{I(f"s{q}")}",{{x:-260}},{{x:1200,duration:1.1,ease:"none",repeat:2}},{P(sa + q * .15)});')
    ma = W("metadata", sa + .6)
    js.append(f'tl.to(["#{I("m0")}","#{I("m1")}","#{I("m2")}"],{{color:"#DC2626",duration:.3}},{P(ma)});'); pop(js, "#" + I("p0"), ma, P); fx(ma, "error_buzz")
    pop(js, "#" + I("p1"), W("documents", ma + .6), P)
    return h, js

def k_ondevice(s, t, e, d, I, W, P, R, fx, t0):
    rows = [("doc", "Files", "tax_return_2026.pdf", "files", "8f#Q2!kd0Zs.enc"), ("file", "File names", "IMG_4821.jpg", "file", "x9K@p1Lw7.enc"),
            ("folder2", "Folder structures", "/Taxes/2026/", "folder", "/a7Fq/Zp2e/")]
    inner = f'<div class="hd">{ic("laptop", 60)}<span>On your device</span></div>'
    inner += "".join(f'<div class="erow">{ic(icn, 38)}<span>{E(nm)}</span><span class="v" id="{I(f"v{q}")}">{E(pl)}</span><span class="lk" id="{I(f"k{q}")}">{ic("lock", 22, PURPLE, 6)}</span></div>' for q, (icn, nm, pl, _, _) in enumerate(rows))
    h = f'<div class="xcard dev3" id="{I("d")}">{inner}</div>'
    h += _card("pmcard", 1290, 260, f'{logo("drive", 120)}<b>Proton Drive</b><em>only encrypted data</em>', I("pd"))
    h += f'<svg class="hline" style="position:absolute;left:0;top:0" width="1920" height="1080"><line x1="930" y1="440" x2="1270" y2="440" stroke="#C9BEFF" stroke-width="5" stroke-dasharray="4 12" stroke-linecap="round"/></svg>'
    h += f'<div class="xrow" style="top:760px">{pill(I("bf"), "encrypted before it leaves your computer", "pu", "lock", PURPLE)}</div>'
    js = [f'tl.fromTo(["#{I("d")}","#{I("pd")}"],{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,ease:"expo.out",stagger:.15}},{P(t)});']
    last = t + .4
    for q, (_, _, _, cue, enc) in enumerate(rows):
        at = max(W(cue, last + .6), last + .3); last = at
        js.append(f'tl.set("#{I(f"v{q}")}",{{textContent:"{enc}",color:"#6D4AFF"}},{P(at + .1)});tl.fromTo("#{I(f"k{q}")}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.5)"}},{P(at + .1)});'); fx(at, "click_toggle")
    ba = W("before", last + .8)
    for k in range(4):
        bid = I(f"b{k}"); a = ba + k * .35
        h += f'<div class="blob" id="{bid}">{["8f#Q2!", "x9K@p1", "/a7Fq/", "Zs0e!w"][k]}</div>'
        js.append(f'tl.set("#{bid}",{{opacity:1}},{P(a)});tl.fromTo("#{bid}",{{x:940,y:420}},{{x:1200,y:420,duration:.7,ease:"power1.inOut"}},{P(a)});tl.set("#{bid}",{{opacity:0}},{P(a + .72)});')
    pop(js, "#" + I("bf"), W("leave", ba + .8), P); fx(ba, "whoosh")
    return h, js

def k_noai(s, t, e, d, I, W, P, R, fx, t0):
    h = _card("vault", 725, 220, f'{logo("drive", 140)}<b>Your private files</b><em>zero-access encrypted</em>', I("v"))
    h += (f'<div style="position:absolute;left:0;right:0;top:640px;display:flex;justify-content:center;gap:50px">'
          f'<div class="xcard tcard2" id="{I("a")}" style="position:relative;width:auto"><div class="ti">{ic("eyeoff", 60, PURPLE, 5)}</div><div><b>Never read</b></div></div>'
          f'<div class="xcard tcard2" id="{I("b")}" style="position:relative;width:auto"><div class="ti">{ic("brain2", 60, PURPLE, 4)}</div><div><b>Never used to train AI models</b></div></div></div>')
    js = [f'gsap.set("#{I("v")}",{{opacity:0}});tl.fromTo("#{I("v")}",{{opacity:0,scale:.85}},{{opacity:1,scale:1,duration:.45,ease:"back.out(1.6)"}},{P(t)});']
    for cid, cue, fb in (("a", "never", t + 1.5), ("b", "train", t + 3.2)):
        at = W(cue, fb); js.append(f'gsap.set("#{I(cid)}",{{opacity:0}});tl.fromTo("#{I(cid)}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"back.out(1.5)"}},{P(at - .1)});'); fx(at, "pop")
    return h, js

def k_revoke(s, t, e, d, I, W, P, R, fx, t0):
    inner = (f'<div class="hd">{logo("drive", 64)}<span>Share link</span></div>'
             f'<div class="rw">{ic("link2", 40)}<span>Public link</span><em id="{I("st")}">Active</em><div class="sw" id="{I("sw")}"><i id="{I("kn")}"></i></div></div>'
             f'<div class="url" id="{I("u")}">drive.proton.me/urls/••••••••</div>')
    h = f'<div class="xcard lnk" id="{I("c")}">{inner}</div>'
    h += f'<div class="xrow" style="top:720px;gap:30px">{pill(I("rv"), "revoke access any time", "pu", "brokenlink", PURPLE)}{pill(I("ok"), "access revoked", "", "check", GREEN)}</div>'
    js = [f'gsap.set("#{I("c")}",{{opacity:0}});tl.fromTo("#{I("c")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(t)});']
    pop(js, "#" + I("rv"), W("revoke", t + .6), P); fx(W("revoke", t + .6), "pop")
    ca = W("click", e - 1.5)
    js.append(f'tl.to("#{I("kn")}",{{x:-54,duration:.3,ease:"back.out(2)"}},{P(ca)});tl.to("#{I("sw")}",{{background:"#DAD6CB",duration:.3}},{P(ca)});'
              f'tl.set("#{I("st")}",{{textContent:"Revoked",color:"#DC2626"}},{P(ca + .1)});tl.to("#{I("u")}",{{opacity:.3,textDecoration:"line-through",duration:.3}},{P(ca + .1)});'); fx(ca, "click_toggle")
    pop(js, "#" + I("ok"), ca + .4, P)
    return h, js

K.NEW.update({"stealer": k_stealer, "vaultsync": k_vaultsync, "siteask": k_siteask, "aliasflow": k_aliasflow, "passfeat": k_passfeat,
              "cloudscan": k_cloudscan, "ondevice": k_ondevice, "noai": k_noai, "revoke": k_revoke})
