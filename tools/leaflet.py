"""The takeaway leaflet, built from tools/make-menu.py so it can never drift from the TVs and the A4.
Ryan, 26 Nov 2026: "a leaflet with the menu in it, no ingredients, with the address and phone, no food allergy; at the
bottom the offer"; 27 Nov: his own version, with "the background orange" and the A4 in the same palette
(tools/print_palette.py); 29 Nov 2026 22:42, in Persian: "page one only the logo, the Zapata photo, the phone and
address, and our offer; page two the menu with the related photos".
Double-sided A5 (148 x 210 mm), orange, black ink.
  Front: the logo, the photo (Ryan's own, "Food images are illustrative."), the offer (the shop's loyalty card, word for
  word), the address and phone.
  Back: the whole menu in two columns, split as on the TVs (Starters, Sandwiches, Burgers, Doner | Platters,
  Shawarma, Hot Dogs, Sauces, Drinks): number, name, Persian name, price; each section with the photo the TV board
  uses for it (the fries from Ryan's photo for the starters). No ingredients, no allergy notice.
Writes menu/leaflet/Main.dc.html (front) and Back.dc.html (back), the two artboards of Ryan's Claude Design artifact
"Ajdar Zapata Leaflet" (https://claude.ai/artifact/89Tw2CpFz5xUPwB4HESdyz), and menu/leaflet/assets.json (which upload
is which local file, for the PDF); the PDF: node tools/a4-pdf.cjs leaflet -> menu/Ajdar_Zapata_Leaflet_A5.pdf.
K1/K2 scale the type so each side is full.
    python3 tools/leaflet.py
"""
import html, json, os, re, runpy
from print_palette import ORANGE, INK, BROWN, SOFT, RULE, BAR_CSS

g = runpy.run_path('tools/make-menu.py')
PAGES, SAUCES, DRINKS = g['PAGES'], g['SAUCES'], g['DRINKS']
e = html.escape
secs = {t: (fa, items) for _, _, ss in PAGES for t, fa, items in ss if isinstance(items, list)}
W, H = 559, 794   # A5 at 96 px to the inch
B = '/_blob/'
LOGO = B + 'cf0e3e5a629b743fcaa2dba8defe4817'    # the leaflet artifact's uploads; local copies in assets.json
PHOTO = B + '3ccd67438563e5f29caed24f6d30de72'
PICS = {   # the photo by each section on the back: the same ones the TV board shows (site/monitor-1/deco.js)
    'STARTERS & SIDES': (B + 'fd242da42ef08419d323525b6159a0fb', 'menu/leaflet/pics/fries.jpg', True),   # framed: from Ryan's photo
    'SANDWICHES': (B + '3a182628a301ca47b9273fc8570faaf4', 'menu/leaflet/pics/beef-salami-baguette.webp', False),
    'BURGERS': (B + '0a61ff2824ed3a1c1d411af8ca5f1ed2', 'menu/leaflet/pics/beef-patty-sub.webp', False),
    'DONER BAGUETTES': (B + '4f263b3d2a97fb918b70b284c27077ed', 'menu/leaflet/pics/doner-meat.jpg', True),
    'DONER PLATTERS': (B + '5fb52408f739d1ce9f4a87373263aaef', 'menu/leaflet/pics/doner-platter.webp', False),
    'SHAWARMA': (B + '66d48e672f49d5429674a61783e2bcab', 'menu/leaflet/pics/shawarma-wraps.webp', False),
    'HOT DOGS': (B + '6434c4c025150602f02205907f98fab2', 'menu/leaflet/pics/salami-sub.webp', False),
}
ASSETS = {LOGO[len(B):]: 'menu/a4/logo.png', PHOTO[len(B):]: 'menu/leaflet/photo.jpg', **{u[len(B):]: p for u, p, _ in PICS.values()}}
PHONE = '020 8259 4026'
ADDRESS = '864 High Road, London N12 9RH'
# the offer: the shop's loyalty card, word for word (Ryan's photo, 26 Nov 2026 16:05)
OFFER = {'title': 'LOYALTY CARD · DAILY REWARDS', 'lines': ['£10 = 1 STAMP · £20+ = 2 STAMPS · ONE ORDER PER DAY'], 'big': '5 STAMPS · 1 FREE SHAWARMA'}
COLS = [['STARTERS & SIDES', 'ZAPATA SPECIALS', 'SANDWICHES', 'BURGERS', 'DONER BAGUETTES'], ['DONER PLATTERS', 'SHAWARMA', 'HOT DOGS']]   # 13 Dec 2026: Zapata Specials (and Doner to the left, to fit)

