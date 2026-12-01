# Teaser final: fotos grandes e nítidas, cada foto com legenda escrita embaixo; capa = bubble com piscina; sem números.
import pathlib
here = pathlib.Path(__file__).resolve().parent
src = (here/"build_teaser.py").read_text(encoding="utf-8").split("P = []")[0]
ns = {"__file__": str(here/"build_teaser.py")}; exec(src, ns)
CSS, IMG, BR = ns["CSS"], ns["IMG"], ns["BR"]
V02 = (here.parent/"v02"/"fotos").as_uri()
FOT = (here/"fotos").as_uri()
STORE = (here.parents[2]/"docs"/"assets"/"store").as_uri()
EXTRA = """
.ft{display:none}
.ph{background-repeat:no-repeat}
.cap{position:absolute;left:0;width:1080px;display:flex;align-items:center;padding:0 64px;font-family:A,Arial,sans-serif;font-size:21px;letter-spacing:.04em;line-height:1.3}
.cap b{color:var(--g);letter-spacing:.2em;text-transform:uppercase;font-size:16px;margin-right:18px;white-space:nowrap}
.light .cap b,.sand .cap b{color:var(--t)}
.dk .cap,.pg .cap{background:#0d130b;color:#e6e0cf}
.light .cap{background:#e9dfd3;color:#2a3324}.sand .cap{background:#cfc6ab;color:#2a3324}
.tag{display:inline-block;border:2px solid var(--g);color:var(--g);border-radius:40px;padding:10px 24px;font-family:A,Arial,sans-serif;font-weight:700;font-size:21px;margin:0 8px 10px 0}
.light .tag,.sand .tag{border-color:var(--t);color:var(--t)}
.c2{position:absolute;display:flex;align-items:center;padding:0 14px;font-family:A,Arial,sans-serif;font-size:17px;line-height:1.25;background:#0d130b;color:#e6e0cf}
.light .c2{background:#e9dfd3;color:#2a3324}
"""
REAL, CONC, ILUS = "Foto real da operação Zion", "Imagem conceitual e ilustrativa", "Imagem ilustrativa"
def photo_page(cls, photo, ph_h, pos, cap, kind, ey, title, body, tags=None, tsize=56, extra="", logo=False, base=IMG):
    lg = f'<img class="lg" src="{BR}/zwc-horizontal-creme.png" style="z-index:3">' if logo else ""
    t = "".join(f'<span class="tag">{x}</span>' for x in (tags or []))
    return (f'<section class="pg {cls}"><div class="ph" style="left:0;top:0;width:1080px;height:{ph_h}px;background-image:url({base}/{photo});background-position:{pos}"></div>{lg}'
            f'<div class="cap" style="top:{ph_h}px;height:64px"><b>{kind}</b>{cap}</div>'
            f'<div class="box" style="top:{ph_h+64+34}px"><div class="ey">{ey}</div><h2 style="margin:14px 0 18px;font-size:{tsize}px">{title}</h2><p>{body}</p>{extra}<div style="margin-top:18px">{t}</div></div></section>')
P=[]
# 1 capa: bubble com piscina
P.append(photo_page("", "operacao-aerea-bubbles.jpg", 830, "center 42%", "Bubbles com deck privativo e piscina.", REAL,
  "Apresentação reservada a investidores", "Seja um <span class='it'>sócio</span> investidor de glamping e wellness.",
  "Zion Wellness Club · Florianópolis, Santa Catarina", tsize=74, logo=True))
# 2 bubble nítida (Urubici)
P.append(photo_page("light", "bubbles-urubici-41.jpg", 780, "center 45%", "Bubble Zion em Urubici, com deck privativo, no meio da mata.", REAL,
  "Zion Glamping", "O novo luxo está na natureza.",
  "O mundo está redescobrindo o valor da saúde, do bem-estar, da longevidade e da qualidade de vida. O verdadeiro luxo é viver melhor.", base=V02))
