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
21 Dec 2026 (Ryan): "make it red instead of orange and make it much better", then "make background white instead of black
for leaflet let's see how it looks": red on black, and the same on white (python3 tools/alt-leaflet.py white &&
node tools/alt-pdf.cjs white). The cover art is made by tools/red-cover (art.py, comp.py, white.py): his cover in red with
the Giant Ajdar Zapata sandwich of his printed 9 Dec front, taken from his photo of it; stamp circles are 12 mm and white.
    python3 tools/alt-leaflet.py && node tools/alt-pdf.cjs leaflet
      -> menu/Ajdar_Zapata_Leaflet_A5_Black.pdf: the two A5 sides, what Ryan gets (18:21: "2 pages not dupe", so no
         sheet with two copies on it)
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
COLS = [['STARTERS & SIDES', 'ZAPATA SPECIALS', 'SANDWICHES'], ['BURGERS', 'DONER BAGUETTES', 'DONER PLATTERS', 'SHAWARMA', 'HOT DOGS']]   # 13 Dec 2026: Zapata Specials
e = html.escape
secs = {t: (fa, items) for _, _, ss in PAGES for t, fa, items in ss if isinstance(items, list)}
names = {t: fa for _, _, ss in PAGES for t, fa, _ in ss}
PHONE, ADDRESS = '020 8259 4026', '864 High Road, London N12 9RH'
WHITE = 'white' in sys.argv[1:]                                       # Ryan, 21 Dec 2026 18:27: "make background white instead of black"
OUT = 'menu/alt/leaflet-white.html' if WHITE else 'menu/alt/leaflet.html'
ART = 'white' if WHITE else 'red'
X, Y, PW, PH, S = L.place(148)
at = lambda x0, y0, x1, y1: f'left:{X + x0 * S:.2f}px;top:{Y + y0 * S:.2f}px;width:{(x1 - x0) * S:.2f}px;height:{(y1 - y0) * S:.2f}px'
rel = lambda p: os.path.relpath(p, 'menu/alt')
M2 = lambda name: rel(f'site/monitor-2/photo-{name}.webp')
cv = lambda src: f'<img class="cv" src="{src}" style="left:{X}px;top:{Y}px;width:{PW}px;height:{PH}px" alt="">'
title1, title2 = OFFER['title'].split(' · ')                        # LOYALTY CARD · DAILY REWARDS
earn = OFFER['lines'][0].split(' · ')                                # £10 = 1 STAMP · £20+ = 2 STAMPS · ONE ORDER PER DAY
big1, big2 = OFFER['big'].split(' · ')                               # 5 STAMPS · 1 FREE SHAWARMA

# ── front: his picture a little smaller inside its own frame, the loyalty card big under it, the address and phone
RED, HOT, DARK = '#E8121A', '#FF3A30', '#8E0509'                         # Ryan, 21 Dec 2026: "make it red instead of orange"
AW, AH, PADX = 1174, 1252, 60                                        # menu/alt/red-art.webp in the cover's own px (tools/red-cover)
SI = 0.845                                                          # his picture bigger than before (it was 79%)
icx, itop = PW / 2 + X, Y + 78 * S
iw, ih = AW * S * SI, AH * S * SI
# the slogan, curved along the underside of the name; the picture under it a little smaller to make the room
SLOGAN = 'گرسنه بیا، سیر برو'                                         # "Come hungry, leave full!" Ryan, 21 Dec 2026 18:36: "it needs to be Persian Farsi text" (Claude's words, for Mama to check)
NAME_FA = 'اژدر زاپاتا'                                              # the shop's name as in tools/make-menu.py (Ryan, 21 Dec 2026 18:42: "make ajdar Zapata Farsi as well underneath")
S2, top2 = 0.762, Y + 91.5
sys.path.insert(0, 'tools/red-cover')
from bend import path as bend
slogan = (f'<svg class="slg" viewBox="0 0 {PW + 2 * X:.2f} 260" style="height:260px" role="img" aria-label="{e(NAME_FA)} · {e(SLOGAN)}">'
          f'<path class="nfa" d="{bend(NAME_FA, icx, itop + 65, 350, 33)[0]}"/>'
          + ''.join(f'<path d="{bend(w, icx, itop + 71, 340, 22, off)[0]}"/>' for w, off in zip(SLOGAN.split('، '), (127, -127))) + '</svg>')   # right half first, as Persian is read
