# Local AI tutorial, Parts 2-4: generic, parameterised Creamy Gold kinds built on ai_kinds / proton_kinds.
#   cmd      animated terminal: typed commands, output lines, a progress bar line, pills under it
#   cards    1-5 cards (icon / logo / big text) with X, check or gold states on cue words, optional + / -> joins, pills
#   browser  browser window: URL typed on a cue, page title + button highlighted on a cue
#   dialog   Windows dialog: message, optional checkbox ticked on a cue, a button clicked on a cue
#   picker   Open WebUI-style dark chat screen: "Select a model" dropdown opens and picks a model
#   folder   Downloads window: the setup file gets a double-click
#   chat     dark chat screen: your bubble, typing dots, the answer streaming in (skeleton lines, no invented text)
#   taskbar  app window closes into the tray, the llama icon lights up by the clock
# Rules kept: first element by t+0.1, every reveal on its spoken cue word, text at y <= 920.
import kinds as K
import proton_kinds as PK
from proton_kinds import ic, pill, pop, E, INK, MUTED, RED, GREEN, CUR
from ai_kinds import mark, _in, _rx

PK.IC.update({
    "folder": '<path d="M6 16h20l6 7h26v29H6z"/>',
    "file": '<path d="M16 6h22l12 12v40H16z"/><path d="M38 6v12h12"/>',
    "gpu": '<rect x="6" y="18" width="52" height="28" rx="4"/><circle cx="24" cy="32" r="7"/><circle cx="42" cy="32" r="7"/><path d="M14 46v8M22 46v8M30 46v8"/>',
    "heart": '<path d="M32 54S8 40 8 24a12 12 0 0 1 24-4 12 12 0 0 1 24 4c0 16-24 30-24 30z"/>',
    "coin": '<circle cx="32" cy="32" r="22"/><path d="M38 23c-2-3-10-4-12 0-3 6 12 5 12 12-1 5-10 5-13 1M32 16v32"/>',
    "book": '<path d="M8 12h18a6 6 0 0 1 6 6v36a5 5 0 0 0-5-5H8zM56 12H38a6 6 0 0 0-6 6v36a5 5 0 0 1 5-5h19z"/>',
    "bulb": '<path d="M22 40c-6-5-9-10-9-17a19 19 0 0 1 38 0c0 7-3 12-9 17v6H22z"/><path d="M24 54h16"/>',
    "help": '<circle cx="32" cy="32" r="24"/><path d="M24 25a8 8 0 1 1 11 7c-2 1-3 3-3 5v2"/><circle cx="32" cy="46" r="1.5"/>',
    "globe": '<circle cx="32" cy="32" r="24"/><path d="M8 32h48M32 8c8 8 8 40 0 48M32 8c-8 8-8 40 0 48"/>',
    "power": '<path d="M32 8v22"/><path d="M20 16a20 20 0 1 0 24 0"/>',
    "warn": '<path d="M32 8l26 46H6z"/><path d="M32 26v14"/><circle cx="32" cy="47" r="1.5"/>',
    "enter": '<path d="M52 14v20H16"/><path d="M26 24L14 34l12 10"/>',
    "comment": '<path d="M8 12h48v32H28l-12 10V44H8z"/><path d="M18 24h28M18 32h18"/>',
    "box": '<rect x="10" y="10" width="44" height="44" rx="6"/>',
    "py": '<path d="M32 6c-14 0-13 6-13 6v8h14v3H14S6 22 6 34s7 12 7 12h5v-7s0-7 7-7h14s7 0 7-7V12s1-6-14-6z"/><path d="M32 58c14 0 13-6 13-6v-8H31v-3h19s8 1 8-11-7-12-7-12h-5v7s0 7-7 7H25s-7 0-7 7v12s-1 6 14 6z"/>',
    "repeat": '<path d="M12 28a20 20 0 0 1 36-8l4 6M52 36a20 20 0 0 1-36 8l-4-6"/><path d="M52 14v12H40M12 50V38h12"/>',
    "sub": '<rect x="6" y="14" width="52" height="36" rx="10"/><path d="M27 24l12 8-12 8z"/>',
})

