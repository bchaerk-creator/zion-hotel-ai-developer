# Gera teaser.html (páginas 1080x1350, formato dos cards) a partir das imagens reais/conceituais da landing.
import pathlib
R = pathlib.Path(__file__).resolve().parents[3] / "docs" / "wellness-founders"
IMG = (R / "img").as_uri(); BR = (R / "brand").as_uri(); FN = (R / "fonts").as_uri()
CSS = f"""
@font-face{{font-family:P;src:url({FN}/playfair-display-latin-wght-normal.woff2);font-weight:400 900}}
@font-face{{font-family:P;src:url({FN}/playfair-display-latin-wght-italic.woff2);font-weight:400 900;font-style:italic}}
@font-face{{font-family:A;src:url({FN}/aventa.woff2);font-weight:300 900}}
@page{{size:1080px 1350px;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
:root{{--p:#040605;--m:#1B2117;--c:#FEF5F0;--a:#DED6BF;--t:#8B714E;--g:#C9B37E}}
body{{font-family:P,Georgia,serif;color:var(--c);background:var(--m)}}
.pg{{width:1080px;height:1350px;position:relative;overflow:hidden;page-break-after:always;background:var(--m)}}
.pg.light{{background:var(--c);color:var(--m)}} .pg.sand{{background:var(--a);color:var(--m)}}
.ph{{position:absolute;background-size:cover;background-position:center}}
.ey{{font-family:A,Arial,sans-serif;font-weight:800;font-size:20px;letter-spacing:.3em;text-transform:uppercase;color:var(--g)}}
.light .ey,.sand .ey{{color:var(--t)}}
h1{{font-size:96px;line-height:1.02;font-weight:700}} h2{{font-size:64px;line-height:1.08;font-weight:700}}
h3{{font-size:38px;line-height:1.15;font-weight:700}}
p{{font-size:30px;line-height:1.45}} .it{{font-style:italic;color:var(--g)}} .light .it,.sand .it{{color:var(--t)}}
.sm{{font-family:A,Arial,sans-serif;font-size:19px;line-height:1.45;opacity:.78}}
.lg{{position:absolute;left:64px;top:56px;width:230px}}
.ft{{position:absolute;left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;font-family:A,Arial,sans-serif;font-size:17px;letter-spacing:.18em;text-transform:uppercase;opacity:.7}}
.box{{position:absolute;left:64px;right:64px}}
.stat{{border-left:4px solid var(--g);padding:6px 0 6px 28px;margin-bottom:30px}}
.stat b{{display:block;font-size:76px;color:var(--g);line-height:1}} .stat span{{font-family:A,Arial,sans-serif;font-size:24px;line-height:1.35;display:block;margin-top:8px}}
.chip{{display:inline-block;border:2px solid var(--g);color:var(--g);border-radius:40px;padding:12px 26px;font-family:A,Arial,sans-serif;font-weight:700;font-size:22px;margin:0 10px 12px 0}}
.num{{font-size:64px;color:var(--g);font-weight:700;line-height:1}}
.step{{display:flex;gap:28px;align-items:flex-start;margin-bottom:34px}}
.step .num{{min-width:80px}}
.tier{{border:2px solid rgba(201,179,126,.6);border-radius:18px;padding:26px 30px;margin-bottom:20px;display:flex;justify-content:space-between;align-items:center}}
.tier b{{font-size:44px;color:var(--g)}} .tier span{{font-family:A,Arial,sans-serif;font-size:22px;opacity:.85}}
.btn{{display:inline-block;background:#FFE600;color:#0b0b0b;font-family:A,Arial,sans-serif;font-weight:800;letter-spacing:.05em;text-transform:uppercase;padding:26px 40px;border-radius:50px;font-size:26px}}
"""
def pg(cls, inner, n):
    return f'<section class="pg {cls}">{inner}<div class="ft"><span>Zion Wellness Club · Natural Retreat</span><span>{n:02d}</span></div></section>'
def ph(img, l, t, w, h, extra=""):
    return f'<div class="ph" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;background-image:url({IMG}/{img});{extra}"></div>'
