/* O Girrr · 7.0 (Claude, 3 dicembre 2026): effetti tra le pagine, la «i» di ogni pagina e la guida.
   Caricato in <head> subito dopo temi/evento-loader.js (lo mette rilascio/r70/effetti/applica.py), perché pageswap e pagereveal
   vanno ascoltati prima del primo disegno della pagina. */
/* Claude, 3 dicembre 2026 · 7.0 · Effetti tra le pagine (stile in assets/base.css). Questo file è
   in <head> in tutte le pagine: gli ascoltatori devono esserci prima che la pagina nuova si mostri.
   Prima di ogni foto del passaggio: nome al titolo e al pulsante «‹» (uno solo per pagina, altrimenti il browser salta il
   passaggio) e direzione: «indietro» verso la Home o col tasto Indietro, «avanti» negli altri casi. */
/* 7.0 (Claude, 4 dicembre 2026) · Riapri dove eri (Gianluca): nell'app installata, se il telefono la chiude mentre sei fuori,
   al rientro si riparte dalla pagina, dalla scheda (le pagine la scrivono nell'indirizzo) e dal punto dove eri, non dalla Home.
   Solo alla prima pagina di una nuova apertura e solo se si parte dalla Home; vale 2 ore (Gianluca). Nel browser normale non cambia niente. */
(function () {
  try {
    var app = (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true;
    if (!app) return;
    var K = 'girrr-dove', ORE = 2;
    var primo = !sessionStorage.getItem('girrr-aperta'); sessionStorage.setItem('girrr-aperta', '1');
    var home = /\/girrr\/(?:index\.html)?$/.test(location.pathname) && !location.search && !location.hash;
    if (primo && home) {
      var d = JSON.parse(localStorage.getItem(K) || 'null');
      if (d && typeof d.url === 'string' && Date.now() - d.t < ORE * 36e5 && d.url !== location.href && new URL(d.url).origin === location.origin) {
        sessionStorage.setItem('girrr-scorri', String(d.y || 0));
        document.documentElement.style.visibility = 'hidden'; /* niente lampo della Home */
        location.replace(d.url); return;
      }
    }
    var salva = function () { try { localStorage.setItem(K, JSON.stringify({ url: location.href, y: Math.round(window.scrollY || 0), t: Date.now() })); } catch (_) {} };
    addEventListener('pagehide', salva);
    document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'hidden') salva(); });
    var y = +sessionStorage.getItem('girrr-scorri');
    sessionStorage.removeItem('girrr-scorri');
    if (y > 0) addEventListener('load', function () { setTimeout(function () { scrollTo(0, y); }, 300); });
  } catch (_) {}
})();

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
