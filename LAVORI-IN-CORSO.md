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
- **Passo 5 · Testi (Benvenuto, «i», menu Regole)** · Grok · `PR in bozza #170` · ramo `grok/testi-70` · file in `proposte/v70/testi/` (benvenuto.md, info-pagine.md, regole-menu.md) e due idee in `proposte/v70/idee-grok.md`. Solo testi, niente codice e niente pagine. Prossimo passo: revisione.

## 1° dicembre 2026 — Workflow più affidabili (VSCode)
- **Passo 2 · Workflow più affidabili** · VSCode · `In corso` · ramo `vscode/workflow-affidabili` · seguito il prompt «Workflow più affidabili», senza rifare il guardiano delle sorgenti già fatto da Claude; Codex farà la prova delle foto. Prossimo passo: verificare i workflow esistenti, individuare i controlli da rendere affidabili e mantenere le modifiche nel ramo richiesto.

