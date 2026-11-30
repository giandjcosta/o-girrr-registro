# 6.9 · Lo standard in tutto il sito (Claude, 30 novembre 2026)

Gianluca, 30 novembre: «Facciamo tutto ora, prepariamo la 6.9 per tutto. La 7.0 quando avremo una modifica visibile».
Tipo: **medio** (6.9, deciso da Gianluca il 30/11): cambia il comportamento di tutte le pagine (tempi dei movimenti) senza novità visibili;
il numero lo calcola `aggiungi.py` (6.8.1 → 6.9). Si pubblica solo con il «Vai» di Gianluca dopo la prova nel Lab
(`lab/novita-6-9.html`).

## Cosa contiene
| Parte | Dove | Come arriva |
|---|---|---|
| Movimento unico (0,15 / 0,32 / 0,48 / 0,6 s) in 56 file di Lega e Stadio, `girrrMs()` per le animazioni in JavaScript | `gh-pages` | `applica.py` |
| `assets/base.css` caricato da ogni pagina (colori, caratteri, spazi, angoli, movimento, componenti) | `gh-pages` | `applica.py` |
| Tabelloni e copertine in PNG a 256 colori dove nascono (`scripts/png_leggero.py`, `tabellone.py`, `archivio_giornale.py`) | `gh-pages` | `applica.py` |
| Ritocchi del 30/11: nomi dei Risultati → «Le squadre», data dei risultati in «Le squadre», «Guest Mode» fisso e in tutte le pagine | `gh-pages` | `ritocchi.py` |
| Release su GitHub automatiche (`release-automatiche.yml`) | `main` del sito | copia di `main/` |
| Controlli dello standard nelle PR (`standard-qa.yml`, `prove/v69/`) | registro | già nel ramo |
| Sorgenti ufficiali allineate da sole (`ufficiale/allinea.py` in `sincronizza-registro.yml`) | registro | già nel ramo |

Escluse di proposito: la Curva (`curva.html`, `curva-os.*`, app a sé, STANDARD.md § 2), le skin (`temi/`) e le pagine di prova.

## Scaletta (dopo il «Vai»)
1. Copia fresca di `gh-pages` del sito: `git pull --rebase`.
2. `python3 rilascio/r69/applica.py COPIA` → «File cambiati: 59» circa; seconda volta → «File cambiati: 0».
   Poi `python3 rilascio/r69/ritocchi.py COPIA` (stesso controllo, 30 file): nomi dei Risultati verso «Le squadre», data in fondo a «Le squadre», «Guest Mode» solo nella Home, per 3 secondi, «Notte Tropicale» tra le grafiche dello Spogliatoio.
   Nel `README.md` di `gh-pages` e di `main`: «Apri il sito» con `https://giandjcosta.github.io/o-fant-a-girrr/girrr/?ospite=1`, così chi arriva dal repository entra da ospite (deciso da Gianluca il 30/11).
3. Passaggio unico sulle immagini già pubblicate (file dei workflow; approvato da Gianluca il 30/11):
   `cd COPIA && python3 -I scripts/png_leggero.py riepiloghi/tabellone-*.png riepiloghi/copertine/*.png` (circa 9 MB in meno).
4. `python3 rilascio/versioni/aggiungi.py --tipo medio …` con il testo di `ANNUNCIO-BOZZA.md`, poi `versioni.json` nella radice di `gh-pages`.
5. Prove: `node prove/v69/prova_standard.js COPIA` e `prove/prova_schermi_56.js`; commit «Claude: 6.9 …», PR su `gh-pages`, revisione di un altro assistente, unione con «merge commit».
6. Controllo del sito vero: pagine aperte, console senza errori nuovi, una tendina e un cambio di scheda.
7. `main` del sito: copiare `rilascio/r69/main/.github/workflows/release-automatiche.yml` e lanciarlo a mano una volta
   (crea la release v6.9; con «versione 6.8» crea anche quella mancante della 6.8).
8. Registro: `ufficiale/allinea.py --sito COPIA` e copia dei file nuovi in `ufficiale/src/sito/` (`assets/base.css`);
   STATO.md con gli hash; unione del ramo in `main`.

## Come tornare indietro
- Sito: «Revert» della PR di `gh-pages` (oppure `git revert -m 1 HASH_DEL_MERGE`). Le immagini del punto 3 tornano com'erano con lo stesso revert.
- `main` del sito: `git revert` del commit del workflow; le release già create restano (si tolgono a mano da GitHub, con il «Vai»).