# 3 dois conceitos
P.append(photo_page("", "bubble-banheira-piscina.jpg", 780, "center 55%", "Banheira e piscina vistas de dentro da bubble.", REAL,
  "Glamping + Wellness", "Dois conceitos. Uma oportunidade de investimento.",
  "Diferentes fontes potenciais de receita em um único empreendimento.",
  tags=["Hospedagem de experiência","Day Spa","Circuitos de bem-estar","Massagens","Retiros e imersões","Experiências privativas"], tsize=54, base=FOT))
# 4 não estamos do zero
P.append(photo_page("light", "bubble-cama-piscina.jpg", 780, "center 62%", "Cama com dossel e piscina ao fundo, dentro da bubble.", REAL,
  "Zion Florianópolis", "Não estamos começando do zero. Estamos expandindo.",
  "A Zion já opera em Florianópolis com seu conceito de hospedagem imersiva na natureza. A primeira etapa é o Zion Wellness Club, integrando o glamping a um novo espaço dedicado ao wellness. Uma operação existente. Uma nova oportunidade de negócio.", tsize=52, base=FOT))
# galeria da operação
def g(l,t,f,cap,pos="center"): return (f'<div class="ph" style="left:{l}px;top:{t}px;width:476px;height:440px;background-image:url({FOT}/{f});background-position:{pos}"></div>'
  f'<div class="c2" style="left:{l}px;top:{t+440}px;width:476px;height:60px">{cap}</div>')
P.append('<section class="pg light"><div class="box" style="top:64px"><div class="ey">A operação em fotos</div><h2 style="margin:14px 0 0;font-size:56px">Bubbles, piscina e natureza.</h2></div>'
 + g(64,250,"bubble-arco-interior.jpg","Por dentro da bubble: arco, deck e palmeiras ao redor.","center 40%")
 + g(540,250,"urubici-aerea-floresta.jpg","Bubble com deck e ofurô no meio das araucárias, em Urubici.")
 + g(64,780,"urubici-banheira-araucarias.jpg","Banheira com vista para as araucárias, em Urubici.","center 55%")
 + g(540,780,"cesta-flutuante-piscina.jpg","Cesta flutuante na piscina.","center 45%")
 + '<div class="lbl" style="position:absolute;right:64px;bottom:34px;font-family:A,Arial,sans-serif;font-size:15px;opacity:.65;text-transform:uppercase;letter-spacing:.12em;color:#2a3324">Fotos reais da operação Zion</div></section>')
# 5 mercado
P.append(f'<section class="pg sand"><div class="ph" style="left:0;top:0;width:540px;height:620px;background-image:url({IMG}/mercado-yoga.jpg);background-position:center 50%"></div>'
 f'<div class="ph" style="left:540px;top:0;width:540px;height:620px;background-image:url({IMG}/mercado-imersao.jpg);background-position:center 40%"></div>'
 f'<div class="c2" style="left:0;top:620px;width:540px;height:60px"><b style="color:var(--t);margin-right:10px;font-size:14px;letter-spacing:.16em">ILUSTRATIVA</b>Yoga e meditação ao ar livre.</div>'
 f'<div class="c2" style="left:540px;top:620px;width:540px;height:60px"><b style="color:var(--t);margin-right:10px;font-size:14px;letter-spacing:.16em">ILUSTRATIVA</b>Circuito de imersão fria.</div>'
 '<div class="box" style="top:730px"><div class="ey">Mercado em expansão</div><h2 style="margin:14px 0 20px;font-size:54px">Invista no mercado de experiências, longevidade e bem-estar.</h2>'
 '<p>Saúde, bem-estar, natureza e longevidade ganham cada vez mais espaço no Brasil e no mundo. Spa, relax, longevidade e recovery, em meio à natureza.</p>'
 '<p class="it" style="margin-top:16px">E você tem a oportunidade de fazer parte desse movimento.</p></div></section>')
