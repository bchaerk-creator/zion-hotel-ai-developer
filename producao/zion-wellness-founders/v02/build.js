// ZION WELLNESS RETREAT | FOUNDERS · V02 visual: meia foto (vertical/diagonal) + painel sólido com texto em Playfair Display. Nenhum texto sobre foto.
// Uso: node build.js  → cards/zion-founders-v02-card-0N.png, src/card-0N.html
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const D=__dirname, R=path.resolve(D,'../../..'), DOCS=R+'/docs', FN=R+'/producao/zion-wellness-founders/v01/fotos-novas', FL=R+'/producao/venda-operacao-floripa/fotos';
const U=p=>'file://'+p, N=n=>FN+'/'+n+'.jpg';
const M='#1B2117',K='#040605',C='#FEF5F0',S='#DED6BF',T='#8B714E',GD='#C9B37E',YL='#ffed00';
const css=`@font-face{font-family:P;src:url(${U(DOCS)}/trilha1/apresentacao/_motor/fonts/playfair-display-latin-wght-normal.woff2);font-weight:400 900;font-style:normal}
@font-face{font-family:P;src:url(${U(DOCS)}/trilha1/apresentacao/_motor/fonts/playfair-display-latin-wght-italic.woff2);font-weight:400 900;font-style:italic}
@font-face{font-family:A;src:url(${U(DOCS)}/assets/fonts/aventa.woff2);font-weight:300 900}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:P}
.b{position:absolute}.pn{position:absolute;display:flex;flex-direction:column}
.ey{font-family:A;font-weight:800;font-size:18px;letter-spacing:.32em;text-transform:uppercase;color:${GD}}
.h{font-weight:700;line-height:1.1;letter-spacing:-.005em}.i{font-style:italic}
.rule{width:72px;height:3px;background:${GD}}
.dot{display:inline-block;width:9px;height:9px;border-radius:50%;background:${GD};margin-right:14px;vertical-align:middle;position:relative;top:-2px}
.fn{font-family:A;font-weight:500;font-size:15px;line-height:1.45;letter-spacing:.02em}`;
const ph=(f,x,y,w,h,pos='50% 50%',clip='')=>`<div class="b" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:url('${U(f)}') ${pos}/cover no-repeat;${clip?`clip-path:polygon(${clip});`:''}"></div>`;
const pn=(x,y,w,h,inner,extra='')=>`<div class="pn" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;${extra}">${inner}</div>`;
const logo=w=>`<img src="${U(DOCS)}/brand/zion-logo-claro.png" style="width:${w}px;display:block">`;
const sig=c=>`<div style="font-family:A;font-weight:800;text-transform:uppercase;color:${c};letter-spacing:.26em;font-size:20px;line-height:1.6">Zion Wellness Retreat<br><span style="letter-spacing:.5em;font-size:26px;color:${GD}">Founders</span></div>`;
const li=a=>a.map(t=>`<div style="margin-bottom:10px"><span class="dot"></span>${t}</div>`).join('');