K.KIT_CSS += r'''
.tm { position: absolute; border-radius: 22px; background: #0C0C0C; box-shadow: 0 40px 100px rgba(31,30,29,.24), 0 0 0 1px rgba(31,30,29,.08); overflow: hidden; }
.tm .tb { height: 58px; background: #202020; display: flex; align-items: center; padding: 0 22px; gap: 12px; }
.tm .tb .tab { height: 42px; margin-top: 16px; padding: 0 22px; border-radius: 10px 10px 0 0; background: #0C0C0C; display: flex; align-items: center; gap: 12px; font: 600 22px "JetBrains Mono", monospace; color: #CFCDC6; }
.tm .bd { padding: 26px 40px 34px; font: 600 34px/52px "JetBrains Mono", monospace; color: #E9E7E1; }
.tm .l { height: 52px; white-space: pre; }
.tm .tx { display: inline-block; overflow: hidden; vertical-align: top; white-space: pre; }
.tm .pr { color: #A3A199; } .tm .o { color: #A3A199; } .tm .w { color: #F2C200; } .tm .g { color: #4ADE80; } .tm .r { color: #F87171; }
.tm .cu { display: inline-block; width: 18px; height: 40px; background: #F2C200; vertical-align: -7px; margin-left: 4px; opacity: 0; }
.tm .pbar { display: inline-block; width: 460px; height: 26px; background: #2B2B2B; vertical-align: -3px; margin: 0 18px; border-radius: 5px; overflow: hidden; }
.tm .pbar i { display: block; height: 100%; width: 100%; background: #E9E7E1; transform-origin: 0 50%; transform: scaleX(0); }
.tm .st { position: absolute; left: 30px; right: 30px; height: 5px; border-radius: 3px; background: #DC2626; transform-origin: 0 50%; transform: scaleX(0); }
.cj { position: absolute; display: flex; align-items: center; justify-content: center; font: 900 90px/1 "Montserrat"; color: #B98500; }
.okb { position: absolute; right: -24px; top: -24px; width: 100px; height: 100px; border-radius: 50%; background: #16A34A; display: flex; align-items: center; justify-content: center; box-shadow: 0 12px 28px rgba(22,163,74,.38); opacity: 0; }
.ac .bg { font: 900 92px/1 "Montserrat"; color: #1F1E1D; letter-spacing: -.02em; height: 150px; display: flex; align-items: center; }
.ac .bg span { color: #E8B000; }
.bw { position: absolute; border-radius: 22px; background: #FFFFFF; box-shadow: 0 40px 100px rgba(31,30,29,.18), 0 0 0 1px rgba(31,30,29,.06); overflow: hidden; }
.bw .bt { height: 80px; background: #EFECE4; display: flex; align-items: center; padding: 0 26px; gap: 12px; }
.bw .bt > i { width: 16px; height: 16px; border-radius: 50%; background: #CFCBC0; display: block; }
.bw .ub { flex: 1; height: 50px; margin-left: 24px; border-radius: 25px; background: #FFFFFF; display: flex; align-items: center; padding: 0 26px; gap: 14px; font: 600 28px "JetBrains Mono", monospace; color: #1F1E1D; }
.bw .pg { position: absolute; left: 0; right: 0; top: 80px; bottom: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 26px; text-align: center; }
.bw .pg b { font: 900 66px/1.05 "Montserrat"; color: #1F1E1D; }
.bw .pg em { font: 600 28px "JetBrains Mono", monospace; font-style: normal; color: #73726C; }
.btn { display: inline-block; padding: 20px 46px; border-radius: 16px; background: #1F1E1D; color: #FFFFFF; font: 800 32px "Montserrat"; position: relative; }
.btn.lt { background: #FFFFFF; color: #1F1E1D; border: 3px solid #D9D5CA; }
.xcur2 { position: absolute; left: 0; top: 0; width: 56px; height: 56px; opacity: 0; z-index: 5; }
.dg { position: absolute; border-radius: 18px; background: #FFFFFF; box-shadow: 0 40px 100px rgba(31,30,29,.18), 0 0 0 1px rgba(31,30,29,.06); overflow: hidden; }
.dg .tt { height: 70px; background: #F4F2EC; display: flex; align-items: center; gap: 16px; padding: 0 28px; font: 700 26px "Montserrat"; color: #1F1E1D; }
.dg .mb { padding: 40px 48px 0; }
.dg .mb b { display: block; font: 800 40px/1.2 "Montserrat"; color: #1F1E1D; }
.dg .mb em { display: block; margin-top: 14px; font: 600 26px "JetBrains Mono", monospace; font-style: normal; color: #73726C; }
.dg .cb { margin: 34px 48px 0; display: inline-flex; align-items: center; gap: 20px; padding: 16px 22px; border-radius: 14px; font: 700 32px "Montserrat"; color: #1F1E1D; position: relative; }
.dg .cb .bx { width: 46px; height: 46px; border-radius: 9px; border: 4px solid #1F1E1D; display: flex; align-items: center; justify-content: center; }
.dg .cb .bx svg { opacity: 0; }
.dg .bs { position: absolute; right: 40px; bottom: 36px; display: flex; gap: 22px; }
.ow { position: absolute; border-radius: 22px; background: #171717; box-shadow: 0 40px 100px rgba(31,30,29,.24); overflow: hidden; }
.ow .sel { position: absolute; left: 40px; top: 34px; display: flex; align-items: center; gap: 14px; padding: 12px 22px; border-radius: 14px; font: 700 32px "Montserrat"; color: #F4F2EC; }
.ow .dd { position: absolute; left: 40px; top: 110px; width: 560px; border-radius: 18px; background: #262626; box-shadow: 0 24px 60px rgba(0,0,0,.5); padding: 14px; opacity: 0; }
.ow .dd .op { padding: 18px 22px; border-radius: 12px; font: 600 30px "JetBrains Mono", monospace; color: #E9E7E1; display: flex; align-items: center; gap: 14px; }
.ow .dd .sr { padding: 14px 22px; border-radius: 12px; background: #1B1B1B; font: 600 24px "JetBrains Mono", monospace; color: #8A887F; margin-bottom: 8px; }
.ow .ib { position: absolute; left: 120px; right: 120px; bottom: 40px; height: 86px; border-radius: 28px; background: #262626; display: flex; align-items: center; padding: 0 34px; font: 600 28px "Montserrat"; color: #8A887F; }
.ow .ub2 { position: absolute; right: 50px; max-width: 640px; padding: 18px 28px; border-radius: 22px; background: #2F2F2F; font: 600 30px/1.3 "Montserrat"; color: #F4F2EC; opacity: 0; }
.ow .ai { position: absolute; left: 60px; display: flex; gap: 22px; align-items: flex-start; opacity: 0; }
.ow .ai .av { width: 60px; height: 60px; border-radius: 50%; background: #F4F2EC; display: flex; align-items: center; justify-content: center; flex: none; }
.ow .ai .ls { display: flex; flex-direction: column; gap: 16px; padding-top: 8px; }
.ow .ai .ls u { display: block; height: 18px; border-radius: 9px; background: #3A3A3A; transform-origin: 0 50%; transform: scaleX(0); }
.ow .dots { display: flex; gap: 10px; padding-top: 22px; } .ow .dots i { width: 14px; height: 14px; border-radius: 50%; background: #8A887F; display: block; }
.fw { position: absolute; border-radius: 22px; background: #FFFFFF; box-shadow: 0 40px 100px rgba(31,30,29,.16), 0 0 0 1px rgba(31,30,29,.06); overflow: hidden; }
.fw .tt { height: 74px; background: #F4F2EC; display: flex; align-items: center; gap: 16px; padding: 0 28px; font: 800 30px "Montserrat"; color: #1F1E1D; }
.fw .gr { position: absolute; left: 60px; right: 60px; top: 130px; display: flex; gap: 46px; }
.fw .fi { width: 200px; display: flex; flex-direction: column; align-items: center; gap: 16px; padding: 22px 10px; border-radius: 18px; position: relative; }
.fw .fi b { font: 700 24px/1.2 "Montserrat"; color: #1F1E1D; text-align: center; }
.fw .fi .gh { width: 110px; height: 120px; border-radius: 14px; background: #EFECE4; }
.fw .fi u { display: block; width: 130px; height: 14px; border-radius: 7px; background: #EFECE4; }
.tkb { position: absolute; left: 260px; width: 1400px; height: 92px; border-radius: 22px; background: #1C1C1E; box-shadow: 0 30px 80px rgba(31,30,29,.22); display: flex; align-items: center; padding: 0 30px; gap: 22px; }
.tkb .sq { width: 46px; height: 46px; border-radius: 10px; background: #3A3A3C; }
.tkb .tr { margin-left: auto; display: flex; align-items: center; gap: 22px; color: #E9E7E1; font: 700 22px/1.1 "Montserrat"; text-align: center; }
.tkb .ll { width: 62px; height: 62px; border-radius: 14px; background: #F4F2EC; display: flex; align-items: center; justify-content: center; position: relative; }
.mw { position: absolute; border-radius: 22px; background: #FFFFFF; box-shadow: 0 40px 100px rgba(31,30,29,.16), 0 0 0 1px rgba(31,30,29,.06); overflow: hidden; transform-origin: 92% 100%; }
.mw .tt { height: 74px; display: flex; align-items: center; gap: 16px; padding: 0 0 0 28px; font: 800 30px "Montserrat"; color: #1F1E1D; background: #F4F2EC; }
.mw .xb { margin-left: auto; width: 84px; height: 74px; display: flex; align-items: center; justify-content: center; }
.mw .rw { margin: 26px 40px 0; height: 60px; border-radius: 14px; background: #F4F2EC; }
'''

