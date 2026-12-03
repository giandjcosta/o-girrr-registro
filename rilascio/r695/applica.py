#!/usr/bin/env python3
"""6.9.5 · Home: «La tua lega, oggi» e il Giornale più in alto (Claude, 2 dicembre 2026; decisioni di Gianluca del 1° e 2 dicembre).

1. «La tua lega, oggi»: prima il titolo, poi le notifiche (segnalazione di Gianluca del 1° dicembre; dalla 5.5 la barra delle
   notifiche stava sopra il titolo). Un file solo, girrr/v55/ui.js, usato da Lega e Stadio; ?v=695 nelle 14 pagine che lo caricano.
2. Skin Inverno, ordine della Home (Gianluca, 2 dicembre): titolo, avviso della versione, Leghe Fantacalcio, «La tua lega, oggi»,
   la tua squadra, Giornale, ultima giornata, «Tutto il Girrr», Curva, il resto come prima. La modifica è nel sorgente
   temi/inverno/sorgente/inverno.css; qui si copiano i tre CSS compatti rigenerati da temi/inverno/compatta.py (il numero di
   versione negli import cambia da solo con il contenuto).
3. Stesso ordine nella skin Notte Tropicale (Gianluca, 2 dicembre: «giusto per avere uno standard», anche se non si usa più).
   Da qui anche la Notte Tropicale ha il sorgente (temi/notte-tropicale/sorgente/notte-tropicale.css) e compatta.py, come
   l'Inverno: sul sito vanno notte-tropicale.css (solo gli import) e notte-tropicale-a.css e -b.css, sotto i 60 KB ciascuno.
4. Tabellone, Classifica (Gianluca, 3 dicembre): dalla 6.9.4 i nomi sono link a «Le squadre» e il sottolineato al passaggio
   del mouse si era perso. Ora su PC e TV una linea si disegna da sinistra a destra sotto il nome, in modo fluido (velocità
   --girrr-cambio, ferma con «riduci movimento»); con la tastiera o il telecomando la stessa linea al focus.
5. Campo, skin Inverno e Notte Tropicale (Gianluca, 3 dicembre): la tua partita ha di nuovo il bordo oro anche quando non è
   aperta (la skin lo copriva). Modifica nei sorgenti temi/*/sorgente/*.css, qui si copiano i CSS compatti rigenerati.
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
TAB_A = '.clubgraph:hover,.clubgraph:focus-visible{color:var(--hi);text-decoration:underline;text-decoration-color:var(--hi)}'
TAB_B = TAB_A + ('/* 6.9.5 (Gianluca, 3 dicembre): nome della squadra in classifica, linea che si disegna da sinistra a destra */'
                 '.sqlink{background:linear-gradient(var(--hi),var(--hi)) 0 100%/0 2px no-repeat;padding-bottom:1px;'
                 'transition:background-size var(--girrr-cambio,.32s) var(--girrr-curva,ease),color var(--girrr-cambio,.32s) ease}'
                 '@media (hover:hover) and (pointer:fine){.sqlink:hover{background-size:100% 2px;color:var(--hi)!important}}'
                 '.sqlink:focus-visible{background-size:100% 2px;color:var(--hi)!important}'
                 '@media (prefers-reduced-motion:reduce){.sqlink{transition:none}}')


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
    # 4. Tabellone: linea fluida sotto il nome della squadra
    for rel in ('girrr/tabellone.html', 'stadio/girrr/tabellone.html'):
        p = s / rel
        if not p.exists():
            continue
        t = p.read_text(encoding='utf-8')
        if TAB_B not in t:
            if t.count(TAB_A) != 1:
                raise SystemExit(rel + ': regola .clubgraph:hover non trovata una volta sola (file cambiato?)')
            t = t.replace(TAB_A, TAB_B)
        c += scrivi(p, t)
    # 2. CSS compatti della skin Inverno, rigenerati dal sorgente
    subprocess.run([sys.executable, str(R / 'temi/inverno/compatta.py')], check=True, capture_output=True)
    dest = s / 'temi/inverno'
    if dest.is_dir():
        for f in CSS:
            nuovo = (R / 'temi/inverno' / f).read_bytes()
            if not (dest / f).exists() or (dest / f).read_bytes() != nuovo:
                (dest / f).write_bytes(nuovo); c += 1
    subprocess.run([sys.executable, str(R / 'temi/notte-tropicale/compatta.py')], check=True, capture_output=True)
    dnt = s / 'temi/notte-tropicale'
    if dnt.is_dir():
        for f in ('notte-tropicale.css', 'notte-tropicale-a.css', 'notte-tropicale-b.css'):
            nuovo = (R / 'temi/notte-tropicale' / f).read_bytes()
            if not (dnt / f).exists() or (dnt / f).read_bytes() != nuovo:
                (dnt / f).write_bytes(nuovo); c += 1
    print('File cambiati:', c)


if __name__ == '__main__':
    main(sys.argv[1:])
