// Prova del Benvenuto (7.0, Claude, 3 dicembre 2026): Home Lega e Stadio, normale e Inverno, 320/390/1280.
// Si apre la prima volta (anche dopo la copertina «Entra» della skin), non scorre di lato, dopo «Entra nella Home» non si riapre.
// Uso: node prove/v70/prova_benvenuto.js   (dalla radice del registro)
const { chromium } = require('playwright');
const path = require('path');
const R = path.resolve(__dirname, '../../lab/integrata-62');
(async () => { const b = await chromium.launch(); let sbagliati = 0;
 for (const pg of ['girrr/index.html', 'stadio/girrr/index.html']) for (const q of ['?evento=off', '']) for (const w of [320, 390, 1280]) {
  const ctx = await b.newContext({ viewport: { width: w, height: 700 } }); const p = await ctx.newPage();
  const err = []; p.on('pageerror', e => err.push(e.message));
  const entra = async () => { const c = p.locator('.w-ingresso button'); if (await c.count() && await c.isVisible()) { await c.click(); await p.waitForTimeout(1600); } else await p.waitForTimeout(800); };
  await p.goto('file://' + R + '/' + pg + q); await p.waitForTimeout(1500); await entra();
  const aperto = await p.evaluate(() => !!document.querySelector('dialog.gb[open]'));
  const lato = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth);
  let riaperto = true;
  if (aperto) { await p.click('dialog.gb button'); await p.waitForTimeout(600); await p.reload(); await p.waitForTimeout(1500); await entra(); riaperto = await p.evaluate(() => !!document.querySelector('dialog.gb[open]')); }
  const ok = aperto && !lato && !riaperto && !err.some(e => /benvenuto|gb/i.test(e));
  if (!ok) sbagliati++;
  console.log(ok ? 'ok' : 'ERRORE', '·', pg, q || '(skin del giorno)', w, '· aperto', aperto, '· di lato', lato, '· riaperto', riaperto);
  await ctx.close(); }
 console.log('Sbagliati:', sbagliati); await b.close(); process.exit(sbagliati ? 1 : 0); })();
