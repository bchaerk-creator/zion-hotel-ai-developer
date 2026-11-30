"""F2 · Redes sociais (08) e campanha Founding Members (10). Gera HTML editável em fonte/, exporta PNG com shot.js."""
import sys,pathlib,json,subprocess,html;sys.path.insert(0,str(pathlib.Path(__file__).parent))
import brand as b, theme
ALT="A"; R=b.ROOT; W=b.WC
CON="conceito"; REA="real"
BG={"forest":dict(bg=W["forest"],fg=W["offwhite"],eb=W["sand"],body="#E4E0D3",sc="negativo",line=W["wood"]),
    "offwhite":dict(bg=W["offwhite"],fg=W["forest"],eb=W["forest"],body=W["charcoal"],sc="positivo",line=W["wood"]),
    "sand":dict(bg=W["sand"],fg=W["forest"],eb=W["forest"],body=W["charcoal"],sc="positivo",line=W["forest"])}
def label(photo):
    if not photo: return ""
    return "Imagem conceitual · projeto em desenvolvimento" if photo[0]==CON else "Foto real · Zion Bubble Glamping"
CSS="""*{box-sizing:border-box;margin:0}body{margin:0}
.p{position:relative;overflow:hidden;display:flex;font-family:'Manrope',sans-serif}
.p.col{flex-direction:column}.p.colr{flex-direction:column-reverse}.p.row{flex-direction:row}.p.rowr{flex-direction:row-reverse}
.ph{background-size:cover;background-position:center;flex:0 0 auto}
.tx{flex:1 1 auto;display:flex;flex-direction:column;justify-content:center;min-width:0}
.eb{font-weight:600;letter-spacing:.24em;text-transform:uppercase;line-height:1.4}
.ti{font-family:'Cormorant Garamond',serif;font-weight:500;line-height:1.02;letter-spacing:-.005em}
.ti em{font-style:italic;font-weight:400}
.bd{line-height:1.5;font-weight:400}
.ft{display:flex;align-items:flex-end;justify-content:space-between;gap:24px}
.ft .lb{font-size:17px;font-weight:500;letter-spacing:.06em;text-align:right;opacity:.85;max-width:46%;line-height:1.35}
.logo svg{display:block;height:auto}
.rule{width:64px;height:2px}
.arch{border-radius:999px 999px 0 0;overflow:hidden;background-size:cover;background-position:center;flex:0 0 auto}
.list{list-style:none;padding:0}.list li{font-family:'Cormorant Garamond',serif;font-weight:500;padding:.28em 0;border-top:1px solid;opacity:.95}
"""
def logo(sc,w): return f'<div class="logo">{b.logo_svg(ALT,sc,"h").replace("<svg ",f"<svg style=\"width:{w}px\" ",1)}</div>'
def piece(o):
    """o: id,w,h,layout(top|bottom|left|right|arch|type|story),photo=(pasta,nome)|None,bg,eyebrow,title,body,lst(list),fh(fração foto),notice,ts(título px),bs(corpo px)"""
    w,h=o["w"],o["h"];c=BG[o["bg"]];photo=o.get("photo");lay=o["layout"]
    pad=o.get("pad",72 if w>=1080 else 64);ts=o.get("ts",86 if h>=1350 else 70);bs=o.get("bs",30)
    story=lay=="story"
    cls={"top":"col","story":"col","bottom":"colr","left":"row","right":"rowr","arch":"col","type":"col"}[lay]
    fh=o.get("fh",0.56 if lay in("top","bottom") else 0.5)
    if lay=="story": fh=o.get("fh",0.47)
    phs=""
    if photo:
        url=f"../../05_PHOTOGRAPHY/assets/{photo[0]}/{photo[1]}.jpg"
        pos=o.get("pos","center")
        if lay in("top","bottom","story"): phs=f'<div class="ph" style="height:{round(h*fh)}px;background-image:url(\'{url}\');background-position:{pos}"></div>'
        elif lay in("left","right"): phs=f'<div class="ph" style="width:{round(w*fh)}px;background-image:url(\'{url}\');background-position:{pos}"></div>'
        elif lay=="arch":
            aw=o.get("aw",560);ah=o.get("ah",640)
            phs=f'<div style="display:flex;justify-content:center;padding-top:{o.get("apt",70)}px"><div class="arch" style="width:{aw}px;height:{ah}px;background-image:url(\'{url}\');background-position:{pos}"></div></div>'
    ptop=pad if not story else 56; pbot=pad if not story else 340
    inner=[]
    if o.get("eyebrow"): inner.append(f'<div class="eb" style="color:{c["eb"]};font-size:{o.get("es",19)}px;margin-bottom:26px">{o["eyebrow"]}</div>')
    if o.get("title"): inner.append(f'<div class="ti" style="color:{c["fg"]};font-size:{ts}px">{o["title"]}</div>')
    if o.get("lst"): inner.append(f'<ul class="list" style="color:{c["fg"]};font-size:{o.get("ls",44)}px;margin-top:26px;border-color:{c["line"]}">'+"".join(f'<li style="border-color:{c["line"]}">{x}</li>' for x in o["lst"])+'</ul>')
    if o.get("body"): inner.append(f'<div class="bd" style="color:{c["body"]};font-size:{bs}px;margin-top:28px;max-width:{o.get("bw",880)}px">{o["body"]}</div>')
    if o.get("notice"): inner.append(f'<div class="eb" style="color:{c["eb"]};font-size:16px;margin-top:30px;letter-spacing:.14em;line-height:1.5;opacity:.9">{o["notice"]}</div>')
    lb=label(photo)
    lw=o.get("lw",300 if w>=1080 else 260)
    foot=f'<div class="ft" style="margin-top:{o.get("fm",44)}px">{logo(c["sc"],lw)}<div class="lb" style="color:{c["fg"]}">{lb}</div></div>'
    just="center" if lay!="type" else "space-between"
    tx=f'<div class="tx" style="padding:{ptop}px {pad}px {pbot}px;color:{c["fg"]};justify-content:{just}">'
    if lay=="type":
        tx+=f'<div>{logo(c["sc"],lw)}</div><div>'+"".join(inner)+'</div><div class="ft"><div class="rule" style="background:'+c["line"]+'"></div><div class="lb" style="color:'+c["fg"]+'">'+o.get("foot","Zion Wellness Club · Reset. Recover. Live.")+'</div></div></div>'
    else: tx+='<div>'+"".join(inner)+foot+'</div></div>'
    return f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{o["id"]}</title><style>{theme.font_face("../../04_TYPOGRAPHY/fonts")}{CSS}</style></head><body><div class="p {cls}" style="width:{w}px;height:{h}px;background:{c["bg"]}">{phs}{tx}</div></body></html>'
