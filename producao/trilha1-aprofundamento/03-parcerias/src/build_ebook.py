"""Gera o HTML do e-book «Aprofundamento 7A · Parcerias com a Zion» (Trilha 1 · Pilar 7), no molde visual e narrativo do e-book
do Pilar 7 e da 6B (src/estilo.py, a mesma identidade e a mesma escala do Pilar 6). Caso: a Marina avalia a parceria
(PLANO.md, seção 7). Todos os números vêm de src/caso.py, que confere cada valor com o plano e com as lições 6A e 6B.
Sem número de divisão, sem percentual de participação, sem número do COPY_PARCEIRO.md. Conteúdo jurídico só como definição,
pergunta e lista de verificação, sempre mandado ao advogado e ao contador.
Saída: src/ebook/ebook.html. Depois:
  node src/render.js src/ebook/ebook.html ../../../docs/trilha1/materiais/Pilar-7A-Parcerias-ebook.pdf --min 40 --max 52
Uso: python3 -I src/build_ebook.py"""
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from estilo import css, AVISO, FICT, CURSO, JURI, DIV, CABANA
import caso as c

OUT = pathlib.Path(__file__).resolve().parent / "ebook"; OUT.mkdir(exist_ok=True)
brl, num, dec, data = c.brl, c.num, c.dec, c.data
H = []
add = H.append
CHK = '<svg viewBox="0 0 24 24" style="width:.8em;height:.8em;vertical-align:-.05em"><path d="M3 13l6 6L21 5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ZION_AVALIA = "A Zion avalia cada caso."
NAO_OFERTA = "Não é oferta de investimento."


# ---------------------------------------------------------------- peças do molde do Pilar 6 (iguais às da 6A e da 6B)
def cap(nn, rotulo, titulo, deck, porque, neste, abre):
    add(f'<section class="cap"><div class="cab"><div class="k">Capítulo {nn}<b>{rotulo}</b></div><span class="n">{nn}</span>'
        f'<h2>{titulo}</h2><p class="deck">{deck}</p></div><div class="regua"></div>'
        f'<div class="porque"><div><span>Por que fazer isso</span>{porque[0]}</div><div><span>Como vamos fazer</span>{porque[1]}</div>'
        f'<div><span>Para que serve</span>{porque[2]}</div></div>'
        + bx("Neste capítulo", "", '<p class="neste">' + " · ".join(neste) + "</p>")
        + f'<p class="abre">{abre}</p>')


def fim(juri=None):
    if juri:
        add(f'<p class="juri"><b>Nota jurídica</b>{juri}</p>')
    add("</section>")


def bx(k, titulo, corpo, cls=""):
    if len(corpo) > 650 and "<table" not in corpo and 'class="tres"' not in corpo and not any(x in cls.split() for x in ("pare", "ex", "levar", "adv")):
        cls = (cls + " solta").strip()
    return f'<div class="bx {cls}"><span class="k">{k}</span>' + (f"<h4>{titulo}</h4>" if titulo else "") + corpo + "</div>"


def ex(titulo, corpo, k=FICT, longa=False):
    return bx(k, titulo, corpo, "ex longa" if longa or corpo.count("<tr") > 12 else "ex")


def pare(pergunta, opcoes, resposta):
    ops = "".join(f'<p class="op"><b>{chr(65 + i)}</b>{o}</p>' for i, o in enumerate(opcoes))
    return bx("Pare e pense", "", f'<p style="font-weight:650">{pergunta}</p>{ops}<p class="ver">Ver a resposta</p><p class="resp">{resposta}</p>', "pare")


def aplic(nao, opera, titulo="No seu caso"):
    return bx("Aplicação", titulo, f"<p><b>Se você ainda não hospeda:</b> {nao}</p><p><b>Se você já opera e quer crescer:</b> {opera}</p>", "escuro-b")


def faca(titulo, campos, nota="Escreva no papel ou direto na ficha «Faça agora · A sua parceria». Esta página não guarda nada."):
    corpo = "".join(f'<p style="font-weight:650;margin-bottom:.6mm">{t}</p><div class="campo{" alto" if a else ""}"></div>' for t, a in campos)
    return bx("Faça agora", titulo, corpo + f'<p class="nota">{nota}</p>', "faca")


def levar(itens):
    return bx("Para levar", "", "<ul>" + "".join(f"<li>{i}</li>" for i in itens) + "</ul>", "levar")


def adv(itens, intro="Leve estas perguntas, por escrito, e anote a resposta com a data e o nome de quem respondeu."):
    return bx("Leve ao advogado", "", f"<p>{intro}</p><ol>" + "".join(f"<li>{i}</li>" for i in itens) + f'</ol><p class="nota">{JURI}</p>', "adv")


def cita(txt, fonte):
    return f'<div class="cita"><q>{txt}</q><small>{fonte}</small></div>'


def tab(cab, linhas, v=(), leg="", larg=None, fixo=False):
    col = "".join(f'<col style="width:{w}">' for w in larg) if larg else ""
    av = ' style="break-inside:avoid' + (';table-layout:fixed"' if fixo else '"') if len(linhas) <= 8 else (' style="table-layout:fixed"' if fixo else "")
    h = f"<table{av}>{col}<thead><tr>" + "".join(f'<th class="{"v" if i in v else ""}">{x}</th>' for i, x in enumerate(cab)) + "</tr></thead><tbody>"
    for ln in linhas:
        cls = ""
        if isinstance(ln[0], str) and ln[0][:1] in "!~":
            cls = "tot" if ln[0][0] == "!" else "sub"; ln = [ln[0][1:]] + list(ln[1:])
        h += f'<tr class="{cls}">' + "".join(f'<td class="{"v" if i in v else ""}">{x}</td>' for i, x in enumerate(ln)) + "</tr>"
    return h + "</tbody></table>" + (f'<p class="leg">{leg}</p>' if leg else "")


LCLS = {"voce": "v", "zion": "z", "a_definir": "d", "investidor": "i", "existe": "v", "nao_se_aplica": "d"}


def lado(l, nomes=None):
    nomes = nomes or {"voce": "você", "zion": "Zion", "a_definir": "a definir", "investidor": "investidor"}
    return f'<span class="lado {LCLS[l]}">{nomes[l]}</span>'


ETAPAS = [("Seleção pela plataforma", "o cadastro do terreno no banco de áreas da Zion"),
          ("Potencial e infraestrutura", "a Zion analisa o que o terreno permite e o que já existe nele"),
          ("Alinhamento de perspectiva", "o que você quer resolver, quanto quer operar e a sua condição sobre a área"),
          ("O instrumento jurídico", "explicado em linguagem simples; o modelo, com advogado e contador"),
          ("A área é sua", "e como isso fica escrito no contrato de cada caso"),
          ("As etapas do desenvolvimento", "projeto, licença, obra, pré-abertura e abertura")]


def etapas_html(on=0):
    return '<div class="etapas">' + "".join(f'<div class="{"on" if i + 1 == on else ""}"><b>{i + 1}</b><i>{t}</i>{s}</div>' for i, (t, s) in enumerate(ETAPAS)) + "</div>"


def mods_html(on=0):
    M = [("1 · A Zion como parceira", ["a área", "a infraestrutura da unidade: deck, luz, água, internet, fossa, mobília"],
          ["as cabanas", "a marca e a reputação", "o sistema e a gestão das reservas", "a formação da equipe"],
          "depende do caso: você, ou alguém contratado por você; ou um gerente local contratado e formado pela Zion", "é uma sociedade entre você e a Zion"),
         ("2 · Investidor, Zion e você", ["a área, a partir da sua matrícula"], ["a Zion avalia buscar investimento para estruturar o projeto na sua área; o papel de cada um sai da análise"],
          "depende do caso", "é uma sociedade entre investidor, Zion e você"),
         ("3 · Você e um investidor, com o método", ["a área e o projeto, com um investidor seu"], ["as instruções da Zion: o próprio curso e a plataforma; a loja, como qualquer fornecedor"],
          "você, ou quem você contratar", "não: a Zion não é sócia")]
    out = []
    for i, (t, voce, zion, opera, socia) in enumerate(M):
        out.append(f'<div class="{"on" if i + 1 == on else ""}"><h4>{t}</h4><span>Você entra com</span><ul>' + "".join(f"<li>{x}</li>" for x in voce)
                   + f'</ul><span>{"A Zion entra com" if i == 0 else "O outro lado"}</span><ul>' + "".join(f"<li>{x}</li>" for x in zion)
                   + f"</ul><span>Quem opera</span>{opera}<span>Sociedade?</span>{socia}</div>")
    return '<div class="mods">' + "".join(out) + "</div>"


# ---------------------------------------------------------------- capa e sumário
add(f"""<div class="capa"><div class="k">Trilha 1 · Pilar 7 · Aprofundamento 7A · Método Zion</div>
<h1>Parcerias com a Zion:<br><i>quem entra com o quê, e a área continua sua</i></h1>
<p class="deck">As três modalidades com que a Zion trabalha, a sociedade em linguagem simples, o quadro de quem entra com o quê e o que levar para a análise. Ao fim deste e-book você está pronto para a página 7A do seu Dossiê, Parcerias.</p>
<div class="pe">{CURSO}</div><span class="num">7A</span></div>""")

SUM = [("00", "Como usar este aprofundamento"), ("01", "A Marina parte da página 7 e da 6B"),
       ("02", "Como a Zion olha um terreno: seis etapas"), ("03", "O alinhamento começa pelo que você quer resolver"),
       ("04", "Modalidade 1 · A Zion como parceira"), ("05", "Modalidade 2 · Investidor, Zion e você"),
       ("06", "Modalidade 3 · Você e um investidor, com o método"), ("07", "Quem entra com o quê, e quem opera"),
       ("08", "A sociedade, em linguagem simples"), ("09", "A área continua sua: como isso fica escrito"),
       ("10", "A divisão: o que entra na conversa"), ("11", "O que levar para a análise"), ("12", "A parceria da Marina, inteira"),
       ("13", "Pratique com a Marina"), ("14", "A página 7A e o próximo passo"), (CHK, "Confira o que ficou")]
add('<div class="sum"><div class="k">Sumário</div><h2>O que tem <i>neste e-book</i></h2><table>'
    + "".join(f'<tr><td class="n">{n}</td><td>{t}</td></tr>' for n, t in SUM) + "</table></div>")

# ---------------------------------------------------------------- 00
cap("00", "Antes de começar", "Como usar <i>este aprofundamento</i>",
    "Ele acompanha o Pilar 7, depois do cadastro do terreno no banco de áreas da Zion. A aula mostra o caminho; aqui você monta a sua parceria com calma, com a página 7, a 6A e a 6B abertas ao lado.",
    ["A página 7 respondeu «como pagar». Falta a parte «com quem»: em qual modalidade o seu caso se encaixa e o que levar à análise.",
     "Com as seis etapas com que a Zion olha um terreno, as três modalidades, a sociedade em linguagem simples e a Marina do começo ao fim.",
     "Para você sair com a página 7A do Dossiê, as perguntas do alinhamento e do advogado, e o próximo passo escrito."],
    ["Este aprofundamento em três respostas", "Antes que você pense", "Duas situações, o mesmo método", "Como ler", "Revisite · Pilar 7 e 6B"],
    "Seja bem-vindo ao aprofundamento 7A. Você já fez a página 7 no Pilar 7, com a decisão, as seis fontes e a diferença entre precisar de dinheiro e precisar de um sócio. Aqui ela ganha uma página irmã, a 7A, que abre a parte «com quem»: a parceria.")
