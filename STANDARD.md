# Standard di O Girrr · come è fatto il sito, in un posto solo

**Stato: approvato da Gianluca il 29 novembre 2026** (proposta di Claude, accettata così com'è). Vale per tutti gli assistenti (Claude, ChatGPT, Grok, Copilot, Perplexity…) e per Gianluca. I valori che erano «proposta» sono decisi; i passi in fondo si fanno uno per rilascio.

Perché esiste: il sito è diventato grande (53 pagine × 2 grafiche, 113 file di codice per 4,2 MB, 209 file multimediali per 70 MB, Supabase, 11 workflow, 40 script di calcolo, Radio, Giornale in PDF, skin). Le regole c'erano già, ma sparse in cinque file e con valori diversi da pagina a pagina (tendine da 0,30 a 0,65 s, da 15 a 83 colori scritti a mano per pagina). Questo file dice **il valore giusto** per ogni cosa; gli altri file dicono **come si lavora**:

| File | Cosa contiene |
|---|---|
| `STANDARD.md` (questo) | Valori e modelli: movimento, scorrimento, pesi, grafica, front-end, back-end, prove, cosa si tocca e cosa no |
| `REGOLE-LAVORO.md` | Come si lavora: rami, commit, PR, rilascio, ricerca dei guasti, passaggio di consegne |
| `AGENTS.md` | Regole del progetto: Lega e Stadio, skin, tre livelli di scrittura, cosa serve il «Vai» |
| `REGOLE-VERSIONI.md` | Messaggio e changelog delle versioni |
| `LIBRERIE.md`, `prove/ELENCO.md` | Elenco delle librerie esterne e delle prove |

**Regola d'oro:** un valore si scrive una volta sola, in una variabile, e tutte le pagine la usano. Mai numeri o colori scritti a mano nelle pagine nuove. Se un valore non va bene si cambia la variabile, non la pagina.
**Come si cambia uno standard:** lo decide Gianluca; si cambia qui con la data e il motivo, poi si applica a tutto il sito nello stesso rilascio. Le eccezioni si scrivono qui, non solo nel codice.

---

## 1. Movimento (transizioni e animazioni)
Le variabili stanno in `temi/evento-loader.js` (attivo in tutte le pagine, anche senza skin) e, dalla 6.9, anche nel file comune `assets/base.css` (§ 4). In JavaScript i millisecondi si leggono con `girrrMs('cambio')` (e `tendina`, `pagina`, `tocco`, `lento`), mai scritti a mano.

| Cosa si muove | Variabile | Valore |
|---|---|---|
| Tendine: apertura e chiusura (riepilogo, partite, Albo, Derby, Totogirrr, Versioni, Notifiche) | `--girrr-tendina` / `--girrr-tendina-ms` | 0,48 s (decisione di Gianluca, 29/11) |
| Cambio di scheda e di contenuto (Classifica → Risultati, Campionato → Champions Cup) | `--girrr-cambio` | 0,32 s |
| Cambio di pagina (dissolvenza) | `--girrr-pagina` | 0,32 s |
| Risposta al tocco (pulsante premuto, scheda che si accende) | `--girrr-tocco` | 0,15 s |
| Movimenti lunghi dei dati (barre dei grafici, colori del Tabellone che cambiano) | `--girrr-lento` | 0,6 s (decisione di Gianluca, 30/11) |
| Andamento di tutti i movimenti | `--girrr-curva` | `cubic-bezier(.22,.61,.36,1)` |

- Si anima solo `opacity`, `transform` e `grid-template-rows` (le tendine). Mai `width`, `top`, `left`, `margin` o `height` misurata in JavaScript, salvo le tendine di `v55/ui.js`.
- Niente animazioni infinite sopra i contenuti; lo sfondo può muoversi piano (neve, griglia), solo con `transform`.
- Niente `backdrop-filter` (vetro sfocato) sopra sfondi che si muovono: sui telefoni rallenta.
- Con «riduci movimento» tutto fermo (`prefers-reduced-motion: reduce`).
- **Un solo codice per ogni movimento** (già in `REGOLE-LAVORO.md` § 1).

## 2. Scorrimento
- La pagina scorre **solo in verticale**. Nessuna pagina scorre di lato, a nessuna larghezza da 320 px in su.
- Le **file** (schede, giornate, pillole, partite del Campo) scorrono **solo a destra e a sinistra**, mai in alto e in basso: elenco unico in `temi/evento-loader.js`; una fila nuova si aggiunge lì.
- Nelle file: `scroll-snap` morbido, niente barra di scorrimento visibile, la voce scelta si porta in vista con **un solo** `scrollIntoView` (o `scrollTo`), mai due codici insieme.
- Niente riquadri con lo scorrimento verticale dentro la pagina (una tabella lunga si apre in una tendina o in una pagina sua). Eccezione già esistente: la Curva, che è un'app a sé.
- Tocco minimo **44 × 44 px** su telefono.

## 3. Pesi (quanto può pesare)
Valori massimi; misurati dopo la compressione. Chi li supera lo scrive nella PR con il motivo.

| Cosa | Massimo | Formato |
|---|---|---|
| Pagina (HTML + JS + CSS propri, senza dati e immagini) | 300 KB | — |
| Un file `.js` o `.css` nuovo | 60 KB | — |
| Foto o sfondo per telefono | 250 KB, lato lungo 1600 px | WebP (JPEG se serve) |
| Foto o sfondo per PC e TV | 400 KB, lato lungo 2560 px | WebP |
| Immagine con trasparenza (loghi, cornici, schede della skin) | 120 KB | WebP con alfa o PNG compresso |
| Icone | 4 KB | SVG |
| Skin intera (tutto `temi/<id>/`) | 2 MB | — |
| Video della giornata | 4 MB | MP4 H.264 |
| Caratteri | massimo 3 famiglie per grafica, solo i pesi usati | Google Fonts o copia locale |

- Le immagini si caricano solo nelle pagine che le usano; quelle sotto la prima schermata con `loading="lazy"`.
- Sul telefono si serve la versione piccola (`image-set` o `@media`), su PC e TV quella grande.

**Peso dei repository (decisione di Gianluca, 1° dicembre 2026).** GitHub consiglia di restare sotto 1 GB per repository (tetto di 100 MB per file) e conta anche la storia in `.git`, che non si riduce togliendo i file.
- **Soglia di allarme: 850 MB** per repository. Chi se ne accorge (anche `Ramificazioni` o il controllo a mano con `du -sh .git`) lo scrive in cima a `STATO.md` e si ferma con le aggiunte pesanti finché Gianluca decide.
- Niente file binari pesanti nel repository (video, audio, ruote Python, copie di prova): vanno nelle release di GitHub o si rigenerano. Quello che si vuole tenere in `lab/` pesa al massimo 5 MB per file.
- Non si riscrive la storia per alleggerire (cambierebbe gli hash citati in `STATO.md`, nelle release e nelle PR). Se un repository si riempie se ne apre un secondo; l'ipotesi di collegare altro a GitHub Pages si valuta solo allora.
- Il codice nuovo (per esempio il Mantra) va nel repository del sito, che oggi pesa circa 90 MB.

## 4. Grafica (UI)
- **Colori, caratteri, spazi e angoli sono variabili.** Un file comune `assets/base.css` con le variabili di Lega e Stadio (`--girrr-rosso`, `--girrr-azzurro`, `--girrr-oro`, `--girrr-testo`, `--girrr-fondo`…), caricato da tutte le pagine. Le pagine nuove usano solo quelle; le vecchie si convertono quando si toccano.
- **Colori fissi** (`AGENTS.md`): Campionato rosso, Champions Cup azzurra; nella Lega rosso e azzurro, nello Stadio tutto oro. Le skin cambiano atmosfera, non il significato dei colori.
- **Caratteri:** Inter per i testi; Barlow Condensed per numeri e titoli sportivi; Lobster per i titoli dello Stadio. Una skin può aggiungere al massimo un carattere suo (Inverno: Cinzel).
- **Spazi:** multipli di 4 px (4, 8, 12, 16, 24, 32). **Angoli:** Lega 4/14 px, Stadio 12 px, pillole e cerchi tondi.
- **Componenti, uno per tipo:** riquadro, scheda, fila di schede, pillola, cerchio della giornata, tendina, pulsante principale, pulsante secondario, avviso. Ognuno ha un solo modello nel CSS comune; le pagine non ne inventano di nuovi senza chiederlo.
- **Testi:** maiuscola dopo il punto e dopo «·», «Derby» maiuscolo, tre livelli di scrittura (`AGENTS.md`).
- Ogni pagina funziona da 320 px alla TV (1920×1080 a densità doppia).

## 5. Front-end (pagine)
- Niente compilazione: HTML, CSS e JavaScript così come sono. Un file per novità, dentro `(function(){ 'use strict'; … })()`, classi con il prefisso della novità (`REGOLE-LAVORO.md` § 8).
- **Lega e Stadio:** finché sono due copie, ogni modifica va in tutte e due con lo stesso script di rilascio. Obiettivo a lungo termine (approvato il 29/11, cantiere da programmare con Gianluca): una pagina sola con le due grafiche come temi, come già fanno le skin.
- **Versione nell'indirizzo** (`?v=`) a ogni file `.js` o `.css` cambiato.
- Se il database o un file non risponde, il riquadro non compare e la pagina resta intera; nessun errore nuovo in console.
- Le skin non cambiano le pagine: solo `temi/<id>/` più una riga in `temi/evento-loader.js`.

## 6. Back-end (dati, database, workflow)
- **Supabase** (progetto `qmjqfgmvimsuxvghetgi`): tutto passa da funzioni che controllano il codice della squadra, mai tabelle aperte. Ogni modifica è un file `sql/<argomento>-<versione>.sql` con in testa il ritorno indietro, provato su PostgreSQL locale (`prove/v*/postgres_*.py`) e applicato solo con il «Vai» di Gianluca.
- **Workflow e calcoli** (`calcoli/`, `.github/workflows/`): Python 3, rieseguibili (due giri = stesso risultato), ognuno scrive solo i suoi file, si fermano se manca un dato invece di inventarlo («Dato non conservato»).
- **File JSON pubblici** (`data.json`, `girrr/dati/…`): chi li scrive è uno solo, scritto in testa allo script; la forma dei dati si annota in `prove/ELENCO.md` con la prova che la controlla.
- **Servizi a pagamento** (voci della Radio, Gemini): mai lanciati per prova; una puntata si rifà solo se lo chiede Gianluca.

## 7. Prove (test)
Prima di ogni consegna, sempre:

| Prova | Cosa controlla | Strumento |
|---|---|---|
| Schermi | 320 → TV, nessuno scorrimento laterale, nessun errore in console | `prove/prova_schermi_56.js` |
| File, tendine e movimento | nessuna fila che scorre in verticale; ogni durata è un valore unico; tutte le pagine a 320, 390 e 1280 px | `prove/v69/prova_standard.js` (anche nelle PR) |
| Pesi | file nuovi o cambiati entro i limiti del § 3 | `prove/v69/prova_pesi.py` (anche nelle PR) |
| Tocco vero sul telefono | posizioni e scorrimenti con `touchscreen.tap` | Playwright |
| Skin | accensione e spegnimento per data, edizioni | `temi/prova_evento.js` |
| Calcoli | risultati attesi su dati fissi | `prove/prova_*.py` |
| Database | funzioni SQL su PostgreSQL locale | `prove/v*/postgres_*.py` |
| Browser | Chromium, WebKit e Firefox | `registro-browser-qa.yml` |

- Nomi: `prove/v<versione>/prova_<cosa>.js|py`; ogni prova ha in testa cosa controlla e come si lancia, ed è elencata in `prove/ELENCO.md`.
- Si dice sempre cosa è stato provato davvero e cosa no (per esempio «Safari su iPhone non disponibile»).

## 8. Cosa si tocca a mano e cosa no

| Si cambia a mano | Non si tocca a mano (si rigenera o lo scrive un workflow) |
|---|---|
| `temi/<skin>/`, `rilascio/rXYZ/` (script e patch), `calcoli/*.py`, `sql/`, `prove/`, i documenti `*.md` | `data.json`, `formazioni.json`, `toto-quote.json`, `riepiloghi/`, `calcoli/*.json` (tranne `moviola-manuale.json`), `girrr/dati/`, `versioni.json` (solo con `aggiungi.py`) |
| Il Lab solo tramite gli script `lab.py` dei rilasci e delle skin | `lab/integrata-62/` a mano, `ufficiale/src/sito/` (copia di `gh-pages`), `anteprima/pubblicata/`, `archivio.html`, `registro-stato.json` |
| `gh-pages` solo con gli script di rilascio, dopo il «Vai» | Rami e commit di altri; mai push forzati |

- **Una fonte sola** per ogni modifica (lo script di rilascio); da lì si generano Lab e sito.
- Si sovrascrive un file intero solo se è nostro e lo sostituisce tutto (un'immagine, uno script nuovo); altrimenti si cambia il testo esatto con lo script che si ferma se il file è cambiato.

---

## Da fare per mettere in pratica lo standard (un passo per rilascio)
1. ~~Variabili del movimento e passaggio di tutte le transizioni~~: 6.9 (`rilascio/r69/applica.py`; Curva e skin escluse, § 2).
2. ~~`assets/base.css` con colori, caratteri, spazi e componenti~~: 6.9; le pagine nuove lo usano da subito.
3. ~~Prova delle file e delle tendine nei controlli delle PR~~: 6.9 (`prove/v69/prova_standard.js`, workflow `standard-qa.yml`).
4. ~~Controllo dei pesi nelle PR~~: 6.9 (`prove/v69/prova_pesi.py`, solo i file nuovi o cambiati).
5. Alleggerire le immagini già online più pesanti: dalla 6.9 tabelloni e copertine nascono leggeri (`scripts/png_leggero.py`); restano i PNG già pubblicati (passaggio unico al rilascio, con il «Vai»), i PDF del Giornale e `curva-banca.js`, `entrata-b.css` sopra i 60 KB (`notte-tropicale.css` diviso con `compatta.py` nella 6.9.5).
