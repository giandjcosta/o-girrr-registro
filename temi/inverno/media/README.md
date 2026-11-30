# Skin Inverno · Giornale, Radio e Curva (Claude, 30 novembre 2026, piano approvato da Gianluca)

Regola delle skin nei media (`AGENTS.md` › Skin speciali). Il calendario della Serie A si ferma dal 21 dicembre al 1° gennaio:

| Lega | Serie A | Date | Giornale | Radio |
|---|---|---|---|---|
| 10ª | 14ª | 4–7 dicembre | carta Winter | battuta d'inverno in apertura |
| 11ª | 15ª | 11–14 dicembre | carta Winter | battuta d'inverno in apertura |
| 12ª | 16ª | 18–20 dicembre | carta **Christmas** (ultimo numero prima della pausa) | auguri di Natale in chiusura, si riparte il 2 gennaio |
| 13ª | 17ª | 2–3 gennaio | carta **New Year** | buon anno in apertura |
| 14ª | 18ª | 5–7 gennaio | classico | — |

**Curva** (`calcoli/feste-manuale.json`, letto da `calcoli/post_curva.py`): tre occasioni, un post e due commenti ciascuna, con i personaggi che ci sono già (Nonno Cesare, Gufo Professionista, L'Ingegnere degli Stadi, Ciro Trattativa): 1° dicembre 9:30, 25 dicembre 10:00, 1° gennaio 0:05 (ora italiana).

## Cosa va dove al rilascio (con il «Vai» di Gianluca)
- `pdf_giornale.py` (qui) → `scripts/pdf_giornale.py` su `gh-pages` del sito: temi `inverno`, `natale`, `capodanno` e scelta automatica per numero (`EDIZIONI_INVERNO`). Anteprime in `lab/giornale-inverno/giornale-*.pdf` (testi del n. 8 come prova; fuori dalla skin per non pesare sulla cartella).
- `calcoli/feste-manuale.json` e `calcoli/post_curva.py` del registro → `calcoli/` sul `main` del sito (prima controllare che il `post_curva.py` del sito non sia più nuovo).
- `voci-src/copione.py`: la Radio lo legge dal `main` del registro, vale quando il ramo è unito.

Da verificare al rilascio: che gli account `nonno_cesare`, `gufo_professionista` e `ing_stadi` esistano nel database della Curva (oggi i post automatici usano solo `girrr_sport`, `lega_ofantagirrr`, `giornale_girrr` e `ciro_trattativa`).
