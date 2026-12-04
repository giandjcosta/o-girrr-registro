#!/usr/bin/env python3
"""Lega e Stadio con un solo codice (7.0, passo 3; Claude, 3 dicembre 2026; piano approvato da Gianluca il 1° dicembre).

Una pagina unificata ha UNA sola sorgente: la pagina della Lega (girrr/NOME.html). La pagina dello Stadio
(stadio/girrr/NOME.html) non si scrive più a mano: la produce questo script con regole fisse, uguali per tutte le pagine.
  1. Percorsi · da stadio/girrr/ si sta una cartella più in basso:
     - «../X» (file della radice del sito: assets/, temi/, lab62.js…) diventa «../../X»;
     - un file che esiste solo nella cartella della Lega (girrr/v55/, girrr/v60/, girrr/dati/…) diventa «../../girrr/X»;
     - un file che c'è in tutte e due le cartelle (ospite.js, novita.js…) resta com'è: lo Stadio usa la sua copia.
     Si toccano solo gli attributi src="…" e href="…".
  2. Grafica · nel <body> data-skin, data-v53-skin e data-v53-skinname "lega" diventano "stadio". Lo stile dello Stadio
     sta nella pagina stessa (regole body[data-skin=stadio]) oppure, quando servirà, in assets/stadio.css: mai in una copia.
  3. Fondo della prima apertura · html{background-color:#1d2a52} (Lega) diventa #141d3d (Stadio): sta nel <head>, prima che la
     pagina sappia che grafica ha. Gli stessi due colori in tutte le pagine che lo hanno (misura del 3 dicembre).
  4. Subito dopo <!doctype html>, nella copia dello Stadio, una riga dice che è generata e da dove.
  5. Blocchi solo dello Stadio · nella Lega un segnaposto di una riga, <!--stadio:NOME-->, nel punto dove lo Stadio ha il
     blocco; il generatore lo sostituisce con rilascio/r70/lega-stadio/stadio-NOME.css (uno per tutte le pagine).
     Oggi: skin-nuova (stile delle schede nuove dello Stadio, uguale in 10 pagine).
  6. Differenze vere · se una pagina dello Stadio deve dire o fare altro, lo fa con body[data-skin=stadio] nello stile o con
     document.body.dataset.skin nel codice, dentro l'unica sorgente.

Le pagine unificate sono in UNIFICATE. Per ognuna:
  python3 rilascio/r70/lega-stadio/genera.py CARTELLA            scrive stadio/girrr/NOME.html (rieseguibile)
  python3 rilascio/r70/lega-stadio/genera.py CARTELLA --controlla  non scrive: esce con 1 se una copia dello Stadio non è
                                                                  quella generata (qualcuno l'ha cambiata a mano)
  python3 rilascio/r70/lega-stadio/genera.py CARTELLA --misura     per TUTTE le pagine doppie, quante righe restano diverse
                                                                  dopo le regole (serve a scegliere l'ordine)
CARTELLA è una copia del sito: lab/integrata-62, ufficiale/src/sito oppure una copia di gh-pages.
Tornare indietro: si toglie la pagina da UNIFICATE; la copia dello Stadio resta un file normale e si può cambiare a mano.
"""
import difflib, pathlib, re, sys

# Pagine con una sola sorgente (la Lega). Si aggiungono una alla volta, dopo la prova delle foto e il sì di Gianluca.
UNIFICATE = ['campo.html', 'notifiche.html', 'versioni.html', 'derby.html', 'albo.html']

ATTR = re.compile(r'\b(src|href)="([^"]*)"')
BODY = re.compile(r'<body\b[^>]*>')
SKIN = re.compile(r'\b(data-skin|data-v53-skin|data-v53-skinname)="lega"')
AVVISO = '<!-- Pagina generata da girrr/{nome} con rilascio/r70/lega-stadio/genera.py (7.0): non cambiarla a mano. -->\n'
QUI = pathlib.Path(__file__).resolve().parent
SEGNAPOSTO = re.compile(r'<!--stadio:([a-z0-9-]+)-->')
FONDO = ('html{background-color:#1d2a52}', 'html{background-color:#141d3d}')


