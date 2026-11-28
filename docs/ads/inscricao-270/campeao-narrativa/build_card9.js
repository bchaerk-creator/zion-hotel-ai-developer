const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const D=process.argv[2], R=path.resolve(D,'../../..');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
const html=`<!doctype html><meta charset=utf-8><style>@font-face{font-family:P;src:url(file://${R}/trilha1/apresentacao/_motor/fonts/playfair-display-latin-wght-normal.woff2);font-weight:400 900}
@font-face{font-family:A;src:url(file://${R}/assets/fonts/aventa.woff2);font-weight:300 900}
body{margin:0;width:1080px;height:1350px;position:relative;overflow:hidden}.o{position:absolute;left:0;top:0}.b{position:absolute}.s{font-family:P;text-align:center;line-height:1.1}</style>
<body><img class="o" src="file://${D}/carrossel-c-card-7.png">
<div class="b" style="left:0;top:0;width:572px;height:1030px;background:#947620"></div>
<div class="b" style="left:36px;width:500px;top:58px;text-align:center;font-family:A;font-weight:800;font-size:22px;letter-spacing:.3em;color:#0b0b0b">ZION COLLECTION</div>
<div class="b s" style="left:36px;width:500px;top:110px;font-size:48px;font-weight:900;color:#0b0b0b;text-transform:uppercase;line-height:1.08">Seu terreno pode ser o próximo destino da Zion.</div>
<div class="b s" style="left:40px;width:492px;top:420px;font-size:31px;color:#0b0b0b;line-height:1.22">Realize sua inscrição na Plataforma de Formação e Estruturação de Projetos.</div>
<div class="b s" style="left:40px;width:492px;top:585px;font-size:96px;color:#0b0b0b;line-height:1">R$ 47</div>
<div class="b s" style="left:40px;width:492px;top:690px;font-size:30px;color:#0b0b0b">Pagamento único</div>
<div class="b s" style="left:76px;width:424px;top:775px;height:150px;border-radius:44px;background:#ffed00;color:#0b0b0b;font-family:A;font-weight:800;font-size:34px;letter-spacing:.06em;display:flex;align-items:center;justify-content:center;line-height:1.1;text-align:center">REALIZE SUA<br>INSCRIÇÃO</div></body>`;
fs.writeFileSync(D+'/_t7.html',html);await p.goto('file://'+D+'/_t7.html');await p.waitForTimeout(500);
await p.screenshot({path:D+'/carrossel-c-card-9-final.png'});fs.unlinkSync(D+'/_t7.html');await b.close();})();
