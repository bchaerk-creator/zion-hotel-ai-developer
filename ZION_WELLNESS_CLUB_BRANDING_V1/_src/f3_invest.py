"""F3 · Materiais de investidores (11). python3 _src/f3_invest.py → HTML por deck; render com f3_invest_render.js"""
import sys,pathlib,json;sys.path.insert(0,str(pathlib.Path(__file__).parent))
import brand as b, theme as t
ALT="A"; O=b.ROOT/"11_INVESTOR_PRESENTATION"
DISC="Material informativo. Não constitui oferta, promessa de retorno ou garantia de rentabilidade. Projeto em desenvolvimento; premissas sujeitas a validação."
REV="conforme Plano Executivo MVP Rev02 — a inserir"
CONC="Imagem conceitual · projeto em desenvolvimento"
def lg(sc,h): return b.logo_svg(ALT,sc,"h").replace("<svg ",f'<svg style="height:{h}px;width:auto" ',1)
CSS=t.font_face("../../04_TYPOGRAPHY/fonts")+t.root_vars()+"""
*{box-sizing:border-box}body{margin:0;background:#888;font-family:'Manrope',sans-serif;color:#262B27}
.slide{width:1920px;height:1080px;background:#F8F5EE;position:relative;overflow:hidden;page-break-after:always;break-after:page}
.slide.dark{background:#243D32;color:#F8F5EE}.slide.sand{background:#E7DDCB}
.pad{position:absolute;left:120px;right:120px;top:100px;bottom:130px}
.eb{font:600 20px/1 'Manrope';letter-spacing:.26em;text-transform:uppercase;color:#4E5E44;margin:0 0 28px}.dark .eb{color:#E7DDCB}
h1,h2{font-family:'Cormorant Garamond',serif;font-weight:500;color:#243D32;margin:0;line-height:1.02}.dark h1,.dark h2{color:#F8F5EE}
h1{font-size:132px}h2{font-size:84px;max-width:1500px}
.lead{font:400 30px/1.5 'Manrope';max-width:1100px;margin:32px 0 0}
.foot{position:absolute;left:120px;right:120px;bottom:44px;display:flex;align-items:center;justify-content:space-between;font:500 15px/1.4 'Manrope';color:#4A4F4A;border-top:1px solid rgba(36,61,50,.25);padding-top:18px}.dark .foot{color:#E7DDCB;border-color:rgba(231,221,203,.35)}
.foot .d{max-width:1100px}.foot .n{font-variant-numeric:tabular-nums;font-weight:600;letter-spacing:.1em}
.cols{display:grid;gap:36px;margin-top:56px}.c3{grid-template-columns:repeat(3,1fr)}.c2{grid-template-columns:1fr 1fr}.c4{grid-template-columns:repeat(4,1fr)}
.blk h3{font:600 34px/1.15 'Cormorant Garamond',serif;color:#243D32;margin:0 0 14px}.dark .blk h3{color:#F8F5EE}
.ph{border:2px dashed #8E744F;padding:22px 24px;font:500 22px/1.45 'Manrope';color:#4A4F4A;min-height:170px;background:rgba(231,221,203,.35)}.blk .ph{min-height:360px;font-size:26px}.dark .ph{color:#E7DDCB;background:rgba(0,0,0,.15);border-color:#B79A70}
.tag{display:inline-block;font:600 15px 'Manrope';letter-spacing:.2em;text-transform:uppercase;padding:8px 14px;border:1px solid #243D32;color:#243D32}.dark .tag{border-color:#E7DDCB;color:#E7DDCB}
table{border-collapse:collapse;width:100%;margin-top:48px;font-variant-numeric:tabular-nums}th{font:600 18px 'Manrope';letter-spacing:.14em;text-transform:uppercase;text-align:left;padding:18px 20px;border-bottom:3px solid #243D32;color:#243D32}td{padding:22px 20px;border-bottom:1px solid rgba(36,61,50,.25);font:500 26px 'Manrope';color:#4A4F4A}td:first-child{color:#262B27;font-weight:600}
.img{position:absolute;top:0;bottom:0;right:0;width:760px;background:#E7DDCB}.img img{width:100%;height:100%;object-fit:cover}
.imgcap{position:absolute;right:0;bottom:0;width:760px;background:#243D32;color:#E7DDCB;font:500 16px 'Manrope';padding:14px 24px;letter-spacing:.06em}
.kpi{min-height:300px;border:1px solid rgba(36,61,50,.3);padding:28px;background:#fff;min-height:220px}.kpi b{display:block;font:600 24px/1.2 'Manrope';color:#243D32;margin-bottom:12px}.kpi span{font:500 20px/1.4 'Manrope';color:#4A4F4A}
.st{position:relative;padding:36px;border:1px solid rgba(36,61,50,.3);background:#fff;min-height:430px}.st .no{font:500 90px/1 'Cormorant Garamond',serif;color:#243D32}.st h3{font:600 36px 'Cormorant Garamond',serif;margin:10px 0 12px;color:#243D32}
.line{height:2px;background:#B79A70;margin:56px 0 0;position:relative}
.chart{margin-top:48px;border:1px solid rgba(36,61,50,.3);background:#fff;height:560px;position:relative}
.chart .lab{position:absolute;left:0;right:0;top:50%;text-align:center;font:600 24px 'Manrope';letter-spacing:.1em;color:#6B706A;text-transform:uppercase}
.mark{position:absolute;top:80px;right:120px}
.a4 .page{width:794px;height:1123px}
"""
def foot(n,dark=False):
    return f'<div class="foot"><span>{lg("negativo" if dark else "positivo",40)}</span><span class="d">{DISC}</span><span class="n">{n:02d}</span></div>'
