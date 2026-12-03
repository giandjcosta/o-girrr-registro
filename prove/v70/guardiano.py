#!/usr/bin/env python3
"""Guardiano delle sorgenti (7.0, passo 1; Claude, 1° dicembre 2026; piano approvato da Gianluca il 1° dicembre).

Controlla che il sito pubblicato (una copia del ramo gh-pages di o-fant-a-girrr) e il registro dicano la stessa cosa:
  1. Sorgenti · ogni file di ufficiale/src/sito/ deve essere uguale al suo gemello su gh-pages.
     Se no, il prossimo rilascio cancellerebbe una modifica fatta solo sul sito (o viceversa).
  2. Skin · ogni file di temi/ su gh-pages deve essere uguale a quello di temi/ del registro.
  3. CSS compatti · per ogni skin con compatta.py lo script viene rilanciato su una copia (il registro non cambia):
     i file che rigenera devono essere uguali a quelli del registro e a quelli online.
     È il controllo che avrebbe trovato la perdita delle schede ovali della 6.9.1 (file compatti diversi dal sorgente).
  4. Solo avviso · i file di codice (.html, .js, .css) online che non hanno una sorgente nel registro.

Errore (uscita 1): punti 1, 2 e 3. Le differenze nei documenti (.md) sono solo avvisi: non cambiano il sito.
Non scrive niente: né nel registro né sul sito. Per riallineare: ufficiale/allinea.py (punto 1, dal sito al registro)
oppure lo script del rilascio (dal registro al sito), mai a mano.
Uso: python3 prove/v70/guardiano.py --sito CHECKOUT_DI_GH_PAGES [--registro .] [--md RAPPORTO.md]
"""
import argparse, pathlib, shutil, subprocess, sys, tempfile

# Note e copie che vivono solo nel registro (uguale a SOLO_QUI di ufficiale/allinea.py).
SOLO_REGISTRO = {'girrr/curva-infinite.patch', 'girrr/curva-scroll-README.md', 'spogliatoio-index.html'}
# Cartelle online che non hanno sorgente per scelta: dati e pagine dei workflow, prove, Lab, script dei calcoli.
# temi/ è qui perché le skin si controllano già file per file al punto 2 (nota di Grok, revisione della PR #166).
# riepilogo.html (aggiorna-dati.yml) e moviola-video.html (dopo-giornata.yml) li riscrivono i workflow del sito: niente sorgente.
SENZA_SORGENTE = ('riepiloghi/', 'prova/', 'lab/', 'scripts/', 'calcoli/', 'sql/', '.github/', 'temi/', 'riepilogo.html', 'moviola-video.html')
CODICE = ('.html', '.js', '.css')


TESTO = ('.html', '.js', '.css', '.json', '.md', '.py', '.svg', '.txt', '.webmanifest', '.patch')


def leggi(p):
    """Contenuto del file; nei file di testo i ritorni a capo di Windows (CRLF) contano come quelli di Linux (LF).
    7.0 (Claude, 2 dicembre; revisione di VS Code della PR #166): su Windows Git può scaricare i file con CRLF."""
    b = p.read_bytes()
    return b.replace(b'\r\n', b'\n') if p.suffix.lower() in TESTO else b


def uguali(a, b):
    return leggi(a) == leggi(b)


def file_di(cartella):
    return sorted(p for p in cartella.rglob('*') if p.is_file() and '.git' not in p.relative_to(cartella).parts)


