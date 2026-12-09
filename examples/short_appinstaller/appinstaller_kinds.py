# Application Installer short tutorial: bespoke Creamy Gold kinds built on serein_kinds (road3, show, scard) + mangayomi_kinds (frame2).
# Accent = Deep Teal #0D9488 + Soft Mint #CCFBF1 + Gold #F2C200.
# Safe zones: all text y <= 920; bottom-right (x > 1268, y > 836) kept 100% clear during Subscribe windows.
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import kinds as K
import mangayomi_kinds as MK  # noqa: F401
import serein_kinds as SK
from proton_kinds import ic, pill, pop, E, INK, MUTED, RED, GREEN
from serein_kinds import show

AI, AIS = "#0D9488", "#CCFBF1"

def alogo(size, extra=""):
    return f'<img src="assets/logos/app_mark.png" alt="" style="width:{size}px;height:{size * 69 // 65}px;object-fit:contain;display:block;flex:none;{extra}" />'

SK.slogo = alogo
SK.RICON = ["folder", "sliders", "bolt"]
SK.PK.IC.update({
    "sliders": '<path d="M10 18h44M10 32h44M10 46h44"/><circle cx="22" cy="18" r="5" fill="#FFF"/><circle cx="42" cy="32" r="5" fill="#FFF"/><circle cx="26" cy="46" r="5" fill="#FFF"/>',
    "usb": '<rect x="20" y="18" width="24" height="34" rx="6"/><path d="M24 8h16v10H24zM28 13h2M34 13h2M32 52v6"/>',
    "disc": '<circle cx="32" cy="32" r="24"/><circle cx="32" cy="32" r="7"/><path d="M18 18l6 6M40 40l6 6"/>',
    "alert": '<path d="M32 10L6 54h52z"/><path d="M32 26v14M32 47v2"/>',
    "terminal": '<rect x="6" y="10" width="52" height="44" rx="6"/><path d="M16 24l10 8-10 8M30 40h16"/>',
    "swap": '<path d="M12 22h38l-10-10M52 42H14l10 10"/>',
})

K.KIT_CSS += r'''
.xpill.ai { border-color: #0D9488; } .xpill.ai > i { background: #0D9488; }
.aiwiz { position: absolute; width: 470px; background: #FFFFFF; border-radius: 22px; box-shadow: 0 28px 65px rgba(31,30,29,.16), 0 0 0 2px #E5E1D5; overflow: hidden; }
.aiwiz .tb { height: 48px; background: #232429; color: #F5F4EE; display: flex; align-items: center; justify-content: space-between; padding: 0 18px; font: 700 19px "JetBrains Mono", monospace; }
.aiwiz .bd { padding: 24px 26px; display: flex; flex-direction: column; gap: 16px; }
.aiwiz .bd b { font: 900 28px "Montserrat"; color: #1F1E1D; }
.aiwiz .ft { display: flex; justify-content: flex-end; gap: 12px; margin-top: 6px; }
.aiwiz .bt { padding: 10px 22px; border-radius: 11px; font: 800 21px "Montserrat"; background: #ECE9E1; color: #4A4945; }
.aiwiz .bt.hi { background: #DC2626; color: #FFFFFF; }
.aisw { width: 104px; height: 54px; border-radius: 27px; background: #D6D3C9; position: relative; padding: 5px; box-sizing: border-box; flex: none; }
.aisw i { display: block; width: 44px; height: 44px; border-radius: 50%; background: #FFFFFF; box-shadow: 0 4px 12px rgba(0,0,0,.18); }
.aifmt { position: absolute; width: 310px; height: 320px; padding: 30px 24px; display: flex; flex-direction: column; align-items: center; justify-content: space-between; text-align: center; box-sizing: border-box; }
.aifmt .ext { font: 900 54px "Montserrat"; color: #0D9488; letter-spacing: -.02em; }
.aifmt b { font: 800 26px/1.2 "Montserrat"; color: #1F1E1D; }
.aifmt code { font: 600 19px "JetBrains Mono", monospace; background: #F6F4EC; border: 2px solid #E5E1D5; color: #4A4945; padding: 7px 14px; border-radius: 12px; }
.aiq { position: absolute; top: 195px; width: 730px; height: 525px; padding: 32px 36px; box-sizing: border-box; }
.aiq .hd { display: flex; align-items: center; justify-content: space-between; margin-bottom: 18px; }
.aiq .hd b { font: 900 36px "Montserrat"; color: #1F1E1D; }
.aiq .sub { font: 600 21px "JetBrains Mono", monospace; color: #73726C; margin-bottom: 22px; }
.aiq .qr { display: flex; align-items: center; justify-content: space-between; padding: 16px 22px; border-radius: 16px; background: #F6F4EC; border: 2px solid #E5E1D5; margin-top: 14px; font: 800 25px "Montserrat"; color: #1F1E1D; }
.aiq .qr span.st { font: 700 19px "JetBrains Mono", monospace; padding: 5px 14px; border-radius: 999px; background: #ECE9E1; color: #73726C; }
'''

