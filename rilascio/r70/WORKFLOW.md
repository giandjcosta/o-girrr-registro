# Proposta dei workflow più affidabili · 7.0

**Stato:** proposta nel registro, nessuna applicazione sul sito vero.
**Ramo:** `vscode/workflow-affidabili`
**Proposta di Gianluca:** 1° dicembre 2026.
**Autori del ramo:** Codex ha preparato la bozza iniziale; VSCode ha preso in consegna la proposta e firma i commit successivi.
**Perimetro:** la tabella fotografa i workflow esistenti, non li modifica. La proposta applicabile qui è solo `custode.yml`.

## Tabella dei workflow del sito (`main`)

| Workflow | Quando parte | Cosa scrive | Dipende da | Se salta un giro |
|---|---|---|---|---|
| `aggiorna-dati.yml` | schedule quotidiana e più giri nella fascia diurna; push del workflow; manuale (inventario del cron esistente) | `data.json` su `gh-pages` | sorgenti pubbliche di Fantacalcio | il giro successivo aggiorna solo ciò che cambia |
| `avvisa-ramificazioni.yml` | manuale | nessun file; avvisa il Registro | segreto `REGISTRO_AVVISO` | resta manuale; il Registro tiene il controllo giornaliero |
| `controllo-fallimenti.yml` | 05:50 UTC al giorno; manuale | Issue su GitHub | API GitHub e workflow scritti | un fallimento può restare senza notifica finché non riparte |
| `curva-coda.yml` | manuale | approva/scarta la coda su `main` | database e coda della Curva | niente doppioni: la coda resta |
| `curva-subito.yml` | schedule frequente; manuale (inventario del cron esistente) | post della Curva e marker su `main` | database e dati della Curva | il giro successivo ripete solo ciò che non è uscita |
| `dopo-giornata.yml` | ogni 2 ore al minuto 40; manuale; push solo su `moviola-manuale.json` | dati su `gh-pages`; coda, post, Moviola e `giornate.json` su `main` | giornata chiusa e voti | schedule saltato: il custode rileva la giornata chiusa e rilancia (al massimo 2 volte, poi allarme) |
| `premi-giornata.yml` | una volta al giorno; manuale (inventario del cron esistente) | database dei premi, nessun file con il normale controllo | dati su `gh-pages` e chiave server | la procedura è rieseguibile e riconosce i duplicati |
| `radio-giornata.yml` | schedule periodica; manuale (inventario del cron esistente) | MP3 e riferimenti su `gh-pages`; usa il segreto Gemini | Giornale, calcoli e dati | il giro successivo riprova se Gemini fallisce; il custode rilancia se manca (al massimo 2 volte, poi allarme) |
| `release-automatiche.yml` | ogni 3 ore al minuto 23; manuale | tag e release su GitHub | cima di `versioni.json` su `gh-pages` | rieseguibile: una release già esistente non viene rifatta |
| `scambi-giornata.yml` | 06:41 UTC al giorno; manuale | rose, classifica e dati su `gh-pages`; notizie su `main`; segna gli scambi nel database | importazione delle rose e segreti della Curva | il prossimo giro ripete solo gli scambi ancora aperti |
| `tifosi-giornata.yml` | ogni 15 minuti ai minuti 4,19,34,49; manuale | dati del voto su `main` e `gh-pages` | database e orari di apertura/chiusura | il giro successivo continua o chiude il voto |
| `video-giornata.yml` | dopo il completamento di `dopo-giornata`; ogni ora al minuto 52; manuale | video, copertina e archivio su `gh-pages` | calcoli della giornata | il controllo successivo ricrea solo il video mancante |

`video-giornata.yml` usa già `workflow_run` verso `dopo-giornata.yml`. Gli altri passaggi dipendono ancora soprattutto da schedulazioni indipendenti.

## Tabella dei workflow del Registro

