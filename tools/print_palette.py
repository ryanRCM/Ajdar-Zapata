"""One colour palette for everything printed: the A4 menu (tools/a4-menu.py) and the A5 leaflet (tools/leaflet.py).
Ryan, 27 Nov 2026: the leaflet "background to be orange", and "the actual menu give it same colour palette, lock in
everything". Orange page, black ink; black bars and boxes carry orange and white.
"""
# 30 Nov 2026 (Ryan: printed it "looks brown"; "a brighter background that's a bit more contrasty", text "a bit thicker"):
# a brighter, lighter orange that prints clean (about C0 M45 Y90 K0; it was #F07C1A, which printed dull), and every word in
# pure black (no more dark brown): black on this orange is 10:1 (it was 7.6:1).
ORANGE = '#FFA024'      # the page
INK = '#000000'         # names, prices, rules, bars, number tags
BROWN = '#000000'       # Persian and ingredients: black too now (the old dark brown printed brown)
SOFT = '#FFC46E'        # Persian on the black bars
RULE = 'rgba(0,0,0,.3)'

# section heading: a black bar with orange English and soft-orange Persian; number tags black with orange figures
BAR_CSS = f""".h{{display:flex;justify-content:space-between;align-items:center;background:{INK};border-radius:5px;padding:5px 9px 4px;margin:0 0 3px}}
.h b{{font:800 19px/1 'Barlow Condensed';color:{ORANGE};letter-spacing:1.3px}}
.h i{{font:900 15px/1 Vazirmatn;color:{SOFT};font-style:normal;direction:rtl;-webkit-text-stroke:.3px {SOFT}}}
.n{{flex:0 0 18px;height:18px;border-radius:3px;background:{INK};color:{ORANGE};font:800 11px/18px 'Barlow Condensed';text-align:center}}"""