const brand=(a,b)=>`<div><div class="ey" style="color:${a};font-size:18px">Zion Wellness Retreat</div><div class="h i" style="font-size:34px;color:${b};font-weight:600;margin-top:6px">Seja um investidor</div></div>`;
const band=`<div class="b" style="left:0;top:0;width:1080px;height:110px;background:${M};display:flex;flex-direction:column;align-items:center;justify-content:center"><div class="ey" style="font-size:18px">Zion Wellness Retreat</div><div class="h i" style="font-size:34px;color:${C};font-weight:600;margin-top:4px">Seja um investidor</div></div>`;
const cards=[
// 01 convite · bolha inteira + WELLNESS gigante
`<div class="b" style="inset:0;background:${M}"></div>
<div class="b" id="big" style="left:0;top:0;width:1080px;height:430px;display:flex;flex-direction:column;align-items:center;justify-content:center">
<div class="ey" style="font-size:14px;margin-bottom:6px;color:${C};letter-spacing:.26em">Zion Wellness Retreat · Apresentação reservada a investidores</div>
<div class="h" style="font-size:112px;line-height:1.02;color:${C};text-align:center;margin-top:8px;font-weight:800;letter-spacing:-.015em">Seja um <span style="color:${GD};font-style:italic">sócio</span><br>investidor</div>
<div class="i" style="font-size:36px;line-height:1.15;color:${GD};text-align:center;margin-top:18px">no próximo empreendimento em Florianópolis.</div></div>
<img src="${U(FN)}/aerea-bolhas-piscina.jpg" class="b" style="left:400px;top:430px;width:680px;height:920px;object-fit:contain;background:#0c120a">
<div class="b" id="side" style="left:36px;top:450px;width:350px;height:880px;display:flex;align-items:center;justify-content:center"><div style="writing-mode:vertical-rl;transform:rotate(180deg);font-weight:800;text-transform:uppercase;line-height:1;letter-spacing:-.02em;font-size:168px;white-space:nowrap;color:${GD}">Wellness</div></div>`,
// 02 sócio fundador · foto à direita, borda diagonal
`<div class="b" style="inset:0;background:${M}"></div>
${ph(N('floripa-banheira'),520,0,560,1350,'50% 50%','84px 0,100% 0,100% 100%,0 100%')}
${pn(64,64,440,1222,`${logo(250)}<div style="margin-top:44px">${brand(GD,C)}</div><div style="flex:1"></div><div class="ey" style="color:${GD};font-size:16px;line-height:1.7">Reservado a investidores</div>
<div class="h" style="font-size:54px;color:${C};margin-top:22px">Seja um sócio fundador do Zion Wellness Retreat.</div>
<div class="rule" style="margin:30px 0"></div>
<div class="i" style="font-size:33px;line-height:1.25;color:${GD}">Invista no futuro do bem-estar e da longevidade.</div>
<div class="ey" style="color:${C};font-size:15px;line-height:1.9;margin:38px 0 46px">Florianópolis<br>Santa Catarina</div>${sig(C)}`)}`,
// 02 novo luxo · foto à esquerda, diagonal
`<div class="b" style="inset:0;background:${C}"></div>
${ph(FL+'/IMG_1914.jpg',0,0,580,1350,'50% 50%','0 0,100% 0,88% 100%,0 100%')}
${pn(610,0,410,1350,`<div style="margin-top:84px">${brand(T,M)}</div><div style="flex:1"></div>
<div class="h" style="font-size:58px;color:${M};margin-top:22px">O novo luxo está na natureza.</div>
<div class="rule" style="margin:32px 0;background:${T}"></div>
<div style="font-size:28px;line-height:1.38;color:#2a3324">O mundo está redescobrindo o valor da saúde, do bem-estar, da longevidade e da qualidade de vida.</div>
<div class="i h" style="font-size:35px;color:${T};margin-top:34px;font-weight:600">O verdadeiro luxo é viver melhor.</div><div style="flex:1"></div>`)}`,
// 03 mercado · texto à esquerda, duas fotos empilhadas à direita
`<div class="b" style="inset:0;background:${S}"></div>
${ph(N('yoga-floresta'),520,0,560,650,'50% 60%')}${ph(N('imersao-fria'),520,662,560,688,'50% 35%')}
${pn(60,0,420,1350,`<div style="margin-top:84px">${brand(T,M)}</div><div style="flex:1"></div><div class="ey" style="color:${T}">Mercado em expansão</div>
<div class="h" style="font-size:44px;color:${M};margin-top:20px">Invista no mercado de experiências, longevidade e bem&#8209;estar.</div>
<div class="rule" style="margin:30px 0;background:${T}"></div>
<div style="font-size:29px;line-height:1.36;color:#2a3324">Empreendimentos conectados à saúde, ao wellness, à natureza e à longevidade ganham cada vez mais espaço no Brasil e no mundo. Spa, relax, longevidade e recovery, na natureza.</div>
<div class="i" style="font-size:34px;line-height:1.26;color:${M};font-weight:700;margin-top:34px;padding-left:20px;border-left:4px solid ${T}">E você tem a oportunidade de fazer parte desse movimento.</div>
<div style="flex:1"></div><div class="fn" style="color:#5b5640">Imagens ilustrativas.</div><div style="height:50px"></div>`)}`,
// 04 modelo · duas fotos em diagonal + painel
`<div class="b" style="inset:0;background:${M}"></div><div class="b" style="left:0;top:110px;width:1080px;height:530px;background:${GD}"></div>${band}
${ph(N('floripa-arco-cama'),0,110,680,530,'50% 55%','0 0,650px 0,430px 100%,0 100%')}
${ph(N('sauna'),400,110,680,530,'78% 52%','262px 0,100% 0,100% 100%,42px 100%')}
${pn(70,672,940,660,`<div style="flex:1"></div><div class="ey" style="font-size:16px;line-height:1.7">Glamping em operação &nbsp;+&nbsp; Wellness Retreat em projeto</div>
<div class="h" style="font-size:54px;color:${C};margin:18px 0 30px">Dois conceitos. Uma oportunidade de investimento.</div>
<div style="display:flex;gap:30px;font-size:30px;line-height:1.2;color:${C}"><div style="flex:1.1">${li(['Hospedagem de experiência','Day Spa','Circuitos de bem-estar'])}</div><div style="flex:1">${li(['Massagens','Retiros e imersões','Experiências privativas'])}</div></div>
<div class="i" style="font-size:36px;line-height:1.25;color:${GD};margin-top:22px">Diferentes fontes potenciais de receita em um único empreendimento.</div><div style="flex:1"></div>`)}`,
// G1 glamping · foto aérea larga em cima + painel
`<div class="b" style="inset:0;background:${M}"></div>${band}
${ph(N('glamping-aerea-floresta'),0,110,1080,650,'55% 52%')}
${pn(70,790,940,540,`<div class="ey">Glamping</div>
<div class="h" style="font-size:60px;color:${C};margin-top:16px">Seja um investidor de glamping e wellness.</div>
<div class="rule" style="margin:26px 0"></div>
<div style="font-size:31px;line-height:1.3;color:#e6e0cf">Hospedagem de experiência na natureza, com conforto, privacidade e bem-estar.</div>
<div class="i h" style="font-size:36px;color:${GD};margin-top:26px;font-weight:600">A Zion já opera glamping desde 2020.</div>`)}`,
// G2 glamping · foto vertical à esquerda + painel
`<div class="b" style="inset:0;background:${M}"></div>
${ph(N('glamping-bolha-ofuro'),0,0,520,1350,'50% 55%','0 0,100% 0,86% 100%,0 100%')}
${pn(590,60,440,1230,`${brand(GD,C)}<div style="flex:1"></div><div class="ey">O conceito</div>
<div class="h" style="font-size:48px;color:${C};margin-top:16px">Glamping: natureza com conforto e bem-estar.</div>
<div class="rule" style="margin:28px 0"></div>
<div style="font-size:29px;line-height:1.33;color:#e6e0cf">Bubble transparente, deck privativo e ofurô, no meio da natureza.</div>
<div class="i h" style="font-size:36px;color:${GD};margin-top:28px;font-weight:600">Hospedagem de experiência.</div>
<div style="flex:1"></div><div class="fn" style="color:#b8c0ae">Foto real da operação Zion.</div>`)}`,
// 05 credibilidade · foto vertical esquerda + foto menor + texto
`<div class="b" style="inset:0;background:${C}"></div>
${ph(FL+'/IMG_1907.jpg',0,0,520,1350,'45% 50%','0 0,100% 0,88% 100%,0 100%')}
${ph(FL+'/IMG_1916.jpg',560,980,520,370,'50% 55%')}
${pn(580,50,440,920,`${brand(T,M)}<div class="ey" style="color:${T};margin-top:34px">Zion Florianópolis</div>
<div class="h" style="font-size:46px;color:${M};margin-top:16px">Não estamos começando do zero. Estamos expandindo.</div>
<div class="rule" style="margin:26px 0;background:${T}"></div>
<div style="font-size:28px;line-height:1.32;color:#2a3324">A Zion já opera em Florianópolis com seu conceito de hospedagem imersiva na natureza.<br><br>A Zion está em expansão. A primeira etapa é o Zion Wellness Retreat, em Florianópolis, integrando o glamping a um novo espaço dedicado ao wellness.</div>
<div class="i h" style="font-size:33px;color:${T};margin-top:28px;font-weight:600">Uma operação existente. Uma nova oportunidade de negócio.</div>`)}`,
// 06 futuro · três tiras em diagonal + painel
`<div class="b" style="inset:0;background:${M}"></div>
${band}${ph(N('sauna'),0,110,350,490,'70% 40%','0 0,350px 0,300px 490px,0 490px')}
${ph(N('ofuro'),316,110,400,490,'30% 50%','50px 0,400px 0,350px 490px,0 490px')}
${ph(N('massagem-spa'),682,110,398,490,'60% 50%','50px 0,398px 0,398px 490px,0 490px')}
${pn(70,634,940,700,`<div style="flex:1"></div><div class="h" style="font-size:50px;color:${C}">Um destino para todas<br>as estações do ano.</div>
<div class="i" style="font-size:32px;color:${GD};margin:14px 0 24px">Conheça o que estamos planejando construir:</div>
<div style="display:flex;gap:24px;font-size:29px;line-height:1.2;color:${C}"><div style="flex:1.15">${li(['Piscina aquecida parcialmente coberta','Saunas seca e úmida','Circuito de imersão fria','Ofurôs'])}</div><div style="flex:.85">${li(['Espaço de massagens','Yoga e meditação','Wellness Bar &amp; Lounge'])}</div></div>
<div class="h" style="font-size:34px;line-height:1.2;color:${GD};margin-top:14px;font-weight:600">Áreas de spa, relax, longevidade e recovery (recuperação), em meio à natureza.</div>
<div class="fn" style="color:#b8c0ae;margin-top:20px">Imagens conceituais. Projeto em desenvolvimento.<br>Os equipamentos apresentados estão sujeitos à validação final do projeto e do orçamento.</div><div style="flex:1"></div>`)}`,
// 07 pertencimento · foto à direita
`<div class="b" style="inset:0;background:${M}"></div>
${ph(DOCS+'/assets/store/noturna.webp',500,0,580,1350,'64% 50%','90px 0,100% 0,100% 100%,0 100%')}
${pn(64,0,420,1350,`<div style="margin-top:84px">${brand(GD,C)}</div><div style="flex:1"></div><div class="ey">Próximo capítulo</div>
<div class="h" style="font-size:41px;color:${C};margin-top:20px">Imagine ser sócio de um lugar onde você também gostaria de estar.</div>
<div class="rule" style="margin:28px 0"></div>
<div style="font-size:27px;line-height:1.34;color:#e6e0cf">Estamos selecionando empresários e potenciais investidores que desejam participar do próximo capítulo da Zion.<br><br>Uma oportunidade de conectar negócios, natureza, propósito e qualidade de vida.</div>
<div class="i h" style="font-size:36px;color:${GD};margin-top:34px;font-weight:600">Mais do que investir. Fazer parte.</div><div style="flex:1"></div>`)}`,
// 08 CTA · foto à esquerda, botão amarelo
`<div class="b" style="inset:0;background:${M}"></div>
${ph(N('piscina-circular-floresta'),0,0,520,1350,'50% 50%','0 0,100% 0,86% 100%,0 100%')}
${pn(590,60,440,1230,`${logo(210)}<div style="margin-top:36px">${brand(GD,C)}</div><div style="flex:1"></div>
<div class="h" style="font-size:41px;color:${C};margin-top:18px">Seja um sócio fundador do Zion Wellness Retreat em Florianópolis.</div>
<div style="font-size:26px;line-height:1.33;color:#e6e0cf;margin:24px 0 34px">Conheça o projeto, o modelo de negócio e a possibilidade de participação societária. Apresentação reservada a investidores.</div>
<div style="height:150px;border-radius:44px;background:${YL};color:#0b0b0b;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:800;font-size:32px;line-height:1.12;text-transform:uppercase;padding:0 26px;letter-spacing:.01em">Inscreva-se como investidor</div>
<div style="margin-top:40px">${sig(C)}</div>
<div class="ey" style="font-size:12px;color:${GD};letter-spacing:.14em;margin-top:24px;line-height:1.6">Florianópolis | Santa Catarina | Brasil</div>
<div class="fn" style="color:#b8c0ae;margin-top:8px">Projeto em desenvolvimento. Imagem ilustrativa.</div>`)}`
];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(let i=0;i<cards.length;i++){const n=String(i+1).padStart(2,'0');
 const f=`${D}/src/card-${n}.html`;fs.writeFileSync(f,`<!doctype html><meta charset=utf-8><style>${css}</style><body>${cards[i]}</body>`);
 await p.goto('file://'+f);await p.waitForTimeout(500);
 const o=await p.evaluate(()=>[...document.querySelectorAll('.pn')].map(e=>e.scrollHeight>e.clientHeight+1?`overflow ${e.scrollHeight}>${e.clientHeight}`:'ok'));
 console.log(n,o.join(','));
 await p.screenshot({path:`${D}/cards/zion-founders-v02-card-${n}.png`});}
await b.close();})();