def _col(cls): return GREEN if cls == "gn" else (RED if cls == "rd" else INK)

def _pills(I, pills, top, js, W, P, fx, start, pref="p"):
    """pills: [(text, cue, cls, icon)] centred row at y=top, each popping on its cue word (in order)."""
    if not pills: return "", start
    h = f'<div class="xrow" style="top:{top}px">' + "".join(pill(I(f"{pref}{k}"), tx, cls, icn, _col(cls)) for k, (tx, cue, cls, icn) in enumerate(pills)) + '</div>'
    last = start
    for k, (tx, cue, cls, icn) in enumerate(pills):
        at = max(W(cue, last + .8) if cue else last + .8, last + .25); last = at
        pop(js, "#" + I(f"{pref}{k}"), at - .05, P); fx(at, "pop")
    return h, last

def _type(js, sel, n, at, P, cps=.045, cap=1.3):
    dur = min(cap, max(.25, n * cps))
    js.append(f'gsap.set("{sel}",{{width:"0ch"}});tl.to("{sel}",{{width:"{n}ch",duration:{dur:.2f},ease:"steps({n})"}},{P(at)});')
    return at + dur

def _click(js, I, cid, x, y, at, P, fx, x0=None, y0=None):
    """cursor flies in to (x, y) (page px) and clicks at `at`."""
    x0 = x + 260 if x0 is None else x0; y0 = y + 200 if y0 is None else y0
    js.append(f'tl.fromTo("#{I(cid)}",{{opacity:0,x:{x0},y:{y0}}},{{opacity:1,x:{x},y:{y},duration:.45,ease:"power2.inOut"}},{P(at - .5)});'
              f'tl.to("#{I(cid)}",{{scale:.8,duration:.08,yoyo:true,repeat:1}},{P(at)});'); fx(at, "click_toggle")
    return f'<div class="xcur2" id="{I(cid)}">{CUR}</div>'

