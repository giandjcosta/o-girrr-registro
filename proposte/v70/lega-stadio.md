# Lega e Stadio con un solo codice · Piano del passo 3 della 7.0

Claude, 3 dicembre 2026. Piano approvato a grandi linee da Gianluca il 1° dicembre («da fare, assolutamente»; `LAVORI-IN-CORSO.md`); qui il dettaglio, da confermare. Solo Lab e registro: il sito vero non cambia.

## Il problema
Ogni pagina esiste due volte: `girrr/NOME.html` (Lega) e `stadio/girrr/NOME.html` (Stadio). Ogni correzione va fatta in tutte e due, e quando una delle due viene dimenticata nascono i guasti (percorsi sbagliati, versioni `?v=` diverse, stili persi).

## Quanto sono diverse oggi (misura del 3 dicembre su `lab/integrata-62`)
Misura con `python3 rilascio/r70/lega-stadio/genera.py lab/integrata-62 --misura`. «Dopo le regole» conta le righe che restano diverse quando lo Stadio è generato dalla Lega con le regole fisse descritte più sotto (percorsi, grafica nel `<body>`, fondo della prima apertura).

| Pagina | Righe diverse oggi | Dopo le regole | Cosa resta |
|---|---:|---:|---|
| `campo.html` | 7 | **0** | Niente: fatta nel Lab (vedi sotto) |
| `notifiche.html` | 14 | **0** | Fatta nel Lab (blocco `skin-nuova` dal segnaposto) |
| `versioni.html` | 12 | **0** | Fatta nel Lab, come Notifiche |
| `derby.html` | 19 | 8 | Lo stesso blocco più il carattere dello Stadio (`font/originali.css`) |
| `rivalita.html` | 17 | 8 | Come il Derby |
| `albo.html` | 22 | 9 | Come il Derby, più un percorso dentro il JavaScript (`fetch('../data.json')`) |
| `curva.html` | 19 | 9 | Carattere dello Stadio e percorsi dentro il JavaScript |
| `giornale.html` | 21 | 9 | Come il Derby |
| `statistiche.html` | 18 | 9 | Come il Derby |
| `squadre.html` | 19 | 10 | Come il Derby |
| `index.html` | 40 | 21 | Stile e percorsi, da guardare una riga per volta |
| `tabellone.html` | 46 | 30 | Stile proprio dello Stadio (classifica arrotondata, oro) |
| `app.html` | 37 | 35 | Stile e codice: è la pagina più grande (360 KB) |
| `totogirrr.html` | 45 | 35 | Stile e codice |

Ci sono anche **file uguali al 100 % in tutte e due le cartelle**: `curva-banca.js` (172 KB), `grafica.js`, `transizioni.js`, `storia.js`, `pub.js`, `novita-badge.js`, `novita-dati.js` e le immagini `albo-alloro.png`, `carriera-microfoni.png`, `girrr-sport.png`. Quasi uguali: `novita.js`, `ospite.js` e `derby.js`, con una o due righe diverse.

Nota: `rivalita.html`, `squadre.html`, `statistiche.html` e `totogirrr.html` non hanno ancora una sorgente in `ufficiale/src/sito/`, perché esistono solo su `gh-pages` (avviso del guardiano). Prima di unificarle vanno portate tra le sorgenti, copiandole da `gh-pages` con `ufficiale/allinea.py`.

## Come si uniscono
**Una sola sorgente per pagina: quella della Lega.** La pagina dello Stadio non si scrive più a mano: la genera `rilascio/r70/lega-stadio/genera.py` con regole fisse, uguali per tutte le pagine.
1. **Percorsi.** Da `stadio/girrr/` si sta una cartella più in basso. Quindi `../X` diventa `../../X`, un file che esiste solo nella Lega (`v55/`, `v60/`, `dati/`…) diventa `../../girrr/X`, e un file che c'è in tutte e due resta com'è. Per ora la regola tocca solo gli attributi `src` e `href`.
2. **Grafica.** Nel `<body>`, `data-skin`, `data-v53-skin` e `data-v53-skinname` passano da `lega` a `stadio`.
3. **Fondo della prima apertura.** `html{background-color:#1d2a52}` (Lega) diventa `#141d3d` (Stadio): sono gli stessi due colori in tutte le 6 pagine che lo hanno.
4. **Blocchi solo dello Stadio.** Nella Lega un segnaposto di una riga, `<!--stadio:NOME-->`, nel punto dove lo Stadio ha il blocco; il generatore lo sostituisce con `rilascio/r70/lega-stadio/stadio-NOME.css`, un solo file per tutte le pagine. Il primo è `skin-nuova` (2603 byte, uguale in 10 pagine). Il blocco resta in linea com'è oggi: niente file nuovo da caricare sul sito e niente `?v=`.
5. **Avviso.** Subito dopo `<!doctype html>` la copia dello Stadio dice che è generata e da dove: «non cambiarla a mano».

**Ogni grafica tiene la sua faccia.** Le differenze vere dello Stadio stanno nell'unica sorgente:
- lo stile in regole `body[data-skin=stadio] …`, come già fa il Campo;
- quello che si ripete in più pagine (il blocco `skin-nuova`, il carattere Lobster) sta in un solo file del generatore (`stadio-NOME.css`) e finisce in linea nelle pagine dello Stadio. Un file `assets/stadio.css` caricato dal sito serve solo se un giorno conviene alla cache del telefono: per ora no;
- i percorsi dentro il JavaScript (`fetch('../data.json')`) diventano una regola in più del generatore, solo per le stringhe che cominciano con `../`, provata pagina per pagina. In alternativa si possono scrivere a partire da una costante della pagina.

