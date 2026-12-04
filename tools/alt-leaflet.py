"""The A5 leaflet in the look of Ryan's cover (Ryan, 4 Dec 2026 15:59: "put that on a5 leaflet the stamp adverts the
phone number next page is menu with this design"). Double-sided A5, built from the one list (tools/make-menu.py):
  front  his cover (menu/Ajdar_Zapata_Menu_Cover.pdf) as he made it, placed as on his PDF, with the shop's loyalty card
         word for word (the same words as the orange leaflet, tools/leaflet.py) in two labels in the cover's style in
         the free corners either side of the corn, and the phone number added to the address line
  back   the whole menu: numbers, names, Persian and prices (no ingredients, no allergy notice, as the leaflet), sauces
         and drinks, in two columns split as on the TVs, inside the cover's own frame, each food section with the photo
         the TV board uses for it
    python3 tools/alt-leaflet.py && node tools/alt-pdf.cjs leaflet   ->  menu/Ajdar_Zapata_Leaflet_A5_Black.pdf
Writes menu/alt/leaflet.html (both sides). The back's text size is one number, --k, that tools/alt-pdf.cjs sets as
large as the page allows. tools/menu-check.py checks it word for word.
"""
import html, json, os, runpy, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alt_look as L
g = runpy.run_path('tools/make-menu.py')
PAGES, SAUCES, DRINKS = g['PAGES'], g['SAUCES'], g['DRINKS']
# the orange leaflet's offer words (the shop's loyalty card), columns and photos, read without running it
import ast
_t = ast.parse(open('tools/leaflet.py').read()); lf = {}
for _n in _t.body:
    if isinstance(_n, ast.Assign) and isinstance(_n.targets[0], ast.Name) and _n.targets[0].id in ('B', 'OFFER', 'COLS', 'PICS'):
        exec(compile(ast.Module([_n], []), 'tools/leaflet.py', 'exec'), {}, lf) if _n.targets[0].id == 'B' else lf.update({_n.targets[0].id: eval(compile(ast.Expression(_n.value), 'tools/leaflet.py', 'eval'), {}, lf)})
OFFER, COLS, PICS = lf['OFFER'], lf['COLS'], lf['PICS']
e = html.escape
secs = {t: (fa, items) for _, _, ss in PAGES for t, fa, items in ss if isinstance(items, list)}
names = {t: fa for _, _, ss in PAGES for t, fa, _ in ss}
PHONE, ADDRESS = '020 8259 4026', '864 High Road, London N12 9RH'
OUT = 'menu/alt/leaflet.html'
L.picture(); L.frame('menu/alt/frame-leaflet.png', address_rule=False)
X, Y, PW, PH, S = L.place(148)
at = lambda x0, y0, x1, y1: f'left:{X + x0 * S:.2f}px;top:{Y + y0 * S:.2f}px;width:{(x1 - x0) * S:.2f}px;height:{(y1 - y0) * S:.2f}px'
pic = lambda p: os.path.relpath(p, 'menu/alt')

# ── front: the cover, and in it (picture px, measured 4 Dec 2026) the two free corners by the corn and the address line
title1, title2 = OFFER['title'].split(' · ')                       # LOYALTY CARD · DAILY REWARDS
earn = OFFER['lines'][0].split(' · ')                               # £10 = 1 STAMP · £20+ = 2 STAMPS · ONE ORDER PER DAY
big1, big2 = OFFER['big'].split(' · ')                              # 5 STAMPS · 1 FREE SHAWARMA
free, food = big2.split(' ', 2)[:2], big2.split(' ', 2)[2]         # 1 FREE · SHAWARMA
def label(box, inner, cls=''):
    x0, y0, x1, y1 = box
    return (f'<div class="card{cls}" style="{at(*box)}">{L.plate(round((x1 - x0) * S), round((y1 - y0) * S), r=11, edge=2.4)}'
            f'<div class="ci">{inner}</div></div>')
# left of the corn: the reward; right of it: the card and how to earn stamps
seal = label((70, 1106, 258, 1316), f'<b>{e(big1)}</b><i class="dm"></i><span class="one">{e(" ".join(free))}</span><b class="big">{e(food)}</b>', ' left')
card = label((740, 1088, 978, 1316), f'<b>{e(title1)}</b><small>{e(title2)}</small><i></i>'
             + ''.join(f'<span>{e(l)}</span>' for l in earn[:2]) + f'<i></i><em>{e(earn[2])}</em>')
