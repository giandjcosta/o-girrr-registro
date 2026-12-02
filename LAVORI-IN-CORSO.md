# Lavori in corso · O Girrr

## 2 dicembre 2026 — Testi del passo 5 della 7.0 (Grok)
- **Passo 5 · Testi (Benvenuto, «i», menu Regole)** · Grok · `In corso` · ramo `grok/testi-70` · file in `proposte/v70/testi/` (benvenuto.md, info-pagine.md, regole-menu.md) e due idee in `proposte/v70/idee-grok.md`. Solo testi, niente codice e niente pagine. Prossimo passo: PR in bozza verso main del registro, revisione di Codex.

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

Ultimo aggiornamento: 2 dicembre 2026, Grok.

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
