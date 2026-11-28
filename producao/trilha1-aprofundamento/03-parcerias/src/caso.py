"""Caso didático da Marina avaliando a parceria (Aprofundamento 7A · Parcerias com a Zion; exemplo ilustrativo, dados fictícios),
do PLANO.md, seção 7 (7.1 a 7.7) e do exercício E3 (5.4). Fonte única dos números do e-book e do checklist.
Não há número de divisão em lugar nenhum do caso: só somas por lado, em reais, sem percentual.
As contas são feitas aqui, sem arredondar, e conferidas por assert com cada número do plano; os valores que vêm da 6A e da 6B
são lidos dos casos dessas lições (01-capex/src/caso.py e 02-viabilidade/src/caso.py) e conferidos linha por linha.
Também ficam aqui, em Python puro, as regras do plano que o e-book mostra aplicadas à Marina (encaixe das modalidades 6.2.1,
sugestão do quadro 6.2.2, somas 6.2.3, perguntas automáticas 6.2.4, documentos 6.2.5, alertas 6.4 e ação de 30 dias 6.5):
se qualquer resultado divergir do plano, o script para (AssertionError) e o e-book não é gerado.
Uso: python3 -I src/caso.py  (imprime o resumo e confere tudo)"""
import importlib.util, pathlib
from datetime import date, timedelta

SRC = pathlib.Path(__file__).resolve().parent
HOJE = date(2026, 11, 28)


def _carrega(nome, rel):
    spec = importlib.util.spec_from_file_location(nome, SRC.parents[1] / rel)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


c6a = _carrega("caso6a", "01-capex/src/caso.py")
c6b = _carrega("caso6b", "02-viabilidade/src/caso.py")
q = lambda a, b, t=0.006: abs(a - b) <= t

# ---------------------------------------------------------------- 7.1 de onde ela parte (continuidade)
UNID, UNID_PROJ, M2, DECK_M2 = 3, 5, 38, 16
TERRENO = 600000
MATRICULA_M2 = 50000
P6_TOTAL = 690529.18                  # pedido da página 7: cerca de R$ 690 mil, pela referência
CAPEX = c6a.CAPEX                     # 791.131
SUB = c6a.SUB                         # 687.940
RESERVA = c6a.RES                     # 103.191 (15%)
PARTES6A = c6a.TOT                    # Partes 1 a 6 da 6A
SOBRA = c6b.SOBRA                     # 57.819,79
MARGEM6B = c6b.CO["margem"]           # 21,3%
MENOR = c6b.MENOR                     # −22.356,81 (março)
GIRO = c6b.GIRO6B                     # 53.524,02
INVEST = c6b.INVEST6B                 # 844.655,02
VOLTA = c6b.VOLTA["cons"]             # 15,0 anos
VEREDITO = c6b.VEREDITO               # Redesenhar
AJ_VOLTA = c6b.AJ_VOLTA               # 8,3 anos, mostrado como «Testar»
CRITERIO6B = "Se nenhum redesenho passar de 12 para 8 anos com premissas provadas, eu não assino a obra."
PRAZO6B = date(2026, 12, 28)
PAGINA7 = {"decisao": "Avançar com a fase um", "pedido": "cerca de R$ 690 mil, pela referência", "limite": "em branco",
           "socio": "não precisa de sócio: procura dinheiro, não sócio", "garantia": "ainda não decidiu", "caminho": "1 agora, depois 2 ou 3"}

assert CAPEX == 791131 and SUB == 687940 and RESERVA == 103191 and q(SUB + RESERVA, CAPEX, 1e-9)
assert PARTES6A == [36000, 128200, 428400, 72000, 10740, 12600] and sum(PARTES6A) == SUB
assert q(SOBRA, 57819.79) and round(MARGEM6B * 100, 1) == 21.3 and q(MENOR, -22356.81, 0.011)
assert q(GIRO, 53524.02) and q(INVEST, 844655.02) and round(VOLTA, 1) == 15.0 and VEREDITO == "Redesenhar" and round(AJ_VOLTA, 1) == 8.3
assert c6a.TERRENO == TERRENO and c6a.P6_TOTAL == P6_TOTAL and c6b.HOJE == HOJE


