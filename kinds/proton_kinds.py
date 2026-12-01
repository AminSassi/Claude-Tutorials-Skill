# Proton Part 1: custom motion kinds for the Creamy Gold kit (registered from shots.py).
# Each kind: f(s, t, e, d, I, W, P, R, fx, t0) -> (html, [js]).  Layout rule: all text stays at y <= 920,
# every pill/card sizes itself from its text (inline-flex + padding), nothing animated relies on CSS translate.
import html as H, math, random
import kinds as K

E = H.escape
INK, MUTED, GOLD, PURPLE, RED, GREEN = "#1F1E1D", "#73726C", "#F2C200", "#6D4AFF", "#DC2626", "#16A34A"

IC = {
    "mail": '<rect x="8" y="14" width="48" height="36" rx="5"/><path d="M9 17l23 18 23-18"/>',
    "cloud": '<path d="M20 48h26a11 11 0 0 0 1-22 15 15 0 0 0-29-3 12 12 0 0 0 2 25z"/>',
    "key": '<circle cx="20" cy="32" r="10"/><path d="M30 32h26M48 32v9M55 32v6"/>',
    "chat": '<path d="M10 14h44v28H30l-12 10V42h-8z"/><path d="M20 25h24M20 32h16"/>',
    "shield": '<path d="M32 6l22 8v16c0 14-9 24-22 28C19 54 10 44 10 30V14z"/>',
    "lock": '<rect x="14" y="28" width="36" height="26" rx="5"/><path d="M21 28v-7a11 11 0 0 1 22 0v7"/><path d="M32 38v6"/>',
    "unlock": '<rect x="14" y="28" width="36" height="26" rx="5"/><path d="M21 28v-7a11 11 0 0 1 21-4"/><path d="M32 38v6"/>',
    "eyeoff": '<path d="M6 32c7-11 16-17 26-17s19 6 26 17c-7 11-16 17-26 17S13 43 6 32z"/><circle cx="32" cy="32" r="7"/><path d="M12 52L52 12"/>',
    "doc": '<path d="M18 6h20l10 10v42H18z"/><path d="M38 6v10h10M24 30h18M24 38h18M24 46h12"/>',
    "pin": '<path d="M32 58s-16-17-16-30a16 16 0 0 1 32 0c0 13-16 30-16 30z"/><circle cx="32" cy="28" r="6"/>',
    "user": '<circle cx="32" cy="22" r="10"/><path d="M12 56c2-12 10-18 20-18s18 6 20 18"/>',
    "brain": '<path d="M24 12c-6 0-10 5-9 10-5 2-6 9-2 12-3 4 0 10 5 11 1 5 7 8 12 5V14c-1-1-3-2-6-2zM40 12c6 0 10 5 9 10 5 2 6 9 2 12 3 4 0 10-5 11-1 5-7 8-12 5"/>',
    "target": '<circle cx="32" cy="32" r="22"/><circle cx="32" cy="32" r="13"/><circle cx="32" cy="32" r="4"/>',
    "link": '<path d="M27 37l10-10"/><path d="M24 30l-6 6a8 8 0 0 0 11 11l6-6"/><path d="M40 34l6-6a8 8 0 0 0-11-11l-6 6"/>',
    "clock": '<circle cx="32" cy="32" r="22"/>',
    "building": '<rect x="12" y="10" width="26" height="46"/><rect x="38" y="26" width="16" height="30"/><path d="M19 20h4M27 20h4M19 30h4M27 30h4M19 40h4M27 40h4M44 36h4M44 46h4"/>',
    "arrowup": '<path d="M32 54V12M16 28l16-16 16 16"/>',
    "arrowdown": '<path d="M32 10v42M16 36l16 16 16-16"/>',
    "arrowright": '<path d="M8 32h46M38 16l16 16-16 16"/>',
    "check": '<path d="M12 34l12 12 28-28"/>',
    "x": '<path d="M18 18l28 28M46 18L18 46"/>',
    "atom": '<circle cx="32" cy="32" r="4"/><ellipse cx="32" cy="32" rx="25" ry="9"/><ellipse cx="32" cy="32" rx="25" ry="9" transform="rotate(60 32 32)"/><ellipse cx="32" cy="32" rx="25" ry="9" transform="rotate(-60 32 32)"/>',
    "cursor": '',
}
def ic(name, size, col=INK, w=4, iid=""):
    i = f' id="{iid}"' if iid else ""
    return f'<svg{i} viewBox="0 0 64 64" width="{size}" height="{size}" style="display:block;flex:none"><g fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{IC[name]}</g></svg>'

LOGO = {"mail": "logos/mail_mark.png", "vpn": "logos/vpn_mark.png", "pass": "logos/pass.svg", "drive": "logos/drive_mark.png", "lumo": "logos/lumo_cat.png"}
def logo(k, size, extra=""):
    return f'<img src="assets/{LOGO[k]}" alt="" style="width:{size}px;height:{size}px;object-fit:contain;display:block;flex:none;{extra}" />'
def bundle(size):   # Proton Unlimited = the 4 apps in one: a 2x2 grid of the official logomarks
    q = size // 2 - 2
    return (f'<div style="width:{size}px;height:{size}px;display:grid;grid-template-columns:{q}px {q}px;gap:4px;flex:none">'
            + "".join(logo(k, q) for k in ("mail", "vpn", "pass", "drive")) + '</div>')
def mark(k, size):
    if k == "bundle": return bundle(size)
    if k == "lumo": return logo("lumo", size, "border-radius:50%")
    return logo(k, size)

CUR = '<svg viewBox="0 0 24 24" width="56" height="56"><path d="M4 2 L4 20 L9 15.5 L12.5 22 L15.5 20.4 L12 14 L19 14 Z" fill="#1F1E1D" stroke="#FFFFFF" stroke-width="1.4"/></svg>'

def pop(js, sel, at, P, y=24, sc=.9, dur=.32, ease="back.out(1.7)"):
    js.append(f'gsap.set("{sel}",{{opacity:0}});tl.fromTo("{sel}",{{opacity:0,y:{y},scale:{sc}}},{{opacity:1,y:0,scale:1,duration:{dur},ease:"{ease}"}},{P(at)});')

def pill(iid, txt, cls="", icon=None, icol=INK):
    i = ic(icon, 34, icol, 5) if icon else '<i></i>'
    return f'<div class="xpill {cls}" id="{iid}">{i}<span>{E(txt)}</span></div>'

