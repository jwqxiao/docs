// Render side notes as PNG strips at 2px/pt. argv[2] = JSON file [{id,text}], argv[3] = out prefix
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const notes=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();
const pg=await b.newPage({viewport:{width:130,height:200},deviceScaleFactor:2});
for(const n of notes){
 const html=`<html><head><style>@font-face{font-family:I;src:url(inter.ttf)}body{margin:0;background:#fff}p{margin:0;padding:2px 0 3px 0;font:6px/8.25px I;color:#666;width:110px}i{font-style:normal;white-space:nowrap}b{font-weight:400;color:#5a62b5}</style></head><body><p><b>[${n.id}]</b> ${n.text.replace(/(\S*-\S*)/g,'<i>$1</i>')}</p></body></html>`;
 fs.writeFileSync(__dirname+'/_n.html',html);await pg.goto('file://'+__dirname+'/_n.html');
 await pg.evaluate(()=>document.fonts.ready);const h=await pg.$eval('p',e=>e.getBoundingClientRect().height);
 await pg.setViewportSize({width:130,height:Math.ceil(h)});
 await pg.screenshot({path:`${process.argv[3]}${n.id}.png`});}
await b.close()})();
