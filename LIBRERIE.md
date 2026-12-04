# Librerie esterne

Regole in `REGOLE-LAVORO.md`, sezione 8 (Gianluca, 28 novembre 2026): solo se servono davvero, versione fissata, licenza libera, copia nel sito in `assets/lib/nome-versione/` con la licenza, caricata solo dove serve, e la pagina resta usabile se non si carica.

Una riga per libreria: nome · versione · licenza · dove si usa · perché · chi l'ha aggiunta e quando.

| Libreria | Versione | Licenza | Dove | Perché | Aggiunta |
|---|---|---|---|---|---|
| Playwright | 1.62.0 | Apache-2.0 | Prove foto in CI (`.github/workflows/foto-qa.yml`), solo Chromium | Acquisisce e confronta le schermate senza dipendenze runtime nel sito | Codex, 2 dicembre 2026 |
| Lettore Spotify (iFrame API, servizio esterno) | v1 di Spotify, non si copia | Termini di Spotify | Solo `lab/riavvolto/` (Girrr Riavvolto) | Fa suonare i brani dai link Spotify senza file mp3; caricato solo al primo brano, se non si carica le storie vanno avanti in silenzio | Claude, 4 dicembre 2026 |

## Già in uso prima della regola (da tenere d'occhio)
- **Playwright e Chromium**: solo per le prove e per i PDF del Giornale (`scripts/pdf_giornale.py`), non nelle pagine.
- **Caratteri Google Fonts** (Inter, Lobster e altri): presi dal sito di Google nelle pagine; Lobster copiato in `scripts/font/` per il Giornale.
- **Workflow della Radio**: `edge-tts`, `numpy`, `scipy`, `google-genai<3`, `google-auth`, `requests` (`radio-giornata.yml` del sito), da fissare con le versioni esatte alla prima occasione.
