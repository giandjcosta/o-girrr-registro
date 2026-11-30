#!/usr/bin/env python3
"""6.9 · Lo standard applicato a tutto il sito (Claude, 30 novembre 2026; Gianluca, 30 novembre: «facciamo tutto ora»).

Su una copia di gh-pages del sito (oppure su lab/integrata-62 del registro, per il Lab):
1. assets/base.css (colori, caratteri, spazi, angoli, movimento e componenti comuni, STANDARD.md § 1 e § 4), caricato in testa a
   ogni pagina; temi/evento-loader.js con tutti i valori del movimento e girrrMs() per le animazioni in JavaScript.
2. Movimento unico: ogni «transition» scritta a mano usa le variabili di STANDARD.md § 1, secondo la durata che aveva:
   fino a 0,2 s → --girrr-tocco (0,15 s); da 0,22 a 0,45 s → --girrr-cambio (0,32 s); altezze e tendine → --girrr-tendina;
   da 0,5 s in su → --girrr-lento (0,6 s: barre dei grafici, colori del Tabellone). I ritardi restano; ease, ease-out e
   cubic-bezier diventano --girrr-curva; linear e steps restano. Le animazioni in JavaScript (animate) leggono girrrMs().
   Cambio di pagina della 5.5 (v55/ui.css) → --girrr-pagina. Esclusi: la Curva (app a sé, STANDARD.md § 2) e le skin.
3. ?v=69 ai file .js e .css cambiati.
4. Tabelloni e copertine del Giornale in PNG a 256 colori (scripts/png_leggero.py), chiamato da tabellone.py e archivio_giornale.py.
Uso: python3 rilascio/r69/applica.py CARTELLA   (rieseguibile: la seconda volta «File cambiati: 0»)
"""
import pathlib, re, shutil, sys

R = pathlib.Path(__file__).resolve().parents[2]
QUI = pathlib.Path(__file__).resolve().parent
V = '69'
SALTA_CARTELLE = ('temi', 'prova', 'riepiloghi', 'scripts', 'calcoli', 'fixture', 'dati', 'font', 'lib', 'voci', 'video', 'anteprima', 'lab')
SALTA_FILE = re.compile(r'(^|/)(curva\.html|curva-os\.(js|css)|curva-banca\.js|sw\.js|lab62\.js|lab66\.js)$')
TEMPO = re.compile(r'(?<![\w.#-])(\d*\.?\d+)(ms|s)\b')
CURVE = re.compile(r'\b(ease-in-out|ease-out|ease-in|ease)\b|cubic-bezier\([^)]*\)')
DECL = re.compile(r'(?<![\w-])(transition)(\s*:\s*)([^;}"\'`]+)')


def secondi(n, u):
    return float(n) / (1000 if u == 'ms' else 1)


def voce(item):
    """Una voce di transition: «proprietà durata [curva] [ritardo]» → con le variabili."""
    if 'var(--girrr-' in item:
        return item
    tempi = list(TEMPO.finditer(item))
    if not tempi:
        return item
    d = secondi(*tempi[0].groups())
    if d == 0:
        return item
    prop = item.strip().split()[0] if item.strip() else ''
    if prop in ('height', 'max-height', 'grid-template-rows', 'min-height'):
        nome = 'tendina'
    elif d <= 0.2:
        nome = 'tocco'
    elif d <= 0.45:
        nome = 'cambio'
    else:
        nome = 'lento'
    m = tempi[0]
    out = item[:m.start()] + 'var(--girrr-' + nome + ')' + item[m.end():]
    return CURVE.sub('var(--girrr-curva)', out)


def dividi(valore):
    parti, prof, cur = [], 0, ''
    for ch in valore:
        if ch == '(':
            prof += 1
        elif ch == ')':
            prof -= 1
        if ch == ',' and prof == 0:
            parti.append(cur); cur = ''
        else:
            cur += ch
    parti.append(cur)
    return parti


def transizioni(t):
    def sost(m):
        valore = m.group(3)
        if re.match(r'\s*(none|inherit|initial|unset)\b', valore):
            return m.group(0)
        return m.group(1) + m.group(2) + ','.join(voce(x) for x in dividi(valore))
    return DECL.sub(sost, t)


JS_DUR = re.compile(r'(\{\s*duration\s*:\s*)(\d{2,4})(\s*,\s*easing\s*:\s*)(\'[^\']*\'|"[^"]*"|EASE)')


def durate_js(t):
    def sost(m):
        ms = int(m.group(2))
        nome = 'tocco' if ms <= 200 else 'cambio' if ms <= 450 else 'lento'
        return m.group(1) + "(window.girrrMs?girrrMs('" + nome + "'):" + m.group(2) + ')' + m.group(3) + m.group(4)
    return JS_DUR.sub(sost, t)


