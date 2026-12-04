# Stato del progetto O Girrr

Aggiornato il 4 dicembre 2026. Qui ci sono solo gli ultimi giorni, con la voce più recente in alto. Per cominciare da zero leggi [`INDICE.md`](INDICE.md); per le tappe del progetto [`STATO-storico.md`](STATO-storico.md); per le voci complete fino al 24 novembre [`storico/STATO-fino-al-24-novembre-2026.md`](storico/STATO-fino-al-24-novembre-2026.md).

## In breve

| | |
|---|---|
| **Versione online** | 6.10.1, si legge sempre in [`registro-stato.json`](registro-stato.json) e nelle [release del sito](https://github.com/giandjcosta/o-fant-a-girrr/releases) |
| **Ultima giornata chiusa** | 9ª di campionato e 5º turno di Champions Cup (1° dicembre 2026) |
| **Prossima versione** | 7.0: effetti tra le pagine, Benvenuto, «i» con il menu unico delle Regole, Classifica viva e loghi più leggeri, in prova nel Lab (link nel README); poi menu e diretta «Parziale». Il tipo di aggiornamento lo conferma Gianluca prima del rilascio |
| **Aperto** | Il database ammette 48 ore dalla prima apertura di un voto, la regola del 24 novembre vuole la chiusura al primo calcio d'inizio: in conflitto se il voto si apre in ritardo. Funzione `push-invia` di Supabase ancora a 1 ora (serve un «Vai» a parte). Safari e Firefox su telefono vero non provati |

## Voci recenti

## 4 dicembre 2026 — ONLINE dentro la 6.10.1: The Blues Brothers ovunque, brani del Riavvolto a blocchi, ultima storia (Claude, «Vai» di Gianluca)
- **Sito:** PR giandjcosta/o-fant-a-girrr#52, merge commit **`0f6515b`**. Indietro: `git revert -m 1 0f6515bb69c98bb4ff6f0fbb2c986aa583b12a3b` su `gh-pages`.
- **The Blues Brothers** (Christian ha aggiunto la S su Leghe): il nome si mostrava già con `nomi.js` dal 9 novembre, ma il Riavvolto e la Moviola video non lo caricavano e `scripts/riepilogo.py` scriveva il nome vecchio. Ora tutti e tre mostrano «The Blues Brothers»; la chiave resta «The Blue brothers» (codici, Supabase, `data.json`). I riepiloghi archiviati delle giornate 6-13 restano come sono (li scrive il workflow).
- **Riavvolto, brani:** le storie di un momento si dividono in blocchi di fila, uno per brano (prima andava a giro ogni due storie e alla quinta della Curva tornava DtMF).
- **Riavvolto, ultima storia (corretto dopo, PR giandjcosta/o-fant-a-girrr#53, merge `0d3b869`, indietro `git revert -m 1 0d3b869a67291a1fed46ad2122469a76ca55bdc3`):** avanti dopo l'ultima storia (tocco a destra, freccia destra) chiude il Riavvolto e torna alla Home, come Instagram e Spotify. Tolta la pausa di 1,5 s sui bottoni, che era un errore di lettura della richiesta. Provato in Chromium nel Lab e sul sito vero.
- **Provato:** Chromium, tutte le storie a 320, 390 e 1280 senza squadra e con Grodah, The Blues Brothers e WOA (niente scorrimento laterale, nome vecchio mai, console pulita); tocco subito e dopo 2 s sull'ultima storia. Safari no.
- **Da sistemare:** `prove/riavvolto/prova_riavvolto.js` aspetta i bottoni per scegliere la squadra, tolti quando la squadra è diventata quella del codice: va rifatta con `?squadra=` (nel Lab).

## 4 dicembre 2026 — ONLINE la 6.10.1 «La Curva resta dove la leggi» (Claude, «Vai» di Gianluca, correzione minore)
- **Sito:** PR giandjcosta/o-fant-a-girrr#51, merge commit **`5dc1bf7`**. Release: https://github.com/giandjcosta/o-fant-a-girrr/releases/tag/v6.10.1. Indietro: `git revert -m 1 5dc1bf7cbf4de1563df18cc4f41b1729bfb91580` su `gh-pages`.
- **Cosa:** nella Curva la pagina non salta più dopo un like, all'arrivo di cori nuovi o delle immagini (Safari non tiene ferma la pagina da solo): `girrr/v610/curva-ferma.js` in Lega e Stadio, anche nel Lab. Nel changelog anche i ritocchi del Riavvolto di oggi.
- **Provato:** Chromium (copia e sito vero, Lega e Stadio, 320 px). Safari e iPhone veri no. Dettagli in `rilascio/r6101/RILASCIO.md`.

## 4 dicembre 2026 — ONLINE la 6.10 «La stagione riavvolta a storie» (Claude, «Vai» di Gianluca, aggiornamento medio)
- **Sito:** PR giandjcosta/o-fant-a-girrr#45 unita su `gh-pages`, merge commit **`a8445fc`** (`a8445fc88e64eef379fbb1094cfe077aeac9e99b`). Release: https://github.com/giandjcosta/o-fant-a-girrr/releases/tag/v6.10
- **Tornare indietro:**
  - sito: `git revert -m 1 a8445fc88e64eef379fbb1094cfe077aeac9e99b` su `gh-pages`;
  - registro: `git revert` della PR di questo rilascio su `main`.
- **Cosa:**
  - Girrr Riavvolto in `riavvolto/` alla radice del sito.
  - «Il tuo Riavvolto 2026» nella Home di Lega e Stadio, sotto l'avviso della versione, fino al 6 gennaio compreso.
  - Nuove nel Lab e sul sito: la ✕ per tornare alla Home (nell'app installata non c'è il tasto indietro) e la dissolvenza tra le pagine.
  - `evento-loader.js` non toccato: la fila scorre già solo di lato. Dettagli e foto in `rilascio/r610/`.
- **Curva:** post di Girrr Sport «GIRRR RIAVVOLTO 2026» pubblicato (`curva_adm` id 79), 238 caratteri. Il limite è 280: la bozza di `post-curva.md` era troppo lunga ed è stata accorciata.
- **Provato:**
  - Sulla copia del ramo: Home 8 su 8, storie 206 su 206, 11 schermi, ✕, `guardiano.py --sito` verde.
  - Sul sito vero (iPhone 13 e SE, Lega e Stadio): Riavvolto sotto l'avviso «È uscita la 6.10», storia e ✕ funzionano, console pulita.
  - **Non provati:** Safari, Firefox e telefoni veri.
- **Correzione nella stessa 6.10 (stesso giorno, senza nuovo numero, decisione di Gianluca):** PR giandjcosta/o-fant-a-girrr#46, merge commit **`0b313da`** (`0b313dab745f8643bde201263c9f3962d8b1bd54`); indietro con `git revert -m 1 0b313dab745f8643bde201263c9f3962d8b1bd54`.
  - Su iPhone la musica si spegneva quando le storie andavano avanti da sole: ora c'è un solo lettore che cambia brano.
  - Ognuno vede la propria squadra solo se è entrato con il codice, controllato come nella Home (`lock` di `data.json`); tolta la scelta della squadra e il vecchio ricordo `riavvolto-squadra` (Gianluca vedeva WOA invece di Oranje VC). Senza codice: invito «E la tua squadra?» con «Vai alla Home».
  - Provato: regola di iPhone simulata, 3 brani di fila senza tocchi; codice giusto, ospite e codice sbagliato sulla copia; sul sito vero ospite (Lega) e codice sbagliato (Stadio). Safari vero non provato.
- **Ritocchi nella stessa 6.10 (pomeriggio, «Vai» di Gianluca):** PR giandjcosta/o-fant-a-girrr#47, merge commit **`c5bd88b`** (`c5bd88b2a845535b597edff5a8932a9ec2817366`); indietro con `git revert -m 1 c5bd88b2a845535b597edff5a8932a9ec2817366`.
  - Una canzone per storia (cambia solo tra una storia e l'altra, al massimo due storie per brano); tolta «Ô Neymar».
  - Condividi e In breve: storia e musica ferme finché è aperta la finestra di condivisione, poi ripartono; un tocco per cambiare storia toglie la pausa.
  - Chiusura scorrendo in su o in giù (cerchio che si stringe dal dito, ritorno alla Home di Lega o Stadio); la ✕ solo con il mouse, più Esc. Barre in alto nitide; soli delle squadre senza puntine.
  - Provato in Chromium (Lab, copia del sito e sito vero su iPhone SE e Pixel 7). Safari e telefoni veri non provati.
- **Canzone fissa per ogni storia (sera, «Vai» di Gianluca):** PR giandjcosta/o-fant-a-girrr#48, merge commit **`3a75c65`** (`3a75c65f12cfdb77a63a9a7a7d4e105fdf81ee07`); indietro con `git revert -m 1 3a75c65f12cfdb77a63a9a7a7d4e105fdf81ee07`. Scorrendo a mano avanti e indietro la canzone cambiava: ora ogni storia ha il suo brano (due storie per brano dentro un momento). Provato in Chromium nel Lab, sulla copia e sul sito vero.
- **Barre in alto fuori dalla sfocatura di iPhone (sera, «Vai» di Gianluca):** PR giandjcosta/o-fant-a-girrr#49, merge commit **`68ff005`**; indietro con `git revert -m 1 68ff00526e6220ee9c337f35ef971baafc655524`. Barre e testa 16 px più in basso con un'ombra scura dietro: Safari su iOS 26 sfoca la fascia sotto l'ora. Provato in Chromium; su iPhone vero lo conferma Gianluca.
- **Schermo acceso mentre le storie vanno (sera, «Vai» di Gianluca):** PR giandjcosta/o-fant-a-girrr#50, merge commit **`e0ffffb`**; indietro con `git revert -m 1 e0ffffb58571289f7648972e11060f5028cbee41`. Wake Lock del browser: acceso mentre le storie vanno da sole, libero in pausa, sull'ultima storia, su quelle che aspettano un tocco e a pagina nascosta. Provato in Chromium (Lab, copia e sito vero, con un Wake Lock finto che conta); su iPhone lo conferma Gianluca.
- **Da fare dopo ogni giornata nuova:** `python3 lab/riavvolto/genera.py`, ricontrollo dei testi della Curva in `index.html`, poi copia di `dati.json` (e di `index.html` se cambia) in `riavvolto/` su `gh-pages` (serve il «Vai»). Il 7 gennaio la sezione sparisce dalla Home da sola.

## 4 dicembre 2026 — Girrr Riavvolto: storia nella Home, condivisione e un brano per squadra (Claude, nel Lab)
- **Richiesta di Gianluca (4 dicembre):** un brano comune per la parte della lega e uno diverso per ogni squadra; aprirlo come una storia; condividere la singola storia o tutto il Riavvolto in 1-2 immagini.
- **Home del Lab (Lega e Stadio), come su Spotify (Gianluca, 4 dicembre: in Home, in cima):** `lab/integrata-62/girrr/v70/riavvolto-storia.js`, «Il tuo Riavvolto 2026» sotto l'avviso della versione (che resta sempre il primo blocco) con tre copertine in una fila che scorre solo di lato (`.rv-fila` scorre solo di lato da sola: `evento-loader.js` deve restare uguale al sito, la si aggiunge alla regola al rilascio): Le tue storie, la tua squadra (`?parte=tua`), In breve (`?parte=breve`). Si apre già sulla squadra di chi è entrato con il codice (solo il nome). «Nuovo» finché non lo apri. Il percorso punta al Lab: al rilascio va cambiato.
- **Posto e durata (Gianluca, 4 dicembre):** la sezione ha `order:1!important`, perché la skin Inverno mandava in fondo i blocchi che non conosce (`order:20`) e il Riavvolto finiva sotto il piè di pagina. Resta nella Home **fino al 6 gennaio 2027 compreso (ora italiana), poi va via**: non è una skin, quindi non va nello Spogliatoio. Provato con date finte: il 4 dicembre e il 6 gennaio alle 23:59 c'è, il 7 gennaio alle 00:01 no. PR #191.
- **Post in Curva quando esce:** bozza in `lab/riavvolto/post-curva.md`, da pubblicare con il «Vai» di Gianluca il giorno del rilascio.
- **Condividere:** «Condividi la storia» fa l'immagine 1080x1920 della scheda che vedi (disegnata nel telefono, come «Condividi come immagine», nessuna libreria); «In breve» manda due immagini, il riepilogo della lega e la cartolina della tua squadra.
- **Brani (5 dicembre: anche più di uno per squadra e qualcuno da stadio):** `brani/lega.mp3`, volendo uno per un momento della lega (`derby.mp3`, `coppa.mp3`…), e per ogni squadra uno o più brani divisi sulle sue 7 storie (`grodah.mp3`, `grodah-2.mp3`). Proposte in `brani/LEGGIMI.md`. Senza riga in `BRANI` si va avanti in silenzio e non si chiede il file. **Dal 4 dicembre i brani suonano dall'anteprima di Spotify** (20-30 secondi, il pezzo lo sceglie Spotify): in `BRANI` il codice del link Spotify (campo `sp`), gli indirizzi in `brani/anteprime.json` scritti da `brani/anteprime.py`. Niente account, niente lettore, parte col primo tocco anche su iPhone. Brani scelti con Gianluca (più moderni, ognuno con un senso per la squadra, fino a tre per squadra): tabella in `brani/LEGGIMI.md`. Brano comune della lega: Baianá · Bakermat (scelto da Gianluca). Un brano per momento della lega (gol, Curva, mercato, serie, vetta, finale, Derby, Coppa: GTA VI, funk brasiliano, Bad Bunny, rock, stadio), così l'anteprima non si ripete; I brani di una parte suonano in fila (finita un'anteprima parte la successiva), così non si ripetono; ANNA solo dove ha senso (DÉSOLÉE per l'ultimo in classifica). **Storie da leggere con calma (Gianluca, 4 dicembre):** ogni storia resta il tempo di leggerla (circa 3 parole al secondo, da 8 a 16 secondi; tenere premuto ferma tutto), ingressi più lenti e senza rimbalzo con la curva dello STANDARD, barre con `transform` e niente vetro sfocato. Storie come su Instagram: tocco a destra avanti, a sinistra (un terzo dello schermo) indietro, tenere premuto ferma; con il mouse frecce ‹ › ai lati, e frecce della tastiera; provato su 11 schermi (telefoni iOS e Android, iPad e tablet in verticale e orizzontale, PC 1280 e 1920, monitor 2560, TV). Brani: tenuti quelli che stanno meglio (tolti Bigger e Power Trip). Condivisione invariata: «Condividi la storia» (immagine 1080×1920 della storia) e «In breve» (due immagini).
- **Guida e Home Stadio (Gianluca, 5 dicembre):** «Benvenuto su O Girrr» su una riga anche a 320 px (titolo Stadio `clamp(22px,7vw,26px)`), «Salta» in basso a sinistra (in alto copriva l'interruttore Lega/Stadio della foto), «O FANT A GIRRR · 2026/27» su una riga nella Home Stadio. Foto della guida rifatte con `prove/v70/foto_guida.js`.

## 4 dicembre 2026 — Guida della 7.0 nel Lab, proposta C (Claude)
- **Al posto del Benvenuto** (tolto: `benvenuto.js` e la sua prova): `lab/integrata-62/girrr/v70/guida.js`. Home: 9 schede da sfogliare di lato con la panoramica del Girrr; le foto sono della grafica base, senza skin (`girrr/v70/guida/lega-N.jpg`, `stadio-N.jpg`, si rifanno con `prove/v70/foto_guida.js` solo se cambia la Home). Ogni altra pagina, la prima volta: visita guidata corta (luce sul menu, una riga, «Avanti»), ultimo passo la «i». Nella «i» c'è «Rivedi la guida». `?guida=1` la riapre per le prove. Da ospite cambiano i testi delle schede 2 e 7 (niente squadra, niente Totogirrr).
- **Una volta per squadra, uguale su telefono e PC** (permesso di Gianluca per Supabase, 3 dicembre: dati usati solo per questo, nessun dato passato toccato, codici delle squadre invariati e non da reinserire): applicata a Supabase la migrazione `guida_70` (`sql/guida-70.sql`): schema privato `guida_private.viste` e due funzioni, `guida_stato` e `guida_segna`, che controllano il codice con `curva_chk` e non lo salvano. Ritorno indietro in testa al file SQL. Dalla 7.0 la copertina «Entra» e la guida ripartono da zero per tutti (`assets/girrr-70.js`); con il codice, se la squadra ha già visto la copertina su un altro dispositivo, la copertina si chiude da sola.
- `rilascio/r70/effetti/applica.py` mette `girrr-70.js` anche nello Spogliatoio (radice).
- **Provato:** `prova_guida.js` 70 su 70 (Home Lega e Stadio, senza skin e con Inverno, 320/390/1280; 15 pagine × Lega e Stadio × 320/1280); `prova_guida_sql.py` 20 su 20 su PostgreSQL locale; `prova_info.js` 0 problemi; `prova_standard.js` e `prova_pesi.py` nello standard; ospite a 320 px su tutte le pagine senza errori né scorrimento laterale. **Non provato:** Safari e telefoni veri; le chiamate a Supabase dal Lab (il Lab le blocca: provate solo in SQL).
- **Ferma:** PR #180 (testi della «i» di Grok), da non unire. Prossimo passo: testi dettagliati della «i» (ChatGPT e la presentazione di Gianluca), bottone Regole in Home.
## 4 dicembre 2026 — Girrr Riavvolto, la stagione fin qui a schede (Claude, nel Lab)
- **Richiesta di Gianluca:** un riepilogo della stagione fin qui da condividere, con lo stile e gli effetti dei riepiloghi musicali di fine anno e la grafica della lega.
- **Nel Lab:** `lab/riavvolto/` (collegato dal Lab), grafica alla Wrapped 2026 (sfondo scuro con aloni, numeri giganti, cornici a stella, liste numerate, carte inclinate) con stemmi e loghi della lega. Circa 23 schede della lega (numeri, capolista, classifica, attacco, goleade, 99,5 e Cucchiaio, Derby, Curva con testi e foto dei ragazzi, mercato, «Here we go», conferenze, 8 numeri del Giornale, Champions Cup, serie, riepilogo) e poi 7 schede per la squadra scelta: posizione, giocatori top, partite, media, Curva, tipo di allenatore, riepilogo con «Salva l'immagine» (PNG 1080x1920).
- **Dati:** `lab/riavvolto/genera.py` li legge dai file pubblicati del sito e scrive `dati.json` (con controlli di coerenza); dopo una nuova giornata si rilancia. Testi della Curva e tipi di allenatore scritti a mano in `index.html`. Foto della Curva in `lab/riavvolto/foto/` (escluse una schermata di Instagram e una banconota).
- **Provato:** `prove/riavvolto/prova_riavvolto.js` 0 sbagliati (lega e 10 squadre a 390x844, 5 squadre a 320x568 e 1280x800, PNG di tutte le squadre). **Non provato:** Safari, Firefox, telefoni veri, condivisione dal telefono. Non va sul sito senza il «Vai».

## 4 dicembre 2026 — «Riapri dove eri» nell'app, nel Lab (Claude)
- **Richiesta di Gianluca:** uscito dall'app per qualche minuto, al rientro tornava alla Home. Succede quando il telefono chiude l'app in background: riparte dall'indirizzo d'avvio (`girrr/`).
- **Nel Lab** (`lab/integrata-62/assets/girrr-70.js`): nell'app installata, alla prima pagina di una nuova apertura e solo se si parte dalla Home, si torna alla pagina, alla scheda (scritta nell'indirizzo, per esempio `tabellone.html?sezione=numeri`) e al punto dove eri. Vale 2 ore (Gianluca, 4 dicembre). Nella stessa apertura la Home resta la Home; nel browser normale non cambia niente.
- **Provato:** `prove/v70/prova_riapri.js` 8 su 8 (app simulata, Lega e Stadio). **Non provato:** iPhone e Android veri con l'app installata (l'app installata non si può aprire nelle prove). Sul sito arriva con la 7.0, o prima con il «Vai» di Gianluca.
## 4 dicembre 2026 — ONLINE la 6.9.6 «La tua grafica nello Spogliatoio» (Claude, «Vai» di Gianluca, correzione minore)
- **Sito:** PR giandjcosta/o-fant-a-girrr#44 unita su `gh-pages`, merge commit **`dba95a1`** (`dba95a152d972992e37de1b3a6d8c58f8914d869`). Tornare indietro: `git revert -m 1 dba95a152d972992e37de1b3a6d8c58f8914d869` su `gh-pages`, poi `git revert` delle PR #184 e #186 su `main` del registro (altrimenti il Guardiano diventa rosso). Release: https://github.com/giandjcosta/o-fant-a-girrr/releases/tag/v6.9.6
- **Cosa:** menu «Grafica» dello Spogliatoio sempre visibile con la regola della skin del momento (PR #184) e Quarti, Semi e Finale per intero nella skin Inverno (PR #186). 7 file del sito più `versioni.json`.
- **Controllato sul sito vero:** Spogliatoio a 320 (menu visibile, «Skin Inverno» nell'etichetta, Serie A scelta resta senza skin), Tabellone in Champions Cup (Quarti 80, Semi 70, Finale 78 px), console senza errori, niente scorrimento laterale. Prima, sulla copia di `gh-pages`: `prova_spogliatoio_grafica.js` 10 su 10, `prova_standard.js` nello standard, `guardiano.py --sito` verde. **Non provati:** Safari, Firefox e telefoni veri.

## 4 dicembre 2026 — Skin Inverno: Quarti, Semi e Finale per intero nel Tabellone (Claude)
- **Il guasto (segnalato da Gianluca con una foto):** nella Champions Cup del Tabellone la skin Inverno trasformava anche «Quarti», «Semi» e «Finale» in cerchi da 40 px, e le scritte venivano tagliate. Senza skin erano già pillole larghe (82, 66 e 74 px).
- **Correzione** in `temi/inverno/sorgente/inverno.css`, ricompattata con `compatta.py` e copiata nel Lab e in `ufficiale/src/sito/`: quei tre bottoni restano pillole larghe quanto la scritta, con la cornice di ghiaccio; i numeri delle giornate restano cerchi.
- **Provato:** misure e foto a 390 px con Inverno (Quarti 87, Semi 70, Finale 78 px), senza skin invariato; `prova_standard.js` e `prova_pesi.py` nello standard. **Non provato:** Safari e telefoni veri. Sul sito serve il «Vai» (insieme alla 6.9.6 proposta).
## 4 dicembre 2026 — Spogliatoio: torna il menu «Grafica» durante le skin (Claude)
- **Il guasto (segnalato da Gianluca):** online la skin Inverno nascondeva il menu «Grafica» dello Spogliatoio (regola ereditata dalla Notte Tropicale), quindi non si poteva scegliere lo stile.
- **Regola fissa di Gianluca (4 dicembre 2026), per tutte le skin presenti e future:** nello Spogliatoio il menu «Grafica» è sempre visibile. Con la grafica base (Lega, Stadio o nessuna scelta) si vede la skin del momento, e l'etichetta lo dice («Stile O Girrr · Lega · Skin Inverno»). Chi sceglie un'altra grafica (FantaLab, Leghe, Serie A, Figurine, Notte Tropicale e le prossime, anche fuori dal loro periodo) la tiene sempre, anche durante le skin. Tornando a Lega o Stadio la skin del momento si riaccende.
- **File:** `temi/evento-loader.js` (la skin non si accende nello Spogliatoio se la grafica scelta non è quella base), sorgenti di Inverno e Notte Tropicale ricompattate (tolte le regole che nascondevano menu e voci), `ufficiale/src/sito/index.html` e Lab (etichetta, ricarica quando si passa tra base e grafica scelta).
- **Provato:** `prove/v70/prova_spogliatoio_grafica.js` 10 su 10 (320 e 1280, console pulita, niente scorrimento laterale), foto del menu aperto a 320. **Non provato:** Safari e telefoni veri. Sul sito serve il «Vai» (proposta: 6.9.6, correzione minore).

## 3 dicembre 2026 (pomeriggio) — Unite nel registro le PR #167, #171 e #176 (Claude, con l'«unisci» di Gianluca)
- **#176 · Cose visibili della 7.0** (`6042a04`): nel Lab `lab/integrata-62/` (passaggio morbido tra le pagine, Benvenuto alla prima visita della Home, «i» in ogni pagina con il menu unico delle Regole, Classifica viva nel Tabellone, loghi rimpiccioliti da 1,9 MB a 552 KB). Sul sito si porta con `rilascio/r70/effetti/applica.py`. La prova «Foto prima e dopo» era rossa per le differenze volute (spiegato sulla PR).
- **#167 · Workflow più affidabili** (`15877b8`): il Custode lancia con l'API REST e controlla solo il run con l'identificativo restituito da GitHub; 20 prove in `test_custode.py`. Non ancora sul `main` del sito: serve il «Vai».
- **#171 · Consigli e idee** (`b45f5c1`): prototipo in `lab/v70/consigli/`, proposta `sql/consigli-70.sql` non applicata a Supabase.
- **Aperta:** #170 (testi di Grok), in conflitto con `main`; aspetta il merge di Grok e `testi-finali.md`.

## 3 dicembre 2026 — PR #171 · Consigli e idee (VSCode, poi Claude)
- Prototipo Lega/Stadio in `lab/v70/consigli/` (salva solo nel browser; l'invio a Gianluca è da progettare e approvare); SQL proposto in `sql/consigli-70.sql`, provato solo su PostgreSQL locale (`prove/v70/prova_consigli_sql.py`), non applicato a Supabase. Due idee in `proposte/v70/idee-vscode.md`. Correzioni dopo ChatGPT fatte da Claude (VSCode non è usabile al lavoro). In revisione.
## 3 dicembre 2026 — PR #167 · Workflow più affidabili (VSCode, poi Claude)
- Ramo `vscode/workflow-affidabili`, in revisione. Correzioni dopo ChatGPT fatte da Claude (VSCode non è usabile al lavoro): il marker del Custode scade (6 ore, o subito se il run avviato fallisce), al massimo 2 invii per fase, fallimento segnalato col job rosso; scenario in `test_custode.py`, recupero a mano in `rilascio/r70/WORKFLOW.md`. Niente sul sito vero.
## 3 dicembre 2026 — Sorgenti mancanti nel registro (Claude)
- I 28 file di codice che erano online senza sorgente (avviso del Guardiano: `404.html`, `assets/app.js`, Squadre, Statistiche, Totogirrr, Rivalità, Derby, Storia, novità, transizioni e altri, Lega e Stadio) copiati da `gh-pages` (`5d8a99c`) in `ufficiale/src/sito/`. Da ora li confronta il Guardiano e li riallinea `ufficiale/allinea.py` dopo ogni versione. Il sito non cambia. Resta un solo avviso: `temi/inverno/CREDITI.md`, documento più nuovo nel registro, che va online col prossimo rilascio.
- **Correzione (Claude, 3 dicembre):** dei 28 file, `riepilogo.html` e `moviola-video.html` li riscrivono i workflow del sito (`aggiorna-dati.yml`, `dopo-giornata.yml`): tolti da `ufficiale/src/sito/` e aggiunti ai file senza sorgente del Guardiano, che dopo ogni aggiornamento automatico diventava rosso. Restano 26 file; Guardiano verde sul `gh-pages` di oggi.

## 3 dicembre 2026 — 6.9.5 online «La Home d'inverno in ordine» (Claude, «Vai» di Gianluca)
- **Sito:** PR giandjcosta/o-fant-a-girrr#42 unita su `gh-pages`, merge commit **`5d8a99c`**. Tornare indietro: `git revert -m 1 5d8a99c5bfd315b2e6c093f5772470f128c1bb3d` su `gh-pages`. Scheda: `rilascio/r695/RILASCIO.md`.
- **Cosa:** Home con «La tua lega, oggi» col titolo sopra le notifiche; ordine della Home nelle skin Inverno e Notte Tropicale; linea fluida sotto i nomi della Classifica del Tabellone su PC e TV. Bordo oro della tua partita nel Campo provato e tolto (scelta di Gianluca).
- **Registro:** sorgenti ufficiali e Lab nella PR #169; milestone «6.9.5» e «7.0» create nei due repository (regola in `REGOLE-LAVORO.md` § 11).

## 2 dicembre 2026 — Passo 1 della 7.0: guardiano delle sorgenti unito; 6.9.5 nel Lab (Claude)
- **Guardiano delle sorgenti** unito nel registro con l'«Unisci» di Gianluca (PR #166, `dffb828`): `prove/v70/guardiano.py` e workflow `guardiano-sorgenti.yml` controllano che `ufficiale/src/sito/` e `temi/` siano uguali a `gh-pages` e che i CSS compatti delle skin siano quelli di `compatta.py`. Nelle PR e ogni giorno alle 6:47 UTC. Revisione di VS Code (ha trovato il problema dei ritorni a capo di Windows, corretto anche in `compatta.py`) e approvazione di Grok. Avviso aperto: 28 file di codice online senza sorgente nel registro.
- **6.9.5 · Home invernale** in prova (ramo `claude/695-home-inverno`, `rilascio/r695/applica.py`), sito vero non toccato.
- **Squadra della 7.0**: chi fa cosa e chi rivede chi in `LAVORI-IN-CORSO.md`.

## 1° dicembre 2026 (pomeriggio) — Riordino unito e soglia di peso (Claude, con l'«Unisci» di Gianluca)
- Unite nel registro le PR #159 (STATO), #160 (pulizia, circa 120 MB di file tolti), #161 (INDICE, README, STATO spezzato, release automatiche) e #162 (soglia di allarme a **850 MB** per repository in `STANDARD.md` § 3). Sul sito unita la PR #40 (`AGENTS.md` ridotto) e allineata la copia di `AGENTS.md` su `gh-pages` (solo documento, il sito non cambia).
- Peso su GitHub: registro circa 549 MB, sito circa 89 MB. Storia non riscritta.
- **Da fare da Gianluca:** `bash strumenti/cancella-rami.sh` (206 rami già uniti; dal proxy della sessione non si possono cancellare), poi rilanciare `ramificazioni.yml`.
- **Segnalazione di Gianluca, per la 6.9.3:** nella Home, dentro «Oggi al Girrr», la barra delle notifiche sta sopra il titolo «La tua lega, oggi / Oggi al Girrr» (`girrr/v55/ui.js`, `panel.prepend(live)`, così dalla 5.5). Va messo il titolo in alto e le notifiche sotto, in Lega e Stadio: prima preview nel Lab, poi il «Vai».
- Un controllo WebKit della #161 è fallito per un download di Ubuntu andato in timeout; rilanciato, verde.

## 1° dicembre 2026 (mattina) — Radio, Redazione e voto della settimana della 9ª giornata (Claude)
- **Radio della 9** uscita (`puntata-g09.mp3`, `gh-pages` «Radio Girrr, puntata della giornata 9»), lanciata a mano perché le schedulazioni di GitHub non partivano. Nessun post della Curva della settimana fornito.
- **Giro della Redazione dopo la 9ª** (mancava dalla procedura): `girrr/dati/tifosi-settimane.json` (racconti dei tifosi, scelta della redazione: Grodah) e `girrr/dati/redazione.json` (domande della conferenza per la 10ª) su `gh-pages` (`5b0251f`, `d44fb64`). Dati nel registro con la PR #157.
- **Voto «Squadra della settimana» della 9ª aperto.** Il workflow `tifosi-giornata.yml` rispondeva 400: il database ammette al massimo 48 ore dalla prima apertura, lo script chiude al primo calcio d'inizio della giornata dopo. Tetto una tantum su `main` del sito (`65f9239`, ripristinato con `cc6e112`); poi, con il «Vai» di Gianluca, `UPDATE` della sola colonna `chiude` della riga della 9ª a venerdì 4 dicembre 2026, 19:45 UTC (nessun voto espresso).
- **Radio · apertura di Giulia** non più sempre «un bel caos»: segue la situazione vera (PR #158, `voci-src/copione.py`).
- **Procedura**: proposta la modifica alla skill `chiudi-giornata-girrr` con il passaggio della Redazione subito dopo il Giornale e il limite delle 48 ore.
- **Aperto**: il conflitto tra regola del database (48 ore) e regola del 24 novembre (chiusura al primo calcio d'inizio) quando il voto si apre in ritardo; scheda «Dopo la partita» che si chiude da sola e nuove automazioni (6.9.3); ordine delle due repo e skin per la 7.0.

## 1° dicembre 2026 — ONLINE la 6.9.2 «Pagelle più giuste nel Giornale» (Claude, con il «Vai» di Gianluca, correzione minore)
- **Sito `gh-pages` `4723289`** (PR #38 `bf20c0a`, `versioni.json` `4723289`): nuova formula del voto della settimana in `scripts/pdf_giornale.py` (Fantapunti sull'atteso ogni 5, esito ±1, avversario ±0,5 o ±1 nei casi speciali, minimo 6 se vinci salvo 1-0). Vale dal Giornale n. 10; i Giornali già usciti non cambiano. Nessuna pagina del sito toccata.
- **Provato**: formula su casi di prova e confronto sulle 9 giornate già giocate; non ancora usata in un Giornale vero.
- **Tornare indietro**: `git revert` di `bf20c0a` e `4723289` su `gh-pages`.

## 1° dicembre 2026 — ONLINE la 6.9.1 «Uscite più rapide e Squadre in ordine» (Claude, con il «Vai» di Gianluca, correzione minore)
- **Sito `gh-pages` `1e44fbb`** (PR #37 `eb1a45c`, PR #39 `7a391bb`, `versioni.json` `1e44fbb`): le uscite di una giornata compaiono 20 minuti dopo il calcolo (prima 1 ora) e il selettore di «Le squadre» nella grafica Inverno torna a schede ovali (prima cerchi alti 178 px).
- **Sito `main` `9dff638`** (PR #36): script dei calcoli e Radio con l'attesa di 20 minuti; la Radio parte dopo 25 minuti dal calcolo.
- **Registro**: PR #152, #153, #154 unite; anteprima in `lab/novita-6-9-1.html`.
- **Provato** con Chromium su 16 schermi (prima 32 pagine su 32 con la fila troppo alta, dopo 0 problemi) e sul sito vero (Home, Versioni, Le squadre in Lega e Stadio, console pulita). Safari e Firefox da telefono vero non provati.
- **Resta fuori**: la funzione di Supabase `push-invia` usa ancora 1 ora (serve un «vai» a parte); PR #38 (voto della settimana) in attesa.
- **Tornare indietro**: `git revert` di `1e44fbb`, `7a391bb`, `eb1a45c` su `gh-pages` e di `9dff638` su `main`.

## 1° dicembre 2026 — Chiusa la 9ª giornata di campionato e il 5º turno di Champions Cup (Claude)
- **Importazione** (`gh-pages` `6fa98db`): Serie A 13, letta da Leghe (campionato round 9, Champions Cup round 5, gironi A e B); totali tornati per tutte le squadre. Ora «calcolata» scritta come quella dell'importazione (07:34 UTC), perché su Leghe non si legge l'ora vera: l'uscita slitta di conseguenza.
- **Calcoli dopo la giornata** lanciato a mano sul `main` del sito (run 46599595549, verde): la 9 è in `calcoli/giornate.json`. **Aggiorna statistiche e voti** lanciato a mano (run 46600189765, verde): `votiTs` della 13 scritto.
- **Giornale n. 9** (`gh-pages` `6d69974`): `testi.json`, PDF di 4 pagine, archivio, `tabellone-lega-09.png` e `tabellone-coppa-05.png`. Tema classico (le edizioni Winter partono dal n. 10). Controllo finale: 0 errori.
- Resta: Radio della 9 (serve il post vero della Curva della settimana da Gianluca), Moviola (solo con link), controllo dei post della Curva in scaletta e del sito vero.

## 1° dicembre 2026 — ONLINE la 6.9.4 «La squadra a un tocco dalla classifica» (Claude, con il «Vai» di Gianluca)
- **Sito `gh-pages` `131700a`** (`rilascio/r694/applica.py`):
  - Classifica: il nome apre «Le squadre» su quella squadra, senza icone;
  - Risultati: nomi solo da leggere;
  - Le squadre: schede ovali compatte della skin Inverno, ripristinate.
- **Cosa era successo:** le schede della 6.9.1 erano state cambiate solo sul sito e si erano perse rigenerando il CSS con la 6.9.3. Ora stanno in `temi/inverno/sorgente/inverno.css`.
- **Regola:** ogni ritocco alla skin si fa nella sorgente e si rigenera con `compatta.py`, mai solo nei file compatti del sito.
- **Prove sul sito vero:** 1450 e 390 px, Lega e Stadio, nessun errore.
- **Per tornare indietro:** `git revert 131700a` su `gh-pages`.

## 1° dicembre 2026 — ONLINE la 6.9.3 «Il calendario in ordine» (Claude, con il «Vai» di Gianluca)
- **Sito `gh-pages` `88b07b7` e `344412b`:**
  - skin Inverno: calendario «Tutto il Girrr» con titoli centrati e loghi alla stessa altezza; la tua partita allineata nei Risultati, in Campionato e in Champions Cup (sorgente `temi/inverno/sorgente/inverno.css`, `compatta.py`);
  - Campo: nomi del confronto in maiuscolo a 13 px (`rilascio/r693/applica.py`);
  - `versioni.json` con la 6.9.3 (minore).
- **Sito `main` `9519fa3`** (PR #41): job `giro-dopo-uscita` in «Calcoli dopo la giornata», che rifà Giro di boa e bilanci dopo l'uscita della giornata. Prima la 9ª era rimasta fuori perché gli avvii a orario di GitHub saltano.
- **Release su GitHub:** v6.9.3 creata con il testo della prima uscita. La sessione non può modificare le release, quindi la scheda non ha le due voci aggiunte dopo.
- **Per tornare indietro:** `git revert 344412b 88b07b7` su `gh-pages`, `git revert -m 1 9519fa3` sul `main` del sito.

## 30 novembre 2026 — ONLINE la 6.9 «Il Girrr allo stesso passo» (Claude, con il «Vai» di Gianluca)
- **Sito `gh-pages` `b1e1a16`**: `rilascio/r69/applica.py` (60 file, poi 0) e `ritocchi.py` (31, poi 0). Dentro:
  - movimento unico e `assets/base.css`;
  - squadre dei Risultati verso «Le squadre»;
  - data dei risultati chiara in «Le squadre»;
  - «Guest Mode» solo per 3 s nella Home;
  - Notte Tropicale tra le grafiche dello Spogliatoio;
  - Carriera senza premi da 0 crediti;
  - PNG dei riepiloghi a 256 colori (riepiloghi da 18 a 11 MB, passaggio unico approvato da Gianluca);
  - README con il link da ospite;
  - `versioni.json` con la 6.9 (media).
- **Prove sul sito vero**: 14 pagine × 4 larghezze, senza scorrimento laterale né errori.
- **Sito `main` `3b6957b`** (PR #35): `release-automatiche.yml`, README, `COORDINAMENTO-6.0.md` in `storico/`. Release create dal workflow: v6.9 (`b1e1a16`, l'ultima) e v6.8 (`131e06f`); la v6.8.1 c'era già.
- **Registro** (PR #150, «merge commit»):
  - `ufficiale/src/sito/` allineato (42 file, più `assets/base.css`);
  - video della giornata delle feste: grafica Winter, Christmas e New Year, brani e suoni d'apertura scelti da Gianluca, musica continua e nessun salto senza Coppa;
  - calendario delle skin e regola delle skin già usate.
- **Per tornare indietro**: `git revert b1e1a16` su `gh-pages`, `git revert -m 1 3b6957b` sul `main` del sito, «Revert» della PR #150 del registro.

## 30 novembre 2026 — Preparazione della 6.9 «Il Girrr allo stesso passo» (Claude)
- Lo standard in tutto il sito, senza novità visibili (Gianluca: «La 7.0 quando avremo una modifica visibile»). `rilascio/r69/applica.py` su una copia di `gh-pages`: 59 file la prima volta, 0 la seconda; tutte le `transition` scritte a mano diventano `--girrr-tocco` (0,15 s), `--girrr-cambio` (0,32 s), `--girrr-tendina` (0,48 s) o `--girrr-lento` (0,6 s, proposta nuova) e le animazioni in JavaScript leggono `girrrMs()`; prima c'erano 23 durate diverse. `assets/base.css` in testa a ogni pagina. `scripts/png_leggero.py`: tabellone da 808 a 173 KB. Escluse Curva e skin.
- Automatico: `standard-qa.yml` (prove `prove/v69/prova_standard.js` e `prova_pesi.py` in ogni PR), `release-automatiche.yml` per il `main` del sito (release vX.Y dalla cima di `versioni.json`, provata a secco: 6.8 → `131e06f`, 6.0 → `9c26f19`), `ufficiale/allinea.py` in `sincronizza-registro.yml`.
- Prove: 28 pagine × 3 larghezze nel Lab e sulla copia del sito senza errori; prova su 16 schermi con `prove/prova_schermi_56.js`. Scaletta e ritorno indietro in `rilascio/r69/RILASCIO.md`.

## 30 novembre 2026 — ONLINE la 6.8.1 «La neve più leggera» (Claude, con il «Vai» di Gianluca)
- **Sito `gh-pages` `3d1d928`** (`rilascio/r681/applica.py`, seconda passata 0 file): CSS della skin Inverno compatto, `temi/inverno/inverno.css` (357 byte) carica `inverno-a.css` e `inverno-b.css` (43 KB ciascuno) al posto del foglio da 128 KB; stessi stili calcolati (198 casi confrontati). `versioni.json` con la 6.8.1 (minore). Revisione della PR #149 del registro: punti 1-3 corretti, il 4 ritirato da Gianluca. Prove sul sito vero: 168 casi senza scorrimento laterale né errori nuovi. Per tornare indietro: `git revert 3d1d928` su `gh-pages`.

## 30 novembre 2026 — ONLINE la 6.8 «Il Girrr sotto la neve» (Claude, con il «Vai» di Gianluca)
- **Sito `gh-pages` `131e06f`** (preparato con `rilascio/r68/applica.py`, seconda passata 0 file cambiati): skin Inverno in `temi/inverno/` e `temi/evento-loader.js?v=68`, accesa da sola dal 1° dicembre al 6 gennaio (Winter 1–24, Christmas 25–30, New Year dal 31), entrata una volta per edizione, Curva esclusa; regole sempre attive (file di schede solo in orizzontale, tendine a 0,48 s in 22 file e in `v55/ui.js`); Home con Statistiche solo per Oranje VC con il codice giusto; `scripts/pdf_giornale.py` con i temi del Giornale (n. 10–11 Winter, 12 Christmas, 13 New Year); `versioni.json` con la 6.8 (media). Nel commit sono finiti anche i `.pyc` di `scripts/__pycache__` rigenerati dalla prova del Giornale: innocui. Per tornare indietro: `git revert 131e06f` su `gh-pages`.
- **Sito `main` `2a402b2`**: `calcoli/feste-manuale.json` e `calcoli/post_curva.py`. Giro «Curva, post quasi subito» lanciato a mano (run 46381086047, verde): 9 post delle feste accettati dal database, escono il 1° dicembre 9:30, il 25 dicembre 10:00 e il 1° gennaio 0:05. Per tornare indietro: `git revert 2a402b2` (i post già inviati si tolgono dal database con il «Vai» di Gianluca).
- **Registro**: Radio (`voci-src/copione.py`: inverno nella 10ª e 11ª, Natale nella 12ª, buon anno nella 13ª) vale quando la PR del ramo `claude/ogirrr-winter-edition-design-38mj6z` è unita su `main` (serve prima della puntata della 10ª, verso l'8 dicembre). `ufficiale/src/sito/` allineato a `gh-pages` `131e06f`; `rilascio/versioni/versioni.json`, Archivio e Changelog li aggiorna da solo il workflow «Allineamento del Registro» (a mano fanno fallire la prova dell'archivio). `STANDARD.md` approvato il 29/11.
- **Prove sul sito vero**: 168 casi (iPhone SE e PC, 14 pagine, date simulate dal 30 novembre al 7 gennaio più la data vera): nessuno scorrimento laterale né errori nuovi; la pagina Derby rimanda all'Albo senza il parametro della data simulata (normale). Foto su PC e TV inviate a Gianluca. Non provati: Safari e Firefox veri, telefoni veri.

## 28 novembre 2026 — In prova nel Lab: skin «Inverno» (Claude, immagini di Gemini scelte da Gianluca)
- Ramo `claude/ogirrr-winter-edition-design-38mj6z` del registro (non ancora su `main`, sito invariato): `temi/inverno/`, voce in `temi/evento-loader.js` (1° dicembre–6 gennaio; Winter 1–24, Christmas 25–30, New Year dal 31), `temi/catalogo.json`, `temi/prova_evento.js`, Lab `lab/integrata-62/temi/` con `temi/inverno/lab.py`. Dettagli e cose da fare in `LAVORI-IN-CORSO.md`.
- Prove: caricatore 23/23; Chromium 3 edizioni × 15 pagine × 5 schermi = 225 casi senza scorrimento laterale né errori. Non provati: WebKit, Firefox, telefoni veri.

## 28 novembre 2026 — ONLINE la 6.7 «La partita da guardare» (Claude, con il «Vai» di Gianluca)
- **Sito `gh-pages`**: commit `ec31b89` e merge commit `06d2754` (rilascio con «merge commit» come da regole del 28/11; niente PR sul sito perché la sessione può spingere un solo ramo, che parte da `main`). Home di Lega e Stadio, sotto «Oggi al Girrr»: partita da guardare (Derby, sorpasso possibile o sfida più equilibrata; «In campo adesso» durante la giornata), classifica breve (sempre 4 righe; dalla 5ª in giù prime tre, «⋯» e la tua con «Tu»; ospite prime quattro), numeri della stagione. File `girrr/home-cruscotto.js`, preparato con `rilascio/r67/`. `versioni.json` con la 6.7 (media, proposta da Claude e confermata da Gianluca). Per tornare indietro: `git revert -m 1 06d2754`.
- **Registro**: PR #147 (Lab e regola sul tipo di versione), unita con «Squash and merge» dopo 9 controlli verdi (Chromium, WebKit, Firefox). `ufficiale/src/sito/` allineato (le pagine e `girrr/home-cruscotto.js`); `versioni.json` del registro, Archivio e Changelog li aggiorna da solo il workflow «Allineamento del Registro» (`sincronizza-registro.yml`): a mano facevano fallire la prova dell'archivio.
- **Prove sul sito vero**: 38 pagine a 320 e 1280 px, console pulita; Home con squadra 3ª, 4ª, 7ª e ospite (da allenatore le uniche voci in console sono le notifiche e il voto MVP che rifiutano il codice finto della prova). Non provati: telefoni veri, Safari vero.
- **Regole comuni, parte 2** approvate da Gianluca (`REGOLE-LAVORO.md` sezioni 7-12, `LIBRERIE.md`, `prove/ELENCO.md`, modello di PR). Da fare da Gianluca: «Automatically delete head branches» nelle impostazioni dei due repository.
