const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:200,height:60},deviceScaleFactor:2});
for(const c of process.argv.slice(2)){
await pg.setContent(`<style>@font-face{font-family:I;src:url(file://${__dirname}/inter.ttf)}body{margin:0;background:#fff}p{margin:4px 0 0 4px;font:7px/8.25px I;color:${c};width:114px}b{font-weight:400;color:#4657ea}</style><p><b>[3]</b> Reported figures include a mix of ARR, annualized run rates, and third-party revenue estimates.</p>`);
await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(200);
await pg.screenshot({path:`${__dirname}/cal_${c.slice(1)}.png`});}
await b.close()})();
