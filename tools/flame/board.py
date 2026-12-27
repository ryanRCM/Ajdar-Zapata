"""The black flame menu board (Ryan, 21 Dec 2026: "black background but Zapata style with flames", after a video of
another shop's board; "the og font just the background":
the lettering is the yellow board's own, Bebas Neue, Barlow Semi Condensed and Vazirmatn). Every word and price comes from tools/make-menu.py. Writes tools/flame/half-1.html, half-2.html:
the words and photos on a see-through page; tools/flame/film.py puts the fire behind them.
    python3 tools/flame/board.py"""
import html, runpy, pathlib, sys
D = runpy.run_path('tools/make-menu.py')
SEC = {s[0]: s for p in D['PAGES'] for s in p[2]}
e = html.escape
OUT = pathlib.Path('tools/flame')
P2 = '../../site/monitor-2/photo-%s.webp'
# columns per TV: (width share, [sections])
HALVES = {1: [(540, ['STARTERS & SIDES', 'LOGO']), (690, ['ZAPATA SPECIALS']), (620, ['SANDWICHES', 'BURGERS'])],
          2: [(610, ['DONER BAGUETTES', 'DONER PLATTERS']), (755, ['SHAWARMA', 'HOT DOGS']), (485, ['SAUCE SELECTION', 'DRINKS', 'NOTE'])]}
# photos standing on the heading line: (file, height in px, css)
PICS = {'STARTERS & SIDES': [('pics/fries.png', 86, '')], 'ZAPATA SPECIALS': [('pics/man.png', 106, 'man')],
        'SANDWICHES': [(P2 % 'beef-salami-baguette', 82, '')], 'BURGERS': [('pics/burger.png', 90, 'crop')],
        'DONER BAGUETTES': [('pics/doner.png', 88, '')], 'DONER PLATTERS': [('pics/platter.png', 84, '')],
        'SHAWARMA': [('pics/wraps.png', 96, '')], 'HOT DOGS': [(P2 % 'salami-sub', 78, '')],
        'SAUCE SELECTION': [], 'DRINKS': []}
LABEL = {'STARTERS & SIDES': 'STARTERS & SIDES'}
# Shown in a second section on the TVs too (Ryan, 27 Dec 2026: "Add this to monitor immediately 33 hot dog £11.50
# هات داگ زاپاتا"): 33 Zapata Hot Dog also with the hot dogs, in number order; it stays in Zapata Specials. Same
# words and price, taken from the list.
ALSO = {'HOT DOGS': [33]}
ITEMS = {x['n']: x for s in SEC.values() if isinstance(s[2], list) for x in s[2]}

def price(p):
    if p.startswith('M '):
        m, l = [v.split(' ')[1] for v in p.split(' · ')]
        return f'<span class="p ml"><i>M</i>{e(m)}</span><span class="p ml"><i>L</i>{e(l)}</span>'
    return f'<span class="p">{e(p)}</span>'

def row(x):
    name = x['en'].upper(); tag = ''
    if ' · ' in name: name, t = name.split(' · '); tag = f'<span class="pill">{e(t)}</span>'
    d = f'<div class="d">{e(x["den"])}</div>' if x['den'] else ''
    d += f'<div class="dfa" dir="rtl">{e(x["dfa"])}</div>' if x['dfa'] else ''
    return (f'<div class="r"><span class="n">{x["n"]}</span><div class="b"><span class="t">{e(name)}{tag}</span>'
            f'<span class="f" dir="rtl">{e(x["fa"])}</span></div><span class="pr">{price(x["price"])}</span>{d}</div>')

def note():
    # the same words as every other menu, taken from make-menu.py's own notice
    h = D['section'](SEC['SAUCE SELECTION'])
    return '<div class="sec note" id="note">' + h[h.index('<div class="allergy">'):].removesuffix('</div>') + '</div>'

