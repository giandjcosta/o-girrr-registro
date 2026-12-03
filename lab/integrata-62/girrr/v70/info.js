/* O Girrr · La «i» di ogni pagina (7.0, Claude, 3 dicembre 2026). Un cerchio fisso in basso a sinistra apre una scheda
   breve: a cosa serve la pagina e cosa si può fare. La carica temi/evento-loader.js in tutte le pagine; pagine senza testo: niente «i» (la Curva ha già la sua nell'intestazione).
   Testi di Grok (proposte/v70/testi/testi-finali.md, PR #179), Squadre e Statistiche di Claude. Lega rossa e dritta, Stadio oro e arrotondato. */
(function(){
 if(window.GIRRR_INFO)return;window.GIRRR_INFO=true;
 var TESTI={
  'index':['La tua lega, oggi','Il punto di partenza: squadra, prossimo turno, novità e collegamenti a tutte le sezioni. Scegli la squadra in alto e muoviti dai riquadri.'],
  'tabellone':['Risultati e classifiche','Campionato e Champions Cup giornata per giornata. Scorri con le frecce, tocca una partita e cambia contesto con l\'interruttore.'],
  'campo':['Il centro della giornata','Elenco delle partite della giornata scelta. Scorri in orizzontale, tocca per i dettagli e passa tra grafica Lega e Stadio.'],
  'giornale':['O Giornale del Girrr','L\'archivio dei numeri della stagione. Scegli il numero dall\'elenco e aprilo o scaricalo.'],
  'albo':['Storia e record della Lega','Era dei Titani, stagioni, Derby e record. Scorri le sezioni storiche e consulta i confronti conservati.'],
  'derby':['I Derby della lega','Elenco dei Derby e delle rivalità tra le squadre. Scorri le coppie e tocca per i dettagli.'],
  'rivalita':['Rivalità e confronti','Le rivalità della lega con i confronti tra le squadre. Consulta le coppie e i risultati storici.'],
  'squadre':['Le squadre','Rosa, risultati e forma di ogni squadra della lega. Ci arrivi anche dal Tabellone, con «Le squadre».'],
  'statistiche':['Statistiche della lega','I numeri della stagione: record, migliori e peggiori, squadra per squadra.'],
  'totogirrr':['Totogirrr','Il gioco di pronostici della lega. Scegli l\'esito delle partite e confronta i risultati con la giornata.'],
  'notifiche':['Centro notifiche','Novità di partite, classifica, Curva e altre sezioni. Leggi l\'elenco e segna come lette.'],
  'versioni':['Versioni dell\'app','Elenco delle versioni con messaggio e changelog. Scorri dalla più recente e leggi le novità di ogni rilascio.']
 };
 /* Menu unico delle Regole: le regole stanno nel Tabellone (cinque parti) e nel Totogirrr; ogni voce apre la sua. */
 var REGOLE=[['tabellone.html#regole-punti','Punti e classifica'],['tabellone.html#regole-gol','I gol'],['tabellone.html#regole-colonne','Le colonne'],
  ['tabellone.html#regole-champions','Champions Cup'],['tabellone.html#regole-derby','Derby e sfide'],['totogirrr.html#regole','Totogirrr']];
 function apriRegole(){
  var h=location.hash.slice(1);if(!/^regole/.test(h))return;
  var tit={'regole-punti':'Punti e classifica','regole-gol':'I gol','regole-colonne':'Le colonne','regole-champions':'Champions Cup','regole-derby':'Derby e sfide'}[h];
  var fatto=function(el){if(!el)return false;el.style.scrollMarginTop='16px';el.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'});return true};
  var prova=0,giro=function(){
   var det=document.querySelector('details.reg');
   if(det&&tit){det.open=true;var h4=[].filter.call(det.querySelectorAll('h4'),function(x){return x.textContent.trim()===tit})[0];if(fatto(h4||det))return}
   var tb=document.querySelector('button[data-tab="regole"]');if(h==='regole'&&tb){tb.click();if(fatto(document.querySelector('.regole')||tb))return}
   if(++prova<20){setTimeout(giro,250);return} /* le pagine disegnano dopo aver letto i dati */
   /* Totogirrr: le schede compaiono solo dopo l'ingresso con il codice della squadra; allora si apre «Regole» */
   if(h==='regole'){var mo=new MutationObserver(function(){var t=document.querySelector('button[data-tab="regole"]');if(t){mo.disconnect();t.click();fatto(document.querySelector('.regole')||t)}});mo.observe(document.body,{childList:true,subtree:true})}
  };giro();
 }
 if(document.readyState==='complete')apriRegole();else addEventListener('load',apriRegole,{once:true});
 addEventListener('hashchange',apriRegole);
 var m=location.pathname.match(/\/girrr\/([a-z]+)\.html$/)||(/\/girrr\/$/.test(location.pathname)?[0,'index']:null);
 var t=m&&TESTI[m[1]];if(!t)return;
 var stadio=/\/stadio\//.test(location.pathname);
 var acc=stadio?'var(--girrr-oro,#ffd166)':'var(--girrr-rosso,#d62839)';
 var css='.gi-b{position:fixed;left:12px;bottom:calc(env(safe-area-inset-bottom,0px) + 12px);z-index:55;width:36px;height:36px;border-radius:50%;border:1px solid var(--girrr-linea,rgba(255,255,255,.18));background:rgba(20,29,61,.88);color:var(--girrr-testo,#fbf6ec);font:italic 700 18px Georgia,serif;cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,.3)}'
 +'.gi-b::after{content:"";position:absolute;inset:-5px}' /* area di tocco 46 px */
 +'.gi-b:focus-visible{outline:2px solid '+acc+';outline-offset:2px}'
 +'.gi{border:0;padding:0;margin:auto auto 16px;width:min(420px,calc(100% - 32px));background:var(--girrr-navy,#1d2a52);color:var(--girrr-testo,#fbf6ec);border-radius:'+(stadio?'var(--girrr-angolo-stadio,12px)':'var(--girrr-angolo-lega,4px 14px 14px 4px)')+';box-shadow:0 10px 32px rgba(0,0,0,.45);font-family:var(--girrr-font-testo,Inter,system-ui,sans-serif)}'
 +'.gi::backdrop{background:rgba(10,14,32,.6)}'
 +'.gi[open]{animation:giin var(--girrr-tendina,.48s) var(--girrr-curva,ease) both}.gi[open]::backdrop{animation:givelo var(--girrr-tendina,.48s) ease both}'
 +'@keyframes giin{from{opacity:0;transform:translateY(16px)}}@keyframes givelo{from{opacity:0}}'
 +'@media (prefers-reduced-motion:reduce){.gi[open],.gi[open]::backdrop{animation:none}}'
 +'.gi-in{position:relative;padding:16px 16px 16px 22px}.gi-in::before{content:"";position:absolute;left:0;top:0;bottom:0;width:'+(stadio?'5px':'8px')+';background:'+acc+';border-radius:inherit}'
 +'.gi h2{margin:0 0 6px;font:'+(stadio?'400 24px var(--girrr-font-stadio,Lobster,cursive);color:'+acc:'800 18px var(--girrr-font-testo,Inter,sans-serif)')+'}'
 +'.gi p{margin:0 0 14px;font-size:14px;line-height:1.45;color:var(--girrr-azzurro-chiaro,#bfe3ff)}'
 +'.gi button{min-height:44px;padding:0 20px;border:0;border-radius:999px;background:'+acc+';color:'+(stadio?'#1d2a52':'var(--girrr-testo,#fbf6ec)')+';font:800 14px var(--girrr-font-testo,Inter,sans-serif);cursor:pointer}'
 +'.gi h3{margin:0 0 8px;font:800 12px var(--girrr-font-testo,Inter,sans-serif);letter-spacing:.06em;text-transform:uppercase;color:var(--girrr-testo,#fbf6ec)}'
 +'.gi ul{list-style:none;margin:0 0 16px;padding:0;display:flex;flex-wrap:wrap;gap:8px}'
 +'.gi li a{display:inline-flex;align-items:center;min-height:36px;padding:0 12px;border-radius:999px;border:1px solid var(--girrr-linea,rgba(255,255,255,.18));color:var(--girrr-testo,#fbf6ec);text-decoration:none;font-size:13px;font-weight:700;position:relative}'
 +'.gi li a::after{content:"";position:absolute;inset:-4px 0}' /* area di tocco 44 px */
 +'.gi li a:hover,.gi li a:focus-visible{border-color:'+acc+';background:rgba(255,255,255,.08)}'
 +'@media print{.gi-b{display:none}}';
 function metti(){
  if(!window.HTMLDialogElement||document.querySelector('.gi-b'))return;
  var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
  var b=document.createElement('button');b.type='button';b.className='gi-b';b.textContent='i';
  b.setAttribute('aria-label','Cos\'è questa pagina: '+t[0]);b.setAttribute('aria-haspopup','dialog');
  var d=document.createElement('dialog');d.className='gi';d.setAttribute('aria-labelledby','gi-titolo');
  d.innerHTML='<div class="gi-in"><h2 id="gi-titolo"></h2><p></p><h3>Tutte le regole</h3><ul>'+REGOLE.map(function(r){return '<li><a href="'+r[0]+'">'+r[1]+'</a></li>'}).join('')+'</ul><button type="button" autofocus>Ho capito</button></div>';
  d.querySelector('h2').textContent=t[0];d.querySelector('p').textContent=t[1];
  d.querySelector('button').addEventListener('click',function(){d.close()});
  d.addEventListener('click',function(e){if(e.target===d)d.close()});
  d.addEventListener('close',function(){b.focus({preventScroll:true})});
  d.querySelectorAll('ul a').forEach(function(a){a.addEventListener('click',function(){d.close()})}); /* stessa pagina: chiude e va alla parte */
  b.addEventListener('click',function(){d.showModal()});
  document.body.appendChild(b);document.body.appendChild(d);
 }
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',metti);else metti();
})();