# 1. Hook A: Wasting half an afternoon clicking Next, Accept, and Finish across 10 setup windows
def k_wizards(s, t, e, d, I, W, P, R, fx, t0):
    wiz = [
        ("Setup Wizard #1", "Browser Installer", "Next >", "format", 170, 175, -3),
        ("Setup Wizard #2", "Archive Tool v25", "Next >", "brand", 510, 235, 2),
        ("License Agreement", "Media Player Setup", "Accept >", "accept", 860, 185, -2),
        ("Setup Wizard #10", "Runtime Redist x64", "Finish", "finish", 1230, 245, 3),
    ]
    h = f'<div class="xmono" id="{I("lb")}" style="top:110px">fresh windows install pain</div>'
    js = []; pop(js, "#" + I("lb"), t + .05, P, 14, 1)
    for q, (tb, nm, btn, cue, x, y, rot) in enumerate(wiz):
        h += (f'<div class="aiwiz" id="{I(f"w{q}")}" style="left:{x}px;top:{y}px">'
              f'<div class="tb"><span>{tb}</span><span>&times;</span></div>'
              f'<div class="bd"><b>{nm}</b><div style="height:14px;border-radius:7px;background:#ECE9E1;width:82%"></div>'
              f'<div class="ft"><span class="bt">Cancel</span><span class="bt hi" id="{I(f"b{q}")}">{btn}</span></div></div></div>')
        at = t + .14 + q * .55 if q < 2 else W(cue, t + 5.2 + (q - 2) * .7)
        js.append(f'gsap.set("#{I(f"w{q}")}",{{opacity:0}});tl.fromTo("#{I(f"w{q}")}",{{opacity:0,y:45,scale:.88,rotation:0}},{{opacity:1,y:0,scale:1,rotation:{rot},duration:.36,ease:"back.out(1.7)"}},{P(at - .06)});'); fx(at, "pop")
    na = W("next", t + 5.2)
    js.append(f'tl.fromTo("#{I("b1")}",{{scale:1}},{{scale:1.16,duration:.18,yoyo:true,repeat:1}},{P(na)});')
    ta = W("10", t + 7.4)
    h += f'<div class="xrow" style="top:700px">{pill(I("p2"), "Half an afternoon wasted", "gd", None)}{pill(I("p1"), "10+ manual setup windows", "rd", "alert", RED)}</div>'
    pop(js, "#" + I("p2"), W("afternoon", t + 4.5) - .08, P)
    pop(js, "#" + I("p1"), ta - .08, P); fx(ta, "pop")
    return h, js

