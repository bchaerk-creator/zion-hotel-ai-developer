# Plano de investimento (MODELO COM DADOS FICTÍCIOS): mostra a conta aporte -> participação -> distribuição.
# Premissas ilustrativas editáveis abaixo; nenhum número é projeção, estimativa ou promessa.
import pathlib, importlib.util
here = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("bt", here/"build_teaser.py"); 
src = (here/"build_teaser.py").read_text(encoding="utf-8").split("P = []")[0]
ns = {"__file__": str(here/"build_teaser.py")}; exec(src, ns)
CSS, pg, ph, logo, logo_d, IMG = (ns[k] for k in ["CSS","pg","ph","logo","logo_d","IMG"])

CAPTACAO = 3_000_000                       # FICTÍCIO
APORTES = [30_000, 60_000, 120_000, 240_000]
RESULTADOS = [("Cenário A", 150_000), ("Cenário B", 300_000), ("Cenário C", 450_000)]  # resultado líquido distribuível/ano, FICTÍCIO
brl = lambda v: "R$ " + f"{v:,.0f}".replace(",", ".")
pct = lambda v: f"{v*100:.1f}".replace(".", ",") + "%"

rows = ""
for a in APORTES:
    part = a / CAPTACAO
    rows += f'<tr><td><b>{brl(a)}</b></td><td>{pct(part)}</td>' + "".join(f'<td>{brl(r*part)}</td>' for _, r in RESULTADOS) + '</tr>'
rend = "".join(f'<td><b>{pct(r/CAPTACAO)}</b></td>' for _, r in RESULTADOS)
payb = "".join(f'<td>{CAPTACAO/r:.1f}'.replace(".", ",") + ' anos</td>' for _, r in RESULTADOS)
# conferência independente
assert abs(60_000/CAPTACAO*300_000 - 6_000) < 1e-6 and abs(300_000/CAPTACAO - 0.10) < 1e-9 and abs(CAPTACAO/450_000 - 6.666666) < 1e-3

EXTRA = """
table{width:100%;border-collapse:collapse;font-family:A,Arial,sans-serif;font-size:23px;margin:10px 0 18px}
th{color:var(--g);font-weight:700;text-align:left;padding:14px 10px;border-bottom:2px solid var(--g);font-size:20px}
td{padding:14px 10px;border-bottom:1px solid rgba(254,245,240,.22)}
.warn{border:3px solid #FFE600;border-radius:14px;padding:20px 26px;font-family:A,Arial,sans-serif;font-size:24px;line-height:1.4;background:rgba(255,230,0,.08)}
ul.l{list-style:none;font-family:A,Arial,sans-serif;font-size:26px;line-height:1.4} ul.l li{padding:12px 0 12px 34px;position:relative;border-bottom:1px solid rgba(254,245,240,.18)}
ul.l li:before{content:"";position:absolute;left:0;top:25px;width:12px;height:12px;border-radius:50%;background:var(--g)}
"""
FIC = '<div class="warn"><b>DADOS FICTÍCIOS.</b> Exemplo numérico para explicar a conta. Não é projeção, estimativa nem promessa de resultado ou rentabilidade.</div>'
P = []
P.append(pg("", logo + '<div class="box" style="top:300px"><div class="ey">Zion Wellness Club · Documento de trabalho</div><h1 style="margin:20px 0 28px;font-size:84px">Plano de investimento</h1><p>Como funciona a conta: do aporte à participação e à distribuição.</p><br>' + FIC + '<p class="sm" style="margin-top:26px">Uso interno e em reunião reservada. Os números reais (orçamento, receita, custos e estrutura societária) entram quando estiverem validados.</p></div>',1))
P.append(pg("", logo + '<div class="box" style="top:150px"><div class="ey">Passo 1 · O aporte</div><h2 style="margin:16px 0 26px;font-size:54px">Quanto cada aporte representa na captação.</h2>'
 f'<p>Exemplo fictício: captação total de <b>{brl(CAPTACAO)}</b>. Faixas de aporte do cadastro:</p><table><tr><th>Aporte</th><th>Participação na captação</th></tr>'
 + "".join(f'<tr><td><b>{brl(a)}</b></td><td>{pct(a/CAPTACAO)}</td></tr>' for a in APORTES) + '</table>'
 '<p class="sm" style="font-size:22px;opacity:1">Participação = aporte ÷ captação total. A forma jurídica (SPE, SCP ou outra) define direitos, prazos e responsabilidades e precisa ser validada antes de qualquer oferta.</p><br>' + FIC + '</div>',2))
