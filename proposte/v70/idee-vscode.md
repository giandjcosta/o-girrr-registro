# Due idee per la 7.0 · VSCode

## 1. Accessi rapidi personalizzabili

**Cosa vede chi usa l'app:** nella Home può fissare fino a tre ingressi usati spesso, per esempio Tabellone, Le squadre e Riepilogo. Li può riordinare o togliere; la scelta resta sul suo dispositivo.

**Perché serve alla lega:** riduce i passaggi nel menu soprattutto da telefono, senza cambiare classifiche, dati o percorsi già esistenti.

**Quanto lavoro:** piccolo. Preferenze nel browser, limite di tre ingressi e test di scorrimento/ritorno ai valori iniziali.

## 2. Stato e provenienza dei dati

**Cosa vede chi usa l'app:** una pagina «Stato dei dati» indica quando sono stati aggiornati risultati, voti, rose e dati della giornata, e da quale fonte arrivano. Se un dato manca mostra «In attesa» o «Dato non conservato», senza stimarlo.

**Perché serve alla lega:** rende trasparente perché un'informazione non è ancora visibile e aiuta a distinguere un ritardo d'importazione da un dato storico assente.

**Quali orari ci sono davvero** (verificato da Claude su `data.json` del sito il 3 dicembre 2026):
- Voti: `votiTs`, data e ora per giornata.
- Risultati e calcoli della giornata: `calcTs`, data e ora per giornata.
- Dati generali e quotazioni: `updated` e `psDate`, solo la data, senza ora.
- Rose: nessun orario proprio → «Dato non conservato».

**Quanto lavoro:** medio. Riutilizza gli orari elencati sopra; richiede una pagina compatta, controlli sui campi assenti e verifica che gli orari siano mostrati con il fuso italiano corretto.
