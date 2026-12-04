#!/usr/bin/env python3
"""Dati di Girrr Riavvolto (Claude, 4 dicembre 2026).

Legge i file pubblicati del sito (giro-di-boa.json, lab-dati.json, formazioni.json, data.json)
e scrive lab/riavvolto/dati.json con i numeri della stagione «fin qui» e quelli di ogni squadra.
Uso: python3 lab/riavvolto/genera.py [--sito URL_O_CARTELLA]   (predefinito: il sito pubblicato)
I testi della Curva e i «tipi di allenatore» sono scritti a mano in index.html: dopo una nuova
giornata vanno ricontrollati.
"""
import argparse
import collections
import json
import os
import sys
import urllib.request

SITO = 'https://giandjcosta.github.io/o-fant-a-girrr/'
QUI = os.path.dirname(os.path.abspath(__file__))


def leggi(base, nome):
    if base.startswith('http'):
        with urllib.request.urlopen(base + nome, timeout=30) as r:
            return json.load(r)
    with open(os.path.join(base, nome), encoding='utf-8') as f:
        return json.load(f)


def partita(p):
    return {k: p[k] for k in ('giornata', 'competizione', 'squadra_casa', 'squadra_trasferta', 'risultato', 'fantapunti', 'fantapunti_avversario', 'esito', 'avversario')}


def genera(base):
    gdb = leggi(base, 'girrr/dati/giro-di-boa.json')['periodi']['finora']
    lab = leggi(base, 'girrr/dati/lab-dati.json')
    form = leggi(base, 'formazioni.json')
    data = leggi(base, 'data.json')
    nomi = data['P']
    alla = gdb['alla_giornata']
    squadre = gdb['squadre']
    classifica = [(r['squadra'], r['punti']) for r in gdb['classifica']]

    # Tutte le partite una volta sola (dal punto di vista della squadra di casa).
    tutte = []
    for t, v in squadre.items():
        for p in v['partite']:
            if p['casa']:
                tutte.append(dict(partita(p), squadra=t))
    gol = sum(sum(map(int, p['risultato'].split('-'))) for p in tutte)
    camp = [p for p in tutte if p['competizione'] == 'campionato']
    margine = lambda p: abs(int(p['risultato'].split('-')[0]) - int(p['risultato'].split('-')[1]))
    goleade = sorted(tutte, key=lambda p: (-margine(p), -sum(map(int, p['risultato'].split('-')))))[:3]

    # Punteggi singoli (Fantapunti, livello tecnico): il più alto e il più basso.
    punteggi = []
    for t, v in squadre.items():
        for p in v['partite']:
            punteggi.append({'squadra': t, 'fantapunti': p['fantapunti'], 'giornata': p['giornata'], 'competizione': p['competizione'],
                             'risultato': p['risultato'], 'casa': p['squadra_casa'], 'trasferta': p['squadra_trasferta']})
    punteggi.sort(key=lambda x: x['fantapunti'])

    # Premi di giornata: miglior punteggio e Cucchiaio di legno.
    premi = collections.defaultdict(lambda: {'migliore': [], 'cucchiaio': []})
    for g in lab.get('aw', []):
        if g['n'] > alla:
            continue
        premi[g['mvp'][0]]['migliore'].append(g['n'])
        premi[g['flop'][0]]['cucchiaio'].append(g['n'])

    # Giocatore top: Fantapunti portati da chi ha giocato per la squadra (formazioni conservate).
    turni = sorted(int(r) for r in form.get('fv', {}))
    portati = collections.defaultdict(collections.Counter)
    presenze = collections.defaultdict(collections.Counter)
    for r in map(str, turni):
        fv = form['fv'][r]
        for t, f in form.get(r, {}).items():
            for pid in f.get('tit', []) + f.get('pan', []):
                if str(pid) in fv:
                    portati[t][pid] += fv[str(pid)]
                    presenze[t][pid] += 1
    prima_sa = min((p['serie_a'] for v in squadre.values() for p in v['partite']), default=None)
    formazioni_da = min(turni) if turni else None

    medie = sorted(((v['numeri']['media'], t) for t, v in squadre.items()), reverse=True)
    derby_tot = {}
    for t, v in squadre.items():
        for p in v['derby']['partite']:
            chiave = (p['giornata'], p['competizione'], p['squadra_casa'], p['squadra_trasferta'])
            derby_tot[chiave] = p['risultato']

    out = {
        'alla_giornata': alla,
        'formazione_mancante': formazioni_da is not None and prima_sa is not None and formazioni_da > prima_sa,
        'generale': {
            'giornate': gdb['giornate_giocate'], 'partite': len(camp), 'partite_tutte': len(tutte), 'gol': gdb['campionato']['gol'],
            'gol_tutte': gol, 'pareggi': sum(1 for p in camp if p['esito'] == 'N'),
            'classifica': classifica, 'capolista': gdb['campionato']['capolista'],
            'attacco': gdb['campionato']['primati']['attacco'], 'difesa': gdb['campionato']['primati']['difesa'],
            'goleade': goleade, 'piu_alto': punteggi[-1], 'piu_basso': punteggi[0],
            'derby': {'giocati': len(derby_tot), 'gol': sum(sum(map(int, r.split('-'))) for r in derby_tot.values())},
        },
        'squadre': {},
    }
    pos = {t: i + 1 for i, (t, _) in enumerate(classifica)}
    for t, v in squadre.items():
        d = v['derby']
        top = [{'nome': nomi.get(str(pid), {}).get('n', '?'), 'ruolo': nomi.get(str(pid), {}).get('r', ''),
                'fantapunti': round(fp, 1), 'presenze': presenze[t][pid]} for pid, fp in portati[t].most_common(3)]
        out['squadre'][t] = {
            'posizione': pos[t], 'punti': v['bilancio']['punti'], 'bilancio': v['bilancio'], 'coppa': {k: v['coppa'][k] for k in ('giocate', 'vittorie', 'pareggi', 'sconfitte', 'gol_fatti', 'gol_subiti', 'punti')},
            'vittoria_piu_larga': v['vittoria_piu_larga']['partita'] and partita(v['vittoria_piu_larga']['partita']),
            'sconfitta_piu_pesante': v['sconfitta_piu_pesante']['partita'] and partita(v['sconfitta_piu_pesante']['partita']),
            'serie': v['serie'],
            'derby': {k: d[k] for k in ('giocate', 'vittorie', 'pareggi', 'sconfitte', 'gol_fatti', 'gol_subiti')},
            'media': v['numeri']['media'], 'media_posto': [t2 for _, t2 in medie].index(t) + 1,
            'migliore': premi[t]['migliore'], 'cucchiaio': premi[t]['cucchiaio'],
            'giocatori': top,
        }
    return out


