# Skin Inverno · Video della giornata (Claude, 30 novembre 2026; Gianluca: «i video natalizi ed invernali dovrebbero aver la loro grafica ed il loro suono, come lo speciale GTA 6»)

Stesso calendario del Giornale: giornate **10 e 11 Winter Edition**, **12 Christmas Edition**, **13 New Year 2027**; dalla 14ª torna il video di sempre.

## Grafica (fatta)
In `rilascio/video/remotion/`, accanto allo speciale Notte Tropicale, che resta com'era:
- sfondo verticale dell'edizione (`temi/inverno/foto/sfondo-winter-v.webp`, `sfondo-natale-v.webp`, `sfondo-capodanno-v.webp`) con un velo scuro per leggere i risultati;
- il nome dell'edizione sotto i titoli: copertina, logo della Coppa e chiusura;
- colori dell'edizione: ghiaccio (Winter), oro e verde (Christmas), oro e viola (New Year).

Prova: `SITO=COPIA_GH_PAGES GIORNATA=7 SKIN=natale SOLO_FOTOGRAMMI=1 node render.mjs CHROME` (fotogrammi), oppure `GIORNATA=7 SKIN=natale bash rilascio/video/fai_video.sh COPIA uscita.mp4` (video intero).
Provato il 30/11 sulle tre edizioni (fotogrammi) e con un video intero di Natale: 36,5 s, 720×1280, audio presente.

## Suono (fatto)
Gianluca, 30/11: «facciamo una canzone per l'inverno, una per il Natale ed una per l'anno nuovo». Le compone
`rilascio/video/canzoni_feste.py` con numpy e gli strumenti di `musica.py`: niente servizi a pagamento, niente diritti da chiedere.
Le scrive in `rilascio/video/musica/inverno.mp3`, `natale.mp3` e `capodanno.mp3`: 49,6 s ciascuna, 128 battiti al minuto.

| Edizione | Melodia | Suoni in più |
|---|---|---|
| Winter | originale, La minore | sonagli della slitta |
| Christmas | «Jingle Bells» (1857, pubblico dominio) | sonagli della slitta |
| New Year | «Auld Lang Syne» (tradizionale) | fuochi d'artificio |

`fai_video.sh` le usa come Vice City:
- dall'inizio sui risultati;
- di nuovo dall'inizio sul logo della Coppa;
- gli ultimi 9 secondi, il finale con colpo e accordo lungo, sulla chiusura.

Si possono cambiare con un brano scelto da Gianluca con lo stesso nome; per rifarle: `python3 rilascio/video/canzoni_feste.py`.
