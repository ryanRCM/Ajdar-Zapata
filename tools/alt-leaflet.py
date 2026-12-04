"""The black leaflet: one A5 sheet, two sides, in the look of Ryan's cover, built from the one list (tools/make-menu.py).
Ryan, 4 Dec 2026: 15:59 "put that on a5 leaflet the stamp adverts the phone number next page is menu with this design";
17:17-17:37 he tried an 8-page booklet with ingredients in both languages and the loyalty card on the cover; 18:13 "One
a5 2 pages the stamp bigger just add the ingredient English", "Only 2 pages" (the booklet is in git history, 8c21841).
  front  his cover (menu/Ajdar_Zapata_Menu_Cover.pdf): its own frame, his picture inside it a little smaller (all of it:
         title, sombrero man, MENU, doner, burger, corn), under it the shop's loyalty card word for word, big (the orange
         leaflet's OFFER: the shop's name, five stamps to a free shawarma, how to earn them), then his address line with
         020 8259 4026 added
  back   the whole menu: numbers, names, Persian names, prices and the ingredients in English (no Persian ingredients,
         no allergy notice, as the leaflet): the food in two columns (starters, sandwiches, burgers | doner, platters,
         shawarma, hot dogs: the TVs' split leaves one column far longer once the ingredients are in), sauces and drinks
         side by side under them; a thin frame in the cover's orange with its diamonds (its own frame would take a
         quarter of the page), 4 mm in from the edge so a printer doesn't cut it
    python3 tools/alt-leaflet.py && node tools/alt-pdf.cjs leaflet
      -> menu/Ajdar_Zapata_Leaflet_A5_Black_print_A4.pdf (what Ryan prints: two leaflets on each A4 sheet, both sides,
         flip on the short edge, cut in half) and menu/Ajdar_Zapata_Leaflet_A5_Black.pdf (the two sides, A5)
Writes menu/alt/leaflet.html. The back's text size is one number, --k, that tools/alt-pdf.cjs sets as large as the page
allows. tools/menu-check.py checks it word for word.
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
COLS = [['STARTERS & SIDES', 'SANDWICHES', 'BURGERS'], ['DONER BAGUETTES', 'DONER PLATTERS', 'SHAWARMA', 'HOT DOGS']]
e = html.escape
secs = {t: (fa, items) for _, _, ss in PAGES for t, fa, items in ss if isinstance(items, list)}
names = {t: fa for _, _, ss in PAGES for t, fa, _ in ss}
PHONE, ADDRESS = '020 8259 4026', '864 High Road, London N12 9RH'
OUT = 'menu/alt/leaflet.html'
L.picture(); L.frame('menu/alt/frame-leaflet.png', address_rule=False); L.frame('menu/alt/frame-rule.png', address_rule=True)
X, Y, PW, PH, S = L.place(148)
at = lambda x0, y0, x1, y1: f'left:{X + x0 * S:.2f}px;top:{Y + y0 * S:.2f}px;width:{(x1 - x0) * S:.2f}px;height:{(y1 - y0) * S:.2f}px'
rel = lambda p: os.path.relpath(p, 'menu/alt')
M2 = lambda name: rel(f'site/monitor-2/photo-{name}.webp')
cv = lambda src: f'<img class="cv" src="{src}" style="left:{X}px;top:{Y}px;width:{PW}px;height:{PH}px" alt="">'
title1, title2 = OFFER['title'].split(' · ')                        # LOYALTY CARD · DAILY REWARDS
earn = OFFER['lines'][0].split(' · ')                                # £10 = 1 STAMP · £20+ = 2 STAMPS · ONE ORDER PER DAY
big1, big2 = OFFER['big'].split(' · ')                               # 5 STAMPS · 1 FREE SHAWARMA

# ── front: his picture a little smaller inside its own frame, the loyalty card big under it, the address and phone
L.inside('menu/alt/cover-inside.png')
SI = 0.79                                                            # his picture at 79%: room for the card under it
ix0, iy0, ix1, iy1 = L.INSIDE
iw, ih, icx, itop = (ix1 - ix0) * S * SI, (iy1 - iy0) * S * SI, X + (ix0 + ix1) / 2 * S, Y + iy0 * S
CARD_W, CARD_H = 462, 136
card_top = Y + 1328 * S - 6 - CARD_H                                 # just over the rule above the address line
stamps = ''.join(f'<span class="st"><i>{i}</i></span>' for i in range(1, 6))
card = (f'<div class="lc" style="left:{icx - CARD_W / 2:.2f}px;top:{card_top:.2f}px;width:{CARD_W}px;height:{CARD_H}px">{L.plate(CARD_W, CARD_H, r=13, edge=2.8)}'
        f'<div class="lci"><div class="r1"><div class="lt"><small class="who">AJDAR ZAPATA</small><b>{e(title1).replace(" ", "<br>")}</b><small>{e(title2)}</small></div>'
        f'<div class="row5">{stamps}<span class="to"></span><span class="prize"><img src="{M2("shawarma-wraps")}" alt=""></span></div></div>'
        f'<b class="win">{e(big1)}<i></i>{e(big2)}</b>'
        f'<div class="r3"><span>{e(earn[0])}</span><span>{e(earn[1])}</span><em>{e(earn[2])}</em></div></div></div>')
front = (f'<section class="page front">{cv("frame-rule.png")}'
         f'<img class="ins" src="cover-inside.png" style="left:{icx - iw / 2:.2f}px;top:{itop:.2f}px;width:{iw:.2f}px;height:{ih:.2f}px" alt="">'
         f'{card}<div class="addr" style="{at(100, 1337, 955, 1395)}">{e(ADDRESS.upper())}<span>·</span><em>{PHONE}</em></div></section>')

# ── back: the whole menu with the ingredients in English: the food in two columns, sauces and drinks side by side under
PW_, PH_ = 148 / 25.4 * 96, 210 / 25.4 * 96
def thin_frame(m=14, gap=4.5):
    """The back's frame: the cover's orange double line and diamonds, thin, m px in from the edge."""
    x0, y0, x1, y1 = m, m, PW_ - m, PH_ - m
    dia = lambda cx, cy, r: f'<path d="M{cx},{cy - r} L{cx + r},{cy} L{cx},{cy + r} L{cx - r},{cy} Z" fill="url(#dg)" stroke="#120700" stroke-width="1"/>'
    return (f'<svg class="tf" viewBox="0 0 {PW_:.2f} {PH_:.2f}" aria-hidden="true"><defs><linearGradient id="dg" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="#FFC75A"/><stop offset=".5" stop-color="{L.ORANGE}"/><stop offset="1" stop-color="#E2560A"/></linearGradient></defs>'
            f'<rect x="{x0}" y="{y0}" width="{x1 - x0:.2f}" height="{y1 - y0:.2f}" fill="none" stroke="{L.ORANGE}" stroke-width="2.4"/>'
            f'<rect x="{x0 + gap}" y="{y0 + gap}" width="{x1 - x0 - 2 * gap:.2f}" height="{y1 - y0 - 2 * gap:.2f}" fill="none" stroke="{L.ORANGE}" stroke-width="1"/>'
            + ''.join(dia(cx, cy, 8) for cx in (x0, x1) for cy in (y0, y1))
            + ''.join(dia(cx, cy, 6) for cx, cy in (((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1), (x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2))) + '</svg>')
CW = 250
head = lambda t: f'<div class="h">{L.plate(CW, 18, r=5, edge=1.8)}<b>{e(t)}</b><i>{e(names[t])}</i></div>'
def row(x):
    d = f'<div class="d">{e(x["den"])}</div>' if x['den'] else ''
    return (f'<div class="r"><span class="n">{x["n"]}</span><div class="b"><div class="l1"><span class="t">{e(x["en"])}</span>'
            f'<span class="f">{e(x["fa"])}</span><span class="p">{e(x["price"])}</span></div>{d}</div></div>')
sec = lambda t: f'<div class="sec">{head(t)}' + ''.join(row(x) for x in secs[t][1]) + '</div>'
sauces = ''.join(f'<div class="s"><span>{e(a)}</span><em>{e(b)}</em></div>' for a, b in SAUCES)
drinks = ''.join(f'<div class="s"><span><b class="dn">{n}</b>{e(a)} <em>{e(b)}</em></span><strong>{p}</strong></div>' for n, a, b, p in DRINKS)
assert sorted(t for c in COLS for t in c) == sorted(secs), 'a section of the list is missing from the leaflet'
cols = (f'<div class="col">{"".join(sec(t) for t in COLS[0])}</div><div class="col">{"".join(sec(t) for t in COLS[1])}</div>'
        f'<div class="sd"><div class="sec">{head("SAUCE SELECTION")}{sauces}</div><div class="sec">{head("DRINKS")}{drinks}</div></div>')
back = f'<section class="page back">{thin_frame()}<div class="in">{cols}</div></section>'

k = lambda px: f'calc(var(--k) * {px}px)'
O, D, LB, C, SF, INK = L.ORANGE, L.DEEP, L.LABEL, L.CREAM, L.SOFT, L.INK
# Barlow Condensed's heavy weights, where installed from files (a Claude sandbox), are families of their own
BC = "'Barlow Condensed ExtraBold', 'Barlow Condensed', sans-serif"
BC9 = "'Barlow Condensed Black', 'Barlow Condensed', sans-serif"
CSS = f"""
@page {{ size: 148mm 210mm; margin: 0 }}
:root {{ --k: 1 }}
* {{ box-sizing: border-box; margin: 0; padding: 0 }}
body {{ background: #444 }}
.page {{ width: 148mm; height: 210mm; position: relative; overflow: hidden; break-after: page; background: {L.PAGE}; color: {C};
  -webkit-print-color-adjust: exact; print-color-adjust: exact }}
.cv, .ins {{ position: absolute; display: block }}
.addr {{ position: absolute; background: {INK}; display: flex; align-items: center; justify-content: center; gap: 8px;
  font: 800 14.6px/1 'Roboto Slab', serif; color: {C}; letter-spacing: .25px; white-space: nowrap }}
.addr span, .addr em {{ color: {O}; font-style: normal }}
/* front: the loyalty card */
.lc {{ position: absolute; filter: drop-shadow(0 0 10px rgba(249,138,3,.65)) }}
.lc .pl {{ position: absolute; left: 0; top: 0 }}
.lci {{ position: absolute; inset: 11px 16px 10px; display: flex; flex-direction: column; align-items: center; justify-content: space-between; text-align: center }}
.r1 {{ width: 100%; display: flex; align-items: center; justify-content: space-around }}
.lt {{ display: flex; flex-direction: column; align-items: center }}
.lt small {{ font: 800 8px/1 'Roboto Slab', serif; color: {C}; letter-spacing: 2px; margin-top: 4px }}
.lt small.who {{ color: {O}; letter-spacing: 2.4px; margin: 0 0 4px }}
.lt b {{ font: 400 21px/.95 Rye, serif; color: {D}; -webkit-text-stroke: .55px {D}; text-shadow: 0 0 10px rgba(249,138,3,.5) }}
.row5 {{ display: flex; align-items: center; gap: 5px }}
.st {{ width: 33px; height: 33px; border-radius: 50%; border: 2px dashed {O}; display: flex; align-items: center; justify-content: center; box-shadow: inset 0 0 8px rgba(249,138,3,.3) }}
.st i {{ font: 400 15px/1 Rye, serif; font-style: normal; color: rgba(249,138,3,.8) }}
.to {{ width: 0; height: 0; border-left: 11px solid {O}; border-top: 8px solid transparent; border-bottom: 8px solid transparent; margin: 0 1px 0 3px }}
.prize {{ width: 52px; height: 52px; border-radius: 50%; background: radial-gradient(circle at 40% 35%, #FFD27A, {O} 55%, #D9530A); box-shadow: 0 0 0 2.4px #0b0603, 0 0 0 4px {O}, 0 0 14px rgba(249,138,3,.75);
  display: flex; align-items: center; justify-content: center; overflow: hidden }}
.prize img {{ width: 90%; filter: drop-shadow(0 2px 3px rgba(0,0,0,.5)) }}
.win {{ font: 400 15px/1 Rye, serif; color: {C}; display: flex; align-items: center; gap: 9px; white-space: nowrap; letter-spacing: .3px }}
.win i {{ width: 7px; height: 7px; background: {O}; transform: rotate(45deg) }}
.r3 {{ display: flex; align-items: center; gap: 10px }}
.r3 span {{ font: 900 15.5px/1 {BC9}; color: #120700; background: linear-gradient(180deg, #FFC75A, {O} 60%, #E2560A); padding: 4px 10px 3px; border-radius: 6px;
  box-shadow: 0 0 0 1.6px #0b0603, 0 0 0 2.8px {O}; letter-spacing: .3px; white-space: nowrap }}
.r3 em {{ font: 800 10.5px/1 {BC}; font-style: normal; color: {O}; letter-spacing: 1.4px; white-space: nowrap }}
/* back: the menu */
.tf {{ position: absolute; inset: 0; width: 100%; height: 100% }}
.in {{ position: absolute; left: 25.5px; right: 25.5px; top: 25.5px; bottom: 25px; display: grid; grid-template-columns: {CW}px {CW}px; grid-template-rows: 1fr auto;
  column-gap: 8px; row-gap: {k(4)} }}
.col {{ display: flex; flex-direction: column; justify-content: space-between; min-height: 0 }}
.sd {{ grid-column: 1 / 3; display: grid; grid-template-columns: {CW}px {CW}px; column-gap: 8px; align-items: start }}
.h {{ position: relative; height: 18px; display: flex; align-items: center; justify-content: space-between; padding: 0 9px 0 10px; margin-bottom: {k(1)} }}
.h .pl {{ position: absolute; left: 0; top: 0 }}
.h b {{ position: relative; font: 400 11.2px/1 Rye, serif; color: {D}; -webkit-text-stroke: .35px {D}; padding-top: 1px; white-space: nowrap }}
.h i {{ position: relative; font: 900 10.4px/1 Vazirmatn, sans-serif; font-style: normal; color: {LB}; direction: rtl; -webkit-text-stroke: .3px {LB} }}
.r {{ display: flex; align-items: flex-start; gap: {k(4)}; padding: calc(var(--k) * 1.4px + var(--rp, 0px)) 1px calc(var(--k) * 1.6px + var(--rp, 0px)); border-bottom: 1px solid rgba(249,138,3,.2) }}
.r:last-child, .s:last-child {{ border-bottom: 0 }}
.n, .dn {{ flex: 0 0 auto; width: {k(14)}; height: {k(14)}; position: relative; display: inline-flex; align-items: center; justify-content: center; isolation: isolate;
  font: 900 {k(7)}/1 'Roboto Slab', serif; color: #1a0900 }}
.n::before, .dn::before {{ content: ''; position: absolute; inset: 15%; transform: rotate(45deg); border-radius: 1px; z-index: -1;
  background: linear-gradient(135deg, #FFC75A, {O} 52%, #E2560A); box-shadow: 0 0 0 .8px #000 }}
.n {{ margin-top: {k(-0.5)} }}
.dn {{ align-self: center }}
.b {{ flex: 1; min-width: 0 }}
.l1 {{ display: flex; align-items: center; gap: {k(4.5)} }}
.t {{ flex: 1; min-width: 0; display: flex; align-items: baseline; font: 800 {k(11.5)}/1.06 {BC}; text-transform: uppercase; color: {C}; letter-spacing: .2px }}
.t::after {{ content: ''; flex: 1 1 {k(8)}; min-width: {k(6)}; margin-left: {k(4)}; border-bottom: 1.5px dotted rgba(249,138,3,.5); transform: translateY(-{k(2.5)}) }}
.f {{ font: 900 {k(10.5)}/1.15 Vazirmatn, sans-serif; color: {LB}; direction: rtl; white-space: nowrap; -webkit-text-stroke: .35px {LB} }}
.p {{ font: 800 {k(12)}/1 {BC}; color: {O}; white-space: nowrap; min-width: {k(30)}; text-align: right }}
.d {{ font: 600 {k(9.6)}/1.13 Barlow, sans-serif; color: {SF}; margin-top: {k(.5)} }}
.s {{ display: flex; justify-content: space-between; align-items: baseline; gap: 6px; padding: calc(var(--k) * 1.2px + var(--rp, 0px)) 2px calc(var(--k) * 1.4px + var(--rp, 0px)); border-bottom: 1px solid rgba(249,138,3,.2) }}
.s span {{ display: inline-flex; align-items: baseline; gap: {k(5)}; font: 800 {k(10.6)}/1.08 {BC}; text-transform: uppercase; color: {C}; letter-spacing: .2px }}
.s em {{ font: 900 {k(9.8)}/1.12 Vazirmatn, sans-serif; font-style: normal; color: {LB}; direction: rtl; -webkit-text-stroke: .35px {LB} }}
.s strong {{ font: 800 {k(11)}/1 {BC}; color: {O} }}
"""

doc = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Ajdar Zapata Leaflet</title>{L.FONTS}'
       f'<style>{CSS}</style></head><body>{front}{back}</body></html>')
open(OUT, 'w').write(doc)
allx = [x for t in secs for x in secs[t][1]]
miss = [x['n'] for x in allx if not all(e(v) in back for v in (x['en'], x['fa'], x['price'], x['den']) if v)]
print('wrote', OUT, '· items', len(allx), 'missing', miss, '· sauces', len(SAUCES), '· drinks', len(DRINKS))
