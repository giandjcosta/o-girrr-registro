// Prova della «i» di ogni pagina (7.0, Claude, 3 dicembre 2026). Uso: node prove/v70/prova_info.js (dalla radice del registro).
const { chromium } = require('playwright'); const fs = require('fs');
const R = require('path').resolve(__dirname, '../../lab/integrata-62');
(async () => { const b = await chromium.launch(); let ko = 0;
 for (const f of fs.readdirSync(R + '/girrr').filter(f => f.endsWith('.html'))) for (const d of ['girrr', 'stadio/girrr']) for (const w of [320, 1280]) {
  const p = await b.newPage({ viewport: { width: w, height: 700 } }); const err = []; p.on('pageerror', e => err.push(e.message));
  await p.goto(`file://${R}/${d}/${f}?evento=off`); await p.waitForTimeout(900);
  await p.evaluate(() => { const g = document.querySelector('dialog.gb'); if (g) g.close(); });
  const btn = p.locator('.gi-b'); const c = await btn.count(); let r = '';
  if (c) {
    const sopra = await p.evaluate(() => { const b = document.querySelector('.gi-b').getBoundingClientRect(); const e = document.elementFromPoint(b.x + b.width / 2, b.y + b.height / 2); return e && e.closest('.gi-b') ? 'libera' : 'COPERTA da ' + (e ? e.tagName + '.' + e.className : '?'); });
    await btn.click(); await p.waitForTimeout(600);
    const aperta = await p.evaluate(() => document.querySelector('dialog.gi').open && document.querySelector('dialog.gi h2').textContent);
    
    await p.keyboard.press('Escape'); await p.waitForTimeout(200);
    const chiusa = await p.evaluate(() => !document.querySelector('dialog.gi').open && document.activeElement.classList.contains('gi-b'));
    r = `${sopra} · apre «${aperta}» · Esc chiude e torna al cerchio ${chiusa}`; if (!aperta || !chiusa || sopra !== 'libera') ko++;
  } else r = 'nessuna «i»';
  const lato = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth);
  if (lato || err.some(e => /gi-|info|girrr-70/.test(e))) ko++;
  console.log(`${d}/${f} ${w}: ${r} · di lato ${lato}`); await p.close(); }
 console.log('Problemi:', ko); await b.close(); process.exit(ko ? 1 : 0); })();