# ---------------------------------------------------------------- linhas da 6A usadas no quadro (lidas pelo nome)
def linha(inicio):
    achadas = [l for _, ls in c6a.PARTES for l in ls if l[0].startswith(inicio)]
    assert len(achadas) == 1, inicio
    return achadas[0][6]


L = {"deck": linha("Deck de cada cabana"), "energia": linha("Energia: padrão"), "luz_cab": linha("Ligação de luz"),
     "poco": linha("Água: poço"), "esgoto": linha("Esgoto:"), "agua_cab": linha("Água e esgoto de cada cabana"),
     "internet": linha("Internet para o hóspede"), "cabanas": linha("Cabanas de madeira"), "acesso": linha("Acesso interno"),
     "estac": linha("Estacionamento"), "caminho": linha("Caminho do hóspede"), "drenagem": linha("Drenagem"),
     "apoio": linha("Apoio de 30 m²"), "crista": linha("Deck leve da crista"), "equip_apoio": linha("Equipamentos do apoio"),
     "treino": linha("Treinamento da pessoa local"), "topo": linha("Levantamento topográfico")}
MOBILIA = sum(l[6] for l in c6a.PARTES[3][1] if not l[0].startswith("Equipamentos do apoio"))   # unidade-modelo × 3
assert L == {"deck": 33600, "energia": 31500, "luz_cab": 5400, "poco": 19800, "esgoto": 14500, "agua_cab": 4800, "internet": 0,
             "cabanas": 319200, "acesso": 24000, "estac": 7200, "caminho": 16800, "drenagem": 4200, "apoio": 66000, "crista": 9600,
             "equip_apoio": 2400, "treino": 2500, "topo": 6200}
assert MOBILIA == 69600 and MOBILIA == 23200 * 3

# ---------------------------------------------------------------- 6.1 os 18 itens do quadro e 7.4 o quadro da Marina (modalidade 1)
# (nº, item, parte da 6A, lado, valor ou None, de onde vem)
QUADRO = [
    (1, "A área", "terreno", "voce", None, "fora da conta (terreno de R$ 600 mil, não somado)"),
    (2, "Deck das unidades", "Parte 3", "voce", L["deck"], "deck de cada cabana"),
    (3, "Luz: rede e ligação das unidades", "Parte 2", "voce", L["energia"] + L["luz_cab"], "energia, padrão e rede para 5 (31.500) + ligação de cada cabana (5.400)"),
    (4, "Água e esgoto (fossa ou tratamento)", "Parte 2", "voce", L["poco"] + L["esgoto"] + L["agua_cab"], "poço e rede (19.800) + esgoto (14.500) + água e esgoto de cada cabana (4.800)"),
    (5, "Internet", "Parte 2", "voce", L["internet"], "internet para o hóspede, em branco na 6A"),
    (6, "Mobília e equipamentos da unidade", "Parte 4", "voce", MOBILIA, "unidade-modelo × 3 (23.200 × 3)"),
    (7, "As unidades (cabanas)", "Parte 3", "zion", L["cabanas"], "cabanas de madeira, cotação fictícia da 6A"),
    (8, "Infraestrutura comum", "Parte 2", "a_definir", L["acesso"] + L["estac"] + L["caminho"] + L["drenagem"], "acesso 24.000 + estacionamento 7.200 + caminho 16.800 + drenagem 4.200"),
    (9, "Áreas de apoio e comuns", "Partes 3 e 4", "a_definir", L["apoio"] + L["crista"] + L["equip_apoio"], "apoio de 30 m² 66.000 + deck da crista 9.600 + equipamentos do apoio 2.400"),
    (10, "Projetos, licenças e documentação", "Parte 1", "a_definir", PARTES6A[0], "Parte 1"),
    (11, "Enxoval, utensílios e suprimentos", "Parte 5", "a_definir", PARTES6A[4], "Parte 5"),
    (12, "Pré-abertura, sem o treinamento", "Parte 6", "a_definir", PARTES6A[5] - L["treino"], "Parte 6 (12.600) − treinamento (2.500)"),
    (13, "Formação da equipe", "Parte 6", "zion", L["treino"], "treinamento da pessoa local e manual"),
    (14, "Marca e reputação", "sem valor no CAPEX", "zion", None, "sem valor no CAPEX"),
    (15, "Sistema e gestão das reservas", "sem valor no CAPEX", "zion", None, "sem valor no CAPEX; na 6B, «internet e sistema de reservas» é custo fixo de R$ 350 por mês"),
    (16, "Operação do dia a dia", "sem valor no CAPEX", "a_definir", None, "quem opera: depende do caso"),
    (17, "Reserva do imprevisto", "Parte 7", "a_definir", RESERVA, "Parte 7 (15%)"),
    (18, "Capital de giro", "da 6B", "a_definir", GIRO, "giro da 6B"),
]
LADOS = {"voce": "Marina", "zion": "Zion", "investidor": "Investidor", "a_definir": "a definir", "existe": "já existe", "nao_se_aplica": "não se aplica"}
VAL = {n: v for n, _, _, _, v, _ in QUADRO}
assert [VAL[n] for n in range(2, 18)] == [33600, 36900, 39100, 0, 69600, 319200, 52200, 78000, 36000, 10740, 10100, 2500, None, None, None, 103191]
assert q(VAL[18], 53524.02) and VAL[1] is None and len(QUADRO) == 18


