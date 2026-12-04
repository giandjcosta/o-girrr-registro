#!/usr/bin/env python3
"""Girrr Riavvolto: scrive brani/anteprime.json con l'anteprima di Spotify (20-30 s) di ogni brano di BRANI.
Claude, 4 dicembre 2026 (Gianluca manda i brani come link Spotify). Da rilanciare quando cambia BRANI in index.html:
    python3 lab/riavvolto/brani/anteprime.py
"""
import json, pathlib, re, sys, urllib.request

QUI = pathlib.Path(__file__).resolve().parent
pagina = (QUI.parent / 'index.html').read_text(encoding='utf-8')
codici = sorted(set(re.findall(r"sp: '([A-Za-z0-9]{22})'", pagina)))
uscita, mancano = {}, []
for c in codici:
    try:
        req = urllib.request.Request('https://open.spotify.com/embed/track/' + c, headers={'User-Agent': 'Mozilla/5.0'})
        html = urllib.request.urlopen(req, timeout=20).read().decode('utf-8', 'replace')
        m = re.search(r'"audioPreview":\{"url":"(https://p\.scdn\.co/mp3-preview/[0-9a-f]+)', html)
    except Exception as e:  # rete o pagina cambiata: il brano resta in silenzio, lo si dice sotto
        m = None
    if m:
        uscita[c] = m.group(1)
    else:
        mancano.append(c)
(QUI / 'anteprime.json').write_text(json.dumps(uscita, indent=1, sort_keys=True) + '\n', encoding='utf-8')
print(f'Anteprime trovate: {len(uscita)} su {len(codici)}')
if mancano:
    print('Senza anteprima (restano in silenzio):', ', '.join(mancano))
    sys.exit(1)
