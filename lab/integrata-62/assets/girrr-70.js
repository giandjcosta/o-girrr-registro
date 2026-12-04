/* O Girrr · 7.0 (Claude, 3 dicembre 2026): effetti tra le pagine, la «i» di ogni pagina e la guida.
   Caricato in <head> subito dopo temi/evento-loader.js (lo mette rilascio/r70/effetti/applica.py), perché pageswap e pagereveal
   vanno ascoltati prima del primo disegno della pagina. */
/* Claude, 3 dicembre 2026 · 7.0 · Effetti tra le pagine (stile in assets/base.css). Questo file è
   in <head> in tutte le pagine: gli ascoltatori devono esserci prima che la pagina nuova si mostri.
   Prima di ogni foto del passaggio: nome al titolo e al pulsante «‹» (uno solo per pagina, altrimenti il browser salta il
   passaggio) e direzione: «indietro» verso la Home o col tasto Indietro, «avanti» negli altri casi. */
(function () {
  'use strict';
  var INDIETRO = 'a.back, a.brand, a[data-home]';
  // «‹» e il marchio portano sempre indietro, anche quando non vanno alla Home (le Squadre tornano al Tabellone).
  document.addEventListener('click', function (e) {
    try { if (e.target.closest && e.target.closest(INDIETRO)) sessionStorage.setItem('girrr-verso', 'indietro'); } catch (_) {}
  }, true);
  function verso(a) {
    try {
      if (sessionStorage.getItem('girrr-verso') === 'indietro') return 'indietro';
      if (a.navigationType === 'traverse' && a.from && a.entry) return a.entry.index < a.from.index ? 'indietro' : 'avanti';
      return /\/(index\.html)?$/.test(new URL(a.entry.url).pathname) ? 'indietro' : 'avanti';
    } catch (_) { return 'avanti'; }
  }
  function nomina() {
    var t = document.querySelector('header h1, .hero h1') || document.querySelector('h1');
    var b = document.querySelector(INDIETRO);
    if (t && t.getClientRects().length) t.style.viewTransitionName = 'girrr-titolo';
    if (b && b.getClientRects().length) b.style.viewTransitionName = 'girrr-indietro';
  }
  function prepara(vt, attivazione) {
    if (!vt) return;
    nomina();
    try { if (attivazione && vt.types) vt.types.add(verso(attivazione)); } catch (_) {}
  }
  window.addEventListener('pageswap', function (e) { prepara(e.viewTransition, e.activation); });
  window.addEventListener('pagereveal', function (e) {
    prepara(e.viewTransition, window.navigation && navigation.activation);
    try { sessionStorage.removeItem('girrr-verso'); } catch (_) {}
  });
})();

/* 7.0 (Claude, 3 dicembre 2026) · La «i» e la guida: girrr/v70/info.js e guida.js, cercati a partire da questo file (assets/). */
(function () {
  try {
    var io = document.currentScript && document.currentScript.src;
    if (!io) return;
    ['info', 'guida'].forEach(function (nome) {
      var s = document.createElement('script');
      s.src = new URL('../girrr/v70/' + nome + '.js?v=70', io).href; s.defer = true;
      document.head.appendChild(s);
    });
  } catch (_) {}
})();

/* 7.0 (Claude, 3 dicembre 2026) · Con la 7.0 si riparte da zero per tutti (Gianluca): una volta sola per browser si
   dimenticano la copertina «Entra» delle skin e il vecchio Benvenuto. Gira qui, in <head>, prima delle skin.
   La guida (girrr/v70/guida.js) poi ricorda tutto per squadra, uguale su telefono e PC. */
(function () {
  try {
    if (localStorage.getItem('girrr-70-azzerato')) return;
    for (var i = localStorage.length - 1; i >= 0; i--) {
      var k = localStorage.key(i);
      if (k && (k.indexOf('w_entrata_') === 0 || k === 'girrr-benvenuto')) localStorage.removeItem(k);
    }
    localStorage.setItem('girrr-70-azzerato', '1');
  } catch (_) {}
})();
