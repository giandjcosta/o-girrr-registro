# Due idee per la 7.0 · VSCode

## 1. Diario personale della giornata

**Cosa vede chi usa l'app:** una pagina breve nella propria area mostra la storia della propria squadra nell'ultima giornata: punto guadagnato o perso, confronto decisivo, cambiamento in classifica, avversario successivo e un riquadro di cosa è successo in un colpo d'occhio.

**Perché serve alla lega:** rende leggibili e personali i dati già presenti, senza introdurre classifiche nuove né modificare i dati ufficiali.

**Quanto lavoro:** medio. La pagina può usare i dati esistenti di `data.json`, `girrr/dati/` e le pagine della squadra; servono una sola pagina per grafica o un tema comune, un test a 320 px e la prova delle due grafiche.

## 2. Mappa delle partenze della settimana

**Cosa vede chi usa l'app:** una riga compatta elenca quante rose iniziano in campo a un certo orario, quanti giocatori sono tra i titolari, quanti non sono ancora confermati e quali sono le scelte della propria squadra. Il tutto resta separato dalle statistiche Fantacalcio.

**Perché serve alla lega:** evita di controllare risultati separati prima delle partite e rende più facile vedere le scelte comuni della lega.

**Quanto lavoro:** medio-grande. Dipende dalla qualità e dalla frequenza dei dati delle formazioni già gestiti da Codex; serve una forma dati nuova, controlli sui dati mancanti, cache leggera e prova dei cambi di orario.
