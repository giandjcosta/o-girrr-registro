#!/usr/bin/env python3
"""Le tre canzoni della skin Inverno per il video della giornata (Claude, 30 novembre 2026; Gianluca: «facciamo una canzone
per l'inverno, una per il Natale ed una per l'anno nuovo»).

Generate qui con numpy e gli strumenti di musica.py, come la musica del video di sempre: nessun servizio a pagamento,
nessun diritto da chiedere. Melodie: Winter originale (La minore); Christmas «Jingle Bells» (J. Pierpont, 1857) e
New Year «Auld Lang Syne» (tradizionale scozzese), entrambe di pubblico dominio, arrangiate qui.
Forma per fai_video.sh: colpo e campanelle nel primo secondo, tema intero, ripresa e finale pieno negli ultimi 9 secondi
(che il video usa per la chiusura). Circa 50 secondi, 128 battiti al minuto.

Uso: python3 rilascio/video/canzoni_feste.py [CARTELLA]   (scrive inverno.mp3, natale.mp3, capodanno.mp3; di base musica/)
"""
import pathlib
import subprocess
import sys
import tempfile
import wave

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import musica as M  # noqa: E402

SR = M.SR
BPM = 128
B = 60 / BPM          # un battito
BAR = 4 * B
rng = np.random.default_rng(11)


def ottone(m, dur, forte=0.26):
    """Voce principale: dente di sega filtrato con attacco morbido e un filo di vibrato (tipo fiati)."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = M.nota(m) * (1 + 0.004 * np.sin(2 * np.pi * 5.5 * t) * np.minimum(1, t / 0.25))
    s = np.zeros(n)
    for h in range(1, 9):
        s += np.sin(2 * np.pi * np.cumsum(f * h) / SR) / h
    s = M.passa_basso(s, 0.22)
    e = np.minimum(1, t / 0.025) * np.minimum(1, (n - np.arange(n)) / (0.05 * SR)) * (0.75 + 0.25 * np.exp(-t / 0.3))
    return forte * s * e


def sonagli(forte=0.05):
    """Sonagli della slitta: rumore acuto con risonanze metalliche, brevissimo."""
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    r = np.diff(np.diff(rng.standard_normal(n + 2)))
    m = sum(np.sin(2 * np.pi * f * t) for f in (5200, 6900, 8300)) / 3
    return forte * (0.5 * r + 0.6 * m) * M.env(n, 0.001, 0.025)


def fuoco(forte=0.5):
    """Fuoco d'artificio: fischio che sale e scoppio."""
    n1, n2 = int(0.7 * SR), int(1.2 * SR)
    t = np.arange(n1) / SR
    fis = np.sin(2 * np.pi * np.cumsum(900 + 2600 * (t / t[-1]) ** 2) / SR) * np.linspace(0, 1, n1) * 0.12
    sc = M.passa_basso(rng.standard_normal(n2), 0.35) * M.env(n2, 0.001, 0.18) + M.piatto(0.5, 1.2)[:n2]
    return forte * np.concatenate([fis, sc])


def suona(buf, t0, melodia, voce=ottone, ottava=0, forte=0.26, campane=True):
    """melodia: lista di (nota MIDI o None, battiti)."""
    t = t0
    for m, d in melodia:
        if m is not None:
            metti(buf, voce(m + ottava, d * B * 0.95, forte), t)
            if campane:
                metti(buf, M.campanella(m + 12 + ottava, 0.08), t)
        t += d * B
    return t


def metti(buf, x, t):
    M.metti(buf, x, t)


def ritmo(buf, t0, battute, accordi, forte=1.0, slitta=False, pieno=True):
    """Batteria, basso e accordi per «battute» battute a partire da t0; accordi: [(basso, [note])] uno per battuta."""
    for k in range(battute):
        tb = t0 + k * BAR
        rad, acc = accordi[k % len(accordi)]
        metti(buf, M.accordo(acc, BAR, 0.09 * forte), tb)
        for b in range(4):
            t = tb + b * B
            metti(buf, M.cassa(0.55 * forte, 0.24), t)
            if pieno and b in (1, 3):
                metti(buf, M.rullante(0.28 * forte), t)
            metti(buf, M.charleston(0.3 * forte), t + B / 2)
            for c in range(2):
                n = int(B / 2 * SR * 0.9)
                metti(buf, M.sega(M.nota(rad + (12 if c else 0)), n, 6) * M.env(n, 0.004, 0.15) * 0.13 * forte, t + c * B / 2)
            if slitta:
                for s in range(4):
                    metti(buf, sonagli(0.05 if s % 2 else 0.08), t + s * B / 4)


