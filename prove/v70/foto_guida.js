// Foto delle schede della guida 7.0 (Claude, 4 dicembre 2026). Uso: node prove/v70/foto_guida.js (dalla radice del registro).
// Scatta la Home del Lab con la grafica base (data senza skin), Lega e Stadio, e salva lab/integrata-62/girrr/v70/guida/{lega,stadio}-N.jpg.
// Le schede usano sempre la grafica base (Gianluca, 3 dicembre 2026): non si rifanno quando cambia la skin, solo se cambia la Home.
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const RADICE = path.resolve(__dirname, '../..');
const DEST = path.join(RADICE, 'lab/integrata-62/girrr/v70/guida');
const TIPI = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.png': 'image/png', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.jpg': 'image/jpeg', '.woff2': 'font/woff2' };
const server = http.createServer((q, r) => {
  const f = path.join(RADICE, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html'));
  if (!f.startsWith(RADICE)) { r.writeHead(403); return r.end(); }
  fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': TIPI[path.extname(f)] || 'application/octet-stream' }); r.end(d); });
});
// Un blocco della Home per scheda (la 9ª, Regole, ha il cerchio «i» e nessuna foto).
const BLOCCHI = ['header.hero', 'section.v53-home', 'a.c67-match', 'a.c67-cl', '#big', '#strip', 'section.cards', '#cvw'];
const SENZA_SKIN = new Date('2026-11-12T12:00:00+01:00');
(async () => {
  await new Promise(ok => server.listen(0, ok));
  const B = `http://127.0.0.1:${server.address().port}/lab/integrata-62/`;
  fs.mkdirSync(DEST, { recursive: true });
  const b = await chromium.launch(); let mancano = 0;
  for (const [nome, d] of [['lega', 'girrr'], ['stadio', 'stadio/girrr']]) {
    const c = await b.newContext({ viewport: { width: 390, height: 800 }, deviceScaleFactor: 2, reducedMotion: 'reduce' });
    await c.route(/supabase\.co|googleapis|gstatic|youtube/, r => r.abort());
    const p = await c.newPage();
    await p.clock.install({ time: SENZA_SKIN });
    await p.addInitScript(() => { try { localStorage.setItem('og-lab62:girrr-guida-70', '{"index":1,"entra":1}'); } catch (e) {} });
    await p.goto(B + d + '/index.html'); await p.clock.runFor(6000); await p.waitForTimeout(1500);
    if (await p.evaluate(() => document.documentElement.getAttribute('data-evento'))) throw new Error('C\'è una skin accesa: cambiare SENZA_SKIN');
    for (let i = 0; i < BLOCCHI.length; i++) {
      const e = p.locator(BLOCCHI[i]).first();
      if (!(await e.count())) { console.log('MANCA', nome, BLOCCHI[i]); mancano++; continue; }
      await e.scrollIntoViewIfNeeded(); await p.clock.runFor(300);
      const r = await e.boundingBox();
      const file = path.join(DEST, `${nome}-${i + 1}.jpg`);
      // Proporzioni della foto nella scheda: 366 × 150 a 390 px.
      await p.screenshot({ path: file, type: 'jpeg', quality: 72, clip: { x: r.x, y: r.y, width: r.width, height: Math.min(r.height, r.width * 150 / 366) } });
      console.log('ok', path.relative(RADICE, file), fs.statSync(file).size, 'byte');
    }
    await c.close();
  }
  await b.close(); server.close();
  process.exit(mancano ? 1 : 0);
})();