class Deck:
    def __init__(s,name,title): s.name=name;s.title=title;s.sl=[]
    def add(s,html,cls=""): s.sl.append((html,cls))
    def cover(s,title,sub,img=None,k="conceito",cap=CONC):
        im=f'<div class="img"><img src="../../05_PHOTOGRAPHY/assets/{k}/{img}.jpg" alt=""></div><div class="imgcap">{cap}</div>' if img else ""
        s.add(f'<div class="pad" style="top:90px"><div>{lg("negativo",96)}</div><div style="margin-top:210px;max-width:{1000 if img else 1500}px"><p class="eb">{sub}</p><h1 style="font-size:{100 if img else 132}px">{title}</h1></div></div>{im}<div class="foot" style="right:{880 if img else 120}px"><span class="d">{DISC}</span></div>',"dark")
    def blocks(s,eb,title,items,cols=3,lead=None,cls=""):
        h="".join(f'<div class="blk"><h3>{a}</h3><div class="ph">[preencher: {p}]</div></div>' for a,p in items)
        ld=f'<p class="lead">{lead}</p>' if lead else ""
        s.add(f'<div class="pad"><p class="eb">{eb}</p><h2>{title}</h2>{ld}<div class="cols c{cols}">{h}</div></div>@@FOOT@@',cls)
    def table(s,eb,title,heads,rows,lead=None):
        th="".join(f"<th>{x}</th>" for x in heads); tr="".join("<tr>"+f"<td>{r}</td>"+"".join("<td>[—]</td>" for _ in heads[1:])+"</tr>" for r in rows)
        ld=f'<p class="lead" style="font-size:26px">{lead}</p>' if lead else ""
        s.add(f'<div class="pad"><p class="eb">{eb}</p><h2>{title}</h2>{ld}<table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>@@FOOT@@')
    def chart(s,eb,title,lab,lead=None):
        ld=f'<p class="lead" style="font-size:26px">{lead}</p>' if lead else ""
        ax='<svg width="100%" height="100%" viewBox="0 0 1680 560" preserveAspectRatio="none"><g stroke="#B79A70" stroke-width="2" fill="none"><path d="M90 40 V500 H1640"/></g><g stroke="rgba(36,61,50,.12)">'+"".join(f'<line x1="90" x2="1640" y1="{y}" y2="{y}"/>' for y in (130,220,310,400))+'</g></svg>'
        s.add(f'<div class="pad"><p class="eb">{eb}</p><h2>{title}</h2>{ld}<div class="chart">{ax}<div class="lab">{lab}</div></div></div>@@FOOT@@')
    def kpis(s,eb,title,items):
        h="".join(f'<div class="kpi"><b>{a}</b><span>{d}<br>Meta: [a validar]</span></div>' for a,d in items)
        s.add(f'<div class="pad"><p class="eb">{eb}</p><h2>{title}</h2><div class="cols c4" style="margin-top:48px">{h}</div></div>@@FOOT@@')
    def stations(s,eb,title):
        sts=[("1ª estação","Circuito único e independente para até duas pessoas. Marco de validação do modelo.","[preencher: prazo e premissas — "+REV+"]"),("2ª estação","Replicação do padrão visual e operacional, após validação da primeira.","[preencher: condição de início, a validar]"),("3ª estação","Consolidação do modelo replicável e avaliação de novas praças.","[preencher: condição de início, a validar]")]
        h="".join(f'<div class="st"><div class="no">{i+1:02d}</div><h3>{a}</h3><p style="font:500 24px/1.45 Manrope;color:#4A4F4A">{d}</p><div class="ph" style="margin-top:18px;min-height:110px;font-size:20px">{p}</div></div>' for i,(a,d,p) in enumerate(sts))
        s.add(f'<div class="pad"><p class="eb">{eb}</p><h2>{title}</h2><div class="cols c3" style="margin-top:56px">{h}</div></div>@@FOOT@@')
    def closing(s,title="Próximos passos e avisos"):
        s.add(f'<div class="pad"><p class="eb">Avisos</p><h2>{title}</h2><p class="lead">Este material descreve um projeto em desenvolvimento. Números, prazos, orçamento e demanda serão apresentados somente após validação e com a fonte indicada. Nome e marca sujeitos a verificação de propriedade intelectual.</p><div class="ph" style="margin-top:56px;max-width:1500px">[preencher: contato responsável e data da versão]</div></div>@@FOOT@@',"dark")
    def html(s):
        out=[]
        for i,(h,c) in enumerate(s.sl,1):
            dark="dark" in c
            if "@@FOOT@@" in h: h=h.replace("@@FOOT@@",foot(i,dark))
            out.append(f'<section class="slide {c}">{h}</section>')
        return f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{s.title}</title><style>{CSS}@page{{size:1920px 1080px;margin:0}}</style></head><body>{"".join(out)}</body></html>'
    def save(s):
        d=O/s.name;d.mkdir(exist_ok=True);(d/"deck.html").write_text(s.html());return d
