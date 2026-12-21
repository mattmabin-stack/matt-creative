const p=require('puppeteer-core');
(async()=>{const b=await p.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const pg=await b.newPage();pg.on('pageerror',e=>console.log('ERR',e.message));await pg.setViewport({width:1240,height:900,deviceScaleFactor:1});
for(let si=0;si<6;si++)for(const t of [250,700,1500]){
 await pg.goto(`file:///home/user/promo/reel8/index.html?hero=${si}&t=${t}`,{waitUntil:'networkidle0'});await new Promise(r=>setTimeout(r,300));
 const r=await pg.evaluate(()=>{const e=document.getElementById('stage').getBoundingClientRect();return {x:e.x,y:e.y,width:e.width,height:e.height}});
 await pg.screenshot({path:`/tmp/st8/h${si}_${t}.jpg`,type:'jpeg',quality:85,clip:r});}
await b.close()})();
