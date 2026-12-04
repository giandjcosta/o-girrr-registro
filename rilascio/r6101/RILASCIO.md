# 6.10.1 · La Curva resta dove la leggi (4 dicembre 2026)

Correzione minore chiesta da Gianluca (video da iPhone): nella Curva la pagina saltava in alto dopo un like e, scorrendo, «a caso». «Vai» di Gianluca («Hai il mio vai per tutto»), tipo minore scelto da lui.

## Causa
Safari non tiene ferma la pagina quando cambia l'altezza di ciò che sta sopra: la lista ridisegnata dopo un like (`reagisci` chiama `render()`), i cori nuovi che compaiono in cima con l'orario e le immagini che arrivano dopo. Chrome lo fa da solo (scroll anchoring), Safari no.

## Cosa cambia
- `girrr/v610/curva-ferma.js`, caricato da `girrr/curva.html` e `stadio/girrr/curva.html`: ricorda il primo coro visibile sotto la barra; se la lista cambia altezza (ResizeObserver) lo riporta dov'era. `overflow-anchor:none` su tutta la pagina, così il comportamento è lo stesso in tutti i browser.
- `versioni.json`: 6.10.1, con anche i ritocchi del Riavvolto usciti oggi dentro la 6.10 (canzone fissa per storia, schermo acceso, chiusura scorrendo, pausa con Condividi).

## Prove
- Chromium, copia del sito e sito vero, Lega e Stadio: inserendo contenuto sopra il coro che si legge, senza correzione (come Safari) il coro scende di 558 px; con la correzione resta fermo.
- Versioni (Lega e Stadio), Home e Curva a 320 px: niente scorrimento laterale, console pulita.
- **Non provati:** Safari e iPhone veri (li prova Gianluca).

## Pubblicazione
- Sito: PR giandjcosta/o-fant-a-girrr#51, merge commit `5dc1bf7` (`5dc1bf7cbf4de1563df18cc4f41b1729bfb91580`). Release: https://github.com/giandjcosta/o-fant-a-girrr/releases/tag/v6.10.1

## Come tornare indietro
- Sito: `git revert -m 1 5dc1bf7cbf4de1563df18cc4f41b1729bfb91580` su `gh-pages` (torna la 6.10).
- Registro: `git revert` del commit della PR di questo rilascio su `main`.
