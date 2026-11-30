#!/usr/bin/env python3
"""Release su GitHub per una versione del sito (Claude, 30 novembre 2026; proposta accettata da Gianluca il 30 novembre).

Crea nel repository del sito (giandjcosta/o-fant-a-girrr) il tag vX.Y sul commit di gh-pages del rilascio e la release con
titolo, messaggio e changelog presi da versioni.json: lo stesso testo della pagina Versioni dell'app, nessuna scrittura in più.
Rieseguibile: se la release c'è già non fa niente. Senza --vai mostra soltanto il testo.
Uso: python3 rilascio/versioni/release_github.py --v 6.8 --commit 131e06f [--file versioni.json] [--vai]
"""
import argparse, json, pathlib, subprocess, sys

R = pathlib.Path(__file__).resolve().parents[2]
REPO = 'giandjcosta/o-fant-a-girrr'


def gh(*a, ingresso=None):
    p = subprocess.run(['gh', 'api', *a], input=ingresso, capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def testo(v):
    righe = [v['messaggio'], '', '## Novità']
    for n in v.get('novita', []):
        righe.append('### ' + n['area'])
        righe += ['- ' + x for x in n['voci']]
    righe += ['', 'Tipo: aggiornamento ' + {'minore': 'minore (correzione)', 'medio': 'medio', 'grande': 'grande'}.get(v.get('tipo'), v.get('tipo', '')) + ' · Data: ' + v['data']]
    return '\n'.join(righe)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--v', required=True); ap.add_argument('--commit', required=True)
    ap.add_argument('--file', default=str(R / 'ufficiale/src/sito/versioni.json')); ap.add_argument('--vai', action='store_true')
    a = ap.parse_args()
    vv = [x for x in json.loads(pathlib.Path(a.file).read_text(encoding='utf-8'))['versioni'] if x['v'] == a.v]
    if not vv:
        sys.exit('Versione ' + a.v + ' non trovata in ' + a.file)
    v, tag = vv[0], 'v' + a.v
    corpo = {'tag_name': tag, 'target_commitish': a.commit, 'name': 'O Girrr ' + a.v + ' · ' + v['titolo'], 'body': testo(v),
             'make_latest': 'true' if a.v == json.loads(pathlib.Path(a.file).read_text(encoding='utf-8'))['versioni'][0]['v'] else 'false'}
    if not a.vai:
        print(corpo['name'] + '\n' + corpo['body']); return
    rc, out, _ = gh('repos/' + REPO + '/releases/tags/' + tag)
    if rc == 0:
        print('Release', tag, 'già presente:', json.loads(out)['html_url']); return
    rc, out, _ = gh('repos/' + REPO + '/commits/' + a.commit, '--jq', '.sha')
    if rc != 0:
        sys.exit('Commit ' + a.commit + ' non trovato nel sito')
    corpo['target_commitish'] = out.strip()
    rc, out, err = gh('-X', 'POST', 'repos/' + REPO + '/releases', '--input', '-', ingresso=json.dumps(corpo))
    if rc != 0:
        sys.exit('GitHub non ha creato la release: ' + err[:300])
    print('Creata', tag, json.loads(out)['html_url'])


if __name__ == '__main__':
    main()
