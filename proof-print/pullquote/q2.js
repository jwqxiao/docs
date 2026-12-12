// node q2.js design top left width out.png -> prints height
const {chromium}=require('playwright');const fs=require('fs');
const [d,top,left,width,out]=process.argv.slice(2);
const T=process.env.QT||'Usage pricing becomes the transmission mechanism of the AI economy.';
const html={
 d1:`<div class="q d1" style="top:${top}px;left:${left}px;width:${width}px"><span class="hang">“</span>${T}”</div>`,
 d2:`<div class="q d2" style="top:${top}px;left:${+left+24}px;width:${width-48}px">“${T}”</div>`,
 d3:`<div class="q d3" style="top:${top}px;left:${left}px;width:${width}px">“${T}”</div>`}[d];
const css=`@font-face{font-family:T;src:url(intertight500.ttf)}
body{margin:0;background:#fff;width:612px;height:792px;position:relative}
.q{position:absolute;font:500 18px/22px T;letter-spacing:-.15px;color:#080a11;text-wrap:balance}
.d1 .hang{position:absolute;left:-30px;top:-6px;font:500 48px/48px T;color:#4657ea}
.d2{color:#4657ea;text-indent:-6px}
.d3{border-left:2px solid #4657ea;padding:1px 0 3px 14px;text-indent:-6px}`;
fs.writeFileSync(__dirname+'/_q.html',`<!DOCTYPE html><html><head><style>${css}</style></head><body>${html}</body></html>`);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:612,height:792},deviceScaleFactor:2});
await p.goto('file://'+__dirname+'/_q.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
console.log(await p.$eval('.q',e=>e.getBoundingClientRect().height));await p.screenshot({path:out});await b.close()})();