K.KIT_CSS += r'''
.xtitle { position: absolute; left: 0; right: 0; text-align: center; font: 900 76px/1.05 "Montserrat"; text-transform: uppercase; letter-spacing: -.02em; color: #1F1E1D; }
.xtitle .w { display: inline-block; margin: 0 .12em; }
.xmono { position: absolute; left: 0; right: 0; text-align: center; font: 600 30px "JetBrains Mono", monospace; color: #73726C; letter-spacing: .04em; text-transform: uppercase; }
.xrow { position: absolute; left: 0; right: 0; display: flex; justify-content: center; align-items: center; gap: 26px; flex-wrap: wrap; }
.xpill { display: inline-flex; align-items: center; gap: 14px; padding: 16px 30px; border-radius: 999px; background: #FFFFFF; border: 3px solid #E3DFD4; font: 800 32px/1.1 "Montserrat"; color: #1F1E1D; white-space: nowrap; box-shadow: 0 14px 34px rgba(31,30,29,.08); }
.xpill > i { width: 14px; height: 14px; border-radius: 50%; background: #A3A199; display: block; flex: none; }
.xpill.pu { border-color: #6D4AFF; } .xpill.pu > i { background: #6D4AFF; }
.xpill.gd { border-color: #F2C200; background: #FBF0CC; } .xpill.gd > i { background: #E8B000; }
.xpill.rd { border-color: #DC2626; color: #B91C1C; } .xpill.rd > i { background: #DC2626; }
.xpill.sm { font-size: 26px; padding: 12px 24px; gap: 12px; }
.xcard { position: absolute; background: #FFFFFF; border-radius: 26px; box-shadow: 0 30px 70px rgba(31,30,29,.13), 0 0 0 1px rgba(31,30,29,.05); }
.xapp { width: 330px; height: 340px; padding: 36px 26px 0; display: flex; flex-direction: column; align-items: center; text-align: center; overflow: hidden; }
.xapp b { font: 800 34px/1.15 "Montserrat"; color: #1F1E1D; margin-top: 18px; }
.xapp .xsk { position: absolute; left: 34px; right: 34px; bottom: 30px; display: flex; flex-direction: column; gap: 11px; }
.xapp .xsk u { display: block; height: 12px; border-radius: 6px; background: #ECE9E1; }
.xbeam { position: absolute; left: 0; right: 0; top: -90px; height: 90px; background: linear-gradient(180deg, rgba(220,38,38,0) 0%, rgba(220,38,38,.16) 80%, rgba(220,38,38,.85) 97%, rgba(220,38,38,0) 100%); opacity: 0; }
.xtag { position: absolute; width: 330px; display: flex; justify-content: center; }
.xtag span { display: inline-flex; align-items: center; gap: 10px; padding: 8px 18px; border-radius: 999px; background: #FFFFFF; border: 2px solid #DC2626; font: 700 22px "JetBrains Mono", monospace; color: #B91C1C; letter-spacing: .06em; }
.xtag span i { width: 10px; height: 10px; border-radius: 50%; background: #DC2626; display: block; }
.xbox { width: 620px; padding: 30px 36px 30px; display: flex; flex-direction: column; align-items: center; text-align: center; }
.xbox b { font: 900 38px/1.12 "Montserrat"; color: #1F1E1D; text-transform: uppercase; margin-top: 14px; }
.xbar { width: 420px; height: 16px; border-radius: 8px; background: #ECE9E1; margin-top: 20px; overflow: hidden; }
.xbar i { display: block; width: 100%; height: 100%; background: #DC2626; transform-origin: 0 50%; transform: scaleX(0); border-radius: 8px; }
.xdot { position: absolute; left: 0; top: 0; width: 14px; height: 14px; margin: -7px 0 0 -7px; border-radius: 50%; background: #DC2626; opacity: 0; }
.xtile { position: absolute; width: 220px; height: 220px; margin: -110px 0 0 -110px; }
.xtile .in { width: 220px; height: 220px; border-radius: 40px; background: #FFFFFF; box-shadow: 0 26px 60px rgba(31,30,29,.14), 0 0 0 1px rgba(31,30,29,.05); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; position: relative; }
.xtile .in b { font: 800 28px "Montserrat"; color: #1F1E1D; }
.xbadge { position: absolute; right: -16px; top: -16px; min-width: 56px; height: 56px; padding: 0 14px; border-radius: 28px; background: #DC2626; color: #FFFFFF; font: 900 28px/56px "Montserrat"; text-align: center; box-shadow: 0 8px 20px rgba(220,38,38,.35); opacity: 0; }
.xbig { position: absolute; left: 0; right: 0; text-align: center; font: 900 240px/1 "Montserrat"; color: #1F1E1D; letter-spacing: -.03em; }
.xcap { position: absolute; left: 0; right: 0; text-align: center; font: 900 50px/1.1 "Montserrat"; color: #1F1E1D; text-transform: uppercase; letter-spacing: -.01em; }
.xbill { left: 220px; width: 700px; height: 124px; padding: 0 30px; display: flex; align-items: center; gap: 24px; }
.xbill .ci { width: 76px; height: 76px; border-radius: 50%; background: #F1EEE6; display: flex; align-items: center; justify-content: center; flex: none; }
.xbill b { font: 800 36px "Montserrat"; color: #1F1E1D; white-space: nowrap; }
.xbill em { margin-left: auto; font: 600 26px "JetBrains Mono", monospace; font-style: normal; color: #73726C; white-space: nowrap; }
.xbill .pl { width: 46px; height: 46px; border-radius: 50%; background: #DC2626; color: #fff; font: 900 34px/46px "Montserrat"; text-align: center; flex: none; }
.xseg { position: absolute; left: 1240px; width: 200px; transform-origin: 50% 100%; transform: scaleY(0); }
.xmerge { left: 680px; top: 280px; width: 560px; height: 330px; display: flex; align-items: center; justify-content: center; gap: 40px; }
.xmerge .n { display: flex; flex-direction: column; align-items: center; font: 900 170px/1 "Montserrat"; color: #1F1E1D; }
.xmerge .n small { font: 700 28px "JetBrains Mono", monospace; color: #73726C; margin-top: 8px; text-transform: uppercase; }
.xmerge .n.mu { color: #A3A199; }
.xshield { position: absolute; left: 850px; top: 330px; width: 220px; height: 250px; }
.xorb { position: absolute; left: 0; top: 0; width: 170px; height: 170px; margin: -85px 0 0 -85px; border-radius: 36px; background: #FFFFFF; box-shadow: 0 26px 60px rgba(31,30,29,.16), 0 0 0 1px rgba(31,30,29,.05); display: flex; align-items: center; justify-content: center; opacity: 0; }
.xbarw { position: absolute; left: 0; right: 0; display: flex; justify-content: center; }
.xlbar { display: inline-flex; gap: 22px; padding: 26px 34px; background: #FFFFFF; border-radius: 34px; box-shadow: 0 30px 70px rgba(31,30,29,.13), 0 0 0 1px rgba(31,30,29,.05); }
.xlbar .it { width: 170px; display: flex; flex-direction: column; align-items: center; gap: 14px; padding: 12px 0; }
.xlbar .it b { font: 800 30px "Montserrat"; color: #1F1E1D; }
.x3d { position: absolute; inset: 0; perspective: 1800px; }
.xorg { left: 230px; top: 230px; width: 760px; height: 470px; padding: 44px 48px; display: flex; flex-direction: column; align-items: flex-start; }
.xorg .mo { font: 600 28px "JetBrains Mono", monospace; color: #73726C; letter-spacing: .06em; }
.xorg .yr { font: 900 220px/1 "Montserrat"; color: #1F1E1D; letter-spacing: -.03em; margin: 10px 0 26px; }
.xgeo { left: 1050px; top: 230px; width: 640px; height: 470px; overflow: hidden; background: #FBFAF6; }
.xgeo .lk { position: absolute; left: 150px; top: 250px; width: 330px; height: 120px; border-radius: 60% 40% 55% 45%; background: #E6ECEF; transform: rotate(-14deg); }
.xpin { position: absolute; left: 262px; top: 150px; width: 116px; height: 116px; }
.xgeol { position: absolute; left: 0; right: 0; top: 300px; display: flex; justify-content: center; }
.xgeol > div { display: inline-flex; align-items: center; gap: 18px; padding: 18px 28px; background: #FFFFFF; border-radius: 20px; box-shadow: 0 16px 40px rgba(31,30,29,.12); }
.xgeol b { font: 900 46px "Montserrat"; color: #1F1E1D; } .xgeol em { font: 600 24px "JetBrains Mono", monospace; font-style: normal; color: #73726C; display: block; margin-top: 4px; }
.xflag { width: 64px; height: 64px; border-radius: 12px; background: #DA291C; position: relative; flex: none; }
.xflag:before, .xflag:after { content: ""; position: absolute; background: #FFFFFF; left: 50%; top: 50%; transform: translate(-50%,-50%); border-radius: 2px; }
.xflag:before { width: 38px; height: 12px; } .xflag:after { width: 12px; height: 38px; }
.xnum { position: absolute; left: 0; right: 0; text-align: center; font: 900 170px/1 "Montserrat"; letter-spacing: -.03em; }
.xcrowd { position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 14px; }
.xcrowd svg { opacity: .22; }
.xvs { top: 230px; width: 800px; padding: 42px 46px 40px; }
.xvs .hd { display: flex; align-items: center; gap: 22px; margin-bottom: 26px; }
.xvs .hd b { font: 900 44px/1.08 "Montserrat"; color: #1F1E1D; text-transform: uppercase; letter-spacing: -.01em; }
.xvs .rw { display: flex; align-items: center; gap: 20px; padding: 16px 0; font: 700 36px/1.2 "Montserrat"; color: #1F1E1D; }
.xvs .ok { width: 52px; height: 52px; border-radius: 50%; background: #DCFCE7; display: flex; align-items: center; justify-content: center; flex: none; }
.xvs .no { width: 52px; height: 52px; border-radius: 50%; background: #FEE2E2; display: flex; align-items: center; justify-content: center; flex: none; }
.xmailc { left: 410px; top: 170px; width: 1100px; padding: 44px 56px 50px; }
.xmailc .to { font: 600 26px "JetBrains Mono", monospace; color: #73726C; }
.xmailc .sj { font: 900 54px/1.1 "Montserrat"; color: #1F1E1D; margin: 18px 0 22px; white-space: pre; }
.xmailc .bd { font: 600 34px/1.55 "JetBrains Mono", monospace; color: #4A4945; white-space: pre; }
.xlockb { position: absolute; right: 44px; top: 36px; width: 104px; height: 104px; border-radius: 50%; background: #EEEAFF; display: flex; align-items: center; justify-content: center; }
.xlockb > div { position: absolute; }
.xlc { width: 330px; height: 330px; padding: 46px 24px 0; display: flex; flex-direction: column; align-items: center; text-align: center; position: relative; }
.xlc b { font: 800 38px/1.15 "Montserrat"; color: #1F1E1D; margin-top: 24px; }
.xlc .eb { position: absolute; right: -18px; top: -18px; width: 76px; height: 76px; border-radius: 50%; background: #6D4AFF; display: flex; align-items: center; justify-content: center; box-shadow: 0 10px 26px rgba(109,74,255,.35); }
.xnode { position: absolute; width: 84px; height: 84px; margin: -42px 0 0 -42px; border-radius: 50%; background: #FFFFFF; border: 5px solid #CFCBC0; box-shadow: 0 8px 22px rgba(31,30,29,.12); display: flex; align-items: center; justify-content: center; }
.xnode .nn { font: 700 26px "JetBrains Mono", monospace; color: #A3A199; position: absolute; }
.xnode .lg { position: absolute; opacity: 0; display: flex; }
.xchk { position: absolute; right: -10px; top: -10px; width: 34px; height: 34px; border-radius: 50%; background: #16A34A; display: flex; align-items: center; justify-content: center; box-shadow: 0 4px 10px rgba(22,163,74,.35); }
.xnode.cur { border-color: #E8B000; box-shadow: 0 0 0 10px rgba(242,194,0,.22), 0 8px 22px rgba(31,30,29,.12); }
.xlab { position: absolute; width: 340px; margin-left: -170px; text-align: center; font: 700 30px/1.12 "Montserrat"; color: #73726C; }
.xlab b { display: block; font: 600 22px "JetBrains Mono", monospace; color: #B98500; margin-bottom: 6px; }
.xlab.cur { color: #1F1E1D; font-weight: 900; }
.xpanelw { position: absolute; left: 0; right: 0; top: 650px; display: flex; justify-content: center; }
.xpanel { display: flex; flex-direction: column; align-items: center; gap: 20px; padding: 26px 40px 30px; background: #FFFFFF; border-radius: 28px; box-shadow: 0 30px 70px rgba(31,30,29,.13), 0 0 0 1px rgba(31,30,29,.05); max-width: 1500px; }
.xpanel .hd { display: flex; align-items: center; gap: 20px; }
.xpanel .hd b { font: 900 42px "Montserrat"; color: #1F1E1D; white-space: nowrap; }
.xpanel .hd em { font: 600 24px "JetBrains Mono", monospace; font-style: normal; color: #73726C; white-space: nowrap; margin-left: 6px; }
.xpanel .cps { display: flex; gap: 18px; flex-wrap: wrap; justify-content: center; }
.xdesc { width: 1080px; padding: 30px 40px 34px; background: #FFFFFF; border-radius: 26px; box-shadow: 0 30px 70px rgba(31,30,29,.14), 0 0 0 1px rgba(31,30,29,.05); position: relative; }
.xdesc .top { display: inline-flex; align-items: center; gap: 18px; position: relative; padding: 6px 12px; }
.xdesc .top svg { position: relative; z-index: 1; }
.xdesc .top b { font: 900 42px "Montserrat"; color: #1F1E1D; white-space: nowrap; position: relative; z-index: 1; }
.xdesc .hlb { position: absolute; left: 0; top: 6px; bottom: 6px; right: 0; background: #FBF0CC; border-radius: 10px; transform-origin: 0 50%; transform: scaleX(0); }
.xdesc u { display: block; height: 14px; border-radius: 7px; background: #ECE9E1; margin-top: 18px; }
.xdesc .tg { position: absolute; left: 40px; top: -26px; padding: 8px 18px; background: #1F1E1D; color: #F5F4EE; font: 700 22px "JetBrains Mono", monospace; letter-spacing: .06em; border-radius: 10px; }
.xdesc .ar { position: absolute; right: 40px; top: 30px; }
.xcur { position: absolute; left: 0; top: 0; opacity: 0; }
'''

