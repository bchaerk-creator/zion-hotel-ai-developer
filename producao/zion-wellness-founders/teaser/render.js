const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const f=process.argv[2];const out=process.argv[3];
const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+path.resolve(f),{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:out,width:'1080px',height:'1350px',printBackground:true});
if(process.argv[4]){await p.setViewportSize({width:1080,height:1350});
const n=await p.$$eval('.pg',e=>e.length);for(let i=0;i<n;i++){const el=(await p.$$('.pg'))[i];await el.screenshot({path:process.argv[4]+String(i+1).padStart(2,'0')+'.jpg',type:'jpeg',quality:80});}}
await b.close();})();
