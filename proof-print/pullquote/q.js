// node q.js design top(pt) left(pt) width(pt) out.png -> prints block height in pt
const {chromium}=require('playwright');const fs=require('fs');
const [d,top,left,width,out]=process.argv.slice(2);
const Q='Usage pricing becomes the transmission mechanism of the AI economy.';
const css=`@font-face{font-family:T;src:url(intertight500.ttf)}@font-face{font-family:I;src:url(inter.ttf);font-weight:400}@font-face{font-family:I;src:url(inter600.ttf);font-weight:600}
body{margin:0;background:#fff;width:612px;height:792px;position:relative}
.q{position:absolute;top:${top}px;left:${left}px;width:${width}px;text-wrap:balance}
.a{border-top:.75px solid #4657ea;border-bottom:.75px solid #4657ea;padding:9px 0 11px;font:500 18px/22px T;letter-spacing:-.15px;color:#080a11}
.b{font:500 18px/22px T;letter-spacing:-.15px;color:#4657ea}
.b:before{content:"";display:block;width:24px;border-top:1.5px solid #4657ea;margin-bottom:10px}
.c{font:600 10px/16px I;color:#080a11}
.c:before{content:"";display:block;width:24px;border-top:1.5px solid #4657ea;margin-bottom:7px}`;
fs.writeFileSync(__dirname+'/_q.html',`<!DOCTYPE html><html><head><style>${css}</style></head><body><div class="q ${d}">${Q}</div></body></html>`);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:612,height:792},deviceScaleFactor:2});
await p.goto('file://'+__dirname+'/_q.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const h=await p.$eval('.q',e=>e.getBoundingClientRect().height);console.log(h);
await p.screenshot({path:out});await b.close()})();
