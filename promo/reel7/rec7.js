const p=require('puppeteer-core');
(async()=>{const b=await p.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const pg=await b.newPage();await pg.setViewport({width:1240,height:900,deviceScaleFactor:2.4});
const SLOW=24,FPS=30;
await pg.goto('file:///home/user/promo/reel7/index.html?slow='+SLOW);
const r=await pg.evaluate(()=>{const e=document.getElementById('stage').getBoundingClientRect();return {x:e.x,y:e.y,width:e.width,height:e.height}});
const t0=Date.now();let f=0;
while(true){const due=t0+f*1000*SLOW/FPS;const w=due-Date.now();if(w>0)await new Promise(r=>setTimeout(r,w));
 await pg.screenshot({path:`/tmp/render/f${String(f).padStart(5,'0')}.jpg`,type:'jpeg',quality:97,clip:r});f++;
 if(await pg.evaluate(()=>window.DONE))break; if(f>FPS*80)break;}
console.log('frames',f,r);await b.close()})();