# ---------------------------------------------------------------- 6.2.2 sugestão do quadro por modalidade
def sugestao(mod, opera="depende_do_caso", existe=()):
    lado16 = {"eu": "voce", "contratado_por_mim": "voce", "gerente_zion": "zion"}.get(opera, "a_definir")
    s = {}
    for n in range(1, 19):
        if n == 1:
            s[n] = "voce"
        elif n == 16:
            s[n] = lado16
        elif mod == 1:
            mapa_existe = {3: "energia", 4: "água", 5: "internet"}
            s[n] = ("existe" if mapa_existe.get(n) in existe else "voce") if n <= 6 else ("zion" if n in (7, 13, 14, 15) else "a_definir")
        elif mod == 2:
            s[n] = "a_definir"
        else:
            s[n] = "voce" if n in (13, 14, 15) else "a_definir"
    return s


SUG1 = sugestao(1)
assert all(SUG1[n] == lado for n, _, _, lado, _, _ in QUADRO), "o quadro da Marina é a sugestão da modalidade 1, confirmada por ela"
assert "investidor" not in sugestao(1).values() and "zion" not in sugestao(3).values()   # 6.0.6 e 6.0.7
assert all(sugestao(m)[1] == "voce" for m in (1, 2, 3))                                       # 6.0.8


# ---------------------------------------------------------------- 6.2.3 somas por lado (sem percentual)
def somas(quadro):
    s, n = {}, {}
    for num_, _, _, lado, v, _ in quadro:
        n[lado] = n.get(lado, 0) + 1
        if num_ != 1 and v is not None:
            s[lado] = s.get(lado, 0) + v
    return s, n


SOMA, NLADO = somas(QUADRO)
SOMA_VOCE, SOMA_ZION = SOMA["voce"], SOMA["zion"]
SOMA_DEF_SEM = sum(VAL[n] for n in range(8, 13))                 # a definir sem reserva e sem giro
SOMA_DEF = SOMA["a_definir"]                                     # com reserva e giro
N_A_DEFINIR = NLADO["a_definir"]
TOTAL_SEM_GIRO = sum(VAL[n] or 0 for n in range(2, 18))
TOTAL_COM_GIRO = TOTAL_SEM_GIRO + VAL[18]
DIF_CAPEX = TOTAL_SEM_GIRO - CAPEX
DIF_INVEST = TOTAL_COM_GIRO - INVEST
LEITURA_DEF = "quadro sem lado em aberto" if N_A_DEFINIR == 0 else ("normal antes da análise" if N_A_DEFINIR <= 8 else "muita coisa em aberto")