# ---------------------------------------------------------------- terminal
def k_cmd(s, t, e, d, I, W, P, R, fx, t0):
    lines = s["lines"]; w = s.get("tw", 1240); L = (1920 - w) // 2; top = s.get("top", 190)
    h = (f'<div class="tm" id="{I("w")}" style="left:{L}px;top:{top}px;width:{w}px"><div class="tb"><div class="tab">'
         f'{ic("term", 26, "#CFCDC6", 6)}{E(s.get("title", "Command Prompt"))}</div></div><div class="bd">')
    js = []; _in(js, "#" + I("w"), t + .05, P, 40)
    last, prev_cu = t + .25, None
    for k, ln in enumerate(lines):
        txt, cue, cls = (list(ln) + [None, ""])[:3]
        at = max(W(cue, last + .5) if cue else last + .35, last + .12, t + .2)
        if cls == "cmd0":   # prompt line that is already there (typed earlier / empty prompt)
            h += f'<div class="l" id="{I(f"l{k}")}"><span class="pr">C:\\Users\\you&gt;</span>{E(txt)}<span class="cu" id="{I(f"c{k}")}"></span></div>'
            js.append(f'gsap.set("#{I(f"l{k}")}",{{opacity:0}});tl.set("#{I(f"l{k}")}",{{opacity:1}},{P(at)});tl.set("#{I(f"c{k}")}",{{opacity:1}},{P(at)});')
            if prev_cu: js.append(f'tl.set("#{prev_cu}",{{opacity:0}},{P(at)});')
            prev_cu = I(f"c{k}"); last = at
        elif cls in ("cmd", "chat"):
            pre ="C:\\Users\\you&gt;" if cls == "cmd" else "&gt;&gt;&gt; "
            h += f'<div class="l" id="{I(f"l{k}")}"><span class="pr">{pre}</span><span class="tx" id="{I(f"x{k}")}">{E(txt)}</span><span class="cu" id="{I(f"c{k}")}"></span></div>'
            js.append(f'gsap.set("#{I(f"l{k}")}",{{opacity:0}});tl.set("#{I(f"l{k}")}",{{opacity:1}},{P(at - .3)});tl.set("#{I(f"c{k}")}",{{opacity:1}},{P(at - .3)});')
            if prev_cu: js.append(f'tl.set("#{prev_cu}",{{opacity:0}},{P(at - .3)});')
            end = _type(js, "#" + I(f"x{k}"), len(txt), at, P); prev_cu = I(f"c{k}"); fx(at, "type"); last = end
        elif cls == "bar":
            b0 = at; b1 = max(W(s.get("barend"), b0 + 2.5) if s.get("barend") else b0 + 2.5, b0 + .8)
            lab, tail = (txt.split("|") + [""])[:2]
            h += f'<div class="l o" id="{I(f"l{k}")}">{E(lab)}<span class="pbar"><i id="{I(f"b{k}")}"></i></span>{E(tail)}</div>'
            js.append(f'gsap.set("#{I(f"l{k}")}",{{opacity:0}});tl.set("#{I(f"l{k}")}",{{opacity:1}},{P(b0)});'
                      f'tl.to("#{I(f"b{k}")}",{{scaleX:1,duration:{b1 - b0:.2f},ease:"power1.inOut"}},{P(b0)});')
            if prev_cu: js.append(f'tl.set("#{prev_cu}",{{opacity:0}},{P(b0)});'); prev_cu = None
            last = b0 + .2
        else:
            c = {"warn": "w", "ok": "g", "err": "r", "out": "o", "": "o"}.get(cls, "o")
            strike = s.get("strike") and cls == "warn"
            h += (f'<div class="l {c}" id="{I(f"l{k}")}" style="position:relative">{E(txt)}'
                  + (f'<i class="st" id="{I(f"s{k}")}" style="top:24px;left:-6px;right:auto;width:{len(txt) + 1}ch"></i>' if strike else "") + '</div>')
            js.append(f'gsap.set("#{I(f"l{k}")}",{{opacity:0}});tl.fromTo("#{I(f"l{k}")}",{{opacity:0,x:-10}},{{opacity:1,x:0,duration:.18}},{P(at)});')
            if prev_cu: js.append(f'tl.set("#{prev_cu}",{{opacity:0}},{P(at)});'); prev_cu = None
            last = at
    h += '</div></div>'
    if prev_cu: js.append(f'tl.fromTo("#{prev_cu}",{{opacity:1}},{{opacity:0,duration:.3,repeat:{max(int((e - last) / .6), 1)},yoyo:true,ease:"steps(1)"}},{P(last + .1)});')
    if s.get("strike"):
        sa = W(s.get("scue"), last + .6)
        for k, ln in enumerate(lines):
            if (list(ln) + [None, ""])[2] == "warn":
                js.append(f'tl.to("#{I(f"s{k}")}",{{scaleX:1,duration:.3,ease:"power2.out"}},{P(sa)});tl.to("#{I(f"l{k}")}",{{opacity:.45,duration:.25}},{P(sa + .2)});')
        fx(sa, "pop")
    ptop = top + 58 + 60 + len(lines) * 52 + 56
    hp, _ = _pills(I, s.get("pills"), ptop, js, W, P, fx, last - .6)
    return h + hp, js

