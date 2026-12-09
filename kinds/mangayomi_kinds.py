# Mangayomi short tutorial: kinds built on serein_kinds (road3, CSS, helpers) + p2_kinds (frame).
# Accent = Mangayomi red #D32F2F. Text at y <= 920; bottom-right (x>1268, y>836) stays clear for the Subscribe overlay.
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import kinds as K
import serein_kinds as SK
import p2_kinds as P2
from proton_kinds import ic, pill, pop, E, INK, MUTED, RED, GREEN
from serein_kinds import show

MRED, MREDS = "#D32F2F", "#FDE8E8"
def mlogo(size, extra=""):
    return f'<img src="assets/logos/mangayomi_mark.png" alt="" style="width:{size}px;height:{size}px;border-radius:{int(size * .23)}px;display:block;flex:none;{extra}" />'
SK.slogo = mlogo                       # roadmap panel header uses the Mangayomi mark
SK.RICON = ["download", "book", "sync"]
SK.PK.IC.update({
    "book": '<path d="M8 12h18a6 6 0 0 1 6 6v36a5 5 0 0 0-5-5H8zM56 12H38a6 6 0 0 0-6 6v36a5 5 0 0 1 5-5h19z"/>',
    "sync": '<path d="M52 26A22 22 0 0 0 12 22M12 38a22 22 0 0 0 40 4"/><path d="M52 12v14H38M12 52V38h14"/>',
    "film": '<rect x="8" y="12" width="48" height="40" rx="5"/><path d="M8 22h48M8 42h48M18 12v10M30 12v10M42 12v10M18 42v10M30 42v10M42 42v10"/>',
    "folder": '<path d="M6 16h18l6 6h28v30H6z"/>',
    "moon": '<path d="M44 40A20 20 0 0 1 26 12a20 20 0 1 0 18 28z"/>',
    "sun": '<circle cx="32" cy="32" r="10"/><path d="M32 6v8M32 50v8M6 32h8M50 32h8M14 14l6 6M44 44l6 6M14 50l6-6M44 20l6-6"/>',
    "phone": '<rect x="18" y="6" width="28" height="52" rx="5"/><path d="M28 50h8"/>',
    "puzzle": '<path d="M10 22h12a6 6 0 1 1 12 0h12v12a6 6 0 1 1 0 12v12H34a6 6 0 1 0-12 0H10V46a6 6 0 1 0 0-12z"/>',
    "wifioff": '<path d="M6 24c15-14 37-14 52 0M14 33c10-9 26-9 36 0M22 42c6-5 14-5 20 0"/><circle cx="32" cy="51" r="3"/><path d="M10 8l44 48"/>',
    "tag": '<path d="M8 8h22l26 26-22 22L8 30z"/><circle cx="20" cy="20" r="4"/>',
})
K.KIT_CSS += r'''
.xpill.mr { border-color: #D32F2F; } .xpill.mr > i { background: #D32F2F; }
.mtile { position: absolute; width: 300px; height: 230px; padding: 30px 24px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 16px; text-align: center; }
.mtile b { font: 800 30px/1.15 "Montserrat"; color: #1F1E1D; }
.mtile .ad { position: absolute; right: -14px; top: -14px; padding: 6px 14px; border-radius: 10px; background: #DC2626; color: #FFFFFF; font: 900 22px "Montserrat"; opacity: 0; }
.mhub { position: absolute; left: 760px; top: 300px; width: 400px; height: 330px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 20px; }
.mhub b { font: 900 40px/1.1 "Montserrat"; color: #1F1E1D; text-transform: uppercase; text-align: center; }
.mrow { position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 22px; flex-wrap: wrap; }
.mfile { position: absolute; width: 230px; height: 150px; padding: 22px 20px; display: flex; flex-direction: column; justify-content: space-between; }
.mfile .ex { font: 900 34px "Montserrat"; color: #D32F2F; } .mfile b { font: 700 24px "Montserrat"; color: #1F1E1D; }
.mlib { left: 1150px; top: 270px; width: 520px; height: 420px; padding: 34px; }
.mlib .hd { display: flex; align-items: center; gap: 18px; font: 900 34px "Montserrat"; color: #1F1E1D; text-transform: uppercase; }
.mlib .grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin-top: 26px; }
.mlib .grid u { display: block; height: 130px; border-radius: 12px; background: #ECE9E1; transform: scale(.4); opacity: 0; }
.mcatw { left: 380px; top: 230px; width: 1000px; height: 520px; overflow: hidden; }
.mcatw .tabs { display: flex; gap: 14px; padding: 30px 34px 0; }
.mcatw .tab { padding: 12px 24px; border-radius: 999px; font: 800 26px "Montserrat"; background: #F1EEE6; color: #4A4945; opacity: 0; }
.mcatw .tab.on { background: #D32F2F; color: #FFFFFF; }
.mcatw .grid { display: grid; grid-template-columns: repeat(6, 1fr); gap: 18px; padding: 30px 34px; }
.mcatw .grid u { display: block; height: 190px; border-radius: 14px; background: #ECE9E1; }
.mdark { position: absolute; inset: 0; background: #17181C; opacity: 0; }
.mtog { position: absolute; left: 1420px; top: 380px; display: flex; flex-direction: column; align-items: center; gap: 18px; }
.mtog .sw { width: 150px; height: 76px; border-radius: 38px; background: #ECE9E1; position: relative; box-shadow: inset 0 0 0 3px #E3DFD4; }
.mtog .kn { position: absolute; left: 6px; top: 6px; width: 64px; height: 64px; border-radius: 50%; background: #FFFFFF; box-shadow: 0 4px 12px rgba(0,0,0,.18); display: flex; align-items: center; justify-content: center; }
.mcrumb { position: absolute; left: 0; right: 0; display: flex; justify-content: center; align-items: center; gap: 18px; font: 900 44px "Montserrat"; color: #1F1E1D; }
.mcrumb span { opacity: 0; } .mcrumb .sep { color: #A3A199; }
.mtrk { width: 300px; height: 150px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 12px; position: relative; opacity: 0; }
.mtrk b { font: 900 32px "Montserrat"; color: #1F1E1D; } .mtrk em { font: 600 20px "JetBrains Mono", monospace; font-style: normal; color: #73726C; }
.mtrk .st { position: absolute; right: -12px; top: -12px; width: 44px; height: 44px; border-radius: 50%; background: #16A34A; display: flex; align-items: center; justify-content: center; opacity: 0; }
.mcard { position: absolute; padding: 34px 38px; }
.mcard .hd { font: 600 24px "JetBrains Mono", monospace; color: #73726C; text-transform: uppercase; letter-spacing: .05em; }
.mcard .big { font: 900 64px "Montserrat"; color: #1F1E1D; margin-top: 8px; }
.mbar { height: 18px; border-radius: 9px; background: #ECE9E1; margin-top: 18px; overflow: hidden; } .mbar i { display: block; height: 100%; background: #D32F2F; border-radius: 9px; }
.mdot { position: absolute; width: 22px; height: 22px; border-radius: 50%; background: #D32F2F; opacity: 0; }
.mdev { position: absolute; width: 260px; height: 230px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; }
.mdev b { font: 900 28px "Montserrat"; color: #1F1E1D; text-transform: uppercase; }
'''

