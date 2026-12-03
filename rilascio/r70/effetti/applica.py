#!/usr/bin/env python3
"""7.0 · Effetti tra le pagine e la «i» (Claude, 3 dicembre 2026).

Mette <script src="…assets/girrr-70.js?v=70"></script> subito dopo temi/evento-loader.js in ogni pagina
della Lega (girrr/*.html) e dello Stadio (stadio/girrr/*.html). Rieseguibile: le pagine che l'hanno già non cambiano.

Uso:  python3 rilascio/r70/effetti/applica.py lab/integrata-62      (Lab)
      python3 rilascio/r70/effetti/applica.py CHECKOUT_GH_PAGES     (sito, al rilascio)
"""
import re, sys
from pathlib import Path

def applica(radice: Path) -> int:
    n = 0
    for pagina in sorted(list(radice.glob('girrr/*.html')) + list(radice.glob('stadio/girrr/*.html'))):
        t = pagina.read_text(encoding='utf-8')
        if 'assets/girrr-70.js' in t:
            continue
        m = re.search(r'<script src="((?:\.\./)+)temi/evento-loader\.js[^"]*"[^>]*></script>', t)
        if not m:
            print('Senza evento-loader, non toccata:', pagina.relative_to(radice))
            continue
        tag = '<script src="%sassets/girrr-70.js?v=70"></script>' % m.group(1)
        pagina.write_text(t[:m.end()] + tag + t[m.end():], encoding='utf-8')
        n += 1
    return n

if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    print('Pagine aggiornate:', applica(Path(sys.argv[1])))
