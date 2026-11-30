# Skin Inverno · Video della giornata (Claude, 30 novembre 2026; Gianluca: «i video natalizi ed invernali dovrebbero aver la loro grafica ed il loro suono, come lo speciale GTA 6»)

Stesso calendario del Giornale: giornate **10 e 11 Winter Edition**, **12 Christmas Edition**, **13 New Year 2027**; dalla 14ª torna il video di sempre.

## Grafica (fatta)
In `rilascio/video/remotion/`, accanto allo speciale Notte Tropicale, che resta com'era:
- sfondo verticale dell'edizione (`temi/inverno/foto/sfondo-winter-v.webp`, `sfondo-natale-v.webp`, `sfondo-capodanno-v.webp`) con un velo scuro per leggere i risultati;
- il nome dell'edizione sotto i titoli: copertina, logo della Coppa e chiusura;
- colori dell'edizione: ghiaccio (Winter), oro e verde (Christmas), oro e viola (New Year).

Prova: `SITO=COPIA_GH_PAGES GIORNATA=7 SKIN=natale SOLO_FOTOGRAMMI=1 node render.mjs CHROME` (fotogrammi), oppure `GIORNATA=7 SKIN=natale bash rilascio/video/fai_video.sh COPIA uscita.mp4` (video intero).
Provato il 30/11 sulle tre edizioni (fotogrammi) e con un video intero di Natale: 36,5 s, 720×1280, audio presente.

## Suono (manca solo il brano di Gianluca)
`fai_video.sh` usa `rilascio/video/musica/<edizione>.mp3` (`inverno.mp3`, `natale.mp3`, `capodanno.mp3`) come Vice City:
- dall'inizio sui risultati del Campionato;
- di nuovo dall'inizio sul logo della Coppa;
- in chiusura gli ultimi 9 secondi del brano, che scendono fino al silenzio.

Gli effetti (fischi, pop, whoosh) restano quelli di sempre. Senza il file il video si fa lo stesso, con la musica normale.
Il brano va scelto da Gianluca, libero da diritti (come «Welcome to Vice City»), lungo almeno 40 secondi, con l'attacco forte entro i primi 2 secondi.

Prompt per un generatore di musica:
- **Winter Edition**: «Energetic cinematic winter sports anthem, 120 BPM, sleigh bells and crisp glockenspiel over punchy drums and wide synth strings, icy and bright, stadium feel, strong hit in the first second, instrumental, 45 seconds, clean ending».
- **Christmas Edition**: «Upbeat festive football TV theme, 125 BPM, jingle bells, brass stabs and warm orchestra, joyful Christmas melody, stadium energy, big hit at the start, instrumental, 45 seconds, final chord».
- **New Year 2027**: «Euphoric countdown party anthem, 128 BPM, sparkling synths, claps and fireworks-like risers, brass hits, celebratory stadium energy, drop in the first two seconds, instrumental, 45 seconds, big final hit».