PAGINA = [("::view-transition-old(root),::view-transition-new(root){animation-duration:.32s;animation-timing-function:cubic-bezier(.22,.61,.36,1)}",
           "::view-transition-old(root),::view-transition-new(root){animation-duration:var(--girrr-pagina,.32s);animation-timing-function:var(--girrr-curva,cubic-bezier(.22,.61,.36,1))}"),
          ("html.v55-entra body{animation:v55in .38s cubic-bezier(.22,.61,.36,1) both}", "html.v55-entra body{animation:v55in var(--girrr-pagina,.32s) var(--girrr-curva,cubic-bezier(.22,.61,.36,1)) both}"),
          ("animation:v55su .42s cubic-bezier(.22,.61,.36,1) both}", "animation:v55su var(--girrr-cambio,.32s) var(--girrr-curva,cubic-bezier(.22,.61,.36,1)) both}")]


SCRIPT = [('scripts/tabellone.py', "        pg.screenshot(path=sys.argv[2])\n        b.close()\n",
            "        pg.screenshot(path=sys.argv[2])\n        b.close()\n    from png_leggero import alleggerisci  # 6.9: stesso PNG, un quinto del peso\n    alleggerisci(sys.argv[2])\n"),
          ('scripts/archivio_giornale.py', "                           stderr=subprocess.DEVNULL)\n",
           "                           stderr=subprocess.DEVNULL)\n            import sys; sys.path.insert(0, str(Path(__file__).resolve().parent))  # 6.9: con python3 -I la cartella scripts/ non c'è\n            from png_leggero import alleggerisci  # 6.9: stesso PNG, meno della metà del peso\n            alleggerisci(png)\n")]


def da_saltare(rel):
    return rel.parts[0] in SALTA_CARTELLE or rel.parts[0].startswith('v5') or SALTA_FILE.search(str(rel)) is not None


def main(argv):
    if len(argv) != 1:
        raise SystemExit(__doc__)
    s = pathlib.Path(argv[0]).resolve(); c = set(); toccati = set()
    if not (s / 'girrr/index.html').is_file():
        raise SystemExit('Non è una copia del sito (manca girrr/index.html)')
    # 1. file comuni
    (s / 'assets').mkdir(exist_ok=True)
    for src, dst in ((QUI / 'sito/assets/base.css', s / 'assets/base.css'), (R / 'temi/evento-loader.js', s / 'temi/evento-loader.js')):
        if not dst.exists() or dst.read_bytes() != src.read_bytes():
            shutil.copyfile(src, dst); c.add(str(dst))
    # 1b. immagini dei riepiloghi più leggere (STANDARD.md § 3): il modulo comune e la chiamata dove nascono
    if (s / 'scripts/tabellone.py').is_file():
        src, dst = QUI / 'sito/scripts/png_leggero.py', s / 'scripts/png_leggero.py'
        if not dst.exists() or dst.read_bytes() != src.read_bytes():
            shutil.copyfile(src, dst); c.add(str(dst))
        for rel, a, b in SCRIPT:
            p = s / rel; t = p.read_text(encoding='utf-8')
            if b in t:
                continue
            if t.count(a) != 1:
                raise SystemExit(rel + ': punto da cambiare non trovato una volta sola: ' + a[:60])
            p.write_text(t.replace(a, b), encoding='utf-8'); c.add(str(p))
    # 2. movimento
    for p in sorted(list(s.rglob('*.html')) + list(s.rglob('*.css')) + list(s.rglob('*.js'))):
        rel = p.relative_to(s)
        if da_saltare(rel) or rel.as_posix() == 'assets/base.css':
            continue
        t = p.read_text(encoding='utf-8', errors='strict'); u = transizioni(t)
        if p.suffix in ('.js', '.html'):
            u = durate_js(u)
        if rel.as_posix().endswith('v55/ui.css'):
            for a, b in PAGINA:
                if b not in u:
                    if u.count(a) != 1:
                        raise SystemExit(str(rel) + ': cambio di pagina non trovato una volta sola: ' + a[:50])
                    u = u.replace(a, b)
        if u != t:
            p.write_text(u, encoding='utf-8'); c.add(str(p))
            if p.suffix in ('.js', '.css'):
                toccati.add(p.name if p.parent.name != 'v55' else 'v55/' + p.name)
    # 3. base.css in testa a ogni pagina, caricatore e ?v=
    nomi = sorted(toccati)
    for p in sorted(s.rglob('*.html')):
        rel = p.relative_to(s)
        if rel.parts[0] in ('temi', 'prova', 'riepiloghi', 'anteprima', 'lab') or rel.parts[0].startswith('v5'):
            continue
        t = p.read_text(encoding='utf-8'); u = t
        if 'assets/base.css' not in u:
            pre = '../' * (len(rel.parts) - 1)
            u, k = re.subn(r'(<head[^>]*>)', lambda m: m.group(1) + '<link rel="stylesheet" href="' + pre + 'assets/base.css?v=' + V + '">', u, count=1, flags=re.I)
            if not k:
                raise SystemExit(str(rel) + ': <head> non trovato')
        u = re.sub(r'temi/evento-loader\.js\?v=\d+', 'temi/evento-loader.js?v=' + V, u)
        for nome in nomi:
            u = re.sub(r'((?:^|[/"\'])' + re.escape(nome) + r')(\?v=[\w.]+)?(?=["\'])', lambda m: m.group(1) + '?v=' + V, u)
        if u != t:
            p.write_text(u, encoding='utf-8'); c.add(str(p))
    print('File cambiati:', len(c))


if __name__ == '__main__':
    main(sys.argv[1:])