add(bx("Antes de começar", "Este aprofundamento em <i>três respostas</i>", """<div class="tres">
<div><span class="nn">1</span><b>O que você vai aprender</b><ul><li>As seis etapas da Zion</li><li>As três modalidades</li><li>A sociedade: SCP e SPE</li><li>Como a área entra</li></ul></div>
<div><span class="nn">2</span><b>Por que aprender isso</b><ul><li>Dinheiro não é sócio</li><li>O sócio leva resultado, decisão, informação e saída</li><li>O que não se escreve vira briga</li></ul></div>
<div><span class="nn">3</span><b>O resultado que você vai ter</b><ul><li>A página 7A</li><li>O quadro de quem entra com o quê</li><li>As perguntas ao advogado</li><li>O próximo passo</li></ul></div></div>"""))
add('<div class="pergunta"><span>?</span>Em qual das três modalidades o meu caso se encaixa, quem entra com o quê, como a minha área continua minha e o que eu levo para a análise da Zion e para o advogado?</div>')
add("<p>A pergunta do pilar continua a mesma: <b>como pagar, com quem, e avançar, ajustar ou parar?</b> A 7A não troca de assunto. A página 7 respondeu «como pagar», com as seis fontes e o pedido. Agora você abre a parte «com quem»: a parceria. E guarda, desde já, a frase que o Pilar 7 deixou: o dinheiro muda de quem é o risco, não muda a conta.</p>"
    "<p>A primeira versão da página 7A sai em uma tarde, com o que você tem hoje: «a definir» e «não sei» são respostas válidas. A análise da Zion, o alinhamento e a resposta do advogado e do contador levam o tempo deles. " + ZION_AVALIA + "</p>")
add(bx("Antes que você pense", "Três dúvidas comuns neste ponto",
       "<p><b>«A Zion vai entrar no meu projeto?»</b> Ninguém deve prometer. A Zion avalia cada caso: o terreno, a conta e o alinhamento. Aqui você aprende o que levar. Não é oferta de investimento nem proposta de parceria.</p>"
       "<p><b>«Vou perder o meu terreno?»</b> Depende de como a área entra no projeto, e isso se escreve com advogado. O capítulo 09 mostra os dois jeitos e as perguntas. Nada assinado antes do advogado.</p>"
       "<p><b>«Quanto eu ganho?»</b> Aqui não tem número. O capítulo 10 mostra o que entra nessa conversa. " + DIV + "</p>", "crit"))
add(bx("Duas situações, o mesmo método", "",
       "<p>Na primeira tela da ficha você escolhe a sua situação com as mesmas palavras do Marco Zero: <b>«Tenho um terreno e ainda não hospedo ninguém»</b>, <b>«Tenho uma ideia, ou o capital, e ainda não tenho o terreno»</b> ou <b>«Já opero uma hospedagem e quero crescer»</b>. O método serve para Airbnb, casas, apartamentos, pousadas e glampings.</p>"
       "<p><b>Se você ainda não hospeda:</b> leia a 6B e a página 7, avalie as três modalidades e monte o quadro sobre as linhas da sua 6A. Sem terreno ainda, as modalidades 1 e 2 não encaixam agora, porque partem da área de um dono: leia terrenos com o Pilar 1, ou veja a 3 do lado de quem traz o capital.</p>"
       "<p><b>Se você já opera e quer crescer:</b> a modalidade 1 parte de quem já tem área e infraestrutura. No quadro, marque o que <b>já existe</b>: a conta da parceria é a <b>da ampliação</b>, e o que já existe também entra na conversa.</p>"
       , "escuro-b"))
add(bx("Como ler", "Três tipos de caixa e dois rótulos", f"""<ul>
<li><b>Caixas de exemplo:</b> a Marina continua com a gente, como exemplo ilustrativo. Os números novos levam «{FICT}» Os da 6A e da 6B repetem o rótulo da lição de origem. A linha das cabanas leva sempre o aviso: {CABANA[0].lower() + CABANA[1:]}</li>
<li><b>«Leve ao advogado»</b> (capítulos 08 a 10) e a <b>nota jurídica</b> no fim dos capítulos: o que é pergunta, e não resposta. {JURI}</li>
<li><b>«Faça agora»</b> e <b>«Pare e pense»:</b> escreva no papel ou na ficha; responda de cabeça antes de ler a resposta. Cada soma fecha com «Conferência: … Bate.»</li></ul>
<p class="nota">{AVISO}</p>"""))
add(bx("Revisite · Pilar 7 e 6B", "Três perguntas, sem voltar às páginas",
       "<p>1 · No Pilar 7, quais são as seis fontes, e qual delas é a parceria com quem opera? 2 · Que tipos de sócio o Pilar 7 separou, e o que cada um leva? 3 · Qual foi o veredito da sua 6B, e qual é o seu critério para parar?</p>"
       "<p>(Respostas: 1 · recurso próprio, banco, investidor, sócio, pré-venda e parceria com quem opera, a sexta; 2 · o sócio do dinheiro, o sócio operador e o sócio que abre portas, e todos levam quatro coisas: resultado, decisão, informação e saída; 3 · está na sua página 6B. A da Marina deu Redesenhar.)</p>"))
fim()

# ---------------------------------------------------------------- 01
cap("01", "Onde você está", "A Marina parte <i>da página 7 e da 6B</i>",
    "Uma decisão escrita no Pilar 7 e uma conta aberta na 6B. A 7A começa exatamente onde as duas pararam.",
    ["Quem parte do zero refaz o que já fez. Quem parte das páginas 7 e 6B sabe o que a parceria pode e não pode resolver.",
     "Relendo a página 7 da Marina, a 6A e a 6B dela, e o nexo entre as três.",
     "Para você escrever de onde parte, com a data de cada página."],
    ["A página 7 da Marina", "A 6A e a 6B dela", "O nexo", "Por que a parceria não transforma Redesenhar em Avançar"],
    "A Marina tem um terreno de R$ 600 mil, com matrícula de 50.000 m². Desenhou três cabanas de madeira para casal, 38 m² internos e 16 m² de deck, abre com 3 e desenha para 5, opera com uma pessoa local. É a primeira obra dela.")
add(ex("A página 7 da Marina", tab(["Campo", "O que ela escreveu"], [
    ["Decisão", c.PAGINA7["decisao"]], ["Pedido", c.PAGINA7["pedido"]], ["Limite de perda", c.PAGINA7["limite"]],
    ["Sócio", "«Não precisa de sócio: procura dinheiro, não sócio»; investidor e sócio fora por enquanto (não falta gestão nem operação)"],
    ["Garantia", c.PAGINA7["garantia"]], ["O meu caminho", c.PAGINA7["caminho"]]], larg=("26%", "74%")),
    k="Exemplo ilustrativo · a página 7 da Marina"))
add(ex("A 6A e a 6B da Marina", tab(["Linha", "Valor", "De onde vem"], [
    ["CAPEX da fase", brl(c.CAPEX), "6A: subtotal 687.940 + reserva de 15% 103.191"],
    ["O que sobra no ano, conservador", brl(c.SOBRA, 2), "6B (margem de 21,3%)"],
    ["Menor saldo do primeiro ano", brl(c.MENOR, 2), "6B, em março"],
    ["Capital de giro", brl(c.GIRO, 2), "6B"],
    ["!Investimento refeito", brl(c.INVEST, 2), "6B: CAPEX + giro"],
    ["Tempo de volta em escada", dec(c.VOLTA, 1) + " anos", "6B"],
    ["!Veredito", c.VEREDITO, "6B; o cenário ajustado, a provar, dá " + dec(c.AJ_VOLTA, 1) + " anos e aparece como «Testar»"]], v=(1,), larg=("34%", "22%", "44%"))
    + '<p class="conf">Conferência: 687.940 + 103.191 = 791.131; 791.131 + 53.524,02 = 844.655,02. Bate.</p>',
    k="Exemplo ilustrativo · números da 6A e da 6B"))
add(cita(c.CRITERIO6B, "O critério da Marina na 6B (exemplo ilustrativo)"))
add("<h3>O nexo</h3><p>No Pilar 7, a Marina decide «avançar» e diz que procura dinheiro, não sócio. O Pilar 7 foi escrito antes da conta aberta. A 6B mostrou que o critério dela dispara: com a lista de custos dela, o investimento leva cerca de 15 anos para voltar. Na 7A ela <b>não decide pela parceria</b>. Ela olha as três modalidades para saber o que levar à análise, e descobre que a conta continua sendo a primeira página que qualquer parceiro lê.</p>")
add("<h3>Por que a parceria não transforma Redesenhar em Avançar</h3><p>Uma parceria muda <b>quem põe</b> cada linha do investimento e <b>quem leva</b> uma parte do que sobra. Ela não muda quanto o projeto custa nem quanto ele deixa no ano. Se o projeto inteiro leva 15 anos para devolver o que custou, os dois lados juntos levam esse tempo. O capítulo 12 faz a conta.</p>")
add(cita("Quando a conta não fecha, a conta está certa.", "Jornada do COMO, Etapa 02, citada na 6B"))
add(pare("A conta da Marina deu Redesenhar na 6B. Se a Zion entrar com as cabanas, a conta do projeto passa a fechar?", ["Sim, porque a maior linha sai do bolso dela", "Não sozinha: muda quem põe e quem leva, não o que o projeto custa e deixa", "Depende do contrato"],
         "B. O dinheiro muda de quem é o risco. Não muda a conta. O capítulo 12 mostra a conferência."))
add(faca("De onde eu parto", [("O veredito da minha 6B (ou da página 6), o investimento refeito e a data:", False), ("A decisão da minha página 7 e a resposta «sócio»:", False)]))
add(levar(["A 7A começa na página 7 e na 6B, não do zero.", "O dinheiro muda de quem é o risco. Não muda a conta.", "A parceria muda quem põe e quem leva, não quanto o projeto custa e deixa.", "A conta é a primeira página que qualquer parceiro lê."]))
fim()

# ---------------------------------------------------------------- 02
cap("02", "O caminho", "Como a Zion olha um terreno: <i>seis etapas</i>",
    "Do cadastro na plataforma às etapas do desenvolvimento. Cada etapa tem um dono, e nenhuma é promessa da seguinte.",
    ["Quem não conhece o caminho pula etapas: fala de valor antes do alinhamento, ou assina antes do advogado.",
     "Com as seis etapas na ordem da Zion e o que a análise olha primeiro no seu Dossiê.",
     "Para você saber em qual etapa está, e qual é a próxima."],
    ["As seis etapas", "O que a análise olha primeiro", "Em qual etapa você está", "O que estar no banco de áreas não garante"],
    "A Zion olha um terreno sempre na mesma ordem. Primeiro ele precisa chegar: pelo cadastro na plataforma. Depois vem a análise, o alinhamento, o instrumento jurídico, a forma como a área continua do dono e, só então, as etapas do desenvolvimento.")
add(etapas_html())
add(tab(["Etapa", "Quem faz", "O que você leva"], [
    ["1 · Seleção pela plataforma", "você", "o cadastro do terreno no banco de áreas da Zion, com o Dossiê"],
    ["2 · Potencial e infraestrutura", "a Zion", "a pasta para a análise (capítulo 11)"],
    ["3 · Alinhamento de perspectiva", "você e a Zion, se houver aderência", "o que você quer resolver e a sua condição sobre a área (capítulo 03)"],
    ["4 · O instrumento jurídico", "advogado e contador", "as perguntas da página 7A (capítulos 08 e 09)"],
    ["5 · A área é sua", "advogado", "a pergunta: como a área entra, e como isso fica escrito"],
    ["6 · As etapas do desenvolvimento", "todos, com o que foi escrito", "projeto, licença, obra, pré-abertura e abertura"]], larg=("32%", "26%", "42%"),
    leg="As seis etapas, na ordem da estratégia da Zion. Etapas 3 a 6: depois da análise, se houver aderência."))