logo = f'<img class="lg" src="{BR}/zwc-horizontal-creme.png">'
logo_d = f'<img class="lg" src="{BR}/zwc-horizontal-verde.png">'
P = []
P.append(pg("", ph("hero-aerea.jpg",0,0,1080,1350,"background-position:center 30%;filter:brightness(.55)") + logo +
 '<div class="box" style="top:430px"><div class="ey">Apresentação reservada a investidores</div><br><h1>Seja um <span class="it">sócio</span> investidor de glamping e wellness.</h1><br><p>Zion Wellness Club · Florianópolis, Santa Catarina</p><p class="sm" style="margin-top:20px">Projeto em desenvolvimento. Imagens ilustrativas.</p></div>',1))
P.append(pg("light", ph("luxo-palmeiras.jpg",0,0,1080,720) + logo_d.replace('class="lg"','class="lg" style="top:760px"') +
 '<div class="box" style="top:850px"><div class="ey">Zion Wellness Club</div><h2 style="margin:18px 0 22px">O novo luxo está na natureza.</h2><p>O mundo está redescobrindo o valor da saúde, do bem-estar, da longevidade e da qualidade de vida.</p><p class="it" style="margin-top:14px">O verdadeiro luxo é viver melhor.</p></div>',2))
P.append(pg("sand", ph("mercado-imersao.jpg",640,0,440,1350) + ph("mercado-yoga.jpg",640,0,440,560) +
 '<div class="box" style="right:480px;top:110px"><div class="ey">Mercado em expansão</div><h2 style="margin:18px 0 36px;font-size:54px">Invista no mercado de experiências, longevidade e bem-estar.</h2>'
 '<div class="stat"><b style="color:#8B714E">US$ 6,8 tri</b><span>Economia global do bem-estar em 2024, alta de 7,9% sobre 2023.</span></div>'
 '<div class="stat"><b style="color:#8B714E">US$ 96 bi</b><span>Economia do bem-estar no Brasil em 2022, a 12ª maior do mundo.</span></div>'
 '<div class="stat"><b style="color:#8B714E">+18,2%</b><span>Crescimento no Brasil entre 2020 e 2022.</span></div>'
 '<p class="sm">Fonte: Global Wellness Institute (Global Wellness Economy Monitor 2025; Country Rankings: Brasil, 2022). Dados de mercado não são promessa de resultado para este empreendimento.</p></div>',3))
P.append(pg("", ph("glamping-bolha.jpg",0,0,1080,700) +
 '<div class="box" style="top:760px"><div class="ey">Glamping + wellness</div><h2 style="margin:18px 0 24px">Dois conceitos. Uma oportunidade de investimento.</h2><div>'
 + "".join(f'<span class="chip">{x}</span>' for x in ["Hospedagem de experiência","Day Spa","Circuitos de bem-estar","Massagens","Retiros e imersões","Experiências privativas"]) +
 '</div><p class="it" style="margin-top:20px">Diferentes fontes potenciais de receita em um único empreendimento. A Zion opera glamping desde 2020.</p></div>',4))
P.append(pg("light", ph("operacao-aerea-bubbles.jpg",540,0,540,1350) + logo_d +
 '<div class="box" style="right:600px;top:300px"><div class="ey">Zion Florianópolis</div><h2 style="margin:18px 0 26px;font-size:58px">Não estamos começando do zero. Estamos expandindo.</h2><p>A Zion já opera em Florianópolis com seu conceito de hospedagem imersiva na natureza.</p><p style="margin-top:18px">A primeira etapa é o Zion Wellness Club, integrando o glamping a um novo espaço dedicado ao wellness.</p><p class="it" style="margin-top:22px">Uma operação existente. Uma nova oportunidade de negócio.</p></div>',5))
P.append(pg("", logo + '<div class="box" style="top:150px"><div class="ey">O futuro empreendimento</div><h2 style="margin:16px 0 30px">Um destino para todas as estações do ano.</h2></div>' +
 ph("conceito-sauna-vista-mata.jpg",64,430,952,440) +
 ph("conceito-sauna-vidro.jpg",64,890,300,340,"background-position:center") + ph("conceito-massagem-mata.jpg",390,890,300,340) + ph("conceito-passarela-noite.jpg",716,890,300,340) +
 '<div class="sm" style="position:absolute;left:64px;right:64px;bottom:92px;font-size:16px">Imagens conceituais e ilustrativas, algumas geradas por computador. Projeto em desenvolvimento.</div>',6))
