#!/usr/bin/env python3
"""6.9 · Prova dei pesi (STANDARD.md § 3) sui file nuovi o cambiati di un ramo.

Controlla solo i file passati (nella PR: quelli cambiati rispetto al ramo di arrivo), così i file vecchi già online
non bloccano nessuno; con --tutto li elenca tutti come avviso, per la lista «da alleggerire».
Limiti: .js e .css 60 KB; foto WebP/JPEG 400 KB e lato lungo 2560 px; PNG e immagini con trasparenza 120 KB;
icone .svg 4 KB (altri SVG, come sfondi e loghi delle skin, 120 KB); skin intera (temi/<id>/) 2 MB; video 4 MB. Esclusi i file scritti dai workflow (riepiloghi/, dati,
data.json e simili), il Lab generato e le copie del sito, che si controllano dalla loro fonte.
Chi supera un limite di proposito lo scrive nella PR con il motivo (STANDARD.md § 3).
Uso: python3 prove/v69/prova_pesi.py FILE ...      python3 prove/v69/prova_pesi.py --tutto CARTELLA
Claude, 30 novembre 2026.
"""
import pathlib, re, sys

KB = 1024
SALTA = re.compile(r'(^|/)(riepiloghi|dati|fixture|voci|video-giornata|anteprima/pubblicata|lab/integrata-\d+|ufficiale/src|archivio|prove/.*/foto|node_modules|sorgente)/'
                   r'|(^|/)(data|formazioni|toto-quote|versioni|registro-stato)\.json$|\.(log|md|txt|pdf|mp3|wav|ogg)$')


def limite(p):
    s = p.suffix.lower()
    if s in ('.js', '.css'):
        return 60 * KB, None
    if s in ('.webp', '.jpg', '.jpeg'):
        return 400 * KB, 2560
    if s == '.png':
        return 120 * KB, 2560
    if s == '.svg':
        return (4 * KB if re.search(r'icon|simbolo', p.as_posix()) else 120 * KB), None
    if s in ('.mp4', '.webm'):
        return 4096 * KB, None
    return None, None


def lato(p):
    try:
        from PIL import Image
        with Image.open(p) as im:
            return max(im.size)
    except Exception:
        return None


def controlla(files, avviso=False):
    problemi, skin = [], {}
    for f in files:
        p = pathlib.Path(f)
        rel = p.as_posix()
        if not p.is_file() or SALTA.search(rel):
            continue
        m = re.match(r'(.*?temi/[^/]+)/', rel)
        if m:
            skin[m.group(1)] = True
        mx, mxl = limite(p)
        if not mx:
            continue
        peso = p.stat().st_size
        if peso > mx:
            problemi.append('%s pesa %d KB (massimo %d KB)' % (rel, peso // KB, mx // KB))
        if mxl:
            l = lato(p)
            if l and l > mxl:
                problemi.append('%s ha il lato lungo di %d px (massimo %d px)' % (rel, l, mxl))
    for d in skin:
        tot = sum(x.stat().st_size for x in pathlib.Path(d).rglob('*') if x.is_file() and not x.match('*.md') and 'sorgente' not in x.parts)
        if tot > 2048 * KB:
            problemi.append('%s pesa in tutto %d KB (massimo 2048 KB per una skin)' % (d, tot // KB))
    return problemi


def main(argv):
    if not argv:
        raise SystemExit(__doc__)
    if argv[0] == '--tutto':
        files = [str(x) for x in pathlib.Path(argv[1]).rglob('*') if x.is_file()]
        pr = controlla(files)
        print('File sopra i limiti (avviso, da alleggerire un po\' per volta): %d' % len(pr))
        for x in sorted(pr):
            print(' - ' + x)
        return 0
    pr = controlla(argv)
    print('File controllati: %d' % len(argv))
    for x in pr:
        print('::error::' + x)
    if pr:
        print('Sopra i limiti di STANDARD.md § 3: %d. Se è voluto, scrivilo nella PR con il motivo.' % len(pr))
        return 1
    print('Pesi nello standard.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
