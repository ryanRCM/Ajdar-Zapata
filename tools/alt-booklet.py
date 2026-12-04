"""The black booklet: A5, 8 pages, in the look of Ryan's cover, built from the one list (tools/make-menu.py).
Ryan, 4 Dec 2026: 15:59 "put that on a5 leaflet the stamp adverts the phone number next page is menu with this design";
17:17 "Make sure it has the ingredients ... the stamp thing a bit bigger and a bit more personalized, and contrasts ...
ingredients both in Persian and English ... the pictures of the items a bit bigger ... really get attached to the eyes
of our customers"; then, asked how (all that can't fit on one A5 side), he chose "A5 booklet, 8 pages".
  1      his cover (menu/Ajdar_Zapata_Menu_Cover.pdf) as he made it, placed as on his PDF; in the free corners either side
         of the corn the shop's loyalty card word for word (the orange leaflet's OFFER): a round orange stamp with the
         shop's name on its ring, and an orange label with how to earn stamps; 020 8259 4026 added to his address line
  2-7    the whole menu: numbers, names, Persian, prices, ingredients in English and Persian, sauces, drinks, then the
         food allergy notice (exactly the shop's FSA sign, as on the A4 and the TVs), in the cover's own frame, each
         food section under big photos (the ones the TV board uses for it)
  8      the loyalty card in full (five stamps to a free shawarma, the card's words), the logo, address and phone
    python3 tools/alt-booklet.py && node tools/alt-pdf.cjs booklet
      -> menu/Ajdar_Zapata_Booklet_A5_Black.pdf (pages in order, for a print shop or the screen)
         menu/Ajdar_Zapata_Booklet_A5_Black_print_A4.pdf (2 A4 sheets, both sides, flip on the short edge, fold, nest)
Writes menu/alt/booklet.html. The menu's text size is one number, --k, that tools/alt-pdf.cjs sets as large as the six
menu pages allow (the same on all six). tools/menu-check.py checks it word for word.
"""
import ast, html, os, runpy, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alt_look as L
g = runpy.run_path('tools/make-menu.py')
PAGES, SAUCES, DRINKS = g['PAGES'], g['SAUCES'], g['DRINKS']
# the orange leaflet's offer words (the shop's loyalty card), read without running it
lf = {}
for n in ast.parse(open('tools/leaflet.py').read()).body:
    if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) and n.targets[0].id == 'OFFER':
        lf['OFFER'] = ast.literal_eval(n.value)
OFFER = lf['OFFER']
e = html.escape
secs = {t: (fa, items) for _, _, ss in PAGES for t, fa, items in ss if isinstance(items, list)}
names = {t: fa for _, _, ss in PAGES for t, fa, _ in ss}
PHONE, ADDRESS = '020 8259 4026', '864 High Road, London N12 9RH'
ALLERGY_EN = ('Food Allergy or Intolerance?', 'If you have a food allergy, intolerance, or coeliac disease – please speak to the staff about the ingredients in your food and drink before you order. Thank you.')
ALLERGY_FA = ('حساسیت یا عدم تحمل غذایی؟', 'اگر حساسیت یا عدم تحمل غذایی یا بیماری سلیاک دارید، لطفاً پیش از سفارش دربارهٔ مواد غذا و نوشیدنی با کارکنان ما صحبت کنید. سپاسگزاریم.')
OUT = 'menu/alt/booklet.html'
L.picture(); L.frame('menu/alt/frame-leaflet.png', address_rule=False); L.frame('menu/alt/frame-rule.png', address_rule=True)
X, Y, PW, PH, S = L.place(148)
at = lambda x0, y0, x1, y1: f'left:{X + x0 * S:.2f}px;top:{Y + y0 * S:.2f}px;width:{(x1 - x0) * S:.2f}px;height:{(y1 - y0) * S:.2f}px'
rel = lambda p: os.path.relpath(p, 'menu/alt')
M2 = lambda name: rel(f'site/monitor-2/photo-{name}.webp')
cv = lambda src: f'<img class="cv" src="{src}" style="left:{X}px;top:{Y}px;width:{PW}px;height:{PH}px" alt="">'
addr = lambda box: f'<div class="addr" style="{at(*box)}">{e(ADDRESS.upper())}<span>·</span><em>{PHONE}</em></div>'
title1, title2 = OFFER['title'].split(' · ')                        # LOYALTY CARD · DAILY REWARDS
earn = OFFER['lines'][0].split(' · ')                                # £10 = 1 STAMP · £20+ = 2 STAMPS · ONE ORDER PER DAY
big1, big2 = OFFER['big'].split(' · ')                               # 5 STAMPS · 1 FREE SHAWARMA
free, food = big2.rsplit(' ', 1)                                     # 1 FREE · SHAWARMA