def prova(d):
    """Controlli di coerenza: se uno salta, il file non si scrive."""
    g = d['generale']
    assert g['giornate'] == d['alla_giornata'] > 0
    assert len(g['classifica']) == len(d['squadre']) and g['capolista'] == g['classifica'][0][0]
    assert sum(s['bilancio']['vittorie'] + s['bilancio']['pareggi'] + s['bilancio']['sconfitte'] for s in d['squadre'].values()) == 2 * g['partite']
    assert sum(s['bilancio']['gol_fatti'] for s in d['squadre'].values()) == g['gol']
    assert sum(len(s['migliore']) for s in d['squadre'].values()) <= d['alla_giornata']
    for t, s in d['squadre'].items():
        assert s['punti'] == 3 * s['bilancio']['vittorie'] + s['bilancio']['pareggi'], t
        assert s['giocatori'], t


if __name__ == '__main__':
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument('--sito', default=SITO, help='URL o cartella di gh-pages del sito')
    a.add_argument('--esci', default=os.path.join(QUI, 'dati.json'))
    x = a.parse_args()
    base = x.sito if x.sito.startswith('http') else os.path.abspath(x.sito) + os.sep
    if base.startswith('http') and not base.endswith('/'):
        base += '/'
    d = genera(base)
    prova(d)
    with open(x.esci, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print(f"Scritto {x.esci}: fino alla {d['alla_giornata']}ª giornata, {len(d['squadre'])} squadre", file=sys.stderr)
