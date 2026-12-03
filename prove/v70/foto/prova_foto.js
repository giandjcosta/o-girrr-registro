// 1° dicembre 2026 · Codex · Confronta foto del sito prima e dopo (Lega e Stadio, grafica normale e skin Inverno).
// Soglia pixel: una prova fallisce se cambia oltre lo 0,10% dei pixel; differenze per canale fino a 16/255 sono ignorate.
// Blocca i servizi esterni; fra una cartella locale e un URL usa i JSON della base --prima come risposte fisse (2 dicembre 2026).
// Congela l'orologio, fissa Math.random, riduce il movimento e aspetta immagini e caratteri.
// Uso: node prove/v70/foto/prova_foto.js --prima BASE --dopo BASE [--output CARTELLA]
// BASE è un indirizzo web oppure una cartella servita qui da un server locale temporaneo.
'use strict';

const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');
const { chromium } = require('playwright');

const SOGLIA_PERCENTO = 0.10;
const TOLLERANZA_CANALE = 16;
const DATA_NORMALE = '2026-07-01T12:00:00+02:00';
const DATA_INVERNO = '2026-12-10T12:00:00+01:00';
const SCHERMI = [
  { nome: 'telefono-320', width: 320, height: 640, scale: 1 },
  { nome: 'telefono-390', width: 390, height: 844, scale: 1 },
  { nome: 'pc-1280', width: 1280, height: 800, scale: 1 },
  { nome: 'tv-1920x1080-d2', width: 1920, height: 1080, scale: 2 },
];
const GRAFICHE = [
  { nome: 'lega', cartella: 'girrr' },
  { nome: 'stadio', cartella: 'stadio/girrr' },
];
const PAGINE = [
  ['index', 'index.html'], ['tabellone', 'tabellone.html'], ['campo', 'campo.html'],
  ['curva', 'curva.html'], ['albo', 'albo.html'], ['giornale', 'giornale.html'],
  ['app', 'app.html'], ['derby', 'derby.html'], ['versioni', 'versioni.html'],
  ['notifiche', 'notifiche.html'], ['squadre', 'squadre.html'],
  ['statistiche', 'statistiche.html'], ['totogirrr', 'totogirrr.html'],
];
const TIPI = {
  '.html': 'text/html; charset=utf-8', '.htm': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8', '.mjs': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8', '.json': 'application/json; charset=utf-8',
  '.webmanifest': 'application/manifest+json', '.svg': 'image/svg+xml',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp',
  '.ico': 'image/x-icon', '.woff': 'font/woff', '.woff2': 'font/woff2', '.ttf': 'font/ttf',
  '.mp3': 'audio/mpeg', '.mp4': 'video/mp4', '.webm': 'video/webm', '.pdf': 'application/pdf',
};
let baseDatiFissi = null;
const cacheDatiFissi = new Map();
let originiDiverse = false;

function argomenti() {
  const valori = {};
  for (let i = 2; i < process.argv.length; i++) {
    const nome = process.argv[i];
    if (!['--prima', '--dopo', '--output', '--pagina', '--schermo', '--grafica', '--tema'].includes(nome)) throw new Error('Argomento sconosciuto: ' + nome);
    if (!process.argv[i + 1] || process.argv[i + 1].startsWith('--')) throw new Error('Manca il valore dopo ' + nome);
    const valore = process.argv[++i];
    if (['--pagina', '--schermo', '--grafica', '--tema'].includes(nome)) (valori[nome] ||= []).push(valore);
    else valori[nome] = valore;
  }
  if (!valori['--prima'] || !valori['--dopo']) throw new Error('Uso: node prove/v70/foto/prova_foto.js --prima BASE --dopo BASE [--output CARTELLA]');
  return valori;
}

function serverLocale(cartella) {
  const radice = path.resolve(cartella);
  if (!fs.statSync(radice).isDirectory()) throw new Error('La base locale non è una cartella: ' + radice);
  const server = http.createServer((req, res) => {
    let nome;
    try { nome = decodeURIComponent(new URL(req.url, 'http://localhost').pathname); }
    catch { res.writeHead(400).end(); return; }
    if (nome.includes('\0')) { res.writeHead(400).end(); return; }
    if (nome.endsWith('/')) nome += 'index.html';
    const file = path.resolve(radice, '.' + nome);
    if (file !== radice && !file.startsWith(radice + path.sep)) { res.writeHead(403).end(); return; }
    fs.stat(file, (err, st) => {
      if (err || !st.isFile()) { res.writeHead(404).end(); return; }
      res.writeHead(200, { 'content-type': TIPI[path.extname(file).toLowerCase()] || 'application/octet-stream', 'cache-control': 'no-store' });
      fs.createReadStream(file).pipe(res);
    });
  });
  return new Promise((ok, no) => {
    server.once('error', no);
    server.listen(0, '127.0.0.1', () => {
      const { port } = server.address();
      ok({ server, base: `http://127.0.0.1:${port}/`, localeRoot: radice });
    });
  });
}

