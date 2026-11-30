const {chromium}=require('playwright'),fs=require('fs');
(async()=>{const O='/home/user/zion-hotel-ai-developer/ZION_WELLNESS_CLUB_BRANDING_V1/11_INVESTOR_PRESENTATION';const b=await chromium.launch();
for(const d of fs.readdirSync(O).filter(x=>/^\d\d_/.test(x))){const a4=d.startsWith('08');
 const ctx=await b.newContext({viewport:a4?{width:794,height:1123}:{width:1920,height:1080},deviceScaleFactor:a4?2:1});const p=await ctx.newPage();
 await p.goto('file://'+O+'/'+d+'/deck.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
 fs.mkdirSync(O+'/'+d+'/png',{recursive:true});
 const els=await p.$$(a4?'.pg':'.slide');let i=1;for(const e of els){await e.screenshot({path:`${O}/${d}/png/${a4?'pagina':'slide'}-${String(i++).padStart(2,'0')}.png`});}
 await p.pdf({path:`${O}/${d}/${d.slice(3)}.pdf`,preferCSSPageSize:true,printBackground:true});
 console.log(d,els.length);await ctx.close();}
await b.close();})();
