/* Trilha 1 · Pilar 7 · Aprofundamento 7A · Parcerias com a Zion
   Ficha "Faça agora · A sua parceria" (página 7A do Dossiê de Desenvolvimento, irmã da página 7).
   Lógica pura, sem DOM: roda no navegador (window.ZPARC) e no Node (testes).
   Regra: toda regra, soma, alerta e texto de leitura que a ficha mostra sai daqui, para ser testado.
   Fonte das regras: producao/trilha1-aprofundamento/03-parcerias/PLANO.md, seções 6 e 7.
   Proibições (PLANO 6.0): a ficha nunca escolhe a modalidade, nunca sugere sociedade em conta de participação
   ou sociedade de propósito específico, nunca calcula percentual, participação ou divisão, nunca divide a soma
   de um lado pelo total, nunca insere valor de referência e nunca lê participacao_ilustrativa da página 7.
   "Não sei" e "a definir" são estados explícitos, nunca zero escondido nem lado escolhido pela ficha. */
(function (raiz) {
  "use strict";

  /* ------------------------------------------------------------------
     1. Leitura e formatação pt-BR (as mesmas regras das fichas 6A e 6B)
     ------------------------------------------------------------------ */
  var NS = "nao_sei";
  function falta(v) {
    if (v === undefined || v === null) return true;
    if (v === NS) return true;
    if (typeof v === "string") return v.trim() === "" || v.trim().toLowerCase() === NS;
    if (Array.isArray(v)) return v.length === 0;
    if (typeof v === "number") return !Number.isFinite(v);
    return false;
  }
  function paraNumero(v) {
    if (falta(v)) return null;
    if (typeof v === "number") return Number.isFinite(v) ? v : null;
    if (typeof v !== "string") return null;
    var s = v.replace(/R\$|\s/g, "");
    if (s === "") return null;
    if (s.indexOf(",") >= 0) s = s.replace(/\./g, "").replace(",", ".");
    else { var pontos = (s.match(/\./g) || []).length; if (pontos > 1 || /^-?\d{1,3}\.\d{3}$/.test(s)) s = s.replace(/\./g, ""); }
    if (!/^-?\d+(\.\d+)?$/.test(s)) return null;
    var n = Number(s);
    return Number.isFinite(n) ? n : null;
  }
  function arred(x, casas) {
    if (casas === undefined) casas = 2;
    var f = Math.pow(10, casas); var y = Number((Math.abs(x) * f).toPrecision(12));
    var i = Math.floor(y); var d = y - i;
    if (Math.abs(d - 0.5) < 1e-7) i += 1; else i = Math.round(y);
    var r = i / f; var res = x < 0 ? -r : r; return Object.is(res, -0) ? 0 : res;
  }
  function agrupar(i) { return i.replace(/\B(?=(\d{3})+(?!\d))/g, "."); }
  function fmtNum(x, casas) { if (casas === undefined) casas = 2; var r = arred(x, casas); var p = Math.abs(r).toFixed(casas).split("."); return (r < 0 ? "-" : "") + agrupar(p[0]) + (casas > 0 ? "," + p[1] : ""); }
  function ok(x) { return typeof x === "number" && Number.isFinite(x); }
  function brl(x) { if (!ok(x)) return "em branco"; var r = arred(x, 2); return (r < 0 ? "-" : "") + "R$ " + fmtNum(Math.abs(r), 2); }
  function fmtAnos(v) { return ok(v) ? fmtNum(v, 1) + " anos" : "em branco"; }
  function juntar(itens) { if (!itens.length) return ""; if (itens.length === 1) return itens[0]; return itens.slice(0, -1).join(", ") + " e " + itens[itens.length - 1]; }
  function txt(v) { return typeof v === "string" ? v.trim() : ""; }
  function inteiro(v) { var n = paraNumero(v); return n !== null && Math.floor(n) === n ? n : null; }
  function numTexto(v) { var r = arred(v, 2); return Math.floor(r) === r ? fmtNum(r, 0) : fmtNum(r, 2); }
  function dataOk(iso) { return typeof iso === "string" && /^\d{4}-\d{2}-\d{2}$/.test(iso) && !isNaN(Date.UTC(+iso.slice(0, 4), +iso.slice(5, 7) - 1, +iso.slice(8, 10))); }
  function diaUTC(iso) { return Date.UTC(+iso.slice(0, 4), +iso.slice(5, 7) - 1, +iso.slice(8, 10)); }
  function diasEntre(de, ate) { if (!dataOk(de) || !dataOk(ate)) return null; return Math.round((diaUTC(ate) - diaUTC(de)) / 86400000); }
  function somaDias(iso, n) { var d = new Date(diaUTC(iso) + n * 86400000); return d.toISOString().slice(0, 10); }
  function dataBR(iso) { return dataOk(iso) ? iso.split("-").reverse().join("/") : ""; }
  function clone(x) { return JSON.parse(JSON.stringify(x)); }
  function centavos(v) { return Math.round(v * 100); }
  function lista(v) { return Array.isArray(v) ? v : []; }

  /* ------------------------------------------------------------------
     2. Dados da ficha (perguntas, opções, modalidades, itens, documentos)
     ------------------------------------------------------------------ */
  var SITUACOES = [
    { v: "terreno", r: "Tenho um terreno e ainda não hospedo ninguém" },
    { v: "ideia", r: "Tenho uma ideia, ou o capital, e ainda não tenho o terreno" },
    { v: "opero", r: "Já opero uma hospedagem e quero crescer" },
  ];
  var DIAG = [
    { id: "d1", p: "Você já cadastrou o terreno no banco de áreas da Zion?", op: [{ v: "sim", r: "Sim" }, { v: "nao", r: "Não" }, { v: NS, r: "Não sei" }] },
    { id: "d2", p: "Você tem a matrícula atualizada?", op: [{ v: "sim", r: "Sim" }, { v: "nao", r: "Não" }] },
    { id: "d3", p: "Você já falou com um advogado sobre o projeto?", op: [{ v: "sim", r: "Sim" }, { v: "nao", r: "Não" }] },
    { id: "d4", p: "A 6B está feita?", op: [{ v: "sim", r: "Sim" }, { v: "nao", r: "Não" }] },
  ];
  var VEREDITOS = ["Avançar", "Testar", "Ajustar", "Pausar", "Redesenhar"];
  var VEREDITO_NAO_FIZ = "nao_fiz";
  var NOME_V6 = { avancar: "Avançar", testar: "Testar", ajustar: "Ajustar", pausar: "Pausar" };
  var DECISOES7 = { avancar: "Avançar", ajustar: "Ajustar", parar: "Parar" };
  var SOCIO7 = { nao: "Não preciso de sócio agora", dinheiro: "O que traz dinheiro", opera: "O que opera", portas: "O que abre portas" };
  var GARANTIA7 = { nenhum: "Nem o terreno em garantia, nem aval pessoal", terreno: "O terreno em garantia, sem aval pessoal", ambos: "O terreno em garantia e aval pessoal, se for preciso" };
  var CAMINHO7 = { sozinho: "1 · Fazer sozinho, com o Dossiê como régua", banco: "2 · Levar a um banco ou a um investidor", zion: "3 · Conversar com a Zion" };

  /* Tela 2 · O que você quer resolver (lista fixa a partir do Volume 04 · Estratégia, cap. 10, citado no D06) */
  var QUER_RESOLVER = [
    { v: "renda", r: "Renda mensal" }, { v: "valor_unico", r: "Um valor de uma vez" }, { v: "filhos", r: "Deixar para os filhos" },
    { v: "terra_produzindo", r: "Ver a terra produzindo" }, { v: "morar_ao_lado", r: "Continuar morando ao lado" }, { v: "outro", r: "Outro" },
  ];
  var CONDICAO_AREA = [{ v: "condicao", r: "«A área continua minha» é condição" }, { v: "nao_condicao", r: "Não é condição" }, { v: NS, r: "Não sei" }];
  var DEDICACAO = [{ v: "operar", r: "Quero operar no dia a dia" }, { v: "acompanhar", r: "Quero acompanhar sem operar todo dia" }, { v: "nao_envolver", r: "Não quero me envolver na operação" }, { v: NS, r: "Não sei" }];

  /* Tela 3 · As cinco perguntas de encaixe */
  var Q_INFRA = [{ v: "sim", r: "Sim" }, { v: "parte", r: "Em parte" }, { v: "nao", r: "Não" }, { v: NS, r: "Não sei" }];
  var Q_INFRA_EXISTE = [{ v: "energia", r: "Energia" }, { v: "agua", r: "Água" }, { v: "acesso", r: "Acesso por estrada" }, { v: "internet", r: "Internet" }, { v: "construcao", r: "Construção existente" }, { v: "nada", r: "Nada disso ainda" }];
  var Q_CAPITAL = [{ v: "tenho", r: "Tenho" }, { v: "parte", r: "Em parte" }, { v: "nao", r: "Não" }, { v: NS, r: "Não sei" }];
  var Q_DIVIDIR = [{ v: "sim", r: "Sim" }, { v: "depende", r: "Depende" }, { v: "nao", r: "Não" }];
  var Q_CONDUZIR = [{ v: "sim", r: "Sim" }, { v: "ajuda", r: "Com ajuda contratada" }, { v: "nao", r: "Não" }];
  var PERGUNTAS_ENCAIXE = [
    { id: "qInfra", p: "Consigo entrar com a infraestrutura da unidade (deck, luz, água, internet, fossa, mobília)", op: Q_INFRA },
    { id: "qCapital", p: "Tenho capital próprio, ou um investidor meu, para a obra", op: Q_CAPITAL },
    { id: "qDividir", p: "Aceito dividir resultado e decisões com um sócio", op: Q_DIVIDIR },
    { id: "qConduzir", p: "Quero conduzir a obra e a operação, com o método do curso", op: Q_CONDUZIR },
  ];

  /* As três modalidades com que a Zion trabalha (decisão de Bruno de 28/11; modalidade 1 também no roteiro de parceria) */
  var MODALIDADES = [
    { m: 1, nome: "Modalidade 1 · A Zion como parceira", curto: "A Zion como parceira",
      voce: "Você entra com a área e a infraestrutura da unidade: deck, luz, água, internet, fossa e mobília.",
      outro: "A Zion entra com as cabanas, a marca e a reputação, o sistema e a gestão das reservas e a formação da equipe.",
      opera: "Quem opera depende do caso: você ou alguém contratado por você; ou um gerente local contratado e formado pela Zion.",
      socia: "A Zion é sócia: é uma sociedade, a definir com advogado e contador. As seis perguntas do Pilar 7 valem." },
    { m: 2, nome: "Modalidade 2 · Investidor, Zion e você", curto: "Investidor, Zion e você",
      voce: "A partir da sua matrícula, você entra com a área.",
      outro: "A Zion avalia buscar investimento para estruturar o projeto na sua área. O papel de cada um sai da análise.",
      opera: "Quem opera depende do caso.",
      socia: "Investidor, Zion e você, numa sociedade a definir com advogado e contador. Não é oferta de investimento." },
    { m: 3, nome: "Modalidade 3 · Você e um investidor, com o método", curto: "Você e um investidor, com o método",
      voce: "Você faz com um investidor seu, seguindo as instruções da Zion, que são o próprio curso e a plataforma.",
      outro: "As estruturas podem vir da loja da Zion, como de qualquer fornecedor, com três cotações (6A).",
      opera: "Quem opera é você ou quem você contratar.",
      socia: "A Zion não é sócia. O limite de perda e o mapa das fontes do Pilar 7 mandam." },
  ];
  var STATUS_ENCAIXE = { encaixa: "encaixa", condicao: "encaixa com condição", nao: "não encaixa agora" };

  /* Os lados do quadro «quem entra com o quê» */
  var LADOS = ["voce", "zion", "investidor", "a_definir", "existe", "nao_se_aplica"];
  function nomeLado(lado, paraOutro) {
    return { voce: paraOutro ? "O dono" : "Você", zion: "Zion", investidor: "Investidor", a_definir: "A definir", existe: "Já existe, sem custo novo", nao_se_aplica: "Não se aplica" }[lado] || "sem lado";
  }
  var ORIGENS = [{ v: "6A", r: "6A" }, { v: "6B", r: "6B" }, { v: "cotacao", r: "Cotação" }, { v: "estimativa", r: "Estimativa" }, { v: "branco", r: "Em branco" }];
  /* Os 18 itens fixos do quadro, com a parte da 6A em que a linha costuma estar (PLANO 6.1, tela 4). */
  var ITENS = [
    { id: 1, nome: "A área (terreno)", parte: "fora da conta, mas não de graça (Pilar 6)", semValor: true, area: true },
    { id: 2, nome: "Deck das unidades", parte: "Parte 3", chave: "parte3" },
    { id: 3, nome: "Luz: rede e ligação das unidades", parte: "Parte 2", chave: "parte2", existe: "energia" },
    { id: 4, nome: "Água e esgoto: poço, reservatório, fossa ou tratamento, ligações", parte: "Parte 2", chave: "parte2", existe: "agua" },
    { id: 5, nome: "Internet", parte: "Parte 2", chave: "parte2", existe: "internet" },
    { id: 6, nome: "Mobília e equipamentos da unidade", parte: "Parte 4", chave: "parte4" },
    { id: 7, nome: "As unidades: cabanas ou estruturas", parte: "Parte 3", chave: "parte3" },
    { id: 8, nome: "Infraestrutura comum: acesso, estacionamento, caminhos, drenagem", parte: "Parte 2", chave: "parte2" },
    { id: 9, nome: "Áreas de apoio e comuns", parte: "Parte 3 e equipamentos do apoio da Parte 4", chave: "parte3" },
    { id: 10, nome: "Projetos, licenças e documentação", parte: "Parte 1", chave: "parte1" },
    { id: 11, nome: "Enxoval, utensílios e suprimentos", parte: "Parte 5", chave: "parte5" },
    { id: 12, nome: "Pré-abertura, sem o treinamento", parte: "Parte 6", chave: "parte6" },
    { id: 13, nome: "Formação da equipe", parte: "Parte 6", chave: "parte6" },
    { id: 14, nome: "Marca e reputação", parte: "sem valor no CAPEX", semValor: true },
    { id: 15, nome: "Sistema e gestão das reservas", parte: "sem valor no CAPEX", semValor: true },
    { id: 16, nome: "Operação do dia a dia", parte: "sem valor no CAPEX; segue «quem opera»", semValor: true, operacao: true },
    { id: 17, nome: "Reserva do imprevisto", parte: "Parte 7", chave: "reserva" },
    { id: 18, nome: "Capital de giro", parte: "da 6B, senão da 6A", chave: "giro" },
  ];
  function item(id) { return ITENS[id - 1]; }

  var OPERA = [
    { v: "eu", r: "Eu mesmo" }, { v: "contratado_por_mim", r: "Alguém contratado por mim" },
    { v: "gerente_zion", r: "Um gerente local contratado e formado pela Zion", so12: true },
    { v: "depende_do_caso", r: "Depende do caso: levo as duas possibilidades", so12: true }, { v: NS, r: "Não sei" },
  ];
  var AREA_ENTRA = [
    { v: "uso", r: "Por contrato de uso: a área segue na minha matrícula" },
    { v: "capital", r: "No capital da sociedade: a área passa à sociedade" },
    { v: NS, r: "Não sei" },
  ];
  var INSTRUMENTO = [{ v: "scp", r: "A sociedade em conta de participação (SCP)" }, { v: "spe", r: "A sociedade de propósito específico (SPE)" }, { v: "duas", r: "As duas" }, { v: NS, r: "Não sei" }];
  var QUER_ESCRITO = [
    { v: "valor_contribuicao", r: "O valor de cada contribuição" }, { v: "quem_decide", r: "Quem decide o quê" }, { v: "como_sai", r: "Como se sai" },
    { v: "nao_sai_papel", r: "O projeto que não sai do papel" }, { v: "prazo", r: "O prazo" }, { v: "cabanas_fim", r: "O que acontece com as cabanas no fim" },
    { v: "area_minha", r: "A área continua minha" }, { v: "garantia", r: "Garantia sobre a área" }, { v: "paga_operacao", r: "Quem paga quem opera" },
    { v: "primeiro_ano", r: "Quem cobre o primeiro ano" },
  ];
  /* Tela 7 · Os 12 documentos para a análise (Pilar 1; Kit do Investidor, pasta 1; Pilar 7, cap. 07) */
  var DOCUMENTOS = [
    { id: 1, v: "matricula", nome: "Matrícula atualizada", quem: "cartório de registro de imóveis", docs1: "matricula" },
    { id: 2, v: "car", nome: "CAR com o mapa", quem: "sistema do Cadastro Ambiental Rural", docs1: "car" },
    { id: 3, v: "zona", nome: "Zona confirmada: permite hospedagem", quem: "prefeitura", docs1: "zoneamento" },
    { id: 4, v: "consulta", nome: "Consulta prévia protocolada", quem: "prefeitura", docs1: "consulta_previa" },
    { id: 5, v: "certidoes", nome: "Certidões do imóvel e do proprietário", quem: "cartórios" },
    { id: 6, v: "imposto_imovel", nome: "ITR e CCIR (rural) ou IPTU (urbano)", quem: "o recibo ou o carnê do imposto do imóvel" },
    { id: 7, v: "fotos", nome: "Fotos do terreno", quem: "você" },
    { id: 8, v: "infra", nome: "O que já existe de infraestrutura (energia, água, acesso, internet), por escrito", quem: "você" },
    { id: 9, v: "topografia", nome: "Levantamento topográfico, se houver", quem: "topógrafo" },
    { id: 10, v: "dossie", nome: "O Dossiê das páginas 0 a 7 em PDF", quem: "você, na pasta Meu Dossiê" },
    { id: 11, v: "paginas6", nome: "A 6A e a 6B em PDF", quem: "você, na pasta Meu Dossiê" },
    { id: 12, v: "laudo", nome: "Laudo de avaliação do terreno", quem: "avaliador, só se for preciso", padraoNA: true },
  ];
  var STATUS_DOC = [{ v: "tenho", r: "Tenho" }, { v: "falta", r: "Falta" }, { v: "nao_se_aplica", r: "Não se aplica" }];
  var PERGUNTAS_ZION = [
    "Pelo que vocês viram do meu terreno, quais modalidades fazem sentido?",
    "Quem opera no meu caso, e como essa pessoa é paga?",
    "O que a análise olha primeiro no meu Dossiê?",
    "Quais itens do quadro ficam com cada lado no meu caso?",
    "Sobre qual número da conta a divisão é feita?",
    "Quem cobre o primeiro ano, enquanto a operação ainda não paga o custo?",
    "Por quanto tempo a área fica comprometida?",
    "O que acontece se o projeto não sair do papel?",
    "Quais são as etapas do desenvolvimento, do alinhamento à abertura?",
    "O que muda se eu já tenho parte da infraestrutura?",
  ];
  var PERGUNTAS_ADVOGADO = [
    "Qual instrumento mantém a área na minha matrícula nesta modalidade?",
    "SCP ou SPE: qual é a mais simples que resolve o meu risco real, e por quê?",
    "Quem decide o quê, e o que eu posso vetar?",
    "Como eu saio, e como os outros saem?",
    "O que acontece se o projeto não sair do papel?",
    "De quem são as cabanas construídas na minha área, e o que acontece com elas no fim?",
    "Qual prazo faz sentido, e o que acontece quando ele termina?",
    "Posso dar a área em garantia enquanto ela está no projeto?",
    "O contrato precisa ser registrado na matrícula?",
    "O que muda se eu morrer ou ficar incapaz?",
    "Como entra o uso da marca de outra empresa no meu terreno?",
    "Que documentos eu preciso ter antes de assinar qualquer coisa?",
  ];
  var PERGUNTA_CONTADOR = "Se eu entrar numa sociedade (SCP ou SPE) com a minha área, como eu recebo e qual imposto incide no meu caso?";
  var AUTO = {
    areaNaoSei: PERGUNTAS_ADVOGADO[0],
    areaCapital: "Eu quero que a área continue minha, mas marquei que ela entra no capital. Existe outro jeito, nesta modalidade?",
    opera: PERGUNTAS_ZION[1],
    redesenhar: "Com a minha conta em Redesenhar, faz sentido conversar agora ou depois dos redesenhos?",
    pausar: "Com a minha conta em Pausar, faz sentido conversar agora ou depois dos redesenhos?",
    garantia: PERGUNTAS_ADVOGADO[7],
  };
  var CADASTRO = [{ v: "feito", r: "Já fiz o cadastro" }, { v: "vou_fazer", r: "Vou fazer, até a data abaixo" }, { v: "nao_agora", r: "Não agora" }];
  var LINK_CADASTRO = "https://airtable.com/appNazhHg9mqWAt9h/pageylHbg89JNYm81/form";
  var ETAPAS = [
    { n: 1, nome: "Seleção pela plataforma: o cadastro no banco de áreas" },
    { n: 2, nome: "Potencial e infraestrutura do terreno" },
    { n: 3, nome: "Alinhamento de perspectiva" },
    { n: 4, nome: "O instrumento jurídico explicado" },
    { n: 5, nome: "A área é sua, e como isso fica escrito" },
    { n: 6, nome: "As etapas do desenvolvimento" },
  ];
  var LIMITES = { dinheiroMax: 100000000, textoMin: 10, textoMax: 300, nomeMin: 2, nomeMax: 60, outroMax: 120, horizonteMax: 50,
    prazoDias: 30, prazoDocDias: 180, perguntaMin: 10, perguntaMax: 200, propriasMax: 3, minPerguntas: 3, minEscrito: 3, contadorMax: 300 };

  function quadroInicial() { return ITENS.map(function (it) { return { id: it.id, lado: it.area ? "voce" : null, valor: "", origem: null, sugerido: false, porPessoa: false }; }); }
  function documentosIniciais() { return DOCUMENTOS.map(function (d) { return { id: d.id, status: d.padraoNA ? "nao_se_aplica" : null, data: "", quem: "", prazo: "" }; }); }
  function estadoInicial(hoje) {
    return {
      nome: "", projeto: "", cidadeUF: "", situacao: null, paraOutro: false, d1: null, d2: null, d3: null, d4: null, turma: "autonomo",
      // leituras das outras páginas (tela 1): nunca gravadas nas chaves de origem
      veredito6B: null, veredito6Pagina: null, investimento: "", investimentoOrigem: "", capex: "", capexOrigem: "", sobraCons: null, giro: null, giroOrigem: "",
      menorAcum: null, voltaEscada: null, criterio6B: "", decisao7: null, socio7: null, limite7: null, garantia7: null, caminho7: null, pedido7: null, criterio7: "",
      docs1: [], unidadesFase: null, unidadesProjeto: null, areaUsavel: null, terreno: null, partes6A: null,
      tem6A: false, tem6B: false, tem6: false, tem7: false, tem5: false, tem1: false, data6A: "", data6B: "", data6: "", data7: "",
      // tela 2
      querResolver: [], querResolverOutro: "", condicaoArea: null, dedicacao: null, horizonteAnos: "",
      // tela 3
      qInfra: null, qInfraExiste: [], qCapital: null, qDividir: null, qConduzir: null, preferida: null, alternativa: null, motivo: "",
      // tela 4 e 5
      quadro: quadroInicial(), opera: null,
      // tela 6
      areaEntra: null, instrumentoEntender: null, querEscrito: [],
      // tela 7
      documentos: documentosIniciais(),
      // tela 8
      perguntasZion: [], perguntasZionProprias: [], perguntasAdvogado: [], perguntasAdvogadoProprias: [], perguntaContador: "",
      // tela 9 e ação
      cadastro: null, dataCadastro: "", dataPlanejada: "",
      acao30: "", acaoEditada: false, prazo: "", verificacao: "", pdfBaixado: false, exemplo: false, hoje: hoje || "",
    };
  }

  /* ------------------------------------------------------------------
     3. Leituras das outras páginas do Dossiê (tolerantes: se falhar, fica vazio)
     ------------------------------------------------------------------ */
  function objetoDe(raw) {
    var d = raw;
    if (typeof raw === "string") { try { d = JSON.parse(raw); } catch (e) { d = null; } }
    return d && typeof d === "object" && !Array.isArray(d) ? d : null;
  }
  function dadosDe(d) { return (d.resumo && typeof d.resumo === "object" && d.resumo.dados && typeof d.resumo.dados === "object" && d.resumo.dados) || (d.dados && typeof d.dados === "object" ? d.dados : null) || {}; }
  function dataDe(d) { var r = d.resumo && typeof d.resumo === "object" ? d.resumo : {}; var s = typeof r.data === "string" ? r.data : typeof d.atualizado === "string" ? d.atualizado.slice(0, 10) : ""; return dataOk(s) ? s : ""; }
  function respostasDe(d) { return d.respostas && typeof d.respostas === "object" && !Array.isArray(d.respostas) ? d.respostas : {}; }
  /** Página 6A (zion-t1-pilar6a): CAPEX, giro, investimento, terreno, unidades e as partes. */
  function lerPagina6A(raw) {
    var d = objetoDe(raw); if (!d) return null;
    var x = dadosDe(d), n = function (k) { return paraNumero(x[k]); };
    var P = { capex: n("capex_fase"), giro: n("giro"), investimento: n("investimento_total"), terreno: n("terreno"), unidades: inteiro(x.unidades), unidadesProjeto: inteiro(x.unidades_projeto),
      partes: { parte1: n("parte1"), parte2: n("parte2"), parte3: n("parte3"), parte4: n("parte4"), parte5: n("parte5"), parte6: n("parte6"), reserva: n("reserva") }, data: dataDe(d) };
    P.temDados = P.capex !== null && P.capex > 0;
    return P;
  }
  /** Página 6B (zion-t1-pilar6b): veredito (o da pessoa, senão o sugerido), o que sobra, investimento refeito, giro. */
  function lerPagina6B(raw) {
    var d = objetoDe(raw); if (!d) return null;
    var x = dadosDe(d), n = function (k) { return paraNumero(x[k]); };
    var vp = VEREDITOS.indexOf(x.veredito_pessoa) >= 0 ? x.veredito_pessoa : null, vs = VEREDITOS.indexOf(x.veredito_sugerido) >= 0 ? x.veredito_sugerido : null;
    var primeiro = function (v) { return Array.isArray(v) ? paraNumero(v[0]) : paraNumero(v); };
    var P = { veredito: vp || vs, vereditoPessoa: vp, vereditoSugerido: vs, sobra: primeiro(x.sobra), investimento: n("investimento_6b"), giro: n("giro_6b"), menorAcum: n("menor_acum"),
      volta: primeiro(x.volta_escada), criterio: txt(x.criterio_parar), data: dataDe(d) };
    P.temDados = P.veredito !== null || P.investimento !== null;
    return P;
  }
  /** Página 6 (zion-t1-pilar6), só quando não há 6B: o veredito e o total. */
  function lerPagina6(raw) {
    var d = objetoDe(raw); if (!d) return null;
    var x = dadosDe(d), r = d.resumo && typeof d.resumo === "object" ? d.resumo : {};
    var k = String(r.v || "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().trim();
    var P = { veredito: NOME_V6[k] || null, total: paraNumero(x.total), data: dataDe(d) };
    P.temDados = P.veredito !== null || P.total !== null;
    return P;
  }
  /** Página 7 (zion-t1-pilar7): decisão, sócio, garantia, caminho, pedido e limite. Lê campo por campo, por nome:
      participacao_ilustrativa nunca é lida (PLANO 6.0.4). */
  function lerPagina7(raw) {
    var d = objetoDe(raw); if (!d) return null;
    var r = respostasDe(d), x = dadosDe(d);
    var em = function (v, mapa) { return typeof v === "string" && Object.prototype.hasOwnProperty.call(mapa, v) ? v : v === NS ? NS : null; };
    var P = { decisao: em(r.decisao, DECISOES7), socio: em(r.socio, SOCIO7), garantia: em(r.garantia, GARANTIA7), caminho: em(x.caminho, CAMINHO7) || em(r.caminho, CAMINHO7),
      pedido: paraNumero(x.pedido), limite: paraNumero(x.limite) !== null ? paraNumero(x.limite) : paraNumero(r.limite), criterio: txt(r.criterio), falta: lista(r.falta).filter(function (v) { return typeof v === "string"; }), data: dataDe(d) };
    if (P.decisao === NS) P.decisao = null;
    P.temDados = P.decisao !== null || P.socio !== null || P.pedido !== null || P.caminho !== null;
    return P;
  }
  /** Página 5 (zion-t1-pilar5): unidades da fase um e do projeto completo, área usável. */
  function lerPagina5(raw) {
    var d = objetoDe(raw); if (!d) return null;
    var x = dadosDe(d), r = respostasDe(d);
    var de = function (k) { return x[k] !== undefined && x[k] !== null ? x[k] : r[k]; };
    var P = { unidadesFase: inteiro(de("unidades_fase1")), unidadesProjeto: inteiro(de("unidades_projeto_completo")), areaUsavel: paraNumero(de("area_usavel")), escopo: lista(de("escopo")) };
    P.temDados = P.unidadesFase !== null || P.areaUsavel !== null;
    return P;
  }
  /** Página 1 (zion-t1-aula1): área da matrícula, preço do terreno, documentos na mão, limite de infraestrutura. */
  function lerPagina1(raw) {
    var d = objetoDe(raw); if (!d) return null;
    var r = respostasDe(d);
    var validos = DOCUMENTOS.filter(function (x) { return x.docs1; }).map(function (x) { return x.docs1; });
    var P = { areaMatricula: paraNumero(r.area_matricula), precoTerreno: paraNumero(r.preco_terreno), documentos: lista(r.documentos).filter(function (v) { return validos.indexOf(v) >= 0; }), limiteInfra: inteiro(r.limite_infra) };
    P.temDados = P.areaMatricula !== null || P.documentos.length > 0 || P.precoTerreno !== null;
    return P;
  }
  function lerMarcoZero(raw) {
    var d = objetoDe(raw); if (!d) return null;
    var s = d.situacao || (d.respostas && d.respostas.situacao) || "";
    return { situacao: SITUACOES.some(function (x) { return x.v === s; }) ? s : null, nome: txt(d.nome || (d.perfil && d.perfil.nome)) };
  }
  /** Preenche só os campos vazios do estado, com a origem. Devolve { campo: origem }. Nunca escolhe modalidade, lado nem instrumento. */
  function aplicarLeituras(E, L) {
    var veio = {};
    if (!E || !L) return veio;
    var vazio = function (v) { return v === null || v === undefined || v === "" || (Array.isArray(v) && v.length === 0); };
    var poe = function (campo, v, origem, comoTexto) { if (v === null || v === undefined || (Array.isArray(v) && !v.length)) return; if (!vazio(E[campo])) return; E[campo] = comoTexto && typeof v === "number" ? numTexto(v) : v; veio[campo] = origem; };
    var A = L.p6a && L.p6a.temDados ? L.p6a : null, B = L.p6b && L.p6b.temDados ? L.p6b : null, P6 = L.p6 && L.p6.temDados ? L.p6 : null;
    var P7 = L.p7 && L.p7.temDados ? L.p7 : null, P5 = L.p5 && L.p5.temDados ? L.p5 : null, P1 = L.p1 && L.p1.temDados ? L.p1 : null;
    E.tem6A = !!A; E.tem6B = !!B; E.tem6 = !!P6; E.tem7 = !!P7; E.tem5 = !!P5; E.tem1 = !!P1;
    if (B) {
      poe("veredito6B", B.veredito, "6B"); poe("investimento", B.investimento, "6B", true); if (veio.investimento) E.investimentoOrigem = "6B";
      poe("sobraCons", B.sobra, "6B"); poe("giro", B.giro, "6B"); if (veio.giro) E.giroOrigem = "6B";
      poe("menorAcum", B.menorAcum, "6B"); poe("voltaEscada", B.volta, "6B"); poe("criterio6B", B.criterio, "6B"); E.data6B = B.data || "";
    }
    if (A) {
      poe("capex", A.capex, "6A", true); if (veio.capex) E.capexOrigem = "6A";
      poe("investimento", A.investimento, "6A", true); if (veio.investimento === "6A") E.investimentoOrigem = "6A";
      poe("giro", A.giro, "6A"); if (veio.giro === "6A") E.giroOrigem = "6A";
      poe("terreno", A.terreno, "6A"); poe("unidadesFase", A.unidades, "6A"); poe("unidadesProjeto", A.unidadesProjeto, "6A");
      if (Object.keys(A.partes).some(function (k) { return A.partes[k] !== null; })) poe("partes6A", A.partes, "6A");
      E.data6A = A.data || "";
    }
    if (P6) {
      poe("veredito6Pagina", P6.veredito, "página 6"); poe("investimento", P6.total, "página 6", true); if (veio.investimento === "página 6") E.investimentoOrigem = "página 6";
      E.data6 = P6.data || "";
    }
    if (P7) {
      poe("decisao7", P7.decisao, "página 7"); poe("socio7", P7.socio, "página 7"); poe("garantia7", P7.garantia, "página 7"); poe("caminho7", P7.caminho, "página 7");
      poe("pedido7", P7.pedido, "página 7"); poe("limite7", P7.limite, "página 7"); poe("criterio7", P7.criterio, "página 7"); E.data7 = P7.data || "";
    }
    if (P5) { poe("unidadesFase", P5.unidadesFase, "página 5"); poe("unidadesProjeto", P5.unidadesProjeto, "página 5"); poe("areaUsavel", P5.areaUsavel, "página 5"); }
    if (P1) {
      poe("docs1", P1.documentos, "página 1"); poe("terreno", P1.precoTerreno, "página 1");
      (E.documentos || []).forEach(function (doc) { var def = DOCUMENTOS[doc.id - 1]; if (def.docs1 && doc.status === null && P1.documentos.indexOf(def.docs1) >= 0) { doc.status = "tenho"; veio["doc" + doc.id] = "página 1"; } });
    }
    if (E.veredito6B === null || E.veredito6B === undefined) E.veredito6B = VEREDITO_NAO_FIZ;
    return veio;
  }

  /* ------------------------------------------------------------------
     4. O encaixe das três modalidades (PLANO 6.2.1). A ficha mostra o encaixe e os motivos; quem escolhe é a pessoa.
     ------------------------------------------------------------------ */
  function vereditoFraco(E) { return E.veredito6B === "Redesenhar" || E.veredito6B === "Pausar" || E.veredito6B === VEREDITO_NAO_FIZ || !E.veredito6B; }
  function textoVeredito(E) { return E.veredito6B === "Redesenhar" || E.veredito6B === "Pausar" ? "A 6B deu " + E.veredito6B : "A 6B não foi feita"; }
  function nomeVeredito(v) { return v === VEREDITO_NAO_FIZ || !v ? "não fiz" : v; }
  function matriculaFalta(E) {
    var d = (E.documentos || [])[0];
    if (d && d.status === "falta") return true;
    if (d && (d.status === "tenho" || d.status === "nao_se_aplica")) return false;
    return E.d2 === "nao";
  }
  function limite7Branco(E) { return paraNumero(E.limite7) === null; }
  function encaixe(E) {
    E = E || {};
    var M = [1, 2, 3].map(function (m) { return { m: m, nome: MODALIDADES[m - 1].nome, bloqueios: [], condicoes: [], notas: [] }; });
    var m1 = M[0], m2 = M[1], m3 = M[2];
    var dividirNao = "É uma sociedade, e você marcou que não aceita dividir resultado e decisões.";
    var dividirDep = "Dividir «depende»: faça as seis perguntas do Pilar 7 antes de dividir.";
    // Modalidade 1 · A Zion como parceira
    if (E.situacao === "ideia") m1.bloqueios.push("Parte da área de um dono: sem o terreno, ela não começa agora.");
    if (E.qInfra === "nao") m1.bloqueios.push("A infraestrutura é a sua parte; sem ela, olhe a modalidade 2.");
    if (E.qDividir === "nao") m1.bloqueios.push(dividirNao);
    if (E.qInfra === "parte") m1.condicoes.push("Infraestrutura «em parte»: o que falta entra na conversa.");
    if (E.qInfra === NS) m1.condicoes.push("Infraestrutura «não sei»: descubra o que você consegue pôr antes da conversa.");
    if (E.qDividir === "depende") m1.condicoes.push(dividirDep);
    if (matriculaFalta(E)) m1.condicoes.push("A matrícula atualizada está faltando: a análise parte dela.");
    if (vereditoFraco(E)) m1.condicoes.push(textoVeredito(E) + ": a conta vem antes.");
    if (E.situacao === "opero") m1.notas.push("A infraestrutura que já existe entra no quadro como «já existe».");
    // Modalidade 2 · Investidor, Zion e você
    if (E.situacao === "ideia") m2.bloqueios.push("Parte da sua matrícula: sem o terreno, ela não começa agora.");
    if (E.qDividir === "nao") m2.bloqueios.push(dividirNao);
    if (matriculaFalta(E)) m2.condicoes.push("Parte da sua matrícula: peça a matrícula atualizada antes da conversa.");
    if (E.qCapital === "tenho") m2.condicoes.push("Se você tem o capital, compare com a modalidade 3.");
    if (E.qDividir === "depende") m2.condicoes.push(dividirDep);
    if (vereditoFraco(E)) m2.condicoes.push(textoVeredito(E) + ": nenhum investidor lê só a área, lê a conta.");
    // Modalidade 3 · Você e um investidor, com o método (nenhum bloqueio)
    var capTxt = { parte: "em parte", nao: "não", nao_sei: "não sei" }[E.qCapital];
    if (capTxt) m3.condicoes.push("Capital «" + capTxt + "»: começa pelo limite de perda e pelas fontes do Pilar 7.");
    if (limite7Branco(E)) m3.condicoes.push("O limite de perda da página 7 está em branco: escreva antes de falar com um investidor.");
    if (E.qConduzir === "ajuda") m3.condicoes.push("«Com ajuda contratada»: você vai contratar quem conduza a obra e a operação.");
    if (E.qConduzir === "nao") m3.condicoes.push("Você não quer conduzir: vai contratar quem conduza a obra e a operação.");
    if (vereditoFraco(E)) m3.condicoes.push(textoVeredito(E) + ": a conta vem antes.");
    M.forEach(function (x) {
      x.status = x.bloqueios.length ? "nao" : x.condicoes.length ? "condicao" : "encaixa";
      x.rotulo = STATUS_ENCAIXE[x.status];
      x.motivos = x.bloqueios.concat(x.condicoes);
    });
    return M;
  }

  /* ------------------------------------------------------------------
     5. O quadro «quem entra com o quê»: lados permitidos, sugestão da modalidade, somas em reais (PLANO 6.2.2 e 6.2.3)
     ------------------------------------------------------------------ */
  function existePermitido(E) { return E.situacao === "opero" || lista(E.qInfraExiste).some(function (v) { return v !== "nada"; }); }
  function ladosPermitidos(E, id) {
    var it = item(id);
    if (!it) return [];
    if (it.area) return ["voce"];
    return LADOS.filter(function (l) {
      if (l === "investidor" && Number(E.preferida) === 1) return false; // modalidade 1: dono e Zion (PLANO 6.0.7)
      if (l === "zion" && Number(E.preferida) === 3) return false; // modalidade 3: a Zion não é sócia (PLANO 6.0.6)
      if (l === "existe" && !existePermitido(E)) return false;
      return true;
    });
  }
  function ladoPermitido(E, id, lado) { return ladosPermitidos(E, id).indexOf(lado) >= 0; }
  function motivoLadoRecusado(E, id, lado) {
    var it = item(id);
    if (!it) return "Item inexistente.";
    if (it.area) return "A área fica sempre do lado " + (E.paraOutro ? "do dono" : "seu") + ": o que muda é como ela entra (tela 6).";
    if (lado === "investidor" && Number(E.preferida) === 1) return "Na modalidade 1, os lados são você e a Zion: não há investidor no quadro.";
    if (lado === "zion" && Number(E.preferida) === 3) return "Na modalidade 3, a Zion não é sócia: a compra na loja da Zion é de fornecedor, não um lado do quadro.";
    if (lado === "existe") return "«Já existe» só vale para quem já opera ou marcou o que já existe no terreno.";
    return "Escolha um dos lados da lista.";
  }
  function quadroDe(E) { if (!Array.isArray(E.quadro) || E.quadro.length !== 18) E.quadro = quadroInicial(); return E.quadro; }
  /** A pessoa escolhe o lado de um item. Recusa o que a modalidade não permite. */
  function setLado(E, id, lado) {
    var Q = quadroDe(E), q = Q[id - 1];
    if (!q) return { ok: false, motivo: "Item inexistente." };
    if (!ladoPermitido(E, id, lado)) return { ok: false, motivo: motivoLadoRecusado(E, id, lado) };
    q.lado = lado; q.porPessoa = true; q.sugerido = false;
    if (lado === "existe" || lado === "nao_se_aplica") { q.valor = ""; q.origem = null; }
    return { ok: true };
  }
  function ladoDoItem16(opera) { return opera === "eu" || opera === "contratado_por_mim" ? "voce" : opera === "gerente_zion" ? "zion" : opera ? "a_definir" : null; }
  function operaPermitida(E, v) { var o = OPERA.find(function (x) { return x.v === v; }); if (!o) return false; return !o.so12 || Number(E.preferida) === 1 || Number(E.preferida) === 2; }
  /** Quem opera (tela 5) sincroniza o lado do item 16. */
  function setOpera(E, v) {
    if (!operaPermitida(E, v)) return { ok: false, motivo: "Na modalidade 3, quem opera é você ou quem você contratar." };
    E.opera = v;
    var q = quadroDe(E)[15], l = ladoDoItem16(v);
    if (!ladoPermitido(E, 16, l)) l = "a_definir";
    q.lado = l; q.porPessoa = true; q.sugerido = false;
    return { ok: true };
  }
  /** A sugestão de cada modalidade (só nomes de lado, nunca valor). */
  function sugestaoModalidade(E, m) {
    var s = {}, ex = lista(E.qInfraExiste), podeExiste = existePermitido(E);
    var op = ladoDoItem16(E.opera); if (!op || (m === 3 && op === "zion")) op = "a_definir";
    for (var id = 1; id <= 18; id++) s[id] = "a_definir";
    s[1] = "voce"; s[16] = op;
    if (m === 1) {
      [2, 3, 4, 5, 6].forEach(function (id) { var it = item(id); s[id] = it.existe && podeExiste && ex.indexOf(it.existe) >= 0 ? "existe" : "voce"; });
      [7, 13, 14, 15].forEach(function (id) { s[id] = "zion"; });
    } else if (m === 3) {
      [13, 14, 15].forEach(function (id) { s[id] = "voce"; });
    }
    return s;
  }
  /** Aplica a sugestão (só ao tocar no botão). Não sobrescreve um lado escolhido pela pessoa sem confirmação. */
  function sugerirQuadro(E, m, opt) {
    opt = opt || {};
    m = Number(m || E.preferida);
    if ([1, 2, 3].indexOf(m) < 0) return { ok: false, conflitos: [], aplicados: [] };
    var s = sugestaoModalidade(E, m), Q = quadroDe(E), conflitos = [], aplicados = [];
    Q.forEach(function (q) {
      var sug = s[q.id];
      if (q.porPessoa && q.lado && q.lado !== sug && !opt.confirmar) { conflitos.push(q.id); return; }
      if (q.porPessoa && q.lado === sug) return;
      q.lado = sug; q.sugerido = q.id !== 1; q.porPessoa = false;
      if (sug === "existe" || sug === "nao_se_aplica") { q.valor = ""; q.origem = null; }
      aplicados.push(q.id);
    });
    return { ok: true, conflitos: conflitos, aplicados: aplicados };
  }
  function valorItem(q) { if (!q || item(q.id).semValor) return null; if (q.origem === "branco") return null; var v = paraNumero(q.valor); return v !== null && v >= 0 && v <= LIMITES.dinheiroMax ? v : null; }
  function erroItem(E, q) {
    var it = item(q.id), nm = "«" + it.nome + "»";
    if (!q.lado) return "Escolha o lado de " + nm + " (vale «a definir»).";
    if (!ladoPermitido(E, q.id, q.lado)) return "Em " + nm + ": " + motivoLadoRecusado(E, q.id, q.lado);
    var temValor = !falta(q.valor);
    if (it.semValor && temValor) return "Em " + nm + ": este item fica sem valor no quadro.";
    if (temValor && (q.lado === "existe" || q.lado === "nao_se_aplica")) return "Em " + nm + ": «" + nomeLado(q.lado) + "» fica sem valor.";
    if (temValor) {
      var v = paraNumero(q.valor);
      if (v === null || v < 0 || v > LIMITES.dinheiroMax) return "Em " + nm + ": o valor vai de R$ 0 a R$ 100 milhões, ou deixe em branco.";
      if (!q.origem || q.origem === "branco") return "Em " + nm + ": diga de onde vem o valor (6A, 6B, cotação ou estimativa).";
    }
    return "";
  }
  /** As somas por lado, só em reais. Nenhuma divisão, nenhum percentual (PLANO 6.0.4). */
  function somas(E) {
    var Q = quadroDe(E), S = { soma: {}, n: {}, semValor: {} };
    LADOS.forEach(function (l) { S.soma[l] = 0; S.n[l] = 0; S.semValor[l] = 0; });
    var c = {}; LADOS.forEach(function (l) { c[l] = 0; });
    var cSem = 0, cADefBase = 0, completo = true;
    Q.forEach(function (q) {
      var it = item(q.id);
      if (q.lado && S.n[q.lado] !== undefined) S.n[q.lado] += 1;
      if (it.area) return; // a área nunca entra na soma
      var v = valorItem(q);
      var precisaValor = !it.semValor && q.lado !== "existe" && q.lado !== "nao_se_aplica";
      if (q.id <= 17 && precisaValor && (v === null || !q.lado)) completo = false;
      if (q.lado && v === null && precisaValor) S.semValor[q.lado] += 1;
      if (v === null || !q.lado || q.lado === "existe" || q.lado === "nao_se_aplica") return;
      c[q.lado] += centavos(v);
      if (q.id <= 17) cSem += centavos(v);
      if (q.lado === "a_definir" && q.id <= 16) cADefBase += centavos(v);
    });
    LADOS.forEach(function (l) { S.soma[l] = c[l] / 100; });
    var v18 = valorItem(Q[17]);
    S.totalSemGiro = cSem / 100;
    S.valorGiro = v18;
    S.totalComGiro = (cSem + (v18 === null || !Q[17].lado || Q[17].lado === "nao_se_aplica" || Q[17].lado === "existe" ? 0 : centavos(v18))) / 100;
    S.aDefinirSemReservaGiro = cADefBase / 100;
    S.completoSemGiro = completo;
    S.nADefinir = S.n.a_definir;
    var capex = paraNumero(E.capex), inv = paraNumero(E.investimento);
    S.difCapex = completo && capex !== null && capex > 0 ? arred(S.totalSemGiro - capex, 2) : null;
    S.bateCapex = S.difCapex === null ? null : Math.abs(S.difCapex) <= 0.01 + 1e-9;
    S.difInvest = completo && v18 !== null && inv !== null && inv > 0 ? arred(S.totalComGiro - inv, 2) : null;
    S.bateInvest = S.difInvest === null ? null : Math.abs(S.difInvest) <= 0.01 + 1e-9;
    S.conversa = Q.filter(function (q) { return q.lado === "a_definir"; }).map(function (q) { return item(q.id).nome; });
    return S;
  }
  function leituraADefinir(n) {
    if (n === 0) return { faixa: "zero", t: "Quadro sem lado em aberto: falta o contrato, com advogado." };
    if (n <= 8) return { faixa: "normal", t: "Normal antes da análise." };
    return { faixa: "muito", t: "Muita coisa em aberto: o alinhamento serve para isso." };
  }
  function leituraVeredito(v) {
    if (v === "Avançar" || v === "Testar" || v === "Ajustar") return "A conta sustenta a conversa, com o que falta escrito.";
    if (v === "Redesenhar" || v === "Pausar") return "A conta vem antes: leve os redesenhos.";
    return "A conta ainda não foi aberta: faça a 6A e a 6B, ou leve a página 6, com a data.";
  }

  /* ------------------------------------------------------------------
     6. Documentos, perguntas e etapa (PLANO 6.2.4 a 6.2.6)
     ------------------------------------------------------------------ */
  function documentos(E, hoje) {
    hoje = hoje || E.hoje;
    var D = E.documentos || [], r = { nTenho: 0, nFalta: 0, nNA: 0, nSem: 0, faltam: [], prazoPassou: [] };
    D.forEach(function (d) {
      var def = DOCUMENTOS[d.id - 1]; if (!def) return;
      if (d.status === "tenho") r.nTenho += 1;
      else if (d.status === "falta") { r.nFalta += 1; r.faltam.push(def.nome); if (dataOk(d.prazo) && dataOk(hoje) && diasEntre(hoje, d.prazo) < 0) r.prazoPassou.push(def.nome); }
      else if (d.status === "nao_se_aplica") r.nNA += 1;
      else r.nSem += 1;
    });
    var st = function (i) { return D[i] ? D[i].status : null; };
    r.faltaCritico = st(0) === "falta" || st(1) === "falta"; // a mesma regra da página 1 (faltaMatCar)
    return r;
  }
  function perguntasAuto(E, S) {
    S = S || somas(E);
    var z = [], a = [];
    if (E.areaEntra === NS) a.push(AUTO.areaNaoSei);
    if (E.condicaoArea === "condicao" && E.areaEntra === "capital") a.push(AUTO.areaCapital);
    if (E.garantia7 === "terreno" || E.garantia7 === "ambos") a.push(AUTO.garantia);
    if (E.opera === "depende_do_caso" || E.opera === NS) z.push(AUTO.opera);
    if (E.veredito6B === "Redesenhar") z.push(AUTO.redesenhar);
    if (E.veredito6B === "Pausar") z.push(AUTO.pausar);
    return { zion: z, advogado: a, conversa: S.conversa };
  }
  function proprias(v) { return lista(v).map(txt).filter(function (x) { return x !== ""; }); }
  /** As perguntas da página: as marcadas, as próprias e as que vieram das respostas, sem repetir. */
  function perguntas(E, S) {
    var auto = perguntasAuto(E, S);
    var monta = function (base, idx, props, autos) {
      var out = [], vistos = {};
      var add = function (t, origem) { if (!t || vistos[t]) return; vistos[t] = 1; out.push({ t: t, origem: origem }); };
      lista(idx).slice().sort(function (x, y) { return x - y; }).forEach(function (i) { add(base[i], "marcada"); });
      proprias(props).forEach(function (t) { add(t, "propria"); });
      autos.forEach(function (t) { add(t, "auto"); });
      return out;
    };
    var Z = monta(PERGUNTAS_ZION, E.perguntasZion, E.perguntasZionProprias, auto.zion);
    var A = monta(PERGUNTAS_ADVOGADO, E.perguntasAdvogado, E.perguntasAdvogadoProprias, auto.advogado);
    return { zion: Z, advogado: A, contador: txt(E.perguntaContador), conversa: auto.conversa, nZion: Z.length, nAdvogado: A.length };
  }
  function etapaAtual(E) { return E.cadastro === "feito" ? 2 : 1; }

  /* ------------------------------------------------------------------
     7. Cálculo completo, alertas (PLANO 6.4), ação (6.5) e significado
     ------------------------------------------------------------------ */
  function calcular(E, hoje) {
    E = E || {}; hoje = hoje || E.hoje;
    var S = somas(E);
    return { encaixe: encaixe(E), somas: S, docs: documentos(E, hoje), perguntas: perguntas(E, S), etapa: etapaAtual(E), leituraADefinir: leituraADefinir(S.nADefinir), leituraVeredito: leituraVeredito(E.veredito6B) };
  }
  var ORDEM_ALERTAS = ["T1", "A2", "D1", "T2", "S1", "M1", "M3", "I1", "G1", "A1", "Q1", "O1", "P1"];
  var INFO = { id: "INFO", tipo: "info", tit: "A Zion avalia cada caso",
    txt: "A Zion avalia cada caso. Não é oferta de investimento nem promessa de parceria, investimento, renda ou aprovação. O modelo de cada caso é definido com advogado e contador.",
    naoEnvia: "Esta ficha não envia nada: o PDF fica só com você.", fonte: "decisão de Bruno; Pilar 7" };
  function alertas(E, C) {
    C = C || calcular(E);
    var L = [], S = C.somas, pref = Number(E.preferida);
    var add = function (id, tipo, tit, t, fonte) { L.push({ id: id, tipo: tipo, tit: tit, txt: t, fonte: fonte }); };
    if (E.veredito6B === "Redesenhar" || E.veredito6B === "Pausar") add("T1", "critico", "A conta vem antes", "Uma parceria não conserta uma conta que não fecha. O dinheiro muda de quem é o risco. Não muda a conta. Leve os redesenhos da 6B junto com esta página.", "Pilar 7, cap. 00; 6B");
    if (E.condicaoArea === "condicao" && E.areaEntra === "capital") add("A2", "critico", "A área no capital da sociedade", "Você quer que a área continue sua, mas marcou que ela entra no capital da sociedade. Integralizar é transferir a área à sociedade. Leve isso ao advogado antes de qualquer conversa de valor. O modelo de cada caso é definido com advogado e contador.", "Volume 04 · Estratégia, cap. 10, citado no D06");
    if (C.docs.faltaCritico) add("D1", "critico", "Matrícula e CAR", "A análise parte da matrícula. Peça a matrícula atualizada no cartório e o CAR antes do cadastro.", "decisão de Bruno (modalidade 2); Pilar 1");
    if (!E.tem6B && !E.tem6A) add("T2", "atencao", "Sem a 6A e a 6B", "A análise começa pela conta. Faça a 6A e a 6B, ou leve a página 6, com a data.", "guia de coerência 5.1; Kit do Investidor");
    if (E.socio7 === "nao" && (pref === 1 || pref === 2)) add("S1", "atencao", "Dinheiro ou sócio", "Na página 7 você escreveu que não precisa de sócio. Nas modalidades 1 e 2, a Zion (e, na 2, um investidor) entram numa sociedade com você. Faça as seis perguntas antes de dividir.", "Pilar 7 (seis perguntas)");
    if (pref === 1 && E.qInfra === "nao") add("M1", "atencao", "Modalidade 1 sem infraestrutura", "Na modalidade 1, a infraestrutura é a sua parte. Sem ela, olhe a modalidade 2.", "decisão de Bruno; roteiro de parceria");
    if (pref === 3 && limite7Branco(E)) add("M3", "atencao", "Limite de perda em branco", "Fazer com um investidor seu começa pelo seu limite de perda (Pilar 7).", "Pilar 7");
    if (E.situacao === "ideia" && (pref === 1 || pref === 2)) add("I1", "atencao", "Sem terreno", "As modalidades 1 e 2 partem da área de um dono. Sem terreno, leia terrenos com o Pilar 1, ou veja a 3 do lado de quem traz o capital.", "decisão de Bruno; Pilar 1");
    if (E.garantia7 === "terreno" || E.garantia7 === "ambos") add("G1", "atencao", "Garantia sobre a área", "Duas fontes podem pedir o mesmo terreno. Pergunte ao advogado se a área pode ser garantia enquanto está no projeto.", "Pilar 7 (garantia)");
    if (E.areaEntra === NS) add("A1", "ns", "Como a área entra", "Como a área entra virou pergunta ao advogado.", "decisão de Bruno");
    if (S.bateCapex === false) add("Q1", "atencao", "O quadro não bate com a 6A", "O quadro não bate com a sua 6A: diferença de " + brl(S.difCapex) + ". Confira se alguma linha ficou de fora ou entrou duas vezes.", "6A");
    if (E.opera === "depende_do_caso" || E.opera === NS) add("O1", "ns", "Quem opera", "Quem opera é a primeira pergunta de qualquer banco ou investidor. Ela foi para o alinhamento.", "Pilar 7");
    if (E.situacao === "opero" && !quadroDe(E).some(function (q) { return q.lado === "existe"; })) add("P1", "atencao", "O que já existe", "Você já opera: marque no quadro o que já existe. A conta da parceria é a da ampliação.", "roteiro de parceria; 6B (ampliação)");
    return L.sort(function (a, b) { return ORDEM_ALERTAS.indexOf(a.id) - ORDEM_ALERTAS.indexOf(b.id); });
  }
  function tresPrimeiros(L) { return L.slice(0, 3); }
  var ACOES = {
    1: { acao: "Pedir a matrícula atualizada no cartório de registro de imóveis e o CAR.", verificacao: "Os dois documentos, com data." },
    2: { acao: "Cadastrar o terreno no banco de áreas da Zion, anexando o Dossiê e a página 7A.", verificacao: "O cadastro enviado, com a data, e o PDF da 7A anexado." },
    3: { acao: "Rodar a 6B com três redesenhos, uma alavanca por vez, e levar as versões à conversa.", verificacao: "As três versões da 6B salvas, com data." },
    4: { acao: "Marcar uma conversa com um advogado e levar a lista de perguntas da 7A.", verificacao: "As respostas escritas, com a data e o nome de quem respondeu." },
    5: { acao: "Pedir os documentos que faltam, começando pelos de prazo mais curto.", verificacao: "A lista com as datas de pedido e de chegada." },
    6: { acao: "Montar a pasta da análise, com as subpastas do terreno e da conta, como no Kit do Investidor.", verificacao: "A pasta com as subpastas e a data de cada documento." },
  };
  var VERIFICACOES = [1, 2, 3, 4, 5, 6].map(function (k) { return ACOES[k].verificacao; });
  function acaoSugerida(E, C) {
    C = C || calcular(E);
    var pega = function (n, extra) { var a = ACOES[n]; return { ordem: n, acao: extra ? a.acao.replace(/\.$/, "") + extra : a.acao, verificacao: a.verificacao }; };
    var fraco = E.veredito6B === "Redesenhar" || E.veredito6B === "Pausar";
    if (C.docs.faltaCritico) return pega(1);
    if (E.cadastro !== "feito") return pega(2, fraco ? ", e levar junto os três redesenhos da 6B quando ficarem prontos." : null);
    if (fraco) return pega(3);
    if (E.areaEntra === NS || (E.condicaoArea === "condicao" && E.areaEntra === "capital")) return pega(4);
    if (C.docs.nFalta > 0) return pega(5);
    return pega(6);
  }
  function significado(E, C) {
    C = C || calcular(E);
    var m = [1, 2, 3].indexOf(Number(E.preferida)) >= 0 ? "a modalidade " + E.preferida : "a modalidade que você escolher";
    var n = C.somas.nADefinir, f = C.docs.nFalta;
    return "Você leva à análise " + m + ", com " + n + (n === 1 ? " item em aberto e " : " itens em aberto e ") + f + (f === 1 ? " documento faltando" : " documentos faltando") + ". A divisão, o instrumento e os contratos saem depois da análise.";
  }
  function proximaEtapa(E) {
    if (E && E.turma === "acompanhamento") return "Leve as páginas 7 e 7A ao encontro do Pilar 7; cadastre o terreno depois do comentário da equipe.";
    return "Salve o PDF na pasta Meu Dossiê, cadastre o terreno no banco de áreas da Zion e leve as perguntas ao advogado.";
  }
  var PROXIMOS = [
    "Salve o PDF da página 7A na pasta Meu Dossiê, ao lado da página 7.",
    "Cadastre o terreno no banco de áreas da Zion (o mesmo link do Pilar 7 e do Kit do Investidor), anexando o Dossiê e a 7A.",
    "Advogado: leve o anexo «Perguntas para o advogado». Contador: a pergunta do checklist. Nada assinado antes.",
    "Se a 6B deu Redesenhar ou Testar: os redesenhos da 6B e os 90 dias do Pilar 7 vêm junto («Dias 61 a 90 · Decidir: refaz a página 6 com os números cotados»).",
    "Se o caminho mudou: refaça a página 7 (resposta «O meu caminho»).",
  ];

  /* ------------------------------------------------------------------
     8. Validação de cada tela (bloqueia o Avançar) e critério de conclusão (PLANO 6.6)
     ------------------------------------------------------------------ */
  var TELAS = ["abertura", "parte", "resolver", "modalidades", "quadro", "opera", "sociedade", "documentos", "perguntas", "proximo", "resultado", "acao"];
  var NOMES_TELAS = ["Abertura", "De onde você parte", "O que você quer resolver", "As três modalidades", "Quem entra com o quê", "Quem opera", "A sociedade e a área", "O que levar para a análise", "As suas perguntas", "O próximo passo", "Resultado", "Ação de 30 dias e PDF"];
  function noIntervalo(iso, hoje, ate) { if (!dataOk(iso) || !dataOk(hoje)) return false; var d = diasEntre(hoje, iso); return d >= 0 && d <= ate; }
  function prazoOk(prazo, hoje) { return noIntervalo(prazo, hoje, LIMITES.prazoDias); }
  function naoFutura(iso, hoje) { return dataOk(iso) && (!dataOk(hoje) || diasEntre(iso, hoje) >= 0); }
  function dinheiroOuVazio(v) { if (falta(v)) return true; var n = paraNumero(v); return n !== null && n >= 0 && n <= LIMITES.dinheiroMax; }
  function erroDocumento(d, hoje) {
    var def = DOCUMENTOS[d.id - 1], nm = "«" + def.nome + "»";
    if (!d.status) return "Diga se você tem " + nm + ", se falta ou se não se aplica.";
    if (d.status === "tenho" && !dataOk(d.data)) return "Escreva a data de " + nm + ".";
    if (d.status === "tenho" && !naoFutura(d.data, hoje)) return "A data de " + nm + " não pode ser no futuro.";
    if (d.status === "falta") {
      var q = txt(d.quem); if (q.length < LIMITES.nomeMin || q.length > LIMITES.nomeMax) return "Em " + nm + ": escreva com quem fica o pedido (2 a 60 letras).";
      if (!dataOk(d.prazo)) return "Em " + nm + ": escreva o prazo.";
      if (dataOk(hoje) && diasEntre(hoje, d.prazo) < 0) return "O prazo de " + nm + " passou: escreva um novo prazo (de hoje até 180 dias).";
      if (!noIntervalo(d.prazo, hoje, LIMITES.prazoDocDias)) return "Em " + nm + ": o prazo vai de hoje até 180 dias.";
    }
    return "";
  }
  function erroPropria(lst, quem) {
    var p = proprias(lst);
    if (p.length > LIMITES.propriasMax) return "São até 3 perguntas próprias " + quem + ".";
    for (var i = 0; i < p.length; i++) if (p[i].length < LIMITES.perguntaMin || p[i].length > LIMITES.perguntaMax) return "Cada pergunta própria " + quem + " vai de 10 a 200 letras.";
    return "";
  }
  function validarTela(tela, E, hoje) {
    E = E || {}; hoje = hoje || E.hoje;
    var i;
    if (tela === "abertura") {
      var nm = txt(E.nome), pj = txt(E.projeto), cid = txt(E.cidadeUF);
      if (nm && (nm.length < 2 || nm.length > 60)) return "O nome vai de 2 a 60 letras (ou deixe em branco).";
      if (pj.length < 2 || pj.length > 60) return "Dê um nome ao projeto (2 a 60 letras).";
      if (cid && (cid.length < 2 || cid.length > 60)) return "A cidade vai de 2 a 60 letras (ou deixe em branco).";
      if (!E.situacao) return "Escolha a frase que descreve a sua situação.";
      for (i = 0; i < DIAG.length; i++) if (!E[DIAG[i].id]) return "Responda às quatro perguntas do diagnóstico.";
      return "";
    }
    if (tela === "parte") {
      if (!(VEREDITOS.indexOf(E.veredito6B) >= 0 || E.veredito6B === VEREDITO_NAO_FIZ)) return "Diga o veredito da sua 6B, ou marque «não fiz».";
      if (!dinheiroOuVazio(E.investimento)) return "O investimento vai de R$ 0 a R$ 100 milhões, ou toque em Não sei.";
      if (!dinheiroOuVazio(E.capex)) return "O CAPEX vai de R$ 0 a R$ 100 milhões, ou toque em Não sei.";
      return "";
    }
    if (tela === "resolver") {
      var qr = lista(E.querResolver);
      if (!qr.length) return "Marque pelo menos uma coisa que você quer resolver com o terreno.";
      if (qr.indexOf("outro") >= 0) { var o = txt(E.querResolverOutro); if (o.length < 2 || o.length > LIMITES.outroMax) return "Escreva o «outro» em 2 a 120 letras."; }
      if (!E.condicaoArea) return "Diga se «a área continua minha» é condição.";
      if (!E.dedicacao) return "Diga quanto você quer se envolver na operação.";
      if (!falta(E.horizonteAnos)) { var h = inteiro(E.horizonteAnos); if (h === null || h < 1 || h > LIMITES.horizonteMax) return "O tempo vai de 1 a 50 anos, sem casas decimais, ou toque em Não sei."; }
      return "";
    }
    if (tela === "modalidades") {
      if (!E.qInfra || !E.qCapital || !E.qDividir || !E.qConduzir) return "Responda às perguntas de encaixe.";
      var ex = lista(E.qInfraExiste); if (ex.indexOf("nada") >= 0 && ex.length > 1) return "«Nada disso ainda» não combina com os outros itens marcados.";
      var p = Number(E.preferida); if ([1, 2, 3].indexOf(p) < 0) return "Escolha a sua modalidade preferida. A ficha não escolhe por você.";
      if (E.alternativa !== null && E.alternativa !== undefined && E.alternativa !== "" && E.alternativa !== "nenhuma") { var a = Number(E.alternativa); if ([1, 2, 3].indexOf(a) < 0 || a === p) return "A alternativa precisa ser diferente da preferida (ou nenhuma)."; }
      var mt = txt(E.motivo); if (mt.length < LIMITES.textoMin || mt.length > LIMITES.textoMax) return "Escreva o motivo da sua escolha (10 a 300 letras).";
      return "";
    }
    if (tela === "quadro") {
      var Q = quadroDe(E);
      for (i = 0; i < Q.length; i++) { var eq = erroItem(E, Q[i]); if (eq) return eq; }
      return "";
    }
    if (tela === "opera") {
      if (!E.opera) return "Diga quem opera (vale «não sei»).";
      if (!operaPermitida(E, E.opera)) return "Na modalidade 3, quem opera é você ou quem você contratar.";
      return "";
    }
    if (tela === "sociedade") {
      if (!E.areaEntra) return "Diga como a área entra (vale «não sei»).";
      if (lista(E.querEscrito).length < LIMITES.minEscrito) return "Marque pelo menos 3 pontos que você quer por escrito.";
      return "";
    }
    if (tela === "documentos") {
      var D = E.documentos || [];
      if (D.length !== DOCUMENTOS.length) return "Responda aos 12 documentos.";
      for (i = 0; i < D.length; i++) { var ed = erroDocumento(D[i], hoje); if (ed) return ed; }
      return "";
    }
    if (tela === "perguntas") {
      var e1 = erroPropria(E.perguntasZionProprias, "à Zion"); if (e1) return e1;
      var e2 = erroPropria(E.perguntasAdvogadoProprias, "ao advogado"); if (e2) return e2;
      var P = perguntas(E);
      if (P.nZion < LIMITES.minPerguntas) return "Marque pelo menos 3 perguntas à Zion (as que vieram das suas respostas contam).";
      if (P.nAdvogado < LIMITES.minPerguntas) return "Marque pelo menos 3 perguntas ao advogado (as que vieram das suas respostas contam).";
      if (txt(E.perguntaContador).length > LIMITES.contadorMax) return "A pergunta ao contador vai até 300 letras.";
      return "";
    }
    if (tela === "proximo") {
      if (!E.cadastro) return "Diga em que pé está o cadastro no banco de áreas da Zion.";
      if (E.cadastro === "feito" && !naoFutura(E.dataCadastro, hoje)) return "Escreva a data do cadastro (não pode ser no futuro).";
      if (E.cadastro === "vou_fazer" && !noIntervalo(E.dataPlanejada, hoje, LIMITES.prazoDias)) return "A data em que você vai cadastrar vai de hoje até 30 dias.";
      return "";
    }
    if (tela === "acao") {
      var ac = txt(E.acao30); if (ac.length < LIMITES.textoMin || ac.length > LIMITES.textoMax) return "Escreva a ação de 30 dias (10 a 300 letras).";
      if (!prazoOk(E.prazo, hoje)) return "O prazo vai de hoje até 30 dias a partir de hoje.";
      if (txt(E.verificacao).length < LIMITES.textoMin) return "Escreva como você vai verificar (10 letras ou mais).";
      return "";
    }
    return "";
  }
  function criterio(E, C, hoje) {
    E = E || {}; hoje = hoje || E.hoje; C = C || calcular(E, hoje);
    var v = function (t) { return validarTela(t, E, hoje) === ""; };
    var encaixeOk = !!(E.qInfra && E.qCapital && E.qDividir && E.qConduzir);
    var itens = [
      { n: 1, ok: txt(E.projeto).length >= 2 && !!E.situacao, txt: "O nome do projeto e a sua situação." },
      { n: 2, ok: lista(E.querResolver).length >= 1 && !!E.condicaoArea && !!E.dedicacao && v("resolver"), txt: "O que você quer resolver, a sua condição sobre a área e a sua dedicação." },
      { n: 3, ok: encaixeOk && v("modalidades"), txt: "As perguntas de encaixe, a modalidade preferida escolhida por você e o motivo." },
      { n: 4, ok: v("quadro"), txt: "Os 18 itens do quadro com um lado (vale «a definir»), cada valor com a origem, nos lados que a modalidade permite." },
      { n: 5, ok: v("opera"), txt: "Quem opera respondido (vale «depende do caso» e «não sei»)." },
      { n: 6, ok: v("sociedade"), txt: "Como a área entra (vale «não sei») e pelo menos 3 pontos que você quer por escrito." },
      { n: 7, ok: v("documentos"), txt: "Os 12 documentos com a situação: os que você tem, com data; os que faltam, com quem e prazo." },
      { n: 8, ok: v("perguntas"), txt: "Pelo menos 3 perguntas à Zion e 3 ao advogado (as que vieram das suas respostas contam)." },
      { n: 9, ok: v("proximo"), txt: "O próximo passo no banco de áreas da Zion, com a data." },
      { n: 10, ok: v("acao"), txt: "A ação de 30 dias, com prazo de até 30 dias e como verificar." },
      { n: 11, ok: E.pdfBaixado === true, txt: "A página 7A baixada em PDF." },
    ];
    return { ok: itens.every(function (x) { return x.ok; }), antesDoPdf: itens.slice(0, 10).every(function (x) { return x.ok; }), itens: itens, faltas: itens.filter(function (x) { return !x.ok; }).map(function (x) { return x.txt; }) };
  }

  /* ------------------------------------------------------------------
     9. O que fica salvo em resumo.dados (PLANO 6.8). Nenhum campo de participação ou divisão.
     ------------------------------------------------------------------ */
  function resumoDados(E, C) {
    C = C || calcular(E);
    var S = C.somas, r = function (x) { return ok(x) ? arred(x, 2) : null; }, P = C.perguntas;
    return {
      situacao: E.situacao || null, veredito_6b: E.veredito6B || null, investimento: r(paraNumero(E.investimento)), capex: r(paraNumero(E.capex)), decisao_7: E.decisao7 || null,
      quer_resolver: lista(E.querResolver).slice(), quer_resolver_outro: txt(E.querResolverOutro), condicao_area: E.condicaoArea || null, dedicacao: E.dedicacao || null,
      horizonte_anos: E.horizonteAnos === NS ? NS : inteiro(E.horizonteAnos),
      encaixe: C.encaixe.map(function (x) { return { modalidade: x.m, status: x.status, motivos: x.motivos.slice() }; }),
      preferida: [1, 2, 3].indexOf(Number(E.preferida)) >= 0 ? Number(E.preferida) : null,
      alternativa: E.alternativa === "nenhuma" ? "nenhuma" : [1, 2, 3].indexOf(Number(E.alternativa)) >= 0 ? Number(E.alternativa) : null, motivo: txt(E.motivo),
      quadro: quadroDe(E).map(function (q) { return { item: q.id, nome: item(q.id).nome, lado: q.lado || null, valor: r(valorItem(q)), origem: valorItem(q) === null ? null : q.origem }; }),
      soma_voce: r(S.soma.voce), soma_zion: r(S.soma.zion), soma_investidor: r(S.soma.investidor), soma_a_definir: r(S.soma.a_definir), soma_existe: r(S.soma.existe),
      n_a_definir: S.nADefinir, total_sem_giro: r(S.totalSemGiro), total_com_giro: r(S.totalComGiro), dif_capex: S.difCapex,
      opera: E.opera || null, area_entra: E.areaEntra || null, instrumento_entender: E.instrumentoEntender || null, quer_escrito: lista(E.querEscrito).slice(),
      documentos: (E.documentos || []).map(function (d) { return { doc: d.id, nome: DOCUMENTOS[d.id - 1].nome, status: d.status || null, data: d.status === "tenho" ? d.data || "" : "", quem: d.status === "falta" ? txt(d.quem) : "", prazo: d.status === "falta" ? d.prazo || "" : "" }; }),
      n_falta: C.docs.nFalta, falta_critico: C.docs.faltaCritico,
      perguntas_zion: P.zion.map(function (x) { return x.t; }), perguntas_advogado: P.advogado.map(function (x) { return x.t; }), pergunta_contador: P.contador,
      cadastro: E.cadastro || null, data_cadastro: E.cadastro === "feito" ? E.dataCadastro || "" : "", data_planejada: E.cadastro === "vou_fazer" ? E.dataPlanejada || "" : "",
      acao30: txt(E.acao30), prazo: E.prazo || "", verificacao: txt(E.verificacao), alertas: alertas(E, C).map(function (a) { return a.id; }), exemplo: E.exemplo === true,
    };
  }

  /* ------------------------------------------------------------------
     10. O texto da página 7A (usado no PDF e conferido nos testes: nenhum percentual, nenhuma divisão)
     ------------------------------------------------------------------ */
  function paginaTexto(E, C, hoje) {
    hoje = hoje || E.hoje; C = C || calcular(E, hoje);
    var S = C.somas, P = C.perguntas, dono = E.paraOutro === true, sec = [];
    var origem = function (o, d) { return o ? " (veio da " + o + (d ? ", " + dataBR(d) : "") + ")" : ""; };
    var dataPor = function (o) { return o === "6B" ? E.data6B : o === "6A" ? E.data6A : o === "página 6" ? E.data6 : ""; };
    var parte = [
      "Veredito da 6B: " + nomeVeredito(E.veredito6B) + (E.veredito6B === VEREDITO_NAO_FIZ && E.veredito6Pagina ? " (página 6: " + E.veredito6Pagina + ")" : "") + ". " + leituraVeredito(E.veredito6B),
      "Investimento: " + (paraNumero(E.investimento) !== null ? brl(paraNumero(E.investimento)) + origem(E.investimentoOrigem, dataPor(E.investimentoOrigem)) : "não sei") + ". CAPEX: " + (paraNumero(E.capex) !== null ? brl(paraNumero(E.capex)) + origem(E.capexOrigem, E.data6A) : "não sei") + ".",
      "Página 7: decisão " + (E.decisao7 ? DECISOES7[E.decisao7] : "ausente") + "; sócio: " + (E.socio7 && SOCIO7[E.socio7] ? SOCIO7[E.socio7].toLowerCase() : E.socio7 === NS ? "não sei" : "ausente") + "; limite de perda: " + (paraNumero(E.limite7) !== null ? brl(paraNumero(E.limite7)) : "em branco") + (E.data7 ? " (" + dataBR(E.data7) + ")" : "") + ".",
    ];
    sec.push({ titulo: "De onde você parte", linhas: parte });
    var qr = lista(E.querResolver).map(function (v) { return v === "outro" ? txt(E.querResolverOutro) : (QUER_RESOLVER.find(function (x) { return x.v === v; }) || {}).r; }).filter(Boolean);
    sec.push({ titulo: "O que você quer resolver", linhas: [
      (qr.length ? juntar(qr.map(function (x) { return x.toLowerCase(); })) : "em branco") + ".",
      "Sobre a área: " + ((CONDICAO_AREA.find(function (x) { return x.v === E.condicaoArea; }) || {}).r || "em branco") + ". Dedicação: " + ((DEDICACAO.find(function (x) { return x.v === E.dedicacao; }) || {}).r || "em branco").toLowerCase() + ". Tempo com a área comprometida: " + (E.horizonteAnos === NS || falta(E.horizonteAnos) ? "não sei" : inteiro(E.horizonteAnos) + " anos") + "." ] });
    sec.push({ titulo: "As três modalidades", linhas: C.encaixe.map(function (x) { return x.nome + ": " + x.rotulo + (x.motivos.length ? ". " + x.motivos.join(" ") : "."); }).concat([
      "Preferida, escolhida por " + (dono ? "quem preencheu" : "você") + ": " + ([1, 2, 3].indexOf(Number(E.preferida)) >= 0 ? MODALIDADES[E.preferida - 1].nome : "em branco") + ". Alternativa: " + ([1, 2, 3].indexOf(Number(E.alternativa)) >= 0 ? MODALIDADES[E.alternativa - 1].nome : "nenhuma") + ".",
      "Motivo: " + (txt(E.motivo) || "em branco") ]) });
    var linhasQ = quadroDe(E).map(function (q) { var it = item(q.id), v = valorItem(q); return it.id + ". " + it.nome + ": " + nomeLado(q.lado, dono) + (it.area ? " (fora da conta" + (ok(E.terreno) ? ", " + brl(E.terreno) + " não somado" : "") + ")" : v !== null ? " · " + brl(v) + " (" + ((ORIGENS.find(function (o) { return o.v === q.origem; }) || {}).r || "") + ")" : it.semValor ? " (sem valor no CAPEX)" : " (em branco)"); });
    var lados = ["voce", "zion", "investidor", "a_definir"].filter(function (l) { return S.n[l] > 0; }).map(function (l) { return nomeLado(l, dono) + ": " + brl(S.soma[l]); });
    var conf = S.difCapex === null ? "Conferência com a 6A: só quando o CAPEX existir e todos os itens tiverem valor." : S.bateCapex ? "Conferência: " + brl(S.totalSemGiro) + " = CAPEX da 6A. Bate." : "Não bate com a 6A: diferença de " + brl(S.difCapex) + ". Confira se alguma linha ficou de fora ou entrou duas vezes.";
    if (S.difInvest !== null) conf += S.bateInvest ? " Com o giro, " + brl(S.totalComGiro) + " = investimento da 6B. Bate." : " Com o giro, diferença de " + brl(S.difInvest) + " do investimento.";
    sec.push({ titulo: "Quem entra com o quê", linhas: linhasQ.concat(["Somas por lado: " + (lados.join(" · ") || "nenhuma") + ". A definir, sem reserva e sem giro: " + brl(S.aDefinirSemReservaGiro) + ". Itens em aberto: " + S.nADefinir + " (" + C.leituraADefinir.t.toLowerCase().replace(/\.$/, "") + ").", conf, TEXTOS.somar, TEXTOS.semDivisao]) });
    sec.push({ titulo: "Quem opera e como a área entra", linhas: [
      "Quem opera: " + ((OPERA.find(function (x) { return x.v === E.opera; }) || {}).r || "em branco") + ".",
      "Como a área entra: " + ((AREA_ENTRA.find(function (x) { return x.v === E.areaEntra; }) || {}).r || "em branco") + ". O que quero entender com o advogado: " + ((INSTRUMENTO.find(function (x) { return x.v === E.instrumentoEntender; }) || {}).r || "em branco") + ".",
      "Quero por escrito: " + (juntar(lista(E.querEscrito).map(function (v) { return ((QUER_ESCRITO.find(function (x) { return x.v === v; }) || {}).r || "").toLowerCase(); }).filter(Boolean)) || "em branco") + ".", TEXTOS.juridico ] });
    var docs = (E.documentos || []).map(function (d) { var def = DOCUMENTOS[d.id - 1]; return def.nome + ": " + (d.status === "tenho" ? "tenho, " + dataBR(d.data) : d.status === "falta" ? "falta, " + txt(d.quem) + ", até " + dataBR(d.prazo) : d.status === "nao_se_aplica" ? "não se aplica" : "em branco"); });
    sec.push({ titulo: "O que levar para a análise", linhas: docs.concat(["Tenho " + C.docs.nTenho + ", faltam " + C.docs.nFalta + ", não se aplica " + C.docs.nNA + "." + (C.docs.prazoPassou.length ? " Prazo passou: " + juntar(C.docs.prazoPassou) + "." : "")]) });
    sec.push({ titulo: "Perguntas do alinhamento com a Zion", linhas: P.zion.map(function (x) { return x.t + (x.origem === "auto" ? " (veio das suas respostas)" : ""); }).concat(P.conversa.length ? ["O que entra na conversa: " + juntar(P.conversa.map(function (x) { return x.toLowerCase(); })) + "."] : []) });
    sec.push({ titulo: "Perguntas para o advogado", linhas: P.advogado.map(function (x) { return x.t + (x.origem === "auto" ? " (veio das suas respostas)" : ""); }) });
    sec.push({ titulo: "Pergunta para o contador", linhas: [P.contador || "em branco"] });
    var cad = E.cadastro === "feito" ? "Cadastro feito em " + dataBR(E.dataCadastro) + "." : E.cadastro === "vou_fazer" ? "Vou cadastrar até " + dataBR(E.dataPlanejada) + "." : E.cadastro === "nao_agora" ? "Não agora." : "em branco";
    sec.push({ titulo: "O próximo passo no banco de áreas da Zion", linhas: [cad + " Etapa " + C.etapa + " de 6: " + ETAPAS[C.etapa - 1].nome + ". As etapas 3 a 6 vêm depois da análise, se houver aderência.", TEXTOS.cadastroCurto] });
    sec.push({ titulo: "Ação de 30 dias", linhas: [(txt(E.acao30) || "em branco") + " Prazo: " + (dataBR(E.prazo) || "em branco") + ".", "Como verificar: " + (txt(E.verificacao) || "em branco")] });
    sec.push({ titulo: "Significado", linhas: [significado(E, C)] });
    return sec;
  }

  /* ------------------------------------------------------------------
     11. O exemplo: a Marina avalia a parceria (PLANO seção 7)
     Exemplo ilustrativo · dados fictícios. As datas andam junto com "hoje" (o "hoje" do plano é 28/11/2026).
     ------------------------------------------------------------------ */
  var ROTULO_EXEMPLO = "Exemplo ilustrativo · dados fictícios. Não são preços de referência.";
  var HOJE_EXEMPLO = "2026-11-28";
  /* O quadro da modalidade 1 da Marina (PLANO 7.4): [lado, valor, origem] */
  var QUADRO_MARINA = [["voce", "", null], ["voce", "33.600", "6A"], ["voce", "36.900", "6A"], ["voce", "39.100", "6A"], ["voce", "0", "6A"], ["voce", "69.600", "6A"],
    ["zion", "319.200", "6A"], ["a_definir", "52.200", "6A"], ["a_definir", "78.000", "6A"], ["a_definir", "36.000", "6A"], ["a_definir", "10.740", "6A"], ["a_definir", "10.100", "6A"],
    ["zion", "2.500", "6A"], ["zion", "", null], ["zion", "", null], ["a_definir", "", null], ["a_definir", "103.191", "6A"], ["a_definir", "53.524,02", "6B"]];
  var VEIO_EXEMPLO = { veredito6B: "6B", investimento: "6B", capex: "6A", sobraCons: "6B", giro: "6B", decisao7: "página 7", socio7: "página 7", garantia7: "página 7", docs1: "página 1", terreno: "6A", unidadesFase: "6A", unidadesProjeto: "6A", partes6A: "6A", situacao: "Marco Zero" };
  function exemplo(hoje) {
    hoje = dataOk(hoje) ? hoje : HOJE_EXEMPLO;
    var desloc = diasEntre(HOJE_EXEMPLO, hoje);
    var dia = function (iso) { return somaDias(iso, desloc); };
    var E = estadoInicial(hoje);
    Object.assign(E, {
      nome: "Marina (exemplo)", projeto: "Cabanas da Marina", cidadeUF: "", situacao: "terreno", paraOutro: false, d1: "nao", d2: "sim", d3: "nao", d4: "sim",
      veredito6B: "Redesenhar", investimento: "844.655,02", investimentoOrigem: "6B", capex: "791.131", capexOrigem: "6A", sobraCons: 57819.79, giro: 53524.02, giroOrigem: "6B",
      menorAcum: -22356.81, voltaEscada: 15.01, criterio6B: "Se nenhum redesenho passar de 12 para 8 anos com premissas provadas, eu não assino a obra.",
      decisao7: "avancar", socio7: "nao", limite7: null, garantia7: NS, caminho7: "sozinho", pedido7: 690529.18, docs1: ["matricula", "car"],
      unidadesFase: 3, unidadesProjeto: 5, terreno: 600000, partes6A: { parte1: 36000, parte2: 128200, parte3: 428400, parte4: 72000, parte5: 10740, parte6: 12600, reserva: 103191 },
      tem6A: true, tem6B: true, tem7: true, tem5: true, tem1: true, data6A: dia("2026-11-27"), data6B: dia("2026-11-28"), data7: dia("2026-11-20"),
      querResolver: ["filhos", "terra_produzindo"], condicaoArea: "condicao", dedicacao: "acompanhar", horizonteAnos: NS,
      qInfra: "parte", qInfraExiste: ["nada"], qCapital: NS, qDividir: "depende", qConduzir: "ajuda", preferida: 1, alternativa: 3,
      motivo: "A maior linha da minha 6A, as cabanas, muda de lado e a área continua comigo; a pessoa local pode seguir. A 3 fica de alternativa se eu escrever o limite de perda.",
      opera: "depende_do_caso", areaEntra: NS, instrumentoEntender: "duas", querEscrito: ["valor_contribuicao", "quem_decide", "como_sai", "nao_sai_papel", "cabanas_fim", "area_minha"],
      perguntasZion: [0, 4, 5], perguntasAdvogado: [1, 4, 5], perguntaContador: PERGUNTA_CONTADOR,
      cadastro: "vou_fazer", dataPlanejada: somaDias(hoje, 30), prazo: somaDias(hoje, 30), exemplo: true,
    });
    E.quadro = QUADRO_MARINA.map(function (x, k) { return { id: k + 1, lado: x[0], valor: x[1], origem: x[2], sugerido: k !== 0, porPessoa: false }; });
    var D = function (status, data, quem, prazo) { return { status: status, data: data ? dia(data) : "", quem: quem || "", prazo: prazo ? dia(prazo) : "" }; };
    E.documentos = [D("tenho", "2026-09-10"), D("tenho", "2026-09-10"), D("falta", "", "Marina, na prefeitura", "2027-01-15"), D("falta", "", "Marina, na prefeitura", "2027-01-31"),
      D("falta", "", "Marina, no cartório", "2026-12-20"), D("falta", "", "Marina", "2026-12-20"), D("tenho", "2026-11-20"), D("nao_se_aplica"), D("falta", "", "Topógrafo (cotado na 6A)", "2027-01-31"),
      D("tenho", "2026-11-28"), D("tenho", "2026-11-28"), D("nao_se_aplica")].map(function (d, k) { d.id = k + 1; return d; });
    var s = acaoSugerida(E, calcular(E, hoje));
    E.acao30 = s.acao; E.verificacao = s.verificacao;
    return E;
  }

  /* ------------------------------------------------------------------
     12. Textos fixos, ajuda de cada tela e varredura de promessas proibidas
     ------------------------------------------------------------------ */
  var TEXTOS = {
    titulo: "A sua parceria",
    tituloCompleto: "Faça agora · A sua parceria",
    pagina: "Página 7A · Parcerias",
    promessa: "Aprenda o passo a passo para estruturar uma parceria no seu terreno: entender as três modalidades com que a Zion trabalha, ver em qual o seu caso se encaixa, montar o quadro de quem entra com o quê, juntar o que a análise pede e preparar as perguntas do alinhamento e do advogado, sabendo como a sua área continua sua.",
    retomada: "Você já fez a página 7 no Pilar 7. Aqui ela ganha uma página irmã, a 7A, que abre a parte «com quem»: a parceria.",
    fraseCentral: "«O dinheiro muda de quem é o risco. Não muda a conta.» (Pilar 7, cap. 00)",
    alinhamento: "«Não é quanto você quer pelo terreno. É o que você quer resolver com esse terreno.» (Volume 04 · Estratégia, cap. 10, citado no D06)",
    socioDinheiro: "«Não confunda precisar de dinheiro com precisar de um sócio.» (Pilar 7)",
    quemOpera: "«Quem opera é a primeira pergunta de qualquer banco ou investidor.» (Pilar 7)",
    panorama: "«SPE separa o projeto do seu patrimônio. SCP organiza a entrada de sócio participante.» (Panorama, citado no D06 e no F06)",
    maisSimples: "«Escolha a mais simples que resolva o seu risco real, e confirme com advogado e contador.» (Volume 04 · Estratégia, cap. 09, citado no D06)",
    clausulas: "«Liste as cláusulas críticas antes de falar de valor.» (Volume 04 · Estratégia, cap. 10, citado no D06)",
    percentual: "«Não existe percentual universal: pesa o que cada um põe, o risco, a responsabilidade e a dedicação.» (Pilar 7)",
    documento: "«Um sim sem documento ao lado vale um não.» (Pilar 7)",
    naoFecha: "«Quando a conta não fecha, a conta está certa.» (Jornada do COMO, citada na 6B)",
    naoSei: "«Onde não souber, marque \"Não sei\": vira a sua tarefa da semana.» (Comece aqui)",
    aviso: "Material educativo. Não é oferta de investimento, proposta de parceria nem recomendação de sociedade ou de qualquer fonte de capital. Não é promessa de parceria, investimento, investidor, renda, retorno, ocupação, crédito, compra, venda ou entrada no banco de áreas da Zion. Sociedade, contratos, uso da área, garantias e impostos: quem confirma no seu caso é o advogado e o contador. A Zion avalia cada caso.",
    avisoFixo: "Material educativo. Não é oferta de investimento nem proposta de parceria. A divisão do resultado, o instrumento e os contratos de cada caso se definem depois da análise da Zion, com advogado e contador. A Zion avalia cada caso.",
    juridico: "O modelo de cada caso é definido com advogado e contador.",
    semDivisao: "Sem número de divisão: ela se define caso a caso, depois da análise e da conta (6A e 6B).",
    somar: "Somar mostra o tamanho do que cada lado põe. Não é a divisão: ela pesa também o risco, a responsabilidade e a dedicação, e se define depois da análise.",
    cabanas: "A linha das cabanas é a cotação fictícia da 6A. Não é o preço nem o valor da unidade que a Zion põe: tipo e valor saem da análise de cada caso.",
    loja: "A Zion também vende esse tipo de estrutura. Compare com as outras cotações, como na 6A.",
    naoEscolhe: "A ficha não escolhe a modalidade por você e não sugere o instrumento. Quem escolhe é você; quem confirma o instrumento é o advogado e o contador.",
    naoEnvia: "Esta ficha não envia nada: o PDF fica só com você.",
    dossie: "Salve o PDF da página 7A na pasta Meu Dossiê, ao lado da página 7.",
    tempo: "A primeira versão da página 7A sai em uma tarde, com o que você tem hoje: «a definir» e «não sei» são respostas válidas. A análise da Zion, a resposta do advogado e a do contador levam o tempo deles.",
    naoPromete: "A lição não promete parceria, investimento, investidor, renda, retorno, ocupação, crédito nem aprovação. Não é oferta de investimento. A Zion avalia cada caso.",
    cadastro: "No cadastro, anexe o Dossiê no campo «Dossiê do curso» e a página 7A. Você decide no cadastro se autoriza apresentar o seu terreno caso a caso. A Zion avalia cada caso. Não é promessa de investimento, crédito, compra ou sociedade.",
    cadastroCurto: "Estar no banco de áreas da Zion não garante investimento, venda ou sociedade. A Zion avalia cada caso.",
    opera: "Nas modalidades 1 e 2, quem opera depende do caso: pode ser você, ou alguém contratado por você; pode ser um gerente local contratado e formado pela Zion. Na 3, é você ou quem você contratar.",
    sociedade: "Uma sociedade responde a quatro perguntas: quem entra com o quê, quem decide o quê, como se sai e o que acontece se o projeto não sair do papel.",
    scp: "Sociedade em conta de participação, a SCP: organiza a entrada de sócio participante. Um sócio aparece e opera; os outros entram e participam.",
    spe: "Sociedade de propósito específico, a SPE: a empresa de um só empreendimento, que separa o projeto do seu patrimônio.",
    areaUso: "Por contrato de uso: a área segue na sua matrícula.",
    areaCapital: "No capital da sociedade: a área passa a ser da sociedade. Integralizar é transferir um bem ao capital de uma empresa.",
    laudo: "Laudo de avaliação: só se a área for entrar no capital da sociedade, e depois da conversa (D06).",
    mudouCaminho: "Se a 7A mudou o seu caminho (por exemplo, de «sozinho» para «conversar com a Zion»), refaça a página 7 na ficha do Pilar 7. Esta ficha não grava lá.",
    exemplo: ROTULO_EXEMPLO,
    marina: "A Marina não decide pela parceria: olha as três modalidades para saber o que levar à análise, e descobre que a conta continua sendo a primeira página que qualquer parceiro lê.",
    previsao: "Nas três modalidades, o projeto inteiro continua custando o mesmo para abrir a porta (6A) e deixando o mesmo por ano no cenário medido (6B). O que muda é quem põe cada linha e quem leva parte do que sobra.",
  };
  var AJUDA = {
    parte: { titulo: "De onde você parte", explica: "O veredito da sua 6B, o investimento refeito e a decisão da página 7, com a data de cada um.", porque: TEXTOS.fraseCentral + " " + TEXTOS.naoFecha, onde: "Nas páginas 6A, 6B e 7 do seu Dossiê, na pasta Meu Dossiê. Se você fez as fichas neste aparelho, os números já vêm preenchidos, com a origem ao lado.", exemplo: "A 6B da Marina deu Redesenhar: o que sobra no conservador é R$ 57.819,79 e o investimento refeito, R$ 844.655,02. Na página 7, ela decidiu avançar e escreveu que procura dinheiro, não sócio. O limite de perda está em branco." },
    resolver: { titulo: "O que você quer resolver com o terreno", explica: "O alinhamento começa pelo que você quer resolver, não pelo preço do terreno. E pela sua condição sobre a área.", porque: TEXTOS.alinhamento, onde: "Numa conversa em casa, com quem divide a vida com você. A ficha não sugere prazo.", exemplo: "A Marina quer ver a terra produzindo e deixar para os filhos. «A área continua minha» é condição. Quer acompanhar sem operar todo dia. Por quanto tempo aceita a área comprometida: não sei." },
    modalidades: { titulo: "As três modalidades", explica: "Leia as três, responda às perguntas de encaixe e veja o motivo de cada uma. Depois, escolha a preferida e, se quiser, uma alternativa.", porque: "A ficha mostra o encaixe; quem escolhe é você. Nenhuma das três muda a conta do projeto. " + TEXTOS.fraseCentral, onde: "Nas suas respostas das páginas 6B e 7, e no que você consegue pôr hoje: área, infraestrutura, capital e tempo.", exemplo: "Para a Marina, as três encaixam com condição, e a condição comum é a conta. Ela escolheu a 1, com a 3 de alternativa." },
    quadro: { titulo: "Quem entra com o quê", explica: "Para cada item, escolha o lado: você, a Zion, o investidor, a definir, já existe ou não se aplica. O valor é opcional e leva a origem.", porque: TEXTOS.somar + " " + TEXTOS.semDivisao, onde: "Nas Partes da sua 6A (a dica ao lado mostra a parte) e no giro da 6B. O botão «Preencher pela modalidade» só sugere os lados, nunca valor.", exemplo: "Na modalidade 1, a Marina soma R$ 179.200 do lado dela, R$ 321.700 do lado da Zion e R$ 343.755,02 a definir. Conferência: R$ 844.655,02, o investimento da 6B. Bate." },
    opera: { titulo: "Quem opera", explica: "Quem cuida do dia a dia: receber, limpar, vender, cuidar.", porque: TEXTOS.quemOpera, onde: "No seu Modelo de Negócio (Pilar 4) e na página 7. Como essa pessoa é contratada e paga sai da análise de cada caso.", exemplo: "A Marina leva as duas possibilidades: a pessoa local dela, ou um gerente local formado pela Zion. Marcou «depende do caso»." },
    sociedade: { titulo: "A sociedade e a área", explica: TEXTOS.sociedade, porque: TEXTOS.panorama + " " + TEXTOS.maisSimples, onde: "Com o advogado e o contador. A ficha só organiza as perguntas.", exemplo: "A Marina marcou «não sei» em como a área entra: virou pergunta ao advogado. Quer entender as duas sociedades e quer por escrito seis pontos, entre eles «a área continua minha»." },
    documentos: { titulo: "O que levar para a análise", explica: "Doze documentos: o que você tem, com data; o que falta, com quem pede e o prazo.", porque: TEXTOS.documento + " A análise parte da matrícula.", onde: "Matrícula: cartório de registro de imóveis. CAR: sistema do Cadastro Ambiental Rural. Zona e consulta prévia: prefeitura. O Dossiê, a 6A e a 6B: a sua pasta Meu Dossiê.", exemplo: "A Marina tem 5 (matrícula, CAR, fotos, Dossiê, 6A e 6B), faltam 5 (zona, consulta prévia, certidões, imposto do imóvel e topografia) e 2 não se aplicam agora." },
    perguntas: { titulo: "As suas perguntas", explica: "Marque pelo menos três perguntas para a Zion e três para o advogado. As que vieram das suas respostas já entram, com o selo.", porque: TEXTOS.clausulas, onde: "Nas suas respostas das telas anteriores e no que ainda está «a definir» no quadro.", exemplo: "A Marina leva cinco perguntas à Zion (duas vieram das respostas dela) e quatro ao advogado (uma veio de «não sei» em como a área entra)." },
    proximo: { titulo: "O próximo passo no banco de áreas da Zion", explica: "O cadastro do terreno é a primeira das seis etapas com que a Zion olha um terreno.", porque: TEXTOS.cadastroCurto, onde: "No formulário «Cadastro do terreno · banco de áreas da Zion», o mesmo link do último slide do Pilar 7 e do Kit do Investidor.", exemplo: "A Marina ainda não cadastrou: marcou que vai fazer até a data de hoje + 30 dias." },
  };
  var PROIBIDAS = [/garantid/i, /garantimos/i, /lucro certo/i, /sucesso garantido/i, /vai faturar/i, /renda (certa|passiva)/i, /sem risco/i, /enriquec/i, /fique rico/i, /payback/i, /\bmembro\b/i, /\baluno\b/i, /ECROI/, /\bBloco [1-7]\b/,
    /s[óo]cio da Zion/i, /sociedade com a Zion/i, /parceiro Zion/i, /Land Bank/i, /pool de investidores/i, /próximo destino/i, /400 mil/, /20 anos/, /Rodrigo/, /Priscila/, /\baprovad[oa]\b/i, /Radar do/i, /reunião estratégica/i, /[—–]/,
    /\d\s*%/];
  function textoSeguro(s) { return !PROIBIDAS.some(function (re) { return re.test(String(s)); }); }

  var api = {
    NS: NS, LIMITES: LIMITES, SITUACOES: SITUACOES, DIAG: DIAG, VEREDITOS: VEREDITOS, VEREDITO_NAO_FIZ: VEREDITO_NAO_FIZ, DECISOES7: DECISOES7, SOCIO7: SOCIO7, GARANTIA7: GARANTIA7, CAMINHO7: CAMINHO7,
    QUER_RESOLVER: QUER_RESOLVER, CONDICAO_AREA: CONDICAO_AREA, DEDICACAO: DEDICACAO, Q_INFRA: Q_INFRA, Q_INFRA_EXISTE: Q_INFRA_EXISTE, Q_CAPITAL: Q_CAPITAL, Q_DIVIDIR: Q_DIVIDIR, Q_CONDUZIR: Q_CONDUZIR, PERGUNTAS_ENCAIXE: PERGUNTAS_ENCAIXE,
    MODALIDADES: MODALIDADES, STATUS_ENCAIXE: STATUS_ENCAIXE, LADOS: LADOS, ORIGENS: ORIGENS, ITENS: ITENS, OPERA: OPERA, AREA_ENTRA: AREA_ENTRA, INSTRUMENTO: INSTRUMENTO, QUER_ESCRITO: QUER_ESCRITO,
    DOCUMENTOS: DOCUMENTOS, STATUS_DOC: STATUS_DOC, PERGUNTAS_ZION: PERGUNTAS_ZION, PERGUNTAS_ADVOGADO: PERGUNTAS_ADVOGADO, PERGUNTA_CONTADOR: PERGUNTA_CONTADOR, AUTO: AUTO, CADASTRO: CADASTRO, LINK_CADASTRO: LINK_CADASTRO, ETAPAS: ETAPAS,
    ORDEM_ALERTAS: ORDEM_ALERTAS, INFO: INFO, ACOES: ACOES, VERIFICACOES: VERIFICACOES, PROXIMOS: PROXIMOS, TELAS: TELAS, NOMES_TELAS: NOMES_TELAS, TEXTOS: TEXTOS, AJUDA: AJUDA, PROIBIDAS: PROIBIDAS,
    HOJE_EXEMPLO: HOJE_EXEMPLO, VEIO_EXEMPLO: VEIO_EXEMPLO, QUADRO_MARINA: QUADRO_MARINA,
    falta: falta, paraNumero: paraNumero, arred: arred, fmtNum: fmtNum, brl: brl, fmtAnos: fmtAnos, juntar: juntar, numTexto: numTexto, dataOk: dataOk, diasEntre: diasEntre, somaDias: somaDias, dataBR: dataBR, clone: clone,
    nomeLado: nomeLado, nomeVeredito: nomeVeredito, item: item, quadroInicial: quadroInicial, documentosIniciais: documentosIniciais, estadoInicial: estadoInicial,
    lerPagina6A: lerPagina6A, lerPagina6B: lerPagina6B, lerPagina6: lerPagina6, lerPagina7: lerPagina7, lerPagina5: lerPagina5, lerPagina1: lerPagina1, lerMarcoZero: lerMarcoZero, aplicarLeituras: aplicarLeituras,
    encaixe: encaixe, matriculaFalta: matriculaFalta, existePermitido: existePermitido, ladosPermitidos: ladosPermitidos, ladoPermitido: ladoPermitido, setLado: setLado, ladoDoItem16: ladoDoItem16, operaPermitida: operaPermitida, setOpera: setOpera,
    sugestaoModalidade: sugestaoModalidade, sugerirQuadro: sugerirQuadro, valorItem: valorItem, erroItem: erroItem, somas: somas, leituraADefinir: leituraADefinir, leituraVeredito: leituraVeredito,
    documentos: documentos, erroDocumento: erroDocumento, perguntasAuto: perguntasAuto, perguntas: perguntas, etapaAtual: etapaAtual, calcular: calcular, alertas: alertas, tresPrimeiros: tresPrimeiros,
    acaoSugerida: acaoSugerida, significado: significado, proximaEtapa: proximaEtapa, validarTela: validarTela, prazoOk: prazoOk, criterio: criterio, resumoDados: resumoDados, paginaTexto: paginaTexto,
    exemplo: exemplo, textoSeguro: textoSeguro,
  };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else raiz.ZPARC = api;
})(typeof window !== "undefined" ? window : this);
