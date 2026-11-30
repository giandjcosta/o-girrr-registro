#!/usr/bin/env python3
"""6.9 · Ritocchi chiesti da Gianluca il 30 novembre 2026 (Claude).

1. Tabellone › Risultati: il nome di ogni squadra porta a «Le squadre» già aperta su quella squadra (squadre.html#Nome).
2. Le squadre: in fondo «Risultati aggiornati alla 8ª giornata · 24 novembre · Rose al 30 novembre» al posto della data
   grezza «Dati aggiornati al 2026-11-24»: i risultati si fermano all'ultima giornata calcolata, rose e voti vanno avanti ogni giorno.
3. Modalità ospite (Gianluca, 30/11: «vedi che sei guest un attimo nella home, lo sai e poi basta»): «Guest Mode» compare
   solo nella Home, in basso al centro come un avviso (in alto copriva l'interruttore Lega/Stadio), per 3 secondi e poi sparisce in dissolvenza, una volta per visita; nelle altre pagine non c'è.
   ospite.js si carica anche in Campo, Girrr Sport e Carriera, Notifiche e Versioni, per le regole dell'ospite (niente
   Totogirrr); la disposizione dei riquadri da ospite vale solo nella Home.
4. Le squadre segue anche i cambi di squadra dopo «#» (tasto Indietro), senza ricaricare.
6. Carriera: «Premio sponsor da riscuotere» solo con crediti veri da sponsor (mai l'obiettivo del presidente da 0 crediti).
5. Spogliatoio: «Notte Tropicale» tra le grafiche a scelta (regola: delle skin già usate resta la scelta nello Spogliatoio).
Su una copia di gh-pages o su lab/integrata-62. Rieseguibile (seconda volta: «File cambiati: 0»); si ferma se un punto non c'è.
Uso: python3 rilascio/r69/ritocchi.py CARTELLA
"""
import pathlib, re, sys

V = '69'
LINK = '<a class="sqlink" href="squadre.html#\'+encodeURIComponent({x})+\'" style="color:inherit;text-decoration:none">\'+esc(cap({x}))+\'</a>'
TAB = [("<span>'+esc(cap(casa))+'</span>", LINK.format(x='casa')),
       ("<span>'+esc(cap(fuori))+'</span>", LINK.format(x='fuori'))]
SQ_HASH = ("chips();render();document.getElementById('foot')", "window.addEventListener('hashchange',function(){var h=decodeURIComponent((location.hash||'').replace('#',''));if(D&&D.teams.some(function(t){return t.name===h})&&h!==sel){sel=h;chips();render()}});chips();render();document.getElementById('foot')")
SQ = [SQ_HASH, ("document.getElementById('foot').textContent='Dati aggiornati al '+(D.cal.date||'');",
       "document.getElementById('foot').textContent=(function(){/* 6.9: risultati all'ultima giornata calcolata, rose e voti ogni giorno */"
       "var M=['gennaio','febbraio','marzo','aprile','maggio','giugno','luglio','agosto','settembre','ottobre','novembre','dicembre'],"
       "dt=function(s){var p=String(s||'').split('-');return p.length===3?(+p[2])+' '+M[p[1]-1]:''},l=0;"
       "(D.cal.lega||[]).forEach(function(g){if(g.m&&g.m.length&&g.m.every(function(m){return /^\\d+-\\d+$/.test(m[4])}))l=g.n});"
       "var a=(l?'Risultati aggiornati alla '+l+'ª giornata':'Risultati')+(D.cal.date?' · '+dt(D.cal.date):''),r=D.updated&&D.updated!==D.cal.date?' · Rose al '+dt(D.updated):'';"
       "return a+r})();")]
