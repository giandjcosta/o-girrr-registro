/* Claude, 3 dicembre 2026 · 7.0 · Classifica viva (prototipo nel Lab, Tabellone di Lega e Stadio).
   Quando la Classifica si ridisegna (giornata prima o dopo), ogni squadra scivola dal suo posto vecchio a quello nuovo e i
   punti contano dal valore vecchio al nuovo. Durata --girrr-lento (STANDARD.md § 1, movimenti lunghi dei dati); con
   «riduci movimento» niente. Non tocca il disegno della tabella: guarda #tab (la pagina lo sostituisce tutto a ogni giornata) e si ricorda posti
   e punti per squadra. Osserva solo i figli diretti, così i punti che contano non la fanno ripartire. */
(function () {
  'use strict';
  var board = document.getElementById('tab');
  if (!board || !window.MutationObserver || !Element.prototype.animate) return;
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var prima = null;  // squadra → {y, pt}, per tipo di tabella (Campionato o gironi)
  function ms() {
    var v = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--girrr-lento-ms'));
    return v > 0 ? v : 600;
  }
  function leggi() {
    var tabelle = board.querySelectorAll('table'), mappa = {};
    [].forEach.call(tabelle, function (t) {
      var y0 = t.getBoundingClientRect().top;
      [].forEach.call(t.querySelectorAll('tbody tr'), function (tr) {
        var a = tr.querySelector('.sqlink'), pt = tr.querySelector('td.pt');
        if (a) mappa[a.textContent.trim()] = { tr: tr, y: tr.getBoundingClientRect().top - y0, pt: pt ? +pt.textContent : NaN, cella: pt };
      });
    });
    return { tipo: tabelle.length, righe: mappa };
  }
  function conta(cella, da, a, durata) {
    var t0 = performance.now();
    (function passo(t) {
      var k = Math.min(1, (t - t0) / durata), e = 1 - Math.pow(1 - k, 3);
      cella.textContent = String(Math.round(da + (a - da) * e));
      if (k < 1) requestAnimationFrame(passo);
    })(t0);
  }
  function anima() {
    var ora = leggi(), durata = ms();
    if (prima && prima.tipo === ora.tipo) {
      Object.keys(ora.righe).forEach(function (n) {
        var r = ora.righe[n], v = prima.righe[n];
        if (!v) return;
        var dy = v.y - r.y;
        if (Math.abs(dy) > 1) r.tr.animate([{ transform: 'translateY(' + dy + 'px)' }, { transform: 'none' }],
          { duration: durata, easing: 'cubic-bezier(.22,.61,.36,1)' });
        if (r.cella && isFinite(v.pt) && isFinite(r.pt) && v.pt !== r.pt) conta(r.cella, v.pt, r.pt, durata);
      });
    }
    prima = ora;
  }
  var attesa = 0;
  new MutationObserver(function () { cancelAnimationFrame(attesa); attesa = requestAnimationFrame(anima); })
    .observe(board, { childList: true });
})();