add("<h3>O que a análise olha primeiro</h3><p>O Kit do Investidor diz como a Zion lê um Dossiê. Primeiro, o índice de aproveitamento do terreno e o custo por m² contra o preço do mercado. Depois, a ocupação de equilíbrio contra a ocupação da região. Por fim, o tempo de volta no cenário conservador. As três leituras vêm das páginas que você já fez: o Pilar 1 e o Pilar 5, a 6A e a 6B. Por isso a 7A não substitui nenhuma delas: ela vai junto.</p>")
add(cita("Um sim sem documento vale um não.", "Pilar 7 · Capital e Dossiê"))
add("<h3>Em qual etapa você está</h3><p>Sem cadastro, você está na etapa 1. Com o cadastro feito, na etapa 2: a análise do potencial e da infraestrutura é da Zion. As etapas 3 a 6 acontecem depois da análise, se a Zion avaliar que há aderência. A página 7A prepara as etapas 1 a 5: o que você leva, o que você quer resolver e o que pergunta.</p>")
add(bx("Atenção", "Estar no banco de áreas não garante nada",
       "<p>Estar no banco de áreas não garante investimento, venda ou sociedade. É uma lista de terrenos com o Dossiê feito, que a Zion avalia caso a caso. No cadastro, você decide se autoriza apresentar o seu terreno caso a caso. " + ZION_AVALIA + " " + NAO_OFERTA + "</p>", "crit"))
add(pare("Um terreno com o Dossiê feito entrou no banco de áreas da Zion. O que isso garante?", ["Um investidor", "Uma sociedade com a Zion", "Nenhuma das duas: a Zion avalia cada caso"],
         "C. O cadastro é a etapa 1. A análise é da Zion, e o resto depende dela e do alinhamento."))
add(aplic("veja se as páginas 1, 5, 6A e 6B estão na pasta Meu Dossiê, com data. Sem elas, a etapa 2 não tem o que ler.",
          "junte ao Dossiê o extrato de doze meses e a lista do que já existe: energia, água, acesso, internet e construções. É a primeira coisa que a análise olha numa ampliação."))
add(levar(["Seis etapas: plataforma, potencial e infraestrutura, alinhamento, instrumento jurídico, a área é sua, desenvolvimento.", "A análise lê o aproveitamento, o equilíbrio e o tempo de volta.", "Cadastro não garante investimento, venda ou sociedade.", "A Zion avalia cada caso."]))
fim()

# ---------------------------------------------------------------- 03
cap("03", "Etapa 3", "O alinhamento começa <i>pelo que você quer resolver</i>",
    "Antes de qualquer valor, uma frase: o que você quer que esse terreno resolva na sua vida. Ela orienta a modalidade, o prazo e o contrato.",
    ["Duas pessoas que querem coisas diferentes do mesmo terreno brigam no primeiro mês fraco.",
     "Com as cinco respostas mais comuns, quanto você quer operar, o prazo que você aceita e a sua condição sobre a área.",
     "Para você chegar ao alinhamento sabendo o que pedir e o que não abre mão."],
    ["O que você quer resolver", "Quanto você quer operar", "Por quanto tempo", "A sua condição sobre a área", "As seis perguntas antes de dividir"],
    "O alinhamento de perspectiva é a etapa em que você e a Zion conferem se querem a mesma coisa. Ele não começa pelo preço do terreno. Começa por uma pergunta mais difícil.")
add(cita("Não é quanto você quer pelo terreno. É o que você quer resolver com esse terreno.", "Volume 04 · Estratégia, cap. 10, citado no e-book D06"))
add("<h3>O que você quer resolver</h3><p>As fontes listam as respostas mais comuns. Você pode marcar mais de uma, mas precisa escrever qual pesa mais:</p>")
add(tab(["Resposta", "O que ela muda na conversa"], [
    ["Renda mensal", "o resultado precisa chegar todo mês, e o mês fraco do primeiro ano entra na conversa"],
    ["Um valor de uma vez", "talvez não seja parceria: pode ser venda, e a conversa é outra"],
    ["Deixar para os filhos", "prazo longo, saída e o que acontece em caso de morte ou incapacidade"],
    ["Ver a terra produzindo", "o projeto sair do papel pesa mais do que a parte de cada um"],
    ["Continuar morando ao lado", "regras de uso, convivência com o hóspede e o que fica fora do projeto"]], larg=("30%", "70%"),
    leg="Lista: Volume 04 · Estratégia, cap. 10, citado no e-book D06. A coluna da direita é elaboração própria."))
add("<h3>Quanto você quer operar, e por quanto tempo</h3><p>Escreva se você quer operar no dia a dia, acompanhar sem operar ou não se envolver na operação: liga à pergunta «quem opera» (capítulo 07). E por quanto tempo aceita a área comprometida com o projeto. A ficha não sugere prazo: é conversa com o advogado.</p>")
add("<h3>A sua condição sobre a área</h3><p>Se «a área continua minha» é condição para você, escreva isso antes de qualquer conversa. Ela decide perguntas do capítulo 09: como a área entra no projeto, e o que acontece com o que for construído nela.</p>")
add("<h3>As seis perguntas antes de dividir</h3><p>O Pilar 7 deixou seis perguntas para fazer antes de qualquer sociedade. Elas valem para as modalidades 1 e 2, e para a 3 se o investidor entrar como sócio:</p>")
add(tab(["#", "Pergunta (Pilar 7)"], [["1", "Eu preciso de capital, ou de um parceiro?"], ["2", "Dá para contratar alguém, ou uma empresa, para resolver isso?"], ["3", "Essa pessoa traz o que eu não tenho?"],
                                       ["4", "Queremos a mesma coisa, no mesmo prazo?"], ["5", "Quem decide o quê está escrito?"], ["6", "O que essa pessoa traz vale a parte que eu entrego?"]], larg=("8%", "92%")))
add(ex("O que a Marina quer resolver", "<p>Ver a terra produzindo e deixar para os filhos. «A área continua minha» é condição. Quer acompanhar sem operar todo dia. Prazo: não sei. A frase dela puxa duas perguntas ao advogado (o prazo e as cabanas no fim) e uma ao alinhamento (quem opera).</p>"))
add(pare("O dono diz: «quero R$ 1 milhão pelo terreno». O que falta antes de falar de modalidade?", ["Nada, é um número claro", "Saber o que ele quer resolver: um valor de uma vez pode ser venda, e não parceria", "Um laudo de avaliação"],
         "B. O alinhamento começa pelo que a pessoa quer resolver. Valor é a última coisa a negociar, não a primeira (Volume 04 · Estratégia, citado no e-book D06)."))
add(aplic("escreva a frase «O que eu quero resolver com o meu terreno é…» e a sua condição sobre a área, antes de abrir a ficha.",
          "escreva também o que da operação atual fica fora da parceria: a casa, as unidades que já existem, a sua marca. O que não for escrito vira dúvida."))
add(levar(["O alinhamento começa pelo que você quer resolver, não pelo valor.", "Quanto você quer operar liga a «quem opera».", "O prazo é pergunta ao advogado; a ficha não sugere.", "Seis perguntas antes de dividir (Pilar 7)."]))
fim()

# ---------------------------------------------------------------- 04
cap("04", "Modalidade 1", "A Zion <i>como parceira</i>",
    "Você entra com a área e a infraestrutura da unidade. A Zion entra com as cabanas, a marca, o sistema de reservas e a formação da equipe. Quem opera depende do caso.",
    ["É a modalidade em que a maior linha do investimento pode mudar de lado, e por isso a que mais pede coisa escrita.",
     "Com o quadro de quem entra com o quê, as duas possibilidades de quem opera e o que muda para quem já opera.",
     "Para você saber se o seu caso tem o que esta modalidade pede."],
    ["Quem entra com o quê", "Quem opera: depende do caso", "Para quem já opera", "É uma sociedade"],
    "Na primeira modalidade, a Zion entra como parceira num projeto na sua área. Ela parte de quem tem o terreno e consegue pôr a infraestrutura de cada unidade.")
add("<p>As três modalidades, lado a lado. Este capítulo abre a primeira; os capítulos 05 e 06, as outras duas.</p>")
add(mods_html(1))
add('<p class="leg">Fonte: decisões de Bruno (28/11/2026) e o roteiro da modalidade 1. Na modalidade 1, o que não está nas listas (infraestrutura comum, apoio, projetos, enxoval, pré-abertura, reserva e giro) fica «a definir» até a análise.</p>')
add("<h3>Quem opera: depende do caso</h3><p>Há duas possibilidades, e as duas aparecem na sua página: <b>você, ou alguém contratado por você</b>; ou <b>um gerente local contratado e formado pela Zion</b>. Qual vale no seu caso sai da análise e do alinhamento. Como essa pessoa é contratada e paga é pergunta para o alinhamento e para o advogado.</p>")
add(cita("Quem opera é a primeira pergunta de qualquer banco ou investidor.", "Pilar 7 · Capital e Dossiê, aula, «Pré-venda e parceria»"))
add("<h3>Para quem já opera</h3><p>A modalidade 1 também parte de quem já tem uma hospedagem ou um terreno com infraestrutura. No quadro, o que já existe entra como <b>«já existe»</b>, sem custo novo, e a conta passa a ser a da ampliação. O que já existe também entra na conversa.</p>")
add("<h3>É uma sociedade</h3><p>Na modalidade 1, você e a Zion entram numa sociedade, com o modelo definido com advogado e contador. As seis perguntas do Pilar 7 valem inteiras, e o sócio leva quatro coisas: resultado, decisão, informação e saída. «Não confunda precisar de dinheiro com precisar de um sócio» (Pilar 7): se na página 7 você escreveu que não precisa de sócio, releia a resposta antes de escolher esta modalidade. A Zion também vende esse tipo de estrutura: compare com as outras cotações, como na 6A; a loja nunca é argumento para escolher a modalidade nem a estrutura.</p>")
add(pare("Na modalidade 1, quem opera?", ["Sempre um gerente da Zion", "Sempre o dono", "Depende do caso: o dono ou alguém contratado por ele, ou um gerente local contratado e formado pela Zion"],
         "C. As duas possibilidades aparecem na sua página. Qual vale sai da análise."))
add(aplic("confira, linha por linha da sua 6A, se você consegue pôr o deck, a luz, a água, a internet, a fossa e a mobília. Onde a resposta for «em parte», escreva qual parte.",
          "marque o que já existe e o que a ampliação acrescenta. A operação atual fica separada da ampliação, por escrito."))
add(levar(["Você: a área e a infraestrutura da unidade.", "A Zion: as cabanas, a marca, o sistema de reservas e a formação da equipe.", "Quem opera depende do caso: as duas possibilidades.", "É uma sociedade: as seis perguntas do Pilar 7 valem."]))
fim(JURI + " " + ZION_AVALIA + " A modalidade e os papéis desta página são descrição educativa, não proposta.")

