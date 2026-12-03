(function () {
  'use strict';

  var form = document.getElementById('consigli-form');
  var testo = document.getElementById('consiglio-testo');
  var caratteri = document.getElementById('consiglio-caratteri');
  var esito = document.getElementById('consigli-esito');
  var lista = document.getElementById('consigli-lista');
  var chiave = 'girrr-consigli-prototipo-v70';

  function leggi() {
    try {
      return JSON.parse(localStorage.getItem(chiave) || '[]');
    } catch (errore) {
      return [];
    }
  }

  function disegna() {
    var dati = leggi();
    lista.textContent = '';
    dati.forEach(function (voce) {
      var li = document.createElement('li');
      var titolo = document.createElement('strong');
      var stato = document.createElement('span');
      var corpo = document.createElement('p');
      titolo.textContent = voce.tipo.charAt(0).toUpperCase() + voce.tipo.slice(1);
      stato.className = 'consiglio-stato';
      stato.textContent = ' · ' + voce.stato.charAt(0).toUpperCase() + voce.stato.slice(1);
      corpo.textContent = voce.testo;
      li.appendChild(titolo);
      li.appendChild(stato);
      li.appendChild(corpo);
      lista.appendChild(li);
    });
  }

  document.querySelectorAll('.consigli-grafica button[data-grafica]').forEach(function (bottone) {
    bottone.addEventListener('click', function () {
      var grafica = bottone.getAttribute('data-grafica');
      if (!grafica) {
        return;
      }
      document.body.setAttribute('data-grafica', grafica);
      document.querySelectorAll('.consigli-grafica [data-grafica]').forEach(function (voce) {
        voce.setAttribute('aria-selected', voce === bottone ? 'true' : 'false');
      });
    });
  });

  testo.addEventListener('input', function () {
    caratteri.textContent = String(testo.value.length);
  });

  form.addEventListener('submit', function (evento) {
    evento.preventDefault();
    var tipo = new FormData(form).get('tipo');
    var messaggio = testo.value.trim();
    if (!messaggio) {
      esito.hidden = false;
      esito.textContent = 'Scrivi un messaggio prima di inviarlo.';
      return;
    }
    var dati = leggi();
    dati.unshift({
      tipo: tipo,
      testo: messaggio,
      contatto: document.getElementById('consiglio-contatto').value.trim(),
      stato: 'preso in considerazione'
    });
    localStorage.setItem(chiave, JSON.stringify(dati.slice(0, 20)));
    form.reset();
    caratteri.textContent = '0';
    esito.hidden = false;
    esito.textContent = 'Salvato solo in questo browser. Nel prototipo il messaggio non viene inviato a Gianluca.';
    disegna();
  });

  disegna();
})();
