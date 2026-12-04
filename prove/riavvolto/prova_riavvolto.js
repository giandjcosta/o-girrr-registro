// Girrr Riavvolto (Claude, 4 dicembre 2026). Uso: node prove/riavvolto/prova_riavvolto.js (dalla radice del registro).
// Scorre tutte le schede a 320x568, 390x844 e 1280x800: niente fuori schermo, niente scorrimento laterale, console pulita.
const { chromium } = require('playwright');
const http=require('http'),fs=require('fs'),path=require('path');
const R=path.resolve(__dirname,'../..');
const srv=http.createServer((q,r)=>{const f=path.join(R,decodeURIComponent(q.url.split('?')[0]).replace(/\/$/,'/index.html'));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end();}r.writeHead(200,{'Content-Type':{'.html':'text/html','.png':'image/png','.js':'text/javascript'}[path.extname(f)]||'application/octet-stream'});r.end(d);});});
(async()=>{await new Promise(o=>srv.listen(0,o));const U=`http://127.0.0.1:${srv.address().port}/lab/riavvolto/`;
const b=await chromium.launch();let ko=0;
for(const [w,h] of [[320,568],[390,844],[1280,800]]){
 const c=await b.newContext({viewport:{width:w,height:h}});await c.route(/googleapis|gstatic/,r=>r.fulfill({body:'',contentType:'text/css'}));
 const p=await c.newPage();const err=[];p.on('pageerror',e=>err.push(e.message));p.on('console',m=>{if(m.type()==='error'&&!/Failed to load resource/.test(m.text()))err.push(m.text())});
 await p.goto(U);await p.waitForTimeout(500);
 const n=await p.locator('.scheda').count();
 await p.click('#parti');
 for(let i=1;i<n;i++){await p.waitForTimeout(1900);
  const r=await p.evaluate(()=>{const s=document.querySelector('.scheda.su');const kids=[...s.children].filter(x=>!x.classList.contains('forma'));const top=Math.min(...kids.map(k=>k.getBoundingClientRect().top)),bot=Math.max(...kids.map(k=>k.getBoundingClientRect().bottom));const pr=document.getElementById('palco').getBoundingClientRect();return {top:top-pr.top,bot:pr.bottom-bot,lato:document.documentElement.scrollWidth>innerWidth,wide:kids.some(k=>k.scrollWidth>k.clientWidth+1&&!k.classList.contains('lista'))}});
  const bene=r.top>=60&&r.bot>=8&&!r.lato;if(!bene)ko++;
  if(!bene||w===390)console.log(`${bene?'ok':'SBAGLIATO'} ${w} scheda ${i+1} spazio sopra ${r.top|0} sotto ${r.bot|0} lato ${r.lato}`);
  
  await p.keyboard.press('ArrowRight');}
 if(err.length){ko++;console.log('errori',err)}
 await c.close();}
await b.close();srv.close();console.log('Sbagliati',ko);})();