# ── 1. the cover: in it (picture px, measured 4 Dec 2026) the free corners by the corn and the address line
SEAL = (716, 1058, 980, 1322)                                        # right of the corn, under the burger
seal = (f'<div class="seal" style="{at(*SEAL)}"><svg viewBox="0 0 140 140" aria-hidden="true"><defs>'
        '<radialGradient id="sg" cx="40%" cy="35%" r="80%"><stop offset="0" stop-color="#FFE08A"/><stop offset=".5" stop-color="#FFA024"/><stop offset="1" stop-color="#F27A00"/></radialGradient>'
        '<path id="ring" d="M70,70 m-53,0 a53,53 0 1,1 106,0 a53,53 0 1,1 -106,0"/></defs>'
        '<circle cx="70" cy="70" r="68" fill="url(#sg)" stroke="#120700" stroke-width="1.6"/>'
        '<circle cx="70" cy="70" r="63.5" fill="none" stroke="#120700" stroke-width="2.2"/>'
        '<circle cx="70" cy="70" r="44" fill="none" stroke="#120700" stroke-width="1.4" stroke-dasharray="3.2 2.6"/>'
        f'<text class="rt"><textPath href="#ring" startOffset="0" textLength="327" lengthAdjust="spacing">AJDAR ZAPATA ✦ {e(title1)} ✦ {e(title2)} ✦ </textPath></text></svg>'
        f'<div class="sc"><b>{e(big1)}</b><i></i><span>{e(free)}</span><b class="big">{e(food)}</b></div></div>')
LEFT = (68, 1102, 262, 1318)
label = (f'<div class="lab" style="{at(*LEFT)}">{L.plate(round((LEFT[2] - LEFT[0]) * S), round((LEFT[3] - LEFT[1]) * S), r=11, edge=2.2, fill="url(#lg)", stroke="#120700")}'
         '<div class="li">' + ''.join(f'<span><big>{e(a)}</big>{e(" = " + b)}</span>' for a, b in (x.split(' = ') for x in earn[:2]))
         + f'<i></i><em>{e(earn[2])}</em></div></div>')
front = f'<section class="page front">{cv(rel(L.PICTURE))}{seal}{label}{addr((100, 1337, 955, 1395))}</section>'

# ── 2-7. the menu
HERO = {   # the TV board's photos (site/monitor-1/deco.js) and the starters' fries (tools/leaflet.py), arranged big
    'STARTERS & SIDES': [(rel('menu/leaflet/pics/fries.jpg'), 'fr', 'left:50%;top:5%;height:90%;transform:translateX(-50%) rotate(-3deg)')],
    'SANDWICHES': [(M2('chicken-salami-baguette'), '', 'left:1%;top:4%;width:48%;transform:rotate(-8deg)'),
                   (M2('beef-salami-baguette'), '', 'right:1%;top:4%;width:48%;transform:rotate(8deg)'),
                   (M2('mixed-salami-baguette'), '', 'left:23%;bottom:-2%;width:54%;transform:rotate(-2deg)')],
    'BURGERS': [(M2('beef-patty-sub'), '', 'left:1%;top:3%;width:64%;transform:rotate(-6deg)'),
                (M2('chicken-fillet-sub'), '', 'right:1%;bottom:1%;width:64%;transform:rotate(5deg)')],
    'DONER BAGUETTES': [(M2('doner-meat'), 'fr', 'left:50%;top:5%;height:90%;transform:translateX(-50%) rotate(3deg)')],
    'DONER PLATTERS': [(M2('doner-platter'), '', 'left:50%;top:0;height:100%;transform:translateX(-50%)')],
    'SHAWARMA': [(M2('shawarma-wraps'), '', 'left:50%;top:0;height:100%;transform:translateX(-50%) rotate(-4deg)')],
    'HOT DOGS': [(M2('salami-sub'), '', 'left:50%;top:6%;height:88%;transform:translateX(-50%) rotate(-3deg)')],
    'SAUCE SELECTION': [(M2('sauce-garlic-dill'), '', 'left:30%;top:4%;height:92%'), (M2('sauce-spicy-chilli'), '', 'left:52%;top:4%;height:92%')],
}
PLAN = [['STARTERS & SIDES'], ['SANDWICHES'], ['BURGERS'], ['DONER BAGUETTES', 'DONER PLATTERS'], ['SHAWARMA', 'HOT DOGS'], ['SAUCE SELECTION', 'DRINKS', 'ALLERGY']]
# one picture area at the top of each menu page, as tall as the page can spare; two sections share theirs
TOP = [(128, HERO['STARTERS & SIDES']), (128, HERO['SANDWICHES']), (128, HERO['BURGERS']),
       (100, [(M2('doner-meat'), 'fr', 'left:17%;top:5%;height:90%;transform:rotate(-4deg)'), (M2('doner-platter'), '', 'right:11%;top:0;height:100%;transform:rotate(3deg)')]),
       (84, [(M2('shawarma-wraps'), '', 'left:9%;top:0;height:100%;transform:rotate(-5deg)'), (M2('salami-sub'), '', 'right:1%;top:17%;width:55%;transform:rotate(4deg)')]),
       (80, HERO['SAUCE SELECTION'])]