JOBS=[]
def emit(base,sub,o,png_dir=None):
    d=R/base/"fonte";d.mkdir(parents=True,exist_ok=True);f=d/f'{o["id"]}.html';f.write_text(piece(o))
    out=R/base/(png_dir or "png")/sub/f'{o["id"]}.png'
    JOBS.append(dict(html=str(f),out=str(out),w=o["w"],h=o["h"],scale=1))
F=lambda **k:dict(w=1080,h=1350,**k)
S=lambda **k:dict(w=1080,h=1920,layout="story",**k)
SOC="08_SOCIAL_MEDIA"
# ---------- FEED (12) ----------
feed=[
 F(id="feed-01-reset-menos-ruido",layout="top",photo=(CON,"conceito-sauna-vista-mata"),bg="forest",eyebrow="Reset e desconexão",title="Menos ruído.<br><em>Mais vida.</em>",body="Uma pausa de verdade, cercada de mata e luz natural.",fh=.52),
 F(id="feed-02-reset-pausa",layout="type",bg="sand",eyebrow="Reset e desconexão",title="Seu corpo merece<br>uma <em>pausa.</em>",body="Desacelere. Reconecte-se. Viva melhor.",ts=104),
 F(id="feed-03-recovery-calor-gelo",layout="top",photo=(CON,"futuro-sauna"),bg="offwhite",eyebrow="Recovery e movimento",title="Calor, gelo<br>e descanso.",body="Experiências térmicas privativas para uma ou duas pessoas.",pos="center 40%",fh=.58),
 F(id="feed-04-recovery-circuito",layout="type",bg="forest",eyebrow="Recovery e movimento",title="Um circuito, <em>só seu.</em>",lst=["Sauna panorâmica","Imersão gelada","Hidromassagem","Descanso e massagem"],ls=40,ts=92),
 F(id="feed-05-longevity-habito",layout="type",bg="offwhite",eyebrow="Longevidade e hábitos saudáveis",title="Autocuidado é<br><em>hábito,</em> não evento.",body="Pequenos rituais, repetidos com calma, mudam o ritmo da semana.",ts=100),
 F(id="feed-06-longevity-ritual",layout="bottom",photo=(CON,"futuro-massagem"),bg="sand",eyebrow="Longevidade e hábitos saudáveis",title="Um novo ritual<br>para viver melhor.",body="Tempo de qualidade para você, com regularidade.",fh=.56),
 F(id="feed-07-natureza-madeira-vidro",layout="arch",photo=(CON,"conceito-sauna-vidro"),bg="forest",eyebrow="Natureza e arquitetura",title="Madeira, vidro<br>e vegetação.",aw=520,ah=600,apt=64,ts=76,pos="center 35%",fm=30),
 F(id="feed-08-natureza-agua",layout="top",photo=(REA,"op08"),bg="offwhite",eyebrow="Natureza e arquitetura",title="Água, madeira<br>e mata.",body="O ritmo do lugar define o ritmo do cuidado.",fh=.56),
 F(id="feed-09-exp-um-circuito",layout="arch",photo=(CON,"conceito-sauna-ducha-vapor"),bg="sand",eyebrow="Experiências e lifestyle",title="O luxo de ter<br>tempo para você.",aw=520,ah=600,apt=64,ts=74,pos="center 45%",fm=30),
 F(id="feed-10-exp-exclusividade",layout="top",photo=(CON,"futuro-ofuro"),bg="forest",eyebrow="Experiências e lifestyle",title="A exclusividade de<br><em>cuidar da vida.</em>",fh=.54,body="Para uma pessoa ou para duas."),
 F(id="feed-11-comunidade-fundadores",layout="type",bg="forest",eyebrow="Comunidade e membros fundadores",title="Quem ajuda a<br>desenhar o clube.",body="Estamos ouvindo pessoas de Florianópolis e região sobre o futuro Zion Wellness Club. Projeto em desenvolvimento.",ts=100),
 F(id="feed-12-comunidade-projeto",layout="bottom",photo=(CON,"conceito-aerea-complexo"),bg="offwhite",eyebrow="Comunidade e membros fundadores",title="Um clube pensado<br>com quem vai usar.",body="Conceito do projeto. Sujeito a validação e aprovações.",fh=.5),
]
for o in feed: emit(SOC,"feed",o)
# ---------- STORIES (6) ----------
stories=[
 S(id="story-01-reset",photo=(CON,"conceito-sauna-vista-mata"),bg="forest",eyebrow="Reset e desconexão",title="Menos ruído.<br><em>Mais vida.</em>",body="Uma pausa de verdade na natureza.",ts=96,fm=30),
 S(id="story-02-recovery",photo=(CON,"futuro-sauna"),bg="offwhite",eyebrow="Recovery e movimento",title="Calor, gelo<br>e descanso.",body="Circuito privativo para uma ou duas pessoas.",ts=96,fm=30,pos="center 40%"),
 S(id="story-03-longevity",photo=(CON,"futuro-massagem"),bg="sand",eyebrow="Longevidade e hábitos saudáveis",title="Autocuidado<br>vira <em>hábito.</em>",body="Pequenos rituais, toda semana.",ts=96,fm=30),
 S(id="story-04-natureza",photo=(REA,"op08"),bg="forest",eyebrow="Natureza e arquitetura",title="Água, madeira<br>e mata.",body="O lugar ensina o ritmo.",ts=96,fm=30),
 S(id="story-05-experiencias",photo=(CON,"conceito-sauna-ducha-vapor"),bg="offwhite",eyebrow="Experiências e lifestyle",title="O verdadeiro luxo<br>é viver bem.",body="Experiências para uma ou duas pessoas.",ts=96,fm=30,pos="center 45%"),
 S(id="story-06-comunidade",photo=(CON,"conceito-aerea-complexo"),bg="sand",eyebrow="Comunidade e membros fundadores",title="Ajude a desenhar<br>o futuro clube.",body="Pesquisa de interesse. Projeto em desenvolvimento.",ts=92,fm=30),
]
for o in stories: emit(SOC,"stories",o)
# ---------- CARROSSEIS (3) ----------
def car(cid,slides):
    for i,s in enumerate(slides,1):
        s=dict(s);s["id"]=f"{cid}-{i:02d}";s.setdefault("w",1080);s.setdefault("h",1350);s["eyebrow"]=s.get("eyebrow","")+(f' · {i}/{len(slides)}' if s.get("eyebrow") else f'{i}/{len(slides)}')
        emit(SOC,"carrosseis",s)
