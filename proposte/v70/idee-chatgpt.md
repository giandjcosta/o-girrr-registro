# Idee per la 7.0 · ChatGPT (3 dicembre 2026)

Proposte da far decidere a Gianluca. Non sono funzioni esistenti né impegni di sviluppo.

## 1. «Agenda della lega» dentro l'app

- **Cosa vede chi usa l'app:** dalla Home apre un'agenda interna in ordine cronologico, con le giornate di Campionato e Champions Cup, le date delle partite quando pubblicate e lo stato (da giocare, in corso, conclusa). Ogni giornata porta al Tabellone o al Campo corrispondente. Se una data non è disponibile, compare «Dato non conservato» e non viene stimata.
- **Perché serve alla lega:** permette di capire rapidamente quando si gioca e cosa è in programma, senza scorrere tutte le giornate del Tabellone. È un'agenda consultabile dentro O Girrr, non un'esportazione verso Google Calendar: quella proposta esiste già in `proposte/idee-da-fare.md` ed era stata rimandata.
- **Quanto lavoro:** medio. Serve una vista calendario/lista adatta al telefono e alla TV, usando soltanto le date già presenti nei dati pubblicati. Prima va verificata la copertura delle date; nessun nuovo servizio, database o workflow è previsto.

## 2. «Contrasto elevato» per tutta l'app

- **Cosa vede chi usa l'app:** nelle impostazioni può attivare una modalità di contrasto elevato che rende più leggibili testi secondari, bordi, controlli, selezioni e indicatori di stato, sia nella grafica Lega sia nello Stadio e nelle skin. Campionato e Champions Cup restano distinguibili anche senza affidarsi soltanto al colore. La preferenza resta sul dispositivo.
- **Perché serve alla lega:** migliora la leggibilità su telefoni, tablet e TV, soprattutto in condizioni di luce difficili o per chi fatica a distinguere testi e controlli poco contrastati. È diversa dall'ingrandimento del testo già introdotto per le smart TV: qui cambia il contrasto, non la dimensione.
- **Quanto lavoro:** grande. La modalità deve essere coerente su tutte le pagine e le skin, senza alterare l'identità delle due grafiche; richiede una verifica sistematica di contrasto, stati attivi, focus e leggibilità nei vari schermi. Nessun database o workflow previsto.

## 3. «Miglior serie positiva in casa e in trasferta» nei Numeri

- **Cosa vede chi usa l'app:** al posto dei riquadri «Imbattute in casa» e «Imbattute fuori», due statistiche permanenti: «Miglior serie positiva in casa» e «Miglior serie positiva in trasferta». Ciascuna mostra la squadra (o le squadre a pari merito) con la sequenza più lunga di partite senza sconfitte nel rispettivo contesto e il numero di partite consecutive. La serie migliore resta registrata anche dopo che viene interrotta: non deve essere limitata alle squadre ancora imbattute al momento della visualizzazione. Prima che esistano partite sufficienti, si mostra «In attesa delle prime partite».
- **Perché serve alla lega:** evita che due riquadri diventino inutili quando tutte le squadre hanno perso almeno una partita in casa o in trasferta. Trasforma una statistica che può restare vuota in un record stagionale consultabile per tutta la competizione.
- **Quanto lavoro:** medio. Occorre calcolare le sequenze di risultati separatamente per casa e trasferta, gestire i pari merito e verificare che il criterio sia coerente con l'ordine cronologico delle partite. In linea di principio usa i risultati già disponibili e non richiede modifiche a database o workflow; questa disponibilità va verificata prima dello sviluppo.