# 2. Hook B: Or worse, chasing missing runtimes offline
def k_runtimes(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xcard" id="{I("c")}" style="left:410px;top:220px;width:1100px;padding:44px 50px;box-sizing:border-box;border:4px solid #DC2626">'
         f'<div style="display:flex;align-items:center;gap:24px">{ic("alert", 72, RED, 5)}'
         f'<div><div style="font:900 42px Montserrat;color:#DC2626">MISSING RUNTIME ERROR</div>'
         f'<div style="font:600 24px JetBrains Mono,monospace;color:#4A4945;margin-top:6px">VCRUNTIME140.dll &amp; .NET Desktop Runtime 8 not found</div></div></div>'
         f'<div style="margin-top:30px;display:flex;align-items:center;justify-content:space-between;padding:20px 28px;border-radius:18px;background:#FEE2E2">'
         f'<span style="font:800 28px Montserrat;color:#991B1B">No network driver on fresh Windows</span>'
         f'<span style="font:700 22px JetBrains Mono,monospace;color:#FFFFFF;background:#DC2626;padding:8px 20px;border-radius:999px" id="{I("of")}">OFFLINE</span></div></div>')
    js = []; show(js, "#" + I("c"), t + .06, P, 36); fx(t + .08, "pop")
    oa = W("offline", t + 2.1)
    js.append(f'tl.fromTo("#{I("of")}",{{scale:.75}},{{scale:1.12,duration:.24,yoyo:true,repeat:1,ease:"back.out(2)"}},{P(oa - .05)});'); fx(oa, "pop")
    return h, js

# 3. Hook payoff: Plug in 1 USB drive or mount 1 ISO -> toggle every app -> walk away
def k_usbwalk(s, t, e, d, I, W, P, R, fx, t0):
    apps = ["7-Zip + Runtimes", "Google Chrome", "Office & Utilities"]
    rows = "".join(
        f'<div style="display:flex;align-items:center;justify-content:space-between;padding:14px 24px;border-radius:16px;background:#F6F4EC;border:2px solid #E5E1D5">'
        f'<b style="font:800 26px Montserrat;color:#1F1E1D">{nm}</b><div class="aisw" id="{I(f"s{q}")}"><i id="{I(f"k{q}")}"></i></div></div>'
        for q, nm in enumerate(apps)
    )
    h = (f'<div class="xcard scard" id="{I("u")}" style="left:170px;top:210px;width:360px;height:250px;padding:26px 20px;box-sizing:border-box">'
         f'<div class="ci" style="width:92px;height:92px;background:{AIS}">{ic("usb", 52, AI, 5)}</div><b style="font-size:28px;margin-top:14px">1 USB Drive</b></div>'
         f'<div class="xcard scard" id="{I("iso")}" style="left:170px;top:495px;width:360px;height:250px;padding:26px 20px;box-sizing:border-box">'
         f'<div class="ci" style="width:92px;height:92px;background:#FBF0CC">{ic("disc", 52, "#B98500", 5)}</div><b style="font-size:28px;margin-top:14px">1 Mounted ISO</b></div>'
         f'<div class="xcard" id="{I("ck")}" style="left:600px;top:210px;width:1140px;height:535px;padding:32px 42px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between">'
         f'<div style="display:flex;align-items:center;gap:18px">{alogo(54)}<div style="font:900 38px Montserrat;color:#1F1E1D">Application Installer</div></div>'
         f'<div style="display:flex;flex-direction:column;gap:12px">{rows}</div>'
         f'<div style="display:flex;justify-content:space-between;align-items:center">'
         f'<span style="font:700 22px JetBrains Mono,monospace;color:#73726C">100% Unattended</span>'
         f'{pill(I("wk"), "Install & Walk Away", "ok", "check")}</div></div>')
    js = []
    ua = W("usb", t + 1.4); show(js, "#" + I("u"), t + .08, P, 30); fx(ua, "pop")
    ia = W("iso", t + 3.2); show(js, "#" + I("iso"), ia - .2, P, 30); fx(ia, "pop")
    ta = W("toggle", t + 4.2); show(js, "#" + I("ck"), ta - .25, P, 34)
    for q in range(3):
        at = ta + q * .22
        js.append(f'tl.to("#{I(f"s{q}")}",{{backgroundColor:"#16A34A",duration:.24}},{P(at)});tl.to("#{I(f"k{q}")}",{{x:50,duration:.26,ease:"back.out(2)"}},{P(at)});')
    fx(ta + .1, "click_toggle")
    wa = W("walk", t + 6.1); pop(js, "#" + I("wk"), wa - .08, P); fx(wa, "ding_sparkle")
    return h, js

