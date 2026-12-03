(function () {
  'use strict';

  var form = document.getElementById('consigli-form');
  var testo = document.getElementById('consiglio-testo');
  var caratteri = document.getElementById('consiglio-caratteri');
  var esito = document.getElementById('consigli-esito');
  var lista = document.getElementById('consigli-lista');
  var chiave = 'girrr-consigli-prototipo-v70';

  var TIPI = ['consiglio', 'reclamo', 'parere', 'idea'];

  function valido(voce) {
    return !!voce && typeof voce === 'object' && TIPI.indexOf(voce.tipo) >= 0 &&
      typeof voce.testo === 'string' && voce.testo.trim() !== '' && typeof voce.stato === 'string' && voce.stato !== '';
  }

  // Storage non disponibile, JSON rotto o di forma diversa: si riparte da un elenco vuoto, senza errori.
  function leggi() {
    try {
      var dati = JSON.parse(localStorage.getItem(chiave) || '[]');
      return Array.isArray(dati) ? dati.filter(valido) : [];
    } catch (errore) {
      return [];
    }
  }

  function avvisa(messaggio) {
    esito.hidden = false;
    esito.textContent = messaggio;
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
      avvisa('Scrivi un messaggio prima di salvarlo.');
      return;
    }
    var dati = leggi();
    dati.unshift({
      tipo: tipo,
      testo: messaggio,
      contatto: document.getElementById('consiglio-contatto').value.trim(),
      stato: 'salvato in questo browser'
    });
    try {
      localStorage.setItem(chiave, JSON.stringify(dati.slice(0, 20)));
    } catch (errore) {
      // Storage disattivato o pieno: il modulo resta compilato, così il testo non si perde.
      avvisa('Non è stato possibile salvare in questo browser (memoria disattivata o piena). Il testo resta nel modulo.');
      return;
    }
    form.reset();
    caratteri.textContent = '0';
    avvisa('Salvato solo in questo browser. Nel prototipo il messaggio non viene inviato a Gianluca.');
    disegna();
  });

  disegna();
})();
