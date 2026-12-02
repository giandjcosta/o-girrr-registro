# Prova delle foto · 2 dicembre 2026

Confronta due copie complete del sito (per esempio `lab/integrata-62`) con Chromium, usando `prova_foto.js`.
Blocca le chiamate fuori dall'origine e salva rapporto e immagini nella cartella indicata, pronta per gli artefatti CI.
Confrontando una cartella con un indirizzo web, congela i file JSON sulla base `--prima`; fra due cartelle i dati restano quelli di ciascuna base.
Uso: `node prove/v70/foto/prova_foto.js --prima BASE --dopo BASE [--output CARTELLA]`.
Playwright e Chromium sono fissati a 1.62.0 nel workflow. WebKit e Firefox non sono eseguiti.
Verifiche locali (2 dicembre 2026): 8 confronti PC/TV, normali/Inverno, identici in due esecuzioni consecutive; la mutazione artificiale di `assets/base.css` è stata rilevata (94% circa di pixel diversi), con rapporto e immagini.
Il confronto della copia `gh-pages` (`131700a`) con il sito online ha eseguito 208 casi: 198 passano, 10 falliscono nella skin Inverno su alcune pagine da telefono e Home Lega PC, con differenze fino all'8% e altezze diverse. La prova segnala queste differenze senza alzare la soglia; va chiarito il disallineamento prima di usare quel confronto come verifica verde.
Playwright e Chromium sono usati solo in CI, fissati a 1.62.0. WebKit e Firefox non sono stati eseguiti. Le immagini sono risultati temporanei: non vanno aggiunte al repository.

