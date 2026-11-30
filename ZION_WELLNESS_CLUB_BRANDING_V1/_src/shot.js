// uso: node shot.js jobs.json   jobs=[{"html":"/abs/x.html","out":"/abs/x.png","w":1080,"h":1350,"scale":1,"pdf":false,"full":false}]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();
 for(const j of jobs){const ctx=await b.newContext({viewport:{width:j.w,height:j.h},deviceScaleFactor:j.scale||1});const p=await ctx.newPage();
  await p.goto('file://'+j.html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);fs.mkdirSync(path.dirname(j.out),{recursive:true});
  if(j.pdf)await p.pdf({path:j.out,width:j.w+'px',height:j.h+'px',printBackground:true,preferCSSPageSize:true});
  else await p.screenshot({path:j.out,fullPage:!!j.full,omitBackground:!!j.transparent});
  await ctx.close();}
 await b.close();})();