# ---------------------------------------------------------------- 05
cap("05", "Modalidade 2", "Investidor, <i>Zion e você</i>",
    "A partir da sua matrícula, a Zion avalia buscar investimento para estruturar o projeto na sua área. Três lados, e o papel de cada um sai da análise.",
    ["É a modalidade que mais depende da conta: nenhum investidor lê só a área.",
     "Com o ponto de partida (a matrícula), o que a conta precisa sustentar antes e o que ninguém pode prometer.",
     "Para você saber o que esta modalidade pede de você antes de qualquer conversa."],
    ["Parte da sua matrícula", "A conta antes do investidor", "O papel de cada um", "Não é oferta de investimento"],
    "Na segunda modalidade, você entra com a área e a Zion avalia buscar investimento para estruturar o projeto nela. São três lados: o investidor, a Zion e você.")
add("<h3>Parte da sua matrícula</h3><p>Tudo começa pela matrícula atualizada do terreno. Sem ela, não há o que estruturar. Por isso, quando a matrícula falta, a modalidade 2 encaixa só com condição, e a primeira ação de 30 dias é pedir a matrícula no cartório de registro de imóveis.</p>")
add("<h3>A conta antes do investidor</h3><p>O Pilar 7 ensinou três perguntas antes de buscar capital, com um documento ao lado de cada sim: «Três sim: falta capital. Um não: falta a decisão anterior.» Se a sua 6B deu Redesenhar ou Pausar, a modalidade 2 encaixa só com condição: nenhum investidor lê só a área, lê a conta.</p>")
add("<h3>O papel de cada um</h3><p>Na modalidade 2, quem põe cada linha do quadro (você, o investidor ou a Zion) sai da análise. No quadro da sua página, todas as linhas, menos a área, ficam «a definir». A área é sua e fica do seu lado. Quem opera depende do caso, como na modalidade 1.</p>")
add(bx("Atenção", "Não é oferta de investimento",
       "<p>Este capítulo descreve a modalidade para você saber o que levar à análise. Não é oferta de investimento nem convite a investir, e não traz retorno, rentabilidade ou prazo. " + ZION_AVALIA + "</p>", "crit"))
add(pare("A 6B deu Redesenhar. A modalidade 2 resolve isso?", ["Sim: o investidor põe o dinheiro que falta", "Não: o investidor lê a conta; com Redesenhar, a conta vem antes", "Só se o investidor aceitar"],
         "B. O dinheiro muda de quem é o risco. Não muda a conta. Leve os redesenhos da 6B junto."))
add(aplic("confira se a matrícula está atualizada e se a 6B está na pasta, com o veredito escrito.",
          "leve o extrato de doze meses da operação atual: ele é o primeiro documento que um investidor pede numa ampliação."))
add(levar(["A modalidade 2 parte da sua matrícula.", "A conta precisa sustentar o pedido antes de qualquer investidor.", "O papel de cada um sai da análise.", "Não é oferta de investimento."]))
fim(JURI + " Qualquer conversa com investidor tem regras próprias; quem confirma o que vale no seu caso é o advogado. " + ZION_AVALIA)

# ---------------------------------------------------------------- 06
cap("06", "Modalidade 3", "Você e um investidor, <i>com o método</i>",
    "Você faz com um investidor seu, seguindo as instruções da Zion, que são o próprio curso e a plataforma. A Zion não é sócia.",
    ["É a modalidade em que você conduz tudo, e por isso a que mais depende do seu limite de perda.",
     "Com o que a Zion entrega aqui (o curso e a plataforma), a loja como fornecedor e o que o Pilar 7 já deixou escrito sobre sócio.",
     "Para você saber o que esta modalidade pede, e o que ela não é."],
    ["O que a Zion entrega", "A loja, como fornecedor", "O seu limite de perda", "Escolha o sócio pela década"],
    "Na terceira modalidade, você faz o projeto com um investidor seu. A Zion não entra na sociedade: entram as instruções dela, que são este curso e a plataforma.")
add("<h3>O que a Zion entrega aqui</h3><p>As instruções da Zion são o próprio curso: as páginas do Dossiê, as fichas, as aulas e a plataforma. Seguir o método não torna a Zion responsável pelo resultado do projeto, nem parte dele. Quem conduz a obra e a operação é você, ou quem você contratar.</p>")
add("<h3>A loja, como fornecedor</h3><p>Você pode comprar as estruturas da loja da Zion, como de qualquer fornecedor. É compra, não sociedade. A Zion também vende esse tipo de estrutura: compare com as outras cotações, com três cotações nos itens grandes, como na 6A.</p>")
add("<h3>O seu limite de perda</h3><p>Fazer com um investidor seu começa pelo seu limite de perda e pelo mapa das fontes do Pilar 7. Se o limite está em branco na página 7, a modalidade 3 encaixa só com condição: escreva quanto você aceita perder antes de pedir dinheiro a alguém.</p>")
add(cita("Escolha o sócio pela década, não pelo cheque.", "Pilar 7 · Capital e Dossiê"))
add("<p>Se o seu investidor entrar como sócio, as seis perguntas do Pilar 7, a sociedade do capítulo 08 e a área do capítulo 09 valem do mesmo jeito. A diferença é que a Zion não está do outro lado da mesa.</p>")
add(pare("Em qual modalidade a Zion não é sócia?", ["1", "2", "3"], "C. Na modalidade 3, a Zion entra com as instruções (o curso e a plataforma); a loja, se você usar, é compra."))
add(aplic("escreva o seu limite de perda e as fontes do Pilar 7 que você já tem. Sem o limite, esta modalidade não tem por onde começar.",
          "escreva quem conduz a obra enquanto você opera: com ajuda contratada, essa pessoa entra no seu quadro."))
add(levar(["Você e um investidor seu, com o método da Zion.", "A Zion não é sócia; a loja é compra, com três cotações.", "Começa pelo limite de perda (Pilar 7).", "Escolha o sócio pela década, não pelo cheque."]))
fim(JURI + " Seguir o curso e a plataforma não cria sociedade nem responsabilidade da Zion pelo resultado do projeto; o texto de cada contrato é do seu advogado.")

# ---------------------------------------------------------------- 07
S1, S2, S3 = c.sugestao(1), c.sugestao(2), c.sugestao(3)
cap("07", "O quadro", "Quem entra com o quê, <i>e quem opera</i>",
    "Dezoito linhas, uma para cada coisa que o projeto precisa. Para cada uma, um lado, ou «a definir». Somar por lado mostra o tamanho. Não é a divisão.",
    ["Sociedade desfeita raramente se desfaz por dinheiro. Desfaz-se porque o que cada um entregou nunca foi escrito.",
     "Com os 18 itens ligados às partes da 6A, os lados possíveis em cada modalidade e as quatro formas de contribuição.",
     "Para você montar o seu quadro sobre a sua 6A, sem confundir soma com divisão."],
    ["Os 18 itens", "Os lados em cada modalidade", "Somar não é dividir", "As quatro contribuições", "Quem opera e como é pago"],
    "O quadro «quem entra com o quê» é a página que mais evita briga. Cada linha tem um lado: você, a Zion, o investidor, ou «a definir». A área fica sempre do seu lado; o que muda é como ela entra.")
add(cita("Sociedade desfeita raramente se desfaz por dinheiro. Desfaz-se porque o que cada um entregou nunca foi escrito.", "Volume 04 · Estratégia, cap. 11, citado no e-book D06"))
nm = {"voce": "você", "zion": "Zion", "a_definir": "a definir"}
add(tab(["#", "Item", "Parte da 6A", "Mod. 1", "Mod. 2", "Mod. 3"],
        [[str(n), it, pa, lado(S1[n]), lado(S2[n]), lado(S3[n])] for n, it, pa, _, _, _ in c.QUADRO], larg=("5%", "33%", "14%", "16%", "16%", "16%"),
        leg="Sugestão da modalidade, só para começar: a pessoa confirma linha por linha. Na modalidade 1, o item 16 segue quem opera; na 2, quem põe cada linha (você, o investidor ou a Zion) sai da análise; na 3, «a definir» é entre você e o investidor. Elaboração própria a partir das decisões de Bruno."))
add("<p>Três regras do quadro: a área (item 1) fica sempre do seu lado, nas três modalidades; na modalidade 1, não existe o lado «investidor»; na modalidade 3, não existe o lado «Zion» (a loja, se você usar, aparece como fornecedor, não como lado).</p>")
add("<h3>Somar não é dividir</h3><p>Some o valor das linhas de cada lado: você vê o tamanho do que cada lado põe. Não é a divisão. A divisão pesa também o risco, a responsabilidade e a dedicação, e se define depois da análise. Por isso o quadro mostra as somas só em reais, sem percentual. " + DIV + "</p>")
add(cita("A proporção aritmética é o ponto de partida da negociação, não o fim dela.", "Volume 04 · Estratégia, citado no e-book D06"))
add("<h3>As quatro contribuições</h3>")
add(tab(["Contribuição", "Como se mede, nas fontes"], [
    ["Capital", "o valor, com a data em que entra"], ["Terra", "pelo laudo de avaliação da terra nua: o terreno sem o que o projeto vai criar nele"],
    ["Trabalho e gestão", "pela remuneração de mercado da função"], ["Marca, sistema e conhecimento", "com critério escrito"]], larg=("30%", "70%"),
    leg="Fonte: e-book D06, a partir do Volume 04 · Estratégia, cap. 11. Como valorar cada uma no seu caso: advogado e contador."))
add("<p>Um cuidado das fontes: quem recebe a mercado pelo trabalho não conta o mesmo trabalho de novo como contribuição. Pagar a mercado e também contar é cobrar duas vezes.</p>")
add(cita("Quem não tem dinheiro também tem o que pôr na mesa.", "Pilar 7 · Capital e Dossiê, sobre terra, trabalho e conhecimento"))
add("<h3>Quem opera e como é pago</h3><p>O item 16, a operação do dia a dia, não tem valor no CAPEX, mas é a linha que mais pesa no ano. Nas modalidades 1 e 2, quem opera depende do caso: pode ser você, ou alguém contratado por você; pode ser um gerente local contratado e formado pela Zion. Na 3, é você ou quem você contratar. Se a resposta ainda é «depende» ou «não sei», ela vai para o alinhamento.</p>")
add(pare("No quadro da modalidade 1, a soma do lado da Zion é maior do que a do seu lado. Isso quer dizer que a Zion fica com a maior parte do resultado?", ["Sim, a divisão segue a soma", "Não: somar mostra o tamanho; a divisão pesa também risco, responsabilidade e dedicação, e se define na análise", "Depende da modalidade"],
         "B. Não existe percentual universal (Pilar 7). A soma é o ponto de partida da conversa, não o fim."))
add(aplic("abra a sua 6A e escreva, ao lado de cada uma das 18 linhas, a parte da 6A e o valor. Depois o lado, ou «a definir».",
          "marque «já existe» nas linhas que a operação atual já tem. Elas não somam como custo novo, mas entram na conversa."))
add(levar(["18 itens, cada um com um lado ou «a definir».", "A área sempre do seu lado; muda como ela entra.", "Somar mostra o tamanho. Não é a divisão.", "Capital com data, terra pela terra nua, trabalho a mercado, marca com critério escrito.", "Quem opera é a primeira pergunta."]))
fim(DIV + " " + JURI)

