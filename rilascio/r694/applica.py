#!/usr/bin/env python3
"""6.9.4 · Tabellone e Le squadre (Claude, 1° dicembre 2026; decisioni di Gianluca dello stesso giorno).

1. Classifica: il nome della squadra apre «Le squadre» su quella squadra («quando premi la squadra in classifica questa ti manda
   alla pagina della squadra»). Niente icone del grafico («non ti ho mai detto di mettere quei piccoli grafici»): il grafico della
   propria squadra resta aperto sotto la classifica come prima.
2. Risultati: il nome torna testo semplice, com'era prima della 6.9 («su Risultati è solo per vedere»).
3. Le squadre: l'attributo data-chip="squadre" delle schede ovali della 6.9.1 anche dove manca (Lab e sorgenti); le regole
   della skin stanno in temi/inverno/sorgente/inverno.css.
Lega e Stadio. Su una copia di gh-pages, su lab/integrata-62 o su ufficiale/src/sito. Rieseguibile: la seconda volta
«File cambiati: 0». Uso: python3 rilascio/r694/applica.py CARTELLA
"""
import pathlib, sys

# Classifica: com'era (pulsante del grafico) → collegamento a «Le squadre»
A = ("<button class=\"clubgraph\" data-plot=\"'+encodeURIComponent(x.n)+'\" type=\"button\" aria-label=\"Apri il grafico di '+esc(x.n)+'\">"
     "'+esc(cap(x.n))+'</button>")
B = "<a class=\"sqlink\" href=\"squadre.html#'+encodeURIComponent(x.n)+'\" style=\"color:inherit;text-decoration:none\">'+esc(cap(x.n))+'</a>"
# Prova scartata da Gianluca (icona del grafico accanto al nome): se c'è, si toglie
B_ICONA = (B + "<button class=\"clubgraph grafico-ico\" data-plot=\"'+encodeURIComponent(x.n)+'\" type=\"button\" aria-label=\"Apri il grafico di '+esc(x.n)+'\" title=\"Andamento\">"
           "<svg viewBox=\"0 0 16 16\" width=\"13\" height=\"13\" aria-hidden=\"true\"><path d=\"M1 13l4-5 3 3 6-8\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg></button>")
CSS_ICONA = (".grafico-ico{display:inline-flex;align-items:center;justify-content:center;width:26px;height:26px;margin-left:4px;padding:0;vertical-align:middle;opacity:.7;border-radius:999px}"
             ".grafico-ico:hover,.grafico-ico:focus-visible{opacity:1}/* 6.9.4: icona del grafico accanto al nome */")
# Risultati: dal collegamento della 6.9 al testo semplice
RIS = [("<a class=\"sqlink\" href=\"squadre.html#'+encodeURIComponent(casa)+'\" style=\"color:inherit;text-decoration:none\">'+esc(cap(casa))+'</a>", "<span>'+esc(cap(casa))+'</span>"),
       ("<a class=\"sqlink\" href=\"squadre.html#'+encodeURIComponent(fuori)+'\" style=\"color:inherit;text-decoration:none\">'+esc(cap(fuori))+'</a>", "<span>'+esc(cap(fuori))+'</span>")]
CHIP = ('<div class="chips" id="chips"></div>', '<div class="chips" id="chips" data-chip="squadre"></div>')


def main(argv):
    if len(argv) != 1:
        raise SystemExit(__doc__)
    s = pathlib.Path(argv[0]).resolve(); c = 0
    for rel in ('girrr/tabellone.html', 'stadio/girrr/tabellone.html'):
        p = s / rel; t = p.read_text(encoding='utf-8'); prima = t
        for a, b in RIS + [(B_ICONA, B), (CSS_ICONA, '')]:
            t = t.replace(a, b)
        if B not in t:
            if t.count(A) != 1:
                raise SystemExit(rel + ': nome della classifica non trovato una volta sola')
            t = t.replace(A, B)
        if t != prima:
            p.write_text(t, encoding='utf-8'); c += 1
    for rel in ('girrr/squadre.html', 'stadio/girrr/squadre.html'):
        p = s / rel
        if not p.exists():
            continue
        t = p.read_text(encoding='utf-8')
        if CHIP[1] not in t and t.count(CHIP[0]) == 1:
            p.write_text(t.replace(*CHIP), encoding='utf-8'); c += 1
    print('File cambiati:', c)


if __name__ == '__main__':
    main(sys.argv[1:])