# ---------------------------------------------------------------- cards
def k_cards(s, t, e, d, I, W, P, R, fx, t0):
    items = s["items"]; n = len(items); join = s.get("join", "")
    gap = s.get("gap", (140 if join else (50 if n <= 3 else 30)))
    cw = s.get("cw", min(460, int((1600 - (n - 1) * gap) / n))); ch = s.get("ch", 420 if cw >= 380 else 360)
    x0 = (1920 - (n * cw + (n - 1) * gap)) // 2
    head = s.get("head"); top = s.get("top", 270 if head else 230)
    tf = 46 if cw >= 400 else (36 if cw >= 300 else 30); lw = 150 if cw >= 300 else 120
    h, js = "", []
    if head:
        h += f'<div class="xcap" id="{I("hd")}" style="top:150px">{E(head)}</div>'
        ha = W(s.get("hcue"), t + .05) if s.get("hcue") else t + .05; pop(js, "#" + I("hd"), ha, P, 20, .9)
    last = t - .2
    for q, it in enumerate(items):
        cid = f"c{q}"; x = x0 + q * (cw + gap)
        if it.get("big"):
            b = it["big"]; vis = f'<div class="bg">{b}</div>'
        else:
            k = it.get("k", "box"); vis = f'<div class="lw" style="width:{lw}px;height:{lw}px">{mark(k, int(lw * .7))}</div>'
        sub = f'<em>{E(it["s"])}</em>' if it.get("s") else ""
        h += (f'<div class="xcard ac" id="{I(cid)}" style="left:{x}px;top:{top}px;width:{cw}px;height:{ch}px;justify-content:center">{vis}'
              f'<b style="font-size:{tf}px">{E(it["t"])}</b>{sub}<div class="rx" id="{I(cid + "x")}">{ic("x", 60, "#FFFFFF", 9)}</div>'
              f'<div class="okb" id="{I(cid + "k")}">{ic("check", 56, "#FFFFFF", 9)}</div></div>')
        at = max(W(it.get("cue"), last + .6) if it.get("cue") else last + .45, last + .2, t + .05); last = at
        _in(js, "#" + I(cid), at - .12, P, 40, .4); fx(at, "whoosh" if q == 0 else "pop")
        if it.get("st") == "dim": js.append(f'tl.to("#{I(cid)} > *:not(.rx):not(.okb)",{{opacity:.4,duration:.01}},{P(at - .12)});')
        if join and q:
            jx = x - gap; glyph = {"plus": "+", "vs": "VS"}.get(join)
            inner = glyph if glyph else ic("arrowright", 80, "#B98500", 7)
            h += f'<div class="cj" id="{I(f"j{q}")}" style="left:{jx}px;top:{top}px;width:{gap}px;height:{ch}px">{inner}</div>'
            pop(js, "#" + I(f"j{q}"), at - .2, P, 0, .5)
        st = it.get("st")
        if st in ("x", "ok", "gd"):
            sa = max(W(it.get("xcue"), at + .6) if it.get("xcue") else at + .6, at + .25)
            if st == "x": _rx(js, I, cid, sa, P, fx)
            elif st == "ok":
                js.append(f'tl.fromTo("#{I(cid + "k")}",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.32,ease:"back.out(2.4)"}},{P(sa)});'
                          f'tl.to("#{I(cid)}",{{boxShadow:"0 0 0 5px rgba(22,163,74,.45), 0 30px 70px rgba(31,30,29,.13)",duration:.2}},{P(sa)});'); fx(sa, "pop")
            else:
                js.append(f'tl.to("#{I(cid)}",{{boxShadow:"0 0 0 6px rgba(242,194,0,.6), 0 30px 70px rgba(31,30,29,.13)",scale:1.04,duration:.3,ease:"back.out(2)"}},{P(sa)});'); fx(sa, "ding_sparkle")
            if st != "x": last = max(last, sa - .3)
    hp, _ = _pills(I, s.get("pills"), top + ch + 64, js, W, P, fx, last)
    return h + hp, js

