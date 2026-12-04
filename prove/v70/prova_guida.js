// Prova della guida della 7.0 (Claude, 3 dicembre 2026). Uso: node prove/v70/prova_guida.js (dalla radice del registro).
// Home: schede da sfogliare (9, otto con la foto della grafica base), Lega e Stadio, grafica normale e skin Inverno, 320/390/1280;
// finite le schede non si riaprono.
// Pagine: visita guidata alla prima visita (almeno un passo vero), luce dentro lo schermo, Esc chiude e non si riapre,
// «Rivedi la guida» nella «i» la riapre. Sempre: niente scorrimento laterale, niente errori nuovi in console.
// Serve il Lab da un piccolo server locale (i dati non si leggono da file://); le chiamate a Supabase sono bloccate.
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const RADICE = path.resolve(__dirname, '../..');
const TIPI = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.png': 'image/png', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.mp3': 'audio/mpeg' };
const server = http.createServer((q, r) => {
  const f = path.join(RADICE, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html'));
  if (!f.startsWith(RADICE)) { r.writeHead(403); return r.end(); }
  fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': TIPI[path.extname(f)] || 'application/octet-stream' }); r.end(d); });
});
const NORMALE = new Date('2026-11-12T12:00:00+01:00'), INVERNO = new Date('2026-12-03T12:00:00+01:00');
const PAGINE = ['girrr/tabellone.html', 'girrr/campo.html', 'girrr/curva.html', 'girrr/giornale.html', 'girrr/albo.html', 'girrr/derby.html',
  'girrr/rivalita.html', 'girrr/squadre.html', 'girrr/statistiche.html', 'girrr/totogirrr.html?demo', 'girrr/notifiche.html', 'girrr/versioni.html',
  'girrr/app.html#sport', 'girrr/app.html#carriera', 'index.html'];
(async () => {
  await new Promise(ok => server.listen(0, ok));
  const B = `http://127.0.0.1:${server.address().port}/lab/integrata-62/`;
  const b = await chromium.launch(); let ko = 0;
  async function pagina(url, w, data, prima) {
    const c = await b.newContext({ viewport: { width: w, height: w < 600 ? 640 : 800 } });
    await c.route(/supabase\.co|googleapis|gstatic|youtube/, r => r.abort());
    const p = await c.newPage(); const err = [];
    await p.clock.install({ time: data });
    p.on('pageerror', e => err.push(e.message));
    p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|net::ERR/.test(m.text())) err.push(m.text()); });
    if (prima) await p.addInitScript(prima);
    await p.goto(B + url); await p.clock.runFor(2500);
    const e = p.locator('.w-ingresso button, .w-ingresso a').first();
    if (await e.count()) { await e.click(); }
    await p.clock.runFor(3000);
    return { c, p, err };
  }
  const lato = p => p.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
  const nostri = err => err.filter(x => /guida|gg-|gt-|girrr-70|info\.js/.test(x));
  // Home: schede
  for (const [nome, data] of [['normale', NORMALE], ['inverno', INVERNO]]) for (const d of ['girrr', 'stadio/girrr']) for (const w of [320, 390, 1280]) {
    const { c, p, err } = await pagina(d + '/index.html', w, data);
    const aperta = await p.locator('dialog.gg[open]').count();
    let n = 0, vuote = 0;
    if (aperta) {
      n = await p.locator('.gg-s').count();
      await p.waitForTimeout(500); vuote = await p.locator('.gg-ico').count();
      for (let i = 0; i < n; i++) { await p.locator('.gg-avanti').click(); await p.clock.runFor(700); }
    }
    const chiusa = !(await p.locator('dialog.gg').count());
    const l = await lato(p);
    await p.reload(); await p.clock.runFor(5000);
    const riaperta = await p.locator('dialog.gg[open]').count();
    const bene = aperta && n === 9 && vuote === 1 && chiusa && !riaperta && !l && !nostri(err).length;
    if (!bene) ko++;
    console.log(`${bene ? 'ok' : 'SBAGLIATO'} · Home ${d} ${nome} ${w} · schede ${n} (senza anteprima ${vuote}) · chiusa ${chiusa} · riaperta ${!!riaperta} · di lato ${l} ${nostri(err).join(' | ')}`);
    await c.close();
  }
  // Pagine: visita guidata
  const salta = () => { try { if (!localStorage.getItem('og-lab62:girrr-guida-70')) localStorage.setItem('og-lab62:girrr-guida-70', '{"index":1,"entra":1}'); } catch (e) {} /* il Lab mette il prefisso alle chiavi; solo al primo caricamento */ };
  for (const d of ['girrr', 'stadio/girrr']) for (const f of PAGINE) for (const w of [320, 1280]) {
    const url = f === 'index.html' ? (d === 'girrr' ? 'index.html' : null) : f.replace('girrr/', d + '/');
    if (!url) continue;
    const { c, p, err } = await pagina(url, w, NORMALE, salta);
    const g = await p.locator('.gt').count();
    let passi = 0, fuori = 0;
    if (g) {
      passi = Number((await p.locator('.gt-b small').textContent()).split('·')[1]);
      for (let i = 0; i < passi; i++) {
        await p.clock.runFor(500); await p.waitForTimeout(700); /* lo scorrimento morbido va a tempo vero */
        const r = await p.evaluate(() => { const l = document.querySelector('.gt-luce').getBoundingClientRect(), b = document.querySelector('.gt-b').getBoundingClientRect(); return l.width > 0 && l.top >= 0 && l.bottom <= innerHeight + 1 && b.top >= 0 && b.bottom <= innerHeight + 1; });
        if (!r) fuori++;
        if (i < passi - 1) await p.locator('.gt-avanti').click();
      }
      await p.keyboard.press('Escape'); await p.clock.runFor(300);
    }
    const chiusa = !(await p.locator('.gt').count());
    const l = await lato(p);
    await p.reload(); await p.clock.runFor(5500);
    const riaperta = await p.locator('.gt').count();
    // «Rivedi la guida» è obbligatorio (revisione di ChatGPT su #183): la «i» deve esserci, aprirsi e riaprire la visita.
    // Unica eccezione: la Curva ha la sua «i» (button.ib[data-v="info"]) senza «Rivedi»; lì si controlla che ci sia.
    let rivista = false;
    if (await p.locator('.gi-b').count()) {
      await p.locator('.gi-b').click(); await p.clock.runFor(600);
      const aperta = await p.locator('dialog.gi[open] .gi-guida').count();
      if (aperta) { await p.locator('.gi-guida').click(); await p.clock.runFor(2000); rivista = !!(await p.locator('.gt').count()); }
    } else if (/curva\.html/.test(url)) rivista = (await p.locator('button.ib[data-v="info"]').count()) ? 'Curva, «i» propria' : false;
    const bene = g && passi > 0 && !fuori && chiusa && !riaperta && rivista && !l && !nostri(err).length;
    if (!bene) ko++;
    console.log(`${bene ? 'ok' : 'SBAGLIATO'} · ${url} ${w} · passi ${passi} · fuori schermo ${fuori} · riaperta ${!!riaperta} · «Rivedi» ${rivista} · di lato ${l} ${nostri(err).join(' | ')}`);
    await c.close();
  }
  await b.close(); server.close();
  console.log(`Sbagliati: ${ko}`); process.exit(ko ? 1 : 0);
})();
