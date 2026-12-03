# Rilascio 6.9.5 · La Home d'inverno in ordine

Claude, 3 dicembre 2026. «Vai» di Gianluca del 3 dicembre (PR #169 del registro approvata da lui). Tipo: **correzione minore** (riordino della Home, nessuna funzione nuova).

## Cosa va online
- `rilascio/r695/applica.py` su una copia di `gh-pages`: 21 file (14 pagine Lega e Stadio con `v55/ui.js?v=695`, `girrr/v55/ui.js`, i tre CSS dell'Inverno, i tre della Notte Tropicale, di cui `notte-tropicale-a.css` e `-b.css` nuovi). Secondo giro: «File cambiati: 0».
- Voce 6.9.5 in `versioni.json` (radice di `gh-pages`, `rilascio/versioni/versioni.json`, `ufficiale/src/sito/versioni.json`: le tre copie uguali).
- Stesso script su `ufficiale/src/sito` (ramo `claude/695-sorgenti`), così il Guardiano resta verde dopo il rilascio.

## Ordine
1. PR del sito `claude/695-rilascio` → `gh-pages` (la unisce Gianluca, «Create a merge commit»).
2. Controllo sul sito vero: Home in Lega e Stadio, console senza errori nuovi.
3. `bash rilascio/versioni/lancia-release.sh 6.9.5` (tag e release su GitHub).
4. PR del registro `claude/695-sorgenti` → `main`, poi il Guardiano sul `main` deve dire «Esito: Verde».

## Hash (da compilare all'unione)
- Commit sul ramo del sito: `e731674` (base `gh-pages` `4ab86dd`).
- Merge commit su `gh-pages`: _da compilare_.
- Merge commit del registro: _da compilare_.

## Come tornare indietro
- Sito: `git revert -m 1 <merge commit>` su `gh-pages`. Torna la 6.9.4: notifiche sopra il titolo, ordine di prima nell'Inverno; `notte-tropicale-a.css` e `-b.css` spariscono insieme al resto.
- Registro: `git revert` del commit di `claude/695-sorgenti` su `main` (dopo quello del sito, altrimenti il Guardiano diventa rosso).

## Foto
`foto/`: Home con skin Inverno, Notte Tropicale e senza skin, Lega e Stadio, telefono (390 px) e computer (1280 px), dalla copia di `gh-pages` dopo lo script. Con una skin accesa lo Stadio mostra le pagine della Lega (grafica unica delle skin, com'è già oggi).