OSP = [("if(!/\\/girrr\\/(index\\.html)?$/.test(location.pathname)||document.querySelector('.osp-gm'))return;var b=document.createElement('div');b.className='osp-gm';b.textContent='Guest Mode';var h=document.querySelector('header.top')||document.querySelector('.top');if(h&&h.parentNode)h.parentNode.insertBefore(b,h.nextSibling);else document.body.insertBefore(b,document.body.firstChild);",
        "if(!document.documentElement.classList.contains('osp-home')||document.querySelector('.osp-gm'))return;try{if(sessionStorage.getItem('ospite-visto')==='1')return;sessionStorage.setItem('ospite-visto','1')}catch(e){}"
        "var b=document.createElement('div');b.className='osp-gm';b.setAttribute('role','status');b.textContent='Guest Mode';document.body.appendChild(b);"
        "setTimeout(function(){b.classList.add('via');setTimeout(function(){b.remove()},700)},3000);/* 6.9: solo nella Home, 3 secondi, una volta per visita */"),
       (".osp-gm{display:block;width:max-content;max-width:100%;margin:10px auto 6px;",
        ".osp-gm{position:fixed;left:50%;bottom:calc(env(safe-area-inset-bottom,0px) + 18px);transform:translateX(-50%);z-index:60;box-shadow:0 2px 10px rgba(0,0,0,.3);pointer-events:none;animation:ospin var(--girrr-cambio,.32s) var(--girrr-curva,ease) both;transition:opacity var(--girrr-lento,.6s) var(--girrr-curva,ease);display:block;width:max-content;max-width:calc(100% - 32px);margin:0;"
        "}.osp-gm.via{opacity:0}@keyframes ospin{from{opacity:0;transform:translate(-50%,8px)}to{opacity:1;transform:translate(-50%,0)}}@media(prefers-reduced-motion:reduce){.osp-gm{animation:none;transition:none}}.osp-gm{"),
       (" if(!on)return;\n", " if(!on)return;\n if(/\\/girrr\\/(index\\.html)?$/.test(location.pathname))document.documentElement.classList.add('osp-home');\n")]
# 5. Spogliatoio: la Notte Tropicale resta come grafica a scelta (Gianluca, 30/11: «delle skin già usate rimane solo la skin nello
#    Spogliatoio come scelta»). Tema scuro come lo Stadio, con viola, rosa neon e ciano e le palme di Miami sullo sfondo.
TROP_CSS = ('/* 6.9 · Notte Tropicale, skin già usata (19–27 novembre), resta a scelta nello Spogliatoio (Gianluca, 30/11) */\n'
            ':root[data-skin="tropicale"]{--hl:#ff5ca8;--hl-ink:#1a0633;--hl-bg:rgba(255,92,168,.18);--hl-name:#00f0ff;--num:#00f0ff;'
            '--sel:#ff5ca8;--sel-ink:#1a0633;--glow:#ff5ca8;--or:#ff9f4a;--mid:#00f0ff;'
            '--head:linear-gradient(100deg,#2b1060,#5a1c8c 55%,#b2316e);--head-ink:#ffffff;'
            '--body:linear-gradient(180deg,rgba(14,6,38,.55),rgba(42,12,82,.72) 55%,rgba(14,6,38,.92)),url(temi/notte-tropicale/miami-palme.jpg) center/cover no-repeat;--bg:#140a33}\n'
            ':root[data-skin="tropicale"] header::after{background:linear-gradient(90deg,#e6953e,#ff5ca8,#00f0ff)}\n')
SPO = [("if([\'girrr\',\'stadio\',\'viola\',\'azzurro\',\'seriea\',\'campo\'].indexOf(s)<0)s=\'girrr\'",
        "if([\'girrr\',\'stadio\',\'viola\',\'azzurro\',\'seriea\',\'campo\',\'tropicale\'].indexOf(s)<0)s=\'girrr\'"),
       ("[\'campo\',\'Stile Figurine\']].map(", "[\'campo\',\'Stile Figurine\'],[\'tropicale\',\'Notte Tropicale\']].map("),
       ("/* Grafica Lega: rosso e azzurro al posto di rosso e oro (Gianluca).", TROP_CSS + "/* Grafica Lega: rosso e azzurro al posto di rosso e oro (Gianluca).")]
# 6. Carriera: la bolla «Premio sponsor da riscuotere» solo per i premi degli sponsor con crediti veri. L'obiettivo del presidente
#    (0 crediti, solo reputazione, non riscattabile) compariva come premio da 0 crediti (Gianluca, 30/11; nel Totogirrr già
#    corretto con la 6.5.1).
PREMI = [("function premiDBattesa(){return P52DB?(P52DB.premi||[]).filter(function(x){return x.stato==='pending'}):[]}",
          "function premiDBattesa(){return P52DB?(P52DB.premi||[]).filter(function(x){return x.stato==='pending'&&(Number(x.crediti)||0)>0&&/^sponsor/.test(x.obiettivo||'')}):[]}")]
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
        cambia(s / d / 'app.html', PREMI, c)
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
    cambia(s / 'index.html', SPO, c)
    print('File cambiati:', len(c))


if __name__ == '__main__':
    main(sys.argv[1:])