# ---------------------------------------------------------------- hook: the 4 apps that scan you
APPS = [("mail", "Email Inbox", "email"), ("cloud", "Cloud Drive", "cloud"), ("key", "Browser Passwords", "browser"), ("chat", "AI Chat History", "ai")]
CW, CG = 330, 40
CX0 = 960 - (4 * CW + 3 * CG) / 2          # 240
def _cardx(q): return CX0 + q * (CW + CG)

def _apps_html(I, top, scanned=False):
    h = ""
    for q, (icn, nm, _) in enumerate(APPS):
        sk = "".join(f'<u style="width:{w}%"></u>' for w in (86, 64, 74))
        red = ";box-shadow:0 0 0 4px rgba(220,38,38,.55), 0 30px 70px rgba(31,30,29,.13)" if scanned else ""
        h += f'<div class="xcard xapp" id="{I(f"a{q}")}" style="left:{_cardx(q):.0f}px;top:{top}px{red}">{ic(icn, 84)}<b>{E(nm)}</b><div class="xsk">{sk}</div><div class="xbeam" id="{I(f"b{q}")}"></div></div>'
    return h

def k_scan(s, t, e, d, I, W, P, R, fx, t0):
    top = 340
    h = f'<div class="xtitle" id="{I("tt")}" style="top:120px;font-size:64px"><span class="w" id="{I("w0")}">EVERY</span><span class="w" id="{I("w1")}">SINGLE</span><span class="w" id="{I("w2")}">DAY</span></div>'
    h += _apps_html(I, top)
    js = []
    for q, wd in enumerate(("every", "single", "day")):
        js.append(f'tl.fromTo("#{I(f"w{q}")}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{P(W(wd, t + q * .3) - .05)});')
    last = t
    for q, (_, _, cue) in enumerate(APPS):
        at = max(W(cue, last + .6), last + .3); last = at
        js.append(f'gsap.set("#{I(f"a{q}")}",{{opacity:0}});tl.fromTo("#{I(f"a{q}")}",{{opacity:0,y:60,rotation:{[-3, 2, -2, 3][q]}}},{{opacity:1,y:0,rotation:0,duration:.45,ease:"back.out(1.5)"}},{P(at - .05)});'); fx(at, "pop")
    sa = W("scanning", t + d - 1.6)
    for q in range(4):
        tg = I(f"t{q}")
        h += f'<div class="xtag" id="{tg}" style="left:{_cardx(q):.0f}px;top:{top - 62}px"><span><i></i>SCANNING</span></div>'
        js.append(f'gsap.set("#{tg}",{{opacity:0}});tl.fromTo("#{tg}",{{opacity:0,y:12}},{{opacity:1,y:0,duration:.25,ease:"power2.out"}},{P(sa + q * .07)});')
        js.append(f'tl.set("#{I(f"b{q}")}",{{opacity:1}},{P(sa + q * .07)});tl.fromTo("#{I(f"b{q}")}",{{y:0}},{{y:{340 + 90},duration:.75,ease:"none",repeat:3}},{P(sa + q * .07)});')
        js.append(f'tl.to("#{I(f"a{q}")}",{{boxShadow:"0 0 0 4px rgba(220,38,38,.55), 0 30px 70px rgba(31,30,29,.13)",duration:.3}},{P(sa + q * .07)});')
        js.append(f'tl.fromTo("#{tg} i",{{opacity:1}},{{opacity:.2,duration:.3,yoyo:true,repeat:5,ease:"sine.inOut"}},{P(sa + .3)});')
    fx(sa, "whoosh")
    js.append(f'tl.fromTo("#{I("")} .xapp",{{scale:1}},{{scale:1.03,duration:{d:.2f},ease:"none"}},{P(t)});')
    return h, js

