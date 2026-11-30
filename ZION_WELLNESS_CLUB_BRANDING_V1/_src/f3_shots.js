const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const O='/home/user/zion-hotel-ai-developer/ZION_WELLNESS_CLUB_BRANDING_V1/09_DIGITAL_DESIGN_SYSTEM';const b=await chromium.launch();
const pages=['components.html',...fs.readdirSync(O+'/templates').filter(f=>f.endsWith('.html')).map(f=>'templates/'+f)];
for(const [n,w,h] of [['mobile',390,844],['desktop',1280,800]]){const ctx=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:1});const p=await ctx.newPage();
 for(const f of pages){await p.goto('file://'+O+'/'+f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(120);
  const ov=await p.evaluate(()=>document.documentElement.scrollWidth>window.innerWidth+1);
  if(ov)console.log('OVERFLOW',n,f);
  await p.screenshot({path:`${O}/capturas/${path.basename(f,'.html')}_${n}.png`,fullPage:true});}
 await ctx.close();}
await b.close();})();
