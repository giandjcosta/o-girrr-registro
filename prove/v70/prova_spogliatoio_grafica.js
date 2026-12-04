// Prova della scelta della grafica nello Spogliatoio durante una skin (Claude, 4 dicembre 2026). Uso: node prove/v70/prova_spogliatoio_grafica.js
// Regola fissa di Gianluca (4 dicembre 2026): menu «Grafica» sempre visibile; con la grafica base (Lega, Stadio o nessuna scelta)
// si vede la skin del momento; con un'altra grafica scelta resta quella, anche dopo aver ricaricato. 320 e 1280, niente errori né scorrimento laterale.
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const RADICE = path.resolve(__dirname, '../..');
const TIPI = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.png': 'image/png', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.jpg': 'image/jpeg', '.woff2': 'font/woff2' };
const server = http.createServer((q, r) => {
  const f = path.join(RADICE, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html'));
  if (!f.startsWith(RADICE)) { r.writeHead(403); return r.end(); }
  fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': TIPI[path.extname(f)] || 'application/octet-stream' }); r.end(d); });
});
(async () => {
  await new Promise(ok => server.listen(0, ok));
  const U = `http://127.0.0.1:${server.address().port}/lab/integrata-62/index.html`;
  const b = await chromium.launch(); let ko = 0;
  for (const w of [320, 1280]) {
    const c = await b.newContext({ viewport: { width: w, height: 800 }, reducedMotion: 'reduce' });
    await c.route(/supabase\.co|gstatic|youtube/, r => r.abort());
    await c.route(/googleapis/, r => r.fulfill({ status: 200, contentType: 'text/css', body: '' })); /* senza il foglio dei caratteri la skin si spegne da sola */
    const p = await c.newPage(); const err = [];
    p.on('pageerror', e => err.push(e.message));
    p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|net::ERR/.test(m.text())) err.push(m.text()); });
    await p.clock.install({ time: new Date('2026-12-04T12:00:00+01:00') });
    await p.addInitScript(() => { try { localStorage.setItem('og-lab62:girrr-guida-70', '{"spogliatoio":1,"index":1,"entra":1}'); } catch (e) {} });
    const stato = async () => { await p.clock.runFor(2500); return p.evaluate(() => { const m = document.querySelector('.skin-menu'), r = m.getBoundingClientRect(); return { skin: document.documentElement.getAttribute('data-event-theme') || '', grafica: document.documentElement.getAttribute('data-skin'), menu: r.width > 0 && r.height > 0, nome: m.querySelector('summary b').textContent, lato: document.documentElement.scrollWidth > innerWidth + 1 }; }); };
    const scegli = async (testo) => { await p.locator('.skin-menu summary').click(); await p.clock.runFor(400); await Promise.all([p.waitForLoadState('load').catch(() => {}), p.locator('#skin button', { hasText: testo }).click()]); await p.waitForTimeout(800); };
    const passo = (nome, s, atteso) => { const bene = s.menu && !s.lato && s.skin === atteso.skin && s.grafica === atteso.grafica && s.nome === atteso.nome; if (!bene) ko++; console.log(`${bene ? 'ok' : 'SBAGLIATO'} · ${w} · ${nome} · ${JSON.stringify(s)}`); };
    await p.goto(U);
    passo('nessuna scelta', await stato(), { skin: 'inverno', grafica: 'girrr', nome: 'Stile O Girrr · Lega · Skin Inverno' });
    await scegli('Stile Serie A');
    passo('scelta Serie A', await stato(), { skin: '', grafica: 'seriea', nome: 'Stile Serie A' });
    await p.reload();
    passo('Serie A dopo ricarica', await stato(), { skin: '', grafica: 'seriea', nome: 'Stile Serie A' });
    await scegli('Notte Tropicale');
    passo('scelta Notte Tropicale', await stato(), { skin: '', grafica: 'tropicale', nome: 'Notte Tropicale' });
    await scegli('Stile O Girrr · Stadio');
    passo('di nuovo base (Stadio)', await stato(), { skin: 'inverno', grafica: 'stadio', nome: 'Stile O Girrr · Stadio · Skin Inverno' });
    if (err.length) { ko++; console.log('SBAGLIATO · errori:', err.join(' | ')); }
    await c.close();
  }
  await b.close(); server.close();
  console.log(`Sbagliati: ${ko}`); process.exit(ko ? 1 : 0);
})();