def k_feed(s, t, e, d, I, W, P, R, fx, t0):
    top0, top1 = 340, 110
    h = _apps_html(I, top0, scanned=True)
    js = [f'tl.to("#{I("")} .xapp",{{y:{top1 - top0},duration:.6,ease:"expo.inOut"}},{P(t)});',
          f'tl.to("#{I("")} .xapp .xsk u",{{background:"#F7D4D4",duration:.4,stagger:.03}},{P(t + .3)});']
    boxes = [("target", "Advertising profile", "advertising", 620), ("brain", "Machine learning models", "machine", 1300)]
    lines = ""; dots = ""
    for b, (icn, nm, cue, cx) in enumerate(boxes):
        bid = I(f"x{b}")
        h += f'<div class="xcard xbox" id="{bid}" style="left:{cx - 310}px;top:620px">{ic(icn, 72, RED, 4)}<b>{E(nm)}</b><div class="xbar"><i id="{bid}f"></i></div></div>'
        at = W(cue, t + 1 + b * 2)
        pop(js, "#" + bid, at, P, 40, .85, .45); fx(at, "pop")
        js.append(f'tl.to("#{bid}f",{{scaleX:1,duration:{max(e - at - .4, .8):.2f},ease:"power1.inOut"}},{P(at + .3)});')
        for q in range(4):
            x1, y1 = _cardx(q) + CW / 2, top1 + 340 + 8; x2, y2 = cx, 612
            lid = I(f"l{b}{q}")
            lines += f'<line id="{lid}" x1="{x1:.0f}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#E7B4B4" stroke-width="3" stroke-dasharray="8 10"/>'
            js.append(f'gsap.set("#{lid}",{{opacity:0}});tl.to("#{lid}",{{opacity:1,duration:.3}},{P(at - .15)});')
            for k in range(2):
                did = I(f"d{b}{q}{k}")
                dots += f'<div class="xdot" id="{did}"></div>'
                js.append(f'tl.set("#{did}",{{opacity:1}},{P(at + k * .45 + q * .1)});tl.fromTo("#{did}",{{x:{x1:.0f},y:{y1}}},{{x:{x2},y:{y2},duration:.9,ease:"none",repeat:{max(int((e - at) / .9), 1)}}},{P(at + k * .45 + q * .1)});')
    h = f'<svg class="hline" style="position:absolute;left:0;top:0" width="1920" height="1080">{lines}</svg>' + h + dots
    return h, js

# ---------------------------------------------------------------- juggling 5 apps / bills
TILES = [("mail", "Email"), ("cloud", "Cloud"), ("shield", "VPN"), ("key", "Passwords"), ("chat", "AI chat")]
TPOS = [(400, 300), (1520, 300), (330, 700), (1590, 700), (960, 790)]

def _tiles(I, rot=True):
    h = ""
    for q, ((icn, nm), (x, y)) in enumerate(zip(TILES, TPOS)):
        r = [-6, 5, 4, -5, 2][q] if rot else 0
        h += f'<div class="xtile" id="{I(f"p{q}")}" style="left:{x}px;top:{y}px"><div class="in" id="{I(f"q{q}")}" style="transform:rotate({r}deg)">{ic(icn, 84)}<b>{E(nm)}</b><div class="xbadge" id="{I(f"g{q}")}">{["3", "12", "!", "9", "5"][q]}</div></div></div>'
    return h

def k_juggle(s, t, e, d, I, W, P, R, fx, t0):
    h = _tiles(I)
    h += f'<div class="xmono" id="{I("m")}" style="top:250px">switching</div><div class="xbig" id="{I("n")}" style="top:290px">5</div><div class="xcap" id="{I("c")}" style="top:540px">different apps</div>'
    h += f'<div class="xrow" style="top:612px"><div class="xpill rd sm" id="{I("o")}"><i></i><span>overwhelming</span></div></div>'
    js = []; sw = W("switching", t + .1)
    pop(js, "#" + I("m"), sw, P, 16, 1, .3, "power2.out")
    for q in range(5):
        at = sw + .1 + q * .1
        js.append(f'gsap.set("#{I(f"p{q}")}",{{opacity:0}});tl.fromTo("#{I(f"p{q}")}",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.4,ease:"back.out(1.8)"}},{P(at)});')
        js.append(f'tl.fromTo("#{I(f"p{q}")}",{{y:0}},{{y:-14,duration:{.8 + q * .07:.2f},yoyo:true,repeat:{max(int(d / .8), 1)},ease:"sine.inOut"}},{P(at + .4)});')
    fx(sw + .1, "pop")
    fv = W("five", sw + .4); pop(js, "#" + I("n"), fv, P, 40, .6, .45, "back.out(2)"); pop(js, "#" + I("c"), W("different", fv + .3), P, 20, 1, .3, "power2.out")
    ov = W("overwhelming", t + d - 1.0)
    pop(js, "#" + I("o"), ov, P, 16, .8, .3); fx(ov, "pop")
    for q in range(5):
        js.append(f'tl.fromTo("#{I(f"q{q}")}",{{rotation:{[-6, 5, 4, -5, 2][q]}}},{{rotation:{[6, -6, -5, 6, -4][q]},duration:.07,yoyo:true,repeat:9,ease:"sine.inOut"}},{P(ov + q * .03)});')
        js.append(f'tl.fromTo("#{I(f"g{q}")}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.28,ease:"back.out(2.5)"}},{P(ov + .1 + q * .08)});')
    return h, js

BILLS = [("shield", "Separate VPN", "vpn"), ("key", "Password manager", "password"), ("cloud", "Encrypted cloud drive", "cloud")]
def k_bills(s, t, e, d, I, W, P, R, fx, t0):
    h = f'<div class="xmono" id="{I("hd")}" style="top:150px">paying for</div>'; js = []; last = t
    pop(js, "#" + I("hd"), t + .05, P, 14, 1, .3, "power2.out")
    segc = ["#4A4945", "#73726C", "#A3A199"]
    for q, (icn, nm, cue) in enumerate(BILLS):
        bid = I(f"b{q}"); top = 240 + q * 160
        h += f'<div class="xcard xbill" id="{bid}" style="top:{top}px;transform:rotate({[-1, 1, -.6][q]}deg)"><div class="ci">{ic(icn, 46)}</div><b>{E(nm)}</b><em>/ month</em><div class="pl">+</div></div>'
        sid = I(f"s{q}"); h += f'<div class="xseg" id="{sid}" style="top:{800 - (q + 1) * 140}px;height:140px;background:{segc[q]};border-radius:{"0 0 18px 18px" if q == 0 else "18px 18px 0 0" if q == 2 else "0"}"></div>'
        at = max(W(cue, last + .8), last + .35) if q else max(W("separate", t + .3), t + .1); last = at
        js.append(f'gsap.set("#{bid}",{{opacity:0}});tl.fromTo("#{bid}",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:.4,ease:"expo.out"}},{P(at - .05)});')
        js.append(f'tl.to("#{sid}",{{scaleY:1,duration:.45,ease:"back.out(1.4)"}},{P(at + .05)});'); fx(at, "pop")
    h += f'<div style="position:absolute;left:1200px;top:800px;width:280px;height:4px;background:#CFCBC0;border-radius:2px"></div><div class="xmono" style="left:1140px;right:auto;width:400px;top:826px;font-size:24px">every month</div>'
    ad = W("adds", t + d - .9)
    h += f'<div class="xrow" style="left:1040px;right:auto;width:600px;top:262px"><div class="xpill rd" id="{I("u")}">{ic("arrowup", 34, RED, 6)}<span>adds up fast</span></div></div>'
    pop(js, "#" + I("u"), ad, P, 30, .7, .35); fx(ad, "pop")
    js.append(f'tl.to("#{I("")} .xseg",{{scaleY:1.06,duration:.25,yoyo:true,repeat:1,ease:"power2.out"}},{P(ad + .1)});')
    return h, js