async function preparaBase(valore, server) {
  if (/^https?:\/\//i.test(valore)) {
    const u = new URL(valore);
    if (!u.pathname.endsWith('/')) u.pathname += '/';
    return { base: u.href, origin: u.origin, server: null, localeRoot: null };
  }
  const avviato = await serverLocale(valore);
  return { ...avviato, origin: new URL(avviato.base).origin };
}

const cacheCaratteri = new Map();
// Le @font-face di font/originali.css della base, con i file già letti (base64), per registrarli prima degli script.
async function caratteriPronti(baseInfo) {
  if (cacheCaratteri.has(baseInfo.base)) return cacheCaratteri.get(baseInfo.base);
  const leggi = async rel => {
    if (baseInfo.localeRoot) {
      const file = path.join(baseInfo.localeRoot, rel);
      return fs.existsSync(file) ? fs.readFileSync(file) : null;
    }
    const r = await fetch(new URL(rel, baseInfo.base)).catch(() => null);
    return r && r.ok ? Buffer.from(await r.arrayBuffer()) : null;
  };
  const caratteri = [];
  const css = await leggi('font/originali.css');
  for (const blocco of css ? css.toString('utf8').split('@font-face').slice(1) : []) {
    const campo = re => (blocco.match(re) || [])[1];
    const famiglia = campo(/font-family:\s*['"]?([^'";]+)['"]?\s*;/), src = campo(/url\(\s*['"]?([^'")]+)['"]?\s*\)/);
    const dati = famiglia && src ? await leggi('font/' + src) : null;
    if (dati) caratteri.push({ famiglia, peso: campo(/font-weight:\s*([^;]+);/) || 'normal', stile: campo(/font-style:\s*([^;]+);/) || 'normal', dati: dati.toString('base64') });
  }
  cacheCaratteri.set(baseInfo.base, caratteri);
  return caratteri;
}

function nomeFile(s) { return s.toLowerCase().replace(/[^a-z0-9._-]+/g, '-').replace(/^-|-$/g, ''); }
function bufferDaDataUrl(url) { return Buffer.from(url.slice(url.indexOf(',') + 1), 'base64'); }
function urlRapporto(valore) {
  try {
    const u = new URL(valore);
    if (u.hostname === '127.0.0.1' || u.hostname === 'localhost') return 'http://sito.locale' + u.pathname + u.search + u.hash;
  } catch (_) {}
  return valore;
}

async function rispostaFissaDaPrima(percorso) {
  const relativo = decodeURIComponent(percorso).replace(/^\/+/, '');
  if (!cacheDatiFissi.has(relativo)) {
    let risposta;
    if (baseDatiFissi.localeRoot) {
      const file = path.resolve(baseDatiFissi.localeRoot, '.' + path.sep + relativo);
      risposta = file.startsWith(baseDatiFissi.localeRoot + path.sep) && fs.existsSync(file) && fs.statSync(file).isFile()
        ? { status: 200, body: fs.readFileSync(file), type: TIPI[path.extname(file).toLowerCase()] || 'application/json' }
        : { status: 404, body: '', type: 'application/json' };
    } else {
      const url = new URL(relativo, baseDatiFissi.base);
      const r = await fetch(url.href, { redirect: 'follow' });
      risposta = { status: r.status, body: Buffer.from(await r.arrayBuffer()), type: r.headers.get('content-type') || 'application/json' };
    }
    cacheDatiFissi.set(relativo, risposta);
  }
  return cacheDatiFissi.get(relativo);
}

const contesti = new Map();
const STILE_FOTO = 'small[aria-label^="Versione di prova"]{visibility:hidden!important}';