DECKS=[]
def D(n,t_):
    d=Deck(n,t_);DECKS.append(d);return d
# 01 teaser
d=D("01_teaser","Teaser de investimento · Zion Wellness Club")
d.cover("Um modelo de bem-estar pensado para nascer pequeno e replicar.","Teaser de investimento · Zion Wellness Club","conceito-sauna-vista-mata")
d.blocks("A oportunidade","Clube boutique de bem-estar, integrado à natureza",[("O conceito","circuito térmico privativo para 1 ou 2 pessoas, sauna, imersão gelada, hidromassagem, descanso e massagem"),("O modelo","experiências avulsas e planos recorrentes (hipótese a validar)"),("A Zion","experiência operacional do grupo em hospitalidade, sem números sem fonte")],lead="Projeto em desenvolvimento: números e premissas entram somente após validação.")
# 02 pitch
d=D("02_pitch-deck","Pitch deck · Zion Wellness Club")
d.cover("Zion Wellness Club","Pitch deck · modelo para preenchimento","conceito-sauna-ducha-vapor")
d.add(f'<div class="pad"><p class="eb">Sobre este material</p><h2>Status e leitura responsável</h2><p class="lead">Este é um modelo de apresentação. Todo campo entre colchetes precisa de dado validado e fonte antes do uso externo. Não há projeções, retornos ou demanda comprovados aqui.</p><div class="cols c3"><div class="blk"><h3>Versão</h3><div class="ph">[preencher: versão e data]</div></div><div class="blk"><h3>Fonte dos números</h3><div class="ph">{REV}</div></div><div class="blk"><h3>Aprovação</h3><div class="ph">[preencher: responsável pela revisão]</div></div></div></div>@@FOOT@@')
d.blocks("Tese","Cuidar de si como parte da rotina",[("Quem somos","clube boutique de bem-estar integrado à natureza"),("O que não somos","academia, clínica médica, spa romântico ou aluguel de saunas"),("Por que agora","evidência de mercado validada, com fonte e data")])
d.blocks("Oportunidade","Problema e hipótese de valor",[("Dor do cliente","hipótese de pesquisa de interesse (Founding Members)"),("Solução","circuito privativo e ritual de autocuidado"),("Evidência","resultados da validação, quando existirem")])
d.blocks("Produto","Um circuito independente para até duas pessoas",[("Calor e frio","sauna panorâmica e imersão gelada"),("Água e descanso","hidromassagem comercial, ducha externa, área de descanso"),("Cuidado","área de massagem, paisagismo e deck")],lead="Conforme o projeto arquitetônico e o orçamento MVP existentes.")
d.blocks("Marca","Uma marca, várias experiências",[("Reset · Recovery","desconexão, calor, frio e recuperação"),("Longevity · Lifestyle","hábitos e autocuidado recorrente"),("Duo · Signature · Membership","formatos a validar")])
d.blocks("Modelo de negócio","Experiências avulsas e recorrência",[("Avulso","modelo de preço: a definir e validar"),("Recorrente","planos: a definir e validar"),("Complementares","serviços adicionais: a definir")])
d.blocks("Implantação","Eficiência de implantação",[("CAPEX","valor "+REV),("Prazo","cronograma "+REV),("Licenças e validações","pendências técnicas e legais")])
d.stations("Replicação","Da primeira à terceira estação")
d.blocks("Crescimento","Expansão financiada pela geração de caixa",[("Hipótese","a expansão ocorre conforme a geração de caixa da operação — hipótese do modelo, a validar"),("Condições","critérios de decisão para a 2ª estação"),("Riscos","o que pode atrasar ou impedir")],lead="Hipótese de modelo, não promessa.")
d.add('<div class="pad" style="right:880px"><p class="eb">Experiência Zion</p><h2>Operação em hospitalidade</h2><p class="lead" style="font-size:26px">A Zion opera hospedagem em contato com a natureza. A foto ao lado é de operação real da Zion Bubble Glamping, usada só como referência de linguagem; não é o Wellness Club.</p><div class="ph" style="margin-top:40px">[preencher: aprendizados operacionais com fonte]</div></div><div class="img"><img src="../../05_PHOTOGRAPHY/assets/real/op11.jpg" alt=""></div><div class="imgcap">Foto real · Zion Bubble Glamping</div>@@FOOT@@')
d.blocks("Validação","Founding Members: pesquisa de interesse",[("Método","campanha de interesse em Florianópolis e região"),("Resultado","a inserir após a coleta; sem estimativas"),("Aprendizado","o que muda no projeto")])
d.kpis("Acompanhamento","Indicadores que vamos acompanhar",[("Interesse","cadastros qualificados"),("Conversão","interesse para experiência"),("Recorrência","retenção de membros"),("Ocupação","uso do circuito")])
d.blocks("Riscos","Riscos e pendências",[("Técnicos","validação de equipamentos e segurança"),("Jurídicos","marca, licenças, saúde e segurança"),("Comerciais","demanda e preço, a validar")])
d.closing()
# 03 capex
d=D("03_capex","Apresentação de CAPEX · Zion Wellness Club")
d.cover("CAPEX","Apresentação de investimento inicial · modelo","conceito-aerea-complexo")
d.table("CAPEX","Estrutura do investimento inicial",["Item","Valor","Fonte"],["Sauna panorâmica","Imersão gelada com refrigeração","Hidromassagem comercial","Ducha, deck e paisagismo","Áreas de descanso e massagem","Licenças, projetos e contingência"],lead=(REV[0].upper()+REV[1:])+".")
d.blocks("CAPEX","Premissas e soluções de baixo investimento",[("Premissas","lista validada"),("Alternativas","soluções compatíveis com o MVP"),("Riscos de custo","itens sensíveis e margem de segurança")])
d.closing()
# 04 opex
d=D("04_opex","Apresentação de OPEX · Zion Wellness Club")
d.cover("OPEX","Custos operacionais recorrentes · modelo","conceito-massagem-mata")
d.table("OPEX","Estrutura de custos operacionais",["Item","Valor mensal","Fonte"],["Energia e água","Equipe e escalas","Manutenção e limpeza","Insumos e enxoval","Marketing e vendas","Impostos e taxas"],lead=(REV[0].upper()+REV[1:])+".")
d.blocks("OPEX","Premissas operacionais",[("Capacidade","horários e rotação, a definir"),("Equipe","funções e treinamento"),("Segurança","rotinas e responsáveis")])
d.closing()
# 05 projeções
d=D("05_projecoes-financeiras","Projeções financeiras · Zion Wellness Club")
d.cover("Projeções financeiras","Modelo de apresentação · sem números","futuro-ofuro")
d.chart("Projeções","Receita, custos e caixa","Gráfico a preencher · sem dados","Nenhum número deste modelo é projeção. Insira cenários validados com premissas explícitas.")
d.table("Cenários","Cenários e premissas",["Premissa","Conservador","Base","Otimista"],["Ocupação do circuito","Preço médio por experiência","Mix avulso e recorrente","Retenção de membros"],lead="Preencha somente com premissas validadas e fonte.")
d.blocks("Sensibilidade","O que mais altera o resultado",[("Variáveis","lista"),("Faixas","intervalos validados"),("Leitura","o que o investidor deve observar")])
d.closing()
# 06 cronograma
d=D("06_cronograma-expansao","Cronograma de expansão · Zion Wellness Club")
d.cover("Cronograma de expansão","Da primeira à terceira estação · modelo","conceito-passarela-noite")
d.stations("Expansão","Uma estação de cada vez")
d.table("Marcos","Marcos da 1ª estação",["Marco","Prazo","Responsável"],["Aprovação de marca e projeto","Licenças e validações","Implantação","Pré-abertura com lista de interesse","Operação assistida"],lead="Prazos: "+REV+".")
d.closing()
# 07 kpis
d=D("07_indicadores-desempenho","Indicadores de desempenho · Zion Wellness Club")
d.cover("Indicadores de desempenho","Painel de acompanhamento · modelo","futuro-sauna")
d.kpis("Comercial","Aquisição e conversão",[("Cadastros","interesse qualificado"),("Custo por cadastro","eficiência de aquisição"),("Conversão","interesse para uso"),("Origem","canal de entrada")])
d.kpis("Operação e cliente","Experiência e recorrência",[("Uso do circuito","horários ocupados"),("Satisfação","pesquisa pós-ritual"),("Retenção","membros ativos"),("Segurança","ocorrências registradas")])
d.closing()
for d in DECKS: d.save()
# --- plano de negócios A4 ---
A4=CSS+"@page{size:A4;margin:0}.pg{width:794px;height:1123px;background:#F8F5EE;position:relative;overflow:hidden;page-break-after:always}.pg.dark{background:#243D32;color:#F8F5EE}.pp{position:absolute;left:70px;right:70px;top:80px;bottom:90px}.pg h1{font-size:64px}.pg h2{font-size:42px}.pg .eb{font-size:11px}.pg p{font:400 14px/1.6 Manrope;max-width:600px}.pg .ph{font-size:13px;min-height:90px;padding:14px}.pg td{font-size:13px;padding:10px 8px}.pg th{font-size:10px;padding:10px 8px}.pg .fo{position:absolute;left:70px;right:70px;bottom:36px;font:500 9px/1.4 Manrope;color:#4A4F4A;border-top:1px solid rgba(36,61,50,.25);padding-top:10px;display:flex;justify-content:space-between;gap:20px}.pg.dark .fo{color:#E7DDCB}.toc{list-style:none;padding:0;margin:30px 0}.toc li{display:flex;justify-content:space-between;border-bottom:1px solid rgba(36,61,50,.25);padding:14px 0;font:500 16px Manrope}.toc b{font:500 26px 'Cormorant Garamond',serif;color:#243D32;margin-right:16px}"
CH=["Sumário executivo","Conceito e posicionamento","Mercado e validação","Produto e experiência","Modelo comercial","Operação","Implantação e CAPEX","OPEX e projeções","Expansão","Riscos e pendências"]
def fo(n,dark=False): return f'<div class="fo"><span>{DISC}</span><span>{n:02d}</span></div>'
pg=[f'<section class="pg dark"><div class="pp"><div>{lg("negativo",64)}</div><div style="margin-top:300px"><p class="eb" style="color:#E7DDCB">Plano de negócios · modelo</p><h1>Zion Wellness Club</h1><p style="color:#E7DDCB;margin-top:18px">Versão [preencher] · [data]</p></div></div>{fo(1)}</section>',
 '<section class="pg"><div class="pp"><p class="eb">Conteúdo</p><h2>Sumário</h2><ol class="toc" style="padding:0">'+"".join(f'<li><span><b>{i+1:02d}</b>{c}</span><span>[pág.]</span></li>' for i,c in enumerate(CH))+f'</ol></div>{fo(2)}</section>']