# ---------------------------------------------------------------- reveal
def k_converge(s, t, e, d, I, W, P, R, fx, t0):
    h = _tiles(I, rot=True)
    h += (f'<div class="xcard xmerge" id="{I("m")}"><div class="n mu">5<small>apps</small></div>{ic("arrowright", 110, "#E8B000", 6)}'
          f'<div class="n">1<small>setup</small></div></div>')
    h += f'<div class="xrow" style="top:700px"><div class="xpill" id="{I("c")}">{ic("clock", 38, INK, 5, I("ck"))}<span>under 15 minutes</span></div></div>'
    js = [f'tl.fromTo("#{I("")} .xtile",{{opacity:0}},{{opacity:1,duration:.25}},{P(t)});']
    ra = W("replace", t + .9)
    for q, (x, y) in enumerate(TPOS):
        js.append(f'tl.to("#{I(f"p{q}")}",{{x:{960 - x},y:{450 - y},scale:.45,rotation:{[-25, 20, 15, -20, 8][q]},duration:.5,ease:"power3.in"}},{P(ra + q * .05)});')
        js.append(f'tl.to("#{I(f"p{q}")}",{{opacity:0,duration:.12}},{P(ra + .5 + q * .05)});')
    fx(ra, "whoosh")
    ma = ra + .7
    js.append(f'gsap.set("#{I("m")}",{{opacity:0,transformPerspective:1200}});tl.fromTo("#{I("m")}",{{opacity:0,rotationY:-90,scale:.8}},{{opacity:1,rotationY:0,scale:1,duration:.6,ease:"back.out(1.4)"}},{P(ma)});'); fx(ma, "pop")
    ca = W("15", ma + .5)
    pop(js, "#" + I("c"), ca, P, 26, .8, .35)
    js.append(f'tl.fromTo("#{I("ck")}",{{rotation:0}},{{rotation:360,duration:1.0,ease:"power2.inOut",transformOrigin:"50% 50%"}},{P(ca + .1)});')
    h = h.replace(f'{ic("clock", 38, INK, 5, I("ck"))}', f'<svg id="{I("ck")}" viewBox="0 0 64 64" width="38" height="38" style="display:block;flex:none"><g fill="none" stroke="#1F1E1D" stroke-width="5" stroke-linecap="round"><circle cx="32" cy="32" r="24"/><path d="M32 18v14l9 6"/></g></svg>')
    fx(ca, "pop")
    return h, js

def k_orbit(s, t, e, d, I, W, P, R, fx, t0):
    keys = ["mail", "vpn", "pass", "drive"]
    shield = (f'<svg class="xshield" id="{I("sh")}" viewBox="0 0 220 250"><defs><filter id="{I("sf")}" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="22" stdDeviation="22" flood-color="#1F1E1D" flood-opacity=".18"/></filter></defs>'
              f'<path d="M110 8l92 32v66c0 64-40 112-92 136C58 218 18 170 18 106V40z" fill="#FFFFFF" stroke="#6D4AFF" stroke-width="6" filter="url(#{I("sf")})"/>'
              f'<rect x="64" y="70" width="92" height="92" rx="16" fill="#DA291C"/><rect x="98" y="86" width="24" height="60" rx="3" fill="#FFFFFF"/><rect x="80" y="104" width="60" height="24" rx="3" fill="#FFFFFF"/></svg>')
    h = f'<div class="xtitle" style="top:90px"><span class="w" id="{I("w0")}">ONE</span><span class="w" id="{I("w1")}">ECOSYSTEM</span></div>'
    h += f'<div style="position:absolute;inset:0" id="{I("st")}">{shield}' + "".join(f'<div class="xorb" id="{I(f"o{q}")}">{logo(k, 112)}</div>' for q, k in enumerate(keys)) + '</div>'
    chips = [("15 minutes", "", None, "clock"), ("Open source", "pu", "open", "doc"), ("Swiss-protected", "pu", "swiss", "shield"), ("$0 start", "gd", "zero", None)]
    h += '<div class="xrow" style="top:820px">' + "".join(pill(I(f"c{q}"), tx, cl, icn, PURPLE if cl == "pu" else INK) for q, (tx, cl, _, icn) in enumerate(chips)) + '</div>'
    js = []
    js.append(f'tl.fromTo("#{I("w0")}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{P(W("one", t + .2) - .05)});')
    js.append(f'tl.fromTo("#{I("w1")}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{P(W("ecosystem", t + 2.5) - .05)});')
    js.append(f'gsap.set("#{I("sh")}",{{opacity:0}});tl.fromTo("#{I("sh")}",{{opacity:0,scale:.4,rotationY:-120,transformPerspective:1000}},{{opacity:1,scale:1,rotationY:0,duration:.8,ease:"back.out(1.5)"}},{P(t)});')
    js.append(f'tl.to("#{I("sh")}",{{rotationY:14,duration:{d / 2:.2f},yoyo:true,repeat:1,ease:"sine.inOut",transformPerspective:1000}},{P(t + .8)});')
    # orbit: tilted ring, front passes under the shield, back passes above it; depth = scale + z-order
    js.append('(function(){const o={a:0};const els=[' + ",".join(f'document.getElementById("{I(f"o{q}")}")' for q in range(4)) + '];'
              'function upd(){els.forEach((el,q)=>{const th=o.a+q*Math.PI/2;const c=Math.cos(th),sn=Math.sin(th);const sc=.72+.28*(c+1)/2;'
              'el.style.transform="translate("+(960+560*sn)+"px,"+(470+200*c)+"px) scale("+sc+")";el.style.zIndex=c>0?30:5;});}'
              f'upd();tl.fromTo(o,{{a:-0.6}},{{a:{-0.6 + d * .55:.3f},duration:{d:.2f},ease:"none",onUpdate:upd}},{P(t)});}})();')
    js.append(f'tl.fromTo("#{I("")} .xorb",{{opacity:0}},{{opacity:1,duration:.4,stagger:.12}},{P(t + .25)});')
    js.append(f'gsap.set("#{I("sh")}",{{zIndex:10}});')
    last = t
    for q, (_, _, cue, _) in enumerate(chips):
        at = t + .15 if cue is None else max(W(cue, last + .8), last + .3); last = at
        pop(js, "#" + I(f"c{q}"), at, P); fx(at, "pop") if q else None
    return h, js

# ---------------------------------------------------------------- why Proton
def k_logobar(s, t, e, d, I, W, P, R, fx, t0):
    ws = ["MY", "COMPLETE", "PROTON", "SETUP"]
    h = '<div class="xtitle" style="top:250px;font-size:96px">' + "".join(f'<span class="w{" goldg" if w == "SETUP" else ""}" id="{I(f"w{q}")}">{w}</span>' for q, w in enumerate(ws)) + '</div>'
    items = [("mail", "Mail"), ("vpn", "VPN"), ("pass", "Pass"), ("drive", "Drive"), ("lumo", "Lumo")]
    h += '<div class="xbarw" style="top:450px"><div class="xlbar" id="' + I("bar") + '">' + "".join(f'<div class="it" id="{I(f"i{q}")}">{mark(k, 104)}<b>{nm}</b></div>' for q, (k, nm) in enumerate(items)) + '</div></div>'
    js = []; last = t
    for q, w in enumerate(ws):
        at = max(W(w.lower(), last + .3), last + .12); last = at
        js.append(f'tl.fromTo("#{I(f"w{q}")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.42,ease:"expo.out"}},{P(at - .05)});')
    h += f'<div class="xmono" id="{I("hd")}" style="top:180px">walking you through</div>'
    pop(js, "#" + I("hd"), t + .05, P, 14, 1, .3, "power2.out")
    pa = W("walking", t + .5)
    js.append(f'gsap.set("#{I("bar")}",{{opacity:0}});tl.fromTo("#{I("bar")}",{{opacity:0,y:40,scale:.94}},{{opacity:1,y:0,scale:1,duration:.45,ease:"expo.out"}},{P(pa - .1)});')
    js.append(f'tl.fromTo("#{I("")} .xlbar .it",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.35,ease:"back.out(1.8)",stagger:.09}},{P(pa)});'); fx(pa, "pop")
    js.append(f'tl.fromTo("#{I("bar")}",{{scale:1}},{{scale:1.04,duration:{max(e - pa, .5):.2f},ease:"none"}},{P(pa + .45)});')
    return h, js