def W2(W):
    return lambda word, fb, nth=0: word if isinstance(word, float) else W(word, fb, nth)
def k_frame2(s, t, e, d, I, W, P, R, fx, t0):        # frame with absolute-time cues allowed (float cue = timeline second)
    return P2.k_frame(s, t, e, d, I, W2(W), P, R, fx, t0)

# ---------------------------------------------------------------- hook: four apps, ads everywhere
def k_apps(s, t, e, d, I, W, P, R, fx, t0):
    tiles = [("book", "Manga app", "manga", 360, 220), ("doc", "Comics app", "comics", 1260, 220), ("globe", "Novels in a browser tab", "novels", 360, 540), ("film", "Anime player", "anime", 1260, 540)]
    h = ""; js = []; last = t - .5
    for q, (icn, nm, cue, x, y) in enumerate(tiles):
        h += f'<div class="xcard mtile" id="{I(f"a{q}")}" style="left:{x}px;top:{y}px">{ic(icn, 64, MRED, 5)}<b>{E(nm)}</b>' + (f'<span class="ad" id="{I("ad")}">ADS</span>' if q == 3 else "") + '</div>'
        at = max(W(cue, last + .8), last + .3) if q else t + .05; last = at
        js.append(f'gsap.set("#{I(f"a{q}")}",{{opacity:0}});tl.fromTo("#{I(f"a{q}")}",{{opacity:0,scale:.6,rotation:{[-6, 5, 4, -5][q]}}},{{opacity:1,scale:1,rotation:{[-3, 2, 2, -2][q]},duration:.4,ease:"back.out(1.8)"}},{P(at - .05)});'); fx(at, "pop")
    aa = W("ads", t + 7)
    js.append(f'tl.fromTo("#{I("ad")}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.5)"}},{P(aa)});')
    h += f'<div class="xrow" style="top:800px">{pill(I("m"), "Your library is a mess", "rd", None)}</div>'
    ma = W("mess", aa + 1.5); pop(js, "#" + I("m"), ma - .1, P); fx(ma, "pop")
    js.append(f'tl.to(["#{I("a0")}","#{I("a1")}","#{I("a2")}","#{I("a3")}"],{{x:"+=8",duration:.06,yoyo:true,repeat:9,ease:"none"}},{P(ma)});')
    return h, js

