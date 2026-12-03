#!/usr/bin/env python3
"""Prova di candidato.py (Claude, 3 dicembre 2026; revisione di ChatGPT della PR #168).
Dimostra che, se una PR cambia una sorgente ufficiale o una skin, la prova delle foto fotografa davvero le pagine toccate
e vede la modifica: repository git temporaneo, copia finta di gh-pages, PR finte, poi prova_foto.js con Chromium.
Uso: python3 prove/v70/foto/prova_candidato.py   (serve Node con Playwright, come prova_foto.js)
"""
import pathlib, subprocess, sys, tempfile

QUI = pathlib.Path(__file__).resolve().parent
PAGINA = '<!doctype html><html lang="it"><meta charset="utf-8"><title>{t}</title><link rel="stylesheet" href="../comune.css">' \
         '<body><h1 style="background:{c}">{t}</h1><p>Prova</p></body></html>\n'
BASE = {
    'ufficiale/src/sito/girrr/index.html': PAGINA.format(t='Home', c='#fff'),
    'ufficiale/src/sito/girrr/tabellone.html': PAGINA.format(t='Tabellone', c='#fff'),
    'ufficiale/src/sito/comune.css': 'body{margin:0;font:16px sans-serif}\n',
    'temi/inverno/inverno.css': 'h1{color:#000}\n',
}
SITO = {('girrr/index.html' if 'index' in k else 'girrr/tabellone.html' if 'tabellone' in k else
         'comune.css' if 'comune' in k else k): v for k, v in BASE.items()}
# (nome, file cambiati dalla PR, filtri attesi o None se niente da fotografare, esito atteso di prova_foto.js, righe foto)
CASI = [
    ('Tabellone Lega cambiato: si fotografa e la differenza si vede',
     {'ufficiale/src/sito/girrr/tabellone.html': PAGINA.format(t='Tabellone', c='#d62839')},
     '--pagina tabellone --grafica lega', 1, 1),
    ('Tabellone cambiato senza effetto visibile: si fotografa e resta uguale',
     {'ufficiale/src/sito/girrr/tabellone.html': PAGINA.format(t='Tabellone', c='#fff') + '<!-- nota -->\n'},
     '--pagina tabellone --grafica lega', 0, 1),
    ('CSS comune cambiato: tutte le pagine, la differenza si vede',
     {'ufficiale/src/sito/comune.css': 'body{margin:0;font:16px sans-serif;background:#123}\n'}, '', 1, 2),
    ('Skin cambiata: tutte le pagine', {'temi/inverno/inverno.css': 'h1{color:#00f}\n'}, '', None, 0),
    ('Solo sorgente della skin e documenti: niente da fotografare',
     {'temi/inverno/sorgente/inverno.css': 'x{}\n', 'ufficiale/src/sito/LEGGIMI.md': 'x\n', 'temi/inverno/LEGGIMI.md': 'x\n'}, None, None, 0),
]


def scrivi(radice, file):
    for rel, testo in file.items():
        p = pathlib.Path(radice) / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(testo, encoding='utf-8')


def main():
    sbagliati = 0
    for nome, pr, filtri_attesi, esito_atteso, righe_attese in CASI:
        with tempfile.TemporaryDirectory() as tmp:
            t = pathlib.Path(tmp)
            reg, sito = t / 'reg', t / 'sito'
            reg.mkdir()
            g = lambda *a: subprocess.run(['git', '-C', str(reg), '-c', 'user.name=prova', '-c', 'user.email=prova@esempio.it', *a],
                                          check=True, capture_output=True)
            g('init', '-q', '-b', 'main'); scrivi(reg, BASE); g('add', '-A'); g('commit', '-q', '-m', 'base')
            g('checkout', '-q', '-b', 'pr'); scrivi(reg, pr); g('add', '-A'); g('commit', '-q', '-m', 'pr')
            scrivi(sito, SITO)
            c = subprocess.run([sys.executable, str(QUI / 'candidato.py'), '--base', 'main', '--cartella', str(reg), '--sito', str(sito),
                                '--prima', str(t / 'prima'), '--dopo', str(t / 'dopo'), '--filtri', str(t / 'filtri.txt')],
                               capture_output=True, text=True)
            filtri = (t / 'filtri.txt').read_text().strip() if (t / 'filtri.txt').exists() else None
            ok = c.returncode == 0 and filtri == filtri_attesi
            dettagli = f'filtri «{filtri}»'
            if ok and esito_atteso is not None:
                f = subprocess.run(['node', str(QUI / 'prova_foto.js'), '--prima', str(t / 'prima'), '--dopo', str(t / 'dopo'),
                                    '--output', str(t / 'foto'), '--schermo', 'pc-1280', '--tema', 'normale',
                                    *(filtri.split() or ['--pagina', 'index', '--pagina', 'tabellone', '--grafica', 'lega'])],  # «tutte»: le due del sito finto
                                   capture_output=True, text=True)
                righe = [l for l in f.stdout.splitlines() if l.startswith(('ok ·', 'ERRORE ·'))]
                ok = f.returncode == esito_atteso and len(righe) == righe_attese
                dettagli += f' · foto: {len(righe)} confronti, uscita {f.returncode} (attesa {esito_atteso})'
                if not ok:
                    dettagli += ' · ' + (f.stdout + f.stderr)[-400:]
            elif not ok:
                dettagli += ' · ' + (c.stdout + c.stderr)[-400:]
            sbagliati += not ok
            print(f"{'ok' if ok else 'SBAGLIATO'} · {nome} · {dettagli}")
    print(f'Casi: {len(CASI)} · Sbagliati: {sbagliati}')
    sys.exit(1 if sbagliati else 0)


if __name__ == '__main__':
    main()