# 4a. Separate files vs bloated monolithic bundler
def k_separate(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xcard" id="{I("bad")}" style="left:170px;top:210px;width:720px;height:490px;padding:36px 40px;box-sizing:border-box;border:3px solid #FCA5A5">'
         f'<div style="display:flex;align-items:center;justify-content:space-between">'
         f'<b style="font:900 33px Montserrat;color:#DC2626">BLOATED BUNDLERS</b>'
         f'<span style="font:800 19px JetBrains Mono,monospace;background:#FEE2E2;color:#B91C1C;padding:6px 15px;border-radius:999px">1 GIANT FILE</span></div>'
         f'<div style="margin-top:44px;padding:36px 28px;border-radius:22px;background:#FEF2F2;border:3px dashed #DC2626;text-align:center">'
         f'<div style="font:900 34px JetBrains Mono,monospace;color:#1F1E1D">All_Apps_Pack.exe</div>'
         f'<div style="font:800 46px Montserrat;color:#DC2626;margin-top:12px">4.8 GB BUNDLE</div></div>'
         f'<div style="font:700 23px Montserrat;color:#73726C;margin-top:32px;text-align:center">Packs everything into one locked archive</div></div>'
         f'<div class="xcard" id="{I("ok")}" style="left:970px;top:210px;width:780px;height:490px;padding:36px 40px;box-sizing:border-box;border:4px solid #16A34A">'
         f'<div style="display:flex;align-items:center;justify-content:space-between">'
         f'<div style="display:flex;align-items:center;gap:14px">{alogo(46)}<b style="font:900 33px Montserrat;color:#15803D">SEPARATE FOLDER</b></div>'
         f'<span style="font:800 19px JetBrains Mono,monospace;background:#DCFCE7;color:#15803D;padding:6px 15px;border-radius:999px">Installers\\</span></div>'
         f'<div style="display:flex;flex-direction:column;gap:18px;margin-top:34px">'
         f'<div style="padding:18px 24px;border-radius:16px;background:#F6F4EC;border:2px solid #E5E1D5;display:flex;justify-content:space-between;font:700 24px JetBrains Mono,monospace"><span>ChromeSetup.exe</span><span style="color:#16A34A">Separate</span></div>'
         f'<div style="padding:18px 24px;border-radius:16px;background:#F6F4EC;border:2px solid #E5E1D5;display:flex;justify-content:space-between;font:700 24px JetBrains Mono,monospace"><span>7z2606-x64.exe</span><span style="color:#16A34A">Separate</span></div>'
         f'<div style="padding:18px 24px;border-radius:16px;background:#F6F4EC;border:2px solid #E5E1D5;display:flex;justify-content:space-between;font:700 24px JetBrains Mono,monospace"><span>VC_redist.x64.exe</span><span style="color:#16A34A">Separate</span></div></div></div>')
    js = []; show(js, "#" + I("bad"), t + .06, P, 34); fx(t + .1, "pop")
    sa = W("application", t + 4.4); show(js, "#" + I("ok"), sa - .08, P, 34); fx(W("separate", sa + 1.5), "ding_sparkle")
    return h, js

