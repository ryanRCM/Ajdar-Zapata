// The black leaflet in the look of Ryan's cover (menu/alt/leaflet.html, made by tools/alt-leaflet.py) to PDF:
//   node tools/alt-pdf.cjs leaflet  ->  menu/Ajdar_Zapata_Leaflet_A5_Black_print_A4.pdf (two leaflets on each A4 sheet:
//                                       print both sides, flip on the short edge, cut in half) and
//                                       menu/Ajdar_Zapata_Leaflet_A5_Black.pdf (the two A5 sides)
// First it finds the biggest text size (--k) at which the back fits (nothing past the frame, nothing off a line), the
// same in both columns; a column with room to spare gets it spread between its rows (--rp). Both are written back into
// the HTML. It also checks that nothing on the cover's loyalty card or in the address line runs out of its box.
// Fonts: Rye, Roboto Slab, Barlow (Condensed), Vazirmatn (Google Fonts; in a Claude sandbox install them locally,
// HANDOFF.md).
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const KIND = { leaflet: { html: 'menu/alt/leaflet.html', mm: ['148mm', '210mm'], vp: [559, 794], box: 'col', out: 'menu/Ajdar_Zapata_Leaflet_A5_Black.pdf',
  print: 'menu/Ajdar_Zapata_Leaflet_A5_Black_print_A4.pdf' } }[process.argv[2] || 'leaflet'];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: KIND.vp[0], height: KIND.vp[1] } });
  await p.goto('file://' + path.resolve(KIND.html), { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  const fonts = await p.evaluate(() => ['400 20px Rye', '800 15px "Roboto Slab"', '800 12px "Barlow Condensed"', '600 11px Barlow', '900 14px Vazirmatn'].map(f => document.fonts.check(f)));
  const look = (k, rp) => p.evaluate(([k, rp, box]) => { document.documentElement.style.setProperty('--k', k);
    return [...document.querySelectorAll('.' + box)].map((c, i) => { c.style.setProperty('--rp', (rp ? rp[i] : 0) + 'px');
      const kids = [...c.children], used = kids.reduce((s, x) => s + x.getBoundingClientRect().height, 0) + (parseFloat(getComputedStyle(c).rowGap) || 0) * (kids.length - 1);
      const wide = [...c.querySelectorAll('.l1, .r, .s, .two, .al, .h')].filter(el => el.scrollWidth > el.clientWidth + 0.5).length;
      return { spare: c.clientHeight - used, over: c.scrollHeight - c.clientHeight, wide, rows: c.querySelectorAll('.r, .s').length }; }); }, [k, rp, KIND.box]);
  let lo = 0.6, hi = 1.5;
  for (let i = 0; i < 16; i++) { const mid = (lo + hi) / 2, r = await look(mid); if (r.every(x => x.over <= 1 && x.spare >= 0 && !x.wide)) lo = mid; else hi = mid; }
  const k = Math.floor(lo * 100) / 100; let r = await look(k);
  // a page with room to spare: most of it to its pictures (if it has any, up to 60px more), the rest between its rows
  const hx = await p.evaluate(([box, spare]) => [...document.querySelectorAll('.' + box)].map((c, i) => c.querySelector('.hero') && spare[i] > 24 ? Math.min(60, Math.floor((spare[i] - 8) * 0.75)) : 0), [KIND.box, r.map(x => x.spare)]);
  await p.evaluate(([box, hx]) => [...document.querySelectorAll('.' + box)].forEach((c, i) => c.style.setProperty('--hx', hx[i] + 'px')), [KIND.box, hx]);
  r = await look(k);
  const rp = r.map(x => Math.max(0, Math.floor(x.spare * 2 / 3 / (2 * x.rows) * 10) / 10)); r = await look(k, rp);
  // the front of the leaflet: nothing of the offer or the address line runs out of its box
  const front = await p.evaluate(() => [...document.querySelectorAll('.front .lci, .front .r1, .front .r3, .addr')].map(el => ({ c: el.className, ok: el.scrollWidth <= el.clientWidth + 1 && el.scrollHeight <= el.clientHeight + 1 })));
  let ok = fonts.every(Boolean);
  front.forEach(f => { ok = ok && f.ok; console.log(`${f.ok ? '✅' : '❌'} ${f.c} fits`); });
  r.forEach((x, i) => { const good = x.over <= 1 && x.spare >= 0 && !x.wide; ok = ok && good;
    console.log(`${good ? '✅' : '❌'} ${KIND.box} ${i + 1}: ${Math.round(x.spare)}px to spare, ${x.wide} lines too wide, pictures +${hx[i]}px, rows +${rp[i]}px`); });
  console.log(`text size ${k}${fonts.every(Boolean) ? '' : ' · FONTS MISSING ' + fonts}`);
  let s = fs.readFileSync(KIND.html, 'utf8').replace(/:root \{ --k: [\d.]+ \}/, `:root { --k: ${k} }`); let n = 0;
  s = s.replace(new RegExp(`<div class="${KIND.box}"(?: style="[^"]*")?>`, 'g'), () => `<div class="${KIND.box}" style="--rp:${rp[n]}px;--hx:${hx[n++]}px">`); fs.writeFileSync(KIND.html, s);
  const tmp = path.resolve(`tools/.alt-${process.argv[2] || 'leaflet'}.pdf`); await p.pdf({ path: tmp, width: KIND.mm[0], height: KIND.mm[1], printBackground: true }); await b.close();
  fs.copyFileSync(tmp, KIND.out);
  if (KIND.print) { require('child_process').execFileSync('python3', ['tools/alt_look.py', 'impose', KIND.out, KIND.print]); console.log('wrote ' + KIND.print); }
  console.log('wrote ' + KIND.out); process.exit(ok ? 0 : 1); })();