def k_origin(s, t, e, d, I, W, P, R, fx, t0):
    topo = "".join(f'<ellipse cx="{320 + dx}" cy="{230 + dy}" rx="{rx}" ry="{ry}" fill="none" stroke="#ECE9E1" stroke-width="3"/>' for dx, dy, rx, ry in ((-120, -60, 120, 70), (-120, -60, 80, 44), (170, 90, 150, 90), (170, 90, 100, 56), (170, 90, 50, 28)))
    h = (f'<div class="x3d"><div id="{I("rig")}" style="position:absolute;inset:0;transform-style:preserve-3d">'
         f'<div class="xcard xorg" id="{I("l")}"><div class="mo">FOUNDED IN</div><div class="yr" id="{I("y")}">2014</div>'
         f'<div class="xpill sm" id="{I("c")}">{ic("atom", 34, PURPLE, 4)}<span>by scientists who met at CERN</span></div></div>'
         f'<div class="xcard xgeo" id="{I("r")}"><svg width="640" height="470" style="position:absolute;left:0;top:0">{topo}</svg><div class="lk"></div>'
         f'<div class="xpin" id="{I("p")}">{ic("pin", 116, "#E8B000", 5)}</div>'
         f'<div class="xgeol"><div id="{I("g")}"><div class="xflag"></div><div><b>Geneva</b><em>SWITZERLAND</em></div></div></div></div>'
         f'</div></div>')
    js = [f'tl.fromTo("#{I("rig")}",{{rotationY:-14,rotationX:6,z:-160}},{{rotationY:4,rotationX:0,z:0,duration:{d:.2f},ease:"power2.out"}},{P(t)});',
          f'gsap.set("#{I("l")}",{{opacity:0}});tl.fromTo("#{I("l")}",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{P(t)});']
    ya = W("2014", t + .4)
    js.append(f'tl.fromTo("#{I("y")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(ya - .05)});'); fx(ya, "pop")
    pop(js, "#" + I("c"), W("scientists", ya + .9), P)
    ra = W("cern", t + 2.4)
    js.append(f'gsap.set("#{I("r")}",{{opacity:0}});tl.fromTo("#{I("r")}",{{opacity:0,x:80}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},{P(ra - .35)});')
    ga = W("geneva", ra + .3)
    js.append(f'gsap.set("#{I("p")}",{{opacity:0}});tl.fromTo("#{I("p")}",{{opacity:0,y:-160}},{{opacity:1,y:0,duration:.5,ease:"bounce.out"}},{P(ga - .2)});'); fx(ga, "pop")
    pop(js, "#" + I("g"), ga + .2, P, 20, .9, .35)
    return h, js

def k_count(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xmono" id="{I("m")}" style="top:250px">used by over</div>'
         f'<div class="xnum" style="top:320px"><span class="goldg" id="{I("n")}">0</span><span class="goldg" id="{I("pl")}">+</span></div>'
         f'<div class="xcap" id="{I("c")}" style="top:540px;font-size:62px">people worldwide</div>')
    rows = ""
    for r in range(3):
        rows += f'<div class="xcrowd" style="top:{660 + r * 68}px">' + "".join(f'<svg class="pp" viewBox="0 0 64 64" width="54" height="54"><g fill="#6D4AFF"><circle cx="32" cy="20" r="11"/><path d="M12 58c2-14 10-20 20-20s18 6 20 20z"/></g></svg>' for _ in range(22)) + '</div>'
    h += rows
    js = []; pop(js, "#" + I("m"), t + .05, P, 14, 1, .3, "power2.out")
    na = W("100", t + 1.2)
    js.append(f'gsap.set("#{I("pl")}",{{opacity:0}});(function(){{const o={{v:0}};const el=document.getElementById("{I("n")}");'
              f'tl.fromTo(o,{{v:0}},{{v:100000000,duration:1.3,ease:"power3.out",onUpdate:()=>{{el.textContent=Math.round(o.v).toLocaleString("en-US");}}}},{P(na - .2)});}})();')
    js.append(f'tl.to("#{I("pl")}",{{opacity:1,duration:.2}},{P(na + 1.1)});'); fx(na, "pop")
    js.append(f'tl.to("#{I("")} .pp",{{opacity:.9,duration:.1,stagger:{{each:.012,from:"random"}}}},{P(na - .1)});')
    pop(js, "#" + I("c"), W("people", na + .8), P, 24, 1, .35, "expo.out")
    return h, js

def k_versus(s, t, e, d, I, W, P, R, fx, t0):
    L = [("venture", "Backed by venture capital"), (None, "Ad profiling of your data")]
    Rr = [("non", "Owned by the non-profit Proton Foundation"), ("strict", "Strict Swiss privacy laws")]
    def card(cid, x, icon, title, rows, good):
        rr = ""
        for q, (_, tx) in enumerate(rows):
            mk = f'<div class="ok">{ic("check", 30, GREEN, 7)}</div>' if good else f'<div class="no">{ic("x", 30, RED, 7)}</div>'
            rr += f'<div class="rw" id="{cid}r{q}">{mk}<span>{E(tx)}</span></div>'
        return f'<div class="xcard xvs" id="{cid}" style="left:{x}px"><div class="hd">{icon}<b>{E(title)}</b></div>{rr}</div>'
    h = card(I("L"), 110, ic("building", 72, MUTED, 4), "Silicon Valley tech giants", L, False)
    shield = f'<svg viewBox="0 0 220 250" width="66" height="75" style="flex:none"><path d="M110 8l92 32v66c0 64-40 112-92 136C58 218 18 170 18 106V40z" fill="#FFFFFF" stroke="#6D4AFF" stroke-width="14"/><rect x="64" y="70" width="92" height="92" rx="16" fill="#DA291C"/><rect x="98" y="86" width="24" height="60" rx="3" fill="#FFFFFF"/><rect x="80" y="104" width="60" height="24" rx="3" fill="#FFFFFF"/></svg>'
    h += card(I("R"), 1010, shield, "Proton", Rr, True)
    js = [f'gsap.set(["#{I("L")}","#{I("R")}"],{{opacity:0}});tl.fromTo("#{I("L")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(t)});']
    va = W("venture", t + 2); js.append(f'gsap.set("#{I("L")}r0",{{opacity:0}});tl.fromTo("#{I("L")}r0",{{opacity:0,x:-24}},{{opacity:1,x:0,duration:.3}},{P(va - .05)});'); fx(va, "pop")
    js.append(f'gsap.set("#{I("L")}r1",{{opacity:0}});tl.fromTo("#{I("L")}r1",{{opacity:0,x:-24}},{{opacity:1,x:0,duration:.3}},{P(va + .65)});')
    ra = W("proton", t + 3.3)
    js.append(f'tl.fromTo("#{I("R")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(ra - .1)});'); fx(ra, "whoosh")
    js.append(f'tl.to("#{I("L")}",{{opacity:.55,scale:.97,duration:.4}},{P(ra)});')
    js.append(f'tl.to("#{I("R")}",{{boxShadow:"0 0 0 6px #F2C200, 0 30px 80px rgba(242,194,0,.25)",duration:.4}},{P(ra + .3)});')
    last = ra
    for q, (cue, _) in enumerate(Rr):
        at = max(W(cue, last + 1), last + .4); last = at
        js.append(f'gsap.set("#{I("R")}r{q}",{{opacity:0}});tl.fromTo("#{I("R")}r{q}",{{opacity:0,x:-24}},{{opacity:1,x:0,duration:.3}},{P(at - .05)});'); fx(at, "pop")
    return h, js

