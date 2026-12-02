# prove/v70 · Prove della 7.0

Creata da Claude il 1° dicembre 2026 per i controlli della 7.0 (piano in `LAVORI-IN-CORSO.md`, 1° dicembre). Si archivia con la versione dopo la 7.0, come da `REGOLE-LAVORO.md` § 12.

| File | Cosa fa | Chi |
|---|---|---|
| `guardiano.py` | Guardiano delle sorgenti: `ufficiale/src/sito/` e `temi/` uguali a `gh-pages`, CSS compatti uguali a quelli che rigenera `compatta.py`. Workflow `guardiano-sorgenti.yml` | Claude |
| `foto/` | Prova delle foto (prima/dopo), in preparazione | Codex |

Lancio a mano: `python3 prove/v70/guardiano.py --sito CARTELLA_CON_GH_PAGES`. Se è rosso: dal sito al registro `ufficiale/allinea.py`, dal registro al sito lo script del rilascio; per i CSS compatti si rilancia `temi/<skin>/compatta.py`. Mai a mano.