CSS = BAR_CSS + f"""
body{{margin:0}}
.h{{padding:4px 8px 3px;margin:0 0 2px}}
.r{{display:flex;align-items:center;gap:6px;border-bottom:1px solid {RULE};padding:2px 0}}
.t{{flex:1;min-width:0;font:900 12px/1.1 'Barlow Condensed';text-transform:uppercase;color:{INK};-webkit-text-stroke:.3px {INK}}}
.f{{font:900 11px/1.15 Vazirmatn;color:{BROWN};direction:rtl;white-space:nowrap;-webkit-text-stroke:.45px {BROWN}}}
.p{{flex:0 0 auto;min-width:36px;text-align:right;font:800 13px/1 'Barlow Condensed';color:{INK};white-space:nowrap}}
.s{{display:flex;justify-content:space-between;align-items:baseline;gap:6px;border-bottom:1px solid {RULE};padding:2px 0}}
.s span{{font:900 12px 'Barlow Condensed';-webkit-text-stroke:.3px {INK};color:{INK};text-transform:uppercase}}
.s em{{font:900 11px Vazirmatn;-webkit-text-stroke:.4px {BROWN};color:{BROWN};font-style:normal;direction:rtl}}
.s strong{{font:800 13px 'Barlow Condensed';color:{INK}}}
.dn{{display:inline-block;width:17px;color:{INK};font-weight:800}}
.sec{{position:relative;margin-top:40px}}
.sec.np{{margin-top:10px}}
.ph{{position:absolute;right:4px;bottom:calc(100% - 3px);height:40px;max-width:60%;object-fit:contain;object-position:right bottom;filter:drop-shadow(0 2px 2px rgba(0,0,0,.4))}}
.ph.fr{{width:66px;height:40px;object-fit:cover;object-position:center;border:2px solid #fff;border-radius:7px;box-sizing:border-box;filter:none;box-shadow:0 2px 4px rgba(0,0,0,.4)}}
.pg{{}}"""


def scss(k):
    return re.sub(r'(\d+(?:\.\d+)?)px', lambda m: f'{float(m.group(1)) * k:.2f}px' if float(m.group(1)) > 2 else m.group(0), CSS)


def row(x):
    pr = e(x['price']).replace(' · ', '<br>')
    return (f'<div class="r"><span class="n">{x["n"]}</span><span class="t">{e(x["en"])}</span>'
            f'<span class="f">{e(x["fa"])}</span><span class="p">{pr}</span></div>')


def sec(t):
    fa, its = secs[t]
    url, _, framed = PICS.get(t, (None, None, False))   # Zapata Specials (13 Dec 2026): no photo of its own yet
    ph = f'<img class="ph{" fr" if framed else ""}" src="{url}" alt="">' if url else ''
    return f'<div class="sec"><div class="h"><b>{e(t)}</b><i>{e(fa)}</i></div>{ph}' + ''.join(row(x) for x in its) + '</div>'


def foot(inner, h):
    return f'<div class="foot" style="position: absolute; left: 0; right: 0; bottom: 0; height: {h}px; background: {INK}; box-sizing: border-box; padding: 0 22px; display: flex; align-items: center">{inner}</div>'


