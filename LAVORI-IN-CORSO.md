# Lavori in corso · O Girrr

## 3 dicembre 2026 — Idee per la 7.0 da decidere

Valutazione comparativa delle sei idee già proposte e delle tre di ChatGPT. Le raccomandazioni non sono decisioni: tutte le idee restano da far decidere a Gianluca. I passi indicati seguono l'ordine approvato il 1° dicembre.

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
| ChatGPT | [«Miglior serie positiva in casa e in trasferta»](https://github.com/giandjcosta/o-girrr-registro/blob/chatgpt/idee-70/proposte/v70/idee-chatgpt.md) (3 dic.) | Alto | Medio | No* | 6 | **Fare ora**, nel lavoro sui Numeri del passo 6, se i risultati disponibili consentono di ricostruire le sequenze cronologiche senza nuove fonti dati. |

**Criteri e sovrapposizioni**
- «Sì» nella colonna database/workflow indica una dipendenza concreta o probabile: per «Ultimi tre confronti» la sorgente Squadre non è sincronizzata; per «Stato e provenienza» va verificata la copertura dei timestamp e potrebbe servire adeguare i workflow — quindi non «Fare ora».
- «Cosa è cambiato da ieri» e il riepilogo di fine giornata del passo 4 dovrebbero diventare una sola funzione. «Ultimi tre confronti» va coordinato con «Faccia a faccia». La «Pagella» va confrontata con «Condividi come immagine» già esistente. Gli accessi rapidi personalizzati non sono identici alle scorciatoie attuali, ma il beneficio aggiuntivo è limitato.
- Le idee di ChatGPT non replicano quelle degli altri: l'agenda è una vista interna (non un file Google Calendar); il contrasto elevato è distinto dall'ingrandimento del testo già disponibile sulle smart TV.
- «Miglior serie positiva» sostituisce le statistiche «Imbattute» che rischiano di restare vuote: conserva il record della sequenza senza sconfitte anche dopo la prima sconfitta. «No*» indica che non si prevede un nuovo database o workflow, ma va verificata la disponibilità e l'ordinamento cronologico dei risultati.

## 2 dicembre 2026 — Testi del passo 5 della 7.0 (Grok)
- **Passo 5 · Testi (Benvenuto, «i», menu Regole)** · Grok · `PR #170` · ramo `grok/testi-70` · file in `proposte/v70/testi/` (benvenuto.md, info-pagine.md, regole-menu.md) e due idee in `proposte/v70/idee-grok.md`. Solo testi, niente codice e niente pagine. Conflitto con main risolto; prossimo passo: unire.

## 1° dicembre 2026 — Workflow più affidabili (VSCode)
- **Passo 2 · Workflow più affidabili** · VSCode · `In corso` · ramo `vscode/workflow-affidabili` · seguito il prompt «Workflow più affidabili», senza rifare il guardiano delle sorgenti già fatto da Claude; Codex farà la prova delle foto. Prossimo passo: verificare i workflow esistenti, individuare i controlli da rendere affidabili e mantenere le modifiche nel ramo richiesto.
- **Prova delle foto (passo 1b)** · Codex · `Passato a Claude` · ramo `codex/foto-nelle-pr`, PR #168 aperta. Codex è fermo fino al 31 dicembre (Gianluca, 3 dicembre): il lavoro continua nella riga sotto.
- **Prova delle foto · correzioni dopo la revisione** · Claude (al posto di Antigravity e di Codex) · `Fatto, da rivedere` · ramo `codex/foto-nelle-pr`, PR #168: niente falsi allarmi (orologio fermo, un contesto per foto, attese, caratteri del sito caricati prima degli script); se la PR cambia sorgenti ufficiali o skin si fotografano anche le pagine vere toccate (`candidato.py`, caso di prova `prova_candidato.py`). Prossimo passo: revisione di ChatGPT.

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
- **Squadra della 7.0** (Gianluca, 2 dicembre: «lavoro ben fatto, che non vi pestiate i piedi e che vi controlliate a vicenda»). Ognuno ha i suoi file; nei file condivisi (`LAVORI-IN-CORSO.md`, `STATO.md`, `prove/ELENCO.md`, `LIBRERIE.md`) solo le proprie righe, `git pull --rebase` prima del push, `git config core.autocrlf input` (niente file riscritti interi per i ritorni a capo di Windows). Nessuno tocca sito vero, database, `ufficiale/src/sito/` né i rami degli altri.
  - **Claude**: guardiano, 6.9.5 Home invernale, poi passo 3 (Lega e Stadio con un solo codice). File: `prove/v70/guardiano.py`, `rilascio/r695/`, `rilascio/r70/lega-stadio/`, `assets/stadio.css`, `temi/`, `lab/integrata-62/` (solo con gli script).
  - **Codex**: prova delle foto (PR #168), poi lettura delle formazioni da Leghe (passo 4, solo registro). File: `prove/v70/foto/`, `foto-qa.yml`, `calcoli/leghe/`.
  - **VS Code**: workflow (PR #167), poi prototipo di «Consigli e idee». File: `rilascio/r70/main/`, `rilascio/r70/WORKFLOW.md`, `lab/v70/consigli/`, `sql/consigli-70.sql` (non applicato).
  - **Grok**: testi del passo 5 (Benvenuto, «i» di ogni pagina, mappa del menu delle Regole), solo Markdown in `proposte/v70/testi/`.
  - **Revisioni a giro**: Claude rivede Codex, Codex rivede Grok, Grok rivede VS Code, VS Code rivede Claude. Idee per la 7.0 di ognuno in `proposte/v70/idee-<nome>.md`.
- **Passo 1a · Guardiano delle sorgenti** · Claude · `Fatto` · unito nel registro il 2 dicembre (PR #166, revisione di VS Code e approvazione di Grok, correzione per i ritorni a capo di Windows). Prossimo: niente; il workflow gira nelle PR e ogni giorno alle 6:47 UTC.
- **6.9.5 · Home invernale** · Claude · `In prova nel Lab` · ramo `claude/695-home-inverno`, `rilascio/r695/applica.py`: nelle skin Inverno e Notte Tropicale Leghe Fantacalcio subito sotto l'avviso della versione, poi «La tua lega, oggi», la tua squadra, Giornale, il resto come prima (Gianluca, 2 dicembre; Notte Tropicale «giusto per avere uno standard»); in tutte le grafiche il titolo «La tua lega, oggi» sopra le notifiche (segnalazione del 1° dicembre). Prossimo: revisione di VS Code, foto a Gianluca, tipo di versione (proposta: correzione minore) e «Vai».
- **6.9.5 · Rilascio** · Claude · `Online` (3 dicembre, `gh-pages` `5d8a99c`, PR del sito #42) · sorgenti ufficiali e Lab nella PR #169 del registro, scheda `rilascio/r695/RILASCIO.md`. Prossimo passo: unire la #169 (Guardiano verde dopo il rilascio).

- **Passo 3 · Lega e Stadio con un solo codice** · Claude · `In prova nel Lab` · ramo `claude/lega-stadio-70`, PR in bozza (la rivede ChatGPT): piano in `proposte/v70/lega-stadio.md`, generatore `rilascio/r70/lega-stadio/genera.py` (lo Stadio prodotto dalla Lega con regole fisse). Gianluca il 3 dicembre: «Vai con la pagina generata». Fatte nel Lab: Campo, Notifiche e Versioni (Stadio identico byte per byte a prima, tranne l'avviso; prova delle foto 0 errori). Prossimo passo: revisione di ChatGPT, poi Derby e Albo.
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
- **Skin Inverno** · Claude · `Online con la 6.8` (30/11, `gh-pages` `131e06f`, sito `main` `2a402b2`; manca solo l'unione della PR del registro per la Radio). Revisione della PR #149: skin sotto i 2 MB (PDF in `lab/giornale-inverno/`), controlli in `rilascio/r68/applica.py`, CSS compatto in tre file sotto i 60 KB (`temi/inverno/compatta.py`) da pubblicare con la 6.8.1 (`rilascio/r681/applica.py`) dopo il «Vai» di Gianluca · ramo `claude/ogirrr-winter-edition-design-38mj6z` del registro: `temi/inverno/` (CSS, script, kit di Gemini in `foto/`, `lab.py`, `CREDITI.md`), voce in `temi/evento-loader.js` (1° dicembre–6 gennaio, edizioni per data), `temi/catalogo.json`, prova `temi/prova_evento.js` (23 casi superati) e 225 casi Chromium (3 edizioni × 15 pagine × 5 schermi, niente scorrimento laterale né errori). Decisioni di Gianluca: grafica unica, molto evidente, tre edizioni (Winter 1–24, Christmas 25–30, New Year 31–6).

## Aspetta Gianluca
- **Tema evento temporaneo (18–20 novembre)** · ChatGPT e Claude · `In corso`. ChatGPT: demo a sé in `temi/` sul ramo `chatgpt/theme-engine-vice-city-event`. Claude: caricatore con le date `temi/evento-loader.js` (prova `temi/prova_evento.js`) e proposta «Notte Tropicale» sopra le pagine vere (`temi/notte-tropicale/`: scena originale, griglia neon, schede scure; variante con foto vera CC0 `?evento-sfondo=foto`, crediti in `temi/notte-tropicale/CREDITI.md`, titoli in Kaushan Script; nel Lab solo a mano con `?evento=notte-tropicale`, aggiunta da `temi/notte-tropicale/lab.py`, da rilanciare dopo ogni `rilascio/rXYZ/lab.py`). Serve il «Vai, pubblica» di Gianluca prima del 18; nome definitivo da scegliere (non «Vice City»).
- **SQL dei personaggi che votano durante la settimana** (`sql/mvp-personaggi-621.sql`) · Claude · `Aspetta Gianluca` · Provato su PostgreSQL locale (`prove/v62/postgres_personaggi.py`, 10 prove). La 6.2.1 è online: Gianluca lo incolla nell'SQL Editor di Supabase prima dell'apertura della votazione della 8ª giornata.

## Online con la 6.2.2 (16 novembre, `gh-pages` `64a243b`)
- **Carriera sul telefono** · Claude · `In prova nel Lab` · `rilascio/r622/` e anteprima in `lab/integrata-62/`.
- **Tabellone della Fiducia a ogni ingresso nella Carriera** · Claude · `In prova nel Lab` · `rilascio/r622/`.
- **Niente alone al tocco su «‹ O Girrr» e sugli altri link** · Claude · `In prova nel Lab` · `rilascio/r622/`.
- **Notifiche: logo e titolo come nelle altre pagine** · Claude · `In prova nel Lab` · `rilascio/r622/`.
- **Schede del Derby e Campionato/Champions Cup** · Claude · `In prova nel Lab` · `rilascio/r622/`.
- **Registro: barra in alto più piccola e un solo interruttore Lega/Stadio** · Claude · `In prova nel Lab` · `registro.css`, `registro.js` e `rilascio/r62/lab62.js`.

## In corso · 17 novembre 2026 · ChatGPT
- **Notte Tropicale · Estensione delle forme alle pagine rimanenti** · ChatGPT · `Aspetta Gianluca · PR #128 (bozza, Chromium 37/37)` · branch `chatgpt/notte-tropicale-pagine`.
- **Home Notte Tropicale · Correzione delle schede (17/11/2026, ChatGPT)** · `Aspetta Gianluca` · stesso ramo `chatgpt/notte-tropicale-pagine`, PR [#128](https://github.com/giandjcosta/o-girrr-registro/pull/128).

## Da fare
- **Verificare Spogliatoio e Totogirrr nella 6.2.1** (elenco di Gianluca del 16 novembre) · Nessuno ancora · `Da fare`.
- **Safari e Firefox veri, e telefoni veri** · Tutti · `Da fare` · Nell'ambiente di Claude c'è solo Chromium. I workflow di GitHub provano anche WebKit e Firefox, ma non i dispositivi veri.

## Fatto di recente
- 17 novembre 2026 · Claude · **6.2.4 online** (con il «Vai» di Gianluca): `gh-pages` `6276dc6` (PR #22 del sito), 63 pagine controllate sul sito vero. Per tornare indietro: «Revert» della PR #22.
- 16 novembre 2026 · Gianluca e Claude · **6.2.3 online**: `gh-pages` `4b0fc71` (PR #21 del sito, unita da Gianluca), 63 pagine controllate sul sito vero. Per tornare indietro: «Revert» della PR #21.
- 16 novembre 2026 · Gianluca · **First Pull Request made by me**: una riga nel quaderno, commit e merge dal browser
- 16 novembre 2026 · Claude · **6.2.2 online**: `gh-pages` `64a243b` («Carriera e Derby più fluidi»).
- 16 novembre 2026 · Claude · **6.2.1 online**: `gh-pages` `19653ba`, `main` del sito `4074b62`, provata sul sito vero (60 pagine).
- 16 novembre 2026 · Claude · Decisioni di Gianluca: Anteprima del Registro di nuovo alla versione online (6.2) in sola lettura, la 6.2.1 resta nel Lab; Ramificazioni solo a mano (`ramificazioni.yml` con il solo «Run workflow»).
- 16 novembre 2026 · Claude · `anteprima/build.py` di nuovo funzionante dopo il nuovo menu del Lab: l'allineamento automatico del Registro era fermo dalle 11:01 (PR #115).
- 16 novembre 2026 · Claude · Archivio con i prototipi e l'anteprima storica della 5.5. «Link utili» del README aggiornati. Regole comuni in `REGOLE-LAVORO.md` e questo quaderno.