def finale(buf, t, accordo, rad, slitta=False, fuochi=False):
    """Colpo, accordo lungo che sfuma e campanelle a scendere."""
    metti(buf, M.colpo(0.9), t)
    metti(buf, M.accordo(accordo + [accordo[0] + 12], 4.5, 0.16, attacco=0.02), t)
    n = int(4.5 * SR)
    metti(buf, M.sega(M.nota(rad), n, 6) * M.env(n, 0.004, 1.4) * 0.25, t)
    for i, m in enumerate(sorted(accordo + [accordo[0] + 12], reverse=True) * 2):
        metti(buf, M.campanella(m + 12, 0.06), t + 0.12 * i)
    if slitta:
        for i in range(16):
            metti(buf, sonagli(0.07 * (1 - i / 16)), t + i * B / 4)
    if fuochi:
        for k, dt in enumerate((0.3, 1.1, 1.8)):
            metti(buf, fuoco(0.35), t + dt - 0.7 + 0.05 * k)


def intro(buf, accordo, slitta=False, fuochi=False):
    metti(buf, M.colpo(1.0), 0.0)
    for i, m in enumerate(accordo + [accordo[0] + 12]):
        metti(buf, M.campanella(m + 12, 0.07), 0.05 + i * B / 2)
    metti(buf, M.accordo(accordo, BAR, 0.12, attacco=0.01), 0.0)
    if slitta:
        for s in range(16):
            metti(buf, sonagli(0.06), s * B / 4)
    if fuochi:
        metti(buf, fuoco(0.4), BAR - 0.75)


# Accordi
G, C, D, Em, Am, F, E, Dm = (43, [59, 62, 67]), (48, [60, 64, 67]), (50, [57, 62, 66]), (40, [59, 64, 67]), (45, [57, 60, 64]), (41, [57, 60, 65]), (40, [56, 59, 64]), (38, [57, 62, 65])
D7 = (50, [57, 60, 66])

# Christmas · Jingle Bells (ritornello, Sol maggiore)
JB = [(71, 1), (71, 1), (71, 2), (71, 1), (71, 1), (71, 2), (71, 1), (74, 1), (67, 1.5), (69, .5), (71, 4),
      (72, 1), (72, 1), (72, 1.5), (72, .5), (72, 1), (71, 1), (71, 1), (71, .5), (71, .5), (71, 1), (69, 1), (69, 1), (71, 1), (69, 2), (74, 2),
      (71, 1), (71, 1), (71, 2), (71, 1), (71, 1), (71, 2), (71, 1), (74, 1), (67, 1.5), (69, .5), (71, 4),
      (72, 1), (72, 1), (72, 1.5), (72, .5), (72, 1), (71, 1), (71, 1), (71, .5), (71, .5), (74, 1), (74, 1), (72, 1), (69, 1), (67, 4)]
JB_ACC = [G, G, G, G, C, G, D7, D, G, G, G, G, C, G, D, G]

# New Year · Auld Lang Syne (strofa e ritornello, Sol maggiore; levare in coda alla battuta d'ingresso)
ALS = [(67, 1.5), (67, .5), (67, 1), (71, 1), (69, 1.5), (67, .5), (69, 1), (71, 1), (67, 1.5), (67, .5), (71, 1), (74, 1), (76, 3), (76, 1),
       (74, 1.5), (71, .5), (71, 1), (67, 1), (69, 1.5), (67, .5), (69, 1), (71, 1), (67, 1.5), (64, .5), (64, 1), (62, 1), (67, 3), (76, 1),
       (74, 1.5), (71, .5), (71, 1), (67, 1), (69, 1.5), (67, .5), (69, 1), (76, 1), (74, 1.5), (71, .5), (71, 1), (74, 1), (76, 3), (79, 1),
       (74, 1.5), (71, .5), (71, 1), (67, 1), (69, 1.5), (67, .5), (69, 1), (71, 1), (67, 1.5), (64, .5), (64, 1), (62, 1), (67, 4)]