def page(title, inner, k, pad):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800;900&amp;family=Barlow:wght@400;500;600&amp;family=Vazirmatn:wght@400;500;600;700;800;900&amp;display=swap" rel="stylesheet">
<style>
{scss(k)}
</style>
</helmet>
<div style="width: {W}px; height: {H}px; box-sizing: border-box; background: {ORANGE}; position: relative; overflow: hidden; padding: {pad}; display: flex; flex-direction: column; color: {INK}" class="pg">
{inner}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{W},"height":{H}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''


FH = 70   # the black bar along the bottom of the front: address and phone
offer = (f'<div style="margin-top: 14px; background: {INK}; color: {ORANGE}; border-radius: 12px; padding: 12px 14px 14px; text-align: center">'
         f'<div style="font: 800 25px/1.1 \'Barlow Condensed\', sans-serif; letter-spacing: 1.5px">{e(OFFER["title"])}</div>'
         + ''.join(f'<div style="font: 700 17px/1.3 \'Barlow Condensed\', sans-serif; margin-top: 5px; color: #fff">{e(l)}</div>' for l in OFFER['lines'])
         + f'<div style="font: 800 27px/1.1 \'Barlow Condensed\', sans-serif; margin-top: 9px; color: {INK}; background: {ORANGE}; border-radius: 8px; padding: 5px 16px 4px; display: inline-block">{e(OFFER["big"])}</div></div>')
front = (f'''<img src="{LOGO}" alt="Ajdar Zapata Sandwich" style="width: 270px; height: 131px; object-fit: contain; align-self: center">
<div style="margin-top: 10px; height: 372px; border-radius: 14px; overflow: hidden; border: 4px solid {INK}; box-sizing: border-box; flex: 0 0 auto">
<img src="{PHOTO}" alt="Ajdar Zapata food" style="width: 100%; height: 100%; object-fit: cover; object-position: 50% 60%; display: block"></div>
<div style="font: 400 8px/1 Barlow, sans-serif; color: {BROWN}; margin-top: 3px; text-align: right">Food images are illustrative.</div>
{offer}'''
         + foot(f'''<div style="flex: 1; text-align: center">
<div style="font: 600 15px/1.3 Barlow, sans-serif; color: #fff">{ADDRESS}</div>
<div style="font: 800 31px/1.05 'Barlow Condensed', sans-serif; color: {ORANGE}; letter-spacing: .5px">{PHONE}</div></div>''', FH))

sauces = ''.join(f'<div class="s"><span>{e(a)}</span><em>{e(b)}</em></div>' for a, b in SAUCES)
drinks = ''.join(f'<div class="s"><span><b class="dn">{n}</b>{e(a)} <em>{e(b)}</em></span><strong>{p}</strong></div>' for n, a, b, p in DRINKS)
col = lambda ts, extra='': '<div>' + ''.join(sec(t) for t in ts) + extra + '</div>'
back = ('<div style="display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); column-gap: 14px; align-items: start">'
        + col(COLS[0])
        + col(COLS[1], f'<div class="sec np"><div class="h"><b>SAUCE SELECTION</b><i>انتخاب سس</i></div>{sauces}</div>'
                       f'<div class="sec np"><div class="h"><b>DRINKS</b><i>نوشیدنی‌ها</i></div>{drinks}</div>')
        + '</div>')

os.makedirs('menu/leaflet', exist_ok=True)
open('menu/leaflet/Main.dc.html', 'w').write(page('Ajdar Zapata Leaflet – front', front, float(os.environ.get('K1', '1')), f'16px 22px {FH + 10}px'))
open('menu/leaflet/Back.dc.html', 'w').write(page('Ajdar Zapata Leaflet – back (menu)', back, float(os.environ.get('K2', '0.8')), '0 14px 10px'))
json.dump(ASSETS, open('menu/leaflet/assets.json', 'w'), indent=1)
print('wrote menu/leaflet/Main.dc.html, Back.dc.html')