# ---------------------------------------------------------------- browser
def k_browser(s, t, e, d, I, W, P, R, fx, t0):
    L, T, w, hh = 360, 170, 1200, 560
    url = s["url"]
    h = (f'<div class="bw" id="{I("w")}" style="left:{L}px;top:{T}px;width:{w}px;height:{hh}px"><div class="bt"><i></i><i></i><i></i>'
         f'<div class="ub">{ic("globe", 28, MUTED, 5)}<span class="tx" id="{I("u")}" style="display:inline-block;overflow:hidden;white-space:pre">{E(url)}</span></div></div>'
         f'<div class="pg" id="{I("pg")}">' + (mark(s["logo"], 130) if s.get("logo") else "") + f'<b>{E(s.get("ptitle", ""))}</b>'
         + (f'<em>{E(s["psub"])}</em>' if s.get("psub") else "") + (f'<div class="btn" id="{I("bn")}">{E(s["btn"])}</div>' if s.get("btn") else "") + '</div></div>')
    js = []; _in(js, "#" + I("w"), t + .05, P, 40)
    ua = max(W(s.get("ucue"), t + .4) if s.get("ucue") else t + .4, t + .3)
    end = _type(js, "#" + I("u"), len(url), ua, P, .05, 1.1); fx(ua, "type")
    js.append(f'gsap.set("#{I("pg")}",{{opacity:0}});tl.fromTo("#{I("pg")}",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.4,ease:"expo.out"}},{P(end + .2)});')
    last = end + .2
    if s.get("btn"):
        ba = max(W(s.get("bcue"), last + 1) if s.get("bcue") else last + 1, last + .5)
        h += _click(js, I, "cu", 960, T + hh - 150, ba, P, fx)
        js.append(f'tl.to("#{I("bn")}",{{boxShadow:"0 0 0 8px rgba(242,194,0,.6)",duration:.25}},{P(ba)});'); last = ba
    hp, _ = _pills(I, s.get("pills"), T + hh + 60, js, W, P, fx, last)
    return h + hp, js

# ---------------------------------------------------------------- Windows dialog
def k_dialog(s, t, e, d, I, W, P, R, fx, t0):
    w, hh = s.get("dw", 1000), s.get("dh", 470); L = (1920 - w) // 2; T = s.get("top", 190)
    h = (f'<div class="dg" id="{I("w")}" style="left:{L}px;top:{T}px;width:{w}px;height:{hh}px"><div class="tt">'
         f'{mark(s.get("icon", "shield"), 34)}{E(s.get("title", ""))}</div><div class="mb"><b>{E(s.get("msg", ""))}</b>'
         + (f'<em>{E(s["sub"])}</em>' if s.get("sub") else "") + '</div>')
    if s.get("check"):
        h += f'<div class="cb" id="{I("cb")}"><div class="bx" id="{I("bx")}"><svg id="{I("tk")}" viewBox="0 0 64 64" width="38" height="38" fill="none" stroke="#FFFFFF" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 34l12 12 28-28"/></svg></div>{E(s["check"])}</div>'
    btns = s.get("btns", []); hl = s.get("hl", 0)
    h += '<div class="bs">' + "".join(f'<div class="btn{"" if k == hl else " lt"}" id="{I(f"b{k}")}">{E(b)}</div>' for k, b in enumerate(btns)) + '</div></div>'
    js = []; _in(js, "#" + I("w"), t + .05, P, 40); last = t + .3
    if s.get("check"):
        ca = max(W(s.get("ccue"), last + 1) if s.get("ccue") else last + 1, last + .4)
        h += _click(js, I, "c1", L + 72, T + 70 + 40 + 110 + 50, ca, P, fx)
        js.append(f'tl.to("#{I("bx")}",{{background:"#1F1E1D",duration:.12}},{P(ca)});tl.to("#{I("tk")}",{{opacity:1,duration:.12}},{P(ca)});'
                  f'tl.to("#{I("cb")}",{{boxShadow:"0 0 0 5px rgba(242,194,0,.6)",background:"#FBF0CC",duration:.25}},{P(ca + .1)});'); last = ca
    if btns:
        ha = max(W(s.get("hcue"), last + 1) if s.get("hcue") else last + 1, last + .4)
        bx = L + w - 40 - 110 - (len(btns) - 1 - hl) * 200
        h += _click(js, I, "c2", bx, T + hh - 80, ha, P, fx)
        js.append(f'tl.to("#{I(f"b{hl}")}",{{boxShadow:"0 0 0 8px rgba(242,194,0,.6)",scale:.96,duration:.12,yoyo:true,repeat:1}},{P(ha)});'); last = ha
    hp, _ = _pills(I, s.get("pills"), T + hh + 60, js, W, P, fx, last)
    return h + hp, js

