/* O Girrr · Guida della 7.0 (Claude, 3 dicembre 2026; proposta C scelta da Gianluca).
   - Home: schede da sfogliare di lato con la panoramica di tutto il Girrr. Le foto sono della grafica base, senza skin
     (girrr/v70/guida/lega-N.jpg e stadio-N.jpg, si rifanno con prove/v70/foto_guida.js): non vanno rifatte per ogni skin.
   - Ogni altra pagina, la prima volta: visita guidata corta (una luce sul menu o blocco, una riga, «Avanti»).
   - Ultimo passo: la «i», che spiega la pagina nei dettagli e porta alle Regole.
   Una volta sola per squadra: con il codice inserito (localStorage 'fg') lo stato sta su Supabase (guida_stato,
   guida_segna, sql/guida-70.sql), uguale su telefono e PC; da ospite resta in questo browser. Dalla 7.0 si riparte
   da zero per tutti (chiave nuova 'girrr-guida-70'). ?guida=1 la riapre per le prove. La carica assets/girrr-70.js. */
(function () {
  'use strict';
  if (window.GIRRR_GUIDA) return; window.GIRRR_GUIDA = true;
  if (!document.querySelector || !window.JSON) return;

  var K = 'girrr-guida-70';
  var DBU = 'https://qmjqfgmvimsuxvghetgi.supabase.co', DBK = 'sb_publishable_qPhimkrF4iUvIad7JPoH8A_i-eOqG7n';
  var forza = /[?&]guida=1\b/.test(location.search);
  var stadio = /\/stadio\//.test(location.pathname);
  var piano = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var QUI = (document.currentScript && document.currentScript.src) || location.href;
  var acc = stadio ? 'var(--girrr-oro,#ffd166)' : 'var(--girrr-rosso,#d62839)';

  /* ---------- Quale pagina ---------- */
  function pagina() {
    var p = location.pathname, h = (location.hash || '').replace('#', '');
    var m = p.match(/\/girrr\/([a-z]+)\.html$/);
    if (!m && /\/girrr\/$/.test(p)) return 'index';
    if (!m) return /\/(index\.html)?$/.test(p) ? 'spogliatoio' : null;
    if (m[1] === 'app') return /^(sport|carriera)$/.test(h) ? 'app-' + h : 'index';
    return m[1];
  }

  /* ---------- Memoria: browser e, con il codice, Supabase ---------- */
  function locali() { try { return JSON.parse(localStorage.getItem(K) || '{}') || {}; } catch (e) { return {}; } }
  function salvaLocale(l) { try { localStorage.setItem(K, JSON.stringify(l)); } catch (e) {} }
  function squadra() {
    try { var o = JSON.parse(localStorage.getItem('fg') || '{}'); if (o && o.team && o.code) return o; } catch (e) {}
    return null;
  }
  function rpc(fn, corpo, ms) {
    var ctl = window.AbortController ? new AbortController() : null;
    var t = ctl && setTimeout(function () { ctl.abort(); }, ms || 2500);
    return fetch(DBU + '/rest/v1/rpc/' + fn, {
      method: 'POST', signal: ctl ? ctl.signal : undefined,
      headers: { apikey: DBK, Authorization: 'Bearer ' + DBK, 'Content-Type': 'application/json' },
      body: JSON.stringify(corpo)
    }).then(function (r) { if (t) clearTimeout(t); if (!r.ok) throw new Error('rpc ' + r.status); return r.json(); });
  }
  /* Unisce lo stato del server con quello del browser; quello che il server non sa ancora glielo manda. */
  function statoUnito() {
    var l = locali(), sq = squadra();
    if (!sq) return Promise.resolve(l);
    return rpc('guida_stato', { p_team: sq.team, p_code: sq.code }).then(function (lista) {
      var mancano = [];
      (lista || []).forEach(function (x) { l[x] = 1; });
      Object.keys(l).forEach(function (x) { if ((lista || []).indexOf(x) < 0) mancano.push(x); });
      salvaLocale(l);
      if (mancano.length) rpc('guida_segna', { p_team: sq.team, p_code: sq.code, p_pagine: mancano }).catch(function () {});
      return l;
    }).catch(function () { return l; }); /* senza rete o tabella non ancora creata: vale il browser */
  }
  function segna(chiave) {
    var l = locali(); l[chiave] = 1; salvaLocale(l);
    var sq = squadra();
    if (sq) rpc('guida_segna', { p_team: sq.team, p_code: sq.code, p_pagine: [chiave] }).catch(function () {});
  }

  /* ---------- Testi ---------- */
  function trova(f) { return function () { return f(); }; }
  function conTesto(sel, re) { return trova(function () { return [].filter.call(document.querySelectorAll(sel), function (e) { return re.test(e.textContent); })[0]; }); }

  /* Schede della Home: [titolo, testo, foto]. Brevi: i dettagli stanno nella «i». */
  var SCHEDE = [
    ['Benvenuto su O Girrr', 'La nostra lega di fantacalcio, raccontata come un campionato vero. In un minuto ti mostriamo cosa trovi e dove.', 1],
    ['Oggi al Girrr', 'Il riepilogo per la tua squadra: notifiche, risultati e cosa succede adesso. Entra con la tua squadra per vederlo tutto.', 1],
    ['La partita da guardare', 'La sfida più sentita della prossima giornata, spesso un Derby. Toccala per aprirla nel Campo.', 1],
    ['Classifica e Stagione', 'Le prime della classifica e i numeri della stagione: giornate, gol, pareggi. Toccali per aprire il Tabellone.', 1],
    ['O Giornale del Girrr', 'Dopo ogni giornata esce un numero del Giornale: qui ci sono il titolo e la copertina. «Leggi il giornale» lo apre; i numeri vecchi restano in archivio.', 1],
    ['La giornata in breve', 'Chi è in testa, l\'ultima giornata, il prossimo turno e la Champions Cup, la nostra coppa. Ogni riga apre il suo dettaglio.', 1],
    ['Tutto il Girrr', 'Spogliatoio: entri con il codice della squadra. Girrr Sport: TV, Giornale e Radio. Tabellone: classifiche e risultati. Totogirrr: i pronostici. Albo d\'oro: storia e record. Carriera: il tuo percorso da allenatore.', 1],
    ['Curva e Notifiche', 'La Curva è il social della lega: post, personaggi e discussioni. Le Notifiche raccolgono le novità che ti riguardano, anche sul telefono.', 1],
    ['Regole e «i»', 'Le Regole sono tutte in un posto. In ogni pagina il cerchio «i» in basso a sinistra la spiega nei dettagli. Quando entri in una pagina nuova, ti mostriamo i suoi menu.', 0]
  ];

  /* Da ospite (?ospite=1) niente codice squadra e niente Totogirrr: queste schede cambiano testo. */
  var OSPITE_TESTI = {
    1: 'Il riepilogo della lega: notifiche, risultati e cosa succede adesso. Sei ospite: guardi tutto, senza entrare con una squadra.',
    6: 'Girrr Sport: TV, Giornale e Radio. Tabellone: classifiche e risultati. Albo d\'oro: storia e record. Carriera: il percorso degli allenatori.'
  };

  /* Visite guidate: [dove, testo]. Si salta un passo se la pagina non lo mostra. */
  var I = ['.gi-b', 'La «i»: la spiegazione completa di questa pagina e tutte le Regole. Da lì puoi anche rivedere questa guida.'];
  var GIRI = {
    spogliatoio: [['#tabs', 'Lo Spogliatoio: «Entra» con il codice della tua squadra; poi Svincolati, Infortunati e Calendario. Dopo l\'ingresso compare anche la tua Rosa.']],
    tabellone: [
      ['nav.giornata-nav', 'Le schede: Classifica, Risultati, Numeri e Campo della giornata.'],
      ['.sw', 'Scegli la competizione: Campionato o Champions Cup.'],
      ['.gs', 'Con le frecce cambi giornata.'],
      ['a.sqb', '«Le squadre»: rosa, risultati e forma di ognuna.'],
      ['details.reg', 'Le Regole del Campionato e della Champions Cup: punti, gol, colonne e Derby.'], I],
    campo: [
      ['#matches', 'Le partite della giornata: tocca quella che vuoi vedere.'],
      ['#comp-sw', 'Campionato o Champions Cup.'],
      ['#confronto', 'Il confronto: risultato, formazioni, voti e Fantapunti di ogni giocatore.'],
      [conTesto('nav', /Rendimento/), 'Salta alle parti della pagina: Confronto, Rendimento, Andamento e Risultati recenti.'], I],
    curva: [
      ['.tabs', 'Quattro elenchi di post: Per te, Seguiti, Squadre e Notizie.'],
      ['#v53sondaggio', 'La Squadra della settimana: le scelte della giornata e il voto dei tifosi.'],
      ['#nav', 'Il menu della Curva: da qui ti muovi, scrivi un post e trovi il tuo profilo.'],
      ['button.ib[data-v="info"]', 'La «i» della Curva: come funziona e le sue regole.']],
    giornale: [
      [conTesto('h2', /\S/), 'L\'ultimo numero: titolo, sommario e copertina da aprire o scaricare.'],
      ['#th', 'I numeri precedenti, uno per ogni giornata.'], I],
    albo: [['.at', 'Le schede dell\'Albo d\'oro: Storia, Le Ere, Titoli, Allenatori, Stagioni, Record, Derby e Albo di Latta. Scorrono di lato.'], I],
    derby: [['.dtab', 'Tre viste: i Derby della Lega, Le rivalità e la Classifica dei Derby.'], ['.at', 'Sei nell\'Albo d\'oro: da qui torni alle altre schede.'], I],
    rivalita: [['.dtab', 'Le rivalità: gli scontri diretti tra due squadre, con vittorie, pareggi e sconfitte.'], I],
    squadre: [['#chips', 'Scegli la squadra: sotto trovi risultati, Champions Cup, forza della rosa, migliori, allenatori e la rosa intera.'], I],
    statistiche: [['h1', 'Le statistiche di chi entra nel sito e cosa guarda: pagina riservata.'], I],
    totogirrr: [[conTesto('nav', /Vincenti/i), 'Le schede del Totogirrr: Partite, Vincenti, Le mie, Classifica, Probabilità, Sfida 1 contro 1, Prestiti e Movimenti.'], I],
    notifiche: [
      ['#v53filters', 'Filtra le novità per argomento: Partite, Classifica, Curva, Derby, Totogirrr, Scambi e Albo.'],
      [conTesto('h3', /Notifiche sul telefono/i), 'Attiva le notifiche sul telefono, così le novità ti arrivano anche a sito chiuso.'], I],
    versioni: [['.vv-seg', 'Messaggio: la novità raccontata al gruppo. Changelog: l\'elenco delle modifiche.'], ['section.vv-v', 'Ogni versione, dalla più recente: toccala per aprirla.'], I],
    'app-sport': [['.seg', 'Girrr Sport: il Giornale della giornata e la Squadra della settimana.'], I],
    'app-carriera': [[trova(function () { var b = document.querySelector('button.nt-tab'); return b && b.parentElement; }), 'La tua carriera da allenatore: Panoramica e Stagione.'],
      [conTesto('h3', /Fiducia del presidente/i), 'La fiducia del presidente: sale e scende con i risultati della tua squadra.'], I]
  };

  function elemento(dove) {
    var e = typeof dove === 'function' ? dove() : document.querySelector(dove);
    if (!e) return null;
    var r = e.getBoundingClientRect();
    return r.width > 0 && r.height > 0 && getComputedStyle(e).visibility !== 'hidden' ? e : null;
  }

  /* ---------- Stile (Lega rossa e dritta, Stadio oro e arrotondato) ---------- */
  var ang = stadio ? 'var(--girrr-angolo-stadio,12px)' : 'var(--girrr-angolo-lega,4px 14px 14px 4px)';
  var tit = stadio ? '400 clamp(22px,7vw,26px) var(--girrr-font-stadio,Lobster,cursive)' : '800 20px var(--girrr-font-testo,Inter,sans-serif)';
  var testoBtn = stadio ? '#1d2a52' : 'var(--girrr-testo,#fbf6ec)';
  var css = ''
    + '.gg{border:0;padding:0;margin:auto;width:min(440px,calc(100% - 24px));max-height:calc(100% - 24px);overflow:hidden;background:var(--girrr-navy,#1d2a52);color:var(--girrr-testo,#fbf6ec);border-radius:' + (stadio ? '20px' : '4px 18px 18px 4px') + ';box-shadow:0 12px 40px rgba(0,0,0,.5);font-family:var(--girrr-font-testo,Inter,system-ui,sans-serif)}'
    + '.gg::backdrop{background:rgba(10,14,32,.75)}'
    + '.gg[open]{animation:ggin var(--girrr-tendina,.48s) var(--girrr-curva,ease) both}.gg[open]::backdrop{animation:ggvelo var(--girrr-tendina,.48s) ease both}'
    + '@keyframes ggin{from{opacity:0;transform:translateY(16px)}}@keyframes ggvelo{from{opacity:0}}'
    + '.gg-in{display:flex;flex-direction:column;max-height:calc(100dvh - 24px);position:relative}'
    + '.gg-in::before{content:"";position:absolute;left:0;top:0;bottom:0;width:' + (stadio ? '0' : '8px') + ';background:' + acc + ';z-index:2}'
    // «Salta» in basso a sinistra, come nella visita: in alto copriva l'interruttore Lega/Stadio della foto (Gianluca, 5 dicembre)
    + '.gg-giu .gg-salta{order:-1;flex:none;border:0;background:none;color:var(--girrr-azzurro-chiaro,#bfe3ff);padding:0 4px;text-decoration:underline;font-weight:700}'
    + '.gg-pista{display:flex;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;scrollbar-width:none;overscroll-behavior-x:contain;touch-action:pan-x;flex:1 1 auto;min-height:0}'
    + '.gg-pista::-webkit-scrollbar{display:none}'
    + '.gg-s{flex:0 0 100%;scroll-snap-align:start;box-sizing:border-box;padding:0 0 8px;overflow-y:auto}'
    + '.gg-ant{position:relative;height:150px;overflow:hidden;background:var(--girrr-fondo,#121a38);border-bottom:2px solid ' + acc + '}'
    + '.gg-ant img{display:block;width:100%;height:100%;object-fit:cover;object-position:top}'
    + '.gg-ico{display:grid;place-items:center;height:150px;background:var(--girrr-fondo,#121a38);border-bottom:2px solid ' + acc + ';font:italic 700 64px Georgia,serif;color:' + acc + '}'
    + '.gg-t{padding:14px 18px 0 ' + (stadio ? '18px' : '24px') + '}'
    + '.gg-t small{display:block;font:800 11px var(--girrr-font-testo,Inter,sans-serif);letter-spacing:.08em;text-transform:uppercase;color:var(--girrr-azzurro-chiaro,#bfe3ff);margin-bottom:4px}'
    + '.gg h2{margin:0 0 6px;font:' + tit + ';line-height:1.15;' + (stadio ? 'color:' + acc : '') + '}'
    + '.gg p{margin:0;font-size:14px;line-height:1.45;color:var(--girrr-azzurro-chiaro,#bfe3ff)}'
    + '.gg-giu{display:flex;align-items:center;gap:8px;padding:12px 16px 16px ' + (stadio ? '16px' : '24px') + ';border-top:1px solid var(--girrr-linea,rgba(255,255,255,.12))}'
    + '.gg-punti{display:flex;gap:6px;flex:1;flex-wrap:nowrap;min-width:0}@media (max-width:380px){.gg-punti{visibility:hidden}}.gg-punti i{width:7px;height:7px;border-radius:50%;background:rgba(255,255,255,.3)}.gg-punti i.on{background:' + acc + '}'
    + '.gg-giu button,.gt-b button,.gg-regole{min-height:44px;padding:0 16px;border-radius:999px;font:800 14px var(--girrr-font-testo,Inter,sans-serif);cursor:pointer}'
    + '.gg-indietro,.gt-indietro{border:1px solid var(--girrr-linea,rgba(255,255,255,.25));background:transparent;color:var(--girrr-testo,#fbf6ec)}'
    + '.gg-avanti,.gt-avanti{border:0;background:' + acc + ';color:' + testoBtn + '}'
    + '.gg-regole{display:inline-flex;align-items:center;margin-top:12px;border:1px solid ' + acc + ';color:var(--girrr-testo,#fbf6ec);text-decoration:none}'
    + '.gg button:focus-visible,.gt button:focus-visible,.gg-regole:focus-visible{outline:2px solid ' + acc + ';outline-offset:2px}'
    /* Visita guidata: luce sul blocco (il resto della pagina si scurisce) e fumetto */
    + '.gt{position:fixed;inset:0;z-index:2147483000;pointer-events:none}'
    + '.gt-luce{position:fixed;border-radius:' + (stadio ? '14px' : '6px') + ';box-shadow:0 0 0 3px ' + acc + ',0 0 0 100vmax rgba(8,12,28,.72);transition:top var(--girrr-cambio,.32s) var(--girrr-curva,ease),left var(--girrr-cambio,.32s) var(--girrr-curva,ease),width var(--girrr-cambio,.32s) var(--girrr-curva,ease),height var(--girrr-cambio,.32s) var(--girrr-curva,ease)}'
    + '.gt-velo{position:fixed;inset:0;pointer-events:auto}'
    + '.gt-b{position:fixed;left:12px;right:12px;max-width:420px;margin:0 auto;pointer-events:auto;background:var(--girrr-navy,#1d2a52);color:var(--girrr-testo,#fbf6ec);border-radius:' + ang + ';box-shadow:0 10px 32px rgba(0,0,0,.5);padding:14px 16px 14px ' + (stadio ? '16px' : '22px') + ';font-family:var(--girrr-font-testo,Inter,system-ui,sans-serif);overflow:hidden}'
    + '.gt-b::before{content:"";position:absolute;left:0;top:0;bottom:0;width:' + (stadio ? '5px' : '8px') + ';background:' + acc + '}'
    + '.gt-b small{display:block;font:800 11px var(--girrr-font-testo,Inter,sans-serif);letter-spacing:.08em;text-transform:uppercase;color:var(--girrr-azzurro-chiaro,#bfe3ff)}'
    + '.gt-b p{margin:4px 0 12px;font-size:15px;line-height:1.4}'
    + '.gt-r{display:flex;gap:8px;align-items:center}.gt-r .gt-salta{margin-right:auto;border:0;background:none;color:var(--girrr-azzurro-chiaro,#bfe3ff);padding:0 4px;text-decoration:underline}'
    + '.gt-b{animation:gtin var(--girrr-cambio,.32s) var(--girrr-curva,ease) both}@keyframes gtin{from{opacity:0;transform:translateY(8px)}}'
    + '@media (prefers-reduced-motion:reduce){.gg[open],.gg[open]::backdrop,.gt-b{animation:none}.gt-luce{transition:none}}'
    + '@media print{.gg,.gt{display:none}}';
  function stile() { if (document.getElementById('gg-stile')) return; var s = document.createElement('style'); s.id = 'gg-stile'; s.textContent = css; document.head.appendChild(s); }

  /* ---------- Schede della Home ---------- */
  function anteprima(box, i) {
    if (!SCHEDE[i][2]) { box.className = 'gg-ico'; box.textContent = 'i'; return; }
    var im = document.createElement('img'); im.alt = ''; im.decoding = 'async';
    im.onerror = function () { box.className = 'gg-ico'; box.textContent = 'i'; };
    im.src = new URL('guida/' + (stadio ? 'stadio' : 'lega') + '-' + (i + 1) + '.jpg?v=70', QUI).href;
    box.appendChild(im);
  }
  function schede(fine) {
    stile();
    var d = document.createElement('dialog'); d.className = 'gg'; d.setAttribute('aria-labelledby', 'gg-t0');
    d.innerHTML = '<div class="gg-in"><div class="gg-pista" tabindex="-1"></div>'
      + '<div class="gg-giu"><button type="button" class="gg-salta">Salta</button><div class="gg-punti" aria-hidden="true"></div><button type="button" class="gg-indietro">Indietro</button><button type="button" class="gg-avanti">Avanti</button></div></div>';
    var pista = d.querySelector('.gg-pista'), punti = d.querySelector('.gg-punti');
    SCHEDE.forEach(function (s, i) {
      var sez = document.createElement('section'); sez.className = 'gg-s'; sez.setAttribute('aria-roledescription', 'scheda');
      sez.setAttribute('aria-label', (i + 1) + ' di ' + SCHEDE.length);
      var ant = document.createElement('div'); ant.className = 'gg-ant'; sez.appendChild(ant);
      var t = document.createElement('div'); t.className = 'gg-t';
      t.innerHTML = '<small></small><h2></h2><p></p>';
      t.querySelector('small').textContent = (i + 1) + ' · ' + SCHEDE.length;
      t.querySelector('h2').textContent = s[0]; t.querySelector('h2').id = 'gg-t' + i;
      t.querySelector('p').textContent = window.OSPITE && OSPITE_TESTI[i] || s[1];
      if (i === SCHEDE.length - 1) {
        var a = document.createElement('a'); a.className = 'gg-regole'; a.href = 'tabellone.html#regole-punti'; a.textContent = 'Apri le Regole';
        t.appendChild(a);
      }
      sez.appendChild(t); pista.appendChild(sez); punti.appendChild(document.createElement('i'));
    });
    document.body.appendChild(d);
    var ora = 0, n = SCHEDE.length, indietro = d.querySelector('.gg-indietro'), avanti = d.querySelector('.gg-avanti');
    function mostra(i, scorri) {
      ora = Math.max(0, Math.min(n - 1, i));
      [].forEach.call(punti.children, function (p, j) { p.classList.toggle('on', j === ora); });
      indietro.hidden = ora === 0;
      avanti.textContent = ora === n - 1 ? 'Entra nella Home' : 'Avanti';
      d.setAttribute('aria-labelledby', 'gg-t' + ora);
      if (scorri) meta = ora, pista.scrollTo({ left: ora * pista.clientWidth, behavior: piano ? 'auto' : 'smooth' });
    }
    var finito = false, meta = null;
    function chiudi() { if (finito) return; finito = true; segna('index'); if (d.open) d.close(); d.remove(); if (fine) fine(); }
    pista.addEventListener('scroll', function () {
      var i = Math.round(pista.scrollLeft / Math.max(1, pista.clientWidth));
      if (meta !== null) { if (i === meta) meta = null; return; } /* scorrimento dei bottoni: si aspetta l'arrivo */
      if (i !== ora) mostra(i, false);
    }, { passive: true });
    ['pointerdown', 'wheel', 'touchstart'].forEach(function (t) { pista.addEventListener(t, function () { meta = null; }, { passive: true }); });
    avanti.addEventListener('click', function () { if (ora === n - 1) chiudi(); else mostra(ora + 1, true); });
    indietro.addEventListener('click', function () { mostra(ora - 1, true); });
    d.querySelector('.gg-salta').addEventListener('click', chiudi);
    d.querySelector('.gg-regole').addEventListener('click', function () { segna('index'); });
    d.addEventListener('cancel', function (e) { e.preventDefault(); chiudi(); });
    d.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); mostra(ora + 1, true); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); mostra(ora - 1, true); }
    });
    d.showModal();
    [].forEach.call(pista.querySelectorAll('.gg-ant'), anteprima);
    mostra(0, false); avanti.focus();
  }

  /* ---------- Visita guidata ---------- */
  function visita(chiave, fine) {
    var passi = (GIRI[chiave] || []).filter(function (p) { return elemento(p[0]); });
    var veri = passi.filter(function (p) { return p !== I && p[0] !== 'button.ib[data-v="info"]'; });
    if (!veri.length) return false; /* la pagina non mostra ancora i suoi menu (per esempio prima di entrare): si riprova la prossima volta */
    stile();
    var g = document.createElement('div'); g.className = 'gt';
    g.innerHTML = '<div class="gt-velo"></div><div class="gt-luce"></div><div class="gt-b" role="dialog" aria-modal="true" aria-labelledby="gt-p"><small></small><p id="gt-p"></p><div class="gt-r"><button type="button" class="gt-salta">Salta</button><button type="button" class="gt-indietro">Indietro</button><button type="button" class="gt-avanti">Avanti</button></div></div>';
    document.body.appendChild(g);
    var luce = g.querySelector('.gt-luce'), b = g.querySelector('.gt-b'), ora = 0, el = null, ultimoFuoco = document.activeElement;
    var indietro = g.querySelector('.gt-indietro'), avanti = g.querySelector('.gt-avanti');
    function piazza() {
      if (!el || !el.isConnected) return;
      var r = el.getBoundingClientRect(), vh = innerHeight, m = 6;
      var top = Math.max(4, r.top - m), bot = Math.min(vh - 4, r.bottom + m);
      luce.style.top = top + 'px'; luce.style.left = Math.max(4, r.left - m) + 'px';
      luce.style.width = Math.min(innerWidth - 8, r.width + 2 * m) + 'px'; luce.style.height = Math.max(24, bot - top) + 'px';
      var alto = b.offsetHeight || 140;
      /* fumetto sotto il blocco se c'è posto, altrimenti sopra, altrimenti in fondo allo schermo */
      if (bot + 12 + alto < vh) { b.style.top = (bot + 12) + 'px'; b.style.bottom = ''; }
      else if (top - 12 - alto > 0) { b.style.top = (top - 12 - alto) + 'px'; b.style.bottom = ''; }
      else { b.style.top = ''; b.style.bottom = 'calc(env(safe-area-inset-bottom,0px) + 12px)'; }
    }
    function mostra(i) {
      ora = i; el = elemento(passi[i][0]);
      g.querySelector('small').textContent = (i + 1) + ' · ' + passi.length;
      g.querySelector('p').textContent = passi[i][1];
      indietro.hidden = i === 0; avanti.textContent = i === passi.length - 1 ? 'Ho capito' : 'Avanti';
      b.style.animation = 'none'; void b.offsetWidth; b.style.animation = '';
      if (el) {
        var r = el.getBoundingClientRect();
        if (r.top < 70 || r.bottom > innerHeight - 180) el.scrollIntoView({ block: r.height > innerHeight * .6 ? 'start' : 'center', behavior: piano ? 'auto' : 'smooth' });
      }
      piazza(); setTimeout(piazza, piano ? 0 : 360); avanti.focus({ preventScroll: true });
    }
    var finito = false, giro;
    function chiudi() {
      if (finito) return; finito = true; segna(chiave);
      removeEventListener('scroll', piazza, true); removeEventListener('resize', piazza); document.removeEventListener('keydown', tasti, true);
      cancelAnimationFrame(giro); g.remove();
      if (ultimoFuoco && ultimoFuoco.focus) try { ultimoFuoco.focus({ preventScroll: true }); } catch (e) {}
      if (fine) fine();
    }
    function tasti(e) {
      if (e.key === 'Escape') { e.preventDefault(); chiudi(); }
      else if (e.key === 'Tab') { /* il fuoco resta nel fumetto */
        var f = [].filter.call(b.querySelectorAll('button'), function (x) { return !x.hidden; });
        var i = f.indexOf(document.activeElement);
        e.preventDefault(); f[(i + (e.shiftKey ? f.length - 1 : 1)) % f.length].focus();
      }
    }
    avanti.addEventListener('click', function () { if (ora === passi.length - 1) chiudi(); else mostra(ora + 1); });
    indietro.addEventListener('click', function () { mostra(ora - 1); });
    g.querySelector('.gt-salta').addEventListener('click', chiudi);
    addEventListener('scroll', piazza, true); addEventListener('resize', piazza); document.addEventListener('keydown', tasti, true);
    (function segui() { piazza(); giro = requestAnimationFrame(segui); })();
    mostra(0);
    return true;
  }

  /* ---------- Quando partire ---------- */
  function libera(poi) {
    /* aspetta che spariscano la copertina della skin («Entra») e ogni finestra aperta */
    if (!document.querySelector('.w-ingresso, dialog[open]')) return poi();
    var mo = new MutationObserver(function () {
      if (!document.querySelector('.w-ingresso, dialog[open]')) { mo.disconnect(); setTimeout(poi, 400); }
    });
    mo.observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['open'] });
  }
  function avvia(chiave, sempre) {
    if (!chiave) return;
    if (chiave === 'index') { if (sempre || forza) schede(); else statoUnito().then(function (l) { if (!l.index) libera(function () { schede(); }); }); return; }
    if (!GIRI[chiave]) return;
    if (sempre || forza) { libera(function () { visita(chiave); }); return; }
    statoUnito().then(function (l) { if (!l[chiave]) libera(function () { visita(chiave); }); });
  }
  /* «Rivedi la guida» nella scheda della «i» */
  window.GIRRR_GUIDA_AVVIA = function () { avvia(pagina(), true); };
  /* La copertina «Entra» vale una volta per squadra: se la squadra l'ha già vista altrove, si chiude da sola. */
  function copertina() {
    var c = document.querySelector('.w-ingresso');
    if (!c) return;
    statoUnito().then(function (l) {
      var b = c.isConnected && c.querySelector('button, a');
      if (l.entra && b && !forza) b.click();
    });
    var mo = new MutationObserver(function () { if (!c.isConnected) { mo.disconnect(); segna('entra'); } });
    mo.observe(document.body, { childList: true, subtree: true });
  }
  function parti() {
    setTimeout(function () {
      copertina();
      setTimeout(function () { avvia(pagina(), false); }, 400);
    }, 600);
  }
  if (document.readyState === 'complete') parti(); else addEventListener('load', parti, { once: true });
  addEventListener('hashchange', function () { var p = pagina(); if (p && p.indexOf('app-') === 0) avvia(p, false); });
})();