# ---------------------------------------------------------------- 08
cap("08", "A sociedade", "A sociedade, <i>em linguagem simples</i>",
    "O que é, quem entra com o quê, quem decide, como se sai e o que acontece se o projeto não sair do papel. E as duas siglas que o advogado vai usar: SCP e SPE.",
    ["Quem não entende a sociedade assina o que não leu. Quem entende chega ao advogado com as perguntas certas.",
     "Com a sociedade em quatro partes, a SCP e a SPE em uma frase cada, e a caixa «Leve ao advogado».",
     "Para você conversar com o advogado e o contador sem se perder nas siglas."],
    ["O que é uma sociedade", "A SCP", "A SPE", "Quem decide", "Como se sai", "O projeto que não sai do papel", "Leve ao advogado"],
    "Uma sociedade é um acordo em que duas ou mais partes juntam o que têm para um negócio e repartem o resultado, as decisões, a informação e as regras de saída. É exatamente o que o Pilar 7 chamou de «o que o sócio leva».")
add(cita("O sócio leva resultado, decisão, informação e saída.", "Pilar 7 · Capital e Dossiê"))
add(tab(["Parte", "A pergunta", "Onde está na 7A"], [
    ["Quem entra com o quê", "O que cada um põe, e quanto vale cada coisa?", "O quadro (capítulo 07)"],
    ["Quem decide", "O que cada um decide sozinho, com duas assinaturas, ou só com todos?", "Perguntas ao advogado"],
    ["Como se sai", "Prazo, avaliação, pagamento, preferência, morte ou incapacidade", "Perguntas ao advogado"],
    ["O projeto que não sai do papel", "Quem fica com o capital não gasto e com os projetos já pagos?", "Perguntas ao advogado"]], larg=("26%", "46%", "28%")))
add("<h3>A sociedade em conta de participação, a SCP</h3><p>A sociedade em conta de participação, a SCP, organiza a entrada de sócio participante (definição introdutória, não parecer jurídico). Em palavras simples: um sócio aparece e opera, o chamado ostensivo; os outros entram e participam do resultado. As fontes da Zion param nessa definição. Registro, imposto, responsabilidade e o que acontece com os bens: advogado e contador.</p>")
add("<h3>A sociedade de propósito específico, a SPE</h3><p>A sociedade de propósito específico, a SPE, é uma empresa criada para um só empreendimento. Ela separa o projeto do seu patrimônio e é o veículo que o capital de fora costuma entender. Quando ela se aplica a cada modalidade, quem diz é o advogado, com o contador. «A estrutura jurídica não é o freio do negócio. É o chassi.» (Volume 05 · edição do projeto, citado no F06)</p>")
add(cita("SPE separa o projeto do seu patrimônio. SCP organiza a entrada de sócio participante.", "Panorama, citado no e-book D06 e no F06"))
add("<h3>Quem decide: participação não é poder</h3><p>Ter uma parte do resultado não define, sozinho, quem decide. As decisões se escrevem por alçada (sozinho, duas assinaturas, todos), e o impasse precisa de regra: prazo para responder, o que vale sem resposta e como se resolve um empate.</p>")
add("<h3>Como se sai, e o projeto que não sai do papel</h3><p>A saída se escreve antes de entrar: em que prazo, como se avalia a parte de quem sai, como e quando se paga, quem tem preferência para comprar, e o que acontece em caso de morte ou incapacidade de um sócio. E uma cláusula que quase ninguém escreve: se o projeto não sair do papel, quem fica com o capital que não foi gasto e com os projetos e licenças já pagos. E a regra geral: «Escolha a mais simples que resolva o seu risco real, e confirme com advogado e contador.» (Volume 04 · Estratégia, cap. 09, citado no e-book D06)</p>")
add(adv(["SCP ou SPE: qual é a mais simples que resolve o meu risco real, e por quê?", "Quem decide o quê, e o que eu posso vetar?", "Como eu saio, e como os outros saem?",
         "O que acontece se o projeto não sair do papel?", "O que muda se eu morrer ou ficar incapaz?", "Que documentos eu preciso ter antes de assinar qualquer coisa?"]))
add(pare("A Marina terá a maior parte do resultado numa sociedade. Ela decide sozinha?", ["Sim, quem tem mais decide", "Não necessariamente: participação não é poder; as alçadas se escrevem", "Só se for SPE"],
         "B. Quem decide o quê se escreve por alçada, com o advogado."))
add(aplic("escreva o que você quer decidir sozinho e o que aceita decidir junto.", "escreva o que da operação atual continua decidido só por você."))
add(levar(["Sociedade: quem entra com o quê, quem decide, como se sai, e o projeto que não sai do papel.", "SCP: um sócio aparece e opera; os outros participam. SPE: uma empresa para um só empreendimento.", "Participação não é poder; a mais simples que resolva o seu risco real."]))
fim()

# ---------------------------------------------------------------- 09
cap("09", "A área", "A área continua sua: <i>como isso fica escrito</i>",
    "As fontes mostram dois jeitos de a área entrar num projeto. Qual instrumento vale para o seu caso, só o advogado afirma. Aqui você leva as perguntas.",
    ["É a pergunta que mais pesa para quem tem terra, e a que mais se responde de ouvido.",
     "Com os dois jeitos descritos nas fontes, o que perguntar em cada modalidade, o prazo, as cabanas no fim e a garantia.",
     "Para você chegar ao advogado com a pergunta certa, sem afirmar o que só ele pode afirmar."],
    ["Dois jeitos de a área entrar", "O que perguntar em cada modalidade", "O prazo e as cabanas no fim", "A garantia", "Leve ao advogado"],
    "Nas três modalidades, a área é do dono. O que muda é como ela entra no projeto, e isso fica escrito num contrato. As fontes da Zion descrevem dois jeitos.")
add(tab(["Jeito", "O que as fontes dizem", "A pergunta ao advogado"], [
    ["Por contrato de uso", "a área segue na sua matrícula; o projeto usa a área por um prazo, num contrato", "Qual instrumento faz isso no meu caso, por quanto tempo, e se precisa ser registrado na matrícula?"],
    ["No capital da sociedade", "integralizar é transferir um bem ao capital de uma empresa: a área passa a ser da sociedade", "É isso que eu quero? Existe outro jeito nesta modalidade?"]], larg=("22%", "40%", "38%"),
    leg="Fontes: e-book D06 (integralizar) e Volume 04 · Estratégia, cap. 10, citado no D06 («sociedade com a dona ou contrato longo, decidido com advogado»)."))
add("<p>Se «a área continua minha» é condição para você e você marca que ela entra no capital da sociedade, as duas respostas se contradizem: a ficha aponta com um alerta, e a pergunta vai ao advogado antes de qualquer conversa de valor.</p>")
add("<h3>O que perguntar em cada modalidade</h3>")
add(tab(["Modalidade", "A pergunta sobre a área"], [
    ["1 · A Zion como parceira", "Qual instrumento mantém a área na minha matrícula quando as cabanas da Zion ficam nela?"],
    ["2 · Investidor, Zion e você", "Se houver uma empresa do projeto com o investidor, a área entra por contrato de uso ou no capital?"],
    ["3 · Você e um investidor", "Se o meu investidor entrar como sócio, a mesma pergunta"]], larg=("32%", "68%"),
    leg="Ninguém afirma aqui qual instrumento vale para o seu caso. O nome do instrumento de uso (e há mais de um) é resposta do advogado."))
add("<h3>O prazo e as cabanas no fim</h3><p>Duas perguntas andam juntas: por quanto tempo a área fica comprometida, e de quem são as cabanas construídas nela, no fim do contrato, na saída de uma das partes e se o projeto não sair do papel. A 7A não sugere prazo: o que você aceita é seu (capítulo 03); o que o contrato admite, o advogado diz. «Liste as cláusulas críticas antes de falar de valor» (Volume 04 · Estratégia, cap. 10, citado no e-book D06).</p>")
add("<h3>A garantia</h3><p>O Pilar 7 avisou: duas fontes diferentes podem pedir o mesmo terreno. Se você pensa em dar a área em garantia a um banco, e também usá-la na parceria, pergunte ao advogado antes de assinar a segunda.</p>")
add(adv(["Qual instrumento mantém a área na minha matrícula nesta modalidade?", "O contrato precisa ser registrado na matrícula?", "Qual prazo faz sentido, e o que acontece quando ele termina?",
         "De quem são as cabanas construídas na minha área, e o que acontece com elas no fim?", "Posso dar a área em garantia enquanto ela está no projeto?", "Como entra o uso da marca de outra empresa no meu terreno?"]))
add(pare("A área entrou no capital da sociedade. Ela continua só sua?", ["Sim, a matrícula é minha", "Não: passou à sociedade; para continuar sua, ela entra por contrato de uso, e quem confirma é o advogado", "Depende do prazo"],
         "B. Integralizar é transferir. Mesmo assim, confirme com o advogado no seu caso."))
add(aplic("escreva como você quer que a área entre: por contrato de uso, no capital da sociedade, ou «não sei». «Não sei» vira a primeira pergunta ao advogado.",
          "escreva também o que acontece com o que já existe na área (casas, unidades, poço): entra no projeto, fica fora, ou é pergunta."))
add(levar(["A área é do dono, nas três modalidades.", "Dois jeitos nas fontes: contrato de uso (segue na sua matrícula) ou capital da sociedade (passa à sociedade).", "Qual instrumento vale no seu caso, o advogado afirma.", "Prazo, cabanas no fim e garantia: perguntas escritas."]))
fim(JURI + " Este capítulo não afirma qual instrumento vale para nenhum caso: arrendamento, comodato, cessão, direito de superfície ou outro são nomes que só o advogado pode aplicar ao seu.")

# ---------------------------------------------------------------- 10
cap("10", "O resultado", "A divisão: <i>o que entra na conversa</i>",
    "Sem números. O que pesa, sobre qual degrau da conta se divide, quem cobre o mês que aperta e quem paga quem opera.",
    ["Dividir sem saber sobre qual número se divide é concordar com coisas diferentes achando que é a mesma.",
     "Com o que pesa (Pilar 7), os degraus da 6B, a reserva, o primeiro ano e as cláusulas que vêm antes do valor.",
     "Para você chegar à conversa sabendo o que perguntar, sem número de divisão."],
    ["O que pesa", "Sobre qual degrau se divide", "A reserva e o primeiro ano", "Quem paga quem opera", "O valor vem por último"],
    "Este capítulo não tem número de divisão, e não vai ter. A divisão do resultado sai da análise de cada caso e da conta da 6A e da 6B. O que dá para aprender agora é o que entra na conversa.")
add(bx("Rótulo fixo", "", f"<p>{DIV}</p>", "crit"))
add(cita("Não existe percentual universal. Pesa o que cada um põe, o risco que cada um corre, a responsabilidade e a dedicação, e o valor que cada contribuição gera de verdade.", "Pilar 7 · Capital e Dossiê"))
add("<h3>Sobre qual degrau da 6B se divide</h3><p>A 6B abriu a conta em seis degraus. Dividir a receita bruta, o resultado antes da reserva ou o que sobra muda tudo, mesmo com a mesma proporção: na receita bruta, quem recebe não paga nenhum custo; no que sobra, todos pagam antes. É a primeira pergunta da conversa: sobre qual número a divisão é feita?</p>")
add(tab(["Degrau da 6B", "O que já saiu antes dele", "A pergunta"], [
    ["1 · Receita bruta", "nada", "Quem paga os impostos, as comissões e os custos?"],
    ["4 · Resultado antes da reserva", "deduções, custos de cada noite e fixos", "Quem paga a reserva de reposição?"],
    ["6 · O que sobra", "tudo, inclusive a reserva", "É o número que decide: o tempo de volta se mede sobre ele"]], larg=("28%", "36%", "36%"),
    leg="Elaboração própria a partir dos seis degraus da 6B."))
