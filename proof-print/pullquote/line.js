// node line.js out.png leftpt toppt "text" -> one body line, Inter 10/16, regular
const {chromium}=require('playwright');const fs=require('fs');
const [out,left,top,text]=process.argv.slice(2);
fs.writeFileSync(__dirname+'/_l.html',`<!DOCTYPE html><html><head><style>@font-face{font-family:I;src:url(inter.ttf)}body{margin:0;background:#fff;width:612px;height:792px;position:relative}.p{position:absolute;left:${left}px;top:${top}px;font:10px/16px I;color:#080a11;white-space:pre;letter-spacing:0.004px}</style></head><body><div class="p">${text}</div></body></html>`);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:612,height:792},deviceScaleFactor:2});
await p.goto('file://'+__dirname+'/_l.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);await p.screenshot({path:out});await b.close()})();
