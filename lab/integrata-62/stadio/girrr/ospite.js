/* Modalità ospite: si entra con ?ospite=1, resta attiva per la scheda. Sola lettura: dello Spogliatoio solo le schede pubbliche; niente scambi né Totogirrr. */
(function(){
 var on=false;
 try{if(/[?&]ospite\b/.test(location.search))sessionStorage.setItem('ospite','1');on=sessionStorage.getItem('ospite')==='1'}catch(e){on=/[?&]ospite\b/.test(location.search)}
 if(!on)return;
 if(/\/girrr\/(index\.html)?$/.test(location.pathname))document.documentElement.classList.add('osp-home');
 if(window.OSPITE)return;window.OSPITE=true;
 if(/totogirrr\.html$/.test(location.pathname)){location.replace('index.html');return}
 var st=document.createElement('style');
 st.textContent='a[href^="totogirrr"],.lg-leghe,#mst,.c.bet{display:none!important}.osp-gm{display:block;position:sticky;top:calc(env(safe-area-inset-top,0px) + 6px);z-index:60;box-shadow:0 2px 10px rgba(0,0,0,.3);width:max-content;max-width:100%;margin:10px auto 6px;background:#ffd166;color:#1d2a52;font:800 11px/1 Inter,system-ui,sans-serif;letter-spacing:.12em;padding:6px 12px;border-radius:999px;text-transform:uppercase}/* Ospite · Stadio: riquadri compatti, tutti e quattro in una riga da tablet in su, 2+2 sul telefono */@media(min-width:821px){html.osp-home .cards{grid-template-columns:repeat(4,minmax(0,1fr))!important}}@media(max-width:820px){html.osp-home .cards{grid-template-columns:repeat(2,minmax(0,1fr))!important}}';
 document.head.appendChild(st);
 document.addEventListener('DOMContentLoaded',function(){
  if(document.querySelector('.osp-gm'))return;var b=document.createElement('div');b.className='osp-gm';b.textContent='Guest Mode';document.body.insertBefore(b,document.body.firstChild);/* 6.9: in tutte le pagine, in cima, resta scorrendo */
 });
})();