# 4b. Updating Chrome or 7-Zip later = swap 1 file without rebuilding your kit
def k_swap(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xcard" id="{I("c")}" style="left:360px;top:210px;width:1200px;padding:42px 48px;box-sizing:border-box">'
         f'<div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:28px">'
         f'<div style="display:flex;align-items:center;gap:16px">{ic("folder", 52, AI, 5)}<b style="font:900 36px Montserrat;color:#1F1E1D">Installers\\ Folder</b></div>'
         f'<span style="font:700 22px JetBrains Mono,monospace;color:#73726C">config.json stays untouched</span></div>'
         f'<div style="display:flex;align-items:center;justify-content:space-between;gap:24px">'
         f'<div id="{I("old")}" style="flex:1;padding:26px 28px;border-radius:20px;background:#F6F4EC;border:2px solid #E5E1D5;text-align:center">'
         f'<div style="font:700 20px JetBrains Mono,monospace;color:#73726C">OLD FILE</div>'
         f'<div style="font:900 28px JetBrains Mono,monospace;color:#1F1E1D;margin-top:8px">7z2501-x64.exe</div></div>'
         f'<div id="{I("ar")}" style="width:76px;height:76px;border-radius:50%;background:#FBF0CC;display:flex;align-items:center;justify-content:center;flex:none">{ic("swap", 42, "#B98500", 6)}</div>'
         f'<div id="{I("nw")}" style="flex:1;padding:26px 28px;border-radius:20px;background:#DCFCE7;border:3px solid #16A34A;text-align:center">'
         f'<div style="font:800 20px JetBrains Mono,monospace;color:#15803D">SWAPPED IN 1 SEC</div>'
         f'<div style="font:900 28px JetBrains Mono,monospace;color:#15803D;margin-top:8px">7z2606-x64.exe</div></div></div>'
         f'<div style="margin-top:34px;display:flex;justify-content:center;gap:20px">'
         f'{pill(I("p1"), "Update Chrome or 7-Zip", "ai", None)}{pill(I("p2"), "Zero kit rebuild needed", "ok", "check")}</div></div>')
    js = []; show(js, "#" + I("c"), t + .06, P, 34)
    pop(js, "#" + I("p1"), W("chrome", t + .5) - .08, P)
    swa = W("swapping", t + 2.4)
    js.append(f'gsap.set("#{I("nw")}",{{opacity:.35,scale:.92}});'
              f'tl.to("#{I("ar")}",{{rotation:180,scale:1.15,duration:.35,ease:"back.out(2)"}},{P(swa - .1)});'
              f'tl.to("#{I("nw")}",{{opacity:1,scale:1,duration:.35,ease:"back.out(1.8)"}},{P(swa)});'); fx(swa, "pop")
    rba = W("rebuilding", swa + 1.2); pop(js, "#" + I("p2"), rba - .12, P); fx(rba, "ding_sparkle")
    return h, js

# 5. Five native installer formats (.exe, .msi, .bat, .cmd, .reg)
def k_formats(s, t, e, d, I, W, P, R, fx, t0):
    fmts = [
        (".EXE", "Setup Binaries", "Custom /S flags", "exe"),
        (".MSI", "Windows Installer", "msiexec /norestart", "msi"),
        (".BAT", "Batch Scripts", "cmd.exe /c %1", "bat"),
        (".CMD", "Command Scripts", "Silent batch run", "cmd"),
        (".REG", "Registry Tweaks", "regedit.exe /s", "silent"),
    ]
    h = f'<div class="xmono" id="{I("lb")}" style="top:165px">5 native formats supported</div>'
    js = []; pop(js, "#" + I("lb"), t + .05, P, 14, 1); last = t + .1
    h += f'<div class="xrow" style="top:645px">{pill(I("fp"), "Drop straight into Installers\\", "ai", "folder", AI)}</div>'
    pop(js, "#" + I("fp"), t + .12, P)
    for q, (ext, nm, cmd, cue) in enumerate(fmts):
        x = 125 + q * 342
        gd = " gold" if q in (0, 1, 4) else ""
        h += (f'<div class="xcard aifmt{gd}" id="{I(f"f{q}")}" style="left:{x}px;top:265px">'
              f'<div class="ext">{ext}</div><b>{nm}</b><code>{cmd}</code></div>')
        at = max(W(cue, last + .9), last + .35) if q else W("exe", t + 2.1)
        last = at
        js.append(f'gsap.set("#{I(f"f{q}")}",{{opacity:0}});tl.fromTo("#{I(f"f{q}")}",{{opacity:0,y:48,scale:.9}},{{opacity:1,y:0,scale:1,duration:.36,ease:"back.out(1.7)"}},{P(at - .12)});'); fx(at, "pop")
    return h, js