CARD_W, CARD_H = 470, 138
card_top = Y + 1322 * S - CARD_H - 5
lab = lambda cls, a, b: f'<div class="lab {cls}"><b>{a}</b><b>{b}</b></div>'
stamps = ''.join(f'<span class="st"><i>{i}</i></span>' for i in range(1, 6))
card = (f'<div class="lc" style="left:{X + PW / 2 - CARD_W / 2:.2f}px;top:{card_top:.2f}px;width:{CARD_W}px;height:{CARD_H}px">'
        f'<div class="lci"><div class="r1"><div class="lt"><small class="who">AJDAR ZAPATA</small><b>{e(title1).replace(" ", "<br>")}</b><small>{e(title2)}</small></div>'
        f'<div class="row5">{stamps}<span class="to"></span><span class="prize"><img src="{rel("tools/flame/pics/wraps.png")}" alt=""></span></div></div>'
        f'<b class="win">{e(big1)}<i></i>{e(big2)}</b><div class="r3"><span>{e(earn[0])}</span><span>{e(earn[1])}</span><em>{e(earn[2])}</em></div></div></div>')
FIRE = '<img class="fire" src="red-fire.jpg" alt=""><div class="veil"></div>'
front = (f'<section class="page front">{"" if WHITE else FIRE}'
         f'<img class="ins" src="{ART}-rest.webp" style="left:{icx - AW * S * S2 / 2:.2f}px;top:{top2:.2f}px;width:{AW * S * S2:.2f}px;height:{AH * S * S2:.2f}px" alt="">'
         f'<img class="ins" src="{ART}-name.webp" style="left:{icx - iw / 2:.2f}px;top:{itop:.2f}px;width:{iw:.2f}px;height:{230 * S * SI:.2f}px" alt="">{slogan}'
         f'{lab("l1x", "GIANT", "AJDAR ZAPATA")}{lab("l2x", "GIANT", "BURGER")}{cv(ART + "-frame.png")}'
         f'{card}<div class="lab l3x" style="top:{card_top - 17:.2f}px"><b>MEXICAN CORN</b></div><div class="addr" style="{at(100, 1337, 955, 1395)}">{e(ADDRESS.upper())}<span>·</span><em>{PHONE}</em></div></section>')

