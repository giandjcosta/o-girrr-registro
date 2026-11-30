#!/usr/bin/env python3
"""6.8 · Skin «Inverno» e regole fisse su schede e tendine (Claude, 30 novembre 2026, «Vai» di Gianluca del 30 novembre).

Su una copia di gh-pages del sito:
1. temi/evento-loader.js (skin Inverno dal 1° dicembre al 6 gennaio con tre edizioni per data; regole sempre attive: file di
   schede solo in orizzontale e una sola velocità per le tendine) e temi/inverno/ (CSS, script, immagini WebP, scene SVG, crediti);
   nelle pagine il caricatore passa da ?v=65 a ?v=68.
2. Tutte le tendine alla velocità unica --girrr-tendina (25 transizioni in 22 file, Lega e Stadio) e le tendine di girrr/v55/ui.js.
3. Home di Lega e Stadio: la scheda «Statistiche» solo per Oranje VC con il codice giusto.
4. scripts/pdf_giornale.py: temi inverno, natale, capodanno (n. 10-11 Winter, 12 Christmas, 13 New Year).
5. ?v=68 ai file .js e .css cambiati.
Uso: python3 rilascio/r68/applica.py COPIA_GH_PAGES   (rieseguibile: la seconda volta «File cambiati: 0»)
"""
import pathlib, re, shutil, sys

R = pathlib.Path(__file__).resolve().parents[2]
V = '68'
TEMA = "var(--girrr-tendina,.48s) var(--girrr-curva,cubic-bezier(.22,.61,.36,1))"
PAT = re.compile(r"(grid-template-rows|height) (?:\.4|\.55|\.6)s (?:cubic-bezier\([^)]*\)|ease)")
FILE_TENDINE = ['girrr/totogirrr.html', 'girrr/statistiche.html', 'girrr/app.html', 'girrr/rivalita.html', 'girrr/curva.html', 'girrr/derby.html', 'girrr/albo.html',
                'versioni.js', 'notifiche-lette.js', 'girrr/derby.js', 'girrr/transizioni.js', 'girrr/novita.js']
ATTESE = {'girrr/totogirrr.html': 2, 'versioni.js': 2}   # tendine per file (le altre: 1)
FILE_TENDINE += ['stadio/' + f for f in FILE_TENDINE if f.startswith('girrr/')]
DURATA = "(parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--girrr-tendina-ms'))||480)"
UI_JS = [("h0=d.offsetHeight,opz={duration:300,easing:'cubic-bezier(.22,.61,.36,1)'};",
          "h0=d.offsetHeight,opz={duration:" + DURATA + ",easing:'cubic-bezier(.22,.61,.36,1)'};   /* 6.8 (Gianluca, 29/11): tutte le tendine alla stessa velocità, --girrr-tendina-ms (evento-loader.js) */"),
         ("c.animate({opacity:[0,1]},{duration:320,easing:'ease-out'})", "c.animate({opacity:[0,1]},{duration:opz.duration,easing:'ease-out'})")]
UI_CSS = [("transition:transform .3s cubic-bezier(.22,.61,.36,1)!important}", "transition:transform var(--girrr-tendina,.48s) var(--girrr-curva,cubic-bezier(.22,.61,.36,1))!important}")]
HOME_A = '<a class="mn" id="mst" href="statistiche.html">'
HOME_B = '  loginDaLink(d);'
HOME_JS = (HOME_B + "\n  /* 6.8 (Gianluca, 30/11): Statistiche solo per Oranje VC con il codice giusto (come nello Spogliatoio); per tutti gli altri e per l'ospite non compare */\n"
           "  (function(){var o={};try{o=JSON.parse(localStorage.getItem('fg')||'{}')||{}}catch(e){}var m=document.getElementById('mst');if(!m)return;\n"
           "   var ok=o.team==='Oranje VC'&&!!o.code&&!!(d&&d.lock&&hshF('Oranje VC|'+String(o.code).toUpperCase())===d.lock['Oranje VC']);m.hidden=!ok;var sez=m.closest('section');if(sez)sez.hidden=!ok})();")
CAMBIATI_JS = ['versioni.js', 'notifiche-lette.js', 'derby.js', 'transizioni.js', 'novita.js', 'v55/ui.js', 'v55/ui.css']