car("carrossel-A-um-circuito-cinco-momentos",[
 dict(layout="top",photo=(CON,"conceito-sauna-vidro"),bg="forest",eyebrow="Um circuito",title="Cinco momentos.<br><em>Um ritmo só seu.</em>",body="Deslize para conhecer o conceito.",fh=.56),
 dict(layout="type",bg="offwhite",eyebrow="Momento 1",title="Calor.",body="Sauna panorâmica de madeira e vidro, de frente para a vegetação.",ts=150),
 dict(layout="type",bg="sand",eyebrow="Momento 2",title="Gelo.",body="Imersão gelada com refrigeração contínua, para alternar com o calor no seu tempo.",ts=150),
 dict(layout="type",bg="offwhite",eyebrow="Momento 3",title="Água.",body="Hidromassagem para uso comercial, ducha externa e deck.",ts=150),
 dict(layout="type",bg="forest",eyebrow="Momento 4 e 5",title="Descanso<br>e massagem.",body="Área de descanso e área de massagem, tudo no mesmo circuito, para uma ou duas pessoas. Projeto em desenvolvimento.",ts=120)])
car("carrossel-B-o-que-e-o-clube",[
 dict(layout="type",bg="forest",eyebrow="Zion Wellness Club",title="Um clube boutique<br>de bem-estar.",body="Integrado à natureza, com experiências térmicas privativas.",ts=100),
 dict(layout="type",bg="offwhite",eyebrow="O que não somos",title="Não somos academia,<br>clínica ou spa romântico.",body="E também não somos só um espaço para alugar sauna e jacuzzi.",ts=88),
 dict(layout="bottom",photo=(CON,"conceito-aerea-complexo"),bg="sand",eyebrow="O que somos",title="Um novo estilo<br>de vida.",body="Autocuidado, recuperação e relaxamento como rotina.",fh=.5),
 dict(layout="type",bg="forest",eyebrow="Status",title="Projeto em<br>desenvolvimento.",body="Estamos ouvindo o interesse de pessoas de Florianópolis e região. Não há reserva nem compra nesta etapa.",ts=100)])
