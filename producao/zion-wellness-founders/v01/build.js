// ZION WELLNESS RETREAT | FOUNDERS V01 · carrossel de 8 cards 1080x1350
// Matriz: Carrossel C campeão (docs/ads/inscricao-270/campeao-narrativa/build.js): Playfair Display + Aventa,
// blocos verde/dourado/oliva/lilás/bege, botão amarelo, lua crescente + estrela, fotos reais da Zion.
// Uso: node build.js   (gera cards/zion-founders-v01-card-0N.png, src/card-0N.html e previa.jpg)
// Imagens conceituais do empreendimento: coloque em fotos-novas/ (nomes em CONCEITO abaixo). Sem arquivo, o encaixe aparece como "aguardando".
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const D=__dirname, R=path.resolve(D,'../../..'), DOCS=R+'/docs', FN=D+'/fotos-novas', FL=R+'/producao/venda-operacao-floripa/fotos';
const U=p=>'file://'+p;
const N=n=>FN+'/'+n+'.jpg';
const ex=f=>fs.existsSync(f)?f:null;
// fotos reais (Florianópolis = pasta venda-operacao-floripa/fotos; palmeiras + piscina)
const F={aerea:ex(N('aerea-bolhas-piscina'))||FL+'/AEREA.jpg',arco:FL+'/IMG_1907.jpg',cama:FL+'/IMG_1908.jpg',palmeiras:FL+'/IMG_1914.jpg',piscina:FL+'/IMG_1916.jpg',
  cesta:FL+'/IMG_8101.jpg',yoga:DOCS+'/assets/operacoes/op13.webp',poente:DOCS+'/assets/store/noturna.webp'};
// imagens novas (a fornecer por Bruno)
const CONCEITO={aerea:ex(FN+'/conceito-aerea.jpg')||ex(FN+'/conceito-aerea.png'),
  cta:ex(FN+'/conceito-cta.jpg')||ex(FN+'/conceito-cta.png'),
  card3:ex(FN+'/wellness-imersao-fria.jpg')||ex(FN+'/wellness-imersao-fria.png')};
const LOGO=DOCS+'/brand/zion-logo-claro.png';
const G='#133107',Y='#947620',O='#5a5529',PU='#8f688f',BE='#d5c1bc',YL='#ffed00',GD='#d9c27a';
const css=`@font-face{font-family:P;src:url(${U(DOCS)}/trilha1/apresentacao/_motor/fonts/playfair-display-latin-wght-normal.woff2);font-weight:400 900}
@font-face{font-family:A;src:url(${U(DOCS)}/assets/fonts/aventa.woff2);font-weight:300 900}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#0c1608}
.b{position:absolute}.ph{position:absolute;background-size:cover;background-repeat:no-repeat}
.w{font-family:A;font-weight:800;text-transform:uppercase;text-align:center;line-height:1.1;letter-spacing:.01em;transform:scaleX(1.12)}
.s{font-family:P;line-height:1.12}.sc{text-align:center}
.chip{position:absolute;background:#fff;color:#111;font-family:P;font-weight:800;text-transform:uppercase;font-size:26px;padding:10px 24px;border-radius:14px;letter-spacing:.02em}
.btn{position:absolute;display:flex;align-items:center;justify-content:center;text-align:center}
.tag{font-family:A;font-weight:800;letter-spacing:.3em;text-transform:uppercase;text-align:center}
.dot{display:inline-block;width:11px;height:11px;border-radius:50%;background:${GD};margin-right:14px;vertical-align:middle}`;
const img=(f,x,y,w,h,pos='center')=>`<div class="ph" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;background-image:url('${U(f)}');background-position:${pos}"></div>`;
// lua crescente + estrela (motivo dos carrosséis campeões)
const moon=(x,y,s,rot=0,col='#fff')=>`<svg class="b" style="left:${x}px;top:${y}px;width:${s}px;height:${s}px;transform:rotate(${rot}deg)" viewBox="0 0 100 100"><defs><mask id="m${x}${y}"><rect width="100" height="100" fill="#fff"/><circle cx="62" cy="50" r="40" fill="#000"/></mask></defs><circle cx="50" cy="50" r="46" fill="${col}" mask="url(#m${x}${y})"/><path d="M62 38 L64.5 47.5 L74 50 L64.5 52.5 L62 62 L59.5 52.5 L50 50 L59.5 47.5 Z" fill="${col}"/></svg>`;
const slot=(x,y,w,h,txt)=>`<div class="b" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;border:3px dashed ${GD};background:#0e1d0a;display:flex;align-items:center;justify-content:center;text-align:center;padding:40px"><div style="font-family:A;font-weight:800;text-transform:uppercase;letter-spacing:.12em;color:${GD};font-size:28px;line-height:1.35">${txt}</div></div>`;
const sig=(x,y,w,col='#fff')=>`<div class="b sc" style="left:${x}px;top:${y}px;width:${w}px;font-family:A;font-weight:800;text-transform:uppercase;color:${col};letter-spacing:.26em;font-size:24px;line-height:1.5">ZION WELLNESS RETREAT<br><span style="color:${col};letter-spacing:.5em;font-size:30px">FOUNDERS</span></div>`;