for i,(n,extra) in enumerate([("03","Capítulo-modelo"),("04","Capítulo-modelo · tabela"),("05","Capítulo-modelo · gráfico")]):
    body={0:'<p>Texto introdutório do capítulo: objetivo, escopo e fonte dos dados. Linguagem clara, sem promessa de resultado.</p><div class="ph" style="margin-top:20px">[preencher: texto do capítulo com fontes]</div><div class="ph" style="margin-top:20px">[preencher: destaques validados]</div>',
          1:'<p>Tabela-modelo. Use apenas valores validados.</p><table style="font-size:13px"><thead><tr><th>Item</th><th>Valor</th><th>Fonte</th></tr></thead><tbody>'+"".join('<tr><td>[item]</td><td>[—]</td><td>[—]</td></tr>' for _ in range(6))+'</tbody></table>',
          2:'<p>Gráfico-modelo, sem dados.</p><div class="chart" style="height:420px"><div class="lab" style="font-size:14px">Gráfico a preencher · sem dados</div></div>'}[i]
    pg.append(f'<section class="pg"><div class="pp"><p class="eb">Capítulo [nº] · {extra}</p><h2>[Título do capítulo]</h2>{body}</div>{fo(int(n))}</section>')
(O/"08_plano-de-negocios").mkdir(exist_ok=True)
(O/"08_plano-de-negocios/deck.html").write_text(f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Plano de negócios · modelo</title><style>{A4}</style></head><body>{"".join(pg)}</body></html>')
print("invest html ok",[d.name for d in DECKS])
