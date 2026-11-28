// Testes da lógica da ficha "Faça agora · A sua parceria" (página 7A · Parcerias), PLANO.md seções 6 e 7.
// Escritos antes da interface. Uso: node producao/trilha1-aprofundamento/03-parcerias/tests/test_logic.js
"use strict";
const fs = require("fs"), path = require("path");
const Z = require("../src/logic.js");
const HOJE = "2026-11-28";
let ok = 0, fal = 0;
const disparados = new Set();
function t(nome, cond, extra) { if (cond) ok++; else { fal++; console.log("  FALHOU  " + nome + (extra !== undefined ? "  -> " + JSON.stringify(extra) : "")); } }
const clone = (x) => JSON.parse(JSON.stringify(x));
const calc = (E) => Z.calcular(E, HOJE);
const al = (E) => { const L = Z.alertas(E, calc(E)); L.forEach((a) => disparados.add(a.id)); return L.map((a) => a.id); };
const brl = Z.brl;
const ex = () => Z.exemplo(HOJE);

/* ================= 1. O caso da Marina (PLANO seção 7), campo a campo ================= */
const EX = ex();
const C = calc(EX), S = C.somas;
t("Marina: rótulo «Exemplo ilustrativo · dados fictícios»", Z.TEXTOS.exemplo === "Exemplo ilustrativo · dados fictícios. Não são preços de referência." && EX.exemplo === true);
t("Marina 7.1: parte da 6B Redesenhar, investimento 844.655,02, CAPEX 791.131, sobra 57.819,79, página 7 avançar e «não preciso de sócio»",
  EX.veredito6B === "Redesenhar" && Z.paraNumero(EX.investimento) === 844655.02 && Z.paraNumero(EX.capex) === 791131 && EX.sobraCons === 57819.79 && EX.decisao7 === "avancar" && EX.socio7 === "nao" && EX.limite7 === null && EX.garantia7 === Z.NS);
t("Marina 7.2: respostas das telas 0, 2, 3, 5, 6 e 9", EX.situacao === "terreno" && EX.d1 === "nao" && EX.d2 === "sim" && EX.d3 === "nao" && EX.d4 === "sim" && EX.querResolver.join() === "filhos,terra_produzindo" && EX.condicaoArea === "condicao" && EX.dedicacao === "acompanhar" && EX.horizonteAnos === Z.NS
  && EX.qInfra === "parte" && EX.qInfraExiste.join() === "nada" && EX.qCapital === Z.NS && EX.qDividir === "depende" && EX.qConduzir === "ajuda" && EX.preferida === 1 && EX.alternativa === 3 && EX.opera === "depende_do_caso" && EX.areaEntra === Z.NS && EX.instrumentoEntender === "duas" && EX.querEscrito.length === 6 && EX.cadastro === "vou_fazer" && EX.dataPlanejada === "2026-12-28");
const enc = C.encaixe;
t("Marina 7.3: as três modalidades «encaixa com condição»", enc.map((x) => x.rotulo).join("|") === "encaixa com condição|encaixa com condição|encaixa com condição");
t("Marina 7.3: modalidade 1, motivos exatos (infraestrutura em parte, dividir depende, a 6B deu Redesenhar)", enc[0].motivos.join("|") === "Infraestrutura «em parte»: o que falta entra na conversa.|Dividir «depende»: faça as seis perguntas do Pilar 7 antes de dividir.|A 6B deu Redesenhar: a conta vem antes.", enc[0].motivos);
t("Marina 7.3: modalidade 2, motivos exatos (dividir depende; nenhum investidor lê só a área)", enc[1].motivos.join("|") === "Dividir «depende»: faça as seis perguntas do Pilar 7 antes de dividir.|A 6B deu Redesenhar: nenhum investidor lê só a área, lê a conta.", enc[1].motivos);
t("Marina 7.3: modalidade 3, motivos exatos (capital não sei, limite em branco, ajuda contratada, Redesenhar)", enc[2].motivos.join("|") === "Capital «não sei»: começa pelo limite de perda e pelas fontes do Pilar 7.|O limite de perda da página 7 está em branco: escreva antes de falar com um investidor.|«Com ajuda contratada»: você vai contratar quem conduza a obra e a operação.|A 6B deu Redesenhar: a conta vem antes.", enc[2].motivos);
t("Marina 7.4: o quadro da modalidade 1 lado a lado (2 a 6 dela; 7, 13, 14, 15 da Zion; 8 a 12, 16, 17, 18 a definir)", EX.quadro.map((q) => q.lado).join() === "voce,voce,voce,voce,voce,voce,zion,a_definir,a_definir,a_definir,a_definir,a_definir,zion,zion,zion,a_definir,a_definir,a_definir");
t("Marina 7.4: soma dela R$ 179.200 (33.600 + 36.900 + 39.100 + 0 + 69.600)", S.soma.voce === 179200 && brl(S.soma.voce) === "R$ 179.200,00");
t("Marina 7.4: soma da Zion R$ 321.700 (319.200 + 2.500)", S.soma.zion === 321700);
t("Marina 7.4: a definir sem reserva e sem giro R$ 187.040; com reserva e giro R$ 343.755,02", S.aDefinirSemReservaGiro === 187040 && S.soma.a_definir === 343755.02 && brl(S.soma.a_definir) === "R$ 343.755,02");
t("Marina 7.4: total sem giro 791.131 (CAPEX da 6A) e com giro 844.655,02 (investimento da 6B)", S.totalSemGiro === 791131 && S.totalComGiro === 844655.02);
t("Marina 7.4: as duas conferências batem (difCapex = 0; com o giro, 0)", S.difCapex === 0 && S.bateCapex === true && S.difInvest === 0 && S.bateInvest === true);
t("Marina 7.4: conferência por partes da 6A: 36.000 + 128.200 + 428.400 + 72.000 + 10.740 + 12.600 = 687.940; + 103.191 = 791.131", Object.values(EX.partes6A).slice(0, 6).reduce((a, b) => a + b, 0) === 687940 && 687940 + EX.partes6A.reserva === 791131 && 179200 + 321700 + 187040 === 687940);
t("Marina 7.4: 8 itens em aberto, «normal antes da análise»", S.nADefinir === 8 && C.leituraADefinir.faixa === "normal" && C.leituraADefinir.t === "Normal antes da análise.");
t("Marina 7.6: o investimento somado dos lados é o da 6B (179.200 + 321.700 + 343.755,02 = 844.655,02)", Z.arred(S.soma.voce + S.soma.zion + S.soma.a_definir, 2) === 844655.02);
t("identidade: a soma de todos os lados (itens 2 a 18) = total com giro", Z.arred(Z.LADOS.reduce((s, l) => s + S.soma[l], 0), 2) === S.totalComGiro);
t("Marina 7.7: documentos 5 / 5 / 2, total 12, sem falta crítica", C.docs.nTenho === 5 && C.docs.nFalta === 5 && C.docs.nNA === 2 && C.docs.nSem === 0 && C.docs.faltaCritico === false);
const PM = C.perguntas;
t("Marina 7.7: perguntas à Zion: 3 marcadas + 2 automáticas (quem opera; conta em Redesenhar)", PM.nZion === 5 && PM.zion.filter((x) => x.origem === "auto").map((x) => x.t).join("|") === "Quem opera no meu caso, e como essa pessoa é paga?|Com a minha conta em Redesenhar, faz sentido conversar agora ou depois dos redesenhos?");
t("Marina 7.7: perguntas ao advogado: 3 marcadas + 1 automática (instrumento que mantém a área na matrícula)", PM.nAdvogado === 4 && PM.advogado[3].t === "Qual instrumento mantém a área na minha matrícula nesta modalidade?" && PM.advogado[3].origem === "auto");
t("Marina 7.7: «O que entra na conversa»: os 8 itens em aberto", PM.conversa.length === 8 && PM.conversa[0] === "Infraestrutura comum: acesso, estacionamento, caminhos, drenagem");
t("Marina 7.7: pergunta ao contador = a do checklist", PM.contador === Z.PERGUNTA_CONTADOR && /SCP ou SPE/.test(Z.PERGUNTA_CONTADOR));
t("Marina 7.7: alertas na ordem T1, S1, A1, O1 (e o INFO à parte)", al(EX).join() === "T1,S1,A1,O1" && Z.tresPrimeiros(Z.alertas(EX, C)).map((a) => a.id).join() === "T1,S1,A1" && Z.INFO.id === "INFO");
const AM = Z.acaoSugerida(EX, C);
t("Marina 7.7: ação de 30 dias, ordem 2 (cadastro), com os redesenhos da 6B", AM.ordem === 2 && AM.acao === "Cadastrar o terreno no banco de áreas da Zion, anexando o Dossiê e a página 7A, e levar junto os três redesenhos da 6B quando ficarem prontos." && AM.verificacao === "O cadastro enviado, com a data, e o PDF da 7A anexado.");
t("Marina 7.7: prazo 28/12/2026 (hoje + 30) e etapa 1 de 6", EX.prazo === "2026-12-28" && C.etapa === 1);
t("Marina: significado em uma frase", Z.significado(EX, C) === "Você leva à análise a modalidade 1, com 8 itens em aberto e 5 documentos faltando. A divisão, o instrumento e os contratos saem depois da análise.");
const CR = Z.criterio(EX, C, HOJE);
t("Marina: critério 10 de 11 antes do PDF; com o PDF, 11 de 11", CR.antesDoPdf && !CR.ok && CR.faltas.length === 1 && Z.criterio(Object.assign(clone(EX), { pdfBaixado: true }), null, HOJE).ok);
t("Marina: todas as telas válidas", Z.TELAS.every((tl) => Z.validarTela(tl, EX, HOJE) === ""), Z.TELAS.map((tl) => Z.validarTela(tl, EX, HOJE)).filter(Boolean));
t("Marina: as datas andam junto com «hoje» (exemplo noutro dia continua válido)", (() => { const h = "2027-02-10", E = Z.exemplo(h); return Z.TELAS.every((tl) => Z.validarTela(tl, E, h) === "") && E.prazo === "2027-03-12"; })());

