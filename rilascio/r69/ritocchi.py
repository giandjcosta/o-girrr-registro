#!/usr/bin/env python3
"""6.9 · Ritocchi chiesti da Gianluca il 30 novembre 2026 (Claude).

1. Tabellone › Risultati: il nome di ogni squadra porta a «Le squadre» già aperta su quella squadra (squadre.html#Nome).
2. Le squadre: in fondo «Risultati aggiornati alla 8ª giornata · 24 novembre · Rose al 30 novembre» al posto della data
   grezza «Dati aggiornati al 2026-11-24»: i risultati si fermano all'ultima giornata calcolata, rose e voti vanno avanti ogni giorno.
3. Modalità ospite: la scritta «Guest Mode» resta in alto anche scorrendo e c'è in tutte le pagine (anche Campo, Girrr Sport
   e Carriera, Notifiche e Versioni, dove ospite.js prima non c'era); la disposizione dei riquadri da ospite vale solo nella Home.
Su una copia di gh-pages o su lab/integrata-62. Rieseguibile (seconda volta: «File cambiati: 0»); si ferma se un punto non c'è.
Uso: python3 rilascio/r69/ritocchi.py CARTELLA
"""
import pathlib, re, sys

V = '69'
LINK = '<a class="sqlink" href="squadre.html#\'+encodeURIComponent({x})+\'" style="color:inherit;text-decoration:none">\'+esc(cap({x}))+\'</a>'
TAB = [("<span>'+esc(cap(casa))+'</span>", LINK.format(x='casa')),
       ("<span>'+esc(cap(fuori))+'</span>", LINK.format(x='fuori'))]
SQ = [("document.getElementById('foot').textContent='Dati aggiornati al '+(D.cal.date||'');",
       "document.getElementById('foot').textContent=(function(){/* 6.9: risultati all'ultima giornata calcolata, rose e voti ogni giorno */"
       "var M=['gennaio','febbraio','marzo','aprile','maggio','giugno','luglio','agosto','settembre','ottobre','novembre','dicembre'],"
       "dt=function(s){var p=String(s||'').split('-');return p.length===3?(+p[2])+' '+M[p[1]-1]:''},l=0;"
       "(D.cal.lega||[]).forEach(function(g){if(g.m&&g.m.length&&g.m.every(function(m){return /^\\d+-\\d+$/.test(m[4])}))l=g.n});"
       "var a=(l?'Risultati aggiornati alla '+l+'ª giornata':'Risultati')+(D.cal.date?' · '+dt(D.cal.date):''),r=D.updated&&D.updated!==D.cal.date?' · Rose al '+dt(D.updated):'';"
       "return a+r})();")]
OSP = [("if(!/\\/girrr\\/(index\\.html)?$/.test(location.pathname)||document.querySelector('.osp-gm'))return;var b=document.createElement('div');b.className='osp-gm';b.textContent='Guest Mode';var h=document.querySelector('header.top')||document.querySelector('.top');if(h&&h.parentNode)h.parentNode.insertBefore(b,h.nextSibling);else document.body.insertBefore(b,document.body.firstChild);",
        "if(document.querySelector('.osp-gm'))return;var b=document.createElement('div');b.className='osp-gm';b.textContent='Guest Mode';document.body.insertBefore(b,document.body.firstChild);/* 6.9: in tutte le pagine, in cima, resta scorrendo */"),
       (".osp-gm{display:block;width:max-content;max-width:100%;margin:10px auto 6px;",
        ".osp-gm{display:block;position:sticky;top:calc(env(safe-area-inset-top,0px) + 6px);z-index:60;box-shadow:0 2px 10px rgba(0,0,0,.3);width:max-content;max-width:100%;margin:10px auto 6px;"),
       (" if(!on)return;\n", " if(!on)return;\n if(/\\/girrr\\/(index\\.html)?$/.test(location.pathname))document.documentElement.classList.add('osp-home');\n")]
PAGINE_SENZA = ('campo.html', 'app.html', 'notifiche.html', 'versioni.html')


def cambia(p, coppie, c):
    t = p.read_text(encoding='utf-8'); u = t
    for a, b in coppie:
        if b in u:
            continue
        if u.count(a) != 1:
            raise SystemExit(str(p) + ': punto non trovato una volta sola: ' + a[:70])
        u = u.replace(a, b)
    if u != t:
        p.write_text(u, encoding='utf-8'); c.add(str(p))
    return u


def main(argv):
    if len(argv) != 1:
        raise SystemExit(__doc__)
    s = pathlib.Path(argv[0]).resolve(); c = set()
    for d in ('girrr', 'stadio/girrr'):
        cambia(s / d / 'tabellone.html', TAB, c)
        cambia(s / d / 'squadre.html', SQ, c)
        o = s / d / 'ospite.js'
        u = cambia(o, OSP, c)
        u2 = u.replace('body .cards{', 'html.osp-home .cards{')
        if u2 != u:
            o.write_text(u2, encoding='utf-8'); c.add(str(o))
        for nome in PAGINE_SENZA:
            p = s / d / nome; t = p.read_text(encoding='utf-8')
            if 'ospite.js' not in t:
                t2, k = re.subn(r'(<script src="(?:\.\./)+nomi\.js"></script>)', r'\1<script src="ospite.js?v=' + V + '"></script>', t, count=1)
                if not k:
                    raise SystemExit(str(p) + ': nomi.js non trovato')
                p.write_text(t2, encoding='utf-8'); c.add(str(p))
        for p in sorted((s / d).glob('*.html')):
            t = p.read_text(encoding='utf-8'); t2 = re.sub(r'ospite\.js\?v=\d+', 'ospite.js?v=' + V, t)
            if t2 != t:
                p.write_text(t2, encoding='utf-8'); c.add(str(p))
    print('File cambiati:', len(c))


if __name__ == '__main__':
    main(sys.argv[1:])
