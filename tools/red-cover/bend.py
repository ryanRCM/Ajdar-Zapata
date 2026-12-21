"""Persian lettering bent along a circle as one clean shape, so the joined letters stay joined.
path(text, cx, top, rad, size) -> an SVG path: the text centred on cx, its baseline touching y = top at the middle of the arc."""
import math, os
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
FONT = os.path.expanduser('~/.fonts/vazirmatn-arabic-900.ttf')   # HANDOFF.md, "Building in a Claude sandbox"
if not os.path.exists(FONT): FONT = os.path.expanduser('~/.fonts/vazirmatn-900.ttf')
def path(text, cx, top, rad, size, off=0):
    tt = TTFont(FONT); gs = tt.getGlyphSet(); order = tt.getGlyphOrder(); k = size / tt['head'].unitsPerEm
    face = hb.Face(hb.Blob.from_file_path(FONT)); font = hb.Font(face); buf = hb.Buffer(); buf.add_str(text)
    buf.direction, buf.script, buf.language = 'rtl', 'Arab', 'fa'; hb.shape(font, buf)
    assert all(ord(c) in tt.getBestCmap() or c == ' ' for c in text), 'a letter is missing from the font'
    if ' ' in text:                        # the Arabic-only font file has no space of its own
        words = [path(w, 0, 0, 1e9, size)[1] for w in reversed(text.split(' '))]; gap = size * .27; tot = sum(words) + gap * (len(words) - 1); x = off - tot / 2; d = ''
        for w, wd in zip(reversed(text.split(' ')), words): d += path(w, cx, top, rad, size, x + wd / 2)[0]; x += wd + gap
        return d, tot
    width = sum(p.x_advance for p in buf.glyph_positions) * k; x = off - width / 2; out = []
    def at(px, py):
        a = px / rad; r = rad + py; return f'{cx + r * math.sin(a):.2f},{top + rad - r * math.cos(a):.2f}'
    for i, p in zip(buf.glyph_infos, buf.glyph_positions):
        pen = DecomposingRecordingPen(gs); gs[order[i.codepoint]].draw(pen); ox, oy = x + p.x_offset * k, p.y_offset * k; cur = None; st = None
        P = lambda q: (ox + q[0] * k, oy + q[1] * k)
        for op, pts in pen.value:
            if op == 'moveTo': cur = st = P(pts[0]); out.append('M' + at(*cur))
            elif op == 'lineTo':
                e = P(pts[0]); n = max(1, int(math.hypot(e[0] - cur[0], e[1] - cur[1]) / 1.5))
                out += ['L' + at(cur[0] + (e[0] - cur[0]) * j / n, cur[1] + (e[1] - cur[1]) * j / n) for j in range(1, n + 1)]; cur = e
            elif op in ('qCurveTo', 'curveTo'):
                if op == 'qCurveTo':
                    q = [P(a) for a in pts if a is not None]
                    if pts[-1] is None: q.append(((q[0][0] + q[-1][0]) / 2, (q[0][1] + q[-1][1]) / 2)); cur = cur or q[-1]
                    segs = []
                    for j in range(len(q) - 1): segs.append((q[j], q[j + 1] if j == len(q) - 2 else ((q[j][0] + q[j + 1][0]) / 2, (q[j][1] + q[j + 1][1]) / 2)))
                    for c, e in segs:
                        out.append('Q' + at(*c) + ' ' + at(*e)); cur = e
                else:
                    a, b, c = map(P, pts); out.append('C' + at(*a) + ' ' + at(*b) + ' ' + at(*c)); cur = c
            elif op in ('closePath', 'endPath'): out.append('Z')
        x += p.x_advance * k
    return ''.join(out), width
