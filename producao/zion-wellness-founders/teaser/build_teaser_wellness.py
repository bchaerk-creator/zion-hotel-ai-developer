# Teaser "Wellness em destaque": fotos grandes, texto sobre o assunto, sem números. Gera teaser-wellness.html (páginas 1080x1350).
import pathlib
here = pathlib.Path(__file__).resolve().parent
src = (here/"build_teaser.py").read_text(encoding="utf-8").split("P = []")[0]
ns = {"__file__": str(here/"build_teaser.py")}; exec(src, ns)
CSS, IMG, BR = ns["CSS"], ns["IMG"], ns["BR"]
EXTRA = """
.ph{background-repeat:no-repeat}
.ft{display:none}
.lbl{position:absolute;right:64px;bottom:34px;font-family:A,Arial,sans-serif;font-size:15px;letter-spacing:.14em;text-transform:uppercase;opacity:.65}
.big{font-size:104px;line-height:.98;font-weight:800;letter-spacing:-.02em}
.tag{display:inline-block;border:2px solid var(--g);color:var(--g);border-radius:40px;padding:10px 24px;font-family:A,Arial,sans-serif;font-weight:700;font-size:21px;margin:0 8px 10px 0}
.light .tag,.sand .tag{border-color:var(--t);color:var(--t)}
"""
def page(cls, photo, ph_h, pos, ey, title, body, concept=True, logo=False, tags=None, tsize=64):
    lg = f'<img class="lg" src="{BR}/zwc-horizontal-creme.png" style="z-index:3">' if logo else ''
    t = "".join(f'<span class="tag">{x}</span>' for x in (tags or []))
    ln = {True:'<div class="lbl">Imagem conceitual e ilustrativa</div>', False:'<div class="lbl">Foto real da operação Zion</div>', 'ilus':'<div class="lbl">Imagem ilustrativa</div>'}[concept]
    return (f'<section class="pg {cls}"><div class="ph" style="left:0;top:0;width:1080px;height:{ph_h}px;background-image:url({IMG}/{photo});background-position:{pos}"></div>{lg}'
            f'<div class="box" style="top:{ph_h+50}px"><div class="ey">{ey}</div><h2 style="margin:16px 0 22px;font-size:{tsize}px">{title}</h2>'
            f'<p>{body}</p><div style="margin-top:22px">{t}</div></div>{ln}</section>')
P=[]
# 1 capa
P.append(f'<section class="pg"><div class="ph" style="left:0;top:0;width:1080px;height:860px;background-image:url({IMG}/futuro-sauna.jpg);background-position:center 40%"></div>'
 f'<img class="lg" src="{BR}/zwc-horizontal-creme.png" style="z-index:3">'
 '<div class="box" style="top:900px"><div class="ey">Zion Wellness Club · Apresentação reservada a investidores</div><div class="big" style="margin:16px 0 18px">Wellness <span class="it">na natureza.</span></div>'
 '<p>Spa, relax, longevidade e recovery, em Florianópolis. Ao lado do glamping que a Zion já opera.</p></div><div class="lbl">Imagem conceitual e ilustrativa</div></section>')
# 2 conceito
P.append(page("", "conceito-aerea-complexo.jpg", 760, "center", "O que é o Zion Wellness Club",
 "Um espaço dedicado ao bem-estar, dentro da natureza.",
 "Wellness é cuidar do corpo e da mente com calma: água quente, calor, frio, massagem, movimento e convivência. Tudo em um único lugar, pensado para quem busca descanso de verdade.", tsize=58))
# 3 água e calor
P.append(page("light", "conceito-sauna-vista-mata.jpg", 760, "center", "Água e calor",
 "O ritual começa no calor.",
 "Piscina aquecida parcialmente coberta, saunas seca e úmida e ofurôs. O calor relaxa, desacelera e prepara o corpo para o restante do circuito, com a mata ao redor.",
 tags=["Piscina aquecida","Sauna seca","Sauna úmida","Ofurôs"]))
# 4 frio
P.append(page("", "mercado-imersao.jpg", 800, "center 35%", "Contraste e recuperação",
 "Do calor ao frio, o circuito de imersão.",
 "A imersão fria entra como parte da jornada de recovery: um momento de contraste, de respiração e de presença, depois do calor das saunas e dos ofurôs.",
 concept='ilus', tags=["Circuito de imersão fria","Recovery"]))
