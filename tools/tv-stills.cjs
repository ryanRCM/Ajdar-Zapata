// What the shop TVs show (/tv/), made from the menu list. Each half of the menu is the black flame board (tools/flame/,
// Ryan, 21 Dec 2026): a still picture and, over it, a 6 s film of the same board with the flames moving. Writes, in site/tv/:
// tv1.<hash>.jpg, tv2.<hash>.jpg (the still boards), film1.<hash>.mp4, film2.<hash>.mp4 (the moving ones),
// all.<hash>.jpg (the whole menu, still, for a shop TV not yet told which it is) and show.json. Each name carries
// its file's fingerprint, so a TV can never show an old copy. Re-run after any menu or design change
// (tools/check.cjs fails until you do):
//   node tools/tv-stills.cjs
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path'), crypto = require('crypto');
const inputsHash = require('./tv-inputs.cjs');
const root = path.join(__dirname, '..', 'site'), out = path.join(root, 'tv');
const types = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.json': 'application/json' };
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split('?')[0]);
  if (p === '/api/screen') { res.writeHead(200, { 'content-type': 'application/json' }); return res.end('{}'); }
  if (p.endsWith('/')) p += 'index.html';
  const f = path.join(root, p);
  if (!f.startsWith(root) || !fs.existsSync(f)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' });
  if (req.method === 'HEAD') return res.end();
  fs.createReadStream(f).pipe(res);
}).listen(0);
// nothing half-way through a transition: hide the wipes, and the left TV's "live" glow (it would stick on one panel)
const STILL = '.word::after,.soon::after,.bigwipe,.slabs,.burst,.wipe,.sweep,.rim-stars,.live-glow,.live-sweep{display:none!important}';
(async () => {
  const base = 'http://localhost:' + server.address().port;
  const b = await chromium.launch();
  const tmp = fs.mkdtempSync(path.join(require('os').tmpdir(), 'tv-'));
  const final = {};   // temp name -> name with its fingerprint
  const keep = async (url, name, wait) => {
    const t = path.join(tmp, name + '.jpg');
    const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
    await p.goto(base + url); await p.addStyleTag({ content: STILL }); await p.waitForTimeout(wait);
    await p.screenshot({ path: t, type: 'jpeg', quality: 86 });
    await p.close();
    const h = crypto.createHash('sha1').update(fs.readFileSync(t)).digest('hex').slice(0, 10);
    final[name] = `${name}.${h}.jpg`;
  };
  // the two halves: the black flame board (Ryan, 21 Dec 2026), a still picture and a 6 s film of each TV, written from
  // tools/make-menu.py by tools/flame/ (see its files). The fire is worked out afresh (about a minute and a half).
  const sh = (cmd, args) => require('child_process').execFileSync(cmd, args, { stdio: 'inherit', cwd: path.join(__dirname, '..') });
  sh('python3', ['tools/flame/board.py']);
  sh('node', ['tools/flame/shot.cjs', tmp]);
  sh('gcc', ['-O3', '-march=native', '-ffast-math', '-fopenmp', 'tools/flame/fire.c', '-o', path.join(tmp, 'fire'), '-lm']);
  sh(path.join(tmp, 'fire'), ['300', '180', '3', path.join(tmp, 'fire.raw')]);
  sh('python3', ['tools/flame/film.py', tmp, 'still']); sh('python3', ['tools/flame/film.py', tmp, 'film']);
  const mark = (from, name, ext) => { const h = crypto.createHash('sha1').update(fs.readFileSync(path.join(tmp, from))).digest('hex').slice(0, 10);
    fs.renameSync(path.join(tmp, from), path.join(tmp, name + '.' + ext)); final[name] = `${name}.${h}.${ext}`; };
  for (const n of [1, 2]) { mark(`still-${n}.jpg`, 'tv' + n, 'jpg'); mark(`tv${n}.mp4`, 'film' + n, 'mp4'); }
  await keep('/monitor-1/?preview&season=none', 'all', 3000);   // a shop TV not yet told which it is: the whole menu
  // swap the new pictures in, and take away the old ones
  fs.readdirSync(out).filter(f => /\.(jpg|webp|mp4)$/.test(f) && !/^awake\./.test(f)).forEach(f => fs.unlinkSync(path.join(out, f)));
  Object.entries(final).forEach(([n, f]) => fs.copyFileSync(path.join(tmp, f.replace(/\.[0-9a-f]{10}\./, '.')), path.join(out, f)));
  fs.rmSync(tmp, { recursive: true, force: true });
  const files = Object.values(final);
  let screens = {}; try { screens = JSON.parse(fs.readFileSync(path.join(out, 'show.json'))).screens || {}; } catch (e) {}
  const show = { screens, v: crypto.createHash('sha1').update(files.join(',')).digest('hex').slice(0, 10), inputs: inputsHash(), tv1: final.tv1, tv2: final.tv2, film1: final.film1, film2: final.film2, all: final.all };
  fs.writeFileSync(path.join(out, 'show.json'), JSON.stringify(show) + '\n');
  require('child_process').execFileSync('node', [path.join(__dirname, 'tv-page.cjs')], { stdio: 'inherit' });   // and the page's version
  console.log('site/tv:', files.length, 'pictures, version', show.v);
  await b.close(); server.close();
})();