add("<h3>A reserva e o primeiro ano</h3><p>Duas linhas que quase nunca têm dono escrito: quem paga a reserva de reposição (o colchão, o enxoval e o deck vão ser trocados) e quem cobre o mês que aperta do primeiro ano, enquanto a operação ainda não paga o custo. Na Marina, o menor saldo do primeiro ano chega a " + brl(c.MENOR, 2) + ", em março (6B).</p>")
add("<h3>Quem paga quem opera, e por quanto tempo</h3><p>Se quem opera recebe a mercado, esse salário é custo e sai antes do resultado (degrau 4). Se recebe uma parte do resultado, é outra conversa. E por quanto tempo vale a divisão, e o que acontece com ela na saída e no projeto que não sai do papel (capítulo 08).</p>")
add(cita("Valor é a última coisa a negociar, não a primeira.", "Volume 04 · Estratégia, citado no e-book D06"))
add(adv(["Sobre qual número da conta a divisão é feita, e isso está escrito?", "Quem paga a reserva de reposição e quem cobre o primeiro ano?", "Quem paga quem opera, e como isso entra na divisão?", "Por quanto tempo vale a divisão, e o que muda na saída?"],
        intro="Leve estas perguntas ao advogado e à conversa com a Zion, antes de qualquer número."))
add(pare("A Marina e um sócio combinam «metade para cada um». O que ainda não foi combinado?", ["Nada, metade é metade", "Sobre qual degrau da conta se divide, quem paga a reserva, quem cobre o primeiro ano e quem paga quem opera", "Só o prazo"],
         "B. A mesma «metade» sobre a receita bruta e sobre o que sobra são acordos muito diferentes. E não existe percentual universal."))
add(aplic("escreva, ao lado das perguntas acima, o que você já sabe e o que não sabe. Não escreva número de divisão: ele sai da análise.",
          "escreva o resultado da operação atual separado do da ampliação. A divisão, se houver, é da ampliação, e isso também se escreve."))
add(levar(["Sem número de divisão: caso a caso, depois da análise e da conta.", "Pesa o que cada um põe, o risco, a responsabilidade e a dedicação.", "Sobre qual degrau se divide muda tudo.", "Reserva, primeiro ano e quem opera precisam de dono escrito.", "O valor vem por último."]))
fim(DIV + " " + JURI)

# ---------------------------------------------------------------- 11
cap("11", "A pasta", "O que levar <i>para a análise</i>",
    "Doze documentos, quem emite cada um, e o que só se pede depois. E o cadastro no banco de áreas da Zion.",
    ["A análise parte da matrícula. Sem documento, o terreno não tem o que mostrar.",
     "Com a lista da ficha, quem emite cada documento e o que fica para depois da conversa.",
     "Para você montar a pasta antes do cadastro, com dono e prazo para o que falta."],
    ["Os doze documentos", "O que só se pede depois", "O cadastro", "Dados pessoais"],
    "A análise do potencial e da infraestrutura é da Zion, mas a pasta é sua. A lista vem do Pilar 1 (documentos), do Kit do Investidor (a pasta do Dossiê) e do Pilar 7 (a pasta da decisão).")
add(tab(["#", "Documento", "Quem emite ou faz"], [
    ["1", "Matrícula atualizada", "cartório de registro de imóveis"], ["2", "CAR com o mapa", "cadastro ambiental rural (terreno rural)"],
    ["3", "Zona confirmada: permite hospedagem", "prefeitura"], ["4", "Consulta prévia protocolada", "prefeitura"],
    ["5", "Certidões do imóvel e do proprietário", "cartórios"], ["6", "ITR e CCIR (rural) ou IPTU (urbano)", "você, com os órgãos de cada um"],
    ["7", "Fotos do terreno", "você"], ["8", "O que já existe de infraestrutura, por escrito", "você"],
    ["9", "Levantamento topográfico, se houver", "topógrafo"], ["10", "O Dossiê das páginas 0 a 7 em PDF", "você, nas fichas do curso"],
    ["11", "A 6A e a 6B em PDF", "você, nas fichas do curso"], ["12", "Laudo de avaliação do terreno", "avaliador, e só depois da conversa"]], larg=("6%", "50%", "44%"),
    leg="Fontes: Pilar 1 (documentos), Kit do Investidor (a pasta) e Pilar 7, cap. 07. Para cada um: tenho (com data), falta (com quem e prazo) ou não se aplica."))
add("<h3>O que só se pede depois</h3><p>O laudo de avaliação do terreno só faz sentido se a área for entrar no capital da sociedade, e depois da conversa: é ele que diz o valor da terra nua (capítulo 07). Pedir antes é gastar com uma pergunta que talvez nem exista no seu caso.</p>")
add(bx("Atenção", "A matrícula e o CAR vêm primeiro",
       "<p>A análise parte da matrícula. Se a matrícula atualizada ou o CAR faltam, peça os dois antes do cadastro: é a primeira ação de 30 dias da ficha. Mesma regra da página 1.</p>", "crit"))
add("<h3>O cadastro no banco de áreas da Zion</h3><p>O cadastro do terreno é o último passo do Pilar 7 e a etapa 1 da Zion. Nele, você anexa o Dossiê no campo «Dossiê do curso» e responde à seção do Pilar 7. Você decide no cadastro se autoriza apresentar o seu terreno caso a caso. A ficha da 7A só mostra o link do cadastro: ela não envia nada. " + ZION_AVALIA + " Não é promessa de investimento, crédito, compra ou sociedade.</p>")
add("<h3>Dados pessoais só para quem precisa</h3><p>Documentos com dados pessoais (certidões, documentos do proprietário) vão só para quem precisa deles, e na hora certa. O Kit do Investidor manda o mesmo: a pasta completa só para quem assinou confidencialidade.</p>")
add(pare("Quando pedir o laudo de avaliação do terreno?", ["Antes do cadastro", "Só se a área for entrar no capital da sociedade, e depois da conversa", "Nunca"],
         "B. É ele que diz o valor da terra nua, e só faz sentido se a área entrar no capital."))
add(aplic("marque os doze documentos: tenho (com data), falta (com quem e prazo) ou não se aplica. Comece pela matrícula e pelo CAR.",
          "acrescente o extrato de doze meses e a lista do que já existe, por escrito. Numa ampliação, é o que a análise lê primeiro."))
add(levar(["Doze documentos, cada um com status, data ou dono e prazo.", "Matrícula e CAR primeiro.", "Laudo só se a área entrar no capital, e depois da conversa.", "O cadastro é um link; a ficha não envia nada.", "Dados pessoais só para quem precisa."]))
fim(JURI + " A lista é de verificação: a exigência de cada documento no seu caso se confirma com o cartório, a prefeitura e o advogado.")

# ---------------------------------------------------------------- 12
cap("12", "Exemplo resolvido", "A parceria da Marina, <i>inteira</i>",
    "O encaixe das três modalidades, o quadro com as somas, a resposta à previsão, a área, os documentos, as perguntas e o próximo passo. Com as conferências.",
    ["Ver a página inteira montada ensina mais do que qualquer regra solta.",
     "Juntando o que os capítulos 02 a 11 abriram, sobre a 6A e a 6B da Marina.",
     "Para você ter um modelo para a sua página 7A."],
    ["O encaixe das três modalidades", "O quadro da modalidade 1", "O que cada modalidade muda", "A conta passa a fechar?", "Documentos, perguntas, alertas e ação"],
    "A Marina tem as páginas 1, 5, 6A, 6B e 7 na mão. Hoje, no exemplo, é 28 de novembro de 2026. Ela responde às perguntas de encaixe: infraestrutura em parte, capital não sei, dividir depende, conduzir com ajuda contratada.")
add(ex("O encaixe das três modalidades", tab(["Modalidade", "Status", "Motivos"],
    [[t, c.ENC[i][0], "; ".join(c.ENC[i][1])] for i, t in ((1, "1 · A Zion como parceira"), (2, "2 · Investidor, Zion e você"), (3, "3 · Você e um investidor, com o método"))],
    larg=("28%", "22%", "50%"))
    + "<p>Leitura: <b>nenhuma das três encaixa sem condição, e a condição comum é a conta.</b> A ficha não escolheu. A Marina escolheu a 1, com a 3 de alternativa, e escreveu o motivo:</p>"
    + f"<p><i>«{c.R['motivo']}»</i></p>", longa=True))
rows = []
for n, it, pa, l, v, o in c.QUADRO:
    val = "" if v is None else num(v, 2 if n == 18 else 0)
    rows.append([str(n), it, lado(l, {"voce": "Marina", "zion": "Zion", "a_definir": "a definir"}), val, o])
add(ex("O quadro «quem entra com o quê» da Marina · modalidade 1", tab(["#", "Item", "Lado", "R$", "De onde vem (6A e 6B)"], rows, v=(3,), larg=("5%", "26%", "13%", "13%", "43%"), fixo=True)
    + f'<p class="nota">{CABANA} Sugestão da modalidade 1, confirmada por ela.</p>'))
add(ex("As somas por lado, sem percentual", tab(["Lado", "Itens", "Soma"], [
    ["Marina", "2 a 6", brl(c.SOMA_VOCE)], ["Zion", "7 e 13 (mais 14 e 15, sem valor no CAPEX)", brl(c.SOMA_ZION)],
    ["A definir, sem reserva e sem giro", "8 a 12", brl(c.SOMA_DEF_SEM)], ["A definir, com reserva e giro", "8 a 12, 17 e 18", brl(c.SOMA_DEF, 2)],
    ["!Itens em aberto", "8 a 12, 16, 17 e 18", f"{c.N_A_DEFINIR}: {c.LEITURA_DEF}"]], v=(2,), larg=("34%", "40%", "26%"))
    + '<p class="conf">Conferência, por lado: 179.200 + 321.700 + 187.040 = 687.940 (subtotal da 6A); + 103.191 = 791.131 (CAPEX da 6A, diferença zero); + 53.524,02 = 844.655,02 (investimento da 6B). Bate.</p>'
    + '<p class="conf">Conferência, linha a linha: 33.600 + 31.500 + 5.400 + 19.800 + 14.500 + 4.800 + 0 + 69.600 = 179.200; 319.200 + 2.500 = 321.700; 24.000 + 7.200 + 16.800 + 4.200 + 66.000 + 9.600 + 2.400 + 36.000 + 10.740 + 12.600 − 2.500 = 187.040; pelas partes da 6A: 36.000 + 128.200 + 428.400 + 72.000 + 10.740 + 12.600 = 687.940. Bate.</p>'
    + "<p>Somar mostra o tamanho do que cada lado põe. Não é a divisão: ela pesa também o risco, a responsabilidade e a dedicação, e se define depois da análise.</p>"))