car("carrossel-C-cinco-pilares",[
 dict(layout="type",bg="offwhite",eyebrow="Cinco pilares",title="O que sustenta<br>a nossa <em>marca.</em>",ts=104),
 dict(layout="type",bg="forest",eyebrow="Pilar 1 e 2",title="Longevity<br>Recovery",body="Hábitos de vida saudável. Recuperação física e relaxamento.",ts=130),
 dict(layout="type",bg="sand",eyebrow="Pilar 3 e 4",title="Reset<br>Nature",body="Desconexão e equilíbrio. Conexão profunda com a natureza.",ts=130),
 dict(layout="type",bg="offwhite",eyebrow="Pilar 5",title="Lifestyle",body="Transformar o autocuidado em hábito.",ts=150),
 dict(layout="top",photo=(CON,"conceito-sauna-vista-mata"),bg="forest",eyebrow="Reset. Recover. Live.",title="Um novo ritual<br>para viver melhor.",fh=.55)])
# ---------- CAPAS DE REELS (3) ----------
for o in [S(id="reels-capa-01-reset",photo=(CON,"conceito-sauna-vista-mata"),bg="forest",eyebrow="Reset",title="3 minutos<br>de pausa.",body="Respire. Desacelere.",ts=110,fm=30,fh=.5),
 S(id="reels-capa-02-circuito",photo=(CON,"futuro-sauna"),bg="sand",eyebrow="O circuito",title="Calor,<br>gelo e água.",body="Como funciona o conceito.",ts=110,fm=30,fh=.5,pos="center 40%"),
 S(id="reels-capa-03-bastidores",photo=(CON,"conceito-passarela-noite"),bg="offwhite",eyebrow="Bastidores do projeto",title="Como o clube<br>está nascendo.",body="Projeto em desenvolvimento.",ts=110,fm=30,fh=.5)]: emit(SOC,"reels-capas",o)
