// Cards V02 em formato QUADRADO 1080x1080 (feed/publicação, sem corte). Uso: node build_square.js → cards-sq/zion-founders-v02-sq-card-NN.png (+ src-sq/).
// Cards 2, 3, 7, 8, 10, 11, 12: derivados automaticamente dos src/card-NN.html. Cards 1, 4, 5, 6, 9: layout próprio (fotos recortadas dos cards já publicados em fotos-recortadas/).
const {chromium}=require('playwright');const fs=require('fs');const D=__dirname;
const R='file://'+D.replace(/\/producao\/.*/,'');const REC=R+'/producao/zion-wellness-founders/v02/fotos-recortadas/';
const head=fs.readFileSync(D+'/src/card-12.html','utf8').split('<body>')[0].replace('body{width:1080px;height:1350px','body{width:1080px;height:1080px')+'<body>';
const header=(bg='#1B2117')=>`<div class="b" style="left:0;top:0;width:1080px;height:96px;background:${bg};display:flex;flex-direction:column;align-items:center;justify-content:center"><div class="ey" style="font-size:17px">Zion Wellness Club</div><div class="h i" style="font-size:31px;color:#FEF5F0;font-weight:600;margin-top:2px">Seja um investidor</div></div>`;
const manual={
'01':head+`<div class="b" style="inset:0;background:#1B2117"></div>
<div class="b" style="left:0;top:0;width:1080px;height:340px;display:flex;flex-direction:column;align-items:center;justify-content:center">
<div class="ey" style="font-size:14px;margin-bottom:4px;color:#FEF5F0;letter-spacing:.26em">Zion Wellness Club · Apresentação reservada a investidores</div>
<div class="h" style="font-size:100px;line-height:1.02;color:#FEF5F0;text-align:center;margin-top:6px;font-weight:800;letter-spacing:-.015em">Seja um <span style="color:#C9B37E;font-style:italic">sócio</span><br>investidor</div>
<div class="i" style="font-size:33px;line-height:1.15;color:#C9B37E;text-align:center;margin-top:14px">no próximo empreendimento em Florianópolis.</div></div>
<div class="b" style="left:400px;top:340px;width:680px;height:740px;background:#0c120a url('${REC}c01-aerea-bolhas-piscina.jpg') 50% 50%/cover no-repeat"></div>
<div class="b" style="left:30px;top:360px;width:350px;height:700px;display:flex;align-items:center;justify-content:center"><div id="fit" style="writing-mode:vertical-rl;transform:rotate(180deg);font-weight:800;text-transform:uppercase;line-height:1;letter-spacing:-.02em;font-size:150px;white-space:nowrap;color:#C9B37E">Wellness</div></div>`,
'04':head+`<div class="b" style="inset:0;background:#DED6BF"></div>
<div class="b" style="left:560px;top:0;width:520px;height:530px;background:url('${REC}c04-yoga.jpg') 50% 55%/cover no-repeat"></div><div class="b" style="left:560px;top:540px;width:520px;height:540px;background:url('${REC}c04-imersao.jpg') 50% 40%/cover no-repeat"></div>
<div class="pn" style="left:50px;top:44px;width:534px;height:1127px;transform:scale(.88);transform-origin:0 0"><div><div class="ey" style="color:#8B714E;font-size:18px">Zion Wellness Club</div><div class="h i" style="font-size:34px;color:#1B2117;font-weight:600;margin-top:6px">Seja um investidor</div></div><div style="flex:1"></div><div class="ey" style="color:#8B714E">Mercado em expansão</div>
<div class="h" style="font-size:44px;color:#1B2117;margin-top:20px">Invista no mercado de experiências, longevidade e bem&#8209;estar.</div>
<div class="rule" style="margin:26px 0;background:#8B714E"></div>
<div style="font-size:29px;line-height:1.36;color:#2a3324">Empreendimentos conectados à saúde, ao wellness, à natureza e à longevidade ganham cada vez mais espaço no Brasil e no mundo. Spa, relax, longevidade e recovery, na natureza.</div>
<div class="i" style="font-size:34px;line-height:1.26;color:#1B2117;font-weight:700;margin-top:30px;padding-left:20px;border-left:4px solid #8B714E">E você tem a oportunidade de fazer parte desse movimento.</div>
<div style="flex:1"></div><div class="fn" style="color:#5b5640">Imagens ilustrativas.</div></div>`,
'05':head+`<div class="b" style="inset:0;background:#1B2117"></div>${header()}
<div class="b" style="left:0;top:96px;width:1080px;height:430px;background:url('${REC}c05-faixa.jpg') 50% 50%/cover no-repeat"></div>
<div class="pn" style="left:70px;top:552px;width:940px;height:500px;justify-content:center"><div class="ey" style="font-size:16px;line-height:1.7">Glamping em operação &nbsp;+&nbsp; Wellness Club em projeto</div>
<div class="h" style="font-size:50px;color:#FEF5F0;margin:14px 0 24px">Dois conceitos. Uma oportunidade de investimento.</div>
<div style="display:flex;gap:30px;font-size:29px;line-height:1.2;color:#FEF5F0"><div style="flex:1.1"><div style="margin-bottom:8px"><span class="dot"></span>Hospedagem de experiência</div><div style="margin-bottom:8px"><span class="dot"></span>Day Spa</div><div style="margin-bottom:8px"><span class="dot"></span>Circuitos de bem-estar</div></div><div style="flex:1"><div style="margin-bottom:8px"><span class="dot"></span>Massagens</div><div style="margin-bottom:8px"><span class="dot"></span>Retiros e imersões</div><div style="margin-bottom:8px"><span class="dot"></span>Experiências privativas</div></div></div>
<div class="i" style="font-size:34px;line-height:1.25;color:#C9B37E;margin-top:16px">Diferentes fontes potenciais de receita em um único empreendimento.</div></div>`,
'06':head+`<div class="b" style="inset:0;background:#1B2117"></div>${header()}
<div class="b" style="left:0;top:96px;width:1080px;height:470px;background:url('${REC}c06-aerea-floresta.jpg') 55% 52%/cover no-repeat"></div>
<div class="pn" style="left:70px;top:592px;width:940px;height:460px;justify-content:center"><div class="ey">Glamping</div>
<div class="h" style="font-size:56px;color:#FEF5F0;margin-top:14px">Seja um investidor de glamping e wellness.</div>
<div class="rule" style="margin:22px 0"></div>
<div style="font-size:30px;line-height:1.3;color:#e6e0cf">Hospedagem de experiência na natureza, com conforto, privacidade e bem-estar.</div>
<div class="i h" style="font-size:34px;color:#C9B37E;margin-top:20px;font-weight:600">A Zion já opera glamping desde 2020.</div></div>`,
'09':head+`<div class="b" style="inset:0;background:#1B2117"></div>${header()}
<div class="b" style="left:0;top:96px;width:1080px;height:350px;background:url('${REC}c09-faixa.jpg') 50% 50%/cover no-repeat"></div>
<div class="pn" style="left:70px;top:468px;width:1093px;height:698px;transform:scale(.86);transform-origin:0 0;justify-content:center"><div class="h" style="font-size:50px;color:#FEF5F0">Um destino para todas<br>as estações do ano.</div>
<div class="i" style="font-size:32px;color:#C9B37E;margin:12px 0 20px">Conheça o que estamos planejando construir:</div>
<div style="display:flex;gap:24px;font-size:29px;line-height:1.2;color:#FEF5F0"><div style="flex:1.15"><div style="margin-bottom:8px"><span class="dot"></span>Piscina aquecida parcialmente coberta</div><div style="margin-bottom:8px"><span class="dot"></span>Saunas seca e úmida</div><div style="margin-bottom:8px"><span class="dot"></span>Circuito de imersão fria</div><div style="margin-bottom:8px"><span class="dot"></span>Ofurôs</div></div><div style="flex:.85"><div style="margin-bottom:8px"><span class="dot"></span>Espaço de massagens</div><div style="margin-bottom:8px"><span class="dot"></span>Yoga e meditação</div><div style="margin-bottom:8px"><span class="dot"></span>Wellness Bar &amp; Lounge</div></div></div>
<div class="h" style="font-size:33px;line-height:1.2;color:#C9B37E;margin-top:12px;font-weight:600">Áreas de spa, relax, longevidade e recovery (recuperação), em meio à natureza.</div>
<div class="fn" style="color:#b8c0ae;margin-top:16px">Imagens conceituais. Projeto em desenvolvimento.<br>Os equipamentos apresentados estão sujeitos à validação final do projeto e do orçamento.</div></div>`};
function auto(n){let h=fs.readFileSync(D+`/src/card-${n}.html`,'utf8');
 h=h.replace(/body\{width:1080px;height:1350px/,'body{width:1080px;height:1080px').replace(/height:1350px/g,'height:1080px');
 h=h.replace(/(class="pn" style="[^"]*?)height:(\d+)px/g,(m,a,H)=>+H>=900&&n!=='08'?`${a}height:${+H-270}px`:m);
 h=h.replace('/producao/zion-wellness-founders/v01/fotos-novas/floripa-banheira.jpg','/producao/zion-wellness-founders/v02/fotos-recortadas/c02-banheira.jpg')
  .replace('/producao/zion-wellness-founders/v01/fotos-novas/glamping-bolha-ofuro.jpg','/producao/zion-wellness-founders/v02/fotos-recortadas/c07-bolha-ofuro.jpg')
  .replace('/producao/zion-wellness-founders/v01/fotos-novas/piscina-circular-floresta.jpg','/producao/zion-wellness-founders/v02/fotos-recortadas/c11-piscina-circular.jpg');
 if(n==='08'){h=h.replace(/<div class="b" style="left:560px;top:980px[^>]*><\/div>\n?/,'').replace('left:580px;top:50px;width:440px;height:920px','left:580px;top:50px;width:440px;height:980px');}
 return h;}
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080}});
for(let i=1;i<=12;i++){const n=String(i).padStart(2,'0');const f=D+`/src-sq/card-${n}.html`;
 fs.writeFileSync(f,manual[n]||auto(n));await p.goto('file://'+f);await p.waitForTimeout(600);
 if(n==='01'){await p.evaluate(()=>{const e=document.getElementById('fit');let s=150;while(e.getBoundingClientRect().height>690&&s>60){s-=4;e.style.fontSize=s+'px'}})}
 await p.screenshot({path:D+`/cards-sq/zion-founders-v02-sq-card-${n}.png`});}
await b.close();console.log('ok')})();
