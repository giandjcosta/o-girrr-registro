# O Girrr · Il laboratorio e il registro

**O Fant A Girrr** è una lega di fantacalcio tra amici. **O Girrr** è la sua app web: classifica, Tabellone, Campo, Totogirrr, Curva (il social della lega), Giornale in PDF, Radio, Statistiche e altro, in due grafiche, **Lega** e **Stadio**.

Questo repository è il **laboratorio** dell'app: qui si provano le novità prima di metterle sul sito vero, e qui si tiene il registro di cosa è cambiato. Niente di quello che c'è qui tocca il sito vero finché Gianluca non dà il suo «Vai».

## Cosa vuoi fare?

| Voglio… | Vai qui |
|---|---|
| **Provare la prossima versione, uguale al sito** | [Lega](https://giandjcosta.github.io/o-girrr-registro/lab/integrata-62/girrr/) · [Stadio](https://giandjcosta.github.io/o-girrr-registro/lab/integrata-62/stadio/girrr/): copia completa del sito con tutte le novità unite nel registro. Se va bene, Gianluca dà il «Vai» e si porta sul sito vero |
| **Usare l'app** | [Lega](https://giandjcosta.github.io/o-fant-a-girrr/girrr/) · [Stadio](https://giandjcosta.github.io/o-fant-a-girrr/stadio/girrr/) · [Modalità ospite](https://giandjcosta.github.io/o-fant-a-girrr/girrr/?ospite=1) (sola lettura, da condividere) |
| **Vedere cosa è cambiato** | [Registro](https://giandjcosta.github.io/o-girrr-registro/registro.html): Changelog, Aggiornamenti, Archivio delle versioni, Ramificazioni |
| **Provare le novità in arrivo** | [Laboratorio](https://giandjcosta.github.io/o-girrr-registro/lab/) (prove singole) e [Anteprima](https://giandjcosta.github.io/o-girrr-registro/registro.html#anteprima) (vecchia pagina del Lab, ferma alla 5.5) |
| **Capire le versioni uscite** | [Release su GitHub](https://github.com/giandjcosta/o-fant-a-girrr/releases) e pagina Versioni dell'app |
| **Lavorare sul progetto** | [`INDICE.md`](INDICE.md): da dove cominciare, in che ordine leggere, dove sta ogni regola |
| **Sapere a che punto siamo** | [`STATO.md`](STATO.md) (ultimi giorni) e [`LAVORI-IN-CORSO.md`](LAVORI-IN-CORSO.md) (chi fa cosa adesso) |

La versione online si legge sempre in [`registro-stato.json`](registro-stato.json): non è scritta qui perché cambierebbe a ogni rilascio.

## Come funziona

Il progetto sta in due repository:

- [`o-fant-a-girrr`](https://github.com/giandjcosta/o-fant-a-girrr) · **il sito vero**. Il ramo `gh-pages` è quello pubblicato (Lega in `girrr/`, Stadio in `stadio/girrr/`); il ramo `main` ha i workflow e i calcoli automatici (Curva, voti, Giornale, Radio, Redazione).
- `o-girrr-registro` · **questo repository**: Laboratorio, Anteprima, Registro, sorgenti delle pagine, strumenti di rilascio.

Il percorso di una novità:

1. Si prova qui, nel Laboratorio, e con le prove automatiche (telefono piccolo e grande, tablet, PC e TV, con i browser Chromium, WebKit e Firefox).
2. Gianluca la guarda e la certifica.
3. Con il suo «Vai» esplicito si pubblica sul sito: prima `gh-pages`, poi si controlla il sito vero, solo dopo `main`.
4. A ogni rilascio si aggiunge la versione a `versioni.json` (messaggio per il gruppo e changelog), si crea la release su GitHub e si aggiorna `STATO.md`.

Il Registro, l'Anteprima e l'Archivio si aggiornano da soli quando sul sito esce una versione nuova, oppure dopo le modifiche al Lab (workflow `sincronizza-registro.yml`).

## Per chi lavora qui

Valgono le stesse regole per tutti, persone e assistenti (Claude, ChatGPT, Grok, Perplexity, Aider, VS Code): ognuno può usare i suoi metodi e la sua creatività, dentro i valori fissati in [`STANDARD.md`](STANDARD.md) e le regole di [`AGENTS.md`](AGENTS.md) e [`REGOLE-LAVORO.md`](REGOLE-LAVORO.md). Per riprendere il lavoro in una chat nuova basta scrivere:

> Leggi `INDICE.md`, `STATO.md` e `LAVORI-IN-CORSO.md` nel repository o-girrr-registro e continuiamo da lì.

## Tutto il resto

Il repository non è un sito qualunque: è la cassetta degli attrezzi di una lega. Ogni cartella ha il suo scopo spiegato in [`INDICE.md`](INDICE.md). I dati della lega sono quelli ufficiali di Leghe Fantacalcio; il racconto (Giornale, Radio, Curva, personaggi) è il racconto di un campionato vero, scritto per il gruppo.