add("<h3>O que cada modalidade muda, em quem entra com o quê</h3>")
add(ex("As três modalidades, no caso da Marina (sem divisão)", tab(["", "Modalidade 1", "Modalidade 2", "Modalidade 3"], [
    ["A área", "dela; como entra: pergunta ao advogado", "dela; como entra: pergunta ao advogado", "dela; se o investidor entrar numa sociedade, a mesma pergunta"],
    ["O que ela põe, listado", f"{brl(c.SOMA_VOCE)} (itens 2 a 6), mais o que ficar com ela dos {brl(c.SOMA_DEF, 2)} em aberto", "a definir na análise", "o que ela põe, contratado (em branco na página 7), dentro do limite de perda"],
    ["O outro lado, listado", f"Zion: {brl(c.SOMA_ZION)} (cabanas e formação), mais marca, reputação, sistema e gestão das reservas", f"investidor e Zion: a definir na análise; o número que se estrutura é o investimento da 6B, {brl(c.INVEST, 2)}", f"investidor: o que faltar dos {brl(c.INVEST, 2)}, linha por linha"],
    ["Quem opera", "depende do caso: a pessoa local dela ou um gerente local formado pela Zion", "depende do caso", "ela ou quem ela contratar"],
    ["Sociedade com a Zion?", "sim, a definir com advogado", "sim, a definir com advogado", "não; as cabanas podem vir da loja da Zion, como de qualquer fornecedor, com três cotações"],
    ["A divisão", "sem número", "sem número", "sem número: entre ela e o investidor, com advogado"],
    ["A conta do projeto", "a mesma da 6B (Redesenhar)", "a mesma da 6B", "a mesma da 6B"]], larg=("18%", "28%", "27%", "27%"))))
add("<h3>A resposta à previsão: a conta do projeto passa a fechar?</h3>")
add(ex("O dinheiro muda de quem é o risco", f"<p>Não sozinha. Nas três modalidades, o projeto inteiro continua custando {brl(c.CAPEX)} para abrir a porta (6A) e deixando {brl(c.SOBRA, 2)} por ano no cenário medido (6B). Na modalidade 1, o que muda é <b>quem põe</b> a maior linha e <b>quem leva</b> parte do que sobra. Se o projeto inteiro leva {dec(c.VOLTA, 1)} anos para devolver o que custou, os dois lados juntos levam esse tempo: a divisão só reparte esses anos entre eles.</p>"
       '<p class="conf">Conferência: o investimento somado dos lados (179.200 + 321.700 + 343.755,02 = 844.655,02) é o mesmo da 6B, e nenhuma linha de receita ou custo da 6B mudou. Bate.</p>'
       "<p>O que <b>pode</b> mudar a conta é premissa. Se alguém disser que a marca, a reputação ou o sistema de reservas mudam a diária, a ocupação ou a comissão, isso entra no cenário ajustado da 6B com o rótulo «a provar», como a diária de cerca de R$ 716 e os 42% já entraram. A 7A não afirma que a marca muda número nenhum.</p>"))
add("<h3>A área, os documentos e as perguntas</h3>")
drows = [[d[0], {"tenho": "tenho", "falta": "falta", "nao_se_aplica": "não se aplica"}[d[1]], data(d[2]) if d[2] else (d[3] + (", até " + data(d[4]) if d[4] else ""))] for d in c.DOCS]
add(ex("A pasta da Marina", tab(["Documento", "Status", "Data, ou quem e prazo"], drows, larg=("44%", "16%", "40%"))
       + f'<p class="conf">Conferência: {c.N_TENHO} tenho + {c.N_FALTA} falta + {c.N_NA} não se aplica = 12. Matrícula e CAR na mão: nada crítico faltando. Bate.</p>'))
add(ex("A área e as perguntas dela", "<p><b>A área:</b> condição «a área continua minha»; como entra, <b>não sei</b>; quer entender as duas, SCP e SPE, e quer escrito: " + ", ".join(c.R["querEscrito"]) + ".</p><p><b>À Zion</b> (marcadas): " + " · ".join(f"«{p}»" for p in c.PERG_ZION_MARCADAS)
       + ". Automáticas: " + " · ".join(f"«{p}»" for p in c.AUTO_Z) + ". O que entra na conversa: os " + str(len(c.CONVERSA)) + " itens em aberto do quadro.</p>"
       + "<p><b>Ao advogado</b> (marcadas): " + " · ".join(f"«{p}»" for p in c.PERG_ADV_MARCADAS) + ". Automática: " + " · ".join(f"«{p}»" for p in c.AUTO_A) + ".</p>"
       + f"<p><b>Ao contador:</b> «{c.PERG_CONTADOR}»</p>", longa=True))
TXT_AL = {"T1": "Uma parceria não conserta uma conta que não fecha. O dinheiro muda de quem é o risco. Não muda a conta. Leve os redesenhos da 6B junto com esta página.",
          "S1": "Na página 7 você escreveu que não precisa de sócio. Nas modalidades 1 e 2, a Zion (e, na 2, um investidor) entram numa sociedade com você. Faça as seis perguntas antes de dividir.",
          "A1": "Como a área entra virou pergunta ao advogado.",
          "O1": "Quem opera é a primeira pergunta de qualquer banco ou investidor. Ela foi para o alinhamento.",
          "INFO": "A Zion avalia cada caso. Não é oferta de investimento nem promessa de parceria, investimento, renda ou aprovação. O modelo de cada caso é definido com advogado e contador. Esta ficha não envia nada: o PDF fica só com você."}
add(bx("O que a Marina escreve na página 7A", "",
       "<p><b>Os alertas da ficha, na ordem:</b></p><ol>" + "".join(f"<li>{TXT_AL[a]}</li>" for a in c.ALERTAS) + "</ol>"
       f"<p><b>Ação de 30 dias:</b> {c.ACAO} <b>Prazo:</b> {data(c.PRAZO)}. <b>Como verificar:</b> {c.VERIFICACAO}. Por que o cadastro, e não os redesenhos? Os redesenhos já são a ação da 6B dela; com a matrícula e o CAR na mão, o passo que falta é a etapa 1.</p>"
       "<p><b>A frase da página dela:</b> «Eu levo à análise a modalidade 1, com a 3 de alternativa, a área como condição e oito itens em aberto. A minha conta está em Redesenhar: o dinheiro muda de quem é o risco, não muda a conta.»</p>", "faca"))
fim(DIV + " " + JURI + " " + ZION_AVALIA)

# ---------------------------------------------------------------- 13
E2 = [("A Zion entra com a marca e a gestão das reservas", "Modalidade 1"), ("A Zion não é sócia", "Modalidade 3"),
      ("Parte da matrícula do dono e busca investimento", "Modalidade 2"),
      ("Quem opera é um gerente formado pela Zion", "Possibilidade das modalidades 1 e 2, nunca regra: depende do caso"),
      ("Comprar as estruturas na loja da Zion", "Pode acontecer em qualquer uma; na 3 é compra, não sociedade, com três cotações"),
      ("Cadastro no banco de áreas", "Etapa 1"), ("Entender o potencial e a infraestrutura", "Etapa 2"), ("O que você quer resolver com o terreno", "Etapa 3"),
      ("SCP ou SPE", "Etapa 4, com advogado e contador"), ("A área continua sua", "Etapa 5"), ("Projeto, licença, obra, pré-abertura", "Etapa 6"),
      ("Estar no banco de áreas garante sociedade", "Falso: a Zion avalia cada caso"), ("A divisão é metade para cada um", "Falso: não existe percentual universal"),
      ("A parceria resolve a conta que deu Redesenhar", "Falso: o dinheiro muda de quem é o risco, não muda a conta")]
E4 = [("«Na SCP, a área continua minha.»", "Pergunta ao advogado."),
      ("«Se a área entrar no capital da sociedade, ela passa à sociedade.»", "As fontes dizem isso: integralizar é transferir. Mesmo assim, confirme no seu caso."),
      ("«Um contrato de uso por prazo longo mantém a área na minha matrícula.»", "Pergunta: prazo, registro e o que acontece com as cabanas no fim."),
      ("«Posso dar a área em garantia ao banco e também usá-la na parceria.»", "Pergunta. Pilar 7: duas fontes podem pedir o mesmo terreno."),
      ("«Se o projeto não sair do papel, a área volta livre para mim.»", "Pergunta: é a cláusula do projeto que não sai do papel.")]
cap("13", "Exercícios", "Pratique <i>com a Marina</i>",
    "Do resolvido ao em branco: a classificação de cada frase, uma linha do quadro que muda de lado, a área diante do advogado e a sua página.",
    ["Classificar e mexer com a mão é o que fixa o método.",
     "Com quatro exercícios sobre o caso da Marina e o gabarito comentado no fim.",
     "Para você chegar à ficha sabendo onde cada coisa mora."],
    ["E1 · A parceria da Marina (resolvido)", "E2 · Em qual etapa ou modalidade?", "E3 · O quadro", "E4 · Leve ao advogado", "E5 · A sua página", "Gabarito comentado"],
    "O exercício 1 você já viu: a parceria inteira da Marina, no capítulo 12. Agora é a sua vez, com os mesmos números, rotulados como exemplo ilustrativo.")
add(bx("E2 · Em qual etapa ou modalidade?", "", "<p>Para cada frase, escreva a etapa da Zion (1 a 6), a modalidade (1, 2 ou 3) ou «falso», e por quê:</p><ol>" + "".join(f"<li>{f}</li>" for f, _ in E2) + '</ol>', "faca"))
add(ex("E3 · O quadro, com uma linha mudando de lado", "<p>No quadro da modalidade 1 da Marina (capítulo 12), suponha, só para treinar, que no alinhamento o deck das cabanas passe para o lado da Zion. Calcule a nova soma de cada lado e confira com a 6A. Depois responda: isso muda a divisão do resultado?</p>"
       "<p>Já resolvido para você: o deck vale R$ 33.600 na 6A. O resto é com você.</p><div class=\"campo\"></div>"))
add(bx("E4 · Leve ao advogado: a área", "", "<p>A Marina quer que a área continue dela. Para cada frase, diga se ela pode afirmar sozinha ou se é pergunta ao advogado:</p><ol>" + "".join(f"<li>{f}</li>" for f, _ in E4) + '</ol>', "adv"))
add("<h3>Gabarito comentado</h3>")
add(bx("E2 · Respostas", "", "<p>" + " · ".join(f"<b>{i + 1}</b> {r}" for i, (f, r) in enumerate(E2)) + ".</p>"))
add(tab(["E3", "Conta", "Resposta"], [
    ["Lado da Marina", "179.200 − 33.600", brl(c.E3_VOCE)], ["Lado da Zion", "321.700 + 33.600", brl(c.E3_ZION)],
    ["A definir (sem reserva e sem giro)", "não muda", brl(c.E3_DEF)], ["!Soma", "145.600 + 355.300 + 187.040", "687.940 = subtotal da 6A"],
    ["Com a reserva", "687.940 + 103.191", "791.131 = CAPEX da 6A"]], v=(2,), larg=("32%", "38%", "30%"),
    leg="Conferência: 145.600 + 355.300 + 187.040 = 687.940; + 103.191 = 791.131. Bate. Isso muda a divisão do resultado? Não se sabe: a divisão não é a proporção do que cada um pôs; pesa também o risco, a responsabilidade e a dedicação (Pilar 7), e se define na análise."))
add(tab(["E4", "Resposta"], [[str(i + 1), r] for i, (f, r) in enumerate(E4)], larg=("8%", "92%")))
add(faca("E5 · A sua página, em branco", [("O meu quadro em 18 linhas: o lado de cada item e a origem do valor (6A, cotação, estimativa ou em branco):", False),
                                           ("As cinco perguntas que eu levo ao advogado, e a frase «O que eu quero resolver com o meu terreno é…»:", False)],
         nota="É a ponte para a ficha: estas linhas entram nas telas «Quem entra com o quê», «As suas perguntas» e «O que você quer resolver». " + JURI))
fim()