def percorso(valore, lega, stadio):
    if re.match(r'^[a-z][a-z0-9+.-]*:|^[#/]|^\.\./\.\./', valore, re.I) or not valore:
        return valore
    if valore.startswith('../'):
        return '../' + valore
    file = valore.split('?')[0].split('#')[0]
    if (lega / file).exists() and not (stadio / file).exists():
        return '../../girrr/' + valore
    return valore


def genera(testo, lega, stadio, obbligo=True, nome=''):
    testo = ATTR.sub(lambda m: f'{m.group(1)}="{percorso(m.group(2), lega, stadio)}"', testo)
    m = BODY.search(testo)
    if not m:
        raise SystemExit('Manca <body> (pagina cambiata?)')
    corpo, n = SKIN.subn(lambda x: f'{x.group(1)}="stadio"', m.group(0))
    # Derby e Albo hanno un <body> senza grafica (la sceglie lo script comune): va bene; sbagliato è un'altra grafica scritta lì.
    if obbligo and n == 0 and re.search(r'data-(v53-)?skin', m.group(0)):
        raise SystemExit('Il <body> ha una grafica che non è «lega»')
    testo = testo[:m.start()] + corpo + testo[m.end():]
    testo = testo.replace(FONDO[0], FONDO[1], 1)
    testo = SEGNAPOSTO.sub(lambda x: (QUI / f'stadio-{x.group(1)}.css').read_text(encoding='utf-8').rstrip('\n'), testo)
    if obbligo:
        riga, _, resto = testo.partition('\n')
        if not riga.lower().startswith('<!doctype'):
            raise SystemExit('La pagina non comincia con <!doctype html>')
        testo = riga + '\n' + AVVISO.format(nome=nome) + resto
    return testo


def leggi(p):
    return p.read_text(encoding='utf-8').replace('\r\n', '\n')


def main(argv):
    if not argv or argv[0].startswith('-'):
        raise SystemExit(__doc__)
    base = pathlib.Path(argv[0]).resolve()
    lega, stadio = base / 'girrr', base / 'stadio/girrr'
    modo = argv[1] if len(argv) > 1 else ''
    if modo == '--misura':
        for p in sorted(stadio.glob('*.html')):
            q = lega / p.name
            if not q.exists():
                continue
            a = leggi(p).splitlines()
            try:
                b = genera(leggi(q), lega, stadio, obbligo=False).splitlines()
            except SystemExit as e:
                print(f'{p.name:18} non generabile: {e}')
                continue
            sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
            n = sum(max(i2 - i1, j2 - j1) for t, i1, i2, j1, j2 in sm.get_opcodes() if t != 'equal')
            print(f'{p.name:18} righe ancora diverse dopo le regole: {n}')
        return
    cambiati, diversi = 0, []
    for nome in UNIFICATE:
        nuovo = genera(leggi(lega / nome), lega, stadio, nome=nome)
        dest = stadio / nome
        attuale = leggi(dest) if dest.exists() else None
        if attuale == nuovo:
            continue
        if modo == '--controlla':
            diversi.append(nome)
        else:
            dest.write_text(nuovo, encoding='utf-8', newline='\n')
            cambiati += 1
    if modo == '--controlla':
        for n in diversi:
            print(f'ERRORE · stadio/girrr/{n} non è quella generata da girrr/{n}: si cambia la Lega e si rilancia genera.py')
        print('Pagine unificate controllate:', len(UNIFICATE), '· Diverse:', len(diversi))
        sys.exit(1 if diversi else 0)
    print('File cambiati:', cambiati)


if __name__ == '__main__':
    main(sys.argv[1:])
