const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const pg=await b.newPage();
await pg.setContent(`<style>@font-face{font-family:I;src:url(file://${__dirname}/inter.ttf)}</style><span style="font:6px I">x</span>`);
await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(300);
const r=await pg.evaluate(()=>{const c=document.createElement('canvas').getContext('2d');c.font='6px I';
 const s=['[3] Reported figures include a mix of','[3] Reported figures include a mix of ARR,','[6] ElevenLabs, $500m ARR','[6] ElevenLabs, $500m ARR announcement.','[7] Glean, $300m ARR announcement.','[4] Forbes, June 8, 2026, citing an','[4] Forbes, June 8, 2026, citing an unnamed','ARR, annualized run rates, and','ARR, annualized run rates, and third-party'];
 return s.map(x=>[x,c.measureText(x).width.toFixed(1)])});console.log(r);await b.close()})();