# ---------------------------------------------------------------- 14
cap("14", "A sua página do Dossiê", "A página 7A <i>e o próximo passo</i>",
    "A 7A não termina nela mesma. Ela vai para a pasta Meu Dossiê, para o cadastro do terreno e para a conversa com o advogado.",
    ["Uma página que não chega a ninguém fica solta. A 7A foi feita para ser lida pela Zion, pelo advogado e pela família.",
     "Com a ficha, o próximo passo no banco de áreas, o advogado, o contador e o que fazer se a 6B deu Redesenhar.",
     "Para você sair desta lição com a página e o próximo passo escritos."],
    ["A ficha «Faça agora · A sua parceria»", "O próximo passo", "O advogado e o contador", "Se a 6B deu Redesenhar", "Se o caminho mudou"],
    "Tudo o que você fez neste e-book vira uma página: a Página 7A · Parcerias, irmã da página 7. A ficha «Faça agora · A sua parceria» lê as suas páginas do aparelho e baixa o PDF.")
add("<p>Na plataforma do curso, abra a aula «Faça agora · A sua parceria». Ela lê a 6B, a 6A, a página 7, a página 5 e a página 1 («veio da 6B», «veio da página 7»), mostra o encaixe das três modalidades com os motivos, monta o quadro, as somas por lado e a conferência com a 6A, e reúne as perguntas. Ela <b>nunca escolhe a modalidade, nunca sugere SCP ou SPE, nunca calcula percentual, participação ou divisão</b> e nunca põe um valor de referência. Esta ficha não envia nada: o PDF fica só com você.</p>")
add(bx("O selo da ficha", "Pronto para levar ao cadastro e ao advogado",
       "<p>O selo não exige veredito Avançar, cadastro feito nem advogado consultado. Exige que a página diga, por escrito, o que está aberto: a modalidade escolhida por você, com o motivo; os 18 itens com um lado ou «a definir»; quem opera; como a área entra (vale «não sei»); os doze documentos com status; ao menos três perguntas à Zion e três ao advogado; o cadastro respondido; a ação de 30 dias e o PDF baixado.</p>", "escuro-b"))
add("<h3>A próxima etapa</h3><ol>"
    "<li><b>Salve</b> o PDF da página 7A na pasta Meu Dossiê, ao lado da página 7.</li>"
    "<li><b>Cadastre</b> o terreno no banco de áreas da Zion (o mesmo link do último slide do Pilar 7 e do Kit do Investidor), anexando o Dossiê e a 7A.</li>"
    "<li><b>Advogado:</b> leve as perguntas da página 7A. <b>Contador:</b> a pergunta do checklist. Nada assinado antes.</li>"
    "<li><b>Se a 6B deu Redesenhar ou Testar:</b> os redesenhos da 6B e os 90 dias do Pilar 7 vêm junto («Dias 61 a 90 · Decidir: refaz a página 6 com os números cotados»).</li>"
    "<li><b>Se o caminho mudou:</b> se a 7A mudou a sua resposta «O meu caminho» na página 7 (por exemplo, de sozinho para conversar com a Zion), refaça a página 7 na ficha do Pilar 7.</li></ol>")
add(bx("Atenção", "No Pilar 7, a Marina dizia que não precisava de sócio", "<p>No Pilar 7 você vê a Marina decidir «avançar» e dizer que procura dinheiro, não sócio, porque ele foi escrito antes da conta aberta. Na 7A, ela não muda de ideia por impulso: escolhe a modalidade 1 com o motivo escrito, leva a conta como ela é, com os três redesenhos, e faz as seis perguntas antes de dividir.</p>", "crit"))
add("<p>As perguntas ao advogado e ao contador, e a lista da pasta, estão no <b>Checklist da página 7A</b>, que acompanha este e-book.</p>")
add(levar(["Salve a 7A ao lado da página 7.", "Cadastre o terreno no banco de áreas da Zion, com o Dossiê e a 7A.", "Leve as perguntas ao advogado e ao contador; nada assinado antes.", "Com Redesenhar, os redesenhos vão junto.", "A Zion avalia cada caso."]))
fim(AVISO)

# ---------------------------------------------------------------- Confira o que ficou
add('<section class="cap"><div class="cab"><div class="k">Revisão, resumo e Faça agora</div><span class="n">' + CHK.replace('.8em', '.75em') + '</span>'
    '<h2>Confira o que <i>ficou</i></h2><p class="deck">Responda de cabeça, sem voltar às páginas. Depois leia o resumo e preencha a sua página.</p></div><div class="regua"></div>')
add("<h3>Perguntas de revisão</h3>")
PP = [("1. Qual é a primeira etapa com que a Zion olha um terreno?", ["O alinhamento de perspectiva", "A seleção pela plataforma: o cadastro no banco de áreas", "O contrato"], "B. Sem cadastro, a análise não tem o que ler. E o cadastro não garante nada: a Zion avalia cada caso."),
      ("2. Se a área entra no capital da sociedade…", ["Continua só sua", "Passa à sociedade: integralizar é transferir; quem confirma no seu caso é o advogado", "Volta no fim do prazo"], "B. Para continuar na sua matrícula, as fontes descrevem o contrato de uso. O instrumento, o advogado diz."),
      ("3. A soma do seu lado no quadro é a sua parte do resultado?", ["Sim", "Não: somar mostra o tamanho; a divisão pesa risco, responsabilidade e dedicação e sai da análise", "Só na modalidade 3"], "B. Não existe percentual universal.")]
add("".join(pare(p, o, r) for p, o, r in PP))
add(bx("Resumo", "O 7A em dez linhas", '<ol class="dez">'
       "<li>A 7A é a irmã da página 7: abre a parte «com quem».</li>"
       "<li>O dinheiro muda de quem é o risco. Não muda a conta.</li>"
       "<li>Seis etapas: plataforma, potencial e infraestrutura, alinhamento, instrumento jurídico, a área é sua, desenvolvimento.</li>"
       "<li>O alinhamento começa pelo que você quer resolver, não pelo valor.</li>"
       "<li>Modalidade 1: você com a área e a infraestrutura; a Zion com cabanas, marca, sistema e formação. Quem opera depende do caso.</li>"
       "<li>Modalidade 2: da sua matrícula, a Zion avalia buscar investimento. Modalidade 3: você e um investidor, com o método; a Zion não é sócia.</li>"
       "<li>O quadro de 18 itens: cada um com um lado ou «a definir»; somar não é dividir.</li>"
       "<li>SCP organiza a entrada de sócio participante; SPE separa o projeto do seu patrimônio. O modelo, com advogado e contador.</li>"
       "<li>A área entra por contrato de uso ou no capital da sociedade: a pergunta vai ao advogado.</li>"
       "<li>Sem número de divisão. Leve a pasta, as perguntas e cadastre o terreno. A Zion avalia cada caso.</li></ol>", "levar"))
add(faca("A minha página 7A", [("De onde eu parto (6B, investimento, página 7) e o que eu quero resolver:", False),
                               ("As três modalidades com o encaixe, a minha preferida, a alternativa e o motivo:", False),
                               ("O meu quadro, as somas por lado e a conferência com a 6A:", False),
                               ("Quem opera, como a área entra, os documentos que faltam, as perguntas, o próximo passo e a ação de 30 dias:", False)],
         nota="Depois de preencher, abra na plataforma do curso a aula «Faça agora · A sua parceria» e passe as respostas para a ficha. Ela gera a página 7A do seu Dossiê em PDF."))
add("<h3>Fontes deste e-book</h3><p style=\"font-size:8pt\">Pilar 7 · Capital e Dossiê (e-book, aula e ficha: as seis fontes, os tipos de sócio, as seis perguntas antes de dividir, a garantia, o plano de 90 dias e as frases-assinatura); aprofundamentos 6A · CAPEX e 6B · Viabilidade (as linhas, as somas, o veredito e os seis degraus); Pilares 1 e 5 (documentos, fase um); Marco Zero e Comece aqui (as situações, a pasta Meu Dossiê); Kit do Investidor (como a Zion lê um Dossiê, a pasta, o último passo); formulário «Cadastro do terreno · banco de áreas da Zion»; decisões de Bruno de 28/11/2026 (as seis etapas, as três modalidades, quem opera); roteiro da modalidade 1 (quem entra com o quê); e-book D06 (estruturação jurídica e societária: definições, a Tabela de Contribuição e Participação™ e a lista de cláusulas, com citações do Volume 04 · Estratégia, caps. 09, 10 e 11, e do Panorama); e-book F06 (sócios e captação: o glossário de SCP, com citações do Volume 05 · edição do projeto, e o Mapa de Veículos Zion™ como referência). Essas fontes jurídicas também aguardam revisão de advogado: delas, este e-book usa só definições, perguntas e listas de verificação. As regras de encaixe, a sugestão do quadro por modalidade, os 18 itens ligados às partes da 6A e a leitura «sobre qual degrau se divide» são elaboração própria da Zion.</p>")
add(f'<p class="fim">{AVISO} A Marina é um exemplo ilustrativo: os números novos são fictícios e não são preços de referência; os da 6A e da 6B repetem o rótulo dessas lições. {CABANA} {DIV} Este material não promete parceria, investimento, investidor, renda, retorno, ocupação, crédito nem aprovação. © Zion Hotel Group International.</p></section>')

# ---------------------------------------------------------------- saída e conferências do texto
html = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>E-book Aprofundamento 7A · Parcerias com a Zion</title>'
        f"<style>{css(OUT)}</style></head><body>" + "\n".join(H) + "</body></html>")
texto = re.sub(r"<[^>]+>", " ", html.split("<body>")[1])
texto = re.sub(r"\s+", " ", texto)
assert "—" not in texto and "–" not in texto, "travessão no texto"
for proibido in ("Helena", "Ribeirão", "Rodrigo", "Priscila", "Bloco 1", "Bloco 2", "aluno", "membro", "Land Bank", "400 mil", "20 anos", "pool", "Radar",
                 "reunião estratégica", "Seja o próximo destino", "parceiro Zion", "garantid", "renda passiva", "lucro certo", "sócio da Zion",
                 "Sessão de diagnóstico", "B02", "B04", "Produto 01", "Kit de Captação", "royalt", "53,5"):
    assert proibido.lower() not in texto.lower(), f"termo proibido no e-book: {proibido}"
# nenhum percentual ao lado de quem entra na sociedade (6.0.4), nenhuma palavra de divisão com número
lados = r"(Zion|você|dono|investidor|Marina|sócio)"
assert not re.search(r"\d+(,\d+)?\s?%[^.;:]{0,30}\b" + lados, texto), re.search(r"\d+(,\d+)?\s?%[^.;:]{0,30}\b" + lados, texto).group(0)
assert not re.search(lados + r"\b[^.;:]{0,30}\d+(,\d+)?\s?%", texto), re.search(lados + r"\b[^.;:]{0,30}\d+(,\d+)?\s?%", texto).group(0)
assert not re.search(r"(divisão|participação)[^.]{0,40}\d+\s?%", texto)
assert texto.count("™") <= 2
for obrig in ("O dinheiro muda de quem é o risco. Não muda a conta.", ZION_AVALIA, NAO_OFERTA, JURI, DIV, CABANA, "sociedade em conta de participação, a SCP",
              "sociedade de propósito específico, a SPE", "banco de áreas da Zion", "Leve ao advogado"):
    assert obrig in texto, f"falta no e-book: {obrig}"
(OUT / "ebook.html").write_text(html, encoding="utf-8")
print("ebook.html", len(html) // 1024, "KB ·", len(texto.split()), "palavras")
