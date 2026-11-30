// 6.9 · Prova degli standard (STANDARD.md § 1, § 2 e § 7) su una copia del sito: Lab (lab/integrata-62) o sorgenti (ufficiale/src/sito).
// Per ogni pagina di girrr/ e stadio/girrr/, a 320, 390 e 1280 px di larghezza, controlla:
//  1. nessuno scorrimento laterale della pagina;
//  2. nessun errore JavaScript nuovo (le richieste esterne sono bloccate: contano solo gli errori del codice);
//  3. ogni durata di transizione è uno dei valori unici (0, 0,15, 0,32, 0,48, 0,6 s), Curva esclusa (app a sé);
//  4. le file che scorrono di lato non scorrono in verticale (overflow-y hidden/clip);
//  5. le variabili del movimento valgono quanto scritto in STANDARD.md.
// Nessun server: i file si leggono dal disco. Uso: node prove/v69/prova_standard.js CARTELLA [pagina ...]
// Esce con 1 se c'è un errore. Claude, 30 novembre 2026.
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
const ROOT = path.resolve(process.argv[2] || 'lab/integrata-62');
const TIPI = {'.html':'text/html','.js':'application/javascript','.css':'text/css','.json':'application/json','.png':'image/png','.jpg':'image/jpeg','.webp':'image/webp','.svg':'image/svg+xml','.woff2':'font/woff2','.webmanifest':'application/manifest+json','.mp3':'audio/mpeg','.mp4':'video/mp4'};
const DURATE = new Set(['0s','0.15s','0.32s','0.48s','0.6s']);
const VAR = {tendina:'.48s', cambio:'.32s', pagina:'.32s', tocco:'.15s', lento:'.6s'};
const LARGHEZZE = [[320,640],[390,844],[1280,800]];
function pagine() {
  if (process.argv.length > 3) return process.argv.slice(3);
  const out = [];
  for (const d of ['girrr', 'stadio/girrr']) {
    const dir = path.join(ROOT, d); if (!fs.existsSync(dir)) continue;
    for (const f of fs.readdirSync(dir).sort()) if (f.endsWith('.html') && !/^(lab|prova|offline)/.test(f)) out.push(d + '/' + f);
  }
  return out;
}
(async () => {
  const b = await chromium.launch(); const problemi = []; const lista = pagine();
  if (!lista.length) { console.error('Nessuna pagina in ' + ROOT); process.exit(1); }
  for (const [w, h] of LARGHEZZE) {
    const ctx = await b.newContext({viewport:{width:w, height:h}, serviceWorkers:'block'});
    await ctx.route('**/*', async r => {
      const u = new URL(r.request().url());
      if (u.host !== 'sito.locale') return r.abort();
      let p = decodeURIComponent(u.pathname); if (p.endsWith('/')) p += 'index.html';
      const f = path.join(ROOT, p);
      if (f.startsWith(ROOT) && fs.existsSync(f) && fs.statSync(f).isFile()) r.fulfill({status:200, body:fs.readFileSync(f), contentType:TIPI[path.extname(f)] || 'application/octet-stream'});
      else r.fulfill({status:404, body:''});
    });
    const p = await ctx.newPage(); let err = [];
    p.on('pageerror', e => err.push(e.message));
    for (const pg of lista) {
      err = [];
      await p.goto('http://sito.locale/' + pg, {waitUntil:'load'}).catch(e => err.push('apertura: ' + e.message));
      await p.waitForTimeout(900);
      const r = await p.evaluate(({DUR, VAR, curva}) => {
        const s = new Set(DUR), fuori = {}, file = [];
        const cs0 = getComputedStyle(document.documentElement);
        const vars = {}; for (const k in VAR) vars[k] = cs0.getPropertyValue('--girrr-' + k).trim();
        document.querySelectorAll('body *').forEach(e => {
          const cs = getComputedStyle(e);
          if (!curva && !e.closest('.nt-ingresso,.w-ingresso')) cs.transitionDuration.split(',').map(x => x.trim()).forEach(d => { if (!s.has(d)) fuori[d] = (fuori[d] || 0) + 1; });
          if (/(auto|scroll)/.test(cs.overflowX) && e.scrollWidth > e.clientWidth + 1 && /(auto|scroll)/.test(cs.overflowY) && e.scrollHeight > e.clientHeight + 1 && e.clientHeight < 200)
            file.push((e.id ? '#' + e.id : '') + '.' + String(e.className).split(' ')[0]);
        });
        return {lato: document.documentElement.scrollWidth - innerWidth, fuori, file, vars};
      }, {DUR:[...DURATE], VAR, curva:/curva/.test(pg)});
      const dove = pg + ' a ' + w + ' px';
      if (r.lato > 0) problemi.push(dove + ': la pagina scorre di lato di ' + r.lato + ' px');
      if (Object.keys(r.fuori).length) problemi.push(dove + ': durate fuori standard ' + JSON.stringify(r.fuori));
      if (r.file.length) problemi.push(dove + ': file che scorrono anche in verticale ' + r.file.slice(0, 5).join(' '));
      for (const k in VAR) if (r.vars[k] && parseFloat(r.vars[k]) !== parseFloat(VAR[k])) problemi.push(dove + ': --girrr-' + k + ' vale ' + r.vars[k] + ' invece di ' + VAR[k]);
      if (w === 320 && !r.vars.tendina && !/curva/.test(pg)) problemi.push(dove + ': manca temi/evento-loader.js (variabili del movimento assenti)');
      err.forEach(e => problemi.push(dove + ': errore JavaScript «' + String(e).slice(0, 160) + '»'));
    }
    await ctx.close();
  }
  await b.close();
  console.log('Pagine provate: ' + lista.length + ' × ' + LARGHEZZE.length + ' larghezze (' + ROOT + ')');
  if (problemi.length) { console.log('Problemi: ' + problemi.length); [...new Set(problemi)].forEach(x => console.log(' - ' + x)); process.exit(1); }
  console.log('Tutto nello standard.');
})();
