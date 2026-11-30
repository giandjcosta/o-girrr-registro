#!/usr/bin/env python3
"""6.8.1 · CSS della skin Inverno compatto (Claude, 30 novembre 2026; revisione della PR #149 del registro, STANDARD.md § 3).

Sul sito temi/inverno/inverno.css passa da 128 KB a un file da 357 byte che carica inverno-a.css (43 KB) e inverno-b.css (43 KB),
generati da temi/inverno/compatta.py: stessi stili calcolati del foglio di prima (198 combinazioni provate), senza le regole delle parti
spente ereditate da Notte Tropicale. Il caricatore non cambia.
Uso: python3 rilascio/r681/applica.py COPIA_GH_PAGES   (rieseguibile: la seconda volta «File cambiati: 0»)
"""
import pathlib, shutil, sys

R = pathlib.Path(__file__).resolve().parents[2]


def main(argv):
    if len(argv) != 1:
        raise SystemExit(__doc__)
    s = pathlib.Path(argv[0]).resolve() / 'temi/inverno'
    if not (s / 'inverno.js').is_file():
        raise SystemExit('Prima la 6.8 (rilascio/r68/applica.py): manca temi/inverno/ sul sito')
    c = 0
    for f in ('inverno-a.css', 'inverno-b.css', 'inverno.css'):   # prima i due pezzi, poi il file che li carica
        src, dst = R / 'temi/inverno' / f, s / f
        if not dst.exists() or dst.read_bytes() != src.read_bytes():
            shutil.copyfile(src, dst); c += 1
    print('File cambiati:', c)


if __name__ == '__main__':
    main(sys.argv[1:])