| Workflow | Quando parte | Cosa scrive | Dipende da | Se salta un giro |
|---|---|---|---|---|
| `anteprima-52-qa.yml` | manuale | risultati Actions | anteprima 5.2 | niente scritture persistenti |
| `anteprima52-toto-milestone.yml` | manuale | risultati Actions | Totogirrr | niente scritture persistenti |
| `carriera-backend-52-qa.yml` | manuale | risultati Actions | backend 5.2 | niente scritture persistenti |
| `chatgpt-anteprima-53-qa.yml` | manuale | risultati Actions | anteprima 5.3 | niente scritture persistenti |
| `chatgpt-integrazione-53-qa.yml` | manuale | risultati Actions | integrazione 5.3 | niente scritture persistenti |
| `chatgpt-integrazione-60-qa.yml` | manuale | risultati Actions | integrazione 6.0 | niente scritture persistenti |
| `chatgpt-lavori-31-ott-qa.yml` | manuale | risultati Actions | documenti del 31 ottobre | niente scritture persistenti |
| `chatgpt-notte-tropicale-qa.yml` | `pull_request` e manuale | risultati Actions | pagine della skin | il prossimo PR o run manuale riprova |
| `chatgpt-tabellone-annuario-qa.yml` | manuale | risultati Actions | Tabellone/Annuario | niente scritture persistenti |
| `claude-collaudo-55.yml` | manuale | risultati Actions | build 5.5 | niente scritture persistenti |
| `correzioni-611-qa.yml` | manuale | risultati Actions | Carriera/Curva 6.1.1 | niente scritture persistenti |
| `fiducia-universale52-qa.yml` | manuale | risultati Actions | calcolo fiducia 5.2 | niente scritture persistenti |
| `fiducia52-qa.yml` | manuale | risultati Actions | calcolo fiducia 5.2 | niente scritture persistenti |
| `giro-boa-602-qa.yml` | manuale | risultati Actions | bilanci 6.0.2 | niente scritture persistenti |
| `integrazione-62-qa.yml` | push e manuale | risultati Actions | integrazione 6.2 | il prossimo push o run manuale riprova |
| `produzione52-qa.yml` | manuale | risultati Actions | release 5.2 | niente scritture persistenti |
| `ramificazioni.yml` | manuale | aggiorna il grafo del Registro su ramo tecnico | registri dei due repository | il successivo run manuale ripete |
| `registro-browser-qa.yml` | push, PR e manuale | risultati Actions | browser delle pagine | il prossimo evento riprova |
| `sincronizza-registro.yml` | push, ogni 6 ore al minuto 23, manuale | aggiorna Anteprima/ufficiale/archivio nel Registro | gh-pages del sito | il giro successivo riallinea |
| `standard-qa.yml` | PR, push e manuale | risultati Actions | standard e prove | il prossimo evento riprova |
| `sonda-gemini.yml` | manuale | risultati Actions | segreto Gemini | niente scritture persistenti |
| `voci-altre.yml` | manuale | risultati Actions | librerie vocali | niente scritture persistenti |
| `voci-chirp.yml` | manuale | risultati Actions | Chirp | niente scritture persistenti |
| `voci-confronto.yml` | manuale | risultati Actions | confronti vocali | niente scritture persistenti |
| `voci-emozioni.yml` | manuale | risultati Actions | Gemini | niente scritture persistenti |
| `voci-gemini.yml` | manuale | risultati Actions | Gemini | niente scritture persistenti |
| `voci-girrr.yml` | manuale | risultati Actions | pronuncia Girrr | niente scritture persistenti |
| `voci-prova.yml` | manuale | risultati Actions | sistema di prove vocali | niente scritture persistenti |
| `voci-puntata.yml` | manuale | risultati Actions | puntata completa | niente scritture persistenti |

## Proposta

1. **Catena reale dopo i calcoli.**
   - `dopo-giornata.yml` rimane il responsabile della produzione dei calcoli.
   - Al successo pubblica un `repository_dispatch` o, dove è già possibile, usa `workflow_run`.
   - I destinatari sono Giornale/Tabellone, Radio e Video; la coda della Curva resta separata perché ha tempi e approvazione propri.
   - Ogni destinatario controlla prima se il passo è già fatto per quell'ultima giornata.

2. **Orari residui ai minuti non tondi.**
   - Quando un workflow esistente verrà aggiornato con il «Vai», si sposterà il suo orario a un minuto non tondo.
   - Le schedulazioni esistenti elencate sopra sono solo inventario: in questa PR non si toccano i workflow del sito.
   - Le schedulazioni non sono una garanzia di esecuzione; restano una riserva.

