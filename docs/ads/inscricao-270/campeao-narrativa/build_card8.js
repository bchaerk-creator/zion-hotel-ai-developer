const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const D=process.argv[2], R=path.resolve(D,'../../..');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
const css=`@font-face{font-family:P;src:url(file://${R}/trilha1/apresentacao/_motor/fonts/playfair-display-latin-wght-normal.woff2);font-weight:400 900}
@font-face{font-family:A;src:url(file://${R}/assets/fonts/aventa.woff2);font-weight:300 900}
*{box-sizing:border-box}body{margin:0;width:1080px;height:1350px;background:#133107;position:relative;overflow:hidden;font-family:A;color:#fff}
.k{position:absolute;left:0;right:0;top:70px;text-align:center;font-weight:800;letter-spacing:.32em;font-size:26px;color:#d9c27a}
.t{position:absolute;left:70px;right:70px;top:120px;text-align:center;font-family:P;font-size:62px;line-height:1.08}
.doc{position:absolute;left:70px;top:330px;width:430px;height:600px}
.pg{position:absolute;background:#fbf6ee;border-radius:10px;box-shadow:0 18px 40px rgba(0,0,0,.45)}
.pg.b1{left:40px;top:-22px;width:390px;height:580px;background:#d9cfb6;transform:rotate(4deg)}
.pg.b2{left:20px;top:-10px;width:390px;height:580px;background:#e9e1cc;transform:rotate(2deg)}
.pg.f{left:0;top:0;width:390px;height:580px;padding:28px 26px;color:#1b2117}
.f .h{font-family:P;font-size:30px;font-weight:700;line-height:1.05}.f .h2{font-size:16px;letter-spacing:.18em;color:#8b714e;font-weight:800;margin-top:8px}
.f .ph{margin:16px 0 14px;height:120px;border-radius:6px;background:linear-gradient(135deg,#c9b37e,#8b714e);display:flex;align-items:center;justify-content:center;color:#fbf6ee;font-weight:700;font-size:18px;letter-spacing:.1em}
.f .row{display:flex;align-items:center;gap:10px;font-size:19px;font-weight:600;padding:8px 0;border-bottom:1px solid #e3dccb}
.f .row i{width:12px;height:12px;border-radius:50%;background:#c9b37e;flex:none}
.cap{position:absolute;left:70px;width:390px;top:945px;text-align:center;font-size:18px;color:#cfd6c4}
.steps{position:absolute;left:545px;right:60px;top:330px}
.st{display:flex;gap:18px;margin-bottom:26px}.n{flex:none;width:52px;height:52px;border-radius:50%;background:#947620;color:#fff;font-family:P;font-size:30px;display:flex;align-items:center;justify-content:center}
.st div{font-size:27px;line-height:1.22;font-weight:500}.st b{font-weight:800;color:#f3e3a6}
.btn{position:absolute;left:150px;right:150px;top:1060px;height:118px;border-radius:30px;background:#ffed00;color:#0b0b0b;font-family:P;font-size:50px;display:flex;align-items:center;justify-content:center}
.fn{position:absolute;left:70px;right:70px;top:1205px;text-align:center;font-size:20px;color:#cfd6c4;line-height:1.35}`;
const html=`<!doctype html><meta charset=utf-8><style>${css}</style><body>
<div class="k">ZION COLLECTION</div>
<div class="t">O que você recebe?</div>
<div class="doc"><div class="pg b1"></div><div class="pg b2"></div><div class="pg f">
<div class="h">Visão do Projeto</div><div class="h2">ATRIBUTOS DA SUA PROPRIEDADE</div>
<div class="ph">FOTOS DA PROPRIEDADE</div>
<div class="row"><i></i>Localização e região</div><div class="row"><i></i>Potencial turístico</div><div class="row"><i></i>Atributos naturais</div><div class="row"><i></i>Acessos e infraestrutura</div><div class="row" style="border:0"><i></i>Sua visão de empreendimento</div><div style="margin-top:18px;height:10px;width:92%;background:#e3dccb;border-radius:5px"></div><div style="margin-top:12px;height:10px;width:78%;background:#e3dccb;border-radius:5px"></div><div style="margin-top:12px;height:10px;width:85%;background:#e3dccb;border-radius:5px"></div>
</div></div>
<div class="cap">Ilustração do documento em PDF</div>
<div class="steps" style="top:350px">
<div class="st"><span class="n">✓</span><div><b>Vídeos tutoriais</b> para estruturar seu projeto</div></div>
<div class="st"><span class="n">✓</span><div><b>Documento profissional em PDF</b> com os atributos da sua propriedade</div></div>
<div class="st"><span class="n">✓</span><div><b>Sessão estratégica</b> com nossa equipe para orientar os próximos passos*</div></div>
</div>
<div class="btn" style="left:100px;right:100px;top:1060px;height:96px;font-family:A;font-weight:800;font-size:25px;letter-spacing:.1em;text-transform:uppercase;white-space:nowrap;background:transparent;color:#d9c27a;border:2px solid #947620">Formação • Estruturação • Desenvolvimento</div>
<div class="fn">*Após concluir a estruturação das informações na plataforma, conforme agenda. A inscrição não garante parceria nem investimento.</div>
</body>`;
fs.writeFileSync(D+'/_t8.html',html);await p.goto('file://'+D+'/_t8.html');await p.waitForTimeout(500);
await p.screenshot({path:D+'/carrossel-c-card-8-recebe-v2.png'});fs.unlinkSync(D+'/_t8.html');await b.close();})();
