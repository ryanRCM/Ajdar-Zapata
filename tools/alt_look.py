"""The look of Ryan's cover (menu/Ajdar_Zapata_Menu_Cover.pdf, 4 Dec 2026), for tools/alt-leaflet.py (the A5 leaflet
in this look, and anything else made in it later): its colours, its picture, its own frame cut out of the picture, the
picture inside the frame alone, a label like its "GIANT DONER" ones, and impose() for printing A5 on A4.

The cover is one picture (1054 x 1492 px) placed on an A4 page filled with #070605, 9 pt in from the sides and
12.36 pt from the top and bottom; every page in this look places its picture or frame the same way (place()).
"""
import os, subprocess, tempfile

COVER = 'menu/Ajdar_Zapata_Menu_Cover.pdf'
PICTURE = 'menu/alt/cover.png'              # the cover's picture, as it is in the PDF
IW, IH = 1054, 1492
ORANGE, DEEP, LABEL, CREAM, INK, PAGE = '#F98A03', '#FB6D03', '#F79402', '#FAEBD8', '#030100', '#070605'   # sampled from the cover
SOFT = '#EADCC8'
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Rye&family=Roboto+Slab:wght@800;900'
         '&family=Barlow:wght@600&family=Barlow+Condensed:wght@700;800;900&family=Vazirmatn:wght@700;900&display=swap" rel="stylesheet">')


def place(w_mm):
    """Where the cover's picture goes on a page w_mm wide (A4 210, A5 148), in CSS px: (left, top, width, height, scale).
    As on the cover: 9 / 595.28 of the width in from the sides, centred top to bottom."""
    pw, ph = w_mm / 25.4 * 96, {210: 297, 148: 210}[w_mm] / 25.4 * 96
    w = pw * 577.2756 / 595.2756; s = w / IW; h = IH * s
    return round((pw - w) / 2, 3), round((ph - h) / 2, 3), round(w, 3), round(h, 3), s


def picture():
    if os.path.exists(PICTURE) and os.path.getmtime(PICTURE) >= os.path.getmtime(COVER): return
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(['pdfimages', '-png', COVER, os.path.join(d, 'c')], check=True)
        os.replace(os.path.join(d, 'c-000.png'), PICTURE)


def frame(out, address_rule=True):
    """The cover's frame alone: its picture with everything inside the frame turned black. Measured on the cover of
    4 Dec 2026 (1054 x 1492): the three side lines end at x 62 / start at 992 (the doner's and the burger's glow reach
    x 63-66 / 987-990, so the cut is exactly there), the corner scrolls reach x 66 down to y 210 and from y 1285, the
    top line ends at y 67, the corner diamonds reach x 93, y 92 (from y 1383 at the bottom); the rule over the address
    is at y 1328-1334 (address_rule), the one under it at 1396-1404."""
    picture()
    if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(PICTURE): return
    import numpy as np
    from PIL import Image
    a = np.asarray(Image.open(PICTURE).convert('RGB')).astype(np.float32); H, W = a.shape[:2]
    m = np.zeros((H, W), np.uint8)
    m[:, :63] = m[:, 991:] = 255                                                  # the side lines and their ornaments
    m[:210, :67] = m[:210, W - 66:] = m[1285:, :67] = m[1285:, W - 66:] = 255     # the corner scrolls
    m[:72] = 255                                                                  # the top lines and the top diamond
    m[:93, :235] = m[:93, W - 235:] = 255                                         # top corners
    m[1383:, :235] = m[1383:, W - 235:] = 255                                     # bottom corners
    if address_rule: m[1326:1338] = 255                                           # the rule over the address
    m[1395:] = 255                                                                # the rule under it and the bottom ornaments
    out_a = a * (m.astype(np.float32)[..., None] / 255)                           # a hard cut: every edge of it falls on black
    Image.fromarray(out_a.clip(0, 255).astype(np.uint8)).resize((W * 2, H * 2), Image.LANCZOS).save(out, optimize=True)


