#!/usr/bin/env python3
"""Allinea le sorgenti ufficiali (ufficiale/src/sito/) a gh-pages del sito (6.9, Claude, 30 novembre 2026).

ufficiale/src/sito/ tiene una scelta dei file del sito (pagine, script e stili, non i dati dei workflow) e deve restare
uguale a gh-pages, altrimenti il rilascio dopo cancella una modifica fatta solo sul sito (AGENTS.md del sito).
Ogni file della scelta che su gh-pages è diverso viene ricopiato da lì. I file nuovi entrano nella scelta con lo
script del rilascio che li crea; i file spariti dal sito vengono solo elencati (cancellare serve il «Vai» di Gianluca).
Lo lancia il workflow sincronizza-registro.yml dopo ogni versione nuova; rieseguibile (secondo giro: «Aggiornati: 0»).
Uso: python3 ufficiale/allinea.py --sito CHECKOUT_DI_GH_PAGES
"""
import argparse, pathlib, shutil

U = pathlib.Path(__file__).resolve().parent / 'src/sito'
SOLO_QUI = {'girrr/curva-infinite.patch', 'girrr/curva-scroll-README.md', 'spogliatoio-index.html'}  # note e copie del registro


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--sito', required=True)
    s = pathlib.Path(ap.parse_args().sito).resolve()
    if not (s / 'girrr/index.html').is_file():
        raise SystemExit('Non è una copia di gh-pages (manca girrr/index.html): ' + str(s))
    agg, spariti = [], []
    for p in sorted(U.rglob('*')):
        if not p.is_file():
            continue
        rel = p.relative_to(U).as_posix()
        g = s / rel
        if not g.is_file():
            if rel not in SOLO_QUI:
                spariti.append(rel)
            continue
        if g.read_bytes() != p.read_bytes():
            shutil.copyfile(g, p); agg.append(rel)
    print('Aggiornati:', len(agg))
    for r in agg:
        print(' -', r)
    if spariti:
        print('Non più sul sito (restano qui finché Gianluca non dà il «Vai» per toglierli):', ', '.join(spariti))


if __name__ == '__main__':
    main()