/* ================= 2. E3 · o deck passa para o lado da Zion (só para treinar) ================= */
const E3 = ex(); Z.setLado(E3, 2, "zion");
const S3 = calc(E3).somas;
t("E3: dela 145.600; Zion 355.300; a definir sem reserva e giro 187.040", S3.soma.voce === 145600 && S3.soma.zion === 355300 && S3.aDefinirSemReservaGiro === 187040);
t("E3: conferência 145.600 + 355.300 + 187.040 = 687.940; + 103.191 = 791.131 (bate)", 145600 + 355300 + 187040 === 687940 && S3.totalSemGiro === 791131 && S3.bateCapex === true);

/* ================= 3. Encaixe: as bordas (PLANO 6.2.1) ================= */
const base = () => Object.assign(Z.estadoInicial(HOJE), { situacao: "terreno", qInfra: "sim", qCapital: "nao", qDividir: "sim", qConduzir: "sim", veredito6B: "Avançar", limite7: 150000, documentos: Z.documentosIniciais().map((d, k) => (k === 0 ? Object.assign(d, { status: "tenho", data: "2026-10-01" }) : d)) });
const st = (E) => calc(E).encaixe.map((x) => x.status).join();
t("tudo favorável: modalidade 1 e 2 encaixam; a 3 encaixa com o limite escrito e capital «não»? (condição)", st(base()) === "encaixa,encaixa,condicao");
t("capital «tenho»: a 3 encaixa sem condição e a 2 ganha condição", st(Object.assign(base(), { qCapital: "tenho" })) === "encaixa,condicao,encaixa" && calc(Object.assign(base(), { qCapital: "tenho" })).encaixe[1].condicoes[0] === "Se você tem o capital, compare com a modalidade 3.");
t("situação «ideia» bloqueia 1 e 2 (partem da área de um dono), não a 3", st(Object.assign(base(), { situacao: "ideia" })).startsWith("nao,nao,") && calc(Object.assign(base(), { situacao: "ideia" })).encaixe[2].status !== "nao");
t("qInfra = não bloqueia a 1 e não a 2", (() => { const x = calc(Object.assign(base(), { qInfra: "nao" })).encaixe; return x[0].status === "nao" && x[1].status !== "nao" && /olhe a modalidade 2/.test(x[0].bloqueios[0]); })());
t("qDividir = não bloqueia 1 e 2 e não a 3", (() => { const x = calc(Object.assign(base(), { qDividir: "nao" })).encaixe; return x[0].status === "nao" && x[1].status === "nao" && x[2].status !== "nao"; })());
t("qInfra «não sei» e «em parte» são condição da 1", calc(Object.assign(base(), { qInfra: Z.NS })).encaixe[0].status === "condicao" && calc(Object.assign(base(), { qInfra: "parte" })).encaixe[0].status === "condicao");
t("matrícula «falta» é condição da 1 e da 2 (pela tela 7 ou pelo diagnóstico)", (() => { const E = base(); E.documentos[0].status = "falta"; const x = calc(E).encaixe; const E2 = Object.assign(base(), { d2: "nao" }); E2.documentos[0].status = null; return x[0].status === "condicao" && x[1].status === "condicao" && calc(E2).encaixe[0].status === "condicao"; })());
t("veredito Pausar ou «não fiz»: condição nas três («a conta vem antes»)", ["Pausar", Z.VEREDITO_NAO_FIZ].every((v) => calc(Object.assign(base(), { veredito6B: v, qCapital: "tenho" })).encaixe.every((x) => x.status === "condicao")) && /A 6B não foi feita/.test(calc(Object.assign(base(), { veredito6B: Z.VEREDITO_NAO_FIZ })).encaixe[0].motivos.join()));
t("a modalidade 3 nunca bloqueia (nem com tudo contra)", calc(Object.assign(base(), { situacao: "ideia", qInfra: "nao", qDividir: "nao", qCapital: "nao", qConduzir: "nao", limite7: null, veredito6B: "Redesenhar" })).encaixe[2].status === "condicao");
t("quem já opera: nota positiva na 1 («já existe»), sem mudar o status", (() => { const x = calc(Object.assign(base(), { situacao: "opero" })).encaixe[0]; return x.status === "encaixa" && /já existe/.test(x.notas[0]); })());
t("a ficha nunca escolhe: preferida vazia ao abrir, mesmo com tudo respondido e a página 7 no caminho «conversar com a Zion»", (() => { const E = Object.assign(base(), { querResolver: ["renda"], condicaoArea: "condicao", dedicacao: "operar" }); Z.aplicarLeituras(E, { p7: Z.lerPagina7({ respostas: { decisao: "avancar", socio: "dinheiro" }, resumo: { dados: { caminho: "zion", pedido: 500000 } } }) }); calc(E); return E.preferida === null && E.alternativa === null && Z.estadoInicial(HOJE).preferida === null && E.instrumentoEntender === null; })());

