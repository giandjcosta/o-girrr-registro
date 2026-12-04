// Girrr Riavvolto (Claude, 4 dicembre 2026). Uso: node prove/riavvolto/prova_riavvolto.js [--foto CARTELLA] (dalla radice del registro).
// Scorre tutte le schede della lega e poi quelle di ognuna delle 10 squadre a 320x568, 390x844 e 1280x800:
// niente fuori schermo, niente scorrimento laterale, console pulita. A 390: «Condividi la storia» su alcune schede (PNG 1080x1920)
// e «Il Riavvolto in breve» per ogni squadra (2 PNG 1080x1920: lega e squadra).
const { chromium } = require('playwright');
const http = require('http'), fs = require('fs'), path = require('path');
const R = path.resolve(__dirname, '../..');
const FOTO = process.argv.includes('--foto') ? process.argv[process.argv.indexOf('--foto') + 1] : '';
const TIPI = { '.jpg': 'image/jpeg', '.html': 'text/html', '.png': 'image/png', '.js': 'text/javascript', '.json': 'application/json' };
const srv = http.createServer((q, r) => {
  const f = path.join(R, decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html'));
  if (!f.startsWith(R)) { r.writeHead(403); return r.end(); }
  fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'Content-Type': TIPI[path.extname(f)] || 'application/octet-stream' }); r.end(d); });
});
(async () => {
  await new Promise(o => srv.listen(0, o));
  const U = `http://127.0.0.1:${srv.address().port}/lab/riavvolto/`;
  const SQ = Object.keys(JSON.parse(fs.readFileSync(path.join(R, 'lab/riavvolto/dati.json'))).squadre);
  const b = await chromium.launch(); let ko = 0, viste = 0;
  const png = f => { const d = fs.readFileSync(f); return d.readUInt32BE(16) === 1080 && d.readUInt32BE(20) === 1920; };
  const misura = p => p.evaluate(() => {
    const s = document.querySelector('.scheda.su'), pr = document.getElementById('palco').getBoundingClientRect();
    const kids = [...s.children].filter(x => !x.matches('.forma,.aura,.vola,.orbita,.stella'));
    const top = Math.min(...kids.map(k => k.getBoundingClientRect().top)), bot = Math.max(...kids.map(k => k.getBoundingClientRect().bottom));
    const largo = [...s.querySelectorAll('.titolo,.numero,.gigante,.largo,.testo,.post,.risultato,.top,.strisce,.finale,.collage,.copertine,.mazzo,.squadre')].some(k => k.getBoundingClientRect().right > pr.right + 1 || k.getBoundingClientRect().left < pr.left - 1);
    return { top: top - pr.top, bot: pr.bottom - bot, lato: document.documentElement.scrollWidth > innerWidth, largo, n: [...document.querySelectorAll('.scheda')].indexOf(s) + 1 };
  });
  for (const [w, h] of [[320, 568], [390, 844], [1280, 800]]) {
    const c = await b.newContext({ viewport: { width: w, height: h }, acceptDownloads: true });
    const p = await c.newPage(); const err = [];
    p.on('pageerror', e => err.push(e.message));
    p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) err.push(m.text()); });
    await p.goto(U); await p.waitForSelector('[data-azione="parti"]');
    const controlla = async nome => {
      await p.waitForTimeout(1900);
      const r = await misura(p); viste++;
      const bene = r.top >= 56 && r.bot >= 8 && !r.lato && !r.largo;
      if (!bene) { ko++; console.log(`SBAGLIATO ${w} ${nome} scheda ${r.n}: spazio sopra ${r.top | 0}, sotto ${r.bot | 0}, di lato ${r.lato}, fuori ${r.largo}`); }
      if (FOTO && w === 390) await p.screenshot({ path: path.join(FOTO, `${nome.replace(/[^a-z0-9]+/gi, '-')}-${String(r.n).padStart(2, '0')}.png`) });
    };
    await p.click('[data-azione="parti"]');
    while (!(await p.locator('.scheda.su [data-squadra]').count())) {
      await controlla('lega');
      if (w === 390 && viste % 4 === 0) {
        const [d] = await Promise.all([p.waitForEvent('download', { timeout: 8000 }).catch(() => null), p.click('.piede [data-azione="storia"]')]);
        const f = d && await d.path();
        if (!f || !png(f)) { ko++; console.log(`SBAGLIATO storia ${viste}`); } else if (FOTO) fs.copyFileSync(f, path.join(FOTO, `storia-${viste}.png`));
      }
      await p.keyboard.press('ArrowRight');
    }
    await controlla('scegli');
    for (const t of (w === 390 ? SQ : SQ.slice(0, 3).concat(SQ.slice(-2)))) {
      await p.click(`.scheda.su [data-squadra="${t}"]`);
      while (!(await p.locator('.scheda.su [data-azione="cambia"]').count())) { await controlla(t); await p.keyboard.press('ArrowRight'); }
      await controlla(t);
      if (w === 390) {
        const giu = []; const prendi = d => giu.push(d); p.on('download', prendi);
        await p.click('.scheda.su [data-azione="breve"]');
        for (let i = 0; i < 40 && giu.length < 2; i++) await p.waitForTimeout(250);
        await p.waitForTimeout(300); p.off('download', prendi);
        const f = await Promise.all(giu.map(d => d.path()));
        if (f.length !== 2 || !f.every(png)) { ko++; console.log(`SBAGLIATO in breve ${t}: ${f.length} immagini`); }
        else if (FOTO) f.forEach((x, i) => fs.copyFileSync(x, path.join(FOTO, `breve-${t.replace(/[^a-z0-9]+/gi, '-')}-${i + 1}.png`)));
      }
      await p.click('.scheda.su [data-azione="cambia"]');
    }
    if (err.length) { ko++; console.log('Errori in console', w, err); }
    await c.close();
  }
  await b.close(); srv.close();
  console.log(`Schede controllate: ${viste}. Sbagliati: ${ko}`); process.exit(ko ? 1 : 0);
})();