assert SOMA_VOCE == 179200 and 33600 + 36900 + 39100 + 0 + 69600 == 179200
assert SOMA_ZION == 321700 and 319200 + 2500 == 321700
assert SOMA_DEF_SEM == 187040 and 52200 + 78000 + 36000 + 10740 + 10100 == 187040
assert q(SOMA_DEF, 343755.02) and q(187040 + 103191 + 53524.02, 343755.02)
assert N_A_DEFINIR == 8 and [n for n, _, _, l, _, _ in QUADRO if l == "a_definir"] == [8, 9, 10, 11, 12, 16, 17, 18] and LEITURA_DEF == "normal antes da análise"
# conferência, primeira vez (por lado)
assert SOMA_VOCE + SOMA_ZION + SOMA_DEF_SEM == SUB and SUB + RESERVA == CAPEX and q(CAPEX + GIRO, INVEST)
assert DIF_CAPEX == 0 and abs(DIF_CAPEX) <= 0.01 and q(DIF_INVEST, 0, 0.01) and q(TOTAL_COM_GIRO, 844655.02)
assert q(SOMA_VOCE + SOMA_ZION + SOMA_DEF, TOTAL_COM_GIRO, 1e-6)                                  # identidade 6.9
# conferência, segunda vez (linha a linha, pelas partes da 6A)
assert 33600 + 31500 + 5400 + 19800 + 14500 + 4800 + 0 + 69600 == 179200
assert 24000 + 7200 + 16800 + 4200 + 66000 + 9600 + 2400 + 36000 + 10740 + 12600 - 2500 == 187040
assert 36000 + 128200 + 428400 + 72000 + 10740 + 12600 == 687940 and 179200 + 321700 + 187040 == 687940
# 7.6 a parceria não muda a conta
assert q(179200 + 321700 + 343755.02, 844655.02) and q(INVEST, CAPEX + GIRO)

# ---------------------------------------------------------------- E3 (o deck passa para o lado da Zion, só para treinar)
E3_VOCE = SOMA_VOCE - L["deck"]; E3_ZION = SOMA_ZION + L["deck"]; E3_DEF = SOMA_DEF_SEM
assert E3_VOCE == 145600 and E3_ZION == 355300 and E3_DEF == 187040
assert E3_VOCE + E3_ZION + E3_DEF == 687940 and 687940 + 103191 == 791131

# ---------------------------------------------------------------- 7.2 as respostas dela
R = {"situacao": "terreno", "paraOutro": False, "d_cadastro": "não", "d_matricula": "sim", "d_advogado": "não", "d_6b": "sim",
     "querResolver": ["ver a terra produzindo", "deixar para os filhos"], "condicaoArea": "condicao",
     "dedicacao": "quero acompanhar sem operar", "horizonteAnos": "não sei",
     "qInfra": "em parte", "qInfraExiste": ["nada disso ainda"], "qCapital": "não sei", "qDividir": "depende", "qConduzir": "com ajuda contratada",
     "preferida": 1, "alternativa": 3,
     "motivo": "A maior linha da minha 6A, as cabanas, muda de lado e a área continua comigo; a pessoa local pode seguir. A 3 fica de alternativa se eu escrever o limite de perda.",
     "opera": "depende_do_caso", "areaEntra": "nao_sei", "instrumentoEntender": "as duas",
     "querEscrito": ["o valor de cada contribuição", "quem decide o quê", "como se sai", "o projeto que não sai do papel",
                     "o que acontece com as cabanas no fim", "a área continua minha"],
     "cadastro": "vou_fazer", "dataPlanejada": date(2026, 12, 28), "veredito6B": VEREDITO, "socio7": "nao", "limite7": "", "garantia7": "nao_sei"}