addr = f'<div class="addr" style="{at(100, 1337, 955, 1395)}">{e(ADDRESS.upper())}<span>·</span><em>{PHONE}</em></div>'
front = (f'<section class="page front"><img class="cv" src="{pic(L.PICTURE)}" style="left:{X}px;top:{Y}px;width:{PW}px;height:{PH}px" alt="">'
         f'{seal}{card}{addr}</section>')

# ── back: the whole menu, two columns as on the TVs
CW = 227
def head(t):
    en = t
    ph = ''
    if t in PICS:
        _, local, framed = PICS[t]
        ph = f'<img class="ph{" fr" if framed else ""}" src="{pic(local)}" alt="">'
    return f'<div class="h">{L.plate(CW, 22, r=6, edge=2)}<b>{e(en)}</b><i>{e(names[t])}</i>{ph}</div>'

def row(x):
    return (f'<div class="r"><span class="n">{x["n"]}</span><span class="t">{e(x["en"])}</span>'
            f'<span class="f">{e(x["fa"])}</span><span class="p">{e(x["price"])}</span></div>')

sec = lambda t: f'<div class="sec{" pic" if t in PICS else ""}">{head(t)}' + ''.join(row(x) for x in secs[t][1]) + '</div>'
sauces = ''.join(f'<div class="s"><span>{e(a)}</span><em>{e(b)}</em></div>' for a, b in SAUCES)
drinks = ''.join(f'<div class="s"><span><b class="dn">{n}</b>{e(a)} <em>{e(b)}</em></span><strong>{p}</strong></div>' for n, a, b, p in DRINKS)
assert sorted(t for c in COLS for t in c) == sorted(secs), 'a section of the list is missing from the leaflet'
cols = (f'<div class="col">{"".join(sec(t) for t in COLS[0])}</div>'
        f'<div class="col">{"".join(sec(t) for t in COLS[1])}<div class="sec">{head("SAUCE SELECTION")}{sauces}</div>'
        f'<div class="sec">{head("DRINKS")}{drinks}</div></div>')
back = (f'<section class="page back"><img class="cv" src="frame-leaflet.png" style="left:{X}px;top:{Y}px;width:{PW}px;height:{PH}px" alt="">'
        f'<div class="in">{cols}</div></section>')