/* ================= 4. O quadro: lados por modalidade e proibições (PLANO 6.0.6 a 6.0.8) ================= */
const Q3 = Object.assign(base(), { preferida: 3 });
t("modalidade 3: o lado «zion» é recusado (a Zion não é sócia)", !Z.setLado(Q3, 7, "zion").ok && !Z.ladosPermitidos(Q3, 7).includes("zion") && /fornecedor/.test(Z.setLado(Q3, 7, "zion").motivo));
const Q1 = Object.assign(base(), { preferida: 1 });
t("modalidade 1: o lado «investidor» é recusado (dono e Zion)", !Z.setLado(Q1, 7, "investidor").ok && !Z.ladosPermitidos(Q1, 7).includes("investidor"));
t("modalidade 2: os três lados existem (você, Zion, investidor)", ["voce", "zion", "investidor", "a_definir"].every((l) => Z.ladosPermitidos(Object.assign(base(), { preferida: 2 }), 9).includes(l)));
t("item 1 (a área) só aceita o lado da pessoa, nas três modalidades", [1, 2, 3].every((m) => { const E = Object.assign(base(), { preferida: m }); return Z.ladosPermitidos(E, 1).join() === "voce" && !Z.setLado(E, 1, "zion").ok && !Z.setLado(E, 1, "a_definir").ok && E.quadro[0].lado === "voce"; }));
t("«já existe» só aparece com «já opero» ou com algo marcado em qInfraExiste", !Z.ladosPermitidos(base(), 3).includes("existe") && Z.ladosPermitidos(Object.assign(base(), { situacao: "opero" }), 3).includes("existe") && Z.ladosPermitidos(Object.assign(base(), { qInfraExiste: ["energia"] }), 3).includes("existe") && !Z.ladosPermitidos(Object.assign(base(), { qInfraExiste: ["nada"] }), 3).includes("existe"));
t("trocar a preferida para 3 com a Zion no quadro trava a tela do quadro, com o motivo", (() => { const E = ex(); E.preferida = 3; return /a Zion não é sócia/.test(Z.validarTela("quadro", E, HOJE)); })());
t("sugestão da modalidade 1 (PLANO 6.2.2): 1 a 6 você; 7, 13, 14, 15 Zion; 16 segue quem opera; o resto a definir; nenhum valor", (() => { const E = Object.assign(base(), { preferida: 1 }); const r = Z.sugerirQuadro(E, 1); return r.ok && E.quadro.map((q) => q.lado).join() === "voce,voce,voce,voce,voce,voce,zion,a_definir,a_definir,a_definir,a_definir,a_definir,zion,zion,zion,a_definir,a_definir,a_definir" && E.quadro.every((q) => q.valor === "") && E.quadro.slice(1).every((q) => q.sugerido); })());
t("sugestão da 1 com energia e água já existentes: itens 3 e 4 «já existe»", (() => { const E = Object.assign(base(), { preferida: 1, qInfraExiste: ["energia", "agua"] }); Z.sugerirQuadro(E, 1); return E.quadro[2].lado === "existe" && E.quadro[3].lado === "existe" && E.quadro[4].lado === "voce"; })());
t("sugestão da 2: só a área e quem opera; todo o resto a definir", (() => { const E = Object.assign(base(), { preferida: 2, opera: "eu" }); Z.sugerirQuadro(E, 2); return E.quadro[0].lado === "voce" && E.quadro[15].lado === "voce" && E.quadro.filter((q) => q.id !== 1 && q.id !== 16).every((q) => q.lado === "a_definir"); })());
t("sugestão da 3: formação, marca e sistema com você («você contrata»); nenhum lado Zion", (() => { const E = Object.assign(base(), { preferida: 3, opera: "gerente_zion" }); Z.sugerirQuadro(E, 3); return [13, 14, 15].every((id) => E.quadro[id - 1].lado === "voce") && !E.quadro.some((q) => q.lado === "zion") && E.quadro[15].lado === "a_definir"; })());
t("o botão de sugestão não sobrescreve um lado escolhido pela pessoa sem confirmação", (() => { const E = Object.assign(base(), { preferida: 1 }); Z.setLado(E, 7, "a_definir"); const r = Z.sugerirQuadro(E, 1); const antes = E.quadro[6].lado; const r2 = Z.sugerirQuadro(E, 1, { confirmar: true }); return r.conflitos.join() === "7" && antes === "a_definir" && r2.conflitos.length === 0 && E.quadro[6].lado === "zion"; })());
t("quem opera sincroniza o item 16 (eu → você; gerente da Zion → Zion; depende e não sei → a definir)", (() => { const E = Object.assign(base(), { preferida: 1 }); const a = [["eu", "voce"], ["contratado_por_mim", "voce"], ["gerente_zion", "zion"], ["depende_do_caso", "a_definir"], [Z.NS, "a_definir"]].every(([o, l]) => Z.setOpera(E, o).ok && E.quadro[15].lado === l); return a; })());
t("na modalidade 3, «gerente formado pela Zion» e «depende do caso» são recusados", !Z.setOpera(Object.assign(base(), { preferida: 3 }), "gerente_zion").ok && !Z.setOpera(Object.assign(base(), { preferida: 3 }), "depende_do_caso").ok && Z.validarTela("opera", Object.assign(base(), { preferida: 3, opera: "gerente_zion" }), HOJE) !== "");
t("item com valor precisa de origem; «em branco» sem valor; marca, sistema e operação ficam sem valor", (() => { const E = ex(); E.quadro[1].origem = "branco"; const e1 = Z.validarTela("quadro", E, HOJE); const E2 = ex(); E2.quadro[13].valor = "1.000"; E2.quadro[13].origem = "estimativa"; const e2 = Z.validarTela("quadro", E2, HOJE); return /diga de onde vem o valor/.test(e1) && /sem valor no quadro/.test(e2); })());
t("quadro sem lado num item trava («a definir» vale)", (() => { const E = ex(); E.quadro[8].lado = null; return /Escolha o lado/.test(Z.validarTela("quadro", E, HOJE)); })());