def scrivi(p, t, cambiati):
    if p.read_text(encoding='utf-8') != t:
        p.write_text(t, encoding='utf-8'); cambiati.add(str(p))


def copia(src, dst, cambiati):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.exists() or dst.read_bytes() != src.read_bytes():
        shutil.copyfile(src, dst); cambiati.add(str(dst))


def main(argv):
    if len(argv) != 1:
        raise SystemExit(__doc__)
    s = pathlib.Path(argv[0]).resolve(); c = set()
    if not (s / 'temi/evento-loader.js').is_file():
        raise SystemExit('Non è una copia di gh-pages con le skin (manca temi/evento-loader.js)')
    # 1. skin e caricatore
    copia(R / 'temi/evento-loader.js', s / 'temi/evento-loader.js', c)
    inv = R / 'temi/inverno'
    for f in sorted(x.name for x in inv.glob('inverno*.css')) + ['inverno.js', 'CREDITI.md'] + sorted(x.name for x in inv.glob('inverno-*.svg')):   # 6.8.1: CSS compatto in tre file
        copia(inv / f, s / 'temi/inverno' / f, c)
    for f in sorted((inv / 'foto').glob('*.webp')):
        copia(f, s / 'temi/inverno/foto' / f.name, c)
    for p in sorted(s.rglob('*.html')):
        if p.relative_to(s).parts[0] in ('temi', 'prova', 'riepiloghi'):
            continue
        t = p.read_text(encoding='utf-8')
        if 'temi/evento-loader.js' in t and 'temi/evento-loader.js?v=' + V not in t:
            if t.count('temi/evento-loader.js?v=65') != 1:
                raise SystemExit(str(p.relative_to(s)) + ': caricatore ?v=65 non trovato una volta sola')
            t = t.replace('temi/evento-loader.js?v=65', 'temi/evento-loader.js?v=' + V)
        scrivi(p, t, c)
    # 2. tendine
    for rel in FILE_TENDINE:
        p = s / rel; t = p.read_text(encoding='utf-8')
        attese = ATTESE.get(rel.replace('stadio/', ''), 1)
        if t.count('--girrr-tendina') < attese:   # non ancora fatto: le tendine da cambiare devono essere tutte quelle attese
            trovate = len(PAT.findall(t))
            if trovate != attese:
                raise SystemExit(rel + ': %d tendine trovate, attese %d' % (trovate, attese))
            t = PAT.sub(lambda m: m.group(1) + ' ' + TEMA, t)
        scrivi(p, t, c)
    for rel, sost in (('girrr/v55/ui.js', UI_JS), ('girrr/v55/ui.css', UI_CSS)):
        p = s / rel; t = p.read_text(encoding='utf-8')
        for a, b in sost:
            if b in t:
                continue
            if t.count(a) != 1:
                raise SystemExit(rel + ': testo da sostituire non trovato una volta sola: ' + a[:60])
            t = t.replace(a, b)
        scrivi(p, t, c)
    # 3. Statistiche nella Home
    for rel in ('girrr/index.html', 'stadio/girrr/index.html'):
        p = s / rel; t = p.read_text(encoding='utf-8')
        if '6.8 (Gianluca, 30/11): Statistiche' not in t:
            if t.count(HOME_A) != 1 or t.count(HOME_B) != 1:
                raise SystemExit(rel + ': scheda Statistiche o verifica del codice non trovate una volta sola')
            t = t.replace(HOME_A, HOME_A[:-1] + ' hidden>').replace(HOME_B, HOME_JS)
        scrivi(p, t, c)
    # 4. Giornale
    copia(R / 'temi/inverno/media/pdf_giornale.py', s / 'scripts/pdf_giornale.py', c)
    # 5. versione nell'indirizzo dei file cambiati
    for p in sorted(s.rglob('*.html')):
        if p.relative_to(s).parts[0] in ('temi', 'prova', 'riepiloghi'):
            continue
        t = p.read_text(encoding='utf-8'); u = t
        for nome in CAMBIATI_JS:
            u = re.sub(r'((?:^|[/"\'])' + re.escape(nome) + r')(\?v=[\w.]+)?(?=["\'])', lambda m: m.group(1) + '?v=' + V, u)
        scrivi(p, u, c)
    print('File cambiati:', len(c))


if __name__ == '__main__':
    main(sys.argv[1:])