assert sorted(t for p in PLAN for t in p if t in secs) == sorted(secs), 'a section of the list is missing from the booklet'
CW = 467

def hero(h, pics):
    return (f'<div class="hero" style="height:calc({h}px + var(--hx, 0px))">' +
            ''.join(f'<img class="{c}" src="{src}" style="{css}" alt="">' for src, c, css in pics) + '</div>')

def head(t):
    return f'<div class="h">{L.plate(CW, 30, r=8, edge=2.4)}<b>{e(t)}</b><i>{e(names[t])}</i></div>'

def row(x):
    ds = f'<div class="ds"><div class="d">{e(x["den"])}</div><div class="dfa">{e(x["dfa"])}</div></div>' if x['den'] else ''
    return (f'<div class="r"><span class="n">{x["n"]}</span><div class="b"><div class="l1"><span class="t">{e(x["en"])}</span>'
            f'<span class="f">{e(x["fa"])}</span><span class="p">{e(x["price"])}</span></div>{ds}</div></div>')

def section(t):
    if t == 'ALLERGY':
        return (f'<div class="sec al"><p><b>{e(ALLERGY_EN[0].upper())}</b>{e(ALLERGY_EN[1])}</p>'
                f'<p class="fa"><b>{e(ALLERGY_FA[0])}</b>{e(ALLERGY_FA[1])}</p></div>')
    if t == 'SAUCE SELECTION':
        rows = ''.join(f'<div class="s"><span>{e(a)}</span><em>{e(b)}</em></div>' for a, b in SAUCES)
    elif t == 'DRINKS':
        rows = ''.join(f'<div class="s"><span><b class="dn">{n}</b>{e(a)} <em>{e(b)}</em></span><strong>{p}</strong></div>' for n, a, b, p in DRINKS)
    else:
        rows = ''.join(row(x) for x in secs[t][1])
    return f'<div class="sec">{head(t)}<div class="rows">{rows}</div></div>'

def menu_page(i, ts):
    return f'<section class="page menu">{cv("frame-leaflet.png")}<div class="in">{hero(*TOP[i])}' + ''.join(section(t) for t in ts) + '</div></section>'

# ── 8. the loyalty card in full
stamps = ''.join(f'<span class="st"><i>{i}</i></span>' for i in range(1, 6))
back = (f'<section class="page backc">{cv("frame-rule.png")}<div class="rays"></div><div class="bc">'
        f'<img class="logo" src="{rel("menu/a4/logo.png")}" alt="Ajdar Zapata Sandwich">'
        f'<div class="card">{L.plate(CW, 476, r=14, edge=3)}<div class="ci">'
        f'<small class="who">AJDAR ZAPATA</small><b class="lt">{e(title1)}</b><small>{e(title2)}</small>'
        f'<div class="row5">{stamps}<span class="to"></span><span class="prize"><img src="{M2("shawarma-wraps")}" alt=""></span></div>'
        f'<b class="win">{e(big1)}<i></i>{e(big2)}</b>'
        f'<div class="earn"><span>{e(earn[0])}</span><span>{e(earn[1])}</span></div><em>{e(earn[2])}</em>'
        f'</div></div></div>{addr((100, 1337, 955, 1395))}</section>')

