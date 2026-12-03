// Prova del prototipo Consigli e idee (Claude, 3 dicembre 2026, al posto di VSCode).
// Dati salvati rotti o di forma diversa, storage che non scrive: niente errori, messaggio accessibile, testo non perso.
// Uso: node prove/v70/prova_consigli.js
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const RADICE = path.resolve(__dirname, '../..');
const INDIRIZZO = 'http://lab.prova/lab/v70/consigli/index.html';
const CHIAVE = 'girrr-consigli-prototipo-v70';
const TIPI = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2', '.ttf': 'font/ttf' };

const CASI = [
  ['Oggetto al posto dell\'elenco', JSON.stringify({ tipo: 'idea' }), 0],
  ['Stringa', JSON.stringify('ciao'), 0],
  ['JSON rotto', '{', 0],
  ['Elenco con voci sbagliate', JSON.stringify([null, 3, { tipo: 'x', testo: 'a', stato: 'b' }, { tipo: 'idea', testo: 'Buona', stato: 'salvato in questo browser' }]), 1],
];

(async () => {
  const browser = await chromium.launch();
  let sbagliati = 0;
  const controlla = (ok, nome) => { sbagliati += !ok; console.log(`${ok ? 'ok' : 'SBAGLIATO'} · ${nome}`); };

  async function apri(iniziale, bloccaScrittura) {
    const ctx = await browser.newContext();
    await ctx.route('http://lab.prova/**', (r) => {
      const rel = decodeURIComponent(new URL(r.request().url()).pathname);
      const file = path.join(RADICE, rel);
      if (!file.startsWith(RADICE) || !fs.existsSync(file)) return r.fulfill({ status: 404, body: '' });
      r.fulfill({ status: 200, body: fs.readFileSync(file), contentType: TIPI[path.extname(file)] || 'application/octet-stream' });
    });
    await ctx.route(/^https?:\/\/(?!lab\.prova)/, (r) => r.fulfill({ status: 200, body: '', contentType: 'text/css' }));
    await ctx.addInitScript(([chiave, valore, blocca]) => {
      if (valore !== null && !sessionStorage.getItem('seminato')) { localStorage.setItem(chiave, valore); sessionStorage.setItem('seminato', '1'); }
      if (blocca) Storage.prototype.setItem = function () { throw new DOMException('Pieno', 'QuotaExceededError'); };
    }, [CHIAVE, iniziale, bloccaScrittura]);
    const pagina = await ctx.newPage();
    const errori = [];
    pagina.on('pageerror', (e) => errori.push(e.message));
    pagina.on('console', (m) => m.type() === 'error' && errori.push(m.text()));
    await pagina.goto(INDIRIZZO);
    return { ctx, pagina, errori };
  }

  {
    // Il pulsante dice la verità: salva solo nel browser (revisione di ChatGPT, 3 dicembre). Non deve tornare «Invia al Lab».
    const { ctx, pagina } = await apri(null, false);
    const etichetta = (await pagina.locator('button[type=submit]').innerText()).trim();
    controlla(etichetta === 'Salva in questo browser', `Etichetta del pulsante: «${etichetta}»`);
    await ctx.close();
  }

  for (const [nome, valore, voci] of CASI) {
    const { ctx, pagina, errori } = await apri(valore, false);
    const n = await pagina.locator('#consigli-lista li').count();
    await pagina.fill('#consiglio-testo', 'Prova');
    await pagina.click('button[type=submit]');
    const dopo = await pagina.locator('#consigli-lista li').count();
    controlla(!errori.length && n === voci && dopo === voci + 1, `${nome}: ${n} voci all'apertura, ${dopo} dopo l'invio, errori ${errori.length}`);
    await ctx.close();
  }

  {
    const { ctx, pagina, errori } = await apri(null, true);
    await pagina.fill('#consiglio-testo', 'Testo da non perdere');
    await pagina.click('button[type=submit]');
    const esito = await pagina.locator('#consigli-esito');
    const testo = await esito.textContent();
    const live = await esito.getAttribute('aria-live');
    const resta = await pagina.inputValue('#consiglio-testo');
    controlla(!errori.length && /Non è stato possibile salvare/.test(testo) && live === 'polite' && !(await esito.isHidden()) && resta === 'Testo da non perdere',
      `Storage pieno o disattivato: messaggio «${testo}», aria-live ${live}, testo nel modulo «${resta}»`);
    await ctx.close();
  }

  await browser.close();
  console.log(`Casi: ${CASI.length + 2} · Sbagliati: ${sbagliati}`);
  process.exit(sbagliati ? 1 : 0);
})();
