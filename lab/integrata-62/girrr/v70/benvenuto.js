/* O Girrr · Benvenuto (7.0, Claude, 3 dicembre 2026). Solo nella Home, solo la prima volta in questo browser:
   quattro ingressi per orientarsi e un pulsante per entrare. Lega rossa e dritta, Stadio oro e arrotondato.
   Testi di Grok (proposte/v70/testi/testi-finali.md, PR #179). ?benvenuto=1 lo riapre per le prove. */
(function(){
 var CHIAVE='girrr-benvenuto';
 var forza=/[?&]benvenuto=1\b/.test(location.search);
 try{if(!forza&&localStorage.getItem(CHIAVE))return}catch(e){if(!forza)return}
 if(!window.HTMLDialogElement)return;
 var stadio=/\/stadio\//.test(location.pathname);
 var VOCI=[['tabellone.html','Tabellone','Risultati e classifiche di Campionato e Champions Cup'],
  ['campo.html','Campo','La giornata: partite, formazioni e andamento della Lega'],
  ['curva.html','Curva','Il social della lega: post, personaggi e discussioni'],
  ['giornale.html','Giornale','I numeri della stagione da aprire o scaricare']];
 var acc=stadio?'var(--girrr-oro,#ffd166)':'var(--girrr-rosso,#d62839)';
 var ang=stadio?'var(--girrr-angolo-stadio,12px)':'var(--girrr-angolo-lega,4px 14px 14px 4px)';
 var css='.gb{border:0;padding:0;margin:auto;width:min(420px,calc(100% - 32px));max-height:calc(100% - 32px);overflow:auto;background:var(--girrr-navy,#1d2a52);color:var(--girrr-testo,#fbf6ec);border-radius:'+(stadio?'20px':'4px 18px 18px 4px')+';box-shadow:0 12px 40px rgba(0,0,0,.45);font-family:var(--girrr-font-testo,Inter,system-ui,sans-serif)}'
 +'.gb::backdrop{background:rgba(10,14,32,.72)}'
 +'.gb[open]{animation:gbin var(--girrr-tendina,.48s) var(--girrr-curva,ease) both}.gb[open]::backdrop{animation:gbvelo var(--girrr-tendina,.48s) ease both}'
 +'.gb.via{animation:gbout var(--girrr-cambio,.32s) var(--girrr-curva,ease) both}'
 +'@keyframes gbin{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}@keyframes gbout{to{opacity:0;transform:translateY(12px)}}@keyframes gbvelo{from{opacity:0}}'
 +'@media (prefers-reduced-motion:reduce){.gb[open],.gb[open]::backdrop,.gb.via{animation:none}}'
 +'.gb-in{padding:20px 16px 16px'+(stadio?'':';border-left:8px solid '+acc)+'}'
 +'.gb h2{margin:0 0 6px;font:'+(stadio?'400 30px var(--girrr-font-stadio,Lobster,cursive);color:'+acc:'800 22px var(--girrr-font-testo,Inter,sans-serif)')+';line-height:1.15}'
 +'.gb p{margin:0 0 14px;color:var(--girrr-azzurro-chiaro,#bfe3ff);font-size:14px;line-height:1.4}'
 +'.gb ul{list-style:none;margin:0 0 16px;padding:0;display:grid;gap:8px}'
 +'.gb li a{display:block;min-height:44px;padding:10px 12px 10px 16px;text-decoration:none;color:inherit;background:var(--girrr-velo,rgba(255,255,255,.07));border:1px solid var(--girrr-linea,rgba(255,255,255,.18));border-radius:'+ang+';position:relative;overflow:hidden;transition:background var(--girrr-tocco,.15s)}'
 +'.gb li a::before{content:"";position:absolute;left:0;top:0;bottom:0;width:'+(stadio?'5px':'6px')+';background:'+acc+'}'
 +'.gb li a:hover,.gb li a:focus-visible{background:rgba(255,255,255,.13)}'
 +'.gb li b{display:block;font-size:15px}.gb li span{display:block;font-size:13px;color:var(--girrr-azzurro-chiaro,#bfe3ff);margin-top:2px}'
 +'.gb button{width:100%;min-height:44px;border:0;border-radius:999px;background:'+acc+';color:'+(stadio?'#1d2a52':'var(--girrr-testo,#fbf6ec)')+';font:800 15px var(--girrr-font-testo,Inter,sans-serif);cursor:pointer}';
 function apri(){
  if(document.querySelector('.gb'))return;
  var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
  var d=document.createElement('dialog');d.className='gb';d.setAttribute('aria-labelledby','gb-titolo');
  d.innerHTML='<div class="gb-in"><h2 id="gb-titolo">Benvenuto su O Girrr</h2><p>L\'app della lega: risultati, classifica, Curva e Giornale in un solo posto.</p><ul>'
   +VOCI.map(function(v){return '<li><a href="'+v[0]+'"><b>'+v[1]+'</b><span>'+v[2]+'</span></a></li>'}).join('')
   +'</ul><button type="button" autofocus>Entra nella Home</button></div>';
  document.body.appendChild(d);
  function segna(){try{localStorage.setItem(CHIAVE,'1')}catch(e){}}
  function chiudi(){segna();if(matchMedia('(prefers-reduced-motion: reduce)').matches){d.close();return}d.classList.add('via');setTimeout(function(){d.close();d.classList.remove('via')},320)}
  d.querySelector('button').addEventListener('click',chiudi);
  d.addEventListener('cancel',segna);
  d.addEventListener('click',function(e){if(e.target===d)chiudi()});
  d.querySelectorAll('a').forEach(function(a){a.addEventListener('click',segna)});
  d.showModal();
 }
 function quando(){
  /* la copertina di una skin («Entra», .w-ingresso) arriva dopo il caricamento: il Benvenuto aspetta che sparisca */
  if(!document.querySelector('.w-ingresso')){apri();return}
  var mo=new MutationObserver(function(){if(!document.querySelector('.w-ingresso')){mo.disconnect();setTimeout(apri,300)}});
  mo.observe(document.body,{childList:true});
 }
 function dopo(){setTimeout(quando,800)}
 if(document.readyState==='complete')dopo();else addEventListener('load',dopo,{once:true});
})();
