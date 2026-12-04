// Il Riavvolto nella Home del Lab, come una storia (Claude, 4 dicembre 2026). Uso: node prove/riavvolto/prova_storia_home.js
// Lega e Stadio, senza skin e con la skin del giorno, a 320 e 1280: il cerchio c'è, sta subito sotto il titolo o sotto
// l'avviso della versione (che resta il primo blocco), porta a lab/riavvolto/, niente scorrimento laterale, console pulita.
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const R = path.resolve(__dirname, '../..');
const T = { '.png': 'image/png', '.html': 'text/html', '.json': 'application/json', '.js': 'text/javascript', '.css': 'text/css', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, r) => {
  const f = path.join(R, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html'));
  if (!f.startsWith(R)) { r.writeHead(403); return r.end(); }
  fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': T[path.extname(f)] || 'application/octet-stream' }); r.end(d); });
});
(async () => {
  await new Promise(o => srv.listen(0, o));
  const b = await chromium.launch(); let ko = 0;
  for (const g of ['girrr', 'stadio/girrr']) for (const q of ['?evento=off', '']) for (const w of [320, 1280]) {
    const c = await b.newContext({ viewport: { width: w, height: 800 } });
    const p = await c.newPage(); const err = [];
    p.on('pageerror', e => err.push(e.message));
    await p.goto(`http://127.0.0.1:${srv.address().port}/lab/integrata-62/${g}/index.html${q}`); await p.waitForTimeout(2500);
    const r = await p.evaluate(() => {
      const a = document.querySelector('.rv-sezione'); if (!a) return null; const f = a.querySelector('.rv-fila'), carte = a.querySelectorAll('.rv-carta').length;
      const h = document.querySelector('.hero'), v = document.querySelector('.vv-avviso');
      return { carte, fila: getComputedStyle(f).overflowY, href: new URL(a.querySelector('a').href).pathname, dopo: a.previousElementSibling === (v || h) || a.previousElementSibling === h, avvisoSopra: !v || !!(v.compareDocumentPosition(a) & Node.DOCUMENT_POSITION_FOLLOWING), lato: document.documentElement.scrollWidth > innerWidth };
    });
    const bene = r && r.carte === 3 && r.fila !== 'auto' && r.fila !== 'scroll' && /\/lab\/riavvolto\/$/.test(r.href) && r.avvisoSopra && !r.lato && !err.length;
    if (!bene) ko++;
    console.log(`${bene ? 'ok' : 'SBAGLIATO'} · ${g} ${q || 'skin del giorno'} ${w} · ${JSON.stringify(r)}${err.length ? ' · ' + err.join(' | ') : ''}`);
    await c.close();
  }
  await b.close(); srv.close();
  console.log(`Sbagliati: ${ko}`); process.exit(ko ? 1 : 0);
})();