# ---------------------------------------------------------------- Open WebUI-style model picker
def k_picker(s, t, e, d, I, W, P, R, fx, t0):
    L, T, w, hh = 360, 170, 1200, 600
    pick = s.get("pick", "qwen2.5:7b")
    h = (f'<div class="ow" id="{I("w")}" style="left:{L}px;top:{T}px;width:{w}px;height:{hh}px">'
         f'<div class="sel" id="{I("sl")}"><span id="{I("s0")}">Select a model</span><span id="{I("s1")}" style="display:none">{E(pick)}</span>{ic("arrowdown", 26, "#F4F2EC", 7)}</div>'
         f'<div class="dd" id="{I("dd")}"><div class="sr">Search a model</div><div class="op" id="{I("op")}">{mark("ollama", 34).replace("display:block", "display:block;filter:invert(1)")}{E(pick)}</div></div>'
         f'<div class="ib">Send a message</div></div>')
    js = []; _in(js, "#" + I("w"), t + .05, P, 40)
    oa = max(W(s.get("ocue"), t + 1) if s.get("ocue") else t + 1, t + .5)
    h += _click(js, I, "cu", L + 200, T + 70, oa, P, fx)
    js.append(f'tl.to("#{I("sl")}",{{background:"#2A2A2A",duration:.15}},{P(oa)});tl.fromTo("#{I("dd")}",{{opacity:0,y:-14}},{{opacity:1,y:0,duration:.25}},{P(oa + .1)});')
    pa = max(W(s.get("pcue"), oa + 1.4) if s.get("pcue") else oa + 1.4, oa + .6)
    js.append(f'tl.to("#{I("cu")}",{{x:{L + 300},y:{T + 210},duration:.35,ease:"power2.inOut"}},{P(pa - .4)});tl.to("#{I("cu")}",{{scale:.8,duration:.08,yoyo:true,repeat:1}},{P(pa)});'
              f'tl.to("#{I("op")}",{{background:"#3A3A3A",boxShadow:"0 0 0 4px rgba(242,194,0,.7)",duration:.15}},{P(pa)});'
              f'tl.to("#{I("dd")}",{{opacity:0,duration:.2}},{P(pa + .45)});tl.set("#{I("s0")}",{{display:"none"}},{P(pa + .45)});tl.set("#{I("s1")}",{{display:"inline"}},{P(pa + .45)});'
              f'tl.to("#{I("sl")}",{{boxShadow:"0 0 0 4px rgba(242,194,0,.7)",duration:.2}},{P(pa + .5)});'); fx(pa, "click_toggle")
    hp, _ = _pills(I, s.get("pills"), T + hh + 56, js, W, P, fx, pa + .3)
    return h + hp, js

# ---------------------------------------------------------------- Downloads folder: double-click the setup file
def k_folder(s, t, e, d, I, W, P, R, fx, t0):
    L, T, w, hh = 360, 180, 1200, 500
    h = (f'<div class="fw" id="{I("w")}" style="left:{L}px;top:{T}px;width:{w}px;height:{hh}px"><div class="tt">{ic("folder", 36, "#B98500", 5)}Downloads</div><div class="gr">'
         f'<div class="fi" id="{I("f")}">{mark("ollama", 120)}<b>{E(s.get("file", "OllamaSetup.exe"))}</b></div>'
         + "".join('<div class="fi"><div class="gh"></div><u></u></div>' for _ in range(3)) + '</div></div>')
    js = []; _in(js, "#" + I("w"), t + .05, P, 40)
    fa = max(W(s.get("fcue"), t + .8) if s.get("fcue") else t + .8, t + .4)
    js.append(f'tl.fromTo("#{I("f")}",{{scale:.85,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"back.out(2)"}},{P(fa - .2)});')
    ca = max(W(s.get("ccue"), fa + 1) if s.get("ccue") else fa + 1, fa + .4)
    h += _click(js, I, "cu", L + 60 + 120, T + 130 + 110, ca, P, fx)
    js.append(f'tl.to("#{I("cu")}",{{scale:.8,duration:.07,yoyo:true,repeat:1}},{P(ca + .2)});'
              f'tl.to("#{I("f")}",{{background:"#FBF0CC",boxShadow:"0 0 0 5px rgba(242,194,0,.6)",duration:.15}},{P(ca)});'
              f'tl.fromTo("#{I("f")}",{{scale:1}},{{scale:1.08,duration:.15,yoyo:true,repeat:1}},{P(ca + .2)});')
    hp, _ = _pills(I, s.get("pills"), T + hh + 60, js, W, P, fx, ca)
    return h + hp, js