/* ================= 5. Somas: bordas (PLANO 6.2.3) ================= */
t("item sem valor não entra na soma e desliga a conferência", (() => { const E = ex(); E.quadro[8].valor = ""; E.quadro[8].origem = null; const s = calc(E).somas; return s.soma.a_definir === 265755.02 && s.difCapex === null && s.completoSemGiro === false && s.semValor.a_definir === 1; })());
t("difCapex = 0,01 bate; 0,02 não bate (alerta Q1)", (() => { const a = ex(); a.capex = "791.130,99"; const b = ex(); b.capex = "791.130,98"; const sa = calc(a).somas, sb = calc(b).somas; return sa.difCapex === 0.01 && sa.bateCapex === true && sb.difCapex === 0.02 && sb.bateCapex === false && al(b).includes("Q1") && !al(a).includes("Q1"); })());
t("Q1 traz a diferença em reais", Z.alertas((() => { const b = ex(); b.capex = "780.000"; return b; })()).find((x) => x.id === "Q1").txt.includes("R$ 11.131,00"));
t("a área nunca entra na soma, mesmo com o terreno de R$ 600 mil ao lado", S.soma.voce === 179200 && EX.terreno === 600000);
t("sem a 6A (CAPEX vazio), nenhuma conferência e nenhum alerta Q1", (() => { const E = ex(); E.capex = ""; const s = calc(E).somas; return s.difCapex === null && !al(E).includes("Q1"); })());
t("somas sem percentual: nenhum campo de somas é proporção ou divisão", Object.keys(S).every((k) => !/pct|percent|particip|divis|propor/i.test(k)) && Object.keys(S.soma).length === 6);

/* ================= 6. Documentos (PLANO 6.1 tela 7 e 6.2.5) ================= */
t("documento «tenho» com data futura é recusado", (() => { const E = ex(); E.documentos[0].data = "2026-11-29"; return /não pode ser no futuro/.test(Z.validarTela("documentos", E, HOJE)); })());
t("documento «falta» com prazo em hoje + 180 é aceito; + 181 é recusado; sem quem é recusado", (() => { const a = ex(); a.documentos[2].prazo = Z.somaDias(HOJE, 180); const b = ex(); b.documentos[2].prazo = Z.somaDias(HOJE, 181); const c = ex(); c.documentos[2].quem = ""; return Z.validarTela("documentos", a, HOJE) === "" && /180 dias/.test(Z.validarTela("documentos", b, HOJE)) && /com quem/.test(Z.validarTela("documentos", c, HOJE)); })());
t("prazo de documento vencido: entra na lista «prazo passou» e pede um novo prazo", (() => { const E = ex(); E.documentos[4].prazo = "2026-11-20"; const d = calc(E).docs; return d.prazoPassou.join() === "Certidões do imóvel e do proprietário" && /passou/.test(Z.validarTela("documentos", E, HOJE)); })());
t("matrícula ou CAR em «falta» = falta crítica (D1) e ação ordem 1", (() => { const E = ex(); E.documentos[1] = { id: 2, status: "falta", data: "", quem: "Marina", prazo: "2026-12-10" }; const c = calc(E); return c.docs.faltaCritico && al(E)[1] === "D1" && Z.acaoSugerida(E, c).ordem === 1; })());
t("laudo de avaliação começa em «não se aplica»; documentos 1 a 4 vêm marcados da página 1", (() => { const E = Z.estadoInicial(HOJE); const v = Z.aplicarLeituras(E, { p1: Z.lerPagina1({ respostas: { documentos: ["matricula", "car"] } }) }); return E.documentos[11].status === "nao_se_aplica" && E.documentos[0].status === "tenho" && E.documentos[1].status === "tenho" && E.documentos[2].status === null && v.doc1 === "página 1"; })());

/* ================= 7. Perguntas automáticas (PLANO 6.2.4) ================= */
t("«não sei» em como a área entra → pergunta ao advogado, sem duplicar se já marcada", (() => { const E = ex(); E.perguntasAdvogado = [0, 1, 4]; const p = calc(E).perguntas; return p.advogado.filter((x) => x.t === Z.AUTO.areaNaoSei).length === 1 && p.nAdvogado === 3; })());
t("área como condição + capital → pergunta ao advogado e alerta A2", (() => { const E = ex(); E.areaEntra = "capital"; const p = calc(E).perguntas; return p.advogado.some((x) => x.t === Z.AUTO.areaCapital) && al(E).includes("A2"); })());
t("garantia da página 7 «terreno» → pergunta da garantia (sem duplicar) e alerta G1", (() => { const E = ex(); E.garantia7 = "terreno"; E.perguntasAdvogado = [7, 1, 4]; const p = calc(E).perguntas; return p.advogado.filter((x) => x.t === Z.AUTO.garantia).length === 1 && al(E).includes("G1"); })());
t("quem opera «depende» ou «não sei» → pergunta à Zion (sem duplicar se marcada)", (() => { const E = ex(); E.perguntasZion = [0, 1, 4]; const p = calc(E).perguntas; return p.zion.filter((x) => x.t === Z.AUTO.opera).length === 1; })());
t("veredito Avançar: sem a pergunta «conta em Redesenhar»", !calc(Object.assign(ex(), { veredito6B: "Avançar" })).perguntas.zion.some((x) => /Redesenhar/.test(x.t)));
t("tela 8: menos de 3 perguntas ao advogado trava; as automáticas contam", (() => { const E = ex(); E.perguntasAdvogado = [1]; const e1 = Z.validarTela("perguntas", E, HOJE); E.perguntasAdvogado = [1, 4]; return /3 perguntas ao advogado/.test(e1) && Z.validarTela("perguntas", E, HOJE) === ""; })());
t("perguntas próprias: até 3, de 10 a 200 letras", (() => { const E = ex(); E.perguntasZionProprias = ["curta"]; const a = Z.validarTela("perguntas", E, HOJE); E.perguntasZionProprias = ["Pergunta minha número um?", "Pergunta minha número dois?", "Pergunta minha número três?", "Pergunta minha número quatro?"]; const b = Z.validarTela("perguntas", E, HOJE); E.perguntasZionProprias = ["Como fica a reserva do imprevisto?"]; return /10 a 200/.test(a) && /até 3/.test(b) && Z.validarTela("perguntas", E, HOJE) === "" && calc(E).perguntas.zion.some((x) => x.origem === "propria"); })());