assert 10 <= len(R["motivo"]) <= 300 and len(R["querEscrito"]) >= 3 and R["alternativa"] != R["preferida"]
assert HOJE <= R["dataPlanejada"] <= HOJE + timedelta(days=30)

# ---------------------------------------------------------------- 7.7 documentos (6.1 tela 7 e 6.2.5)
DOCS = [("Matrícula atualizada", "tenho", date(2026, 9, 10), "", None),
        ("CAR com o mapa", "tenho", date(2026, 9, 10), "", None),
        ("Zona confirmada: permite hospedagem", "falta", None, "prefeitura, Marina", date(2027, 1, 15)),
        ("Consulta prévia protocolada", "falta", None, "prefeitura, Marina", date(2027, 1, 31)),
        ("Certidões do imóvel e da proprietária", "falta", None, "cartório, Marina", date(2026, 12, 20)),
        ("ITR e CCIR (rural)", "falta", None, "Marina", date(2026, 12, 20)),
        ("Fotos do terreno", "tenho", date(2026, 11, 20), "", None),
        ("O que já existe de infraestrutura, por escrito", "nao_se_aplica", None, "não há: «nada disso ainda»", None),
        ("Levantamento topográfico", "falta", None, "topógrafo (cotado na 6A, não feito)", date(2027, 1, 31)),
        ("O Dossiê das páginas 0 a 7 em PDF", "tenho", date(2026, 11, 28), "", None),
        ("A 6A e a 6B em PDF", "tenho", date(2026, 11, 28), "", None),
        ("Laudo de avaliação do terreno", "nao_se_aplica", None, "agora não: só se a área for entrar no capital, e depois da conversa", None)]
N_TENHO = sum(d[1] == "tenho" for d in DOCS); N_FALTA = sum(d[1] == "falta" for d in DOCS); N_NA = sum(d[1] == "nao_se_aplica" for d in DOCS)
FALTA_CRITICO = any(d[1] == "falta" for d in DOCS[:2])
VENCIDOS = [d[0] for d in DOCS if d[1] == "falta" and d[4] < HOJE]
assert len(DOCS) == 12 and (N_TENHO, N_FALTA, N_NA) == (5, 5, 2) and not FALTA_CRITICO and not VENCIDOS
assert all(d[2] <= HOJE for d in DOCS if d[1] == "tenho") and all(HOJE <= d[4] <= HOJE + timedelta(days=180) for d in DOCS if d[1] == "falta")


# ---------------------------------------------------------------- 6.2.1 encaixe das três modalidades
def encaixe(r, falta_matricula=False):
    red = r["veredito6B"] in ("Redesenhar", "Pausar", "não fiz")
    m1b, m1c, m2b, m2c, m3b, m3c = [], [], [], [], [], []
    if r["situacao"] == "ideia":
        m1b.append("parte da área de um dono"); m2b.append("parte da área de um dono")
    if r["qInfra"] == "não":
        m1b.append("a infraestrutura é a sua parte; olhe a modalidade 2")
    if r["qDividir"] == "não":
        m1b.append("é uma sociedade"); m2b.append("é uma sociedade")
    if r["qInfra"] in ("em parte", "não sei"):
        m1c.append(f"infraestrutura «{r['qInfra']}»")
    if r["qDividir"] == "depende":
        m1c.append("dividir «depende»")
    if falta_matricula:
        m1c.append("falta a matrícula"); m2c.append("falta a matrícula: parte da sua matrícula")
    if r["qCapital"] == "tenho":
        m2c.append("se você tem o capital, compare com a modalidade 3")
    if r["qDividir"] == "depende":
        m2c.append("dividir «depende»")
    if r["qCapital"] in ("em parte", "não", "não sei"):
        m3c.append(f"capital «{r['qCapital']}»" + (" e limite de perda em branco" if not r["limite7"] else "") + ": começa pelo Pilar 7")
    elif not r["limite7"]:
        m3c.append("limite de perda em branco: começa pelo Pilar 7")
    if r["qConduzir"] in ("com ajuda contratada", "não"):
        m3c.append(f"«{r['qConduzir']}»: vai contratar quem conduza")
    if red:
        m1c.append(f"a 6B deu {r['veredito6B']}: a conta vem antes")
        m2c.append(f"a 6B deu {r['veredito6B']}: nenhum investidor lê só a área, lê a conta")
        m3c.append(f"a 6B deu {r['veredito6B']}")
    st = lambda b, cnd: "não encaixa agora" if b else ("encaixa com condição" if cnd else "encaixa")
    return {1: (st(m1b, m1c), m1b + m1c), 2: (st(m2b, m2c), m2b + m2c), 3: (st(m3b, m3c), m3b + m3c)}


