#!/usr/bin/env python3
"""6.9.3 · Ritocchi del 1° dicembre 2026 alle pagine (Claude; Gianluca: «perché il nome di una delle due squadre è più piccolo?»).

Campo › I numeri del confronto: i due nomi sopra il confronto erano scritti come sono in Leghe («Oranje VC» e «AFA SELECCION»),
quindi uno sembrava più piccolo, e tutti e due erano a 10-11 px. Ora tutti e due in maiuscolo, 13 px, come nei risultati.
(Le correzioni della skin Inverno della 6.9.3 stanno in temi/inverno/, rigenerate con temi/inverno/compatta.py.)
Su una copia di gh-pages, su lab/integrata-62 o su ufficiale/src/sito. Rieseguibile: la seconda volta «File cambiati: 0».
Uso: python3 rilascio/r693/applica.py CARTELLA
"""
import pathlib, sys

A = '.duel-head b{overflow-wrap:anywhere}'
B = '.duel-head b{overflow-wrap:anywhere;text-transform:uppercase;font-size:13px;letter-spacing:.02em}'


def main(argv):
    if len(argv) != 1:
        raise SystemExit(__doc__)
    s = pathlib.Path(argv[0]).resolve(); c = 0
    for rel in ('girrr/campo.html', 'stadio/girrr/campo.html'):
        p = s / rel; t = p.read_text(encoding='utf-8')
        if B in t:
            continue
        if t.count(A) != 1:
            raise SystemExit(rel + ': regola del confronto non trovata una volta sola')
        p.write_text(t.replace(A, B), encoding='utf-8'); c += 1
    print('File cambiati:', c)


if __name__ == '__main__':
    main(sys.argv[1:])