ALS_ACC = [G, D, G, C, G, D, Em, (43, [59, 62, 67])] * 2

# Winter · tema originale (La minore)
WI = [(76, 1.5), (74, .5), (72, 1), (71, 1), (69, 2), (72, 1), (76, 1), (77, 1), (76, 1), (74, 1), (72, 1), (71, 4),
      (72, 1), (71, 1), (69, 1), (67, 1), (69, 2), (64, 1), (69, 1), (71, 1), (72, 1), (74, 1), (71, 1), (76, 4),
      (76, 1.5), (74, .5), (72, 1), (71, 1), (69, 2), (72, 1), (76, 1), (81, 1), (79, 1), (77, 1), (76, 1), (74, 4),
      (72, 1), (74, 1), (76, 1), (72, 1), (74, 1), (71, 1), (68, 1), (71, 1), (69, 4), (None, 4)]
WI_ACC = [Am, F, Dm, E, F, Am, Dm, E, Am, F, (43, [59, 62, 67]), (48, [60, 64, 67]), F, Dm, E, Am]

CANZONI = {
    'inverno': dict(mel=WI, acc=WI_ACC, slitta=True, fuochi=False, fin=Am),
    'natale': dict(mel=JB, acc=JB_ACC, slitta=True, fuochi=False, fin=G),
    'capodanno': dict(mel=ALS, acc=ALS_ACC, slitta=False, fuochi=True, fin=G),
}


def componi(nome):
    c = CANZONI[nome]
    battute = 16
    durata = BAR * (1 + battute + 8) + 5
    buf = np.zeros(int(durata * SR))
    rad, acc = c['acc'][0]
    intro(buf, acc, c['slitta'], c['fuochi'])
    t0 = BAR
    ritmo(buf, t0, battute, c['acc'], slitta=c['slitta'])
    suona(buf, t0, c['mel'])
    # ripresa: le ultime 8 battute del tema un'ottava sopra, poi il finale
    t1 = t0 + battute * BAR
    metti(buf, M.fruscio(0.5), t1 - 0.5)
    seconda = []
    battiti = 0.0
    for m, d in c['mel']:
        if battiti >= 32:
            seconda.append((m, d))
        battiti += d
    ritmo(buf, t1, 7, c['acc'][8:], forte=1.05, slitta=c['slitta'])
    suona(buf, t1, [x for x in seconda][:-1], ottava=12 if nome != 'capodanno' else 0, forte=0.22)
    if c['fuochi']:
        for k in range(0, 7, 2):
            metti(buf, fuoco(0.22), t1 + k * BAR + BAR - 0.7)
    finale(buf, t1 + 7 * BAR, c['fin'][1], c['fin'][0], c['slitta'], c['fuochi'])
    # mix: compressione morbida e normalizzazione
    buf = np.tanh(buf * 1.1) / np.tanh(1.1)
    buf /= max(1e-9, np.abs(buf).max()) / 0.74
    fine = int((t1 + 7 * BAR + 4.6) * SR)
    return buf[:fine]


def scrivi(buf, uscita):
    sx = buf
    dx = np.concatenate([np.zeros(int(0.012 * SR)), buf])[:len(buf)]  # un filo di larghezza stereo
    st = (np.stack([sx * 0.98 + dx * 0.02, dx * 0.98 + sx * 0.02], 1) * 32000).astype(np.int16)
    with tempfile.NamedTemporaryFile(suffix='.wav') as w:
        with wave.open(w.name, 'wb') as f:
            f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes(st.tobytes())
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', w.name, '-codec:a', 'libmp3lame', '-b:a', '192k', str(uscita)], check=True)


def main(argv):
    cartella = pathlib.Path(argv[0]) if argv else pathlib.Path(__file__).resolve().parent / 'musica'
    cartella.mkdir(parents=True, exist_ok=True)
    for nome in CANZONI:
        b = componi(nome)
        scrivi(b, cartella / (nome + '.mp3'))
        print(nome + '.mp3', '%.1f s' % (len(b) / SR))


if __name__ == '__main__':
    main(sys.argv[1:])