# ---------- CAMPANHA DE VALIDAÇÃO (3) / INSTITUCIONAL (3) / FUTUROS MEMBROS (3) / APRESENTAÇÃO (3) ----------
N="Pesquisa de interesse. Projeto em desenvolvimento."
for o in [F(id="validacao-01",layout="top",photo=(CON,"conceito-sauna-vidro"),bg="forest",eyebrow="Florianópolis e região",title="E se cuidar de você<br>virasse o melhor<br>momento da semana?",ts=70,fh=.5,notice=N),
 F(id="validacao-02",layout="type",bg="offwhite",eyebrow="Pesquisa de interesse",title="Você usaria um<br>circuito privativo<br>de bem-estar?",body="Sauna, gelo, hidromassagem, descanso e massagem, para uma ou duas pessoas.",ts=88,notice=N),
 F(id="validacao-03",layout="arch",photo=(CON,"futuro-sauna"),bg="sand",eyebrow="Diga o que você espera",title="Ajude a desenhar<br>o clube.",aw=500,ah=560,apt=64,ts=78,fm=30,notice=N)]: emit(SOC,"campanha-validacao",o)
for o in [F(id="institucional-01-assinatura",layout="type",bg="forest",eyebrow="Zion Wellness Club",title="Reset.<br>Recover.<br><em>Live.</em>",ts=150,foot="Natural Luxury Wellness"),
 F(id="institucional-02-luxo-tempo",layout="top",photo=(CON,"conceito-sauna-vista-mata"),bg="offwhite",eyebrow="Natural luxury wellness",title="O luxo de ter<br>tempo para você.",body="Clube boutique de bem-estar integrado à natureza.",fh=.54),
 F(id="institucional-03-zion-group",layout="type",bg="sand",eyebrow="Zion Hotel Group International",title="A experiência da<br>hospitalidade Zion,<br>agora em <em>bem-estar.</em>",body="Projeto em desenvolvimento.",ts=84)]: emit(SOC,"institucionais",o)