# 6 futuro empreendimento (collage com legendas)
def c(l,t,w,h,txt): return f'<div class="c2" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px">{txt}</div>'
def im(l,t,w,h,f,pos="center"): return f'<div class="ph" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;background-image:url({IMG}/{f});background-position:{pos}"></div>'
P.append('<section class="pg"><div class="box" style="top:70px"><div class="ey">O futuro empreendimento</div><h2 style="margin:14px 0 0;font-size:58px">Um destino para todas as estações do ano.</h2></div>'
 + im(64,290,952,470,"conceito-sauna-vista-mata.jpg") + c(64,760,952,56,"Sauna com vista para a mata. Imagem conceitual e ilustrativa.")
 + im(64,846,300,360,"conceito-sauna-vidro.jpg") + c(64,1206,300,70,"Sauna em cabine de vidro.")
 + im(390,846,300,360,"conceito-massagem-mata.jpg") + c(390,1206,300,70,"Espaço de massagens no meio do verde.")
 + im(716,846,300,360,"conceito-passarela-noite.jpg") + c(716,1206,300,70,"Passarela iluminada na mata, à noite.")
 + '<div class="sm" style="position:absolute;left:64px;right:64px;bottom:34px;font-size:15px">Imagens conceituais e ilustrativas, algumas geradas por computador. Projeto em desenvolvimento.</div></section>')
# 7 estruturas planejadas
P.append('<section class="pg light"><div class="box" style="top:70px"><div class="ey">Estruturas planejadas para execução em breve</div><h2 style="margin:14px 0 24px;font-size:54px">Spa, relax, longevidade e recovery, em meio à natureza.</h2>'
 '<p><b>Água e calor:</b> piscina aquecida parcialmente coberta, saunas seca e úmida e ofurôs.<br><b>Recuperação:</b> circuito de imersão fria e espaço de massagens.<br><b>Movimento e convivência:</b> yoga e meditação, Wellness Bar &amp; Lounge.</p></div>'
 + im(64,560,300,600,"conceito-sauna-ducha-vapor.jpg") + c(64,1160,300,70,"Sauna com vapor.")
 + im(390,560,300,600,"futuro-ofuro.jpg","center 40%") + c(390,1160,300,70,"Ofurô de madeira na mata.")
 + im(716,560,300,600,"conceito-aerea-complexo.jpg","60% center") + c(716,1160,300,70,"Visão geral do complexo.")
 + '<div class="sm" style="position:absolute;left:64px;right:64px;bottom:34px;font-size:15px;color:#2a3324">Imagens conceituais e ilustrativas. Equipamentos e cronograma sujeitos à validação final do projeto e do orçamento.</div></section>')
# 8 a 13 wellness
P.append(photo_page("", "conceito-aerea-complexo.jpg", 760, "center", "Visão geral do conceito: piscina, deques e áreas de descanso na mata.", CONC,
  "O que é o Zion Wellness Club", "Um espaço dedicado ao bem-estar, dentro da natureza.",
  "Wellness é cuidar do corpo e da mente com calma: água quente, calor, frio, massagem, movimento e convivência. Tudo em um único lugar, pensado para quem busca descanso de verdade.", tsize=54))
P.append(photo_page("light", "conceito-sauna-vista-mata.jpg", 760, "center", "Sauna com vista para a mata.", CONC,
  "Água e calor", "O ritual começa no calor.",
  "Piscina aquecida parcialmente coberta, saunas seca e úmida e ofurôs. O calor relaxa, desacelera e prepara o corpo para o restante do circuito, com a mata ao redor.",
  tags=["Piscina aquecida","Sauna seca","Sauna úmida","Ofurôs"]))
P.append(photo_page("", "mercado-imersao.jpg", 800, "center 35%", "Banheiras de imersão fria, em deck de madeira cercado de verde.", ILUS,
  "Contraste e recuperação", "Do calor ao frio, o circuito de imersão.",
  "A imersão fria entra como parte da jornada de recovery: um momento de contraste, de respiração e de presença, depois do calor das saunas e dos ofurôs.",
  tags=["Circuito de imersão fria","Recovery"]))
P.append(photo_page("sand", "futuro-massagem.jpg", 800, "center 30%", "Massagem em ambiente aberto e silencioso, integrado à mata.", CONC,
  "Recuperação", "Um espaço para massagens, no meio do verde.",
  "Massagens em ambiente silencioso e reservado, integrado à mata. Parte da experiência de relax e longevidade que o Zion Wellness Club quer oferecer.",
  tags=["Massagens","Relax"]))