/* ================= 8. Os 13 alertas, cada um disparando e não disparando ================= */
t("T1 com Pausar; não com Testar", al(Object.assign(ex(), { veredito6B: "Pausar" }))[0] === "T1" && !al(Object.assign(ex(), { veredito6B: "Testar" })).includes("T1"));
t("A2 (alerta jurídico): «a área continua minha» × «no capital da sociedade», primeiro depois de T1, com «Integralizar é transferir»", (() => { const E = ex(); E.areaEntra = "capital"; const L = Z.alertas(E); return L.map((a) => a.id).slice(0, 2).join() === "T1,A2" && /Integralizar é transferir a área à sociedade/.test(L[1].txt) && /advogado/.test(L[1].txt) && L[1].tipo === "critico"; })());
t("A2 não dispara com contrato de uso nem quando a área não é condição", !al(Object.assign(ex(), { areaEntra: "uso" })).includes("A2") && !al(Object.assign(ex(), { areaEntra: "capital", condicaoArea: "nao_condicao" })).includes("A2"));
t("T2: sem 6B e sem 6A (não bloqueia); com só a 6A, não", (() => { const E = ex(); E.tem6A = false; E.tem6B = false; const a = al(E); E.tem6A = true; return a.includes("T2") && !al(E).includes("T2") && Z.validarTela("parte", Object.assign(Z.estadoInicial(HOJE), { veredito6B: Z.VEREDITO_NAO_FIZ }), HOJE) === ""; })());
t("S1 com preferida 2; não com a 3", al(Object.assign(ex(), { preferida: 2, alternativa: 3 })).includes("S1") && !al(Object.assign(ex(), { preferida: 3, alternativa: 1 })).includes("S1"));
t("M1: preferida 1 sem infraestrutura", al(Object.assign(ex(), { qInfra: "nao" })).includes("M1") && !al(EX).includes("M1"));
t("M3: preferida 3 com o limite de perda em branco; com o limite escrito, não", al(Object.assign(ex(), { preferida: 3, alternativa: 1 })).includes("M3") && !al(Object.assign(ex(), { preferida: 3, alternativa: 1, limite7: 120000 })).includes("M3"));
t("I1: sem terreno e preferida 1 ou 2", al(Object.assign(ex(), { situacao: "ideia" })).includes("I1") && !al(Object.assign(ex(), { situacao: "ideia", preferida: 3, alternativa: 1 })).includes("I1"));
t("G1: garantia «ambos»; «não sei» da Marina não dispara", al(Object.assign(ex(), { garantia7: "ambos" })).includes("G1") && !al(EX).includes("G1"));
t("A1 e O1 somem quando a área e quem opera estão respondidos", (() => { const E = ex(); E.areaEntra = "uso"; Z.setOpera(E, "eu"); const a = al(E); return !a.includes("A1") && !a.includes("O1"); })());
t("P1: já opero sem nenhum item «já existe»; some ao marcar um", (() => { const E = Object.assign(ex(), { situacao: "opero" }); const a = al(E); Z.setLado(E, 3, "existe"); return a.includes("P1") && !al(E).includes("P1"); })());
t("os 13 alertas do plano dispararam ao menos uma vez nos testes", Z.ORDEM_ALERTAS.length === 13 && Z.ORDEM_ALERTAS.every((id) => disparados.has(id)), Z.ORDEM_ALERTAS.filter((id) => !disparados.has(id)));
t("a ordem dos alertas é a do plano (T1, A2, D1, T2, S1, M1, M3, I1, G1, A1, Q1, O1, P1)", (() => { const E = Object.assign(ex(), { veredito6B: "Pausar", areaEntra: "capital", situacao: "ideia", qInfra: "nao", garantia7: "terreno", tem6A: false, tem6B: false, capex: "1" }); E.documentos[0].status = "falta"; E.documentos[0].quem = "x"; return al(E).join() === "T1,A2,D1,T2,S1,M1,I1,G1,Q1,O1"; })());
t("INFO fixo: «A Zion avalia cada caso», «não é oferta de investimento» e «não envia nada»", /A Zion avalia cada caso/.test(Z.INFO.txt) && /Não é oferta de investimento/.test(Z.INFO.txt) && Z.INFO.naoEnvia === "Esta ficha não envia nada: o PDF fica só com você.");

/* ================= 9. Ações de 30 dias (PLANO 6.5) ================= */
const ordem = (E) => Z.acaoSugerida(E, calc(E)).ordem;
t("ordem 2 sem os redesenhos quando a 6B não é Redesenhar nem Pausar", (() => { const E = Object.assign(ex(), { veredito6B: "Avançar" }); const a = Z.acaoSugerida(E, calc(E)); return a.ordem === 2 && a.acao === "Cadastrar o terreno no banco de áreas da Zion, anexando o Dossiê e a página 7A."; })());
t("ordem 3: cadastro feito e 6B em Redesenhar", ordem(Object.assign(ex(), { cadastro: "feito", dataCadastro: "2026-11-27" })) === 3);
t("ordem 4: cadastro feito, 6B Avançar, área «não sei» (ou A2)", ordem(Object.assign(ex(), { cadastro: "feito", veredito6B: "Avançar" })) === 4 && ordem(Object.assign(ex(), { cadastro: "feito", veredito6B: "Avançar", areaEntra: "capital" })) === 4);
t("ordem 5: documentos faltando; ordem 6: nada faltando", (() => { const a = Object.assign(ex(), { cadastro: "feito", veredito6B: "Avançar", areaEntra: "uso" }); const b = clone(a); b.documentos.forEach((d) => { if (d.status === "falta") { d.status = "tenho"; d.data = "2026-11-01"; } }); return ordem(a) === 5 && ordem(b) === 6; })());
t("as seis ações têm verificação", Object.keys(Z.ACOES).length === 6 && Z.VERIFICACOES.length === 6 && Z.VERIFICACOES.every((v) => v.length >= 10));

/* ================= 10. Telas e critério (PLANO 6.6) ================= */
t("prazo da ação em hoje + 30 é aceito; + 31 é recusado; ontem é recusado", Z.prazoOk(Z.somaDias(HOJE, 30), HOJE) && !Z.prazoOk(Z.somaDias(HOJE, 31), HOJE) && !Z.prazoOk(Z.somaDias(HOJE, -1), HOJE));
t("tela 9: «vou fazer» até hoje + 30; «feito» sem data futura", Z.validarTela("proximo", Object.assign(ex(), { dataPlanejada: Z.somaDias(HOJE, 31) }), HOJE) !== "" && Z.validarTela("proximo", Object.assign(ex(), { cadastro: "feito", dataCadastro: "2026-11-29" }), HOJE) !== "" && Z.validarTela("proximo", Object.assign(ex(), { cadastro: "feito", dataCadastro: "2026-11-28" }), HOJE) === "");
t("tela 3: preferida vazia trava com «A ficha não escolhe por você»; alternativa igual à preferida trava; motivo curto trava", /não escolhe por você/.test(Z.validarTela("modalidades", Object.assign(ex(), { preferida: null }), HOJE)) && Z.validarTela("modalidades", Object.assign(ex(), { alternativa: 1 }), HOJE) !== "" && Z.validarTela("modalidades", Object.assign(ex(), { motivo: "curto" }), HOJE) !== "");
t("tela 3: «nada disso ainda» não combina com outro item", Z.validarTela("modalidades", Object.assign(ex(), { qInfraExiste: ["nada", "agua"] }), HOJE) !== "");
t("tela 2: «outro» pede texto; horizonte de 1 a 50 anos inteiro, ou não sei", Z.validarTela("resolver", Object.assign(ex(), { querResolver: ["outro"] }), HOJE) !== "" && Z.validarTela("resolver", Object.assign(ex(), { horizonteAnos: "51" }), HOJE) !== "" && Z.validarTela("resolver", Object.assign(ex(), { horizonteAnos: "20" }), HOJE) === "" && Z.validarTela("resolver", Object.assign(ex(), { horizonteAnos: "2,5" }), HOJE) !== "");
t("tela 6: menos de 3 pontos por escrito trava; «não sei» vale em como a área entra", Z.validarTela("sociedade", Object.assign(ex(), { querEscrito: ["prazo", "como_sai"] }), HOJE) !== "" && Z.validarTela("sociedade", EX, HOJE) === "");
t("o selo não exige Avançar, cadastro feito nem advogado consultado", (() => { const E = Object.assign(ex(), { pdfBaixado: true }); return E.veredito6B === "Redesenhar" && E.cadastro !== "feito" && E.d3 === "nao" && Z.criterio(E, null, HOJE).ok; })());
t("estado inicial: nada pré-preenchido além da área do lado da pessoa e do laudo em «não se aplica»", (() => { const E = Z.estadoInicial(HOJE); const C0 = Z.criterio(E, null, HOJE); return E.quadro.filter((q) => q.lado).length === 1 && E.documentos.filter((d) => d.status).length === 1 && E.perguntasZion.length === 0 && E.preferida === null && C0.faltas.length === 11; })());