**Indirizzi invariati.** `girrr/NOME.html` e `stadio/girrr/NOME.html` restano dove sono, per segnalibri, link e app installate.

**Deciso da Gianluca il 3 dicembre: «Vai con la pagina generata».** L'alternativa era con la pagina dello Stadio *generata* (questa proposta), oppure passare più avanti a *una sola pagina che sceglie la grafica* mentre si apre. Consiglio la prima strada: il sito resta fatto di file normali, non c'è JavaScript in più all'apertura, e la si prova byte per byte. La seconda strada si può fare dopo, quando tutte le pagine saranno generate.

## In che ordine
Una pagina per volta, dalla più vicina. Ogni pagina è un passo con le sue prove:
1. **Campo** (0 righe dopo le regole): **fatto nel Lab**, vedi sotto.
2. **Notifiche e Versioni**: **fatte nel Lab** (3 dicembre, scelta di Gianluca: pagina generata).
3. **Derby e Albo**: **fatti nel Lab** (4 dicembre). Nella Lega il segnaposto `<!--stadio:skin-nuova-->`; tolto dallo Stadio un secondo collegamento a `font/originali.css` (solo `@font-face`, era già caricato in testa); nell'Albo i dati si leggono con `(/\/stadio\//.test(location.pathname)?'../../':'../')+'data.json'`. Il generatore accetta un `<body>` senza grafica (Derby e Albo la scelgono dallo script comune).
4. **Curva**: come il passo 3, più le immagini dei riepiloghi.
5. **Giornale, Squadre, Statistiche, Rivalità**, dopo averle portate tra le sorgenti ufficiali.
6. **Home (`index.html`), Tabellone**: si guarda una riga per volta che cosa è stile e che cosa è codice.
7. **Spogliatoio (`app.html`) e Totogirrr**: sono le più grandi, vanno per ultime.
8. **File uguali** (`curva-banca.js`…): restano due copie identiche, ma le scrive il generatore. Lo Stadio potrebbe anche caricare il file della Lega, però cambierebbe l'indirizzo dei file nella cache del telefono: si decide alla fine.

## Come si torna indietro
- **Nel Lab o nel registro:** si toglie la pagina da `UNIFICATE` in `genera.py`. La copia dello Stadio resta un file normale e si può di nuovo cambiare a mano. Oppure `git revert` del commit.
- **Sul sito, quando arriverà il rilascio:** la pagina generata è un file normale, uguale a quella di prima tranne la riga dell'avviso, quindi basta `git revert` del commit su `gh-pages`. Per il Campo il rilascio cambia solo una riga, il commento in cima allo Stadio.

## Prove (per ogni pagina)
1. **`genera.py CARTELLA --controlla`** su `lab/integrata-62` e, al rilascio, su `ufficiale/src/sito` e sulla copia di `gh-pages`. Deve dire «Diverse: 0»: nessuno ha cambiato a mano la copia dello Stadio. Da aggiungere ai controlli delle PR insieme al guardiano.
2. **Rieseguibile:** il secondo giro di `genera.py` deve dare «File cambiati: 0».
3. **Prova delle foto** (`prove/v70/foto/prova_foto.js`, PR #168): «prima» è il Lab di `main`, «dopo» è il Lab con la pagina generata. Lega e Stadio, grafica normale e Inverno, 320, 390, 1280 e TV. Deve dare 0 errori, e si guarda che i pixel diversi siano davvero 0.
4. **Prova dello standard** (`prove/v69/prova_standard.js`) sulle due pagine: niente scorrimento laterale a 320 px e nessun errore JavaScript.
5. Prove su tutti gli schermi e browser come da regole (`prove/prova_schermi_56.js`, `registro-browser-qa.yml` nella PR).

## Prima pagina fatta nel Lab: il Campo
- `UNIFICATE = ['campo.html']` in `rilascio/r70/lega-stadio/genera.py`.
- Senza l'avviso, la pagina generata è **uguale byte per byte** alla copia dello Stadio di oggi, sia in `lab/integrata-62` sia in `ufficiale/src/sito`. Nel Lab la copia dello Stadio ha in più solo la riga dell'avviso.
- `genera.py` rieseguito: «File cambiati: 0». `--controlla`: «Diverse: 0».
- **Prova delle foto**, `main` contro questo ramo, pagina Campo, due giri: 16 confronti per giro (Lega e Stadio × normale e Inverno × 4 schermi), **0 pixel diversi, 0 errori, nessun errore JavaScript nuovo**.
- **Prova dello standard** su `girrr/campo.html` e `stadio/girrr/campo.html` a 320, 390 e 1280 px: «Tutto nello standard».
- Da qui in poi una modifica al Campo si fa solo in `girrr/campo.html` e si rilancia `genera.py`.

## Seconda tappa nel Lab: Notifiche e Versioni (3 dicembre)
- `UNIFICATE = ['campo.html', 'notifiche.html', 'versioni.html']`; regola nuova dei blocchi solo dello Stadio, primo blocco `stadio-skin-nuova.css`.
- Lega: una riga in più per pagina (il segnaposto, un commento HTML). Stadio: identico byte per byte a prima, tranne la riga dell'avviso.
- `genera.py`: secondo giro «File cambiati: 0»; `--controlla`: 3 pagine, «Diverse: 0».
- Prova delle foto, `main` contro il ramo, Notifiche, Versioni e Campo, due giri da 48 confronti: 0 errori. Pixel diversi 0 nel primo giro, 3 nel secondo (Notifiche, Inverno, Lega, 390 px), cioè lo stesso rumore di arrotondamento che la stessa cartella dà contro sé stessa. Nessuna foto rifatta, nessun errore JavaScript nuovo.
- Prova dello standard sulle quattro pagine a 320, 390 e 1280 px: «Tutto nello standard».