# ---------------------------------------------------------------- one app for everything
def k_oneapp(s, t, e, d, I, W, P, R, fx, t0):
    items = [("Manga", "manga"), ("Webtoons", "webtoons"), ("Comics", "comics"), ("Novels", "novels"), ("Anime", "anime"), ("Movies", "movies")]
    h = f'<div class="xcard mhub" id="{I("hub")}">{ic("tag", 0) if False else ""}<div style="font:900 120px/1 Montserrat;color:#D32F2F">1</div><b>free, open-source app</b></div>'
    pos = [(340, 250), (340, 470), (340, 690), (1280, 250), (1280, 470), (1280, 690)]
    js = []; show(js, "#" + I("hub"), t + .05, P, 40); fx(t + .05, "whoosh")
    last = t + .3
    for q, ((nm, cue), (x, y)) in enumerate(zip(items, pos)):
        h += f'<div style="position:absolute;left:{x}px;top:{y}px">{pill(I(f"p{q}"), nm, "mr" if q < 4 else "gd", None)}</div>'
        at = max(W(cue, last + .6), last + .25); last = at; pop(js, "#" + I(f"p{q}"), at - .05, P); fx(at, "pop")
    return h, js

def k_platforms(s, t, e, d, I, W, P, R, fx, t0):
    pl = [("Android", "android", "phone"), ("iOS", "ios", "phone"), ("Windows", "windows", "laptop"), ("macOS", "macos", "laptop"), ("Linux", "linux", "laptop")]
    h = f'<div class="xbarw" style="top:220px"><div>{mlogo(170, "box-shadow:0 30px 70px rgba(211,47,47,.28)")}</div></div><div class="xmono" style="top:440px" id="{I("on")}">on every platform</div>'
    h += '<div class="mrow" style="top:540px">' + "".join(pill(I(f"p{q}"), nm, "", icn) for q, (nm, _, icn) in enumerate(pl)) + '</div>'
    js = []; pop(js, "#" + I("on"), t + .05, P, 14, 1)
    last = t - .3
    for q, (_, cue, _) in enumerate(pl):
        at = max(W(cue, last + .7), last + .25) if q else t + .1; last = at; pop(js, "#" + I(f"p{q}"), at - .05, P); fx(at, "pop")
    return h, js

# ---------------------------------------------------------------- zero ads / zero subscriptions / hosts no content
def k_zeros2(s, t, e, d, I, W, P, R, fx, t0):
    items = [("0", "Ads", "ads"), ("0", "Subscriptions", "subscriptions"), ("No", "Hosted content", "host")]
    h = ""; js = []; last = t - .3
    for q, (big, nm, cue) in enumerate(items):
        x = 210 + q * 520
        h += (f'<div class="xcard szero" id="{I(f"z{q}")}" style="left:{x}px;top:300px"><div style="display:flex;flex-direction:column;align-items:center;padding-top:40px">'
              f'<div class="z" style="color:{MRED}">{big}</div><b style="font:900 42px/1.1 Montserrat;color:#1F1E1D;margin-top:16px;text-transform:uppercase;text-align:center">{nm}</b></div></div>')
        at = max(W(cue, last + 1), last + .3) if q else W("zero", t + .2); last = at
        js.append(f'gsap.set("#{I(f"z{q}")}",{{opacity:0}});tl.fromTo("#{I(f"z{q}")}",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.4,ease:"back.out(1.6)"}},{P(at - .1)});'); fx(at, "pop")
    return h, js

