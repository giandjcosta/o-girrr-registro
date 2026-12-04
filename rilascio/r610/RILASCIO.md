# Rilascio 6.10 · La stagione riavvolta a storie

Claude, 4 dicembre 2026. «Vai» di Gianluca del 4 dicembre: «Vai 6.10 e post in Curva da Girrr Sport annunciando». Tipo: **aggiornamento medio**.

## Cosa è andato online
- **Home (Lega e Stadio):** `girrr/v70/riavvolto-storia.js?v=610`, caricato da `girrr/index.html` e `stadio/girrr/index.html`. «Il tuo Riavvolto 2026» sta subito sotto l'avviso della versione, anche con le skin (`order:1!important`), fino al 6 gennaio 2027 compreso, ora italiana.
- **Pagina nuova `riavvolto/`:** copia di `lab/riavvolto/` con i percorsi `../integrata-62/` diventati `../`. Contiene `index.html`, `dati.json`, `brani/anteprime.json` e `foto/`.
  - Novità rispetto al Lab di prima: la ✕ torna alla Home da cui sei entrato (con un link diretto porta a `girrr/`) e la dissolvenza tra le pagine, come nel resto del sito.
- **`versioni.json`:** la 6.10.
- **Non toccato:** `temi/evento-loader.js`. La fila `.rv-fila` scorre già solo di lato da sé (`overflow-y:hidden`), quindi niente nuovo `?v=` su tutte le pagine. Se una skin futura la toccasse, va aggiunta all'elenco della regola.

## Hash
- PR del sito giandjcosta/o-fant-a-girrr#45, ramo `claude/610-rilascio` (commit `b4285ff`).
- **Merge commit su `gh-pages`: `a8445fc88e64eef379fbb1094cfe077aeac9e99b`**.
- Release: https://github.com/giandjcosta/o-fant-a-girrr/releases/tag/v6.10
- Lab: PR #189, #190 e #191 (`bad0324`). Registro: la PR di questo rilascio, con le sorgenti ufficiali, la ✕ e la dissolvenza nel Lab.
- **Curva:** post di Girrr Sport, `curva_adm` id **79** (4 dicembre 2026, 11:41 ora italiana), 238 caratteri:
  > GIRRR RIAVVOLTO 2026
  > Nove giornate, 197 gol, 8 Derby e una Curva che non è mai stata zitta: la stagione fin qui, in storie. Dentro c'è anche la tua squadra. Lo trovi in cima alla Home fino al 6 gennaio: guardalo e condividi la tua storia.

## Provato
Prove fatte sulla copia del ramo:
- Home: 8 su 8 (Lega e Stadio, con e senza skin, 320 e 1280 px).
- Storie: 206 su 206.
- Schermi: 11 profili.
- ✕: torna a Lega, a Stadio e, da link diretto, alla Home.
- `guardiano.py --sito` verde.

Sul sito vero, su iPhone 13 e iPhone SE, Lega e Stadio:
- l'avviso «È uscita la 6.10» e sotto il Riavvolto, a 14 px;
- la storia si apre e la ✕ torna alla Home;
- console pulita, niente scorrimento laterale.

**Non provati:** Safari, Firefox e telefoni veri, e l'audio su un iPhone vero.

## Correzione nella stessa 6.10 (PR #46, `0b313da`)
- Musica: un solo lettore che cambia brano, così su iPhone continua quando le storie vanno avanti da sole.
- Squadra: solo dal codice verificato con il `lock` di `data.json`; niente scelta della squadra, niente `riavvolto-squadra`.
- Indietro: `git revert -m 1 0b313dab745f8643bde201263c9f3962d8b1bd54` su `gh-pages` (torna la 6.10 del mattino).

## Come tornare indietro
- **Sito:** `git revert -m 1 a8445fc88e64eef379fbb1094cfe077aeac9e99b` su `gh-pages`. Torna la 6.9.6.
- **Registro:** poi il `git revert` del commit della PR di questo rilascio su `main`, altrimenti il Guardiano diventa rosso.
- **Post:** se serve toglierlo, `delete from curva_adm where id = 79` (serve il «Vai»).
