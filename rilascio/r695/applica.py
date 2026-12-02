#!/usr/bin/env python3
"""6.9.5 · Home: «La tua lega, oggi» e il Giornale più in alto (Claude, 2 dicembre 2026; decisioni di Gianluca del 1° e 2 dicembre).

1. «La tua lega, oggi»: prima il titolo, poi le notifiche (segnalazione di Gianluca del 1° dicembre; dalla 5.5 la barra delle
   notifiche stava sopra il titolo). Un file solo, girrr/v55/ui.js, usato da Lega e Stadio; ?v=695 nelle 14 pagine che lo caricano.
2. Skin Inverno, ordine della Home (Gianluca, 2 dicembre): titolo, avviso della versione, Leghe Fantacalcio, «La tua lega, oggi»,
   la tua squadra, Giornale, ultima giornata, «Tutto il Girrr», Curva, il resto come prima. La modifica è nel sorgente
   temi/inverno/sorgente/inverno.css; qui si copiano i tre CSS compatti rigenerati da temi/inverno/compatta.py (il numero di
   versione negli import cambia da solo con il contenuto).
3. Stesso ordine nella skin Notte Tropicale (Gianluca, 2 dicembre: «giusto per avere uno standard», anche se non si usa più);
   la skin non ha un sorgente a parte: il file è temi/notte-tropicale/notte-tropicale.css, copiato così com'è.
Su una copia di gh-pages, su lab/integrata-62 o su ufficiale/src/sito. Rieseguibile: la seconda volta «File cambiati: 0».
Uso: python3 rilascio/r695/applica.py CARTELLA
Tornare indietro: git revert del commit su gh-pages.
"""
import pathlib, subprocess, sys

R = pathlib.Path(__file__).resolve().parents[2]
UI_A = 'dashboard.append(summary,body);panel.append(dashboard);'
UI_B = ('dashboard.append(summary,body);panel.append(dashboard,live);'
        '   /* 6.9.5 (Gianluca, 1° dicembre): prima il titolo «La tua lega, oggi», poi le notifiche */')
PAGINE = [g + '/' + p for g in ('girrr', 'stadio/girrr')
          for p in ('index.html', 'app.html', 'campo.html', 'curva.html', 'notifiche.html', 'tabellone.html', 'versioni.html')]
CSS = ('inverno.css', 'inverno-a.css', 'inverno-b.css')


def scrivi(p, t):
    if p.read_text(encoding='utf-8') != t:
        p.write_text(t, encoding='utf-8')
        return 1
    return 0


def main(argv):
    if len(argv) != 1:
        raise SystemExit(__doc__)
    s = pathlib.Path(argv[0]).resolve(); c = 0
    # 1. Titolo sopra le notifiche
    ui = s / 'girrr/v55/ui.js'; t = ui.read_text(encoding='utf-8')
    if UI_B not in t:
        if t.count(UI_A) != 1:
            raise SystemExit('girrr/v55/ui.js: riga del riepilogo non trovata una volta sola (file cambiato?)')
        t = t.replace(UI_A, UI_B)
    c += scrivi(ui, t)
    for rel in PAGINE:
        p = s / rel
        if not p.exists():
            continue
        t = p.read_text(encoding='utf-8')
        if 'v55/ui.js?v=695' not in t:
            if t.count('v55/ui.js?v=69"') != 1:
                raise SystemExit(rel + ': v55/ui.js?v=69 non trovato una volta sola')
            t = t.replace('v55/ui.js?v=69"', 'v55/ui.js?v=695"')
        c += scrivi(p, t)
    # 2. CSS compatti della skin Inverno, rigenerati dal sorgente
    subprocess.run([sys.executable, str(R / 'temi/inverno/compatta.py')], check=True, capture_output=True)
    dest = s / 'temi/inverno'
    if dest.is_dir():
        for f in CSS:
            nuovo = (R / 'temi/inverno' / f).read_bytes()
            if not (dest / f).exists() or (dest / f).read_bytes() != nuovo:
                (dest / f).write_bytes(nuovo); c += 1
    nt = s / 'temi/notte-tropicale/notte-tropicale.css'
    if nt.exists():
        nuovo = (R / 'temi/notte-tropicale/notte-tropicale.css').read_bytes()
        if nt.read_bytes() != nuovo:
            nt.write_bytes(nuovo); c += 1
    print('File cambiati:', c)


if __name__ == '__main__':
    main(sys.argv[1:])