def k_cipher(s, t, e, d, I, W, P, R, fx, t0):
    subj = "Tax return 2026"
    body = ["Hi! Attached are my tax files", "and the signed contract.", "Talk soon, Sam"]
    rnd = random.Random(7); glyph = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz0123456789+/=#%&"
    spans = []; n = [0]
    def sc(txt):
        out = ""
        for ch in txt:
            if ch == " ": out += " "; continue
            sid = I(f"k{n[0]}"); n[0] += 1; spans.append((sid, rnd.choice(glyph)))
            out += f'<span id="{sid}">{E(ch)}</span>'
        return out
    h = (f'<div class="xcard xmailc" id="{I("c")}"><div class="to">To: your accountant</div><div class="sj">{sc(subj)}</div>'
         f'<div class="bd">' + "<br>".join(sc(b) for b in body) + '</div>'
         f'<div class="xlockb"><div id="{I("uo")}">{ic("unlock", 56, PURPLE, 5)}</div><div id="{I("lc")}" style="opacity:0">{ic("lock", 56, PURPLE, 5)}</div></div></div>')
    h += '<div class="xrow" style="top:720px">' + pill(I("p0"), "End-to-end", "pu", "lock", PURPLE) + pill(I("p1"), "Zero-access", "pu", "eyeoff", PURPLE) + '</div>'
    js = [f'gsap.set("#{I("c")}",{{opacity:0}});tl.fromTo("#{I("c")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(t)});']
    a0 = W("end", t + .8); pop(js, "#" + I("p0"), a0, P); fx(a0, "pop")
    a1 = W("zero", a0 + 1); pop(js, "#" + I("p1"), a1, P); fx(a1, "pop")
    ea = W("encryption", a1 + .7)
    for q, (sid, g) in enumerate(spans):
        js.append(f'tl.set("#{sid}",{{textContent:"{g}",color:"#6D4AFF"}},{P(ea - .2 + rnd.uniform(0, .7))});')
    js.append(f'tl.to("#{I("uo")}",{{opacity:0,duration:.15}},{P(ea + .4)});tl.fromTo("#{I("lc")}",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.5)"}},{P(ea + .4)});'); fx(ea + .4, "click_toggle")
    js.append(f'tl.fromTo("#{I("c")}",{{scale:1}},{{scale:1.03,duration:{d:.2f},ease:"none"}},{P(t)});')
    return h, js

def k_lockcards(s, t, e, d, I, W, P, R, fx, t0):
    items = [("mail", "Your emails", "emails"), ("doc", "Your files", "files"), ("key", "Your passwords", "passwords")]
    h = f'<div class="xtitle" style="top:170px;font-size:70px">' + "".join(f'<span class="w" id="{I(f"w{q}")}">{w}</span>' for q, w in enumerate(["NOT", "EVEN", "PROTON", "CAN", "READ"])) + '</div>'
    h += '<div class="xrow" style="top:380px;gap:60px">' + "".join(f'<div class="xcard xlc" id="{I(f"c{q}")}" style="position:relative">{ic(icn, 100)}<b>{E(nm)}</b><div class="eb">{ic("eyeoff", 44, "#FFFFFF", 5)}</div></div>' for q, (icn, nm, _) in enumerate(items)) + '</div>'
    js = []; last = t
    for q, w in enumerate(["not", "even", "proton", "can", "read"]):
        at = max(W(w, last + .2), last + .1); last = at
        js.append(f'tl.fromTo("#{I(f"w{q}")}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{P(at - .05)});')
    last = t + .6
    for q, (_, _, cue) in enumerate(items):
        at = max(W(cue, last + .8), last + .35); last = at
        js.append(f'gsap.set("#{I(f"c{q}")}",{{opacity:0}});tl.fromTo("#{I(f"c{q}")}",{{opacity:0,y:60,rotation:{[-3, 2, -2][q]}}},{{opacity:1,y:0,rotation:{[-2, 1.5, -1][q]},duration:.45,ease:"back.out(1.6)"}},{P(at - .1)});')
        js.append(f'tl.fromTo("#{I(f"c{q}")} .eb",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.5)"}},{P(at + .25)});'); fx(at, "pop")
    return h, js

# ---------------------------------------------------------------- the 6-step wavy roadmap
ROADK = ["mail", "vpn", "pass", "drive", "bundle", "lumo"]
NX = [200 + q * 304 for q in range(6)]
YC, AMP = 385, 90
NY = [YC - AMP if q % 2 == 0 else YC + AMP for q in range(6)]
def _wave_pts():
    return [(x, YC - AMP * math.cos((x - 200) / 304 * math.pi)) for x in range(110, 1811, 10)]