INSIDE = (67, 72, 987, 1326)    # the picture inside the frame, above the rule over the address (picture px)


def inside(out):
    """The cover's picture inside its frame (INSIDE): the title, the sombrero man, MENU, the food and the rays, without
    the frame (the two top corner diamonds that reach into it are blacked out), fading to nothing at the bottom and the
    sides, so it can be shown a little smaller inside the frame with room under it (Ryan, 4 Dec 2026: the loyalty card on
    the cover)."""
    picture()
    if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(PICTURE): return
    import numpy as np
    from PIL import Image
    x0, y0, x1, y1 = INSIDE
    a = np.asarray(Image.open(PICTURE).convert('RGB'))[y0:y1, x0:x1].copy()
    a[:93 - y0, :93 - x0] = 0; a[:93 - y0, 961 - x0:] = 0                       # the top corner diamonds
    h, w = a.shape[:2]
    alpha = np.ones((h, w), np.float32)
    ramp = lambda n: np.linspace(0, 1, n, dtype=np.float32)
    alpha[-32:] *= ramp(32)[::-1][:, None]                                         # fade out at the bottom, under the corn's label
    alpha[:, :28] *= ramp(28)[None, :]; alpha[:, -28:] *= ramp(28)[::-1][None, :]  # and at the sides
    Image.fromarray(np.dstack([a, (alpha * 255).astype(np.uint8)])).save(out, optimize=True)


def plate(w, h=34, r=9, edge=2.6, fill='#0b0603', stroke=ORANGE):
    """A label like the cover's ("GIANT DONER"): black, orange double edge, scooped corners (or any fill and edge)."""
    def path(i, r):
        x0, y0, x1, y1 = i, i, w - i, h - i
        return (f'M{x0 + r},{y0} H{x1 - r} A{r},{r} 0 0 0 {x1},{y0 + r} V{y1 - r} A{r},{r} 0 0 0 {x1 - r},{y1} '
                f'H{x0 + r} A{r},{r} 0 0 0 {x0},{y1 - r} V{y0 + r} A{r},{r} 0 0 0 {x0 + r},{y0} Z')
    i2 = edge + 2.6
    return (f'<svg class="pl" viewBox="0 0 {w} {h}" width="{w}" height="{h}" aria-hidden="true">'
            f'<path d="{path(edge / 2 + .1, r)}" fill="{fill}" stroke="{stroke}" stroke-width="{edge}"/>'
            f'<path d="{path(i2, max(r - i2 + 2, 3))}" fill="none" stroke="{stroke}" stroke-width="1"/></svg>')


def impose(src, out):
    """The A5 pages of src on A4 sheets (landscape, two side by side), to print on both sides, flipping on the short edge.
    Two pages (a leaflet): each side twice, [1|1] and on its back [2|2], so each sheet is cut in half into two leaflets.
    Eight pages (a booklet): in the order a printer prints them, sheet 1 [8|1] and [2|7], sheet 2 [6|3] and [4|5]; put
    sheet 2 inside sheet 1, fold, staple."""
    from pypdf import PdfReader, PdfWriter, Transformation, PageObject
    r = PdfReader(src)
    sheets = {2: ((1, 1), (2, 2)), 8: ((8, 1), (2, 7), (6, 3), (4, 5))}.get(len(r.pages))
    assert sheets, f'{src}: {len(r.pages)} pages, not 2 or 8'
    W, H = 841.89, 595.28
    pw, ph = float(r.pages[0].mediabox.width), float(r.pages[0].mediabox.height)
    w = PdfWriter()
    for a, b in sheets:
        sheet = PageObject.create_blank_page(width=W, height=H)
        for i, n in enumerate((a, b)):
            sheet.merge_transformed_page(r.pages[n - 1], Transformation().translate((W - 2 * pw) / 2 + i * pw, (H - ph) / 2))
        w.add_page(sheet)
    with open(out, 'wb') as f: w.write(f)


if __name__ == '__main__':
    import sys
    if sys.argv[1:2] == ['impose']: impose(sys.argv[2], sys.argv[3])