def controlla(reg, sito):
    errori, avvisi, ok = [], [], []
    def segna(rel, motivo):
        (avvisi if rel.endswith('.md') else errori).append(f'{rel} · {motivo}')

    # 1. Sorgenti ufficiali
    U = reg / 'ufficiale/src/sito'
    n = 0
    for p in file_di(U):
        rel = p.relative_to(U).as_posix()
        if rel in SOLO_REGISTRO:
            continue
        n += 1
        g = sito / rel
        if not g.is_file():
            avvisi.append(f'{rel} · Non è più sul sito (la sorgente resta finché Gianluca non dà il «Vai» per toglierla)')
        elif not uguali(p, g):
            segna(rel, 'Sorgente del registro diversa da gh-pages')
    ok.append(f'Sorgenti confrontate: {n}')

    # 2. Skin
    T, G = reg / 'temi', sito / 'temi'
    k = 0
    for g in file_di(G) if G.is_dir() else []:
        rel = g.relative_to(G).as_posix()
        k += 1
        p = T / rel
        if not p.is_file():
            segna('temi/' + rel, 'Online ma non nel registro')
        elif not uguali(p, g):
            segna('temi/' + rel, 'Skin del registro diversa da gh-pages')
    ok.append(f'File delle skin confrontati: {k}')

    # 3. CSS compatti rigenerati su una copia
    for script in sorted(T.glob('*/compatta.py')):
        skin = script.parent
        with tempfile.TemporaryDirectory() as tmp:
            copia = pathlib.Path(tmp) / skin.name
            shutil.copytree(skin, copia)
            for f in file_di(copia):  # la copia con i ritorni a capo di Linux, come sul sito
                if f.suffix.lower() in TESTO:
                    f.write_bytes(leggi(f))
            r = subprocess.run([sys.executable, str(copia / 'compatta.py')], capture_output=True, text=True)
            if r.returncode:
                errori.append(f'temi/{skin.name}/compatta.py · Non parte: {(r.stderr or r.stdout).strip().splitlines()[-1:]}')
                continue
            rigenerati = 0
            for c in file_di(copia):
                rel = c.relative_to(copia).as_posix()
                orig = skin / rel
                if orig.is_file() and uguali(c, orig):
                    continue
                rigenerati += 1
                segna(f'temi/{skin.name}/{rel}', 'Nel registro non è quello che rigenera compatta.py (rilanciarlo)')
            # i file compatti online devono essere quelli rigenerati
            for c in file_di(copia):
                rel = c.relative_to(copia).as_posix()
                g = G / skin.name / rel
                if rel.endswith('.css') and g.is_file() and not uguali(c, g):
                    segna(f'temi/{skin.name}/{rel}', 'Online non è quello che rigenera compatta.py')
            ok.append(f'temi/{skin.name}/compatta.py rilanciato su una copia: {rigenerati} file diversi')

    # 4. Codice online senza sorgente (solo avviso)
    senza = []
    for g in file_di(sito):
        rel = g.relative_to(sito).as_posix()
        if rel.endswith(CODICE) and not rel.startswith(SENZA_SORGENTE) and not (U / rel).is_file():
            senza.append(rel)
    return errori, avvisi, ok, senza


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--sito', required=True, help='copia del ramo gh-pages di o-fant-a-girrr')
    ap.add_argument('--registro', default=str(pathlib.Path(__file__).resolve().parents[2]))
    ap.add_argument('--md', help='scrive anche un rapporto in Markdown (per il riepilogo del workflow)')
    a = ap.parse_args()
    reg, sito = pathlib.Path(a.registro).resolve(), pathlib.Path(a.sito).resolve()
    if not (sito / 'girrr/index.html').is_file():
        raise SystemExit('Non è una copia di gh-pages (manca girrr/index.html): ' + str(sito))
    errori, avvisi, ok, senza = controlla(reg, sito)

    righe = ['## Guardiano delle sorgenti', '']
    righe += ['ok · ' + x for x in ok]
    righe += ['ERRORE · ' + x for x in errori]
    righe += ['Avviso · ' + x for x in avvisi]
    if senza:
        righe += ['', f'Avviso · {len(senza)} file di codice online senza sorgente in ufficiale/src/sito/ '
                  '(da aggiungere quando si toccano):'] + ['  - ' + x for x in senza]
    righe += ['', 'Esito: ' + ('ROSSO, ' + str(len(errori)) + ' differenze da sistemare' if errori else 'Verde')]
    testo = '\n'.join(righe)
    print(testo)
    if a.md:
        pathlib.Path(a.md).write_text(testo.replace('\n', '  \n') + '\n', encoding='utf-8')
    sys.exit(1 if errori else 0)


if __name__ == '__main__':
    main()
