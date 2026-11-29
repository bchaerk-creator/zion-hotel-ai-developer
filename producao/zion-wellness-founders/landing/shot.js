const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();
for(const [n,w,h] of [['mobile',390,844],['desktop',1280,900]]){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});
 await p.goto('file://'+path.join(__dirname,'index.html'));await p.waitForTimeout(800);
 const overflow=await p.evaluate(()=>document.documentElement.scrollWidth>window.innerWidth);
 const hgt=await p.evaluate(()=>document.documentElement.scrollHeight);
 console.log(n,'scrollHorizontal=',overflow,'altura=',hgt);
 await p.screenshot({path:path.join(__dirname,`preview-${n}.png`),fullPage:true});}
await b.close();})();