ENC = encaixe(R)
assert ENC[1] == ("encaixa com condição", ["infraestrutura «em parte»", "dividir «depende»", "a 6B deu Redesenhar: a conta vem antes"])
assert ENC[2] == ("encaixa com condição", ["dividir «depende»", "a 6B deu Redesenhar: nenhum investidor lê só a área, lê a conta"])
assert ENC[3] == ("encaixa com condição", ["capital «não sei» e limite de perda em branco: começa pelo Pilar 7",
                                           "«com ajuda contratada»: vai contratar quem conduza", "a 6B deu Redesenhar"])
assert all(s == "encaixa com condição" for s, _ in ENC.values())          # nenhuma encaixa sem condição; a comum é a conta
# bordas do plano (6.9)
_b = dict(R, situacao="ideia"); assert encaixe(_b)[1][0] == encaixe(_b)[2][0] == "não encaixa agora"
_b = dict(R, qInfra="não"); assert encaixe(_b)[1][0] == "não encaixa agora" and encaixe(_b)[2][0] != "não encaixa agora"
_b = dict(R, qDividir="não"); assert encaixe(_b)[1][0] == encaixe(_b)[2][0] == "não encaixa agora" and encaixe(_b)[3][0] != "não encaixa agora"
_b = dict(R, qCapital="tenho"); assert "se você tem o capital, compare com a modalidade 3" in encaixe(_b)[2][1]

# ---------------------------------------------------------------- 6.2.4 perguntas automáticas e 7.7 as perguntas dela
PERG_ZION_MARCADAS = ["Pelo que vocês viram do meu terreno, quais modalidades fazem sentido?",
                      "Sobre qual número da conta a divisão é feita?",
                      "Quem cobre o primeiro ano, enquanto a operação ainda não paga o custo?"]
PERG_ADV_MARCADAS = ["SCP ou SPE: qual é a mais simples que resolve o meu risco real, e por quê?",
                     "De quem são as cabanas construídas na minha área, e o que acontece com elas no fim?",
                     "O que acontece se o projeto não sair do papel?"]


def automaticas(r):
    z, a = [], []
    if r["areaEntra"] == "nao_sei":
        a.append("Qual instrumento mantém a área na minha matrícula nesta modalidade?")
    if r["condicaoArea"] == "condicao" and r["areaEntra"] == "capital":
        a.append("Eu quero que a área continue minha, mas marquei que ela entra no capital. Existe outro jeito, nesta modalidade?")
    if r["opera"] in ("depende_do_caso", "nao_sei"):
        z.append("Quem opera no meu caso, e como essa pessoa é paga?")
    if r["veredito6B"] in ("Redesenhar", "Pausar"):
        z.append("Com a minha conta em Redesenhar, faz sentido conversar agora ou depois dos redesenhos?")
    if r["garantia7"] in ("terreno", "ambos"):
        a.append("Posso dar a área em garantia enquanto ela está no projeto?")
    return z, a


AUTO_Z, AUTO_A = automaticas(R)
assert AUTO_Z == ["Quem opera no meu caso, e como essa pessoa é paga?", "Com a minha conta em Redesenhar, faz sentido conversar agora ou depois dos redesenhos?"]
assert AUTO_A == ["Qual instrumento mantém a área na minha matrícula nesta modalidade?"]
assert len(PERG_ZION_MARCADAS + AUTO_Z) >= 3 and len(PERG_ADV_MARCADAS + AUTO_A) >= 3
CONVERSA = [it for n, it, _, l, _, _ in QUADRO if l == "a_definir"]
assert len(CONVERSA) == 8
PERG_CONTADOR = "Se eu entrar numa sociedade (SCP ou SPE) com a minha área, como eu recebo e qual imposto incide no meu caso?"