def k_home(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xbarw" style="top:230px"><div id="{I("lg")}">{mlogo(190)}</div></div>'
         f'<div class="xtitle" id="{I("t")}" style="top:470px;font-size:68px">One home for everything</div>'
         f'<div class="mrow" style="top:600px">{pill(I("r"), "you read", "mr", "book", MRED)}{pill(I("w"), "and watch", "gd", "film")}</div>')
    js = []
    js.append(f'gsap.set("#{I("lg")}",{{opacity:0}});tl.fromTo("#{I("lg")}",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.5,ease:"back.out(1.8)"}},{P(t)});'); fx(t, "whoosh")
    show(js, "#" + I("t"), W("home", t + 1.6) - .1, P, 30)
    pop(js, "#" + I("r"), W("read", t + 3.2), P); pop(js, "#" + I("w"), W("watch", t + 3.7), P)
    return h, js

# ---------------------------------------------------------------- import your own files -> local library, offline
def k_importfiles(s, t, e, d, I, W, P, R, fx, t0):
    files = [("CBZ", "Manga archive", "archives"), ("CBR", "Comics", "comics"), ("EPUB", "Novels", "epub"), ("MP4", "Video files", "video")]
    h = (f'<div class="xcard mlib" id="{I("lib")}"><div class="hd">{mlogo(54)}Library</div><div class="grid">'
         + "".join(f'<u id="{I(f"g{q}")}"></u>' for q in range(8)) + '</div></div>')
    js = []; show(js, "#" + I("lib"), t + .05, P)
    last = t - .2
    for q, (ex, nm, cue) in enumerate(files):
        y = 230 + q * 170
        h += f'<div class="xcard mfile" id="{I(f"f{q}")}" style="left:300px;top:{y}px"><div class="ex">{ex}</div><b>{nm}</b></div>'
        at = max(W(cue, last + .8), last + .3) if q else t + .15; last = at
        show(js, "#" + I(f"f{q}"), at - .05, P, 30, .35); fx(at, "pop")
        js.append(f'tl.to("#{I(f"f{q}")}",{{x:930,y:{90 - q * 170 + (q % 2) * 30},scale:.35,opacity:0,duration:.55,ease:"power2.in"}},{P(at + .55)});')
        for g in (2 * q, 2 * q + 1):
            js.append(f'tl.to("#{I(f"g{g}")}",{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{P(at + 1.0 + (g % 2) * .1)});')
    h += f'<div class="mrow" style="top:760px;left:900px;right:0">{pill(I("o1"), "Read locally", "", "folder")}{pill(I("o2"), "Fully offline", "mr", "wifioff", MRED)}</div>'
    la = W("locally", e - 2); pop(js, "#" + I("o1"), la, P); fx(la, "pop")
    oa = W("offline", la + .9); pop(js, "#" + I("o2"), oa, P); fx(oa, "pop")
    return h, js

# ---------------------------------------------------------------- categories + light / dark theme
def k_cats(s, t, e, d, I, W, P, R, fx, t0):
    tabs = ["Reading", "Plan to read", "Completed", "Webtoons"]
    h = (f'<div class="xcard mcatw" id="{I("w")}"><div class="mdark" id="{I("dk")}"></div><div style="position:relative">'
         f'<div class="tabs">' + "".join(f'<span class="tab{" on" if q == 0 else ""}" id="{I(f"t{q}")}">{E(nm)}</span>' for q, nm in enumerate(tabs)) + '</div>'
         f'<div class="grid">' + "".join(f'<u class="cv"></u>' for _ in range(12)) + '</div></div></div>'
         f'<div class="mtog" id="{I("tg")}"><div class="sw" id="{I("sw")}"><div class="kn" id="{I("kn")}">{ic("sun", 36, "#E8B000", 5, I("sun"))}</div></div>'
         f'<b style="font:800 28px Montserrat;color:#1F1E1D" id="{I("tl")}">Light / Dark</b></div>'
         f'<div class="xrow" style="top:110px">{pill(I("c"), "Categories", "mr", "tag", MRED)}{pill(I("th"), "Light or dark theme", "", None)}</div>')
    js = []; show(js, "#" + I("w"), t, P)
    ca = W("categories", t + 1.2); pop(js, "#" + I("c"), ca, P); fx(ca, "pop")
    js.append(f'tl.fromTo("#{I("w")} .tab",{{opacity:0,y:16}},{{opacity:1,y:0,duration:.3,stagger:.12,ease:"back.out(2)"}},{P(ca)});')
    js.append(f'tl.to("#{I("t0")}",{{backgroundColor:"#F1EEE6",color:"#4A4945",duration:.2}},{P(ca + .9)});tl.to("#{I("t2")}",{{backgroundColor:"#D32F2F",color:"#FFFFFF",duration:.2}},{P(ca + .9)});')
    la = W("light", ca + 1.4); pop(js, "#" + I("tg"), la - .2, P); pop(js, "#" + I("th"), la, P); fx(la, "pop")
    da = W("dark", la + .5)
    js.append(f'tl.to("#{I("kn")}",{{x:74,duration:.3,ease:"power2.inOut"}},{P(da)});tl.to("#{I("sw")}",{{backgroundColor:"#1F1E1D",duration:.3}},{P(da)});')
    js.append(f'tl.to("#{I("dk")}",{{opacity:1,duration:.35}},{P(da)});tl.to("#{I("w")} .cv",{{backgroundColor:"#2B2D31",duration:.35}},{P(da)});'); fx(da, "click_toggle")
    return h, js