const cards=[
// 01 · CONVITE AO INVESTIMENTO
`<div class="b" style="left:0;top:0;width:560px;height:1350px;background:${Y}"></div>
${img(F.aerea,560,0,520,1350,'50% 40%')}
<div class="b tag" style="left:30px;width:500px;top:70px;font-size:20px;color:#0b0b0b">Oportunidade de investimento</div>
<div class="b s" style="left:44px;width:480px;top:130px;font-size:56px;font-weight:900;color:#0b0b0b;text-transform:uppercase;line-height:1.08">Seja um sócio fundador do Zion Wellness Retreat.</div>
<div class="b s" style="left:44px;width:470px;top:520px;font-size:42px;color:#fff;line-height:1.18">Invista no futuro do bem-estar e da longevidade.</div>
<div class="b tag" style="left:30px;width:500px;top:790px;font-size:21px;color:#0b0b0b;letter-spacing:.2em;line-height:1.6">Florianópolis<br>|<br>Santa Catarina</div>
<div class="b" style="left:50px;top:1020px;width:460px;height:190px;border-radius:44px;background:#000"></div>
${sig(50,1056,460)}
${moon(440,1180,190,150)}`,
// 02 · O NOVO LUXO
`${img(F.palmeiras,0,0,1080,1350,'50% 30%')}
<div class="b" style="left:0;top:0;width:1080px;height:240px;background:linear-gradient(180deg,rgba(8,16,5,.72),rgba(8,16,5,0))"></div>
<div class="b tag" style="left:0;right:0;top:64px;font-size:22px;color:#fff">Zion Wellness Retreat · Founders</div>
<div class="b" style="left:0;top:800px;width:1080px;height:550px;background:${BE}"></div>
<div class="b w" style="left:70px;right:70px;top:850px;font-size:56px;color:${G}">O novo luxo está na natureza.</div>
<div class="b s sc" style="left:100px;right:100px;top:1020px;font-size:34px;color:#232c0a;line-height:1.25">O mundo está redescobrindo o valor da saúde, do bem-estar, da longevidade e da qualidade de vida.</div>
<div class="b s sc" style="left:100px;right:100px;top:1224px;font-size:38px;font-weight:800;color:${Y};font-style:italic">O verdadeiro luxo é viver melhor.</div>`,
// 03 · OPORTUNIDADE DE MERCADO
`<div class="b" style="left:0;top:0;width:514px;height:1350px;background:${Y}"></div>
<div class="b w" style="left:34px;width:446px;top:96px;font-size:44px;color:#fff;line-height:1.08">Invista em um mercado em expansão.</div>
<div class="b s" style="left:36px;width:442px;top:400px;font-size:34px;color:#fff;line-height:1.22">Empreendimentos conectados à saúde, ao wellness, à natureza e à longevidade ganham cada vez mais espaço no Brasil e no mundo.</div>
<div class="b btn s" style="left:44px;width:426px;top:900px;height:290px;border-radius:44px;background:#000;color:#fff;font-size:40px;line-height:1.18;padding:0 30px">E você tem a oportunidade de fazer parte desse movimento.</div>
${img(N('yoga-floresta'),514,0,566,650,'50% 60%')}
${img(N('imersao-fria'),514,650,566,700,'50% 40%')}
<div class="chip" style="left:544px;top:580px">Yoga</div><div class="chip" style="left:544px;top:1200px">Imersão fria</div><div class="b" style="left:544px;top:1300px;color:#fff;font-family:A;font-weight:600;font-size:15px;text-shadow:0 1px 4px #000">Imagens ilustrativas</div>
${moon(470,60,110,200)}`,
// 04 · MODELO DE NEGÓCIO
`<div class="b" style="left:0;top:0;width:1080px;height:300px;background:${G}"></div>
<div class="b w" style="left:70px;right:70px;top:62px;font-size:44px;color:#fff;line-height:1.1">Dois conceitos.<br>Uma oportunidade de investimento.</div>
<div class="b w" style="left:0;right:0;top:232px;font-size:30px;color:${GD};letter-spacing:.06em">Glamping + Wellness Retreat</div>
${img(F.cama,0,300,540,640,'50% 50%')}
<div class="b" style="left:540px;top:300px;width:540px;height:640px;background:${O}"></div>
<div class="chip" style="left:24px;top:850px">Glamping · em operação</div>
<div class="b w" style="left:560px;width:500px;top:330px;font-size:25px;color:${GD};letter-spacing:.04em;line-height:1.2">Wellness Retreat · em projeto</div>
<div class="b s" style="left:575px;width:480px;top:408px;font-size:33px;color:#fff;line-height:1.5">${['Hospedagem de experiência','Day Spa','Circuitos de bem-estar','Massagens','Retiros e imersões','Experiências privativas'].map(t=>`<div><span class="dot"></span>${t}</div>`).join('')}</div>
<div class="b" style="left:0;top:940px;width:1080px;height:410px;background:${BE}"></div>
<div class="b s sc" style="left:90px;right:90px;top:1010px;font-size:46px;font-weight:800;color:${G};line-height:1.18">Diferentes fontes potenciais de receita em um único empreendimento.</div>
<div class="b tag" style="left:0;right:0;top:1250px;font-size:20px;color:#232c0a;letter-spacing:.22em">Zion Wellness Retreat · Founders</div>
${moon(900,1180,150,20,'#947620')}`,
// 05 · CREDIBILIDADE E EXPANSÃO
`${img(F.arco,0,0,540,640,'50% 50%')}${img(F.piscina,540,0,540,640,'50% 50%')}
<div class="chip" style="left:24px;top:556px">Zion Florianópolis</div><div class="chip" style="left:564px;top:556px">Operação existente</div>
<div class="b" style="left:0;top:640px;width:1080px;height:710px;background:${PU}"></div>
<div class="b s sc" style="left:70px;right:70px;top:690px;font-size:50px;font-weight:900;color:#0b0b0b;text-transform:uppercase;line-height:1.08">Não estamos começando do zero. Estamos expandindo.</div>
<div class="b s sc" style="left:90px;right:90px;top:905px;font-size:29px;color:#fff;line-height:1.28">A Zion já opera em Florianópolis com seu conceito de hospedagem imersiva na natureza.<br><br>Agora, estamos preparando a expansão da nossa unidade, integrando o glamping a um novo espaço dedicado ao wellness.</div>
<div class="b s sc" style="left:90px;right:90px;top:1228px;font-size:33px;font-weight:800;color:#0b0b0b;line-height:1.15;font-style:italic">Uma operação existente. Uma nova oportunidade de negócio.</div>
${moon(470,560,140,90)}`,
// 06 · O FUTURO EMPREENDIMENTO
`<div class="b" style="left:0;top:0;width:1080px;height:1350px;background:${G}"></div>
<div class="b w" style="left:70px;right:70px;top:46px;font-size:38px;color:#fff;line-height:1.08">Um destino para todas<br>as estações do ano.</div>
${CONCEITO.aerea?img(CONCEITO.aerea,0,170,1080,520,'50% 50%'):`${img(N('sauna'),0,170,540,520,'50% 45%')}${img(N('ofuro'),540,170,540,260,'40% 50%')}${img(N('massagem-spa'),540,430,540,260,'50% 35%')}<div class="chip" style="left:22px;top:560px;font-size:20px;padding:6px 16px">Saunas</div><div class="chip" style="left:562px;top:360px;font-size:20px;padding:6px 16px">Ofurôs</div><div class="chip" style="left:562px;top:620px;font-size:20px;padding:6px 16px">Massagens</div>`}
<div class="b" style="left:22px;top:640px;background:rgba(0,0,0,.6);color:#fff;font-family:A;font-weight:600;font-size:17px;padding:6px 14px;border-radius:6px">Imagem conceitual. Projeto em desenvolvimento.</div>
<div class="b s" style="left:60px;width:960px;top:722px;font-size:32px;color:${GD};font-style:italic">Conheça o que estamos planejando construir:</div>
<div class="b s" style="left:60px;width:500px;top:790px;font-size:30px;color:#fff;line-height:1.55">${['Piscina aquecida parcialmente coberta','Saunas seca e úmida','Circuito de imersão fria','Ofurôs'].map(t=>`<div><span class="dot"></span>${t}</div>`).join('')}</div>
<div class="b s" style="left:575px;width:480px;top:790px;font-size:30px;color:#fff;line-height:1.55">${['Espaço de massagens','Yoga e meditação','Wellness Bar &amp; Lounge'].map(t=>`<div><span class="dot"></span>${t}</div>`).join('')}</div>
<div class="b" style="left:60px;right:60px;top:1060px;height:2px;background:${Y}"></div>
<div class="b s sc" style="left:70px;right:70px;top:1090px;font-size:36px;color:#fff;line-height:1.2;font-weight:700">Natureza, saúde, longevidade e relaxamento em um único destino.</div>
<div class="b sc" style="left:70px;right:70px;top:1236px;font-family:A;font-weight:500;font-size:18px;line-height:1.4;color:#cfd6c4">Imagem conceitual. Projeto em desenvolvimento.<br>Os equipamentos apresentados estão sujeitos à validação final do projeto e do orçamento.</div>`,
// 07 · DESEJO E PERTENCIMENTO
`${img(F.poente,0,0,1080,760,'50% 40%')}
<div class="b" style="left:0;top:760px;width:1080px;height:590px;background:${PU}"></div>
<div class="b s sc" style="left:60px;right:60px;top:800px;font-size:44px;font-weight:900;color:#0b0b0b;text-transform:uppercase;line-height:1.08">Imagine ser sócio de um lugar onde você também gostaria de estar.</div>
<div class="b s sc" style="left:80px;right:80px;top:1010px;font-size:28px;color:#fff;line-height:1.26">Estamos selecionando empresários e potenciais investidores que desejam participar do próximo capítulo da Zion.<br>Uma oportunidade de conectar negócios, natureza, propósito e qualidade de vida.</div>
<div class="b w" style="left:60px;right:60px;top:1268px;font-size:36px;color:#fff">Mais do que investir. Fazer parte.</div>
${moon(-30,300,380,0)}`,
// 08 · CONVERSÃO
`<div class="b" style="left:0;top:0;width:572px;height:1030px;background:${Y}"></div>
${CONCEITO.cta?img(CONCEITO.cta,572,0,508,1350,'50% 50%'):img(N('piscina-circular-floresta'),572,0,508,1350,'50% 50%')+'<div class="b" style="left:592px;top:1300px;color:#fff;font-family:A;font-weight:600;font-size:15px;text-shadow:0 1px 4px #000">Imagem ilustrativa</div>'}
<div class="b" style="left:0;top:1030px;width:572px;height:320px;background:${G}"></div>
<div class="b tag" style="left:36px;width:500px;top:56px;font-size:20px;color:#0b0b0b">Zion Wellness Retreat</div>
<div class="b s sc" style="left:36px;width:500px;top:104px;font-size:41px;font-weight:900;color:#0b0b0b;text-transform:uppercase;line-height:1.08">Seja um sócio fundador do Zion Wellness Retreat em Florianópolis.</div>
<div class="b s sc" style="left:40px;width:492px;top:430px;font-size:29px;color:#0b0b0b;line-height:1.24">Conheça o projeto, o modelo de negócio e a possibilidade de participação societária.</div>
<div class="b btn s" style="left:50px;width:472px;top:690px;height:300px;border-radius:52px;background:${YL};color:#0b0b0b;font-family:A;font-weight:800;font-size:44px;letter-spacing:.04em;line-height:1.12;text-transform:uppercase;padding:0 24px">Inscreva-se como investidor</div>
${sig(36,1066,500,'#fff')}
<div class="b tag" style="left:20px;width:540px;top:1230px;font-size:15px;color:${GD};letter-spacing:.14em">Florianópolis | Santa Catarina | Brasil</div>
<div class="b sc" style="left:20px;width:540px;top:1274px;font-family:A;font-weight:500;font-size:15px;color:#cfd6c4">Projeto em desenvolvimento.</div>
${moon(505,1010,140,160)}`
];

(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(let i=0;i<cards.length;i++){const n=String(i+1).padStart(2,'0');
 const html=`<!doctype html><meta charset=utf-8><style>${css}</style><body>${cards[i]}</body>`;
 const f=`${D}/src/card-${n}.html`;fs.writeFileSync(f,html);
 await p.goto('file://'+f);await p.waitForTimeout(500);
 await p.screenshot({path:`${D}/cards/zion-founders-v01-card-${n}.png`});}
await b.close();console.log('ok',CONCEITO);})();