def _wave_d(pts): return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
_PTS = _wave_pts()
_CUM = [0.0]
for a, b in zip(_PTS, _PTS[1:]): _CUM.append(_CUM[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
_LEN = _CUM[-1]
def _len_at(x):
    i = min(range(len(_PTS)), key=lambda k: abs(_PTS[k][0] - x)); return _CUM[i]

def k_road(s, t, e, d, I, W, P, R, fx, t0):
    road = getattr(K._S, "ROAD", []); subs = getattr(K._S, "ROADSUB", [""] * 6)
    act = s.get("act", -1); mode = s.get("mode", "step" if act >= 0 else "intro")
    lit_before = range(act) if mode == "step" else (range(6) if mode in ("cta", "recap") else [])
    dpath = _wave_d(_PTS)
    h = (f'<svg class="hline" style="position:absolute;left:0;top:0" width="1920" height="1080">'
         f'<path id="{I("dp")}" d="{dpath}" fill="none" stroke="#CFCBC0" stroke-width="5" stroke-linecap="round" stroke-dasharray="2 16"/>'
         f'<path id="{I("gp")}" d="{dpath}" fill="none" stroke="#E8B000" stroke-width="7" stroke-linecap="round" stroke-dasharray="{_LEN:.0f}" stroke-dashoffset="{_LEN:.0f}"/></svg>')
    h += f'<div id="{I("cam")}" style="position:absolute;inset:0">'
    for q in range(6):
        lit = q in lit_before
        h += (f'<div class="xnode" id="{I(f"n{q}")}" style="left:{NX[q]}px;top:{NY[q]}px"><span class="nn" id="{I(f"nn{q}")}" style="opacity:{0 if lit else 1}">{q + 1:02d}</span>'
              f'<span class="lg" id="{I(f"lg{q}")}" style="opacity:{1 if lit else 0}">{mark(ROADK[q], 52)}</span>'
              + (f'<span class="xchk">{ic("check", 22, "#FFFFFF", 9)}</span>' if (s.get("checks") and mode == "step" and q < act) else "")
              + (f'<span class="xchk" id="{I(f"ck{q}")}" style="opacity:0">{ic("check", 22, "#FFFFFF", 9)}</span>' if mode == "recap" else "") + '</div>')
        top = NY[q] - 62 - 70 if NY[q] < YC else NY[q] + 58
        blur = "" if (lit or q == act) else "filter:blur(9px);"
        h += f'<div class="xlab" id="{I(f"l{q}")}" style="left:{NX[q]}px;top:{top}px;{blur}"><b>{q + 1:02d}</b>{E(road[q])}</div>'
    h += '</div>'
    js = []
    # gold progress line: up to the last lit node, then extends to the current one
    done_x = NX[act - 1] if (mode == "step" and act > 0) else (NX[5] + 90 if mode == "cta" else (NX[4] if mode == "recap" else 110))
    off0 = _LEN - _len_at(done_x) if done_x > 110 else _LEN
    js.append(f'gsap.set("#{I("gp")}",{{strokeDashoffset:{off0:.0f}}});')
    if mode == "intro":
        # the dotted path draws on left -> right (svg clip, so the page glow behind stays untouched)
        h = h.replace(f'<path id="{I("dp")}"', f'<clipPath id="{I("cp")}"><rect id="{I("cr")}" x="0" y="0" width="0" height="1080"/></clipPath><path clip-path="url(#{I("cp")})" id="{I("dp")}"', 1)
        js.append(f'tl.fromTo("#{I("cr")}",{{attr:{{width:0}}}},{{attr:{{width:1920}},duration:{max(W("step", t + 1.2) - t, .6):.2f},ease:"power1.inOut"}},{P(t)});')
        js.append(f'tl.fromTo("#{I("cam")}",{{scale:1.08}},{{scale:1,duration:{d:.2f},ease:"power2.out"}},{P(t)});')
        st = W("step", t + 1.2)
        for q in range(6):
            js.append(f'gsap.set(["#{I(f"n{q}")}","#{I(f"l{q}")}"],{{opacity:0}});tl.fromTo(["#{I(f"n{q}")}","#{I(f"l{q}")}"],{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},{P(st - .1 + q * .16)});')
        fx(st, "pop")
        sx = W("six", st + 1)
        h += f'<div class="xrow" style="top:690px"><div class="xpill" id="{I("six")}"><span style="font:900 40px Montserrat">6</span><span>parts on our roadmap</span></div></div>'
        pop(js, "#" + I("six"), sx - .05, P, 26, .8, .35); fx(sx, "pop")
        ra = W("roadmap", sx + 1)
        js.append(f'tl.to("#{I("gp")}",{{strokeDashoffset:{_LEN - _len_at(150):.0f},duration:.4}},{P(ra)});')
        return h, js
    js.append(f'tl.fromTo("#{I("cam")}",{{scale:1.02}},{{scale:1,duration:.6,ease:"power2.out"}},{P(t)});')
    if mode == "step":
        q = act; la = t + .15
        js.append(f'tl.to("#{I("gp")}",{{strokeDashoffset:{_LEN - _len_at(NX[q]):.0f},duration:.6,ease:"power2.inOut"}},{P(t)});')
        js.append(f'tl.to("#{I(f"nn{q}")}",{{opacity:0,duration:.15}},{P(la + .35)});tl.fromTo("#{I(f"lg{q}")}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2.4)"}},{P(la + .4)});')
        js.append(f'gsap.set("#{I(f"l{q}")}",{{filter:"blur(9px)"}});tl.to("#{I(f"l{q}")}",{{filter:"blur(0px)",duration:.35}},{P(la + .4)});')
        js.append(f'tl.to("#{I(f"n{q}")}",{{borderColor:"#E8B000",boxShadow:"0 0 0 12px rgba(242,194,0,.22), 0 8px 22px rgba(31,30,29,.12)",scale:1.22,duration:.35,ease:"back.out(2)"}},{P(la + .4)});')
        js.append(f'tl.fromTo("#{I(f"l{q}")}",{{scale:1}},{{scale:1.1,color:"#1F1E1D",duration:.35}},{P(la + .4)});')
        for k in range(6):
            if k != q: js.append(f'tl.to(["#{I(f"n{k}")}","#{I(f"l{k}")}"],{{opacity:.5,duration:.3}},{P(la + .4)});')
        fx(la + .4, "whoosh")
        # detail panel: header (official mark + name + subtitle) and chips on their spoken words
        chips = s.get("chips", [])
        cp = "".join(pill(I(f"c{k}"), tx, "sm" + (" pu" if k == len(chips) - 1 else ""), None) for k, (tx, _) in enumerate(chips))
        h += (f'<div class="xpanelw"><div class="xpanel" id="{I("pn")}"><div class="hd">{mark(ROADK[q], 60)}<b>{q + 1:02d} &nbsp;{E(road[q])}</b><em>{E(subs[q])}</em></div>'
              f'<div class="cps">{cp}</div></div></div>')
        js.append(f'gsap.set("#{I("pn")}",{{opacity:0}});tl.fromTo("#{I("pn")}",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},{P(la + .55)});')
        last = la + .9
        for k, (_, cue) in enumerate(chips):
            at = max(W(cue, last + .6) if cue else last + .5, last + .3); last = at
            pop(js, "#" + I(f"c{k}"), at - .05, P, 18, .85, .3); fx(at, "pop")
        return h, js
    if mode == "recap":   # every step gets its green check on the spoken cue words, then the outro CTA card (s["cta"] builder)
        js.append(f'tl.to("#{I("gp")}",{{strokeDashoffset:0,duration:.8,ease:"power2.inOut"}},{P(t + .1)});')
        last = t + .2
        for q, cue in enumerate(s.get("ats", [None] * 6)):
            at = max(W(cue, last + .35) if cue else last + .35, last + .2); last = at
            js.append(f'tl.fromTo("#{I(f"ck{q}")}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.5)"}},{P(at)});'
                      f'tl.fromTo("#{I(f"n{q}")}",{{scale:1}},{{scale:1.18,duration:.18,yoyo:true,repeat:1}},{P(at)});'); fx(at, "pop")
        if s.get("cta"):
            h2, j2 = s["cta"](s, t, e, d, I, W, P, R, fx, t0); h += h2; js += j2
        return h, js
    # cta: complete roadmap + pointer banner to the partner link at the top of the description
    js.append(f'tl.fromTo("#{I("gp")}",{{strokeDashoffset:{_LEN - _len_at(NX[5]):.0f}}},{{strokeDashoffset:0,duration:.5}},{P(t)});')
    js.append(f'tl.fromTo("#{I("")} .xnode",{{scale:1}},{{scale:1.15,duration:.22,yoyo:true,repeat:1,stagger:.08,ease:"power2.out"}},{P(t + .1)});'); fx(t + .1, "ding_sparkle")
    h += (f'<div class="xpanelw" style="top:660px"><div class="xdesc" id="{I("ds")}"><div class="tg">TOP OF THE DESCRIPTION</div>'
          f'<div class="top"><div class="hlb" id="{I("hl")}"></div>{ic("link", 46, INK, 5)}<b>Partner discount on Proton</b></div>'
          f'<u style="width:72%"></u><u style="width:54%"></u><div class="ar" id="{I("ar")}">{ic("arrowdown", 76, "#1F1E1D", 6)}</div>'
          f'<div class="xcur" id="{I("cu")}">{CUR}</div></div></div>')
    pa = W("partner", t + 2)
    js.append(f'gsap.set("#{I("ds")}",{{opacity:0}});tl.fromTo("#{I("ds")}",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},{P(pa - .3)});'); fx(pa - .3, "whoosh")
    la = W("link", pa + 1.5)
    js.append(f'tl.to("#{I("hl")}",{{scaleX:1,duration:.45,ease:"power2.out"}},{P(la - .1)});')
    ta = W("top", la + .4)
    js.append(f'tl.fromTo("#{I("cu")}",{{opacity:0,x:1000,y:220}},{{opacity:1,x:880,y:44,duration:.55,ease:"power2.inOut"}},{P(ta - .45)});tl.to("#{I("cu")}",{{scale:.82,duration:.08,yoyo:true,repeat:1}},{P(ta + .15)});'); fx(ta + .15, "click_toggle")
    ba = W("below", ta + .6)
    js.append(f'tl.fromTo("#{I("ar")}",{{y:0}},{{y:16,duration:.32,yoyo:true,repeat:{max(int((e - ba) / .32), 1)},ease:"sine.inOut"}},{P(ba - .1)});')
    return h, js

K.NEW.update({"scan": k_scan, "feed": k_feed, "juggle": k_juggle, "bills": k_bills, "converge": k_converge, "orbit": k_orbit,
              "logobar": k_logobar, "origin": k_origin, "count": k_count, "versus": k_versus, "cipher": k_cipher,
              "lockcards": k_lockcards, "road": k_road})
