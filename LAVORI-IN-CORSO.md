# Lavori in corso · O Girrr


## 3 dicembre 2026 — Idee per la 7.0 da decidere

Valutazione comparativa delle sei idee già proposte e delle due nuove di ChatGPT. Le raccomandazioni non sono decisioni: tutte le idee restano da far decidere a Gianluca. I passi indicati seguono l'ordine approvato il 1° dicembre.

| Autore | Idea proposta (data · file) | Valore per la lega | Lavoro | Tocca database o workflow? | Passo 7.0 | Raccomandazione |
|---|---|---:|---:|---|---:|---|
| Claude | [«Cosa è cambiato da ieri»](https://github.com/giandjcosta/o-girrr-registro/blob/claude/695-home-inverno/proposte/v70/idee-claude.md) (2 dic.) | Alto | Medio | No | 4 | **Dopo la 7.0**: accorpare al riepilogo di fine giornata, non creare un secondo riepilogo parallelo. Si sovrappone anche al riepilogo settimanale già proposto. |
| Claude | [«Pagella della squadra» da condividere](https://github.com/giandjcosta/o-girrr-registro/blob/claude/695-home-inverno/proposte/v70/idee-claude.md) (2 dic.) | Alto | Medio | No | 6 | **Dopo la 7.0**: prima verificare quanto copre già «Condividi come immagine» (online dalla 5.6); sviluppare solo ciò che manca, evitando una seconda funzione equivalente. |
| Grok | [«Ultimi tre confronti»](https://github.com/giandjcosta/o-girrr-registro/blob/grok/testi-70/proposte/v70/idee-grok.md) (3 dic.) | Medio | Medio | Sì | 3 | **Dopo la 7.0**: dipende dalla sincronizzazione della sorgente Squadre e da risultati/date/deep link non verificati; inoltre si avvicina a «Faccia a faccia» del passo 6. |
| Grok | [Filtro «Solo la mia squadra» nelle notifiche](https://github.com/giandjcosta/o-girrr-registro/blob/grok/testi-70/proposte/v70/idee-grok.md) (3 dic.) | Medio | Piccolo | No | 4 | **Fare ora**, dentro il lavoro sulle notifiche del passo 4, ma solo se i messaggi hanno già un'associazione affidabile alla squadra. |
| VS Code | [Accessi rapidi personalizzabili](https://github.com/giandjcosta/o-girrr-registro/blob/vscode/consigli-70/proposte/v70/idee-vscode.md) (3 dic., PR #171) | Medio | Piccolo | No | 6 | **Dopo la 7.0**: utile ma non prioritario; parzialmente sovrapposto agli ingressi rapidi già presenti e al riordino della Home. |
| VS Code | [Stato e provenienza dei dati](https://github.com/giandjcosta/o-girrr-registro/blob/vscode/consigli-70/proposte/v70/idee-vscode.md) (3 dic., PR #171) | Alto | Medio | Sì | 2 | **Dopo la 7.0**: utile e legata al passo 2, ma tocca workflow/timestamp; non va messa «Fare ora» finché non è verificata la copertura dei timestamp e non si toccano i workflow. Limitarsi ai timestamp realmente disponibili; non inventare orari. |
| ChatGPT | [«Agenda della lega» dentro l'app](https://github.com/giandjcosta/o-girrr-registro/blob/chatgpt/idee-70/proposte/v70/idee-chatgpt.md) (3 dic.) | Medio | Medio | No | 4 | **Dopo la 7.0**: complementare all'esportazione Google Calendar già proposta e rimandata; farla solo se le date pubblicate coprono davvero le giornate. |
| ChatGPT | [«Contrasto elevato» per tutta l'app](https://github.com/giandjcosta/o-girrr-registro/blob/chatgpt/idee-70/proposte/v70/idee-chatgpt.md) (3 dic.) | Medio | Grande | No | 3 | **Dopo la 7.0**: utile per accessibilità, ma richiede una passata globale su pagine, skin e stati; non va infilata nel passo 3 senza tempo dedicato. |

**Criteri e sovrapposizioni**
- «Sì» nella colonna database/workflow indica una dipendenza concreta o probabile: per «Ultimi tre confronti» la sorgente Squadre non è sincronizzata; per «Stato e provenienza» va verificata la copertura dei timestamp e potrebbe servire adeguare i workflow — quindi non «Fare ora».
- «Cosa è cambiato da ieri» e il riepilogo di fine giornata del passo 4 dovrebbero diventare una sola funzione. «Ultimi tre confronti» va coordinato con «Faccia a faccia». La «Pagella» va confrontata con «Condividi come immagine» già esistente. Gli accessi rapidi personalizzati non sono identici alle scorciatoie attuali, ma il beneficio aggiuntivo è limitato.
- Le idee di ChatGPT non replicano quelle degli altri: l'agenda è una vista interna (non un file Google Calendar); il contrasto elevato è distinto dall'ingrandimento del testo già disponibile sulle smart TV.
- Date VS Code: 3 dicembre 2026, dalla PR #171 (il file `idee-vscode.md` non dichiara una data interna).


## 1° dicembre 2026 — Workflow più affidabili (VSCode)
- **Passo 2 · Workflow più affidabili** · VSCode · `In corso` · ramo `vscode/workflow-affidabili` · seguito il prompt «Workflow più affidabili», senza rifare il guardiano delle sorgenti già fatto da Claude; Codex farà la prova delle foto. Prossimo passo: verificare i workflow esistenti, individuare i controlli da rendere affidabili e mantenere le modifiche nel ramo richiesto.

## 18 novembre 2026 — ChatGPT: rifiniture della 6.5, consegna a Claude
- **Nessuna 6.5.1** · ChatGPT · `Aspetta Claude e Gianluca` · ramo `chatgpt/65-entrata` derivato da `claude/65-uscita`. La PR #23 del sito è ancora aperta; online 6.2.4. Non pubblicare o modificare PR #23.
- **Copertina d'ingresso** · file nuovi `temi/notte-tropicale/{entrata.css,entrata.js,gta6-lucia-jason-cover.webp}`, una riga in fondo a `notte-tropicale.js`, liste di copia `rilascio/r65/evento.py` e `temi/notte-tropicale/lab.py`, CREDITI. Una volta al giorno, solo Home con skin 19–27 novembre, fade 0,3/1,6/0,5 s, tocco per saltare, riduci movimento, watchdog; screenshot **ancora da eseguire nel browser reale**. `?evento=notte-tropicale&entrata-prova=1` ripete nel solo Lab.
- **Condividi e Classifica** · aggiunte 5 coppie esatte a `rilascio/r65/ritocchi-patches.json`: bande rosso/azzurro in Lega, oro nello Stadio, letter-spacing normale al titolo Classifica. Simulazione delle 61 patch totali sui 23 file della candidata di Claude: applicazione 1 modifica 3 file, applicazione 2 ne modifica 0, nessun conflitto. Mancano prove visive Playwright.
- **Giro di boa** · già implementato in `calcoli/giro_di_boa.py` sulla base Claude per Campionato, Coppa ed Entrambe, fatti e citazioni reali, non duplicato. **Radio e video G8** · rimangono nella PR separata #129 verso main, ancora da aggiornare; non unirla senza autorizzazione.
- **Prossimo passo per Claude**: copia gh-pages su worktree temporaneo, `rilascio/r65/applica.py`, `evento.py`, `ritocchi.py` due volte (seconda `File cambiati: 0`), `lab.py`, screenshot e test su 320–1920 px prima del «Vai».



Quaderno comune di tutti gli assistenti (Claude, ChatGPT, Grok, Copilot, Perplexity…) e di Gianluca. Regole in `REGOLE-LAVORO.md`, punto 6.
**Aggiornalo quando cominci e quando ti fermi.** Chi riprende il lavoro parte da qui, poi legge `STATO.md`.

Formato di ogni voce: **cosa** · chi · stato · dove (rami, file, PR) · prossimo passo.
Stati: `Da fare` · `In corso` · `In prova nel Lab` · `Aspetta Gianluca` · `Bloccato`.

Ultimo aggiornamento: 16 novembre 2026, Claude.

## 1° dicembre 2026 — Si lavora per la 7.0 (Gianluca)
«Da ora in poi lavoriamo per la 7.0»; nel frattempo solo bug e cose minori segnalate da Gianluca (6.9.x).

- **Ordine dei passi della 7.0** (Gianluca, 1° dicembre sera), uno alla volta e ognuno prima nel Lab: (1) guardiano delle sorgenti e prova delle foto nelle PR; (2) workflow più affidabili (catene, minuti «strani», custode); (3) Lega e Stadio con un solo codice (Campo, Curva, Albo; stile Stadio in `assets/stadio.css`, indirizzi di oggi invariati); (4) riepilogo di fine giornata, poi diretta «Parziale» partita per partita (formazioni lette da Leghe dal Chrome di Gianluca); (5) Benvenuto, «i» in ogni pagina, menu unico delle Regole, «Consigli e idee»; (6) Curva e Home più leggere, skin del calendario, «Il tuo anno», Faccia a faccia.
- **Divisione tra assistenti** (proposta di Claude, Gianluca: «sì, fallo»; il messaggio è arrivato anche a VS Code e Perplexity): Claude fa il guardiano (passo 1a) e il passo 3; **un solo assistente** prende la prova delle foto (passo 1b, cartella `prove/v70/foto/`, workflow `foto-qa.yml`) e un solo assistente l'analisi dei workflow (passo 2, proposta in `rilascio/r70/main/` e `rilascio/r70/WORKFLOW.md`, niente sul sito). Chi comincia uno dei due lo scrive qui **prima** di partire; chi trova il posto già preso non lo rifà. Ognuno rivede le PR degli altri (`REGOLE-LAVORO.md` § 9).
- **Passo 1a · Guardiano delle sorgenti** · Claude · `Fatto, da rivedere` · ramo `claude/clever-bardeen-ml7ass` del registro: `prove/v70/guardiano.py`, workflow `guardiano-sorgenti.yml` (PR, rami degli assistenti, ogni giorno 6:47 UTC). Controlla `ufficiale/src/sito/` e `temi/` contro `gh-pages` e rilancia `compatta.py` su una copia. Oggi verde (114 sorgenti, 50 file delle skin, CSS compatti uguali); avvisi: `temi/inverno/CREDITI.md` più nuovo nel registro (solo documento) e 28 file di codice online senza sorgente (`squadre.html`, `statistiche.html`, `totogirrr.html`, `rivalita.html`, `storia.js`, `assets/app.js`… in Lega e Stadio). Provato che diventa rosso con tre guasti simulati. Prossimo passo: revisione di un altro assistente, poi PR verso `main` del registro (strumento interno, il sito non cambia).

- **Lega e Stadio con un solo codice** · Claude · `Da fare` (Gianluca: «da fare, assolutamente»).
  - **Misura del 1° dicembre** sulle sorgenti ufficiali: le due copie sono uguali per l'87-100 %. Righe diverse per pagina: campo 28, curva 76, albo 91, tabellone 147, app 157, index 165, giornale 91 su 329. La differenza è quasi tutta stile e percorsi (`../../`).
  - **Piano, una pagina per volta, dalle più simili** (Campo, Curva, Albo, poi le altre):
    1. una sola sorgente per pagina;
    2. lo stile Stadio in un file a parte (`assets/stadio.css`, sopra `assets/base.css`);
    3. la pagina dello Stadio generata da quella della Lega da uno script, oppure la stessa pagina che sceglie la grafica (da decidere con Gianluca guardando la prima pagina nel Lab);
    4. i due indirizzi di oggi restano, per segnalibri e app installate.
  - **Controllo:** a ogni pagina unificata, la prova delle foto confronta Lega e Stadio prima e dopo: devono restare identiche.

## 1° dicembre 2026 — Idee approvate da Gianluca e come rendere il sito più solido (proposta di Claude)
Idee che piacciono a Gianluca, da preparare nel Lab una per volta:
1. Prova delle foto nelle PR.
2. La tua partita in diretta: prima il riepilogo di fine giornata, poi il risultato provvisorio partita per partita, poi le notifiche.
3. Benvenuto per chi entra la prima volta.
4. Il tuo anno a fine stagione.
5. Faccia a faccia tra due squadre.
6. Meno peso per il telefono.

Come migliorare i tre punti deboli:
- **Troppe cose che si rompono:**
  - (a) «Guardiano delle sorgenti»: un controllo segnala se un file di `gh-pages` è diverso dalla sua sorgente nel registro, o se i file compatti della skin non sono quelli che rigenera `compatta.py` (avrebbe trovato la perdita delle schede ovali);
  - (b) prova delle foto (idea 1);
  - (c) un rilascio per volta: chi rilascia lo scrive qui prima e riparte dall'ultimo `gh-pages`;
  - (d) Lega e Stadio un pezzo alla volta verso un solo codice, con la grafica scelta dallo stile (`assets/base.css`), invece di due copie da cambiare insieme.
- **Tanto per chi arriva da fuori:** Benvenuto (idea 3), la «i» in ogni pagina, il menu unico delle Regole, una Home da ospite con quattro ingressi chiari.
- **Pagine pesanti sul telefono:**
  - misura automatica del peso di ogni pagina nelle PR (limite di STANDARD.md, 300 KB);
  - Curva: `curva-banca.js` (172 KB) diviso in parti caricate solo quando servono;
  - Home: blocchi sotto la prima schermata caricati dopo;
  - immagini sempre in WebP e «lazy».

## 30 novembre 2026 — Verso la 7.0 (idee di Gianluca, da preparare nel Lab)
Fino alla 7.0 solo aggiornamenti minori: 6.9.1 … 6.9.9 (Gianluca).
- **Skin nuove già pronte** per il calendario di `temi/catalogo.json`: Primavera, Notte dello Scudetto, Halloween, Compleanno della lega. Ci vorranno giorni.
- **Menu «Consigli e idee»**: consigli, reclami, pareri e idee nuove. Arrivano a Gianluca (email, notifica o messaggio: da decidere); lui li rivede e li segna come presi in considerazione.
- **Un menu unico delle Regole** con i sottomenu, per vederle tutte. Le regole della Curva restano a parte.
- **Una «i» in ogni pagina** con le informazioni di base: cosa c'è e come si usa.
- **Altre idee di Claude**, da far decidere a Gianluca:
  - ricerca unica in tutto il sito;
  - novità della versione anche dentro la «i» della pagina;
  - riepilogo settimanale nelle notifiche.

## 30 novembre 2026 — 6.9 «Il Girrr allo stesso passo»: lo standard in tutto il sito (Gianluca: «facciamo tutto ora»)
- **6.9** · Claude · `Online` (30/11, `gh-pages` `b1e1a16`, sito `main` `3b6957b`, release v6.9 automatica) · ramo `claude/ogirrr-winter-edition-design-38mj6z` del registro, `lab/novita-6-9.html`, scaletta in `rilascio/r69/RILASCIO.md`, testo in `rilascio/r69/ANNUNCIO-BOZZA.md`. Movimento unico (0,15/0,32/0,48/0,6 s) in 56 file, `assets/base.css` in ogni pagina, PNG di tabelloni e copertine a 256 colori (`scripts/png_leggero.py`), release automatiche (`rilascio/r69/main/…/release-automatiche.yml` per il `main` del sito), controlli dello standard nelle PR (`standard-qa.yml`, `prove/v69/`), `ufficiale/src/sito/` allineato da solo (`ufficiale/allinea.py`). Prossimo passo: PR verso `main` del registro con la revisione di un altro assistente, poi tipo di versione (proposta: medio) e «Vai» di Gianluca, anche per il passaggio unico sui PNG già pubblicati. La 7.0 arriva con una novità visibile.
- **Ritocchi del 30/11 nella 6.9** · Claude · `In prova nel Lab` · `rilascio/r69/ritocchi.py`: nomi dei Risultati del Tabellone verso `squadre.html#Nome`; fondo di «Le squadre» con la giornata e la data dei risultati e la data delle rose (la pagina era giusta: la 9ª giornata non è ancora calcolata); «Guest Mode» solo nella Home per 3 secondi, una volta per visita (ospite.js anche in Campo, app, Notifiche, Versioni per le regole dell'ospite); link «Apri il sito» del README con `?ospite=1` (deciso da Gianluca). Decisioni del 30/11: 6.9 media, `--girrr-lento` 0,6 s, alleggerimento una tantum dei PNG già pubblicati, PR con revisione di un altro assistente. Riordino: `COORDINAMENTO-6.0.md` in `storico/`.

## 30 novembre 2026 — Statistiche solo per Oranje VC anche nella Home (Gianluca)
- **Scheda «Statistiche» della Home** · Claude · `Online con la 6.8` · prima compariva a tutte le squadre (era nascosta solo all'ospite); ora solo a Oranje VC con il codice giusto, come già nello Spogliatoio e nella pagina Statistiche. `lab/integrata-62/girrr/index.html` e `stadio/girrr/index.html` (nel Lab vale il codice di prova di `?squadra=`). Da portare sul sito con il prossimo rilascio, anche in `ufficiale/src/sito/`.

## 29 novembre 2026 — Standard del sito approvato (Gianluca)
- **`STANDARD.md`** · Claude · `Approvato` · movimento (tendine 0,48 s, cambio di scheda e di pagina 0,32 s, tocco 0,15 s, una sola curva), scorrimento, pesi, grafica con `assets/base.css`, front-end, back-end, prove, cosa si tocca a mano. Prossimi passi, uno per rilascio: variabili del movimento e passaggio di tutte le transizioni; `assets/base.css`; prova delle file e delle tendine nei controlli delle PR; controllo dei pesi; alleggerire le immagini più pesanti (per prima la skin Inverno, oggi circa 5 MB, limite 2 MB).

## 28 novembre 2026 — Skin «Inverno» (Gianluca con Claude, immagini di Gemini)
- **Skin Inverno** · Claude · `Online con la 6.8` (30/11, `gh-pages` `131e06f`, sito `main` `2a402b2`; manca solo l'unione della PR del registro per la Radio). Revisione della PR #149: skin sotto i 2 MB (PDF in `lab/giornale-inverno/`), controlli in `rilascio/r68/applica.py`, CSS compatto in tre file sotto i 60 KB (`temi/inverno/compatta.py`) da pubblicare con la 6.8.1 (`rilascio/r681/applica.py`) dopo il «Vai» di Gianluca · ramo `claude/ogirrr-winter-edition-design-38mj6z` del registro: `temi/inverno/` (CSS, script, kit di Gemini in `foto/`, `lab.py`, `CREDITI.md`), voce in `temi/evento-loader.js` (1° dicembre–6 gennaio, edizioni per data), `temi/catalogo.json`, prova `temi/prova_evento.js` (23 casi superati) e 225 casi Chromium (3 edizioni × 15 pagine × 5 schermi, niente scorrimento laterale né errori). Decisioni di Gianluca: grafica unica, molto evidente, tre edizioni (Winter 1–24, Christmas 25–30, New Year dal 31 al 6), entrata una volta per edizione, kit «Glacial Core», niente barra a capsula in basso, colori per edizione (navy e ghiaccio, verde, viola). Da fare: sfondi verticali di Christmas e New Year ad alta risoluzione, frecce rotonde delle giornate, schede non scelte dell'Albo in ghiaccio, foto di Giornale/Spogliatoio/Notifiche, WebKit e Firefox. Regole fisse del 29/11 (`REGOLE-LAVORO.md` § 8bis): file di schede solo in orizzontale e una sola velocità per tutte le tendine (0,48 s, `--girrr-tendina` in `temi/evento-loader.js`). Nel Lab: 25 tendine in 22 file di `lab/integrata-62/` (Lega e Stadio) e `girrr/v55/ui.js`/`ui.css` portate alla variabile; da portare sul sito con il prossimo rilascio (stesse sostituzioni sulle pagine di `gh-pages` e in `ufficiale/src/sito/`). Media della skin (piano approvato da Gianluca il 30/11, dettagli in `temi/inverno/media/README.md`): Giornale n. 10–11 Winter, n. 12 Christmas, n. 13 New Year (`temi/inverno/media/pdf_giornale.py`); Radio battute in 10ª–11ª, auguri di Natale nella 12ª, buon anno nella 13ª (`voci-src/copione.py`); Curva tre occasioni con post e commenti (`calcoli/feste-manuale.json`, `calcoli/post_curva.py`). Prossimo passo: prova di Gianluca dal telefono, poi PR verso `main` del registro (revisione di un altro assistente) e rilascio sul sito con il suo «Vai» (tipo di versione da proporre).

## 24 novembre 2026 — 6.6 «Scambi nell'app» e loghi (decisioni di Gianluca, da preparare nel Lab)
- **Scambi** · Claude · `Online con la 6.6` (24 novembre sera, `gh-pages` `49ecdc4`, sito `main` `20fcc19`, migrazione `claude_scambi_66`) · Fatto come deciso qui sotto: `lab/novita-6-6.html`, `rilascio/r66/` (applica, Lab, workflow, scaletta in `RILASCIO.md`), `sql/scambi-66.sql` (da applicare con il «Vai»), `calcoli/scambi_app.py`. La conferma «dalla notifica» apre la richiesta nello Spogliatoio. Prossimo passo: prova di Gianluca nel Lab, poi «Vai» per l'SQL e per pubblicare. Decisioni di partenza: Nello Spogliatoio, in «Mercato Scambi», pulsante **«Effettua lo scambio»**: solo giocatori delle due rose, rose che restano valide (3·8·8·6), niente crediti. Lo scambio diventa una **richiesta di scambio** in attesa, visibile nello Spogliatoio (elenco «Richieste di scambio») e con **notifica** a tutti quelli che hanno l'app con le notifiche attive; all'**altra squadra** arriva una notifica diretta. **Conferma manuale** con un tocco, anche dalla notifica: la può dare l'altra squadra, Gianluca (Oranje VC) oppure **qualsiasi altro allenatore della lega come testimone** (entrato con il codice della sua squadra, non l'ospite), ma non chi ha proposto lo scambio. **Conferma automatica**: l'importazione da Leghe con le rose che coincidono. Vale **la prima che arriva**. Alla conferma, **subito**: rose del sito, classifica delle rose, post della Lega con commento di Ciro in Curva (`calcoli/mercato-manuale.json` sul `main` del sito, già pronto), notifica; Ciro alla Radio della giornata dopo (`voci-src/mercato.json`, notizie con «giornata»); piccolo riquadro «Mercato» nel Giornale, dentro le 4 pagine. Tabella nuova nel database: serve il «Vai» per l'SQL.
- **Loghi** · Claude · `Online con la 6.6` (scudo «SINCE 2020 · 21» confermato da Gianluca il 24/11; icona a scelta nella pagina Notifiche) · Regola: scudi per sempre (SINCE 2020 · 21 e SINCE 2025 · 26), loghi di stagione (CAMPIONATO 2026 · 27, CHAMPIONS CUP 2026 · 27). **Sul telefono solo il simbolo, piccolo come lo scudo di oggi** (versione B di `loghi/ufficiale/loghi-telefono.png`: il logo intero spingeva giù il logo Girrr Sport Live); logo intero su PC e TV. **Icona dell'app a scelta in un'impostazione: scudo o simbolo.** Nota tecnica: l'icona sulla schermata Home si fissa quando si aggiunge l'app; cambiando la scelta bisogna togliere e riaggiungere l'app (su iPhone di sicuro).
- **Regola emersa il 24/11**: se Gianluca chiede di verificare su Leghe e non ci si arriva, fermarsi e dirlo prima di pubblicare.

## Da giovedì 26 novembre 2026 — novità della skin Notte Tropicale nella grafica normale (Gianluca, 24 novembre sera)
- **Stato (28 novembre, Claude)**: `Online con la 6.7` (`gh-pages` `06d2754`). Prima: `In prova nel Lab` sul ramo `claude/ofant-girrr-scheduled-actions-14phso` (`rilascio/r67/`, `lab/novita-6-7.html`). Fatti partita da guardare, classifica breve (regola di Gianluca del 28/11: sempre 4 righe; dalla 5ª in giù prime tre, «⋯» e la tua; da ospite prime quattro) e numeri della stagione, sotto «Oggi al Girrr». Prossimo passo: PR verso `main` del registro con la revisione di un altro assistente (regole del 28/11), tipo di versione da Gianluca (proposta 6.7), poi «Vai».
- **Dopo**: skin Inverno, Natale e Anno nuovo (proposta di ChatGPT con le immagini, da rivedere: testi inventati nella prima immagine, filigrana nella seconda).
- **Perché**: la skin si spegne da sola venerdì 27 novembre; le sue novità devono restare nella grafica normale (Lega e Stadio).
- **Da portare** (Gianluca: «la partita da guardare» e «i numeri dell'anno»), dalla Home della skin (`temi/notte-tropicale/notte-tropicale.js`, `homeEvento()`):
  1. **Big match / partita da guardare** del prossimo turno, con la regola di Gianluca del 17/11: prima un Derby (rivalità da 80 in su o votato dai tifosi, mai se bocciato), poi un sorpasso possibile (3 punti o meno, coppia più in alto), altrimenti la partita più equilibrata; perché in una riga («A pari punti: chi vince passa davanti»), data d'inizio, tocco → Campo su quella partita.
  2. **Numeri della stagione**: giornate, gol, gol a partita, pareggi, con il link a Tabellone › Numeri.
  3. Da chiedere a Gianluca: **classifica breve** (prime quattro) e la fila **«Tutto il Girrr»**.
- Come: prova nel Lab in tutte e due le grafiche (Lega rossa e dritta, Stadio oro e arrotondato, regole grafiche di `AGENTS.md`), Campionato rosso e Champions Cup azzurra, transizioni morbide; poi versione con il suo numero (chiedere a Gianluca il tipo) e «Vai».