// Prima della foto: animazioni a durata finita concluse e scorrimenti fermi (stesse posizioni in due letture di fila).
// Si aspetta con il tempo vero di Node: in pagina l'orologio è finto (clock.install). Al massimo circa 3 secondi.
async function attendiQuiete(pagina) {
  await Promise.race([
    pagina.evaluate(() => Promise.all(document.getAnimations()
      .filter(a => { const t = a.effect && a.effect.getComputedTiming(); return t && Number.isFinite(t.endTime) && a.playState === 'running'; })
      .map(a => a.finished.catch(() => null)))).catch(() => null),
    pagina.waitForTimeout(3000),
  ]);
  const posizioni = () => pagina.evaluate(() => {
    const v = [window.scrollX, window.scrollY];
    for (const el of document.querySelectorAll('*')) if (el.scrollLeft || el.scrollTop) v.push(el.scrollLeft, el.scrollTop);
    return v.join(',');
  });
  let prima = await posizioni();
  for (let i = 0; i < 15; i++) {
    await pagina.waitForTimeout(200);
    const dopo = await posizioni();
    if (dopo === prima) break;
    prima = dopo;
  }
  // Le file di schede centrano la voce scelta una volta sola, quando vengono disegnate (per esempio i cerchi delle giornate del
  // Tabellone): se poi arriva il CSS della skin e le pillole cambiano larghezza, la fila resta dove capita e la foto cambia da
  // un giro all'altro. Qui ogni fila orizzontale torna sulla voce scelta, centrata, allo stesso modo per «prima» e «dopo».
  await pagina.evaluate(() => {
    const SCELTA = '.sel,.on,.active,.attiva,[aria-selected="true"],[aria-pressed="true"],[aria-current]:not([aria-current="false"])';
    for (const fila of document.querySelectorAll('*')) {
      if (fila.scrollWidth <= fila.clientWidth + 1) continue;
      const ox = getComputedStyle(fila).overflowX;
      if (ox !== 'auto' && ox !== 'scroll') continue;
      const voce = [...fila.querySelectorAll(SCELTA)].find(v => v.parentElement === fila || v.parentElement.parentElement === fila);
      const max = fila.scrollWidth - fila.clientWidth;
      if (!voce) { fila.scrollLeft = 0; continue; }
      const r = voce.getBoundingClientRect(), q = fila.getBoundingClientRect();
      fila.scrollLeft = Math.max(0, Math.min(max, Math.round(fila.scrollLeft + (r.left - q.left) - (q.width - r.width) / 2)));
    }
  });
}

