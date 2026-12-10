const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:612,height:792},deviceScaleFactor:2});
for(const k of (process.argv[2]||'abc').split('')){await pg.goto('file://'+__dirname+'/'+k+'.html');await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(300);
const r=await pg.$eval('.t',e=>{const x=e.getBoundingClientRect();return [x.top,x.bottom]});console.log(k,r.map(Math.round));
await pg.screenshot({path:__dirname+'/'+k+'.png'});}await b.close()})();
