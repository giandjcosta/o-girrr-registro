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

Brani: `rilascio/video/musica/inverno.mp3` (**scelto da Gianluca il 30/11: «Winter Background» di Atlas Audio, Pixabay**, tempi in `inverno.tempi`), `natale.mp3` (**scelto da Gianluca il 30/11: «Santa Magic Year Achievement Drums» di RED Productions, Pixabay**, tempi in `natale.tempi`), `capodanno.mp3` (**scelto da Gianluca il 30/11: «New Year Beat» di Tunetank, Pixabay**, salvato 5,5 dB più basso perché l'originale satura; tempi in `capodanno.tempi`). Con `<edizione>.tempi` si dice da dove parte (`inizio=`, una parte viva) e dove finisce la musica (`fine=`). Il brano scorre continuo, senza salto sulla Coppa (Gianluca, 30/11: stesso brano, il salto si sente e basta); `coppa=` solo se si vuole un'altra parte. Quando la Champions Cup non si gioca, nessun passaggio, in tutti i video.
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

## Prompt per brani e suoni (da incollare nei generatori; nomi dei file da salvare tra parentesi)
Musica: Suno, Udio, ElevenLabs Music o Stable Audio. Suoni: ElevenLabs Sound Effects (fino a 22 s per suono).

### Brani (`musica/`)
- `inverno.mp3`: «Instrumental winter sports TV theme, 128 BPM, epic and bright, sleigh bells, glockenspiel and pizzicato strings over punchy drums and a driving bass, icy synth pads, big hit on the first beat, heroic brass melody, 50 seconds, ends on a big final hit and a ringing chord».
- `natale.mp3`: «Instrumental Christmas football TV theme, 128 BPM, joyful and festive, jingle bells, brass section and full orchestra over a modern pop drum beat, big opening hit, catchy original Christmas melody, 50 seconds, ends with a big final hit and bells ringing out».
- `capodanno.mp3`: «Instrumental New Year's Eve party anthem, 128 BPM, euphoric electronic pop with brass stabs, claps and sparkling synths, firework risers, drop in the first two seconds, 50 seconds, ends with a big final hit and firework sparkles».

### Suoni (`suoni/<edizione>/`)
| File | Winter (`inverno/`) | Christmas (`natale/`) | New Year (`capodanno/`) |
|---|---|---|---|
| `apertura.mp3` | Magical winter shimmer, sleigh bells and glockenspiel sparkle rising, icy wind, ends on a bright chime, 2 seconds | Joyful sleigh bells shake with a warm celesta Christmas sparkle, 2 seconds | Clock ticking, then a firework whistle and a big explosion with sparkles, 2.5 seconds |
| `logo-lega.mp3` | Short powerful cinematic impact with icy crystal shatter and deep boom, 1 second | Festive impact, deep drum hit with a burst of jingle bells, 1 second | Firework explosion impact, deep boom with crackling sparkles, 1 second |
| `logo-coppa.mp3` | Icy riser into a big bright orchestral hit with shimmering bells, 1.5 seconds | Christmas orchestral riser with bells into a big brass hit, 1.5 seconds | Firework rocket whistle rising into a big bright burst, 1.5 seconds |
| `whoosh.mp3` | Fast cold wind whoosh with tiny ice crystals, 0.5 seconds | Quick swoosh with a light jingle bell tail, 0.5 seconds | Sparkler fizz swoosh, 0.5 seconds |
| `pop.mp3` | Single soft ice cube clink, bright and short, 0.2 seconds | Single small Christmas bell ding, 0.2 seconds | Champagne cork pop, short, 0.3 seconds |
| `podio.mp3` | Three ascending glockenspiel notes with sparkle, triumphant, 1.2 seconds | Three ascending festive bell chimes, 1.2 seconds | Three ascending firework pops with sparkles, 1.2 seconds |
| `finale.mp3` | Referee whistle, three short blasts, then a sleigh bells shake, 2 seconds | Referee whistle, three short blasts, then a cheerful sleigh bells flourish, 2 seconds | Referee whistle, three short blasts, then a big firework finale burst, 2.5 seconds |
| `atmosfera.mp3` | Calm snowy stadium at night, distant crowd murmur, gentle wind, seamless loop, 30 seconds | Cozy winter evening, crackling fireplace and distant stadium murmur, seamless loop, 30 seconds | Distant New Year's Eve fireworks and crowd murmur at night, seamless loop, 30 seconds |

### Suoni scelti da Gianluca (30/11, Pixabay)
- Winter, `suoni/inverno/apertura.mp3`: «Sleigh Bells» (MissyWhimsyArt), primi 3 s con sfumata.
- Christmas, `suoni/natale/apertura.mp3`: «Happy Jingle Bells (short)» (Bodleasons), 3 s dall'attacco.
- New Year, `suoni/capodanno/apertura.mp3`: «Fireworks 07» (Dragon Studio), 4 s.

Gli altri effetti restano quelli di sempre. Il montaggio ha un limitatore a −2 dB: nessun video supera lo zero.