k = lambda px: f'calc(var(--k) * {px}px)'
O, D, LB, C, SF = L.ORANGE, L.DEEP, L.LABEL, L.CREAM, L.SOFT
# Barlow Condensed 800: where it is installed from files (a Claude sandbox) its heavy weights are families of their own
BC = "'Barlow Condensed ExtraBold', 'Barlow Condensed', sans-serif"
CSS = f"""
@page {{ size: 148mm 210mm; margin: 0 }}
:root {{ --k: 1 }}
* {{ box-sizing: border-box; margin: 0; padding: 0 }}
body {{ background: #444 }}
.page {{ width: 148mm; height: 210mm; position: relative; overflow: hidden; break-after: page; background: {L.PAGE}; color: {C};
  -webkit-print-color-adjust: exact; print-color-adjust: exact }}
.cv {{ position: absolute; display: block }}
/* front */
.card.left .ci b {{ font-size: 13.6px }}
.card.left .ci {{ left: 6px; right: 6px }}
.card.left .ci b.big {{ font-size: 12.4px; color: {O}; -webkit-text-stroke: .35px {O}; margin-top: 3px }}
.ci i.dm {{ width: 7px; height: 7px; background: {O}; transform: rotate(45deg); margin: 7px 0 6px }}
.ci span.one {{ font: 900 15px/1.1 'Roboto Slab', serif; color: {C} }}
.card {{ position: absolute }}
.card .pl {{ position: absolute; left: 0; top: 0; filter: drop-shadow(0 0 6px rgba(249,138,3,.5)) }}
.ci {{ position: absolute; inset: 9px 8px; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center }}
.ci b {{ font: 400 12.4px/1 Rye, serif; color: {D}; -webkit-text-stroke: .35px {D}; letter-spacing: .2px }}
.ci small {{ font: 800 8.4px/1 'Roboto Slab', serif; color: {C}; letter-spacing: 1.3px; margin-top: 4px }}
.ci i {{ width: 60%; height: 1px; background: rgba(249,138,3,.7); margin: 6px 0 5px }}
.ci span {{ font: 800 14.5px/1.15 {BC}; color: {C}; letter-spacing: .3px }}
.ci em {{ font: 800 10.8px/1 {BC}; font-style: normal; color: {O}; letter-spacing: .8px }}
.addr {{ position: absolute; background: {L.INK}; display: flex; align-items: center; justify-content: center; gap: 8px;
  font: 800 14.6px/1 'Roboto Slab', serif; color: {C}; letter-spacing: .25px; white-space: nowrap }}
.addr span, .addr em {{ color: {O}; font-style: normal }}
/* back */
.in {{ position: absolute; left: 46px; right: 46px; top: 63px; bottom: 72.7px; display: grid; grid-template-columns: {CW}px {CW}px; column-gap: 12px }}
.col {{ display: flex; flex-direction: column; justify-content: space-between; min-height: 0 }}
.sec {{ position: relative }}
.sec.pic {{ padding-top: {k(25)} }}
.h {{ position: relative; height: 22px; display: flex; align-items: center; justify-content: space-between; padding: 0 9px 0 10px; margin-bottom: {k(2)} }}
.h .pl {{ position: absolute; left: 0; top: 0 }}
.h b {{ position: relative; font: 400 12.4px/1 Rye, serif; color: {D}; -webkit-text-stroke: .35px {D}; padding-top: 1px; white-space: nowrap }}
.h i {{ position: relative; font: 900 11.5px/1 Vazirmatn, sans-serif; font-style: normal; color: {LB}; direction: rtl; -webkit-text-stroke: .3px {LB} }}
.ph {{ position: absolute; right: 30px; bottom: calc(100% - 4px); height: {k(31)}; max-width: 46%; object-fit: contain; object-position: right bottom;
  filter: drop-shadow(0 0 5px rgba(249,138,3,.55)) }}
.ph.fr {{ width: {k(52)}; object-fit: cover; object-position: center; border: 1.4px solid {O}; border-radius: 5px; filter: none; box-shadow: 0 0 7px rgba(249,138,3,.5) }}
.r {{ display: flex; align-items: center; gap: {k(5)}; padding: calc(var(--k) * 2.3px + var(--rp, 0px)) 1px calc(var(--k) * 2.5px + var(--rp, 0px)); border-bottom: 1px solid rgba(249,138,3,.2) }}
.r:last-child, .s:last-child {{ border-bottom: 0 }}
.dn {{ align-self: center }}
.n, .dn {{ flex: 0 0 auto; width: {k(14)}; height: {k(14)}; position: relative; display: inline-flex; align-items: center; justify-content: center; isolation: isolate;
  font: 900 {k(7)}/1 'Roboto Slab', serif; color: #1a0900 }}
.n::before, .dn::before {{ content: ''; position: absolute; inset: 15%; transform: rotate(45deg); border-radius: 1px; z-index: -1;
  background: linear-gradient(135deg, #FFC75A, {O} 52%, #E2560A); box-shadow: 0 0 0 .8px #000 }}
.t {{ flex: 1; min-width: 0; display: flex; align-items: baseline; font: 800 {k(11.5)}/1.1 {BC}; text-transform: uppercase; color: {C}; letter-spacing: .2px }}
.t::after {{ content: ''; flex: 1 1 {k(8)}; min-width: {k(6)}; margin-left: {k(4)}; border-bottom: 1.5px dotted rgba(249,138,3,.5); transform: translateY(-{k(2.5)}) }}
.f {{ font: 900 {k(10.5)}/1.15 Vazirmatn, sans-serif; color: {LB}; direction: rtl; white-space: nowrap; -webkit-text-stroke: .35px {LB} }}
.p {{ font: 800 {k(12)}/1 {BC}; color: {O}; white-space: nowrap; min-width: {k(30)}; text-align: right }}
.s {{ display: flex; justify-content: space-between; align-items: center; gap: 6px; padding: calc(var(--k) * 2.3px + var(--rp, 0px)) 2px calc(var(--k) * 2.5px + var(--rp, 0px)); border-bottom: 1px solid rgba(249,138,3,.2) }}
.s span {{ display: inline-flex; align-items: baseline; gap: {k(5)}; font: 800 {k(11.5)}/1.1 {BC}; text-transform: uppercase; color: {C}; letter-spacing: .2px }}
.s em {{ font: 900 {k(10.5)}/1.15 Vazirmatn, sans-serif; font-style: normal; color: {LB}; direction: rtl; -webkit-text-stroke: .35px {LB} }}
.s strong {{ font: 800 {k(12)}/1 {BC}; color: {O} }}
"""

doc = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Ajdar Zapata Leaflet</title>{L.FONTS}'
       f'<style>{CSS}</style></head><body>{front}{back}</body></html>')
open(OUT, 'w').write(doc)
allx = [x for t in secs for x in secs[t][1]]
miss = [x['n'] for x in allx if not all(e(v) in back for v in (x['en'], x['fa'], x['price']))]
print('wrote', OUT, '· items', len(allx), 'missing', miss, '· sauces', len(SAUCES), '· drinks', len(DRINKS))
