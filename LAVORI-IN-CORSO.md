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
- **Passo 5 · Testi (Benvenuto, «i», menu Regole)** · Grok · `PR #170` · ramo `grok/testi-70` · file in `proposte/v70/testi/` (benvenuto.md, info-pagine.md, regole-menu.md, testi-finali.md) e due idee in `proposte/v70/idee-grok.md`. Solo testi, niente codice e niente pagine. Conflitto con main risolto; prossimo passo: unire.

## 1° dicembre 2026 — Workflow più affidabili (VSCode)
- **Passo 2 · Workflow più affidabili** · VSCode, poi Claude · `Fatto, da rivedere` · ramo `vscode/workflow-affidabili`, PR #167. VSCode non è usabile al lavoro (Gianluca, 3 dicembre): le correzioni dopo la revisione le ha fatte Claude (marker del Custode che scade, fallimento segnalato, scenario in `test_custode.py`). Prossimo passo: revisione di ChatGPT.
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
- **7.0 · Cose visibili (Gianluca, 3 dicembre: «Hai il mio vai per tutto»; ordine: effetti, velocità, menu, diretta per ultima)** · Claude · `In prova nel Lab` · ramo `claude/70-effetti`. Fatte: passaggio morbido tra le pagine (avanti e indietro, titolo che resta), Classifica viva nel Tabellone, loghi più leggeri (da 1,9 MB a 552 KB; Home su telefono lento: elemento principale in 1,7 s invece di 3,8 s), Benvenuto nella Home (testi provvisori: **Grok** li può rivedere in `proposte/v70/testi/`). Prossimo passo: revisione, la «i» in ogni pagina e il menu unico delle Regole; la diretta «Parziale» per ultima.
- **Lega e Stadio con un solo codice** · Claude · `Da fare` (Gianluca: «da fare, assolutamente»).
  - **Misura del 1° dicembre** sulle sorgenti ufficiali: le due copie sono uguali per l'87-100 %. Righe diverse per pagina: campo 28, curva 76, albo 91, tabellone 147, app 157, index 165, giornale 91 su 329. La differenza è quasi tutta stile e percorsi (`../../`).
  - **Piano, una pagina per volta, dalle più simili** (Campo, Curva, Albo, poi le altre):
    1. una sola sorgente per pagina;
    2. lo stile Stadio in un file a parte (`assets/stadio.css`, sopra `assets/base.css`);
    3. la pagina dello Stadio generata da quella della Lega da uno script, oppure la stessa pagina che sceglie la grafica (da decidere con Gianluca guardando la prima pagina nel Lab);
    4. i due indirizzi di oggi restano, per segnalibri e app installate.
  - **Controllo:** a ogni pagina unificata, la prova delle foto confronta Lega e Stadio prima e dopo: devono restare identiche.
