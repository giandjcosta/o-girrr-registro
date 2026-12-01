# Indice · Da dove cominciare

Questa pagina serve a chi arriva per la prima volta: una persona, un assistente (Claude, ChatGPT, Grok, Perplexity, Aider, VS Code…) o Gianluca stesso tra un mese. Ogni regola vive in **un solo documento**: qui sotto c'è quale.

## In due minuti

- **O Fant A Girrr** è una lega di fantacalcio tra amici. **O Girrr** è la sua app web: classifiche, Tabellone, Totogirrr, Curva, Giornale, Radio e altro.
- L'app vera sta nel repository [`o-fant-a-girrr`](https://github.com/giandjcosta/o-fant-a-girrr): il ramo `gh-pages` è il sito pubblicato, il ramo `main` ha i workflow e i calcoli.
- **Questo repository** (`o-girrr-registro`) è il laboratorio: qui si provano le novità (Lab e Anteprima), si tengono le sorgenti delle pagine, gli strumenti di rilascio e la memoria del progetto.
- Una novità arriva sul sito vero solo dopo la prova nel Lab e il «Vai» esplicito di Gianluca.

## Ordine di lettura per chi comincia a lavorare

1. [`AGENTS.md`](AGENTS.md) · Cosa serve il «Vai», come si scrivono i contenuti, le grafiche Lega e Stadio, i numeri di versione.
2. [`STANDARD.md`](STANDARD.md) · Come è fatto il sito: movimento, scorrimento, pesi, grafica, front-end, back-end. Se un'altra regola dice altro, vale questo.
3. [`REGOLE-LAVORO.md`](REGOLE-LAVORO.md) · Come si scrive il codice, si prova, si rilascia, si cerca un guasto; commit, rami e Pull Request.
4. [`STATO.md`](STATO.md) · Cosa è online, cosa è in prova, cosa resta da fare (solo gli ultimi giorni).
5. [`LAVORI-IN-CORSO.md`](LAVORI-IN-CORSO.md) · Chi sta facendo cosa adesso e il prossimo passo. Aggiornalo quando cominci e quando ti fermi.

## Tutti i documenti

| Documento | A cosa serve | Quando lo leggi |
|---|---|---|
| [`AGENTS.md`](AGENTS.md) | Regole del progetto, uguali per tutti gli assistenti (`CLAUDE.md` rimanda qui) | Sempre, all'inizio |
| [`STANDARD.md`](STANDARD.md) | Valori giusti per movimento, scorrimento, pesi, grafica, front-end, back-end, prove | Prima di ogni lavoro sul sito |
| [`REGOLE-LAVORO.md`](REGOLE-LAVORO.md) | Metodo di lavoro comune | Sempre |
| [`REGOLE-VERSIONI.md`](REGOLE-VERSIONI.md) | Come si scrivono messaggio e changelog di una versione | Prima di `aggiungi.py` |
| [`LIBRERIE.md`](LIBRERIE.md) | Elenco delle librerie esterne ammesse | Se aggiungi una libreria |
| [`STATO.md`](STATO.md) | Stato operativo degli ultimi giorni | All'inizio e alla fine di ogni lavoro |
| [`STATO-storico.md`](STATO-storico.md) | Le tappe del progetto, raggruppate per versione | Per capire come siamo arrivati qui |
| [`storico/`](storico/) | Le voci complete di `STATO.md` finché non sono state archiviate | Per i dettagli di una vecchia versione |
| [`LAVORI-IN-CORSO.md`](LAVORI-IN-CORSO.md) | Quaderno comune: chi fa cosa, passaggi di consegna | All'inizio e quando ti fermi |
| [`PROCEDURA-FINE-GIORNATA.md`](PROCEDURA-FINE-GIORNATA.md) | Tutto quello che si aggiorna a fine giornata e chi lo aggiorna | A ogni chiusura di giornata |
| [`BILANCI-STAGIONE.md`](BILANCI-STAGIONE.md) | Regole dei Bilanci della stagione (dalla 6.1) | Se tocchi i Bilanci |
| [`RAMIFICAZIONI.md`](RAMIFICAZIONI.md) | Come funziona il grafo dei rami e delle versioni | Se tocchi Ramificazioni |
| [`RAMI-CANCELLATI.md`](RAMI-CANCELLATI.md) | Rami già cancellati e come ricrearli | Se serve un ramo vecchio |
| [`servizio/`](servizio/) | Idee per far diventare O Girrr un servizio per più leghe (non gira niente) | Per il futuro |
| [`proposte/idee-da-fare.md`](proposte/idee-da-fare.md) | Idee non ancora approvate | Quando si sceglie la prossima versione |

## Dove sta il codice

| Cartella | Contenuto |
|---|---|
| `lab/` | Laboratorio: le prove nuove, una pagina `novita-X-Y.html` per versione |
| `anteprima/` | Il sito vero in sola lettura, generato (non modificare a mano `anteprima/pubblicata/`) |
| `ufficiale/src/sito/` | Sorgenti delle pagine del sito vero, devono restare uguali a `gh-pages` |
| `calcoli/` | Script dei calcoli (Moviola, Curva, Borsino…), copiati sul `main` del sito al rilascio |
| `rilascio/` | Strumenti e patch per il rilascio; `rilascio/versioni/aggiungi.py` per le versioni |
| `redazione/` | Giro della Redazione di Girrr Sport dopo ogni giornata |
| `voci-src/` | Radio Girrr: copioni, voci, montaggio |
| `temi/` | Skin speciali e catalogo |
| `prove/` | Prove automatiche, elenco in `prove/ELENCO.md` |
| `sql/` | Funzioni del database in prova (senza il «Vai» di Gianluca non si applicano) |

## Le regole che non si discutono

- **Mai** `git push --force`, mai riscrivere la storia di un ramo già su GitHub, mai cancellare i rami degli altri.
- **Il «Vai» di Gianluca** serve per tutto ciò che va online, per ogni modifica al database Supabase e per cancellare file, rami o dati.
- Ramo con il nome dell'autore davanti (`claude/…`, `chatgpt/…`), commit e titolo della PR che cominciano con `Nome:`.
- Nessuna chiave, token o password nel codice.
- Si risponde in italiano e a fine lavoro si dice cosa è stato cambiato, cosa è stato provato e cosa no (per esempio Safari).

## Dove si controlla cosa è online

- Versione corrente: [`registro-stato.json`](registro-stato.json).
- Tutte le versioni, con messaggio e changelog: pagina Versioni del sito, e [release su GitHub](https://github.com/giandjcosta/o-fant-a-girrr/releases).
- Cosa è cambiato giorno per giorno: [Registro](https://giandjcosta.github.io/o-girrr-registro/).