for o in [F(id="membros-01-lista",layout="top",photo=(CON,"futuro-ofuro"),bg="forest",eyebrow="Futuros membros",title="Entre na lista<br>de interesse.",body="Ajude a definir o que o clube deve ter. Sem compromisso de compra.",fh=.5,notice=N),
 F(id="membros-02-fundadores",layout="type",bg="offwhite",eyebrow="Founding members",title="Seja ouvido<br>desde o começo.",body="Quem entra na lista poderá receber novidades do projeto. Benefícios e condições ainda serão validados.",ts=96,notice=N),
 F(id="membros-03-rotina",layout="bottom",photo=(CON,"futuro-massagem"),bg="sand",eyebrow="Futuros membros",title="E se virasse<br>parte da rotina?",body="Conte como você gostaria de usar o clube.",fh=.52,notice=N)]: emit(SOC,"futuros-membros",o)
for o in [dict(id="apresentacao-01-16x9",w=1920,h=1080,layout="left",photo=(CON,"conceito-aerea-complexo"),bg="forest",eyebrow="O empreendimento",title="Uma estação wellness.<br><em>Um circuito independente.</em>",body="Sauna panorâmica, imersão gelada, hidromassagem, descanso e massagem para até duas pessoas. Projeto em desenvolvimento.",fh=.46,ts=84,bs=30,pad=88,lw=360,bw=760,fm=50),
 dict(id="apresentacao-02-16x9",w=1920,h=1080,layout="right",photo=(CON,"conceito-sauna-vidro"),bg="offwhite",eyebrow="Arquitetura",title="Madeira natural,<br>vidro e paisagismo.",body="Projeto de baixo investimento, pensado para replicar da primeira para a segunda e terceira estação.",fh=.42,ts=84,pad=88,lw=360,bw=760,pos="center 35%",fm=50),
 dict(id="apresentacao-03-quadrado",w=1080,h=1080,layout="left",photo=(CON,"futuro-sauna"),bg="sand",eyebrow="O conceito",title="Calor, gelo<br>e descanso.",body="Para uma ou duas pessoas.",fh=.45,ts=64,bs=24,pad=48,lw=220,bw=480,es=15,fm=30)]: emit(SOC,"apresentacao",o)