# 6a. Offline binary inspection engine (15 built-in rules + known app profiles + never launches setup)
def k_engine(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xmono" id="{I("lb")}" style="top:170px">offline silent-switch inspector</div>'
         f'<div class="xcard scard" id="{I("c0")}" style="left:200px;top:265px;width:480px;height:380px;padding:36px 26px;box-sizing:border-box">'
         f'<div style="font:900 92px/1 Montserrat;color:{AI}">15</div><b>Engine Rules</b><em>NSIS, Inno, WiX, InstallShield</em></div>'
         f'<div class="xcard scard" id="{I("c1")}" style="left:720px;top:265px;width:480px;height:380px;padding:36px 26px;box-sizing:border-box">'
         f'<div class="ci" style="background:#FBF0CC">{ic("sliders", 62, "#B98500", 5)}</div><b>Known Profiles</b><em>7-Zip, WinRAR &amp; common apps</em></div>'
         f'<div class="xcard scard gold" id="{I("c2")}" style="left:1240px;top:265px;width:480px;height:380px;padding:36px 26px;box-sizing:border-box">'
         f'<div class="ci" style="background:#DCFCE7">{ic("shield", 62, GREEN, 5)}</div><b>100% Offline</b><em>Never launches setup</em></div>')
    js = []; pop(js, "#" + I("lb"), t + .05, P, 14, 1)
    show(js, "#" + I("c0"), t + .12, P, 38); fx(W("15", t + 2.8), "pop")
    ka = W("known", t + 5.6); show(js, "#" + I("c1"), ka - .15, P, 38); fx(ka, "pop")
    wa = W("without", t + 7.0); show(js, "#" + I("c2"), wa - .12, P, 38); fx(wa, "ding_sparkle")
    return h, js

# 6b. MSI auto-flags (/norestart + verbose logging added automatically)
def k_msiflags(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xcard" id="{I("c")}" style="left:330px;top:225px;width:1260px;padding:42px 48px;box-sizing:border-box">'
         f'<div style="display:flex;align-items:center;gap:18px;margin-bottom:24px">'
         f'<span style="font:900 32px Montserrat;background:{AIS};color:#0F766E;padding:8px 22px;border-radius:14px">.MSI</span>'
         f'<b style="font:900 36px Montserrat;color:#1F1E1D">Automatic Windows Installer Flags</b></div>'
         f'<div style="padding:24px 30px;border-radius:18px;background:#1E2026;color:#F5F4EE;font:700 27px JetBrains Mono,monospace">'
         f'msiexec.exe /i package.msi <span style="color:#4ADE80" id="{I("nr")}">/norestart</span> <span style="color:#FACC15" id="{I("vl")}">/L*v install.log</span></div>'
         f'<div style="margin-top:30px;display:flex;justify-content:center;gap:20px">'
         f'{pill(I("p1"), "Blocks forced reboots", "ok", "check")}{pill(I("p2"), "Verbose log added automatically", "gd", "file")}</div></div>')
    js = []; show(js, "#" + I("c"), t + .06, P, 34)
    nra = W("restart", t + 1.8); pop(js, "#" + I("p1"), nra - .15, P); fx(nra, "pop")
    vla = W("verbose", t + 2.8); pop(js, "#" + I("p2"), vla - .1, P); fx(vla, "ding_sparkle")
    return h, js