def sec(t):
    if t == 'NOTE': return note()
    if t == 'LOGO': return '<div class="brand"><img src="../../site/monitor-2/logo-big.webp"><img src="pics/corn.png"></div>'
    title, fa, items = SEC[t]
    pics = ''.join(f'<span class="ph {c}" style="--h:{h}"><img src="{s}"></span>' for s, h, c in PICS[t])
    h = f'<div class="h"><span class="ht">{e(title)}</span><span class="pics">{pics}</span><span class="hf" dir="rtl">{e(fa)}</span></div>'
    if items == 'SAUCES':
        h += ''.join(f'<div class="s"><span class="t">{e(a.upper())}</span><span class="f" dir="rtl">{e(b)}</span></div>' for a, b in D['SAUCES'])
    elif items == 'DRINKS':
        h += ''.join(f'<div class="k"><span class="n">{n}</span><span class="t">{e(a.upper())}</span><span class="f" dir="rtl">{e(b)}</span><span class="p">{p}</span></div>' for n, a, b, p in D['DRINKS'])
    else:
        have = {x['n'] for x in items}
        items = sorted(list(items) + [ITEMS[n] for n in ALSO.get(t, []) if n in ITEMS and n not in have], key=lambda x: x['n'])
        h += ''.join(row(x) for x in items)
    cls = {'ZAPATA SPECIALS': ' zap', 'SAUCE SELECTION': ' side', 'DRINKS': ' side'}.get(t, '')
    return f'<div class="sec{cls}">{h}</div>'