# 5 massagem
P.append(page("sand", "futuro-massagem.jpg", 800, "center 30%", "Recuperação",
 "Um espaço para massagens, no meio do verde.",
 "Massagens em ambiente silencioso e reservado, integrado à mata. Parte da experiência de relax e longevidade que o Zion Wellness Club quer oferecer.",
 tags=["Massagens","Relax"]))
# 6 yoga
P.append(page("", "mercado-yoga.jpg", 800, "center 55%", "Movimento e mente",
 "Yoga e meditação ao ar livre.",
 "Movimento leve, respiração e meditação em contato com a natureza. Atividades para começar o dia, desacelerar ou fechar a tarde.",
 concept='ilus', tags=["Yoga","Meditação","Retiros e imersões"]))
# 7 convivência
P.append(page("light", "conceito-passarela-noite.jpg", 880, "center 60%", "Movimento e convivência",
 "Wellness Bar &amp; Lounge.",
 "Um lugar para encontrar, conversar e prolongar a experiência, à noite também. O bem-estar passa por convivência.",
 tags=["Wellness Bar &amp; Lounge","Noite na natureza"], tsize=60))
# 8 glamping + wellness
P.append(page("", "operacao-aerea-bubbles.jpg", 860, "center 40%", "Glamping + Wellness",
 "Hospedagem de experiência e bem-estar juntos.",
 "A Zion já opera glamping em Florianópolis. O Zion Wellness Club é a próxima etapa: integrar a hospedagem a um espaço dedicado ao wellness, para quem quer dormir, relaxar e se cuidar no mesmo lugar.",
 concept=False, tags=["Hospedagem de experiência","Day Spa","Circuitos de bem-estar"], tsize=56))
# 9 por que
P.append(page("sand", "luxo-palmeiras.jpg", 720, "center 45%", "Por que wellness",
 "O novo luxo é viver melhor.",
 "Cada vez mais pessoas buscam saúde, descanso, longevidade e qualidade de vida. É um movimento que une natureza, experiências e propósito, e que dá origem a diferentes fontes potenciais de receita em um único empreendimento.",
 concept=False, tags=["Experiências","Longevidade","Natureza"]))
# 10 convite
P.append(f'<section class="pg"><div class="ph" style="left:0;top:0;width:1080px;height:760px;background-image:url({IMG}/socio-poente.jpg);background-position:center 45%"></div>'
 f'<img class="lg" src="{BR}/zwc-horizontal-creme.png" style="z-index:3">'
 '<div class="box" style="top:810px"><div class="ey">Reservado a investidores</div><h2 style="margin:16px 0 22px;font-size:60px">Imagine ser sócio de um lugar onde você também gostaria de estar.</h2>'
 '<p>Conheça o projeto e o modelo de participação em uma apresentação reservada.</p><p class="it" style="margin-top:14px">Mais do que investir. Fazer parte.</p>'
 '<div style="margin-top:26px"><span class="btn">Falar no WhatsApp</span> <span style="font-size:28px;margin-left:18px">+55 48 98872-9883</span></div></div><div class="lbl">Foto real da operação Zion</div></section>')
# 11 avisos
P.append('<section class="pg light"><div class="box" style="top:120px"><div class="ey">Avisos importantes</div><h2 style="margin:18px 0 30px;font-size:50px">Leia antes de decidir.</h2>'
 '<p class="sm" style="font-size:25px;opacity:1">• Este material é um teaser informativo e não constitui oferta pública, recomendação de investimento nem promessa de resultado, rentabilidade, ocupação ou valorização.<br><br>'
 '• Todo investimento envolve risco, inclusive de perda parcial ou total do capital.<br><br>'
 '• O Zion Wellness Club é um projeto em desenvolvimento. Imagens conceituais e ilustrativas, algumas geradas por computador. Estruturas, prazos e orçamento estão sujeitos à validação final.<br><br>'
 '• Termos, estrutura societária e documentos serão apresentados em reunião reservada, e devem ser analisados com a sua assessoria jurídica e financeira.</p></div></section>')
(here/"teaser-wellness.html").write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Zion Wellness Club · Teaser Wellness</title><style>{CSS}{EXTRA}</style><body>{"".join(P)}</body></html>', encoding="utf-8")