P.append(pg("light", '<div class="box" style="top:90px"><div class="ey">Estruturas planejadas para execução em breve</div><h2 style="margin:18px 0 40px;font-size:56px">Spa, relax, longevidade e recovery, em meio à natureza.</h2>'
 '<div class="step"><div class="num">01</div><div><h3>Água e calor</h3><p>Piscina aquecida parcialmente coberta, saunas seca e úmida e ofurôs.</p></div></div>'
 '<div class="step"><div class="num">02</div><div><h3>Recuperação</h3><p>Circuito de imersão fria e espaço de massagens.</p></div></div>'
 '<div class="step"><div class="num">03</div><div><h3>Movimento e convivência</h3><p>Yoga e meditação, Wellness Bar &amp; Lounge.</p></div></div></div>' +
 ph("conceito-sauna-ducha-vapor.jpg",64,820,300,420) + ph("futuro-ofuro.jpg",390,820,300,420) + ph("conceito-aerea-complexo.jpg",716,820,300,420) +
 '<div class="sm" style="position:absolute;left:64px;right:64px;bottom:92px;font-size:16px;color:#1B2117">Os equipamentos e o cronograma estão sujeitos à validação final do projeto e do orçamento.</div>',7))
P.append(pg("", ph("socio-poente.jpg",0,0,1080,620,"filter:brightness(.8)") + logo +
 '<div class="box" style="top:690px"><div class="ey">Reservado a investidores</div><h2 style="margin:18px 0 22px">Imagine ser sócio de um lugar onde você também gostaria de estar.</h2><p>Estamos selecionando empresários e potenciais investidores que desejam participar do próximo capítulo da Zion.</p><p class="it" style="margin-top:16px">Mais do que investir. Fazer parte.</p></div>',8))
P.append(pg("", logo + '<div class="box" style="top:150px"><div class="ey">Como participar</div><h2 style="margin:18px 0 44px">Quatro passos, sem compromisso.</h2>'
 '<div class="step"><div class="num">1</div><div><h3>Cadastro</h3><p>Você responde às perguntas do formulário para entendermos o seu perfil.</p></div></div>'
 '<div class="step"><div class="num">2</div><div><h3>Conversa inicial</h3><p>Nossa equipe fala com você pelo WhatsApp, com a sua autorização.</p></div></div>'
 '<div class="step"><div class="num">3</div><div><h3>Apresentação de 30 minutos</h3><p>Projeto, estruturas planejadas, modelo de participação e documentos.</p></div></div>'
 '<div class="step"><div class="num">4</div><div><h3>Análise e decisão</h3><p>Você avalia no seu tempo, com a sua assessoria. Sem pressa e sem promessa.</p></div></div></div>' +
 '<div class="box" style="bottom:130px"><p class="sm">Faixas de aporte consideradas no cadastro: R$ 30 a 60 mil · R$ 60 a 120 mil · R$ 120 a 240 mil · acima de R$ 240 mil.</p></div>',9))
P.append(pg("", ph("cta-piscina.jpg",620,0,460,1350) + logo +
 '<div class="box" style="right:520px;top:330px"><div class="ey">Próximo passo</div><h2 style="margin:18px 0 26px;font-size:58px">Seja um sócio fundador do Zion Wellness Club.</h2><p>Conheça o projeto e o modelo de participação em uma apresentação reservada.</p><br><div class="btn">Falar no WhatsApp</div><p style="margin-top:26px">+55 48 98872-9883</p></div>',10))
P.append(pg("light", '<div class="box" style="top:120px"><div class="ey">Avisos importantes</div><h2 style="margin:18px 0 30px;font-size:50px">Leia antes de decidir.</h2>'
 '<p class="sm" style="font-size:25px;opacity:1">• Este material é um teaser informativo e não constitui oferta pública, recomendação de investimento nem promessa de resultado, rentabilidade, ocupação ou valorização.<br><br>'
 '• Todo investimento envolve risco, inclusive de perda parcial ou total do capital. Resultados passados não garantem resultados futuros.<br><br>'
 '• O Zion Wellness Club é um projeto em desenvolvimento. Imagens conceituais e ilustrativas, algumas geradas por computador. Equipamentos, prazos e orçamento estão sujeitos à validação final.<br><br>'
 '• Termos, estrutura societária e documentos serão apresentados em reunião reservada, e devem ser analisados com a sua assessoria jurídica e financeira.<br><br>'
 '• Dados de mercado: Global Wellness Institute (estimativas do próprio instituto).</p></div>',11))
open(pathlib.Path(__file__).with_name("teaser.html"),"w",encoding="utf-8").write(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Zion Wellness Club · Teaser</title><style>{CSS}</style><body>{"".join(P)}</body></html>')
