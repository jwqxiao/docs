// node mk.js <html-file> <png>  renders a 612x792 page at 2x
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:612,height:792},deviceScaleFactor:2});
await p.goto('file://'+require('path').resolve(process.argv[2]));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:process.argv[3]});await b.close()})();
