#!/usr/bin/env python3
"""Copertura della prova delle foto (Claude, 3 dicembre 2026; revisione di ChatGPT della PR #168).

La prova delle foto fotografa solo il Lab (lab/integrata-62). Se una PR cambia una skin (temi/) o una sorgente ufficiale
(ufficiale/src/sito/) ma non la copia del Lab, le foto restano uguali e la prova sarebbe verde senza aver visto la modifica.
Questo controllo, che parte prima delle foto, fallisce in quei casi e dice perché:
  - temi/X con una copia in lab/integrata-62/temi/X: le due copie devono essere uguali nella PR (le copia temi/<skin>/lab.py);
  - temi/X .css o .js del sito senza copia nel Lab (non sorgente/, non prova): non lo fotografa nessuno;
  - ufficiale/src/sito/X: ogni riga aggiunta dalla PR deve esserci già in lab/integrata-62/X (il Lab va avanti rispetto al
    sito, quindi si cerca la riga, non il file uguale: al rilascio il Lab ha già la modifica e il controllo passa);
  - ufficiale/src/sito/X di codice senza copia nel Lab: non lo fotografa nessuno.
Documenti (.md), script (.py) e le copie che vivono solo nel registro non contano.
Uso: python3 prove/v70/foto/copertura.py [--base origin/main] [--cartella .]   Uscita 1 se qualcosa non è coperto.
"""
import argparse, pathlib, subprocess, sys

LAB = 'lab/integrata-62/'
CODICE = ('.html', '.js', '.css', '.json', '.webmanifest')
SOLO_REGISTRO = {'girrr/curva-infinite.patch', 'girrr/curva-scroll-README.md', 'spogliatoio-index.html'}  # come guardiano.py


def git(cartella, *a):
    return subprocess.run(['git', '-C', str(cartella), *a], capture_output=True, text=True, check=True).stdout


def righe_aggiunte(cartella, base, file):
    diff = git(cartella, 'diff', '--unified=0', f'{base}...HEAD', '--', file)
    return [l[1:].strip() for l in diff.splitlines() if l.startswith('+') and not l.startswith('+++') and l[1:].strip()]


def controlla(cartella, base):
    cartella = pathlib.Path(cartella)
    cambiati = [r for r in git(cartella, 'diff', '--name-only', '--diff-filter=AMR', f'{base}...HEAD').splitlines() if r]
    errori = []
    for rel in cambiati:
        if rel.startswith('temi/'):
            x = rel[len('temi/'):]
            lab = cartella / LAB / 'temi' / x
            if lab.is_file():
                if lab.read_bytes() != (cartella / rel).read_bytes():
                    errori.append(f'{rel} · La copia del Lab ({LAB}temi/{x}) è diversa: rilanciare temi/<skin>/lab.py')
            elif rel.endswith(('.css', '.js')) and '/sorgente/' not in rel and not pathlib.Path(x).name.startswith('prova'):
                errori.append(f'{rel} · Non c\'è nel Lab: la prova delle foto non la vede')
        elif rel.startswith('ufficiale/src/sito/'):
            x = rel[len('ufficiale/src/sito/'):]
            if x in SOLO_REGISTRO or not x.endswith(CODICE):
                continue
            lab = cartella / LAB / x
            if not lab.is_file():
                errori.append(f'{rel} · Non c\'è nel Lab ({LAB}{x}): la prova delle foto non la vede')
                continue
            testo = {l.strip() for l in lab.read_text(encoding='utf-8', errors='replace').splitlines()}
            mancano = [l for l in righe_aggiunte(cartella, base, rel) if l not in testo]
            if mancano:
                errori.append(f'{rel} · {len(mancano)} righe nuove non sono nel Lab ({LAB}{x}), per esempio: {mancano[0][:120]}')
    return cambiati, errori


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--base', default='origin/main')
    ap.add_argument('--cartella', default='.')
    a = ap.parse_args()
    cambiati, errori = controlla(a.cartella, a.base)
    for e in errori:
        print('ERRORE · ' + e)
    print(f'File cambiati dalla PR: {len(cambiati)} · Non coperti dalla prova delle foto: {len(errori)}')
    if errori:
        print('La PR cambia il sito ma non la copia del Lab che la prova fotografa: applicare la modifica anche a '
              'lab/integrata-62 (lo script del rilascio sulla cartella del Lab, oppure temi/<skin>/lab.py).')
    sys.exit(1 if errori else 0)


if __name__ == '__main__':
    main()
