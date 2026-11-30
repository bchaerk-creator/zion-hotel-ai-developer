// Card 12 · "Seja um sócio investidor da Zion" · glamping e wellness. Mesmo visual dos cards V02 (meia foto + painel sólido; nenhum texto sobre foto).
// Uso: node build12.js → cards/zion-founders-v02-card-12.png, src/card-12.html
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const D=__dirname,R=path.resolve(D,'../../..'),DOCS=R+'/docs',U=p=>'file://'+p;
const FOTO=DOCS+'/wellness-founders/img/operacao-aerea-bubbles.jpg';
const html=`<!doctype html><meta charset=utf-8><style>@font-face{font-family:P;src:url(${U(DOCS)}/trilha1/apresentacao/_motor/fonts/playfair-display-latin-wght-normal.woff2);font-weight:400 900;font-style:normal}
@font-face{font-family:P;src:url(${U(DOCS)}/trilha1/apresentacao/_motor/fonts/playfair-display-latin-wght-italic.woff2);font-weight:400 900;font-style:italic}
@font-face{font-family:A;src:url(${U(DOCS)}/assets/fonts/aventa.woff2);font-weight:300 900}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:P}
.b{position:absolute}.pn{position:absolute;display:flex;flex-direction:column}
.ey{font-family:A;font-weight:800;font-size:18px;letter-spacing:.32em;text-transform:uppercase;color:#C9B37E}
.h{font-weight:700;line-height:1.1;letter-spacing:-.005em}.i{font-style:italic}
.rule{width:72px;height:3px;background:#C9B37E}
.fn{font-family:A;font-weight:500;font-size:15px;line-height:1.45;letter-spacing:.02em}</style><body><div class="b" style="inset:0;background:#1B2117"></div>
<div class="b" style="left:0;top:0;width:500px;height:1350px;background:url('${U(FOTO)}') 50% 50%/cover no-repeat;clip-path:polygon(0 0,100% 0,86% 100%,0 100%)"></div>
<div class="pn" style="left:570px;top:60px;width:470px;height:1230px"><div><div class="ey" style="font-size:18px">Zion Wellness Club</div><div class="h i" style="font-size:34px;color:#FEF5F0;font-weight:600;margin-top:6px">Seja um investidor</div><div class="ey" style="font-size:12px;letter-spacing:.34em;margin-top:8px;opacity:.85">Natural Retreat</div></div>
<div style="flex:1"></div>
<div class="h" style="font-size:44px;color:#FEF5F0;line-height:1.15">A sua possibilidade de investir em hospedagem, experiência e bem‑estar.</div>
<div class="rule" style="margin:30px 0"></div>
<div class="h i" style="font-size:62px;color:#C9B37E;line-height:1.05">Seja um sócio investidor da Zion.</div>
<div style="font-size:30px;line-height:1.33;color:#e6e0cf;margin-top:30px">Estamos ampliando nossas estruturas.</div>
<div class="h" style="font-size:40px;color:#FEF5F0;margin-top:14px;letter-spacing:.01em"><span class="i" style="color:#C9B37E">Glamping</span> e <span class="i" style="color:#C9B37E">wellness</span>.</div>
<div style="flex:1"></div><div class="fn" style="color:#b8c0ae">Foto real da operação Zion. Projeto em desenvolvimento. Apresentação reservada a investidores.</div></div></body>`;
(async()=>{fs.writeFileSync(D+'/src/card-12.html',html);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+D+'/src/card-12.html');await p.waitForTimeout(800);await p.screenshot({path:D+'/cards/zion-founders-v02-card-12.png'});await b.close();console.log('ok')})();