/* ================= 11. Leituras tolerantes (6A, 6B, 7, 5, 1, Marco Zero e página 6) ================= */
const P6A = { resumo: { data: "2026-11-27", dados: { capex_fase: 791131, giro: 40787.38, investimento_total: 831918.38, terreno: 600000, unidades: 3, unidades_projeto: 5, parte1: 36000, parte2: 128200, parte3: 428400, parte4: 72000, parte5: 10740, parte6: 12600, reserva: 103191 } } };
const P6B = { resumo: { data: "2026-11-28", dados: { veredito_sugerido: "Redesenhar", veredito_pessoa: "Redesenhar", criterio_parar: "Se nenhum redesenho passar de 12 para 8 anos com premissas provadas, eu não assino a obra.", sobra: [57819.79, 108732.53, 175140.44], investimento_6b: 844655.02, giro_6b: 53524.02, menor_acum: -22356.81, volta_escada: [15.01, 8.2, 5.3] } } };
const P7 = { respostas: { decisao: "avancar", socio: "nao", garantia: "nao_sei", falta: ["dinheiro"], criterio: "x" }, resumo: { data: "2026-11-20", dados: { pedido: 690529.18, limite: null, caminho: "sozinho", participacao_ilustrativa: 0.4173, pagina_fraca: 1 } } };
const P5 = { resumo: { dados: { unidades_fase1: 3, unidades_projeto_completo: 5, area_usavel: 15000 } }, respostas: { escopo: ["entra", "espera"] } };
const P1 = { respostas: { area_matricula: "50000", preco_terreno: "600000", documentos: ["matricula", "car", "inventado"], limite_infra: "10" } };
const P6 = { resumo: { v: "avancar", dados: { total: 690529.18 } } };
const comDadosNaRaiz = (o) => { const d = o.resumo && o.resumo.dados; const r = Object.assign({}, o); delete r.resumo; return Object.assign(r, { dados: d }); };
t("6A: com resumo.dados, com dados na raiz, JSON quebrado e ausente", Z.lerPagina6A(P6A).capex === 791131 && Z.lerPagina6A(JSON.stringify(comDadosNaRaiz(P6A))).partes.parte3 === 428400 && Z.lerPagina6A("{quebrado") === null && Z.lerPagina6A(null) === null && Z.lerPagina6A("{}").temDados === false);
t("6B: veredito da pessoa; vazio usa o sugerido; dados na raiz; JSON quebrado", (() => { const b = clone(P6B); b.resumo.dados.veredito_pessoa = null; b.resumo.dados.veredito_sugerido = "Testar"; return Z.lerPagina6B(P6B).veredito === "Redesenhar" && Z.lerPagina6B(b).veredito === "Testar" && Z.lerPagina6B(comDadosNaRaiz(P6B)).sobra === 57819.79 && Z.lerPagina6B("[") === null && Z.lerPagina6B(undefined) === null; })());
t("página 7: decisão, sócio, garantia, caminho, pedido e limite; JSON quebrado e ausente", (() => { const p = Z.lerPagina7(JSON.stringify(P7)); return p.decisao === "avancar" && p.socio === "nao" && p.garantia === Z.NS && p.caminho === "sozinho" && p.pedido === 690529.18 && p.limite === null && Z.lerPagina7("{") === null && Z.lerPagina7(null) === null && Z.lerPagina7(comDadosNaRaiz(P7)).pedido === 690529.18; })());
t("página 7: participacao_ilustrativa nunca é lida (nada dela no objeto lido nem no estado)", (() => { const p = Z.lerPagina7(P7); const E = Z.estadoInicial(HOJE); Z.aplicarLeituras(E, { p7: p }); const j = JSON.stringify(p) + JSON.stringify(E) + JSON.stringify(Z.resumoDados(E, calc(E))); return !/particip/i.test(j) && !/0\.4173|41,7|41\.7/.test(j); })());
t("página 5 e página 1: tolerantes; documento inventado ignorado", Z.lerPagina5(P5).unidadesFase === 3 && Z.lerPagina5(P5).escopo.length === 2 && Z.lerPagina5("x") === null && Z.lerPagina1(P1).documentos.join() === "matricula,car" && Z.lerPagina1(P1).precoTerreno === 600000 && Z.lerPagina1("{") === null && Z.lerPagina1(comDadosNaRaiz(P1)).areaMatricula === 50000);
t("Marco Zero: situação lida, valor estranho ignorado, JSON quebrado", Z.lerMarcoZero('{"situacao":"opero"}').situacao === "opero" && Z.lerMarcoZero('{"situacao":"x"}').situacao === null && Z.lerMarcoZero("{") === null);
const EL = Z.estadoInicial(HOJE);
const veio = Z.aplicarLeituras(EL, { p6a: Z.lerPagina6A(P6A), p6b: Z.lerPagina6B(P6B), p7: Z.lerPagina7(P7), p5: Z.lerPagina5(P5), p1: Z.lerPagina1(P1), p6: Z.lerPagina6(P6) });
t("leituras: investimento da 6B (não o da 6A nem o da página 6), CAPEX da 6A, com a origem", EL.investimento === "844.655,02" && EL.investimentoOrigem === "6B" && veio.investimento === "6B" && EL.capex === "791.131" && EL.capexOrigem === "6A" && EL.giro === 53524.02 && EL.giroOrigem === "6B");
t("leituras: veredito Redesenhar da 6B, página 7 (avançar, não preciso de sócio, limite em branco), unidades da 6A", EL.veredito6B === "Redesenhar" && EL.decisao7 === "avancar" && EL.socio7 === "nao" && EL.limite7 === null && EL.unidadesFase === 3 && EL.unidadesProjeto === 5 && EL.terreno === 600000 && EL.tem6A && EL.tem6B && EL.tem7 && EL.data6B === "2026-11-28");
t("leituras: nunca escolhem modalidade, lado, quem opera, como a área entra nem cadastro", EL.preferida === null && EL.alternativa === null && EL.opera === null && EL.areaEntra === null && EL.cadastro === null && EL.quadro.filter((q) => q.lado).length === 1);
t("sem a 6B: veredito «não fiz», veredito e total da página 6 mostrados com a origem", (() => { const E = Z.estadoInicial(HOJE); const v = Z.aplicarLeituras(E, { p6: Z.lerPagina6(P6) }); return E.veredito6B === Z.VEREDITO_NAO_FIZ && E.veredito6Pagina === "Avançar" && E.investimento === "690.529,18" && v.investimento === "página 6" && al(Object.assign(E, { situacao: "terreno" })).includes("T2"); })());
t("sem 6B, a 6A dá o investimento total; nada sobrescreve o que a pessoa digitou", (() => { const E = Z.estadoInicial(HOJE); E.capex = "500.000"; Z.aplicarLeituras(E, { p6a: Z.lerPagina6A(P6A) }); return E.capex === "500.000" && E.investimento === "831.918,38" && E.investimentoOrigem === "6A"; })());
t("tudo ausente: nenhuma leitura, veredito «não fiz», sem erro", (() => { const E = Z.estadoInicial(HOJE); const v = Z.aplicarLeituras(E, { p6a: null, p6b: Z.lerPagina6B("{"), p7: null, p5: null, p1: null, p6: null }); return Object.keys(v).length === 0 && E.veredito6B === Z.VEREDITO_NAO_FIZ && !E.tem6A && !E.tem6B; })());