P.append(photo_page("", "mercado-yoga.jpg", 800, "center 55%", "Prática de yoga em deck ao ar livre, na floresta.", ILUS,
  "Movimento e mente", "Yoga e meditação ao ar livre.",
  "Movimento leve, respiração e meditação em contato com a natureza. Atividades para começar o dia, desacelerar ou fechar a tarde.",
  tags=["Yoga","Meditação","Retiros e imersões"]))
P.append(photo_page("light", "conceito-passarela-noite.jpg", 860, "center 60%", "Passarela iluminada na mata, à noite.", CONC,
  "Movimento e convivência", "Wellness Bar &amp; Lounge.",
  "Um lugar para encontrar, conversar e prolongar a experiência, à noite também. O bem-estar passa por convivência.",
  tags=["Wellness Bar &amp; Lounge","Noite na natureza"], tsize=58))
# 14 imagine ser sócio
P.append(photo_page("", "urubici-interior-amplo.jpg", 780, "center 55%", "Interior amplo da bubble, com banheira, cama e vista para as araucárias.", REAL,
  "Reservado a investidores", "Imagine ser sócio de um lugar onde você também gostaria de estar.",
  "Estamos selecionando empresários e potenciais investidores que desejam participar do próximo capítulo da Zion. Mais do que investir. Fazer parte.", tsize=52, logo=True, base=FOT))
# 15 como participar
P.append('<section class="pg"><img class="lg" src="'+BR+'/zwc-horizontal-creme.png"><div class="box" style="top:150px"><div class="ey">Como participar</div><h2 style="margin:18px 0 44px">Passo a passo, sem compromisso.</h2>'
 + "".join(f'<div class="step"><div class="num">•</div><div><h3>{a}</h3><p>{b}</p></div></div>' for a,b in [
 ("Cadastro","Você responde às perguntas do formulário para entendermos o seu perfil."),
 ("Conversa inicial","Nossa equipe fala com você pelo WhatsApp, com a sua autorização."),
 ("Apresentação reservada","Projeto, estruturas planejadas, modelo de participação e documentos."),
 ("Análise e decisão","Você avalia no seu tempo, com a sua assessoria. Sem pressa e sem promessa.")]) + '</div></section>')
# 16 próximo passo
P.append(f'<section class="pg"><div class="ph" style="left:620px;top:0;width:460px;height:1350px;background-image:url({IMG}/cta-piscina.jpg)"></div><img class="lg" src="{BR}/zwc-horizontal-creme.png">'
 '<div class="box" style="right:520px;top:330px"><div class="ey">Próximo passo</div><h2 style="margin:18px 0 26px;font-size:58px">Seja um sócio fundador do Zion Wellness Club.</h2><p>Conheça o projeto e o modelo de participação em uma apresentação reservada.</p><br><div class="btn">Falar no WhatsApp</div><p style="margin-top:26px">+55 48 98872-9883</p></div>'
 '<div class="lbl" style="position:absolute;right:64px;bottom:34px;font-family:A,Arial,sans-serif;font-size:15px;opacity:.7;text-transform:uppercase;letter-spacing:.12em">Imagem ilustrativa</div></section>')
# 17 avisos
P.append('<section class="pg light"><div class="box" style="top:120px"><div class="ey">Avisos importantes</div><h2 style="margin:18px 0 30px;font-size:50px">Leia antes de decidir.</h2>'
 '<p class="sm" style="font-size:25px;opacity:1">• Este material é um teaser informativo e não constitui oferta pública, recomendação de investimento nem promessa de resultado, rentabilidade, ocupação ou valorização.<br><br>'
 '• Todo investimento envolve risco, inclusive de perda parcial ou total do capital.<br><br>'
 '• O Zion Wellness Club é um projeto em desenvolvimento. Imagens conceituais e ilustrativas, algumas geradas por computador. Estruturas, prazos e orçamento estão sujeitos à validação final.<br><br>'
 '• Termos, estrutura societária e documentos serão apresentados em reunião reservada, e devem ser analisados com a sua assessoria jurídica e financeira.</p></div></section>')
(here/"teaser-final.html").write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Zion Wellness Club · Teaser</title><style>{CSS}{EXTRA}</style><body>{"".join(P)}</body></html>', encoding="utf-8")
print(len(P),"páginas")
