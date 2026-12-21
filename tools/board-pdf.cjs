// The TV menu board as a PDF, to send Ryan and Mama to check (Ryan, 26 Nov 2026: "send the menu board too so we can
// make sure"). Takes the still boards the TVs show (site/tv/, so run
// tools/tv-stills.cjs first) and writes menu/Ajdar_Zapata_TV_Board.pdf: page 1 both TVs side by side (one menu across the two
// screens), pages 2 and 3 each TV full size.
//   node tools/board-pdf.cjs
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const tv = path.join(__dirname, '..', 'site', 'tv'), OUT = path.join(__dirname, '..', 'menu', 'Ajdar_Zapata_TV_Board.pdf');
(async () => {
  const show = JSON.parse(fs.readFileSync(path.join(tv, 'show.json')));   // the still boards tools/tv-stills.cjs made
  const b = await chromium.launch(), shots = [show.tv1, show.tv2].map(f => 'data:image/jpeg;base64,' + fs.readFileSync(path.join(tv, f)).toString('base64'));
  const cap = 'font:700 30px sans-serif;color:#fff;text-align:center;margin:14px 0 0';
  const html = `<!doctype html><html><head><style>@page{size:1920px 1080px;margin:0}body{margin:0;background:#111}
.pg{width:1920px;height:1080px;overflow:hidden;page-break-after:always;display:flex;align-items:center;justify-content:center}
.pg img{display:block}</style></head><body>
<div class="pg" style="gap:12px"><div><img src="${shots[0]}" style="width:950px"><p style="${cap}">LEFT TV · ajdarzapata.co.uk/tv1</p></div>
<div><img src="${shots[1]}" style="width:950px"><p style="${cap}">RIGHT TV · ajdarzapata.co.uk/tv2</p></div></div>
<div class="pg"><img src="${shots[0]}" style="width:1920px"></div><div class="pg"><img src="${shots[1]}" style="width:1920px"></div></body></html>`;
  const p = await b.newPage(); await p.setContent(html, { waitUntil: 'load' });
  await p.pdf({ path: OUT, width: '1920px', height: '1080px', printBackground: true });
  await b.close(); console.log('wrote ' + path.relative(process.cwd(), OUT));
})();
