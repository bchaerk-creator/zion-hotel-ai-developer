# Teaser emocional: mais fotos, wellness, longevidade, terapias, day spa e convite. Sem rentabilidade/retorno.
# SHOW_PRICE: "cotas a partir de R$ 30 mil" (termo informado por Bruno, a confirmar). Gera duas versões.
import pathlib, sys
here = pathlib.Path(__file__).resolve().parent
full = (here/"build_teaser_final.py").read_text(encoding="utf-8")
head = full.split("# 8 a 13 wellness")[0]
def build(show_price, out):
    ns = {"__file__": str(here/"build_teaser_final.py")}
    exec(head, ns)
    P, photo_page, c, im, g = ns["P"], ns["photo_page"], ns["c"], ns["im"], ns["g"]
    CONC, ILUS, REAL, FOT, V02, IMG, BR, CSS, EXTRA = (ns[k] for k in ["CONC","ILUS","REAL","FOT","V02","IMG","BR","CSS","EXTRA"])
    # emoção
    P.append(photo_page("", "urubici-ceu-bubble.jpg", 800, "center 50%", "Bubble Zion em Urubici, sob o céu da serra.", REAL,
      "Antes de tudo, uma sensação", "Há lugares que fazem a gente respirar mais devagar.",
      "Acordar com a mata ao redor. Entrar na água quente enquanto o dia começa. Ficar em silêncio, sem pressa. É isso que a Zion quer ampliar: o tempo bem vivido, em contato com a natureza.", tsize=54, base=FOT))
    # longevidade
    P.append(photo_page("light", "urubici-banheira-araucarias.jpg", 760, "center 55%", "Banheira com vista para as araucárias, em Urubici.", REAL,
      "Longevidade", "Viver bem hoje. Cuidar do amanhã.",
      "Longevidade é uma conversa sobre qualidade de vida: dormir melhor, mover o corpo, descansar a mente, estar com pessoas queridas e passar tempo na natureza. O Zion Wellness Club nasce para reunir esses cuidados em um único lugar, em rotinas simples e acolhedoras.",
      tags=["Descanso","Movimento","Natureza","Convivência"], tsize=54, base=FOT))
    # terapias (colagem)
    P.append('<section class="pg"><div class="box" style="top:70px"><div class="ey">Terapias e experiências planejadas</div><h2 style="margin:14px 0 0;font-size:56px">Cada ritual com um propósito.</h2></div>'
      + im(64,270,476,440,"futuro-massagem.jpg","center 35%") + c(64,710,476,64,"Massagens relaxantes em ambiente reservado.")
      + im(540,270,476,440,"conceito-sauna-ducha-vapor.jpg","center 45%") + c(540,710,476,64,"Saunas seca e úmida, com vista para a mata.")
      + im(64,800,476,360,"futuro-ofuro.jpg","center 40%") + c(64,1160,476,64,"Ofurô de madeira, para relaxar na água quente.")
      + im(540,800,476,360,"mercado-imersao.jpg","center 30%") + c(540,1160,476,64,"Imersão fria, para o contraste e a recuperação.")
      + '<div class="sm" style="position:absolute;left:64px;right:64px;bottom:30px;font-size:15px">Imagens conceituais e ilustrativas. Terapias conduzidas por profissionais habilitados e sujeitas à regulamentação aplicável. Não substituem acompanhamento médico.</div></section>')
    # day spa
    P.append(photo_page("sand", "futuro-sauna.jpg", 800, "center 40%", "Sauna e deck de descanso, cercados de vegetação.", CONC,
      "Day Spa", "Um dia inteiro para si.",
      "Chegar, desligar o celular e percorrer um circuito de bem-estar: calor, frio, massagem, descanso e um café ou chá no lounge. Para hóspedes e visitantes que querem uma pausa de verdade.",
      tags=["Circuito de bem-estar","Day Spa","Experiências privativas"], tsize=56))
    # um dia
    P.append('<section class="pg light"><div class="box" style="top:70px"><div class="ey">Um dia no Zion Wellness Club</div><h2 style="margin:14px 0 0;font-size:56px">Da manhã à noite, sem pressa.</h2></div>'
      + im(64,270,230,600,"mercado-yoga.jpg","center 55%") + c(64,870,230,100,"<b>Manhã</b><br>Yoga e meditação.")
      + im(314,270,230,600,"conceito-sauna-vista-mata.jpg","center") + c(314,870,230,100,"<b>Meio-dia</b><br>Calor e ofurô.")
      + im(564,270,230,600,"futuro-massagem.jpg","center 30%") + c(564,870,230,100,"<b>Tarde</b><br>Massagem e descanso.")
      + im(814,270,202,600,"conceito-passarela-noite.jpg","center 60%") + c(814,870,202,100,"<b>Noite</b><br>Lounge e céu.")
      + '<div class="box" style="top:1010px"><p>Um dia que combina hospedagem, natureza e bem-estar. É essa experiência que queremos construir com sócios que compartilham a visão.</p><p class="it" style="margin-top:18px">Mais tempo bem vivido. Menos pressa.</p></div>'
      + '<div class="sm" style="position:absolute;left:64px;right:64px;bottom:30px;font-size:15px;color:#2a3324">Imagens conceituais e ilustrativas. Programação sujeita à validação final do projeto.</div></section>')
    # calor, frio, massagem, yoga, lounge
    P.append(photo_page("", "conceito-sauna-vista-mata.jpg", 760, "center", "Sauna com vista para a mata.", CONC,
      "Água e calor", "O ritual começa no calor.",
      "Piscina aquecida parcialmente coberta, saunas seca e úmida e ofurôs. O calor relaxa, desacelera e prepara o corpo para o restante do circuito, com a mata ao redor.",
      tags=["Piscina aquecida","Sauna seca","Sauna úmida","Ofurôs"]))
    P.append(photo_page("light", "mercado-imersao.jpg", 800, "center 35%", "Banheiras de imersão fria, em deck de madeira cercado de verde.", ILUS,
      "Contraste e recuperação", "Do calor ao frio, o circuito de imersão.",
      "A imersão fria entra como parte da jornada de recovery: um momento de contraste, de respiração e de presença, depois do calor das saunas e dos ofurôs.",
      tags=["Imersão fria","Recovery"]))
    P.append(photo_page("sand", "mercado-yoga.jpg", 800, "center 55%", "Prática de yoga em deck ao ar livre, na floresta.", ILUS,
      "Movimento e mente", "Yoga e meditação ao ar livre.",
      "Movimento leve, respiração e meditação em contato com a natureza. Atividades para começar o dia, desacelerar ou fechar a tarde, e retiros e imersões para quem quer ir mais fundo.",
      tags=["Yoga","Meditação","Retiros e imersões"]))
    P.append(photo_page("", "conceito-passarela-noite.jpg", 860, "center 60%", "Passarela iluminada na mata, à noite.", CONC,
      "Convivência", "Wellness Bar &amp; Lounge.",
      "Um lugar para encontrar, conversar e prolongar a experiência, à noite também. O bem-estar passa por convivência.",
      tags=["Wellness Bar &amp; Lounge","Noite na natureza"], tsize=58))
    # imagine
    P.append(photo_page("light", "urubici-interior-amplo.jpg", 780, "center 55%", "Interior amplo da bubble, com banheira, cama e vista para as araucárias.", REAL,
      "Reservado a investidores", "Imagine ser sócio de um lugar onde você também gostaria de estar.",
      "Estamos selecionando empresários e potenciais investidores que desejam participar do próximo capítulo da Zion. Mais do que investir. Fazer parte.", tsize=52, logo=False, base=FOT))
    # convite
    cota = ("<p style='margin-top:6px'>Cotas de participação <b>a partir de R$ 30 mil</b>.</p>" if show_price else "<p style='margin-top:6px'>Cotas de participação com valor de entrada acessível, apresentado na reunião reservada.</p>")
    P.append(photo_page("", "socio-poente.jpg", 700, "center 55%", "Bubble iluminada ao entardecer.", ILUS,
      "Convite", "Venha ser sócio fundador do Zion Wellness Club.",
      "Estamos abrindo a participação para um grupo reservado de sócios fundadores.</p>" + cota + "<p style='margin-top:14px'>Estrutura, condições, riscos e documentos são apresentados na reunião reservada, para você analisar com a sua assessoria.", tsize=54, logo=True))
    tail = full.split("# 15 como participar")[1]
    exec_tail = "# 15 como participar" + tail
    ns2 = dict(ns); ns2["P"] = P
    # remove escrita final do final.py e usa a nossa
    exec_tail = exec_tail.split("(here/\"teaser-final.html\")")[0]
    exec(exec_tail, ns2)
    # reforço dos avisos
    P[-1] = P[-1].replace("• Todo investimento envolve risco", "• Nenhuma informação deste material garante retorno, rentabilidade ou prazo. Valores de cota, quando citados, são referência de entrada sujeita a confirmação.<br><br>• Todo investimento envolve risco").replace("font-size:25px","font-size:23px")
    (here/out).write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Zion Wellness Club · Teaser</title><style>{CSS}{EXTRA}</style><body>{"".join(P)}</body></html>', encoding="utf-8")
    print(out, len(P), "páginas")
build(True, "teaser-emocional.html")
build(False, "teaser-emocional-sem-valor.html")