async function fotoBase(browser, baseInfo, schermata, data, grafica, percorso) {
  const { base, localeRoot } = baseInfo;
  const id = [base, schermata.nome, data, grafica.nome].join('|');
  // Claude, 3 dicembre: un contesto nuovo per ogni foto. Riusandolo fra le pagine dello stesso schermo, i dati lasciati dalle
  // pagine precedenti (archivi del browser che localStorage.clear() non tocca) cambiavano i contatori della Curva da un giro all'altro.
  let stato = null;
  if (!stato) {
    const contesto = await browser.newContext({
      viewport: { width: schermata.width, height: schermata.height }, deviceScaleFactor: schermata.scale,
      timezoneId: 'Europe/Rome', locale: 'it-IT', colorScheme: 'light', reducedMotion: 'reduce',
      serviceWorkers: 'block',
    });
    await contesto.clock.install({ time: new Date(data).toISOString() });
    // Claude, 3 dicembre: orologio fermo. Con il solo install il tempo della pagina scorreva col tempo vero, e i numeri che
    // crescono con Date.now() (contatori dei post della Curva) cambiavano da un giro all'altro. Ora avanza solo con fastForward,
    // sempre degli stessi passi e nello stesso ordine di pagine per «prima» e «dopo».
    await contesto.clock.pauseAt(new Date(data).getTime() + 1000);
    // Claude, 3 dicembre: i caratteri di font/originali.css della base sono già caricati quando partono gli script della
    // pagina. Il sito li carica in ritardo (media="print"), e il canvas della Curva li usava o no a seconda della velocità
    // della macchina: in CI 0,12% di pixel diversi fra due copie uguali. Ricaricare la pagina non basta (provato).
    await contesto.addInitScript(caratteri => {
      for (const c of caratteri) {
        try {
          const byte = Uint8Array.from(atob(c.dati), x => x.charCodeAt(0));
          document.fonts.add(new FontFace(c.famiglia, byte, { weight: c.peso, style: c.stile }));
        } catch (_) {}
      }
    }, await caratteriPronti(baseInfo));
    await contesto.addInitScript(({ stadio }) => {
      try {
        localStorage.clear(); sessionStorage.clear();
        localStorage.setItem('orr_gv', stadio ? 'n' : 'a');
      } catch (_) {}
      // Sponsor e altri elementi decorativi usano Math.random: stessa sequenza a ogni apertura.
      // Claude, 3 dicembre: una sequenza per ogni file che chiama Math.random. Con una sequenza sola la neve dell'Inverno, che
      // pesca numeri a ogni fotogramma, spostava i numeri presi dopo dalla Curva (contatori dei post diversi da un giro all'altro).
      const semi = new Map();
      Math.random = () => {
        const pila = (new Error().stack || '').split('\n').slice(2);
        const riga = pila.find(r => /https?:|file:/.test(r)) || '';
        const file = (riga.match(/(https?:\/\/[^\s)]+?|file:[^\s)]+?):\d+:\d+/) || [, ''])[1];
        let seme = semi.has(file) ? semi.get(file) : 7012026;
        seme = (seme * 1664525 + 1013904223) >>> 0;
        semi.set(file, seme);
        return seme / 4294967296;
      };
      // Claude, 3 dicembre: le immagini della Curva sono disegnate su canvas con Inter, che la pagina carica in ritardo
      // (font/originali.css). Se il disegno arriva prima del carattere resta col carattere di riserva (rosso in CI, 0,12%).
      // Per questo i caratteri del sito sono registrati prima degli script (caratteriPronti); qui resta solo il controllo:
      // statoPagina.canvasPresto elenca i caratteri usati dal canvas quando non erano pronti (deve restare vuoto).
      // check() da solo non basta: prima che entri il CSS dei caratteri Inter non è dichiarata e check() dice «pronto».
      const famiglie = f => ((String(f).match(/\d[\d.]*(?:px|pt|em|rem)(?:\/\S+)?\s+(.+)$/) || [])[1] || '')
        .split(',').map(x => x.trim().replace(/^["']|["']$/g, '').toLowerCase());
      const pronto = f => {
        try {
          const fam = famiglie(f);
          return document.fonts.check(f) && [...document.fonts].some(ff => ff.status === 'loaded' && fam.includes(ff.family.replace(/^["']|["']$/g, '').toLowerCase()));
        } catch (_) { return true; }
      };
      const presto = new Set();
      window.__fotoCanvasPresto = () => [...presto];
      for (const n of ['fillText', 'strokeText']) {
        const orig = CanvasRenderingContext2D.prototype[n];
        CanvasRenderingContext2D.prototype[n] = function (...a) {
          if (!pronto(this.font)) presto.add(this.font);
          return orig.apply(this, a);
        };
      }
      // Claude, 3 dicembre 2026 (revisione della PR #168): niente scorrimento morbido. Le file di schede (per esempio i cerchi
      // delle giornate del Tabellone) scorrevano ancora da sole quando partiva la foto: falsi allarmi fino allo 0,7%.
      const senzaMorbido = o => (o && typeof o === 'object' && o.behavior === 'smooth') ? Object.assign({}, o, { behavior: 'auto' }) : o;
      for (const [obj, nomi] of [[Element.prototype, ['scrollTo', 'scroll', 'scrollBy', 'scrollIntoView']], [window, ['scrollTo', 'scroll', 'scrollBy']]]) {
        for (const n of nomi) {
          const orig = obj[n];
          if (typeof orig === 'function') obj[n] = function (a, ...resto) { return orig.call(this, senzaMorbido(a), ...resto); };
        }
      }
      const stile = () => {
        const s = document.createElement('style');
        s.textContent = 'html,*,*::before,*::after{scroll-behavior:auto!important}';
        (document.head || document.documentElement).appendChild(s);
      };
      if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', stile); else stile();
    }, { stadio: grafica.nome === 'stadio' });
    const richiesteBloccate = new Set();
    await contesto.route('**/*', async route => {
      const u = new URL(route.request().url());
      const usaDatiPrima = originiDiverse && base !== baseDatiFissi.base;
      if (usaDatiPrima && route.request().method() === 'GET' && /\.json$/i.test(u.pathname)) {
        let relativo = u.pathname.replace(/^\/+/, '');
        if (localeRoot && u.hostname === 'giandjcosta.github.io' && relativo.startsWith('o-fant-a-girrr/')) relativo = relativo.slice('o-fant-a-girrr/'.length);
        else if (!localeRoot) {
          const prefisso = new URL(base).pathname.replace(/^\/+|\/+$/g, '');
          if (prefisso && relativo.startsWith(prefisso + '/')) relativo = relativo.slice(prefisso.length + 1);
        }
        const fissa = await rispostaFissaDaPrima(relativo);
        await route.fulfill({ status: fissa.status, body: fissa.body, headers: { 'content-type': fissa.type, 'cache-control': 'no-store', 'access-control-allow-origin': '*' } });
        richiesteBloccate.add('dati-fissi:' + relativo);
        return;
      }
      // Le pagine gh-pages possono puntare alla propria origine pubblica: in locale, servila dalla copia fotografata.
      if (localeRoot && u.hostname === 'giandjcosta.github.io' && u.pathname.startsWith('/o-fant-a-girrr/')) {
        const relativo = decodeURIComponent(u.pathname.slice('/o-fant-a-girrr/'.length));
        const file = path.resolve(localeRoot, '.' + path.sep + relativo);
        if (file.startsWith(localeRoot + path.sep) && fs.existsSync(file) && fs.statSync(file).isFile()) {
          const intestazioni = { 'content-type': TIPI[path.extname(file).toLowerCase()] || 'application/octet-stream', 'cache-control': 'no-store' };
          if (route.request().headers().origin) intestazioni['access-control-allow-origin'] = route.request().headers().origin;
          await route.fulfill({ status: 200, body: fs.readFileSync(file), headers: intestazioni });
        } else await route.fulfill({ status: 404, body: '' });
        return;
      }
      if (u.origin !== new URL(base).origin) {
        richiesteBloccate.add(u.hostname);
        await route.abort('blockedbyclient');
      } else await route.continue();
    });
    stato = { contesto, richiesteBloccate };
    contesti.set(id + '|' + percorso.nome, stato);
  }
  const { contesto, richiesteBloccate } = stato;
  const pagina = await contesto.newPage();
  const errori = [];
  pagina.on('pageerror', e => errori.push(String(e.message || e).slice(0, 240)));
  const tipoTema = data === DATA_INVERNO ? 'inverno' : 'normale';
  const dataTema = data === DATA_INVERNO ? '2026-12-10T12:00' : '2026-07-01T12:00';
  const rel = `${grafica.cartella}/${percorso.file}`;
  const url = new URL(rel, base);
  url.searchParams.set('evento-data', dataTema);
  url.searchParams.set('evento', 'auto');
  let apertura = '';
  let statoHttp = 0;
  let urlFinale = url.href;
  let statoPagina = {};
  try {
    const risposta = await pagina.goto(url.href, { waitUntil: 'load', timeout: 30000 });
    statoHttp = risposta ? risposta.status() : 0;
    // Rimandi scritti nello script della pagina (app.html fa location.replace('index.html')): prima di toccare l'orologio si
    // aspetta mezzo secondo vero che l'indirizzo cambi, e poi che la pagina nuova sia caricata.
    await pagina.waitForURL(u => u.href !== url.href, { timeout: 500 }).catch(() => null);
    await pagina.waitForLoadState('load', { timeout: 30000 }).catch(() => null);
    urlFinale = pagina.url();
    // Claude, 3 dicembre: la stessa attesa per ogni pagina aperta. Alcune pagine rimandano a un'altra dopo un attimo (app.html
    // porta alla Home): la pagina nuova arrivava dopo il salto dell'orologio e la sua anteprima della Curva cambiava (7%).
    for (let giro = 0; giro < 3; giro++) {
      const indirizzo = pagina.url();
      await pagina.waitForLoadState('load', { timeout: 30000 }).catch(() => null);
      await pagina.evaluate(async () => {
        for (const img of document.images) img.loading = 'eager';
        await Promise.all([...document.images].map(img => img.decode().catch(() => null)));
        if (document.fonts) await document.fonts.ready;
      }).catch(() => null);
      // Prima la rete ferma, poi l'orologio: l'anteprima della Curva sceglie i post con Date.now() quando arrivano i dati.
      await pagina.waitForLoadState('networkidle', { timeout: 8000 }).catch(() => null);
      await contesto.clock.fastForward(3500);
      // Dati caricati dopo: si aspetta la rete, si fa scattare un altro po' l'orologio e si riaspetta.
      for (let i = 0; i < 2; i++) {
        await pagina.waitForLoadState('networkidle', { timeout: 8000 }).catch(() => null);
        await contesto.clock.fastForward(1000);
      }
      await pagina.waitForLoadState('networkidle', { timeout: 8000 }).catch(() => null);
      // Un rimando partito durante il salto dell'orologio può entrare un attimo dopo: si guarda ancora 0,7 secondi.
      await pagina.waitForURL(u => u.href !== indirizzo, { timeout: 700 }).catch(() => null);
      if (pagina.url() === indirizzo) break;
    }
    urlFinale = pagina.url();
    await attendiQuiete(pagina);
    statoPagina = await pagina.evaluate(() => ({
      titolo: document.title, altezza: document.documentElement.scrollHeight,
      canvasPresto: window.__fotoCanvasPresto ? window.__fotoCanvasPresto() : [],
      indirizzo: location.pathname, anteprimaCurva: (document.getElementById('cvp') || {}).innerHTML ? document.getElementById('cvp').innerHTML.length : -1,
      body: document.body ? document.body.scrollHeight : 0,
      testo: document.body ? document.body.innerText.slice(0, 180).replace(/\s+/g, ' ').trim() : '',
    }));
  } catch (e) { apertura = String(e.message || e).slice(0, 240); }
  // L'etichetta fissa del Lab («Versione di prova …», lab62.js) cambia posto nelle foto a pagina intera: non si fotografa.
  const immagine = await pagina.screenshot({ fullPage: true, animations: 'disabled', caret: 'hide', type: 'png', style: STILE_FOTO });
  await pagina.close();
  await contesto.close().catch(() => {});
  contesti.delete(id + '|' + percorso.nome);
  return {
    immagine, errori, apertura, richiesteBloccate: [...richiesteBloccate].sort(),
    statoHttp, urlFinale: urlRapporto(urlFinale), statoPagina,
    chiave: [tipoTema, grafica.nome, percorso.nome, schermata.nome].join('/'),
  };
}

// Claude, 3 dicembre: se una coppia di foto risulta diversa, si rifanno tutte e due una volta (contesti nuovi). Una modifica
// vera resta diversa anche al secondo scatto; un caso instabile della pagina passa, ma nel rapporto resta scritto «Rifatta».
// Caso noto: nel Lab la Home legge a volte i dati veri prima di quelli di prova di lab62.js e l'anteprima della Curva resta vuota.
async function confronta(...argomenti) {
  const primo = await confrontaUnaVolta(...argomenti);
  if (primo.stato === 'ok') return primo;
  const secondo = await confrontaUnaVolta(...argomenti);
  secondo.rifatta = { percentoPrimo: primo.percento, statoPrimo: primo.stato };
  return secondo;
}

async function confrontaUnaVolta(browser, prima, dopo, schermata, data, grafica, percorso, output, diffPagina) {
  const a = await fotoBase(browser, prima, schermata, data, grafica, percorso);
  const b = await fotoBase(browser, dopo, schermata, data, grafica, percorso);
  const risultato = await diffPagina.evaluate(async ({ prima, dopo, tolleranza }) => {
    const decodifica = async s => {
      const img = new Image(); img.src = s; await img.decode(); return img;
    };
    const [a, b] = await Promise.all([decodifica(prima), decodifica(dopo)]);
    const larghezza = Math.max(a.width, b.width), altezza = Math.max(a.height, b.height);
    const canvas = document.createElement('canvas'); canvas.width = larghezza; canvas.height = altezza;
    const ctx = canvas.getContext('2d', { willReadFrequently: true });
    ctx.drawImage(a, 0, 0); const pa = ctx.getImageData(0, 0, larghezza, altezza).data;
    ctx.clearRect(0, 0, larghezza, altezza); ctx.drawImage(b, 0, 0); const pb = ctx.getImageData(0, 0, larghezza, altezza).data;
    const diff = ctx.createImageData(larghezza, altezza); let diversi = 0;
    for (let i = 0; i < pa.length; i += 4) {
      const delta = Math.max(Math.abs(pa[i] - pb[i]), Math.abs(pa[i + 1] - pb[i + 1]), Math.abs(pa[i + 2] - pb[i + 2]), Math.abs(pa[i + 3] - pb[i + 3]));
      if (delta > tolleranza) { diversi++; diff.data[i] = 238; diff.data[i + 1] = 35; diff.data[i + 2] = 72; diff.data[i + 3] = 255; }
      else { diff.data[i] = pa[i]; diff.data[i + 1] = pa[i + 1]; diff.data[i + 2] = pa[i + 2]; diff.data[i + 3] = 255; }
    }
    ctx.putImageData(diff, 0, 0);
    return { larghezza, altezza, prima: [a.width, a.height], dopo: [b.width, b.height], pixel: larghezza * altezza, diversi, percento: diversi * 100 / (larghezza * altezza), differenza: diversi ? canvas.toDataURL('image/png') : '' };
  }, { prima: 'data:image/png;base64,' + a.immagine.toString('base64'), dopo: 'data:image/png;base64,' + b.immagine.toString('base64'), tolleranza: TOLLERANZA_CANALE });
  const erroriNuovi = b.errori.filter(e => !a.errori.includes(e));
  const dimensioni = risultato.prima && (risultato.prima[0] !== risultato.dopo[0] || risultato.prima[1] !== risultato.dopo[1])
    ? `Dimensioni diverse: ${risultato.prima.join('×')} e ${risultato.dopo.join('×')}` : '';
  const oltre = dimensioni || risultato.percento > SOGLIA_PERCENTO || erroriNuovi.length || a.apertura || b.apertura || a.statoHttp < 200 || a.statoHttp >= 400 || b.statoHttp < 200 || b.statoHttp >= 400;
  const campione = percorso.nome === 'index' && (schermata.nome === 'pc-1280' || schermata.nome === 'tv-1920x1080-d2');
  const cambia = (risultato.diversi || 0) > 0;
  const link = {};
  if (campione || cambia || oltre) {
    const prefisso = nomeFile(a.chiave);
    for (const [nome, buf] of [['prima', a.immagine], ['dopo', b.immagine]]) {
      const rel = prefisso + '-' + nome + '.png'; fs.writeFileSync(path.join(output, rel), buf); link[nome] = rel;
    }
    const d = risultato.differenza || Buffer.alloc(0);
    const rel = prefisso + '-differenza.png';
    if (d.length) fs.writeFileSync(path.join(output, rel), Buffer.isBuffer(d) ? d : bufferDaDataUrl(d));
    else {
      // Anche una coppia identica ha una foto di differenza: è una tela vuota della stessa misura.
      const blank = await browser.newPage();
      const uri = await blank.evaluate(({ w, h }) => { const x = document.createElement('canvas'); x.width = w; x.height = h; return x.toDataURL('image/png'); }, { w: risultato.larghezza, h: risultato.altezza });
      fs.writeFileSync(path.join(output, rel), bufferDaDataUrl(uri)); await blank.close();
    }
    link.differenza = rel;
  }
  return {
    tema: data === DATA_INVERNO ? 'Inverno' : 'Normale', grafica: grafica.nome === 'lega' ? 'Lega' : 'Stadio',
    pagina: percorso.nome, schermo: schermata.nome, pixel: risultato.pixel || 0, diversi: risultato.diversi || 0,
    percento: risultato.percento || 0, soglia: SOGLIA_PERCENTO, stato: oltre ? 'ERRORE' : 'ok',
    jsPrima: a.errori.length, jsDopo: b.errori.length, jsNuovi: erroriNuovi,
    apertura: [a.apertura, b.apertura].filter(Boolean).join(' · '), dimensioni,
    httpPrima: a.statoHttp, httpDopo: b.statoHttp, urlPrima: a.urlFinale, urlDopo: b.urlFinale,
    domPrima: a.statoPagina, domDopo: b.statoPagina,
    esterniBloccati: [...new Set([...a.richiesteBloccate, ...b.richiesteBloccate])].join(', '), link,
  };
}

function scriviRapporto(output, righe) {
  const fallite = righe.filter(x => x.stato !== 'ok').length;
  const escape = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
  const tr = righe.map(r => `<tr class="${r.stato === 'ok' ? 'ok' : 'errore'}"><td>${escape(r.tema)}</td><td>${escape(r.grafica)}</td><td>${escape(r.pagina)}</td><td>${escape(r.schermo)}</td><td>${r.diversi} / ${r.pixel} (${r.percento.toFixed(4)}%)</td><td>${escape(r.stato)}<br>HTTP ${r.httpPrima} / ${r.httpDopo}${r.apertura ? '<br>' + escape(r.apertura) : ''}${r.jsNuovi.length ? '<br>JS: ' + escape(r.jsNuovi.join(' · ')) : ''}${r.dimensioni ? '<br>' + escape(r.dimensioni) : ''}${r.rifatta ? '<br>Rifatta: primo scatto ' + r.rifatta.percentoPrimo.toFixed(4) + '%' : ''}${r.urlPrima !== r.urlDopo ? '<br>URL: ' + escape(r.urlPrima) + ' / ' + escape(r.urlDopo) : ''}</td><td>${Object.entries(r.link || {}).map(([n, f]) => `<a href="${escape(f)}">${escape(n)}</a>`).join(' · ')}</td></tr>`).join('\n');
  const html = `<!doctype html><html lang="it"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Foto QA · O Girrr</title><style>body{font:15px system-ui,sans-serif;margin:2rem;color:#172033}h1{margin-bottom:.2em}table{border-collapse:collapse;width:100%;font-size:13px}th,td{padding:.55rem;border:1px solid #ccd2dc;text-align:left}th{position:sticky;top:0;background:#edf0f5}.errore{background:#ffe5e8}.ok{background:#f1faf3}a{margin-right:.45rem}.riepilogo{padding:1rem;background:#edf0f5;border-radius:8px}code{overflow-wrap:anywhere}</style><h1>Prova delle foto · O Girrr</h1><p class="riepilogo">Esiti: ${righe.length - fallite} ok, ${fallite} errori su ${righe.length} confronti. Soglia: ${SOGLIA_PERCENTO}% dei pixel; tolleranza per canale: ${TOLLERANZA_CANALE}/255. Le richieste ai servizi esterni sono bloccate; confrontando una cartella con un indirizzo web, i JSON della base «prima» sono risposte fisse per entrambi i lati. Data normale: ${DATA_NORMALE}; Inverno: ${DATA_INVERNO}.</p><table><thead><tr><th>Tema</th><th>Grafica</th><th>Pagina</th><th>Schermo</th><th>Pixel diversi</th><th>Esito / errori</th><th>Immagini</th></tr></thead><tbody>${tr}</tbody></table></html>`;
  fs.writeFileSync(path.join(output, 'index.html'), html, 'utf8');
  fs.writeFileSync(path.join(output, 'risultati.json'), JSON.stringify({ sogliaPercento: SOGLIA_PERCENTO, tolleranzaCanale: TOLLERANZA_CANALE, confronti: righe }, null, 2));
  return fallite;
}

(async () => {
  let prima, dopo, browser;
  try {
    const args = argomenti();
    const output = path.resolve(args['--output'] || path.join(process.cwd(), 'foto-qa'));
    fs.mkdirSync(output, { recursive: true });
    prima = await preparaBase(args['--prima']);
    dopo = await preparaBase(args['--dopo']);
    baseDatiFissi = prima;
    originiDiverse = !(prima.localeRoot && dopo.localeRoot) && prima.base !== dopo.base;
    browser = await chromium.launch({ headless: true });
    const righe = [];
    const diffPagina = await browser.newPage({ viewport: { width: 32, height: 32 } });
    const pagine = PAGINE.map(([nome, file]) => ({ nome, file })).filter(x => !args['--pagina'] || args['--pagina'].includes(x.nome));
    const schermi = SCHERMI.filter(x => !args['--schermo'] || args['--schermo'].includes(x.nome));
    const grafiche = GRAFICHE.filter(x => !args['--grafica'] || args['--grafica'].includes(x.nome));
    const date = [[DATA_NORMALE, 'normale'], [DATA_INVERNO, 'inverno']].filter(([, nome]) => !args['--tema'] || args['--tema'].includes(nome));
    if (!pagine.length || !schermi.length || !grafiche.length || !date.length) throw new Error('Nessuna pagina, grafica, tema o schermo corrisponde ai filtri richiesti.');
    for (const [data] of date)
      for (const grafica of grafiche)
        for (const { nome, file } of pagine)
          for (const schermo of schermi) {
            const r = await confronta(browser, prima, dopo, schermo, data, grafica, { nome, file }, output, diffPagina);
            righe.push(r);
            console.log(`${r.stato} · ${r.tema} · ${r.grafica} · ${r.pagina} · ${r.schermo} · ${r.percento.toFixed(4)}%${r.rifatta ? ` · Rifatta (primo scatto ${r.rifatta.percentoPrimo.toFixed(4)}%)` : ''}`);
          }
    const fallite = scriviRapporto(output, righe);
    await diffPagina.close();
    console.log(`Rapporto: ${path.join(output, 'index.html')} · ${righe.length} confronti · ${fallite} errori`);
    process.exitCode = fallite ? 1 : 0;
  } catch (e) {
    console.error('Errore: ' + (e.stack || e.message || e));
    process.exitCode = 2;
  } finally {
    for (const stato of contesti.values()) await stato.contesto.close().catch(() => {});
    if (browser) await browser.close().catch(() => {});
    if (prima && prima.server) prima.server.close();
    if (dopo && dopo.server) dopo.server.close();
  }
})();

