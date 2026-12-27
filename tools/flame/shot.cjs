// the words and photos of each TV, see-through, at the largest text size that fits both: words-1.png, words-2.png
const { chromium } = require('playwright'), path = require('path');
(async () => {
  const b = await chromium.launch(), pages = [];
  for (const h of [1, 2]) { const p = await b.newPage({ viewport: { width: 1920, height: 1080 } }); await p.goto('file://' + path.join(__dirname, `half-${h}.html`)); await p.evaluate(() => document.fonts.ready); pages.push(p); }
  const at = [];
  for (const [i, p] of pages.entries()) at.push(await p.evaluate(half => {
    let best = { k: 0 };   // every split of the width, the one that lets the text be largest
    // right TV: wider range since 27 Dec 2026 (33 also under Hot Dogs: the middle column needs the width, the Doner column has the room)
    const G = half ? [[470, 660], [720, 960]] : [[500, 570], [650, 720]];
    for (let a = G[0][0]; a <= G[0][1]; a += 10) for (let b = G[1][0]; b <= G[1][1]; b += 10) {
      const ws = [a, b, 1808 - a - b];
      let k = best.k + .002; while (k < 1 && window.fit(k, ws).every(x => x.left >= 0 && !x.wide)) { best = { k, ws }; k += .002; }
    }
    best.left = window.fit(best.k, best.ws).map(x => x.left); return best; }, i));
  console.log(JSON.stringify(at)); const best = Math.min(...at.map(x => x.k));   // both TVs at one text size
  for (let i = 0; i < 2; i++) { await pages[i].evaluate(([k, ws]) => window.fit(k, ws), [best, at[i].ws]); await pages[i].waitForTimeout(200); await pages[i].screenshot({ path: path.join(process.argv[2], `words-${i + 1}.png`), omitBackground: true }); }
  await b.close();
})();