/* ================= 12. resumo.dados (PLANO 6.8) e as proibições de número ================= */
const RD = Z.resumoDados(Object.assign(clone(EX), { pdfBaixado: true }), C);
const CHAVES68 = ["situacao", "veredito_6b", "investimento", "capex", "decisao_7", "quer_resolver", "condicao_area", "dedicacao", "horizonte_anos", "encaixe", "preferida", "alternativa", "motivo", "quadro", "soma_voce", "soma_zion", "soma_investidor", "soma_a_definir", "soma_existe", "n_a_definir", "total_sem_giro", "total_com_giro", "dif_capex", "opera", "area_entra", "instrumento_entender", "quer_escrito", "documentos", "n_falta", "falta_critico", "perguntas_zion", "perguntas_advogado", "pergunta_contador", "cadastro", "data_cadastro", "acao30", "prazo", "verificacao", "alertas", "exemplo"];
t("resumo.dados com todas as chaves do plano 6.8", CHAVES68.every((k) => k in RD), CHAVES68.filter((k) => !(k in RD)));
t("resumo.dados: nenhuma chave participacao*, divisao* ou *_pct (em nenhum nível)", (() => { const ks = []; const anda = (o) => { if (o && typeof o === "object") Object.keys(o).forEach((k) => { if (!Array.isArray(o)) ks.push(k); anda(o[k]); }); }; anda(RD); return ks.every((k) => !/^participacao|^divisao|_pct$/.test(k)); })());
t("resumo.dados da Marina: somas, total, quadro de 18, 12 documentos, encaixe, alertas", RD.soma_voce === 179200 && RD.soma_zion === 321700 && RD.soma_a_definir === 343755.02 && RD.total_com_giro === 844655.02 && RD.dif_capex === 0 && RD.n_a_definir === 8 && RD.quadro.length === 18 && RD.documentos.length === 12 && RD.encaixe.length === 3 && RD.alertas.join() === "T1,S1,A1,O1" && RD.preferida === 1 && RD.alternativa === 3 && RD.exemplo === true && RD.n_falta === 5);
t("resumo.dados é JSON puro", JSON.stringify(JSON.parse(JSON.stringify(RD))) === JSON.stringify(RD));
const PT = Z.paginaTexto(EX, C, HOJE), linhasPT = PT.flatMap((s) => [s.titulo].concat(s.linhas));
t("página 7A: nenhum percentual («número + %») em lugar nenhum do texto", linhasPT.every((l) => !/\d\s*%/.test(l)), linhasPT.filter((l) => /\d\s*%/.test(l)));
t("página 7A: nenhuma divisão de um lado pelo total («÷», «/ total», «proporção de»)", linhasPT.every((l) => !/÷|\/\s*total|proporção de|fica com \d/i.test(l)));
t("página 7A: traz as somas em reais, as duas conferências e o aviso «sem número de divisão»", linhasPT.some((l) => /Você: R\$ 179\.200,00 · Zion: R\$ 321\.700,00 · A definir: R\$ 343\.755,02/.test(l)) && linhasPT.some((l) => /R\$ 791\.131,00 = CAPEX da 6A\. Bate\..*R\$ 844\.655,02 = investimento da 6B\. Bate\./.test(l)) && linhasPT.includes(Z.TEXTOS.semDivisao));
t("página 7A: «Material educativo» e «A Zion avalia cada caso» no aviso fixo", /Não é oferta de investimento nem proposta de parceria/.test(Z.TEXTOS.avisoFixo) && /A Zion avalia cada caso\.$/.test(Z.TEXTOS.avisoFixo));
t("«para o terreno de outra pessoa»: o lado «você» passa a se chamar «o dono»", Z.nomeLado("voce", true) === "O dono" && Z.paginaTexto(Object.assign(ex(), { paraOutro: true }), null, HOJE).flatMap((s) => s.linhas).some((l) => /O dono: R\$ 179\.200,00/.test(l)));