# ---------------------------------------------------------------- chat: your bubble -> typing dots -> answer streams in
def k_chat(s, t, e, d, I, W, P, R, fx, t0):
    L, T, w, hh = 360, 170, 1200, 600
    widths = [92, 84, 96, 70, 88, 60]
    h = (f'<div class="ow" id="{I("w")}" style="left:{L}px;top:{T}px;width:{w}px;height:{hh}px">'
         + (f'<div class="sel" style="font-size:28px;color:#BDBAB1">{E(s["model"])}</div>' if s.get("model") else "")
         + f'<div class="ub2" id="{I("q")}" style="top:110px">{E(s.get("q", ""))}</div>'
         f'<div class="ai" id="{I("a")}" style="top:230px;width:960px"><div class="av">{mark("owui", 40)}</div>'
         f'<div style="flex:1"><div class="dots" id="{I("dt")}"><i></i><i></i><i></i></div><div class="ls" id="{I("ls")}">'
         + "".join(f'<u style="width:{x}%"></u>' for x in widths) + '</div></div></div>'
         f'<div class="ib">Send a message</div></div>')
    js = []; _in(js, "#" + I("w"), t + .05, P, 40)
    qa = max(W(s.get("qcue"), t + .3) if s.get("qcue") else t + .3, t + .2)
    js.append(f'tl.fromTo("#{I("q")}",{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3,ease:"back.out(1.7)"}},{P(qa)});'); fx(qa, "pop")
    aa = max(W(s.get("acue"), qa + .8) if s.get("acue") else qa + .8, qa + .4)
    js.append(f'tl.to("#{I("a")}",{{opacity:1,duration:.2}},{P(aa - .5)});tl.fromTo("#{I("dt")} i",{{y:0}},{{y:-8,duration:.22,yoyo:true,repeat:3,stagger:.08}},{P(aa - .5)});'
              f'tl.set("#{I("dt")}",{{display:"none"}},{P(aa)});tl.to("#{I("ls")} u",{{scaleX:1,duration:.35,stagger:.16,ease:"power1.out"}},{P(aa)});'); fx(aa, "whoosh")
    hp, _ = _pills(I, s.get("pills"), T + hh + 56, js, W, P, fx, aa + .4)
    return h + hp, js

# ---------------------------------------------------------------- app window closes into the tray, llama icon lights up
def k_taskbar(s, t, e, d, I, W, P, R, fx, t0):
    L, T, w, hh = 560, 140, 800, 420; TY = 640
    h = (f'<div class="mw" id="{I("w")}" style="left:{L}px;top:{T}px;width:{w}px;height:{hh}px"><div class="tt">{mark("ollama", 40)}Ollama<div class="xb" id="{I("xb")}">{ic("x", 34, INK, 6)}</div></div>'
         + "".join('<div class="rw"></div>' for _ in range(4)) + '</div>')
    h += (f'<div class="tkb" id="{I("tb")}" style="top:{TY}px"><div class="sq"></div><div class="sq"></div><div class="sq"></div><div class="sq"></div>'
          f'<div class="tr">{ic("arrowup", 30, "#E9E7E1", 6)}<div class="ll" id="{I("ll")}">{mark("ollama", 46)}</div>{ic("wifi", 34, "#E9E7E1", 5)}<span>ENG<br>US</span></div></div>')
    js = []; _in(js, "#" + I("w"), t + .05, P, 40); _in(js, "#" + I("tb"), t + .15, P, 30)
    ca = max(W(s.get("ccue", "close"), t + .6), t + .4)
    h += _click(js, I, "cu", L + w - 60, T + 30, ca, P, fx)
    js.append(f'tl.to("#{I("xb")}",{{background:"#DC2626",duration:.1}},{P(ca)});'
              f'tl.to("#{I("w")}",{{scale:.06,opacity:0,x:{1520 - (L + w * .92):.0f},y:{TY + 46 - (T + hh)},duration:.55,ease:"power2.in"}},{P(ca + .15)});'
              f'tl.to("#{I("cu")}",{{opacity:0,duration:.2}},{P(ca + .3)});'); fx(ca + .2, "whoosh")
    la = max(W(s.get("lcue", "llama"), ca + 1.5), ca + .8)
    js.append(f'tl.to("#{I("ll")}",{{boxShadow:"0 0 0 8px rgba(242,194,0,.7)",scale:1.25,duration:.35,ease:"back.out(2)"}},{P(la)});'); fx(la, "ding_sparkle")
    hp, _ = _pills(I, s.get("pills"), TY + 150, js, W, P, fx, ca + .3)
    return h + hp, js

K.NEW.update({"cmd": k_cmd, "cards": k_cards, "browser": k_browser, "dialog": k_dialog, "picker": k_picker,
              "folder": k_folder, "owchat": k_chat, "taskbar": k_taskbar})