CSS = '''
*{box-sizing:border-box;margin:0;padding:0} html,body{width:1920px;height:1080px;overflow:hidden;background:transparent}
body{font-family:'Barlow Semi Condensed';color:#fff4e2;--k:.74}
.cols{position:absolute;left:22px;right:22px;top:10px;height:1008px;display:flex;gap:34px}
.col{display:flex;flex-direction:column;justify-content:space-between;min-width:0;height:100%}
.sec{width:100%}
.h{display:flex;align-items:flex-end;justify-content:space-between;gap:10px;border-bottom:3px solid #ff7a14;padding-bottom:calc(9px*var(--k));margin-bottom:calc(3px*var(--k));position:relative}
.ht{font:400 calc(54px*var(--k))/1 'Bebas Neue';color:#ff8a1c;white-space:nowrap;letter-spacing:calc(3px*var(--k));-webkit-text-stroke:1px currentColor}
.hf{font:900 calc(34px*var(--k))/1.15 'Vazirmatn';color:#ffb24d;white-space:nowrap}
.pics{flex:1;display:flex;justify-content:center;align-items:flex-end;gap:8px;margin-bottom:calc(-9px*var(--k));min-width:0}
.ph{flex:0 1 auto;min-width:0;height:calc(1px*var(--h));display:block;overflow:hidden} .ph img{height:100%;max-width:100%;object-fit:contain;object-position:50% 100%;display:block}
.ph.crop{flex:none} .ph.crop img{height:113%;max-width:none}
.r{display:grid;grid-template-columns:calc(48px*var(--k)) minmax(0,1fr) auto;column-gap:calc(16px*var(--k));align-items:center;padding:calc(5px*var(--k)) 0 calc(6px*var(--k));border-bottom:1.5px solid rgba(255,140,40,.26)}
.r:last-child,.s:last-child,.k:last-child{border-bottom:0}
.r>.n{grid-row:1/span 3;align-self:center} .d,.dfa{grid-column:2/-1}
.b{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:space-between;column-gap:14px;min-width:0} .b>.f{margin-left:auto}
.n{width:calc(48px*var(--k));height:calc(48px*var(--k));border-radius:calc(10px*var(--k));background:linear-gradient(#ff5a12,#d81c0a);color:#fff;font:400 calc(30px*var(--k))/calc(50px*var(--k)) 'Bebas Neue';text-align:center}
.t{font:400 calc(46px*var(--k))/1 'Bebas Neue';letter-spacing:.6px;-webkit-text-stroke:.7px #fff4e2;white-space:nowrap;color:#fffaf0}
.pill{display:inline-block;vertical-align:middle;margin:-5px 0 0 10px;border:2px solid #ff8a1c;color:#ffb24d;border-radius:99px;font:700 calc(18px*var(--k))/1 'Barlow Semi Condensed';letter-spacing:1px;padding:3px 9px 4px;-webkit-text-stroke:0}
.f{font:900 calc(32px*var(--k))/1.25 'Vazirmatn';color:#ffb24d;white-space:nowrap}
.pr{display:flex;gap:10px;justify-content:flex-end}
.p{font:400 calc(55px*var(--k))/1 'Bebas Neue';color:#ffd21f;-webkit-text-stroke:.9px #ffd21f;letter-spacing:.6px;min-width:calc(130px*var(--k));text-align:right;white-space:nowrap}
.p.ml{font-size:calc(46px*var(--k));min-width:0} .ml i{font:800 calc(20px*var(--k))/1 'Barlow Semi Condensed';-webkit-text-stroke:0;background:#d81c0a;color:#fff;border-radius:4px;padding:2px 5px 3px;margin-right:5px;vertical-align:calc(9px*var(--k))}
.d{font:700 calc(25.5px*var(--k))/1.18 'Barlow Semi Condensed';color:#f4e6d0;letter-spacing:.2px;margin-top:2px;text-wrap:pretty}
.dfa{font:700 calc(23.5px*var(--k))/1.35 'Vazirmatn';color:#f4e6d0;text-align:right;text-wrap:pretty}
.zap .h{border:0;border-radius:10px;background:linear-gradient(90deg,#e8330c,#ff8a14);padding:calc(9px*var(--k)) calc(16px*var(--k))} .zap .ht{color:#fff;font-size:calc(60px*var(--k));padding:4px 0 0} .zap .hf{color:#fff}
.zap .h{margin-top:38px;height:60px;align-items:center} .zap .pics{align-items:flex-end;align-self:flex-end;margin-bottom:-1px} .zap .ph{overflow:visible} .zap .ph img{filter:drop-shadow(0 0 6px rgba(0,0,0,.55))}
.brand{height:var(--brand,132px);display:flex;justify-content:space-around;align-items:center} .brand img{height:100%;min-width:0;object-fit:contain}
.side .ht{font-size:calc(43px*var(--k))} .side .hf{font-size:calc(31px*var(--k))}
.s{display:flex;align-items:center;justify-content:space-between;padding:calc(4.5px*var(--k)) 0;border-bottom:1.5px solid rgba(255,140,40,.26)}
.s .t,.k .t{font-size:calc(36px*var(--k));-webkit-text-stroke:.5px #fff4e2} .s .f{font-size:calc(28px*var(--k))}
.k{display:grid;grid-template-columns:calc(38px*var(--k)) 1fr auto auto;column-gap:calc(13px*var(--k));align-items:center;padding:calc(4.5px*var(--k)) 0;border-bottom:1.5px solid rgba(255,140,40,.26)}
.k .n{width:calc(38px*var(--k));height:calc(38px*var(--k));font-size:calc(24px*var(--k));line-height:calc(40px*var(--k));border-radius:6px} .k .f{font-size:calc(26px*var(--k))} .k .p{font-size:calc(41px*var(--k));min-width:calc(92px*var(--k))}
.note{border:2.5px solid #ff7a14;border-radius:10px;background:rgba(8,4,2,.82);padding:calc(13px*var(--k)) calc(18px*var(--k))}
.allergy{font:700 calc(27px*var(--k))/1.22 'Barlow Semi Condensed';color:#fff4e2} .allergy br{display:none} .allergy b{display:block;font:400 calc(36px*var(--k))/1.1 'Bebas Neue';letter-spacing:1px;color:#ffd21f}
.afa{font:700 calc(24px*var(--k))/1.42 'Vazirmatn';margin-top:calc(6px*var(--k));text-align:right} .afa b{font:900 calc(28px*var(--k))/1.3 'Vazirmatn';letter-spacing:0}
'''
# the largest text that fits: window.fit(k) says how much room each column has left at size k
JS = '''window.fit=(k,ws)=>{if(ws)document.querySelectorAll('.col').forEach((c,i)=>c.style.flex=ws[i]+' 1 0');document.body.style.setProperty('--k',k);return [...document.querySelectorAll('.col')].map(c=>{
 const used=[...c.children].reduce((s,x)=>s+x.offsetHeight+parseFloat(getComputedStyle(x).marginTop),0)+(c.children.length-1)*16;
 const wide=[...c.querySelectorAll('.r,.s,.k,.h,.b')].some(x=>x.scrollWidth>x.clientWidth+1);return {left:Math.round(c.clientHeight-used),wide}})}'''
for h, cols in HALVES.items():
    tot = sum(c[0] for c in cols)
    body = ''.join(f'<div class="col" style="flex:{w} 1 0">{"".join(sec(t) for t in ts)}</div>' for w, ts in cols)
    (OUT / f'half-{h}.html').write_text(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><div class="cols">{body}</div><script>{JS}</script>')
print('wrote both halves')