3. **Custode.**
   - `custode.yml` gira ogni ora al minuto 13.
   - Legge `gh-pages` e `main`; prima del dispatch aggiunge l'ora dell'invio al marker di giornata e fase in `calcoli/custode-tentativi.json` su `main` (elenco degli invii).
   - **Il marker non vuol dire «fatto».** La fase è fatta solo con l'esito positivo vero: `fatta` in `giornate.json` per i calcoli, MP3 della Radio e video su `gh-pages`. Il marker serve solo a non mandare doppioni mentre il workflow lavora.
   - **Il marker scade.** Un nuovo invio è possibile quando l'ultimo è più vecchio di 6 ore (più del run più lungo) o, subito, quando il run del destinatario **lanciato dal Custode** dopo l'invio è finito `failure`, `cancelled`, `timed_out` o `startup_failure`. Il Custode lancia con l'API REST (`POST …/dispatches` con `return_run_details: true`), che restituisce l'identificativo del run creato; lo salva in `"<giornata>:<fase>:run"` e controlla solo quel run. Un altro run dello stesso flusso, lanciato a mano o da un altro workflow con lo stesso token, anche se fallisce, non conta come suo tentativo e non fa scattare né un nuovo invio né l'allarme. Se GitHub non restituisce l'identificativo, decide la scadenza di 6 ore. Al massimo 2 invii per giornata e fase, per non consumare Gemini all'infinito.
   - **Il fallimento si segnala.** Run avviato fallito, invio non accettato da `gh`, o 2 invii fatti con la fase ancora da fare: il job del Custode finisce rosso con un `::error` che dice fase, giornata e motivo (GitHub manda l'avviso dei run falliti; `controllo-fallimenti.yml` apre la Issue). L'allarme resta a ogni giro finché la fase non è fatta o il marker non viene azzerato.
   - Controlla i run attivi per non duplicare un lavoro già in corso.
   - Gli impegni attesi sono identici: calcoli, Giornale/Tabellone, Radio e Video della stessa ultima giornata.
   - Se la lettura dei run con `gh api` esce con errore, il job fallisce prima di decidere.

   **Recupero a mano** (tentativi esauriti): guardare il run fallito in Actions e correggere la causa; poi, con il «Vai» di Gianluca, togliere le righe `"<giornata>:<fase>"` e `"<giornata>:<fase>:run"` da `calcoli/custode-tentativi.json` su `main` (commit «Claude: azzera il marker …» o con il nome di chi lo fa) oppure lanciare a mano il workflow destinatario. Al giro dopo il Custode vede la fase fatta, o riparte da zero invii.
   - Non usa servizi a pagamento nelle prove: è una proposta e non viene lanciata.

4. **Concurrency e push sicuri.**
   - Un gruppo per `main` dei calcoli, uno per `gh-pages` dei dati, uno per le release.
   - `cancel-in-progress: false` per i calcoli e i lavori che possono scrivere.
   - Prima di ogni `git push`, `git pull --rebase origin <ramo>`.
   - Nessun push misto su `gh-pages` da più workflow paralleli.

## Come provarlo senza toccare il sito

- Verifica sintassi: `actionlint v1.7.7 <file>`.
- Verifica YAML, trigger, permessi e sintassi delle espressioni nel solo registro.
- Può essere usato un clone locale di `gh-pages` con dati fissi.
- Il custode deve avere una prova che controlla: nessuna giornata chiusa, giornata già calcolata, calcolo mancante, Radio già uscita, Radio mancante e run già attivo.
- Non lanciare workflow reali, non usare Gemini, Supabase o API a pagamento, non modificare `gh-pages`.

## Come tornare indietro

Questa proposta non è applicata al sito. Se la PR del Registro viene unita con «Squash and merge», annullarla con:

```text
git revert <sha-del-commit-squash>
```

## Risultato di actionlint

- Prova del 3 dicembre 2026: `actionlint v1.7.7` su `custode.yml`.
- Prova automatica: `python3 rilascio/r70/main/calcoli/test_custode.py`.
- I file `aggiorna-dati.yml` e `radio-giornata.yml` non fanno parte della proposta: si documentano i workflow esistenti senza copiarli o modificarli.
- Non provati su GitHub Actions reale, perché la PR resta in bozza e il passo sul sito richiede il «Vai» di Gianluca.

La prova del Custode copre: nessuna giornata chiusa; calcoli già fatti con Radio e Video presenti; calcoli mancanti oltre soglia; Radio già uscita; Radio mancante; run attivo. Verifica inoltre: marker recente senza esito e seconda esecuzione identica non producono un nuovo dispatch; marker scaduto sì; un run lanciato dal Custode e fallito dopo l'invio fa riprovare e segnala, mentre un run con un altro identificativo (vecchio, di orario, lanciato a mano o da un altro dispatch dello stesso bot) non conta, e senza identificativo decide la scadenza; l'invio usa l'API REST con gli input `inputs[…]` e legge `workflow_run_id`; con 2 invii fatti resta solo l'allarme, che sparisce a fase fatta; un codice di uscita non zero di `gh` è un errore. Lo scenario `ScenarioFallimentoDownstream` fa girare `main()` quattro volte con `gh` e `git` finti: invio, run fallito → secondo invio e job rosso, di nuovo fallito → solo allarme, nessun terzo invio; un secondo scenario fa fallire un run lanciato a mano dopo l'invio del Custode: nessun nuovo invio, nessun allarme.
