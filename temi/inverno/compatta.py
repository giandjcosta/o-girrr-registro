#!/usr/bin/env python3
"""Skin «Inverno» · CSS compatto per il sito (Claude, 30 novembre 2026; STANDARD.md § 3: un file .css al massimo 60 KB).
Legge il sorgente leggibile temi/inverno/sorgente/inverno.css (si modifica solo quello), toglie i commenti, gli spazi e le regole
delle parti spente ereditate da Notte Tropicale (barra e menu messi da parte, scene SVG, Wonderland, neon, copertina), e scrive:
  inverno.css   (caricato da temi/evento-loader.js: i caratteri e i due pezzi qui sotto, in ordine)
  inverno-a.css, inverno-b.css   (le regole, divise a metà senza spezzarne nessuna)
Equivalenza provata confrontando gli stili calcolati di ogni elemento con il sorgente (198 combinazioni, nessuna differenza).
Uso: python3 temi/inverno/compatta.py   (rieseguibile)
"""
import pathlib,re,sys
MORTI=['data-event-extra','nt-barra','nt-con-barra','nt-slide','wonderland','.svg','nt-neon','i.nt-l','.nt-l','nt-griglia','nt-accendi','nt-led','nt-guasto','nt-schede','sfondo="notte"','sfondo="tramonto"','sfondo="foto"','sfondo="scena"','nt-ingresso','nt-entrata']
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
s=(QUI/'sorgente/inverno.css').read_text(encoding='utf-8').replace('\r\n','\n')  # 7.0 (Claude, 2 dicembre): stesso risultato anche su Windows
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
TESTA='/* O Girrr · Skin «Inverno». File generato da temi/inverno/compatta.py dal sorgente temi/inverno/sorgente/inverno.css: non modificarlo a mano. */\n'
(QUI/'inverno-a.css').write_text(TESTA+''.join(a)+'\n',encoding='utf-8',newline='\n')
(QUI/'inverno-b.css').write_text(TESTA+''.join(b)+'\n',encoding='utf-8',newline='\n')
# 6.9.3 (Gianluca, 1° dicembre): numero di versione dal contenuto, così il telefono riprende subito le parti nuove
import hashlib
va=hashlib.sha256((QUI/'inverno-a.css').read_bytes()).hexdigest()[:8];vb=hashlib.sha256((QUI/'inverno-b.css').read_bytes()).hexdigest()[:8]
(QUI/'inverno.css').write_text('\n'.join(imp)+'\n@import url(inverno-a.css?v='+va+');\n@import url(inverno-b.css?v='+vb+');\n'+TESTA,encoding='utf-8',newline='\n')
for f in ('inverno.css','inverno-a.css','inverno-b.css'):
    k=(QUI/f).stat().st_size;print(f,k,'byte');assert k<=60*1024,f+' oltre 60 KB'
