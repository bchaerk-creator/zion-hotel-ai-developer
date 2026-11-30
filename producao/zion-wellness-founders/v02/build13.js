// Card 13 · "GLAMPING" gigante (par do card 01 "WELLNESS"). Foto real da operação Zion (Urubici, enviada por Bruno em 30/11).
// Uso: node build13.js → cards/zion-founders-v02-card-13.png, src/card-13.html
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const D=__dirname,R=path.resolve(D,'../../..'),DOCS=R+'/docs',U=p=>'file://'+p;
const FOTO=D+'/fotos/bubbles-urubici-41.jpg';
const html=`<!doctype html><meta charset=utf-8><style>@font-face{font-family:P;src:url(${U(DOCS)}/trilha1/apresentacao/_motor/fonts/playfair-display-latin-wght-normal.woff2);font-weight:400 900;font-style:normal}
@font-face{font-family:P;src:url(${U(DOCS)}/trilha1/apresentacao/_motor/fonts/playfair-display-latin-wght-italic.woff2);font-weight:400 900;font-style:italic}
@font-face{font-family:A;src:url(${U(DOCS)}/assets/fonts/aventa.woff2);font-weight:300 900}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:P}
.b{position:absolute}
.ey{font-family:A;font-weight:800;font-size:18px;letter-spacing:.32em;text-transform:uppercase;color:#C9B37E}
.h{font-weight:700;line-height:1.1;letter-spacing:-.005em}.i{font-style:italic}
.fn{font-family:A;font-weight:500;font-size:15px;line-height:1.45;letter-spacing:.02em}</style><body><div class="b" style="inset:0;background:#1B2117"></div>
<div class="b" style="left:0;top:0;width:1080px;height:430px;display:flex;flex-direction:column;align-items:center;justify-content:center">
<div class="ey" style="font-size:14px;margin-bottom:6px;color:#FEF5F0;letter-spacing:.26em">Zion Glamping · Apresentação reservada a investidores</div>
<div class="h" style="font-size:112px;line-height:1.02;color:#FEF5F0;text-align:center;margin-top:8px;font-weight:800;letter-spacing:-.015em">Seja um <span style="color:#C9B37E;font-style:italic">sócio</span><br>investidor</div>
<div class="i" style="font-size:36px;line-height:1.15;color:#C9B37E;text-align:center;margin-top:18px">em uma operação de glamping desde 2020.</div><div class="fn" style="color:#b8c0ae;margin-top:14px">Foto real da operação Zion · Urubici. Apresentação reservada a investidores.</div></div>
<div class="b" style="left:400px;top:430px;width:680px;height:920px;background:url('${U(FOTO)}') 46% 50%/cover no-repeat"></div>
<div class="b" id="side" style="left:36px;top:450px;width:350px;height:880px;display:flex;align-items:center;justify-content:center"><div id="g" style="writing-mode:vertical-rl;transform:rotate(180deg);font-weight:800;text-transform:uppercase;line-height:1;letter-spacing:-.02em;font-size:162px;white-space:nowrap;color:#C9B37E">Glamping</div></div>
</body>`;
(async()=>{fs.writeFileSync(D+'/src/card-13.html',html);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+D+'/src/card-13.html');await p.waitForTimeout(800);
const m=await p.evaluate(()=>{const g=document.getElementById('g');const r=g.getBoundingClientRect();return {h:r.height,w:r.width}});console.log(m);
await p.screenshot({path:D+'/cards/zion-founders-v02-card-13.png'});await b.close();})();
