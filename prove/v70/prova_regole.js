const { chromium } = require('playwright');
// Prova del menu unico delle Regole nella scheda della «i» (7.0, Claude, 3 dicembre 2026). Uso: node prove/v70/prova_regole.js
// Ogni voce apre la sua parte: Tabellone (sezione Regole aperta, titolo in vista) o Totogirrr (dopo «Entra», scheda Regole attiva).
const R = require('path').resolve(__dirname, '../../lab/integrata-62');
(async () => { const b = await chromium.launch(); let ko = 0;
 const casi = [['girrr/index.html', 'I gol', 'tabellone'], ['stadio/girrr/index.html', 'Champions Cup', 'tabellone'], ['girrr/tabellone.html', 'Derby e sfide', 'tabellone'], ['girrr/campo.html', 'Totogirrr', 'totogirrr'], ['stadio/girrr/statistiche.html', 'Totogirrr', 'totogirrr']];
 for (const w of [320, 1280]) for (const [pg, voce, dove] of casi) {
  const p = await b.newPage({ viewport: { width: w, height: 700 } }); const err = []; p.on('pageerror', e => err.push(e.message));
  await p.goto(`file://${R}/${pg}?evento=off`); await p.waitForTimeout(900);
  await p.evaluate(() => { const g = document.querySelector('dialog.gb'); if (g) g.close(); });
  await p.click('.gi-b'); await p.waitForTimeout(500);
  await p.click(`dialog.gi a:text-is("${voce}")`); await p.waitForTimeout(2500);
  if (dove === 'totogirrr') { const e = p.locator('button:has-text("Entra"), button:has-text("ENTRA")').first(); if (await e.count()) { await e.click(); await p.waitForTimeout(2500); } }
  const r = await p.evaluate(([voce, dove]) => {
   if (dove === 'tabellone') { const d = document.querySelector('details.reg'); const h = [...d.querySelectorAll('h4')].find(x => x.textContent.trim() === voce); const y = h.getBoundingClientRect().top; return { aperta: d.open, inVista: y >= 0 && y < innerHeight, y: Math.round(y) }; }
   const t = document.querySelector('button[data-tab="regole"]'); const reg = document.querySelector('.regole'); return { scheda: !!(t && t.classList.contains('on')), regole: !!reg, inVista: reg ? reg.getBoundingClientRect().top < innerHeight && reg.getBoundingClientRect().bottom > 0 : false };
  }, [voce, dove]);
  const ok = Object.values(r).every(v => v !== false) && !err.some(e => /info|gi-/.test(e)) && !(await p.evaluate(() => document.documentElement.scrollWidth > innerWidth));
  if (!ok) ko++; 
  console.log(ok ? 'ok' : 'ERRORE', w, pg, '→', voce, JSON.stringify(r)); await p.close(); }
 console.log('Problemi:', ko); await b.close(); process.exit(ko ? 1 : 0); })();
