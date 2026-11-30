// uso: node render_svgs.js <dir-com-svgs> [larguraPNG=2000]  → grava ../png/*.png (fundo transparente quando o SVG não tem fundo) e ../pdf/*.pdf
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{
 const dir=process.argv[2], W=+(process.argv[3]||2000);
 const png=path.join(dir,'..','png'),pdf=path.join(dir,'..','pdf');fs.mkdirSync(png,{recursive:true});fs.mkdirSync(pdf,{recursive:true});
 const b=await chromium.launch();const ctx=await b.newContext({deviceScaleFactor:1});const p=await ctx.newPage();
 for(const f of fs.readdirSync(dir).filter(x=>x.endsWith('.svg'))){
  const s=fs.readFileSync(path.join(dir,f),'utf8');const m=s.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);const w=+m[1],h=+m[2];
  const k=W/w;const pw=Math.round(w*k),ph=Math.round(h*k);
  await p.setViewportSize({width:pw,height:ph});
  await p.setContent(`<html><body style="margin:0;background:transparent">${s.replace(/width="[\d.]+" height="[\d.]+"/,`width="${pw}" height="${ph}"`)}</body></html>`);
  await p.screenshot({path:path.join(png,f.replace('.svg','.png')),omitBackground:true});
  await p.setContent(`<html><head><style>@page{size:${w}px ${h}px;margin:0}body{margin:0}</style></head><body>${s}</body></html>`);
  await p.pdf({path:path.join(pdf,f.replace('.svg','.pdf')),width:w+'px',height:h+'px',printBackground:true,pageRanges:'1'});
 }
 await b.close();
})();