/* ================= 13. Textos: promessas proibidas e voz do curso ================= */
const textos = [];
const junta = (o) => { if (typeof o === "string") textos.push(o); else if (Array.isArray(o)) o.forEach(junta); else if (o && typeof o === "object") Object.values(o).forEach(junta); };
[Z.TEXTOS, Z.AJUDA, Z.MODALIDADES, Z.ITENS.map((i) => [i.nome, i.parte]), Z.DOCUMENTOS.map((d) => [d.nome, d.quem]), Z.PERGUNTAS_ZION, Z.PERGUNTAS_ADVOGADO, Z.PERGUNTA_CONTADOR, Z.AUTO, Z.QUER_RESOLVER, Z.CONDICAO_AREA, Z.DEDICACAO, Z.OPERA, Z.AREA_ENTRA, Z.INSTRUMENTO, Z.QUER_ESCRITO, Z.ETAPAS, Z.ACOES, Z.PROXIMOS, Z.INFO, Z.DIAG, Z.SITUACOES, Z.PERGUNTAS_ENCAIXE, Z.CADASTRO, Z.NOMES_TELAS].forEach(junta);
[EX, Object.assign(ex(), { areaEntra: "capital" }), Object.assign(ex(), { situacao: "ideia", preferida: 3, alternativa: 1 }), Object.assign(ex(), { situacao: "opero", veredito6B: "Pausar", garantia7: "ambos", qInfra: "nao" })].forEach((E) => {
  const x = calc(E); Z.alertas(E, x).forEach((a) => textos.push(a.tit, a.txt)); x.encaixe.forEach((m) => junta(m.motivos.concat(m.notas))); const s = Z.acaoSugerida(E, x); textos.push(s.acao, s.verificacao, Z.proximaEtapa(E), Z.significado(E, x)); junta(Z.paginaTexto(E, x, HOJE));
});
textos.push(Z.proximaEtapa({ turma: "acompanhamento" }));
t("varredura: nenhuma promessa proibida, número do roteiro de parceria, nome proibido, travessão ou percentual (" + textos.length + " textos)", textos.every(Z.textoSeguro), textos.filter((x) => !Z.textoSeguro(x)));
t("varredura: a própria varredura pega «retorno garantido», «sócio da Zion», «Land Bank», «até R$ 400 mil», «50%», «aprovado» e «aluno»", ["Retorno garantido", "você vira sócio da Zion", "o Land Bank Zion", "até R$ 400 mil por ano", "a divisão é 50% para cada", "parceria aprovada", "o aluno", "uma sociedade com a Zion"].every((x) => !Z.textoSeguro(x)));
t("SCP e SPE por extenso na primeira vez («sociedade em conta de participação, a SCP»)", /^Sociedade em conta de participação, a SCP/.test(Z.TEXTOS.scp) && /^Sociedade de propósito específico, a SPE/.test(Z.TEXTOS.spe) && /sociedade em conta de participação \(SCP\)/.test(Z.INSTRUMENTO[0].r));
t("aviso educativo do plano (5.1), com «A Zion avalia cada caso.»", /^Material educativo\. Não é oferta de investimento, proposta de parceria nem recomendação de sociedade/.test(Z.TEXTOS.aviso) && /A Zion avalia cada caso\.$/.test(Z.TEXTOS.aviso));
t("frase central do Pilar 7 e as frases fixas da lição", Z.TEXTOS.fraseCentral === "«O dinheiro muda de quem é o risco. Não muda a conta.» (Pilar 7, cap. 00)" && Z.TEXTOS.semDivisao === "Sem número de divisão: ela se define caso a caso, depois da análise e da conta (6A e 6B)." && Z.TEXTOS.juridico === "O modelo de cada caso é definido com advogado e contador." && /cotação fictícia da 6A/.test(Z.TEXTOS.cabanas));
t("título, página, promessa e lembretes", Z.TEXTOS.tituloCompleto === "Faça agora · A sua parceria" && Z.TEXTOS.pagina === "Página 7A · Parcerias" && /^Aprenda o passo a passo para estruturar uma parceria/.test(Z.TEXTOS.promessa) && Z.TEXTOS.dossie === "Salve o PDF da página 7A na pasta Meu Dossiê, ao lado da página 7." && Z.TEXTOS.naoEnvia === "Esta ficha não envia nada: o PDF fica só com você.");
t("o cadastro é só um link (o mesmo do Pilar 7 e do Kit)", Z.LINK_CADASTRO === "https://airtable.com/appNazhHg9mqWAt9h/pageylHbg89JNYm81/form" && /pageylHbg89JNYm81/.test(fs.readFileSync(path.resolve(__dirname, "../../../../docs/trilha1/apresentacao/pilar7-aula/index.html"), "utf8")));
t("dados da ficha íntegros: 18 itens, 12 documentos, 10 + 12 perguntas, 3 modalidades, 6 etapas, 10 pontos por escrito", Z.ITENS.length === 18 && Z.ITENS.every((x, k) => x.id === k + 1) && Z.DOCUMENTOS.length === 12 && Z.PERGUNTAS_ZION.length === 10 && Z.PERGUNTAS_ADVOGADO.length === 12 && Z.MODALIDADES.length === 3 && Z.ETAPAS.length === 6 && Z.QUER_ESCRITO.length === 10 && Z.TELAS.length === Z.NOMES_TELAS.length);
t("formatação pt-BR", brl(343755.02) === "R$ 343.755,02" && Z.paraNumero("844.655,02") === 844655.02 && Z.paraNumero("791.131") === 791131 && Z.dataBR("2026-12-28") === "28/12/2026");

/* ================= 14. A página pública usa esta mesma lógica ================= */
const PUB = path.resolve(__dirname, "../../../../docs/trilha1/pilar7a");
if (fs.existsSync(path.join(PUB, "index.html"))) {
  const html = fs.readFileSync(path.join(PUB, "index.html"), "utf8");
  const semScript = html.replace(/<script[\s\S]*?<\/script>/g, "").replace(/<style[\s\S]*?<\/style>/g, "");
  t("cópia pública de logic.js idêntica à de src/", fs.existsSync(path.join(PUB, "logic.js")) && fs.readFileSync(path.join(PUB, "logic.js"), "utf8") === fs.readFileSync(path.resolve(__dirname, "../src/logic.js"), "utf8"));
  t("a página carrega logic.js", /<script src="logic\.js"><\/script>/.test(html));
  t("a página não envia dados (sem fetch, XMLHttpRequest, sendBeacon, webhook, form)", !/fetch\(|XMLHttpRequest|sendBeacon|FEEDBACK_URL|webhook|<form/i.test(html));
  t("a página usa o jsPDF 2.5.1 do cdnjs, como a 6A e a 6B", /cdnjs\.cloudflare\.com\/ajax\/libs\/jspdf\/2\.5\.1\/jspdf\.umd\.min\.js/.test(html));
  t("a página salva só na chave zion-t1-pilar7a, com try/catch", /"zion-t1-pilar7a"/.test(html) && /try\s*\{\s*window\.localStorage\.setItem\(CHAVE/.test(html) && (html.match(/localStorage\.setItem\(/g) || []).length === 1 && !/removeItem\("zion-t1-pilar(6a|6b|7)"/.test(html));
  t("a página lê 6A, 6B, página 7, página 5, página 1, página 6 e Marco Zero", ["zion-t1-pilar6a", "zion-t1-pilar6b", "zion-t1-pilar7", "zion-t1-pilar5", "zion-t1-aula1", "zion-t1-pilar6", "zion-t1-marco-zero"].every((k) => html.includes('"' + k + '"')));
  t("a página nunca menciona participacao_ilustrativa", !/participacao/i.test(html));
  t("título da página: Faça agora · A sua parceria; link do cadastro", /<title>Faça agora · A sua parceria<\/title>/.test(html) && /LINK_CADASTRO/.test(html));
  t("identidade da ficha da 6A e da 6B (Playfair Display, Inter, #16261C, #E0BE5E)", /Playfair\+Display/.test(html) && /Inter/.test(html) && /#16261C/.test(html) && /#E0BE5E/.test(html));
  t("varredura da página: nenhuma promessa proibida, noindex", Z.textoSeguro(semScript) && /noindex/.test(html));
} else t("página pública docs/trilha1/pilar7a/index.html existe", false);

console.log(`\n${ok} testes aprovados, ${fal} falharam (lógica das parcerias, página 7A).`);
process.exit(fal ? 1 : 0);