# ---------------------------------------------------------------- Settings > Tracking: five trackers
def k_trackers(s, t, e, d, I, W, P, R, fx, t0):
    trk = [("MyAnimeList", "anime + manga", "myanimelist"), ("AniList", "anime + manga", "annielist"), ("SIMKL", "anime + shows", "simkl"),
           ("trakt", "shows + movies", "tracked"), ("Kitsu", "anime + manga", "kitsu")]
    h = (f'<div class="mcrumb" style="top:200px"><span id="{I("s")}">Settings</span><span class="sep" id="{I("x")}">›</span><span id="{I("tk")}" style="color:#D32F2F">Tracking</span></div>'
         '<div class="mrow" style="top:360px;left:140px;right:140px">'
         + "".join(f'<div class="xcard mtrk" id="{I(f"k{q}")}"><b>{nm}</b><em>{sub}</em><span class="st" id="{I(f"c{q}")}">{ic("check", 26, "#FFFFFF", 8)}</span></div>' for q, (nm, sub, _) in enumerate(trk)) + '</div>')
    js = []
    sa = W("settings", t + .2); pop(js, "#" + I("s"), sa - .05, P, 20, 1)
    ta = W("tracking", sa + 1); pop(js, "#" + I("x"), ta - .15, P, 0, 1); pop(js, "#" + I("tk"), ta - .05, P, 20, 1); fx(ta, "pop")
    last = ta
    for q, (_, _, cue) in enumerate(trk):
        at = max(W(cue, last + .9), last + .3); last = at
        js.append(f'tl.fromTo("#{I(f"k{q}")}",{{opacity:0,y:40,scale:.9}},{{opacity:1,y:0,scale:1,duration:.35,ease:"back.out(1.8)"}},{P(at - .05)});'); fx(at, "pop")
    ca = W("connect", ta + .8)
    for q in range(5): js.append(f'tl.fromTo("#{I(f"c{q}")}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2.5)"}},{P(max(last + .4, ca) + q * .1)});')
    return h, js

# ---------------------------------------------------------------- every chapter / episode updates your list
def k_sync(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xcard mcard" id="{I("a")}" style="left:250px;top:280px;width:560px"><div class="hd">Mangayomi · reading</div>'
         f'<div class="big">Chapter <span id="{I("ch")}">12</span></div><div class="mbar"><i id="{I("b")}" style="width:40%"></i></div></div>'
         f'<div class="xcard mcard" id="{I("l")}" style="left:1110px;top:280px;width:560px"><div class="hd">Your tracker list</div>'
         f'<div class="big">Progress <span id="{I("pr")}">12</span></div><div class="mbar"><i id="{I("b2")}" style="width:40%;background:#16A34A"></i></div></div>'
         f'<div class="mdot" id="{I("dt")}" style="left:820px;top:380px"></div>'
         f'<div class="xrow" style="top:110px">{pill(I("p1"), "Every chapter + every episode", "", None)}{pill(I("p2"), "Updates automatically", "ok", "sync")}</div>'
         f'<div class="xrow" style="top:640px">{pill(I("p3"), "Never lose your place", "mr", None)}</div>')
    js = []; show(js, "#" + I("a"), t, P); show(js, "#" + I("l"), t + .25, P); pop(js, "#" + I("p1"), t + .3, P)
    ua = W("updates", t + 2.6)
    js.append(f'tl.to("#{I("b")}",{{width:"48%",duration:.4}},{P(ua - .6)});tl.call(()=>{{document.getElementById("{I("ch")}").textContent="13";}},null,{P(ua - .4)});')
    js.append(f'tl.fromTo("#{I("dt")}",{{opacity:1,x:0}},{{opacity:1,x:280,duration:.5,ease:"power1.inOut"}},{P(ua - .3)});tl.to("#{I("dt")}",{{opacity:0,duration:.1}},{P(ua + .2)});')
    js.append(f'tl.to("#{I("b2")}",{{width:"48%",duration:.4}},{P(ua + .2)});tl.call(()=>{{document.getElementById("{I("pr")}").textContent="13";}},null,{P(ua + .25)});')
    js.append(f'tl.call(()=>{{document.getElementById("{I("ch")}").textContent="12";document.getElementById("{I("pr")}").textContent="12";}},null,{P(t)});')
    pop(js, "#" + I("p2"), W("automatically", ua + .9), P); fx(ua, "ding_sparkle")
    pa = W("place", ua + 2.5); pop(js, "#" + I("p3"), pa - .3, P); fx(pa, "pop")
    return h, js