# ---------- 10 · FOUNDING MEMBERS ----------
CAM="10_FOUNDING_MEMBERS_CAMPAIGN"
CN="Pesquisa de interesse. Projeto em desenvolvimento. Não há reserva nem compra nesta etapa."
ap={
 "A-reset":[F(id="A-reset-01",layout="top",photo=(CON,"conceito-sauna-vista-mata"),bg="forest",eyebrow="A · Reset",title="E se cuidar de você<br>virasse o melhor<br>momento da semana?",ts=68,fh=.5,notice=CN),
            F(id="A-reset-02",layout="type",bg="sand",eyebrow="A · Reset",title="Desacelere.<br>Reconecte-se.<br><em>Viva melhor.</em>",body="Estamos ouvindo Florianópolis e região sobre um clube de bem-estar na natureza.",ts=100,notice=CN),
            S(id="A-reset-story",photo=(CON,"conceito-sauna-vista-mata"),bg="forest",eyebrow="A · Reset",title="Menos ruído.<br><em>Mais vida.</em>",body="Quer ajudar a desenhar um clube de bem-estar? Responda a pesquisa.",ts=96,fm=30)],
 "B-recovery":[F(id="B-recovery-01",layout="top",photo=(CON,"futuro-sauna"),bg="offwhite",eyebrow="B · Recovery",title="Calor, gelo<br>e descanso.",body="Você usaria um circuito privativo para recuperar o ritmo?",fh=.55,notice=CN,ts=84,pos="center 40%"),
            F(id="B-recovery-02",layout="type",bg="forest",eyebrow="B · Recovery",title="Seu corpo merece<br>uma <em>pausa.</em>",body="Sauna, imersão gelada e hidromassagem em um circuito só seu. Conte o que você esperaria.",ts=96,notice=CN),
            S(id="B-recovery-story",photo=(CON,"futuro-sauna"),bg="offwhite",eyebrow="B · Recovery",title="Calor, gelo<br>e descanso.",body="Responda a pesquisa de interesse.",ts=96,fm=30,pos="center 40%")],
 "C-private-wellness":[F(id="C-private-01",layout="arch",photo=(CON,"conceito-sauna-ducha-vapor"),bg="sand",eyebrow="C · Private wellness",title="Um circuito privativo<br>para uma ou duas pessoas.",aw=500,ah=560,apt=64,ts=68,fm=26,notice=CN,pos="center 45%"),
            F(id="C-private-02",layout="type",bg="forest",eyebrow="C · Private wellness",title="A exclusividade de<br><em>cuidar da vida.</em>",body="Pensado para uma ou duas pessoas. Diga se faria sentido para você.",ts=96,notice=CN),
            S(id="C-private-story",photo=(CON,"conceito-sauna-vidro"),bg="sand",eyebrow="C · Private wellness",title="Só você.<br><em>Ou você e alguém.</em>",body="Responda a pesquisa de interesse.",ts=96,fm=30)],
 "D-founding-members":[F(id="D-founding-01",layout="top",photo=(CON,"conceito-aerea-complexo"),bg="forest",eyebrow="D · Founding members",title="Entre na lista de interesse<br>do futuro clube.",ts=70,fh=.5,notice=CN,body="Sem compromisso de compra."),
            F(id="D-founding-02",layout="type",bg="offwhite",eyebrow="D · Founding members",title="Ajude a desenhar<br>o Zion Wellness Club.",body="Quem responde poderá receber novidades do projeto. Condições e benefícios ainda serão definidos.",ts=92,notice=CN),
            S(id="D-founding-story",photo=(CON,"conceito-aerea-complexo"),bg="sand",eyebrow="D · Founding members",title="Seja ouvido<br>desde o começo.",body="Entre na lista de interesse.",ts=96,fm=30)]}
for k,v in ap.items():
    for o in v: emit(CAM,"criativos/"+k,o)
FORM=[dict(id="formulario-capa-1200x628",w=1200,h=628,layout="left",photo=(CON,"conceito-sauna-vidro"),bg="forest",eyebrow="Founding members",title="Ajude a desenhar<br>o clube.",body="Pesquisa de interesse. Projeto em desenvolvimento.",fh=.42,ts=56,bs=22,pad=44,lw=210,bw=480,es=14,fm=22),
 dict(id="formulario-capa-1080x1080",w=1080,h=1080,layout="top",photo=(CON,"conceito-sauna-vidro"),bg="forest",eyebrow="Founding members",title="Ajude a desenhar<br>o clube.",body="Pesquisa de interesse. Projeto em desenvolvimento.",fh=.55,ts=70,bs=26,pad=64,es=17,fm=22),
 dict(id="conclusao-1200x628",w=1200,h=628,layout="left",photo=(CON,"futuro-ofuro"),bg="sand",eyebrow="Recebemos suas respostas",title="Obrigado por<br>ajudar a desenhar<br>o clube.",body="Entraremos em contato apenas sobre o projeto.",fh=.42,ts=48,bs=22,pad=44,lw=210,bw=480,es=14,fm=22),
 dict(id="conclusao-1080x1080",w=1080,h=1080,layout="type",bg="forest",eyebrow="Recebemos suas respostas",title="Obrigado.<br>Você ajuda a<br><em>desenhar o clube.</em>",body="Falaremos com você apenas sobre o projeto. Não há reserva nem compra nesta etapa.",ts=88,bs=26,pad=72)]
for o in FORM: emit(CAM,"formulario",o)
jf=pathlib.Path("/tmp/f2_jobs.json");jf.write_text(json.dumps(JOBS))
subprocess.run(["node",str(R/"_src/shot.js"),str(jf)],check=True,cwd=R)
print(len(JOBS),"pecas")