# 7. Sequential vs Parallel queues (Mid-video Subscribe safe zone: all elements y <= 735, x>1268 y>836 100% empty!)
def k_queues(s, t, e, d, I, W, P, R, fx, t0):
    seq_rows = "".join(
        f'<div class="qr" id="{I(f"sq{q}")}"><span>{q+1}. {nm}</span><span class="st" id="{I(f"sqs{q}")}">In order</span></div>'
        for q, nm in enumerate(["VC++ Redistributable", ".NET Desktop Runtime 8", "7-Zip Core Tool"])
    )
    par_rows = "".join(
        f'<div class="qr" id="{I(f"pq{q}")}"><span>{nm}</span><span class="st" id="{I(f"pqs{q}")}">Together</span></div>'
        for q, nm in enumerate(["Google Chrome", "Notepad++", "VLC Media Player"])
    )
    h = (f'<div class="xcard aiq" id="{I("ql")}" style="left:190px;border:3px solid #F2C200">'
         f'<div class="hd"><b>SEQUENTIAL QUEUE</b><span style="font:800 20px JetBrains Mono,monospace;background:#FBF0CC;color:#926000;padding:6px 16px;border-radius:999px">1 &rarr; 2 &rarr; 3</span></div>'
         f'<div class="sub">Runtimes &amp; prerequisites finish in strict order</div>{seq_rows}</div>'
         f'<div class="xcard aiq" id="{I("qr")}" style="left:1000px;border:3px solid {AI}">'
         f'<div class="hd"><b>PARALLEL QUEUE</b><span style="font:800 20px JetBrains Mono,monospace;background:{AIS};color:#0F766E;padding:6px 16px;border-radius:999px">ALL AT ONCE</span></div>'
         f'<div class="sub">Independent tools install simultaneously fast</div>{par_rows}</div>')
    js = []; show(js, "#" + I("ql"), t + .08, P, 34); show(js, "#" + I("qr"), t + .22, P, 34)
    sqa = W("sequential", t + 3.8)
    for q in range(3):
        at = sqa + q * .45
        js.append(f'tl.to("#{I(f"sqs{q}")}",{{backgroundColor:"#FBF0CC",color:"#926000",duration:.25}},{P(at)});')
    fx(sqa, "pop")
    pra = W("parallel", t + 7.6)
    js.append(f'tl.to(["#{I("pqs0")}","#{I("pqs1")}","#{I("pqs2")}"],{{backgroundColor:"#DCFCE7",color:"#15803D",scale:1.06,duration:.3,ease:"back.out(2)"}},{P(pra)});'); fx(pra, "ding_sparkle")
    return h, js

# 8. Persistent logs saved to %TEMP%\AppInstaller_Logs (Outro Subscribe safe zone: bottom <= 680, x>1268 y>836 empty!)
def k_logs(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xcard" id="{I("lg")}" style="left:310px;top:200px;width:1300px;padding:38px 46px;box-sizing:border-box;background:#1E2026;color:#F5F4EE;border-radius:26px">'
         f'<div style="display:flex;align-items:center;gap:16px;margin-bottom:22px">{ic("terminal", 44, "#F2C200", 5)}'
         f'<span style="font:800 29px JetBrains Mono,monospace;color:#F2C200">%TEMP%\\AppInstaller_Logs</span></div>'
         f'<div style="font:600 24px/1.75 JetBrains Mono,monospace;color:#D1D5DB">'
         f'<div id="{I("l0")}" style="color:#4ADE80">[OK] 7-Zip -&gt; Installed silently (exit code 0)</div>'
         f'<div id="{I("l1")}" style="color:#4ADE80">[OK] VC++ Redistributable -&gt; Installed silently (exit code 0)</div>'
         f'<div id="{I("l2")}" style="color:#FDE047">[INFO] Finished: all selected tasks OK, 0 failed</div></div></div>'
         f'<div style="position:absolute;left:310px;top:595px;display:flex;gap:20px">'
         f'{pill(I("p1"), "Persistent install logs", "gd", "file")}{pill(I("p2"), "Exit codes & diagnostics", "ok", "check")}</div>')
    js = []; show(js, "#" + I("lg"), t + .06, P, 32)
    for q in range(3):
        js.append(f'gsap.set("#{I(f"l{q}")}",{{opacity:0}});tl.fromTo("#{I(f"l{q}")}",{{opacity:0,x:-24}},{{opacity:1,x:0,duration:.28}},{P(t + .22 + q * .32)});')
    pop(js, "#" + I("p1"), W("logs", t + .35) - .08, P); fx(t + .3, "pop")
    pop(js, "#" + I("p2"), W("temp", t + 1.45) - .1, P); fx(t + 1.4, "ding_sparkle")
    return h, js

K.NEW.update({
    "wizards": k_wizards,
    "runtimes": k_runtimes,
    "usbwalk": k_usbwalk,
    "separate": k_separate,
    "swap": k_swap,
    "formats": k_formats,
    "engine": k_engine,
    "msiflags": k_msiflags,
    "queues": k_queues,
    "logs": k_logs,
})