# ---------------------------------------------------------------- backup & restore: local or cloud, new device in seconds
def k_backup(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="mcrumb" style="top:170px"><span id="{I("s")}">Backup</span><span class="sep" id="{I("x")}">&amp;</span><span id="{I("r")}" style="color:#D32F2F">Restore</span></div>'
         f'<div class="xcard mfile" id="{I("f")}" style="left:845px;top:300px"><div class="ex">.backup</div><b>Your library</b></div>'
         f'<div class="xcard mdev" id="{I("d1")}" style="left:330px;top:500px">{ic("folder", 70, INK, 5)}<b>Local</b></div>'
         f'<div class="xcard mdev" id="{I("d2")}" style="left:1330px;top:500px">{ic("cloud", 70, MRED, 5)}<b>Cloud</b></div>'
         f'<div class="xrow" style="top:810px;left:0;right:560px">{pill(I("p"), "New phone or PC in seconds", "ok", "phone")}</div>')
    js = []
    ba = W("backup", t + .3); pop(js, "#" + I("s"), ba - .05, P, 20, 1); pop(js, "#" + I("x"), ba + .15, P, 0, 1)
    ra = W("restore", ba + .5); pop(js, "#" + I("r"), ra - .05, P, 20, 1); fx(ra, "pop")
    ca = W("create", ra + .5); show(js, "#" + I("f"), ca - .05, P, 30); fx(ca, "pop")
    la = W("locally", ca + .6); show(js, "#" + I("d1"), la - .1, P, 30)
    js.append(f'tl.to("#{I("f")}",{{x:-430,y:210,scale:.6,duration:.45,ease:"power2.inOut",yoyo:true,repeat:1}},{P(la)});'); fx(la, "whoosh")
    cl = W("cloud", la + 1.5); show(js, "#" + I("d2"), cl - .2, P, 30)
    js.append(f'tl.to("#{I("f")}",{{x:430,y:210,scale:.6,duration:.45,ease:"power2.inOut",yoyo:true,repeat:1}},{P(cl)});'); fx(cl, "whoosh")
    pa = W("phone", cl + 1.2); pop(js, "#" + I("p"), pa - .2, P); fx(pa, "pop")
    return h, js

# ---------------------------------------------------------------- third-party extensions: only sources you trust and have the right to use
def k_extcaution(s, t, e, d, I, W, P, R, fx, t0):
    h = (f'<div class="xcard scard" id="{I("a")}" style="left:300px;top:260px;width:560px;height:400px"><div class="ci" style="background:{MREDS}">{ic("puzzle", 70, MRED, 5)}</div>'
         f'<b>Third-party extensions</b><em>made by the community</em></div>'
         f'<div class="xcard scard gold" id="{I("b")}" style="left:1060px;top:260px;width:560px;height:400px"><div class="ci" style="background:#DCFCE7">{ic("shield", 70, GREEN, 5)}</div>'
         f'<b>Only add sources</b><em>you trust &amp; have the right to use</em></div>')
    js = []; show(js, "#" + I("a"), t + .1, P)
    pop(js, "#" + I("a") + " em", W("community", t + 3.6), P, 10, 1)
    ta = W("trust", t + 5.5); show(js, "#" + I("b"), W("only", ta - .9) - .1, P); fx(ta, "pop")
    js.append(f'tl.fromTo("#{I("b")}",{{scale:1}},{{scale:1.04,duration:.25,yoyo:true,repeat:1}},{P(W("right", ta + 1))});')
    return h, js

K.NEW.update({"frame2": k_frame2, "apps": k_apps, "oneapp": k_oneapp, "platforms": k_platforms, "zeros2": k_zeros2, "home": k_home,
              "importfiles": k_importfiles, "cats": k_cats, "trackers": k_trackers, "sync": k_sync, "backup": k_backup, "extcaution": k_extcaution})
