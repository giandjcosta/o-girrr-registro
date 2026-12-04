#!/usr/bin/env python3
"""7.0 · Effetti tra le pagine e la «i» (Claude, 3 dicembre 2026).

1. Aggiunge in fondo ad assets/base.css lo stile del passaggio tra le pagine (transizioni.css, accanto a questo script).
2. Mette <script src="…assets/girrr-70.js?v=70"></script> subito dopo temi/evento-loader.js in ogni pagina
   della Lega (girrr/*.html), dello Stadio (stadio/girrr/*.html) e nello Spogliatoio (index.html nella radice).
Rieseguibile: base.css e le pagine che li hanno già non cambiano. assets/girrr-70.js e girrr/v70/ si copiano a parte.

Uso:  python3 rilascio/r70/effetti/applica.py lab/integrata-62      (Lab)
      python3 rilascio/r70/effetti/applica.py CHECKOUT_GH_PAGES     (sito, al rilascio)
"""
import re, sys
from pathlib import Path

QUI = Path(__file__).resolve().parent
SEGNO = '7.0 · Effetti tra le pagine.'

def stile(radice: Path) -> bool:
    base = radice / 'assets/base.css'
    t = base.read_text(encoding='utf-8')
    if SEGNO in t:
        return False
    base.write_text(t.rstrip('\n') + '\n\n' + (QUI / 'transizioni.css').read_text(encoding='utf-8'), encoding='utf-8')
    return True

def applica(radice: Path) -> int:
    n = 0
    for pagina in [radice / 'index.html'] + sorted(list(radice.glob('girrr/*.html')) + list(radice.glob('stadio/girrr/*.html'))):
        if not pagina.exists():
            continue
        t = pagina.read_text(encoding='utf-8')
        if 'assets/girrr-70.js' in t:
            continue
        m = re.search(r'<script src="((?:\.\./)*)temi/evento-loader\.js[^"]*"[^>]*></script>', t)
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
    r = Path(sys.argv[1])
    print('Stile in assets/base.css:', 'aggiunto' if stile(r) else 'già presente')
    print('Pagine aggiornate:', applica(r))
