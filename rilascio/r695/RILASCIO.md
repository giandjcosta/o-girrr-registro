# Rilascio 6.9.5 · La Home d'inverno in ordine

Claude, 3 dicembre 2026. «Vai» di Gianluca del 3 dicembre («fai il deploy della 6.9.5»). Tipo: **correzione minore**.

## Cosa è andato online
`rilascio/r695/applica.py` su `gh-pages` (21 file, secondo giro «File cambiati: 0») e la voce 6.9.5 di `versioni.json`:
- Home: «La tua lega, oggi» con il titolo sopra le notifiche (Lega e Stadio, `girrr/v55/ui.js`, `?v=695` nelle 14 pagine).
- Skin Inverno: ordine della Home (avviso, Leghe Fantacalcio, «La tua lega, oggi», la tua squadra, Giornale, ultima giornata, «Tutto il Girrr», Curva). Stesso ordine nella Notte Tropicale, che ora ha sorgente e CSS divisi (`notte-tropicale-a.css` e `-b.css`).
- Tabellone, Classifica: su PC e TV una linea si disegna sotto il nome della squadra al passaggio del mouse o al focus (dalla 6.9.4 il sottolineato si era perso).
- Provato e poi tolto per scelta di Gianluca: il bordo oro della tua partita nel Campo con le skin. Restano «La tua partita» e il nome in oro.

## Hash
- PR del sito giandjcosta/o-fant-a-girrr#42, ramo `claude/695-rilascio` (ultimo commit `16657ec`).
- **Merge commit su `gh-pages`: `5d8a99c5bfd315b2e6c093f5772470f128c1bb3d`** (base `4ab86dd`).
- Registro: PR giandjcosta/o-girrr-registro#169 (sorgenti ufficiali e Lab).

## Come tornare indietro
- Sito: `git revert -m 1 5d8a99c5bfd315b2e6c093f5772470f128c1bb3d` sul ramo `gh-pages` di `o-fant-a-girrr`. Torna la 6.9.4.
- Registro: dopo il revert del sito, `git revert` del commit della PR #169 su `main`, altrimenti il Guardiano diventa rosso.

## Prove
- Copia di `gh-pages`: Home, Tabellone e Campo in Lega e Stadio, senza skin, Inverno e Notte Tropicale, 320/390/1280 px: niente scorrimento laterale, 0 errori in console prima e dopo; `prove/v69/prova_standard.js` «Tutto nello standard».
- `prove/v70/guardiano.py --sito` sulla copia aggiornata: «Esito: Verde».
- Foto in `foto/`. Non provati: Safari e Firefox veri, telefoni e TV veri.
