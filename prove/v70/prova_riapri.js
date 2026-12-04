// Prova di «Riapri dove eri» (Claude, 4 dicembre 2026). Uso: node prove/v70/prova_riapri.js (dalla radice del registro).
// App installata simulata (display-mode: standalone): chiusa sul Tabellone, scheda Numeri, a metà pagina; riaperta dalla Home
// torna lì. Poi: nella stessa apertura la Home resta la Home; nel browser normale e dopo 12 ore niente salto. Lega e Stadio.
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const RADICE = path.resolve(__dirname, '../..');
const TIPI = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.png': 'image/png', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.jpg': 'image/jpeg', '.woff2': 'font/woff2' };
const server = http.createServer((q, r) => {
  const f = path.join(RADICE, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html'));
  if (!f.startsWith(RADICE)) { r.writeHead(403); return r.end(); }
  fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': TIPI[path.extname(f)] || 'application/octet-stream' }); r.end(d); });
});
const APP = () => { const mm = window.matchMedia.bind(window); window.matchMedia = q => /display-mode:\s*standalone/.test(q) ? { matches: true, media: q, addListener() {}, removeListener() {}, addEventListener() {}, removeEventListener() {} } : mm(q); };
(async () => {
  await new Promise(ok => server.listen(0, ok));
  const B = `http://127.0.0.1:${server.address().port}/lab/integrata-62/`;
  const b = await chromium.launch(); let ko = 0;
  const esito = (bene, testo) => { if (!bene) ko++; console.log(`${bene ? 'ok' : 'SBAGLIATO'} · ${testo}`); };
  for (const d of ['girrr', 'stadio/girrr']) {
    for (const modo of ['app', 'browser', 'vecchio']) {
      const c = await b.newContext({ viewport: { width: 390, height: 700 }, reducedMotion: 'reduce' });
      await c.route(/supabase\.co|gstatic|youtube/, r => r.abort());
      await c.route(/googleapis/, r => r.fulfill({ status: 200, contentType: 'text/css', body: '' }));
      await c.addInitScript(() => { try { localStorage.setItem('og-lab62:girrr-guida-70', JSON.stringify({ index: 1, entra: 1, tabellone: 1 })); } catch (e) {} });
      if (modo !== 'browser') await c.addInitScript(APP);
      // Prima apertura: Tabellone, scheda Numeri, a metà pagina, poi l'app si chiude
      const p = await c.newPage();
      await p.goto(B + d + '/tabellone.html'); await p.waitForTimeout(1500);
      const numeri = p.locator('nav.giornata-nav >> text=Numeri').first();
      if (await numeri.count()) { await numeri.click(); await p.waitForTimeout(800); }
      await p.evaluate(() => scrollTo(0, 600)); await p.waitForTimeout(300);
      const dove = p.url(), y0 = await p.evaluate(() => scrollY);
      await p.goto('about:blank');
      await p.close();
      if (modo === 'vecchio') { const q = await c.newPage(); await q.goto(B + d + '/404-inesistente'); await q.evaluate(() => { const k = 'og-lab62:girrr-dove'; for (const x of [k, 'girrr-dove']) { const v = localStorage.getItem(x); if (v) { const o = JSON.parse(v); o.t -= 13 * 36e5; localStorage.setItem(x, JSON.stringify(o)); } } }); await q.close(); }
      // Nuova apertura dalla Home (start_url)
      const r = await c.newPage();
      await r.goto(B + d + '/index.html'); await r.waitForTimeout(2500);
      const ora = r.url(), y1 = await r.evaluate(() => scrollY);
      if (modo === 'app') {
        esito(ora === dove && Math.abs(y1 - y0) < 80, `${d} · riaperta dove eri: ${ora.replace(B, '')} (attesa ${dove.replace(B, '')}), punto ${y1} (era ${y0})`);
        await r.goto(B + d + '/index.html'); await r.waitForTimeout(1500);
        esito(/\/(index\.html)?$/.test(new URL(r.url()).pathname), `${d} · nella stessa apertura la Home resta la Home: ${r.url().replace(B, '')}`);
      } else {
        esito(/\/index\.html$/.test(new URL(ora).pathname), `${d} · ${modo === 'browser' ? 'browser normale' : 'dopo 12 ore'}: resta la Home (${ora.replace(B, '')})`);
      }
      const lato = await r.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
      if (lato) esito(false, `${d} · ${modo} · scorrimento laterale`);
      await c.close();
    }
  }
  await b.close(); server.close();
  console.log(`Sbagliati: ${ko}`); process.exit(ko ? 1 : 0);
})();
