#!/usr/bin/env python3
"""Pagine vere da fotografare quando una PR cambia sorgenti ufficiali o skin (Claude al posto di Codex, 3 dicembre 2026;
revisione di ChatGPT della PR #168: niente falso verde, la prova deve fotografare davvero le pagine toccate).

Costruisce due copie del sito da una copia di gh-pages:
  --prima: gh-pages con i file cambiati presi dalla base (origin/main), cioè il sito com'è;
  --dopo:  gh-pages con gli stessi file presi dalla PR, cioè il sito come sarà al rilascio.
ufficiale/src/sito/X va in X, temi/X in temi/X (come in prove/v70/guardiano.py). Le sorgenti delle skin (sorgente/),
i documenti e gli script del solo registro non vanno online e non contano.
Scrive in --filtri gli argomenti per prova_foto.js: le pagine toccate (girrr/tabellone.html → --pagina tabellone
--grafica lega); se cambia un file comune (CSS, JS, skin) tutte le pagine. Se non cambia niente che va online non
scrive il file: non c'è niente da fotografare.
Uso: python3 prove/v70/foto/candidato.py --sito COPIA_GH_PAGES --prima CARTELLA --dopo CARTELLA --filtri FILE
     [--base origin/main] [--cartella .]
"""
import argparse, pathlib, re, shutil, subprocess, sys

QUI = pathlib.Path(__file__).resolve().parent
UFF = 'ufficiale/src/sito/'
SOLO_REGISTRO = {'girrr/curva-infinite.patch', 'girrr/curva-scroll-README.md', 'spogliatoio-index.html'}  # come guardiano.py
GRAFICHE = {'girrr/': 'lega', 'stadio/girrr/': 'stadio'}


def git(cartella, *a, binario=False):
    return subprocess.run(['git', '-C', str(cartella), *a], capture_output=True, check=True, text=not binario).stdout


def pagine_della_prova():
    testo = (QUI / 'prova_foto.js').read_text(encoding='utf-8')
    blocco = testo[testo.index('const PAGINE'):]
    blocco = blocco[:blocco.index('];')]
    return dict((f, n) for n, f in re.findall(r"\['([\w-]+)', '([\w.-]+\.html)'\]", blocco))


def sul_sito(rel):
    """Dove va online un file del registro, o None se non va online."""
    if rel.startswith(UFF):
        x = rel[len(UFF):]
        return None if x in SOLO_REGISTRO or x.endswith('.md') else x
    if rel.startswith('temi/') and '/sorgente/' not in rel and not rel.endswith(('.md', '.py')):
        return rel
    return None


def filtri_per(online, pagine):
    scelte = set()
    for x in online:
        grafica = next((g for p, g in GRAFICHE.items() if x.startswith(p) and '/' not in x[len(p):]), None)
        nome = pagine.get(x.rsplit('/', 1)[-1]) if grafica else None
        if not nome:
            return []  # file comune: tutte le pagine
        scelte.add((nome, grafica))
    args = []
    for nome in sorted({n for n, _ in scelte}):
        args += ['--pagina', nome]
    grafiche = {g for _, g in scelte}
    if len(grafiche) == 1:
        args += ['--grafica', grafiche.pop()]
    return args


def copia(sito, dest, cartella, rif, file):
    dest = pathlib.Path(dest)
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(sito, dest, ignore=shutil.ignore_patterns('.git'))
    for rel, x in file:
        bersaglio = dest / x
        try:
            dati = git(cartella, 'show', f'{rif}:{rel}', binario=True) if rif else (pathlib.Path(cartella) / rel).read_bytes()
        except (subprocess.CalledProcessError, FileNotFoundError):
            dati = None  # il file non c'è da quella parte
        if dati is None:
            bersaglio.unlink(missing_ok=True)
        else:
            bersaglio.parent.mkdir(parents=True, exist_ok=True)
            bersaglio.write_bytes(dati)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--sito', required=True)
    ap.add_argument('--prima', required=True)
    ap.add_argument('--dopo', required=True)
    ap.add_argument('--filtri', required=True)
    ap.add_argument('--base', default='origin/main')
    ap.add_argument('--cartella', default='.')
    a = ap.parse_args()
    if not (pathlib.Path(a.sito) / 'girrr' / 'index.html').is_file():
        sys.exit('Non è una copia di gh-pages (manca girrr/index.html): ' + a.sito)
    cambiati = [r for r in git(a.cartella, 'diff', '--name-only', f'{a.base}...HEAD').splitlines() if r]
    file = [(rel, x) for rel in cambiati if (x := sul_sito(rel))]
    pathlib.Path(a.filtri).unlink(missing_ok=True)
    if not file:
        print('Nessuna sorgente ufficiale o skin che va online è cambiata: niente da fotografare sul sito vero.')
        return
    base = git(a.cartella, 'merge-base', a.base, 'HEAD').strip()
    copia(a.sito, a.prima, a.cartella, base, file)
    copia(a.sito, a.dopo, a.cartella, None, file)
    filtri = filtri_per([x for _, x in file], pagine_della_prova())
    pathlib.Path(a.filtri).write_text(' '.join(filtri) + '\n', encoding='utf-8')
    for rel, x in file:
        print(f'{rel} → {x}')
    print('Da fotografare: ' + (' '.join(filtri) if filtri else 'tutte le pagine (file comune)'))


if __name__ == '__main__':
    main()
