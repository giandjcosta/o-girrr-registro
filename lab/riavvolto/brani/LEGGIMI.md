Qui vanno i brani di Girrr Riavvolto (Gianluca, 4-5 dicembre 2026).

**Dal 4 dicembre i brani suonano dall'anteprima di Spotify** (20-30 secondi, il pezzo lo sceglie Spotify, di solito il
ritornello): in `BRANI` basta il codice del link (`open.spotify.com/track/<codice>`) nel campo `sp`, per esempio
`{ nome: 'Gasolina · Daddy Yankee', sp: '5YoITs1m0q8UOQ4AW7N5ga' }`. Poi si lancia `python3 lab/riavvolto/brani/anteprime.py`,
che scrive gli indirizzi delle anteprime in `anteprime.json`. Niente account Spotify, niente lettore, niente file da caricare.
Gli mp3 qui sotto restano solo come alternativa.

- **Parte della lega:** `lega.mp3` per tutte le schede di tutti; se si vuole, un brano per un momento (`derby.mp3`,
  `coppa.mp3`, `curva.mp3`, `mercato.mp3`, `conferenze.mp3`, `gol.mp3`, `vetta.mp3`, `serie.mp3`, `finale.mp3`), che
  suona solo nelle schede di quel momento.
- **Parte di ogni squadra:** uno o più brani, divisi sulle sue 7 storie (con due brani: il primo nelle prime storie,
  il secondo nelle ultime). File con il nome della squadra in minuscolo e i trattini: `grodah.mp3`, `grodah-2.mp3`,
  `the-blue-brothers.mp3`, `the-blue-brothers-2.mp3`, …
- Mp3 di 30-40 secondi, già tagliati sulla parte scelta.
- In `index.html`, tabella `BRANI`: `lega: { nome: 'Titolo · Artista', da: 0 }`, `derby: { … }`,
  `'Grodah': [{ nome: '…', da: 0 }, { nome: '…', da: 0 }]`. Senza la riga il brano non suona e il file non si chiede.

Scelte del 4 dicembre (Gianluca: più moderni, ognuno con un senso, dal punto più bello). I brani di una parte suonano in fila: quando
un'anteprima finisce parte la successiva, così non si ripete. 

| Parte | Brani | Perché |
|---|---|---|
| Lega | Baianá · Bakermat, OSSESSIONE · Samurai Jay e Vito Salamanca | Scelta da Gianluca; la hit del 2026 |
| Derby | Freed From Desire · Gala, Send Them Off! · Bastille | Il coro da stadio, mandali a casa |
| Champions Cup | We Are the Champions · Queen | La Coppa |
| Gol | Gol · Sfera Ebbasta e Guè, Ô Neymar · Mc Jajau e Mc Rose da Treta | 197 gol, anche in funk brasiliano |
| Curva | DtMF · Bad Bunny, Sorry Scusa Lo Siento · Pinguini Tattici Nucleari | Le foto della Curva, le scuse dopo gli sfottò |
| Conferenze | Che fastidio! · Ditonellapiaga | Le polemiche in conferenza |
| Mercato | Si Es Trucho Es Trucho · Axel Rulay, Farruko ed El Alfa, Power Trip · JENNIE (GTA VI) | Gli affari veri e quelli finti |
| Serie | We Will Rock You · Queen | Rock da stadio |
| Vetta | Started From the Bottom · Drake, Bigger · Burna Boy (GTA VI) | Partiti dal basso, arrivati in cima |
| Finale | Starting From Zero · Justice e Michael McDonald | Da GTA VI: si riparte da zero |
| Mariana Coneja | MONACO · Bad Bunny, The Final Countdown · Europe | La capolista che comanda, il conto alla rovescia per il titolo |
| Grodah | Gasolina, Paint The Town Red · Doja Cat, La Copa de la Vida | Il Bomber; tre Derby su tre, la città colorata |
| AFA SELECCION | Bzrp #52 · Bizarrap e Quevedo, Muchachos · La Mosca Tsé-Tsé, Live Is Life · Opus | «Vamos muchachos» e lo 0-6 |
| Oranje VC | Don't Stop Me Now, Unstoppable · Sia, Seven Nation Army | Il Rimontista, quattro partite senza perdere |
| stif dc | Thunderstruck, Song 2 | L'Ammazzagrandi |
| The Blue brothers | Blue (Da Ba Dee), Un'estate italiana, versione Stadio | Il nome, il Muro e i Derby |
| Real Madrink | Pepas, Hala Madrid y nada más | Il Diplomatico, il nome dice tutto |
| Apo team | 100 MESSAGGI · Lazza, Vorrei ma non posto · J-Ax e Fedez, Waka Waka | Il Megafono della Curva |
| Atletico ma non troppo | ZITTI E BUONI · Måneskin, Nessun dorma · Pavarotti | L'Animale da Coppa |
| WOA | DÉSOLÉE · ANNA, The Show Must Go On · Queen | L'ultimo in classifica, ma lo Spettacolo continua |

Proposti ma non trovati dalla ricerca (servono i link di Gianluca): TUTA GOLD · Mahmood (Mariana Coneja), Enemy · Imagine
Dragons (stif dc), Blu celeste · Blanco (The Blue brothers), Calm Down · Rema e Selena Gomez (Real Madrink).
