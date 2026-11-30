# Skin Inverno · Video della giornata (Claude, 30 novembre 2026; Gianluca: «i video natalizi ed invernali dovrebbero aver la loro grafica ed il loro suono, come lo speciale GTA 6»)

Stesso calendario del Giornale: giornate **10 e 11 Winter Edition**, **12 Christmas Edition**, **13 New Year 2027**; dalla 14ª torna il video di sempre.

## Grafica (fatta)
In `rilascio/video/remotion/`, accanto allo speciale Notte Tropicale, che resta com'era:
- sfondo verticale dell'edizione (`temi/inverno/foto/sfondo-winter-v.webp`, `sfondo-natale-v.webp`, `sfondo-capodanno-v.webp`) con un velo scuro per leggere i risultati;
- il nome dell'edizione sotto i titoli: copertina, logo della Coppa e chiusura;
- colori dell'edizione: ghiaccio (Winter), oro e verde (Christmas), oro e viola (New Year).

Prova: `SITO=COPIA_GH_PAGES GIORNATA=7 SKIN=natale SOLO_FOTOGRAMMI=1 node render.mjs CHROME` (fotogrammi), oppure `GIORNATA=7 SKIN=natale bash rilascio/video/fai_video.sh COPIA uscita.mp4` (video intero).
Provato il 30/11 sulle tre edizioni (fotogrammi) e con un video intero di Natale: 36,5 s, 720×1280, audio presente.

## Suono (Gianluca, 30/11: le canzoni generate da Claude non vanno bene; brani e suoni li sceglie lui)
Il montaggio è pronto, mancano solo i file. Finché non ci sono, il video usa musica ed effetti di sempre.

Brani: `rilascio/video/musica/inverno.mp3`, `natale.mp3`, `capodanno.mp3`.
- Dall'inizio sui risultati, di nuovo dall'inizio sul logo della Coppa, gli ultimi 9 secondi sulla chiusura.
- Almeno 40 secondi, con l'attacco forte nei primi 2.

Suoni: `rilascio/video/suoni/<edizione>/` (cartelle `inverno`, `natale`, `capodanno`). Ogni file presente prende il posto dell'effetto normale; quelli che mancano restano i soliti.

| File | Dove suona | Al posto di |
|---|---|---|
| `apertura.mp3` | inizio del video, sopra il logo (in più) | — |
| `logo-lega.mp3` | logo del Campionato | colpo secco |
| `logo-coppa.mp3` | logo della Champions Cup | salita e colpo |
| `whoosh.mp3` | ogni cambio di scena | fruscio |
| `pop.mp3` | ogni partita che entra | pop |
| `podio.mp3` | salita del podio | salita |
| `finale.mp3` | «Tutto su O Girrr» | triplice fischio |
| `atmosfera.mp3` | sotto tutto il video, molto basso | brusio dello stadio |

Prova: `GIORNATA=7 SKIN=natale bash rilascio/video/fai_video.sh COPIA_GH_PAGES uscita.mp4`.