# ── back: the whole menu with the ingredients in English: the food in two columns, sauces and drinks side by side under
PW_, PH_ = 148 / 25.4 * 96, 210 / 25.4 * 96
def thin_frame(m=14, gap=4.5):
    """The back's frame: the cover's orange double line and diamonds, thin, m px in from the edge."""
    x0, y0, x1, y1 = m, m, PW_ - m, PH_ - m
    dia = lambda cx, cy, r: f'<path d="M{cx},{cy - r} L{cx + r},{cy} L{cx},{cy + r} L{cx - r},{cy} Z" fill="url(#dg)" stroke="#0a0000" stroke-width="1"/>'
    return (f'<svg class="tf" viewBox="0 0 {PW_:.2f} {PH_:.2f}" aria-hidden="true"><defs><linearGradient id="dg" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="#FF6A5A"/><stop offset=".5" stop-color="{RED}"/><stop offset="1" stop-color="#8E0509"/></linearGradient></defs>'
            f'<rect x="{x0}" y="{y0}" width="{x1 - x0:.2f}" height="{y1 - y0:.2f}" fill="none" stroke="{RED}" stroke-width="2.4"/>'
            f'<rect x="{x0 + gap}" y="{y0 + gap}" width="{x1 - x0 - 2 * gap:.2f}" height="{y1 - y0 - 2 * gap:.2f}" fill="none" stroke="{RED}" stroke-width="1"/>'
            + ''.join(dia(cx, cy, 8) for cx in (x0, x1) for cy in (y0, y1))
            + ''.join(dia(cx, cy, 6) for cx, cy in (((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1), (x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2))) + '</svg>')
CW = 250
head = lambda t: f'<div class="h"><b>{e(t)}</b><i>{e(names[t])}</i></div>'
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
O, D, LB, C, SF, INK = RED, HOT, '#FF5A4F', '#FFFFFF', '#F1E9E4', L.INK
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
/* front */
.fire {{ position: absolute; left: 0; bottom: 0; width: 100%; height: 74%; object-fit: cover; object-position: 50% 100% }}
.veil {{ position: absolute; inset: 0; background: linear-gradient(180deg, {L.PAGE} 26%, rgba(7,4,4,.35) 52%, rgba(7,4,4,.12) 70%, rgba(7,4,4,.62) 84%, rgba(7,4,4,.9) 100%) }}
.lab {{ position: absolute; background: #0b0202; border: 2px solid {O}; outline: 1px solid {O}; outline-offset: -5px; border-radius: 7px; padding: 8px 12px 9px; text-align: center; transform: rotate(-2.5deg); box-shadow: 0 0 12px rgba(232,18,26,.55) }}
.lab b {{ display: block; font: 900 14.5px/1.06 'Roboto Slab', serif; color: #fff; letter-spacing: .3px; white-space: nowrap }}
.l3x {{ left: 50%; transform: translateX(-50%); margin-left: -15px; padding: 6px 14px 7px }} .l3x b {{ font-size: 13.5px }}
.slg {{ position: absolute; left: 0; top: 0; width: 100% }} .slg path {{ fill: #fff }} .slg .nfa {{ fill: #F4141B }}
.l1x {{ left: 54px; top: 298px }} .l2x {{ right: 56px; top: 294px; transform: rotate(2.5deg) }}
.lc {{ position: absolute; border-radius: 12px; background: linear-gradient(180deg, #F0161D, #B9070D); box-shadow: 0 0 0 2px #0b0202, 0 0 0 4px {O}, 0 0 22px rgba(255,40,30,.6) }}
.lc::after {{ content: ''; position: absolute; inset: 4px; border: 1px solid rgba(255,255,255,.55); border-radius: 9px; pointer-events: none }}
.lci {{ position: absolute; inset: 11px 15px 12px; display: flex; flex-direction: column; align-items: center; justify-content: space-between }}
.r1 {{ width: 100%; display: flex; align-items: center; justify-content: space-between }}
.lt {{ display: flex; flex-direction: column; align-items: center; text-align: center }}
.lt small {{ font: 800 7.8px/1 'Roboto Slab', serif; color: #fff; letter-spacing: 1.8px; margin-top: 4px }} .lt small.who {{ margin: 0 0 4px }}
.lt b {{ font: 400 21.5px/.95 Rye, serif; color: #fff; -webkit-text-stroke: .4px #fff }}
.row5 {{ display: flex; align-items: center; gap: 5px }}
.st {{ width: 45px; height: 45px; border-radius: 50%; background: #fff; box-shadow: inset 0 0 0 2.5px #fff, inset 0 0 0 4px #C90A11; display: flex; align-items: center; justify-content: center }}
.st i {{ font: 400 19px/1 Rye, serif; font-style: normal; color: rgba(201,10,17,.38) }}
.to {{ width: 0; height: 0; border-left: 10px solid #fff; border-top: 8px solid transparent; border-bottom: 8px solid transparent; margin: 0 0 0 2px }}
.prize {{ width: 60px; height: 60px; border-radius: 50%; background: radial-gradient(circle at 45% 40%, #3a0a0a, #0b0202 70%); box-shadow: 0 0 0 2.5px #fff; display: flex; align-items: center; justify-content: center }}
.prize img {{ width: 88% }}
.r3 {{ display: flex; align-items: center; justify-content: center; gap: 12px }}
.r3 span {{ font: 900 15px/1 {BC9}; color: #C2080F; background: #fff; padding: 4px 8px 3.5px; border-radius: 5px; letter-spacing: .2px; white-space: nowrap }}
.win {{ font: 400 18px/1 Rye, serif; color: #fff; display: flex; align-items: center; gap: 9px; letter-spacing: .4px; white-space: nowrap }} .win i {{ width: 6px; height: 6px; background: #fff; transform: rotate(45deg) }}
.r3 em {{ font: 800 12px/1 {BC}; font-style: normal; color: #fff; letter-spacing: 1.2px; white-space: nowrap }}
/* back: the menu */
.tf {{ position: absolute; inset: 0; width: 100%; height: 100% }}
.in {{ position: absolute; left: 25.5px; right: 25.5px; top: 25.5px; bottom: 25px; display: grid; grid-template-columns: {CW}px {CW}px; grid-template-rows: 1fr auto;
  column-gap: 8px; row-gap: {k(4)} }}
.col {{ display: flex; flex-direction: column; justify-content: space-between; min-height: 0 }}
.sd {{ grid-column: 1 / 3; display: grid; grid-template-columns: {CW}px {CW}px; column-gap: 8px; align-items: start }}
.h {{ position: relative; height: 19px; display: flex; align-items: center; justify-content: space-between; padding: 0 8px 0 9px; margin-bottom: {k(1)}; border-radius: 4px; background: linear-gradient(180deg, #F0161D, #BE070D) }}
.h .pl {{ position: absolute; left: 0; top: 0 }}
.h b {{ position: relative; font: 400 12.4px/1 Rye, serif; color: #fff; -webkit-text-stroke: .25px #fff; letter-spacing: .3px; padding-top: 1px; white-space: nowrap }}
.h i {{ position: relative; font: 900 11.4px/1 Vazirmatn, sans-serif; font-style: normal; color: #fff; direction: rtl }}
.r {{ display: flex; align-items: flex-start; gap: {k(4)}; padding: calc(var(--k) * 1.4px + var(--rp, 0px)) 1px calc(var(--k) * 1.6px + var(--rp, 0px)); border-bottom: 1px solid rgba(255,70,60,.28) }}
.r:last-child, .s:last-child {{ border-bottom: 0 }}
.n, .dn {{ flex: 0 0 auto; width: {k(14)}; height: {k(14)}; position: relative; display: inline-flex; align-items: center; justify-content: center; isolation: isolate;
  font: 900 {k(9)}/1 {BC9}; color: #fff }}
.n::before, .dn::before {{ content: ''; position: absolute; inset: 0; border-radius: 3px; z-index: -1;
  background: {O} }}
.n {{ margin-top: {k(-0.5)} }}
.dn {{ align-self: center }}
.b {{ flex: 1; min-width: 0 }}
.l1 {{ display: flex; align-items: center; gap: {k(4.5)} }}
.t {{ flex: 1; min-width: 0; display: flex; align-items: baseline; font: 800 {k(11.5)}/1.06 {BC}; text-transform: uppercase; color: {C}; letter-spacing: .2px }}
.t::after {{ content: ''; flex: 1 1 {k(8)}; min-width: {k(6)}; margin-left: {k(4)}; border-bottom: 1.5px dotted rgba(255,70,60,.6); transform: translateY(-{k(2.5)}) }}
.f {{ font: 900 {k(10.5)}/1.15 Vazirmatn, sans-serif; color: {LB}; direction: rtl; white-space: nowrap; -webkit-text-stroke: .35px {LB} }}
.p {{ font: 900 {k(12.4)}/1 {BC9}; color: {D}; white-space: nowrap; min-width: {k(31)}; text-align: right; }}
.d {{ font: 600 {k(9.6)}/1.13 Barlow, sans-serif; color: {SF}; margin-top: {k(.5)}; text-wrap: pretty }}
.s {{ display: flex; justify-content: space-between; align-items: baseline; gap: 6px; padding: calc(var(--k) * 1.2px + var(--rp, 0px)) 2px calc(var(--k) * 1.4px + var(--rp, 0px)); border-bottom: 1px solid rgba(255,70,60,.28) }}
.s span {{ display: inline-flex; align-items: baseline; gap: {k(5)}; font: 800 {k(10.6)}/1.08 {BC}; text-transform: uppercase; color: {C}; letter-spacing: .2px }}
.s em {{ font: 900 {k(9.8)}/1.12 Vazirmatn, sans-serif; font-style: normal; color: {LB}; direction: rtl; -webkit-text-stroke: .35px {LB} }}
.s strong {{ font: 900 {k(11.6)}/1 {BC9}; color: {D} }}
"""

if WHITE:   # the white page: black words, red everything else
    CSS += '''
.page { background: #fff; color: #111 }
.slg path { fill: #111 } .slg .nfa { fill: #E8121A }
.addr { background: #fff; color: #111; border-radius: 4px; font-size: 15.4px } .addr em, .addr span { color: #D40D14 }
.lab { background: #E8121A; border-color: #E8121A; outline-color: rgba(255,255,255,.8); box-shadow: 0 2px 7px rgba(0,0,0,.35) }
.lc { box-shadow: 0 0 0 2px #fff, 0 0 0 4px #E8121A, 0 4px 14px rgba(0,0,0,.35) }
.t, .s span { color: #0d0d0d } .d { color: #262626 }
.f, .s em { color: #C00A11; -webkit-text-stroke-color: #C00A11 } .p, .s strong { color: #D40D14 }
.n::before, .dn::before { box-shadow: none }
.r, .s { border-bottom-color: rgba(200,10,18,.3) } .t::after { border-bottom-color: rgba(200,10,18,.55) }
'''

doc = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Ajdar Zapata Leaflet</title>{L.FONTS}'
       f'<style>{CSS}</style></head><body>{front}{back}</body></html>')
open(OUT, 'w').write(doc)
allx = [x for t in secs for x in secs[t][1]]
miss = [x['n'] for x in allx if not all(e(v) in back for v in (x['en'], x['fa'], x['price'], x['den']) if v)]
print('wrote', OUT, '· items', len(allx), 'missing', miss, '· sauces', len(SAUCES), '· drinks', len(DRINKS))
