#!/usr/bin/env python3
"""Prova di copertura.py (Claude, 3 dicembre 2026): il falso verde segnalato da ChatGPT sulla PR #168 ora è rosso.
Crea un repository git temporaneo, una PR finta per caso, e controlla l'uscita. Uso: python3 prove/v70/foto/prova_copertura.py
"""
import pathlib, subprocess, sys, tempfile

QUI = pathlib.Path(__file__).resolve().parent
BASE = {
    'temi/s/s.css': 'a{}\n',
    'lab/integrata-62/temi/s/s.css': 'a{}\n',
    'ufficiale/src/sito/girrr/p.html': '<p>x</p>\n',
    'lab/integrata-62/girrr/p.html': '<script src="../lab62.js"></script>\n<p>x</p>\n<p>gia nel Lab</p>\n',
}
CASI = [  # (nome, file cambiati dalla PR, uscita attesa)
    ('Sorgente ufficiale cambiata, Lab no (falso verde di prima)', {'ufficiale/src/sito/girrr/p.html': '<p>x</p>\n<p>nuova</p>\n'}, 1),
    ('Skin cambiata, Lab no (falso verde di prima)', {'temi/s/s.css': 'a{color:red}\n'}, 1),
    ('Sorgente e Lab cambiati insieme', {'ufficiale/src/sito/girrr/p.html': '<p>x</p>\n<p>nuova</p>\n',
                                         'lab/integrata-62/girrr/p.html': BASE['lab/integrata-62/girrr/p.html'] + '<p>nuova</p>\n'}, 0),
    ('Rilascio: il Lab ha già la riga', {'ufficiale/src/sito/girrr/p.html': '<p>x</p>\n<p>gia nel Lab</p>\n'}, 0),
    ('Skin e Lab cambiati insieme', {'temi/s/s.css': 'b{}\n', 'lab/integrata-62/temi/s/s.css': 'b{}\n'}, 0),
    ('Solo sorgente della skin e documenti', {'temi/s/sorgente/s.css': 'c{}\n', 'temi/s/LEGGIMI.md': 'x\n'}, 0),
    ('Pagina nuova senza copia nel Lab', {'ufficiale/src/sito/girrr/nuova.html': '<p>n</p>\n'}, 1),
]


def scrivi(radice, file):
    for rel, testo in file.items():
        p = radice / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(testo, encoding='utf-8')


def main():
    sbagliati = 0
    for nome, pr, atteso in CASI:
        with tempfile.TemporaryDirectory() as tmp:
            r = pathlib.Path(tmp)
            g = lambda *a: subprocess.run(['git', '-C', tmp, '-c', 'user.name=prova', '-c', 'user.email=prova@esempio.it', *a],
                                          check=True, capture_output=True)
            g('init', '-q', '-b', 'main'); scrivi(r, BASE); g('add', '-A'); g('commit', '-q', '-m', 'base')
            g('checkout', '-q', '-b', 'pr'); scrivi(r, pr); g('add', '-A'); g('commit', '-q', '-m', 'pr')
            out = subprocess.run([sys.executable, str(QUI / 'copertura.py'), '--base', 'main', '--cartella', tmp],
                                 capture_output=True, text=True)
            ok = out.returncode == atteso
            sbagliati += not ok
            print(f"{'ok' if ok else 'SBAGLIATO'} · {nome} · uscita {out.returncode} (attesa {atteso})")
            if not ok or out.returncode:
                print('    ' + out.stdout.strip().splitlines()[0])
    print(f'Casi: {len(CASI)} · Sbagliati: {sbagliati}')
    sys.exit(1 if sbagliati else 0)


if __name__ == '__main__':
    main()
