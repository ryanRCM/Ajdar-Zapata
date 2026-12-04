"""The black booklet: A5, 8 pages, in the look of Ryan's cover, built from the one list (tools/make-menu.py).
Ryan, 4 Dec 2026: 15:59 "put that on a5 leaflet the stamp adverts the phone number next page is menu with this design";
17:17 "Make sure it has the ingredients ... the stamp thing a bit bigger and a bit more personalized, and contrasts ...
ingredients both in Persian and English ... the pictures of the items a bit bigger ... really get attached to the eyes
of our customers"; asked how (all that can't fit on one A5 side), he chose "A5 booklet, 8 pages"; 17:37 "put the loyalty
card on the first page ... the cover page ... I didn't mean just take up a whole last page", and only the print version.
  1      his cover (menu/Ajdar_Zapata_Menu_Cover.pdf): its own frame, his picture inside it a little smaller (all of it:
         title, sombrero man, MENU, doner, burger, corn), under it the shop's loyalty card word for word (the orange
         leaflet's OFFER: the shop's name, five stamps to a free shawarma, how to earn them), then his address line with
         020 8259 4026 added
  2-8    the whole menu: numbers, names, Persian, prices, ingredients in English and Persian, sauces, drinks, then the
         food allergy notice (exactly the shop's FSA sign, as on the A4 and the TVs), in the cover's own frame, each page
         under big photos (the ones the TV board uses)
    python3 tools/alt-booklet.py && node tools/alt-pdf.cjs booklet
      -> menu/Ajdar_Zapata_Booklet_A5_Black_print_A4.pdf (what Ryan prints: 2 A4 sheets, both sides, flip on the short
         edge, sheet 2 inside sheet 1, fold) and menu/Ajdar_Zapata_Booklet_A5_Black.pdf (the pages in order)
Writes menu/alt/booklet.html. The menu's text size is one number, --k, that tools/alt-pdf.cjs sets as large as the seven
menu pages allow (the same on all seven). tools/menu-check.py checks it word for word.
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

# ── 1. the cover: his picture a little smaller inside its own frame, the loyalty card under it, the address and phone
L.inside('menu/alt/cover-inside.png')
SI = 0.84                                                            # his picture at 84%: room for the card under it
ix0, iy0, ix1, iy1 = L.INSIDE
iw, ih, icx, itop = (ix1 - ix0) * S * SI, (iy1 - iy0) * S * SI, X + (ix0 + ix1) / 2 * S, Y + iy0 * S
CARD_W, CARD_H = 456, 102
card_top = Y + 1328 * S - 6 - CARD_H                                 # just over the rule above the address line
stamps = ''.join(f'<span class="st"><i>{i}</i></span>' for i in range(1, 6))
card = (f'<div class="lc" style="left:{icx - CARD_W / 2:.2f}px;top:{card_top:.2f}px;width:{CARD_W}px;height:{CARD_H}px">{L.plate(CARD_W, CARD_H, r=12, edge=2.6)}'
        f'<div class="lci"><div class="lcl"><small class="who">AJDAR ZAPATA</small><b>{e(title1).replace(" ", "<br>")}</b><small>{e(title2)}</small></div>'
        f'<div class="lcm"><div class="row5">{stamps}<span class="to"></span><span class="prize"><img src="{M2("shawarma-wraps")}" alt=""></span></div>'
        f'<b class="win">{e(big1)}<i></i>{e(big2)}</b></div>'
        f'<div class="lcr"><span>{e(earn[0])}</span><span>{e(earn[1])}</span><em>{e(earn[2])}</em></div></div></div>')
front = (f'<section class="page front">{cv("frame-rule.png")}'
         f'<img class="ins" src="cover-inside.png" style="left:{icx - iw / 2:.2f}px;top:{itop:.2f}px;width:{iw:.2f}px;height:{ih:.2f}px" alt="">'
         f'{card}{addr((100, 1337, 955, 1395))}</section>')

# ── 2-8. the menu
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
PLAN = [['STARTERS & SIDES'], ['SANDWICHES'], ['BURGERS'], ['DONER BAGUETTES'], ['DONER PLATTERS', 'SHAWARMA'], ['HOT DOGS'], ['SAUCE SELECTION', 'DRINKS', 'ALLERGY']]
# one picture area at the top of each menu page, as tall as the page can spare; two sections share theirs
TOP = [(128, HERO['STARTERS & SIDES']), (128, HERO['SANDWICHES']), (128, HERO['BURGERS']), (128, HERO['DONER BAGUETTES']),
       (96, [(M2('doner-platter'), '', 'left:9%;top:0;height:100%;transform:rotate(-3deg)'), (M2('shawarma-wraps'), '', 'right:13%;top:0;height:100%;transform:rotate(4deg)')]),
       (128, HERO['HOT DOGS']), (76, HERO['SAUCE SELECTION'])]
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
/* 1 · the cover: his picture, the loyalty card under it */
.ins {{ position: absolute; display: block }}
.lc {{ position: absolute; filter: drop-shadow(0 0 9px rgba(249,138,3,.6)) }}
.lc .pl {{ position: absolute; left: 0; top: 0 }}
.lci {{ position: absolute; inset: 9px 12px; display: flex; align-items: center; justify-content: space-between; gap: 6px; text-align: center }}
.lcl {{ width: 108px; display: flex; flex-direction: column; align-items: center }}
.lcl small {{ font: 800 7.4px/1 'Roboto Slab', serif; color: {C}; letter-spacing: 1.6px; margin-top: 4px }}
.lcl small.who {{ color: {O}; letter-spacing: 2px; margin: 0 0 4px }}
.lcl b {{ font: 400 19px/.98 Rye, serif; color: {D}; -webkit-text-stroke: .5px {D}; text-shadow: 0 0 9px rgba(249,138,3,.45) }}
.lcm {{ display: flex; flex-direction: column; align-items: center; gap: 7px }}
.row5 {{ display: flex; align-items: center; gap: 4px }}
.st {{ width: 24px; height: 24px; border-radius: 50%; border: 1.6px dashed {O}; display: flex; align-items: center; justify-content: center; box-shadow: inset 0 0 6px rgba(249,138,3,.25) }}
.st i {{ font: 400 11px/1 Rye, serif; font-style: normal; color: rgba(249,138,3,.7) }}
.to {{ width: 0; height: 0; border-left: 8px solid {O}; border-top: 6px solid transparent; border-bottom: 6px solid transparent; margin: 0 1px 0 2px }}
.prize {{ width: 38px; height: 38px; border-radius: 50%; background: radial-gradient(circle at 40% 35%, #FFD27A, {O} 55%, #D9530A); box-shadow: 0 0 0 2px #0b0603, 0 0 0 3.2px {O}, 0 0 10px rgba(249,138,3,.7);
  display: flex; align-items: center; justify-content: center; overflow: hidden }}
.prize img {{ width: 90%; filter: drop-shadow(0 2px 3px rgba(0,0,0,.5)) }}
.lcm b.win {{ font: 400 10px/1 Rye, serif; color: {C}; display: flex; align-items: center; gap: 6px; white-space: nowrap }}
.lcm b.win i {{ width: 6px; height: 6px; background: {O}; transform: rotate(45deg) }}
.lcr {{ width: 112px; display: flex; flex-direction: column; align-items: center; gap: 5px }}
.lcr span {{ font: 900 13.4px/1 {BC9}; color: #120700; background: linear-gradient(180deg, #FFC75A, {O} 60%, #E2560A); padding: 4px 8px 3px; border-radius: 5px;
  box-shadow: 0 0 0 1.4px #0b0603, 0 0 0 2.4px {O}; letter-spacing: .3px; white-space: nowrap }}
.lcr em {{ font: 800 8.6px/1 {BC}; font-style: normal; color: {O}; letter-spacing: 1.2px; margin-top: 1px; white-space: nowrap }}
/* 2-8 · the menu */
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
"""

pages = [front] + [menu_page(i, p) for i, p in enumerate(PLAN)]
doc = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Ajdar Zapata · Menu booklet</title>{L.FONTS}'
       f'<style>{CSS}</style></head><body>'
       f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="0" y2="1">'
       f'<stop offset="0" stop-color="#FFC75A"/><stop offset=".6" stop-color="{O}"/><stop offset="1" stop-color="#E2560A"/></linearGradient></defs></svg>'
       + ''.join(pages) + '</body></html>')
open(OUT, 'w').write(doc)
allx = [x for t in secs for x in secs[t][1]]
miss = [x['n'] for x in allx if not all(e(v) in doc for v in (x['en'], x['fa'], x['price'], x['den'], x['dfa']) if v)]
print('wrote', OUT, '·', len(pages), 'pages · items', len(allx), 'missing', miss, '· sauces', len(SAUCES), '· drinks', len(DRINKS))