# ---------------------------------------------------------------- 6.4 alertas na ordem
def alertas(r, sem_6a_6b=False, dif_capex=0.0, existe=False):
    a = []
    if r["veredito6B"] in ("Redesenhar", "Pausar"): a.append("T1")
    if r["condicaoArea"] == "condicao" and r["areaEntra"] == "capital": a.append("A2")
    if FALTA_CRITICO: a.append("D1")
    if sem_6a_6b: a.append("T2")
    if r["socio7"] == "nao" and r["preferida"] in (1, 2): a.append("S1")
    if r["preferida"] == 1 and r["qInfra"] == "não": a.append("M1")
    if r["preferida"] == 3 and not r["limite7"]: a.append("M3")
    if r["situacao"] == "ideia" and r["preferida"] in (1, 2): a.append("I1")
    if r["garantia7"] in ("terreno", "ambos"): a.append("G1")
    if r["areaEntra"] == "nao_sei": a.append("A1")
    if abs(dif_capex) > 0.01: a.append("Q1")
    if r["opera"] in ("depende_do_caso", "nao_sei"): a.append("O1")
    if r["situacao"] == "opero" and not existe: a.append("P1")
    return a + ["INFO"]


ALERTAS = alertas(R, dif_capex=DIF_CAPEX)
assert ALERTAS == ["T1", "S1", "A1", "O1", "INFO"]

# ---------------------------------------------------------------- 6.5 ação de 30 dias
if FALTA_CRITICO:
    ORDEM_ACAO = 1
elif R["cadastro"] != "feito":
    ORDEM_ACAO = 2
else:
    ORDEM_ACAO = 3
ACAO = ("Cadastrar o terreno no banco de áreas da Zion, anexando o Dossiê e a página 7A, e levar junto os três redesenhos da 6B "
        "quando ficarem prontos.")
PRAZO = HOJE + timedelta(days=30)
VERIFICACAO = "o cadastro enviado, com a data, e o PDF da 7A anexado"
assert ORDEM_ACAO == 2 and PRAZO == date(2026, 12, 28) and PRAZO == R["dataPlanejada"] and PRAZO == PRAZO6B


# ---------------------------------------------------------------- formatação
def brl(v, casas=0):
    neg = v < 0
    s = f"{abs(v):,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return ("−R$ " if neg else "R$ ") + s


def num(v, casas=0):
    if v is None:
        return ""
    neg = v < 0
    casas = 2 if casas is None else casas
    s = f"{abs(v):,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return ("−" if neg else "") + s


def dec(v, casas=1):
    return f"{v:.{casas}f}".replace(".", ",")


def data(d):
    return d.strftime("%d/%m/%Y")


if __name__ == "__main__":
    print("Marina · 7A conferida com o PLANO.md, seção 7 (7.1 a 7.7) e E3, e com os casos da 6A e da 6B")
    print("somas: Marina", SOMA_VOCE, "Zion", SOMA_ZION, "a definir", SOMA_DEF_SEM, "/", round(SOMA_DEF, 2), "em aberto", N_A_DEFINIR)
    print("total sem giro", TOTAL_SEM_GIRO, "= CAPEX", CAPEX, "· com giro", round(TOTAL_COM_GIRO, 2), "= investimento 6B", round(INVEST, 2))
    print("encaixe", {k: v[0] for k, v in ENC.items()}, "· documentos", (N_TENHO, N_FALTA, N_NA), "· alertas", ALERTAS)
    print("ação ordem", ORDEM_ACAO, "prazo", data(PRAZO), "· E3", E3_VOCE, E3_ZION, E3_DEF)