P.append(pg("", logo + '<div class="box" style="top:130px"><div class="ey">Passo 2 · A conta</div><h2 style="margin:16px 0 22px;font-size:50px">Quanto seria distribuído por ano, em exemplos fictícios.</h2>'
 '<p class="sm" style="font-size:22px;opacity:1">Resultado líquido distribuível do empreendimento por ano (já descontados custos, impostos, remuneração da operação e reservas): ' + " · ".join(f'{n}: {brl(v)}' for n, v in RESULTADOS) + '.</p>'
 '<table><tr><th>Aporte</th><th>Part.</th>' + "".join(f'<th>{n}</th>' for n, _ in RESULTADOS) + '</tr>' + rows +
 f'<tr><td colspan="2"><b>Distribuição ÷ aporte, por ano</b></td>{rend}</tr><tr><td colspan="2">Tempo para recuperar o aporte (simples)</td>{payb}</tr></table>'
 '<p class="sm" style="font-size:22px;opacity:1">Leitura: distribuição anual = resultado distribuível × participação. A relação com o aporte é a mesma para todos os aportes, porque a participação é proporcional.</p><br>' + FIC + '</div>',3))
P.append(pg("light", '<div class="box" style="top:120px"><div class="ey">E se não for assim?</div><h2 style="margin:16px 0 28px;font-size:54px">O resultado pode ser menor, zero ou negativo.</h2><ul class="l" style="color:#1B2117">'
 '<li>Durante a obra e a abertura, o empreendimento não gera receita e pode demorar mais que o planejado.</li>'
 '<li>Ocupação, preço médio e sazonalidade mudam o resultado de um ano para o outro.</li>'
 '<li>Custos, impostos e reservas ficam antes da distribuição.</li>'
 '<li>Atrasos, aumento de orçamento ou licenças podem exigir mais capital ou mudar a participação.</li>'
 '<li>É possível perder parte ou todo o capital investido.</li></ul><br><p class="sm" style="color:#1B2117;opacity:1;font-size:23px">Por isso, nenhum número deste documento deve ser apresentado como retorno esperado. Resultado passado de outra operação não garante resultado futuro de uma nova.</p></div>',4))
P.append(pg("", logo + '<div class="box" style="top:140px"><div class="ey">Para trocar o exemplo pelo real</div><h2 style="margin:16px 0 22px;font-size:52px">O que precisa estar validado.</h2><ul class="l">'
 '<li>Orçamento total da obra e dos equipamentos, com reserva de contingência.</li>'
 '<li>Cronograma: prazo de obra e de abertura.</li>'
 '<li>Fontes de receita: hospedagem, day spa, circuito, massagens, retiros e imersões.</li>'
 '<li>Ocupação, ticket médio e sazonalidade, com a fonte de cada número.</li>'
 '<li>Custos fixos e variáveis, impostos e remuneração da operação Zion.</li>'
 '<li>Estrutura societária, direitos do investidor, prestação de contas e saída.</li>'
 '<li>Parecer jurídico sobre o enquadramento da oferta e do que pode ser divulgado.</li></ul></div>',5))
P.append(pg("", logo + '<div class="box" style="top:170px"><div class="ey">Próximos passos</div><h2 style="margin:16px 0 30px;font-size:56px">Do exemplo ao plano real.</h2>'
 '<div class="step"><div class="num">1</div><div><h3>Números reais</h3><p>Orçamento e cronograma do projeto; DRE da operação existente como referência.</p></div></div>'
 '<div class="step"><div class="num">2</div><div><h3>Simulação com premissas explícitas</h3><p>Três cenários, com a fonte de cada premissa, incluindo um cenário de resultado zero.</p></div></div>'
 '<div class="step"><div class="num">3</div><div><h3>Validação jurídica e contábil</h3><p>Estrutura, enquadramento e o que pode ser mostrado a quem.</p></div></div>'
 '<div class="step"><div class="num">4</div><div><h3>Apresentação reservada</h3><p>Material final para a reunião de 30 minutos com o investidor.</p></div></div></div>',6))
(here/"plano.html").write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Plano de investimento (modelo fictício)</title><style>{CSS}{EXTRA}</style><body>{"".join(P)}</body></html>', encoding="utf-8")
