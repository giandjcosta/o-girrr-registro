#!/usr/bin/env python3
"""Skin «Notte Tropicale» · CSS compatto per il sito (Claude, 2 dicembre 2026; STANDARD.md § 3: un file .css al massimo 60 KB).
Gianluca, 2 dicembre: ogni ritocco alle skin si fa nel sorgente e si rigenera. Il sorgente leggibile è
temi/notte-tropicale/sorgente/notte-tropicale.css (si modifica solo quello); qui si tolgono commenti e spazi e si scrive:
  notte-tropicale.css   (caricato da temi/evento-loader.js: i caratteri e i due pezzi qui sotto, in ordine)
  notte-tropicale-a.css, notte-tropicale-b.css   (le regole, divise a metà senza spezzarne nessuna)
Al contrario dell'Inverno non si toglie nessuna regola: le parti della Notte Tropicale sono tutte vive. Funzioni uguali a
temi/inverno/compatta.py. Equivalenza provata confrontando gli stili calcolati di ogni elemento con il sorgente.
Uso: python3 temi/notte-tropicale/compatta.py   (rieseguibile)
"""
import hashlib,pathlib,re
MORTI=[]
def tok(s):
    s=re.sub(r'/\*.*?\*/','',s,flags=re.S);out=[];i=0;n=len(s)
    def blocco(i):
        items=[]
        while i<n:
            while i<n and s[i] in ' \n\t\r':i+=1
            if i>=n or s[i]=='}':return items,i+1
            j=i;depth=0
            # leggi preludio fino a { o ;
            while j<n and s[j] not in '{;':j+=1
            pre=s[i:j].strip()
            if j<n and s[j]==';':items.append(('at',pre+';'));i=j+1;continue
            if pre.startswith('@media') or pre.startswith('@supports'):
                inner,k=blocco(j+1);items.append(('media',pre,inner));i=k;continue
            # regola o @keyframes/@font-face: prendi fino alla } corrispondente
            k=j+1;d=1
            while k<n and d:
                if s[k]=='{':d+=1
                elif s[k]=='}':d-=1
                k+=1
            items.append(('rule',pre,s[j+1:k-1]));i=k
        return items,i
    return blocco(0)[0]
def morto(sel):
    parti=[p.strip() for p in re.split(r',(?![^()]*\))',sel)]
    vive=[p for p in parti if not any(m in p for m in MORTI)]
    return vive
def mini(t):
    t=re.sub(r'\s+',' ',t);t=re.sub(r'\s*([{};,>])\s*',r'\1',t);t=re.sub(r':\s+',':',t);return t.strip().rstrip(';')
def emit(items):
    o=[]
    for it in items:
        if it[0]=='at':o.append(it[1])
        elif it[0]=='media':
            x=emit(it[2])
            if x:o.append(mini(it[1])+'{'+x+'}')
        else:
            pre,body=it[1],it[2]
            if pre.startswith('@keyframes'):
                if any(m.strip('.') in pre for m in MORTI):continue
                o.append(mini(pre)+'{'+mini(body)+'}');continue
            if pre.startswith('@'):o.append(mini(pre)+'{'+mini(body)+'}');continue
            v=morto(pre)
            if not v:continue
            o.append(mini(','.join(v))+'{'+mini(body)+'}')
    return ''.join(o)
QUI=pathlib.Path(__file__).resolve().parent
s=(QUI/'sorgente/notte-tropicale.css').read_text(encoding='utf-8').replace('\r\n','\n')
imp=re.findall(r"@import url\([^)]*\);",s)
corpo=re.sub(r"@import url\([^)]*\);","",s)
pezzi=[]
for it in tok(corpo):
    x=emit([it])
    if x:pezzi.append(x)
tot=sum(len(x) for x in pezzi);a=[];n=0
for x in pezzi:
    if n<tot/2:a.append(x);n+=len(x)
b=pezzi[len(a):]
TESTA='/* O Girrr · Skin «Notte Tropicale». File generato da temi/notte-tropicale/compatta.py dal sorgente temi/notte-tropicale/sorgente/notte-tropicale.css: non modificarlo a mano. */\n'
(QUI/'notte-tropicale-a.css').write_text(TESTA+''.join(a)+'\n',encoding='utf-8',newline='\n')
(QUI/'notte-tropicale-b.css').write_text(TESTA+''.join(b)+'\n',encoding='utf-8',newline='\n')
va=hashlib.sha256((QUI/'notte-tropicale-a.css').read_bytes()).hexdigest()[:8];vb=hashlib.sha256((QUI/'notte-tropicale-b.css').read_bytes()).hexdigest()[:8]
(QUI/'notte-tropicale.css').write_text('\n'.join(imp)+'\n@import url(notte-tropicale-a.css?v='+va+');\n@import url(notte-tropicale-b.css?v='+vb+');\n'+TESTA,encoding='utf-8',newline='\n')
for f in ('notte-tropicale.css','notte-tropicale-a.css','notte-tropicale-b.css'):
    k=(QUI/f).stat().st_size;print(f,k,'byte');assert k<=60*1024,f+' oltre 60 KB'