k = lambda px: f'calc(var(--k) * {px}px)'
O, D, LB, C, SF, INK = L.ORANGE, L.DEEP, L.LABEL, L.CREAM, L.SOFT, L.INK
BC = "'Barlow Condensed ExtraBold', 'Barlow Condensed', sans-serif"
BC9 = "'Barlow Condensed Black', 'Barlow Condensed', sans-serif"
CSS = f"""
@page {{ size: 148mm 210mm; margin: 0 }}
:root {{ --k: 1 }}
* {{ box-sizing: border-box; margin: 0; padding: 0 }}
body {{ background: #444 }}
.page {{ width: 148mm; height: 210mm; position: relative; overflow: hidden; break-after: page; background: {L.PAGE}; color: {C};
  -webkit-print-color-adjust: exact; print-color-adjust: exact }}
.cv {{ position: absolute; display: block }}
.addr {{ position: absolute; background: {INK}; display: flex; align-items: center; justify-content: center; gap: 8px;
  font: 800 14.6px/1 'Roboto Slab', serif; color: {C}; letter-spacing: .25px; white-space: nowrap }}
.addr span, .addr em {{ color: {O}; font-style: normal }}
/* 1 · the cover's stamp and label: orange, black ink, so they stand out of the dark picture */
.seal {{ position: absolute; transform: rotate(-9deg); filter: drop-shadow(0 0 7px rgba(249,138,3,.75)) drop-shadow(0 3px 5px rgba(0,0,0,.7)) }}
.seal svg {{ position: absolute; inset: 0; width: 100%; height: 100% }}
.seal .rt {{ font: 400 9.6px Rye, serif; fill: #120700 }}
.sc {{ position: absolute; inset: 21%; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; color: #120700 }}
.sc b {{ font: 400 11px/1 Rye, serif }}
.sc i {{ width: 6px; height: 6px; background: #120700; transform: rotate(45deg); margin: 4px 0 3px }}
.sc span {{ font: 900 13px/1.05 'Roboto Slab', serif }}
.sc b.big {{ font-size: 10.6px; margin-top: 2px }}
.lab {{ position: absolute; filter: drop-shadow(0 0 7px rgba(249,138,3,.7)) drop-shadow(0 3px 5px rgba(0,0,0,.7)) }}
.lab .pl {{ position: absolute; left: 0; top: 0 }}
.li {{ position: absolute; inset: 8px 6px; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; color: #120700 }}
.li span {{ display: flex; flex-direction: column; align-items: center; font: 900 13px/1.05 {BC9}; letter-spacing: .2px }}
.li span + span {{ margin-top: 3px }}
.li big {{ font: 900 21px/1 'Roboto Slab', serif; letter-spacing: -.2px }}
.li i {{ width: 64%; height: 1.2px; background: #120700; margin: 5px 0 4px }}
.li em {{ font: 800 10px/1.1 {BC}; font-style: normal; letter-spacing: .3px }}
/* 2-7 · the menu */
.in {{ position: absolute; left: 46px; right: 46px; top: 61px; bottom: 71px; display: flex; flex-direction: column; justify-content: space-evenly; gap: {k(8)} }}
.hero {{ position: relative; flex: none; width: 100%; isolation: isolate; margin-bottom: {k(4)} }}
.hero::before {{ content: ''; position: absolute; inset: -8px -10px; z-index: -1;
  background: repeating-conic-gradient(from 2deg at 50% 52%, rgba(249,138,3,.42) 0deg 1.4deg, transparent 1.4deg 9deg);
  -webkit-mask-image: radial-gradient(closest-side at 50% 52%, transparent 0 18%, #000 34%, rgba(0,0,0,.45) 70%, transparent 100%) }}
.hero img {{ position: absolute; display: block; filter: drop-shadow(0 0 9px rgba(249,138,3,.65)) drop-shadow(0 6px 8px rgba(0,0,0,.75)) }}
.hero img.fr {{ border: 2px solid {O}; border-radius: 8px; filter: none; box-shadow: 0 0 0 3px #0b0603, 0 0 0 4.2px {O}, 0 0 16px rgba(249,138,3,.6) }}
.h {{ position: relative; height: 30px; display: flex; align-items: center; justify-content: space-between; padding: 0 14px 0 15px }}
.h .pl {{ position: absolute; left: 0; top: 0 }}
.h b {{ position: relative; font: 400 16.5px/1 Rye, serif; color: {D}; -webkit-text-stroke: .45px {D}; letter-spacing: .4px; padding-top: 2px }}
.h i {{ position: relative; font: 900 15px/1 Vazirmatn, sans-serif; font-style: normal; color: {LB}; direction: rtl; -webkit-text-stroke: .35px {LB} }}
.rows {{ padding: {k(2)} 1px 0 }}
.r {{ display: flex; gap: {k(7)}; padding: calc(var(--k) * 3.7px + var(--rp, 0px)) 0 calc(var(--k) * 4.1px + var(--rp, 0px)); border-bottom: 1px solid rgba(249,138,3,.22) }}
.r:last-child, .s:last-child {{ border-bottom: 0 }}
.n, .dn {{ flex: 0 0 auto; width: {k(18)}; height: {k(18)}; position: relative; display: inline-flex; align-items: center; justify-content: center; isolation: isolate;
  font: 900 {k(8.4)}/1 'Roboto Slab', serif; color: #1a0900 }}
.n::before, .dn::before {{ content: ''; position: absolute; inset: 15%; transform: rotate(45deg); border-radius: 1.5px; z-index: -1;
  background: linear-gradient(135deg, #FFC75A, {O} 52%, #E2560A); box-shadow: 0 0 0 1px #000, 0 0 5px rgba(249,138,3,.55) }}
.n {{ margin-top: {k(-1)} }}
.b {{ flex: 1; min-width: 0 }}
.l1 {{ display: flex; align-items: baseline; gap: {k(7)} }}
.t {{ flex: 1; min-width: 0; display: flex; align-items: baseline; font: 800 {k(13.4)}/1.16 'Roboto Slab', serif; text-transform: uppercase; color: {C}; letter-spacing: .1px }}
.t::after {{ content: ''; flex: 1 1 {k(14)}; min-width: {k(10)}; margin-left: {k(7)}; border-bottom: 2px dotted rgba(249,138,3,.55); transform: translateY(-{k(3)}) }}
.f {{ font: 900 {k(12.6)}/1.2 Vazirmatn, sans-serif; color: {LB}; direction: rtl; white-space: nowrap; -webkit-text-stroke: .45px {LB} }}
.p {{ font: 900 {k(14)}/1 'Roboto Slab', serif; color: {O}; white-space: nowrap; min-width: {k(44)}; text-align: right }}
.ds {{ display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; column-gap: {k(14)}; margin-top: {k(1.5)} }}
.d {{ flex: 0 1 auto; font: 600 {k(10.6)}/1.28 Barlow, sans-serif; color: {SF} }}
.dfa {{ flex: 0 1 auto; margin-left: auto; font: 700 {k(10.6)}/1.42 Vazirmatn, sans-serif; color: {SF}; direction: rtl; text-align: right }}
.s {{ display: flex; justify-content: space-between; align-items: baseline; gap: 8px; padding: calc(var(--k) * 4.2px + var(--rp, 0px)) 3px calc(var(--k) * 4.6px + var(--rp, 0px)); border-bottom: 1px solid rgba(249,138,3,.22) }}
.s span {{ display: inline-flex; align-items: baseline; gap: {k(7)}; font: 800 {k(13.4)}/1.16 'Roboto Slab', serif; text-transform: uppercase; color: {C} }}
.s em {{ font: 900 {k(12.6)}/1.2 Vazirmatn, sans-serif; font-style: normal; color: {LB}; direction: rtl; -webkit-text-stroke: .45px {LB} }}
.s span em {{ margin-left: 4px }}
.s strong {{ font: 900 {k(14)}/1 'Roboto Slab', serif; color: {O}; white-space: nowrap }}
.dn {{ align-self: center }}
.al {{ display: grid; grid-template-columns: 1fr 1fr; column-gap: 14px; border: 1.6px solid {O}; border-radius: 9px; padding: {k(8)} 11px {k(9)};
  box-shadow: inset 0 0 0 3px {L.PAGE}, inset 0 0 0 4px rgba(249,138,3,.55) }}
.al p {{ font: 600 {k(9.6)}/1.38 Barlow, sans-serif; color: {SF} }}
.al p b {{ display: block; font: 900 {k(11)}/1.25 'Roboto Slab', serif; color: {O}; margin-bottom: {k(3)} }}
.al p.fa {{ font: 700 {k(9.6)}/1.65 Vazirmatn, sans-serif; direction: rtl; text-align: right }}
.al p.fa b {{ font: 900 {k(11)}/1.4 Vazirmatn, sans-serif }}
/* 8 · the loyalty card */
.backc .rays {{ position: absolute; left: 0; right: 0; top: 0; height: 100%;
  background: repeating-conic-gradient(from 3deg at 50% 46%, rgba(249,138,3,.30) 0deg 1.3deg, transparent 1.3deg 9deg);
  -webkit-mask-image: radial-gradient(circle at 50% 46%, transparent 0 120px, #000 160px, rgba(0,0,0,.4) 250px, transparent 330px) }}
.bc {{ position: absolute; left: 46px; right: 46px; top: 60px; bottom: 104px; display: flex; flex-direction: column; align-items: center; justify-content: space-between }}
.logo {{ height: 118px; display: block }}
.card {{ position: relative; width: {CW}px; height: 476px; filter: drop-shadow(0 0 12px rgba(249,138,3,.45)) }}
.card .pl {{ position: absolute; left: 0; top: 0 }}
.ci {{ position: absolute; inset: 26px 18px 26px; display: flex; flex-direction: column; align-items: center; justify-content: space-evenly; text-align: center }}
.ci small {{ font: 800 13px/1 'Roboto Slab', serif; color: {C}; letter-spacing: 4px }}
.ci small.who {{ color: {O}; letter-spacing: 5px; font-size: 12px }}
.ci b.lt {{ font: 400 42px/1 Rye, serif; color: {D}; -webkit-text-stroke: .8px {D}; text-shadow: 0 0 14px rgba(249,138,3,.45) }}
.row5 {{ display: flex; align-items: center; gap: 9px }}
.st {{ width: 50px; height: 50px; border-radius: 50%; border: 2.2px dashed {O}; display: flex; align-items: center; justify-content: center; box-shadow: inset 0 0 10px rgba(249,138,3,.25) }}
.st i {{ font: 400 19px/1 Rye, serif; font-style: normal; color: rgba(249,138,3,.55) }}
.to {{ width: 0; height: 0; border-left: 13px solid {O}; border-top: 9px solid transparent; border-bottom: 9px solid transparent; margin: 0 2px 0 3px }}
.prize {{ width: 74px; height: 74px; border-radius: 50%; background: radial-gradient(circle at 40% 35%, #FFD27A, {O} 55%, #D9530A); box-shadow: 0 0 0 3px #0b0603, 0 0 0 4.5px {O}, 0 0 18px rgba(249,138,3,.7);
  display: flex; align-items: center; justify-content: center; overflow: hidden }}
.prize img {{ width: 88%; filter: drop-shadow(0 3px 4px rgba(0,0,0,.5)) }}
.ci b.win {{ font: 400 21px/1.1 Rye, serif; color: {C}; display: flex; align-items: center; gap: 12px }}
.ci b.win i {{ width: 9px; height: 9px; background: {O}; transform: rotate(45deg) }}
.earn {{ display: flex; gap: 12px }}
.earn span {{ font: 900 24px/1 {BC9}; color: #120700; background: linear-gradient(180deg, #FFC75A, {O} 60%, #E2560A); padding: 9px 16px 8px; border-radius: 8px;
  box-shadow: 0 0 0 2px #0b0603, 0 0 0 3.4px {O}, 0 0 12px rgba(249,138,3,.5); letter-spacing: .4px }}
.ci em {{ font: 800 16px/1 {BC}; font-style: normal; color: {O}; letter-spacing: 2.4px }}
"""

pages = [front] + [menu_page(i, p) for i, p in enumerate(PLAN)] + [back]
doc = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Ajdar Zapata · Menu booklet</title>{L.FONTS}'
       f'<style>{CSS}</style></head><body>'
       f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="0" y2="1">'
       f'<stop offset="0" stop-color="#FFC75A"/><stop offset=".6" stop-color="{O}"/><stop offset="1" stop-color="#E2560A"/></linearGradient></defs></svg>'
       + ''.join(pages) + '</body></html>')
open(OUT, 'w').write(doc)
allx = [x for t in secs for x in secs[t][1]]
miss = [x['n'] for x in allx if not all(e(v) in doc for v in (x['en'], x['fa'], x['price'], x['den'], x['dfa']) if v)]
print('wrote', OUT, '·', len(pages), 'pages · items', len(allx), 'missing', miss, '· sauces', len(SAUCES), '· drinks', len(DRINKS))
