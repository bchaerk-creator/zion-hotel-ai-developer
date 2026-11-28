// Teste de ponta a ponta da ficha "Faça agora · A sua parceria" (página 7A) no celular (iPhone 13, Playwright).
// Uso: node producao/trilha1-aprofundamento/03-parcerias/tests/test_e2e.js [caminho/jspdf.umd.min.js]
// Sobe um servidor local de docs/ na porta 8790 e serve o jsPDF 2.5.1 do pacote npm no lugar do cdnjs (bloqueado aqui).
// Três casos: (1) sem as outras páginas no aparelho: o botão «Exemplo ilustrativo», mudanças à mão, alertas, PDF, recarregar,
//             refazer e o caminho à mão sem a 6A e a 6B; (2) com a 6A, a 6B, as páginas 7, 5 e 1 e o Marco Zero semeados
//             (leitura presente, sem alterá-las, sem ler participacao_ilustrativa); (3) 6B com JSON quebrado e só a página 6.
"use strict";
const { chromium, devices } = require("playwright");
const fs = require("fs"), path = require("path"), { spawn } = require("child_process");
const Z = require("../src/logic.js");
const RAIZ = path.resolve(__dirname, "../../../..");
const DOCS = path.join(RAIZ, "docs");
const OUT = path.resolve(__dirname, "../demonstracao");
const TMP = path.join(process.env.PARC_E2E_TMP || require("os").tmpdir(), "parc-e2e");
const PORTA = 8790, URL = `http://localhost:${PORTA}/trilha1/pilar7a/`;
const JSPDF_PADRAO = "/tmp/claude-0/-home-user-zion-hotel-ai-developer/91bcceae-fc21-575c-a018-9785e7142343/scratchpad/jspdf/node_modules/jspdf/dist/jspdf.umd.min.js";
function acharJsPDF() {
  const cands = [process.argv[2], process.env.JSPDF, JSPDF_PADRAO];
  try { cands.push(require.resolve("jspdf/dist/jspdf.umd.min.js", { paths: [__dirname, process.cwd()] })); } catch (e) {}
  for (const c of cands) if (c && fs.existsSync(c)) return c;
  throw new Error("jsPDF não encontrado: passe o caminho de jspdf.umd.min.js (npm install jspdf@2.5.1 numa pasta de trabalho).");
}
const JSPDF = fs.readFileSync(acharJsPDF(), "utf8");
let ok = 0, fal = 0;
const log = (b, m) => { b ? ok++ : fal++; console.log((b ? "  ok  " : "  FALHOU  ") + m); };
fs.mkdirSync(OUT, { recursive: true }); fs.mkdirSync(TMP, { recursive: true });

/* As páginas da Marina como as fichas gravam (6A, 6B, 7, 5, 1, Marco Zero). */
const PAG6A = { versao: 2, pilar: "6A", perfil: { nome: "Marina", cidade: "" }, respostas: { projeto: "Cabanas da Marina" }, atualizado: "2026-11-27T12:00:00.000Z",
  resumo: { pagina: "6A", data: "2026-11-27", dados: { unidades: 3, unidades_projeto: 5, capex_fase: 791131, giro: 40787.38, investimento_total: 831918.38, terreno: 600000, parte1: 36000, parte2: 128200, parte3: 428400, parte4: 72000, parte5: 10740, parte6: 12600, reserva: 103191 } } };
const PAG6B = { versao: 1, pilar: "6B", perfil: { nome: "Marina", cidade: "" }, respostas: { projeto: "Cabanas da Marina" }, atualizado: "2026-11-28T10:00:00.000Z",
  resumo: { pagina: "6B", data: "2026-11-28", dados: { veredito_sugerido: "Redesenhar", veredito_pessoa: "Redesenhar", criterio_parar: "Se nenhum redesenho passar de 12 para 8 anos com premissas provadas, eu não assino a obra.", sobra: [57819.79, 108732.53, 175140.44], investimento_6b: 844655.02, giro_6b: 53524.02, menor_acum: -22356.81, volta_escada: [15.01, 8.2, 5.3] } } };
const PAG7 = { versao: 1, pilar: 7, perfil: { nome: "Marina", cidade: "Cidade do exemplo", uf: "SC" }, atualizado: "2026-11-20T12:00:00.000Z",
  respostas: { decisao: "avancar", socio: "nao", garantia: "nao_sei", falta: ["dinheiro"], criterio: "Se o investimento passar de cerca de R$ 870 mil, eu ajusto." },
  resumo: { pilar: 7, data: "2026-11-20", v: "avancar", dados: { pedido: 690529.18, limite: null, caminho: "sozinho", participacao_ilustrativa: 0.4173, pagina_fraca: 1 } } };
const PAG5 = { versao: 1, pilar: 5, perfil: { nome: "Marina" }, respostas: { unidades_fase1: "3", unidades_projeto_completo: "5" }, resumo: { dados: { unidades_fase1: 3, unidades_projeto_completo: 5, area_usavel: 15000 } } };
const PAG1 = { tela: 9, respostas: { area_matricula: "50000", preco_terreno: "600000", documentos: ["matricula", "car"], limite_infra: "10" } };
const PAG6 = { versao: 1, pilar: 6, perfil: { nome: "Marina" }, resumo: { pilar: 6, v: "avancar", data: "2026-11-13", dados: { total: 690529.18 } } };
const MZ = { tela: 5, nome: "Marina", situacao: "terreno", dor: "" };

/** Os textos que o PDF escreve (operadores Tj), para conferir sem o lixo binário. */
function textosDoPDF(buf) {
  const s = buf.toString("latin1"), out = [];
  const re = /\(((?:\\.|[^\\)])*)\)\s*Tj/g; let m;
  while ((m = re.exec(s))) out.push(m[1].replace(/\\([()\\])/g, "$1"));
  return out.join("\n");
}

(async () => {
  const srv = spawn("python3", ["-m", "http.server", String(PORTA), "--bind", "127.0.0.1", "--directory", DOCS], { stdio: "ignore" });
  await new Promise((r) => setTimeout(r, 900));
  const b = await chromium.launch();
  const externos = [], erros = [];
  async function novoContexto() {
    const ctx = await b.newContext({ ...devices["iPhone 13"], deviceScaleFactor: 1, acceptDownloads: true });
    await ctx.route("**/*", (rt) => {
      const u = rt.request().url();
      if (u.startsWith(`http://localhost:${PORTA}/`)) return rt.continue();
      if (u === "https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js") return rt.fulfill({ contentType: "application/javascript", body: JSPDF });
      if (u.startsWith("https://fonts.googleapis.com/") || u.startsWith("https://fonts.gstatic.com/")) return rt.fulfill({ contentType: "text/css", body: "" });
      externos.push(u); return rt.abort();
    });
    const p = await ctx.newPage();
    p.on("pageerror", (e) => erros.push(e.message));
    p.on("console", (m) => m.type() === "error" && erros.push(m.text()));
    p.on("dialog", (d) => d.accept());
    p.on("request", (rq) => { if (["POST", "PUT", "PATCH"].includes(rq.method())) externos.push(rq.method() + " " + rq.url()); });
    return { ctx, p };
  }
  let { ctx, p } = await novoContexto();
  const semRolagemX = async () => p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1);
  const texto = async (sel) => ((await p.textContent(sel)) || "").trim();
  const kv = async (sel) => ((await p.textContent(sel + " span:last-child")) || "").trim();
  const avancar = async () => { await p.click("#avancar"); await p.waitForTimeout(80); };
  const travado = async () => p.locator("#avancar").isDisabled();
  const telasSemRolagem = [];
  const conferirTela = async (nome) => { const s = await semRolagemX(); telasSemRolagem.push(s); if (!s) console.log("    rolagem horizontal em " + nome); };
  const estado = async () => p.evaluate(() => JSON.parse(localStorage.getItem("zion-t1-pilar7a")));
  const op = (fs, rot) => p.locator(fs).locator("label.op", { hasText: rot }).first();

  /* ======================= Caso 1 · sem as outras páginas no aparelho ======================= */
  console.log("Caso 1 · sem as outras páginas no aparelho (exemplo da Marina, mudanças à mão, alertas, PDF, recarregar, refazer)");
  await p.goto(URL);
  await p.waitForFunction(() => !!window.ZPARC && !!window.jspdf);
  const HOJE = await p.evaluate(() => { const d = new Date(); d.setHours(12, 0, 0, 0); const q = (n) => String(n).padStart(2, "0"); return d.getFullYear() + "-" + q(d.getMonth() + 1) + "-" + q(d.getDate()); });
  log((await texto("h1")) === "A sua parceria" && (await p.title()) === "Faça agora · A sua parceria", "abertura: título A sua parceria (Faça agora · A sua parceria)");
  log(/Pilar 7/.test(await texto(".topo .etiqueta")) && /Aprofundamento 7A · Parcerias/.test(await texto(".topo .etiqueta")), "cabeçalho Zion · Método Zion / Pilar 7 / Aprofundamento 7A · Parcerias");
  log(/Você já fez a página 7 no Pilar 7/.test(await texto(".lead")), "abertura retoma a página 7 («página irmã, a 7A»)");
  log(await p.isVisible(".juridico") && /Aviso jurídico/.test(await texto(".juridico")) && /advogado e contador/.test(await texto(".juridico")), "aviso jurídico visível na abertura");
  log(/Material educativo/.test(await p.textContent("body")) && /Esta ficha não envia nada/.test(await p.textContent("body")) && /A Zion avalia cada caso/.test(await p.textContent("body")), "aviso educativo, «não envia nada» e «A Zion avalia cada caso»");
  const sitTextos = await p.$$eval("input[name=r-situacao] + span", (x) => x.map((s) => s.textContent));
  log(sitTextos.join("|") === Z.SITUACOES.map((s) => s.r).join("|"), "situações com as palavras do Marco Zero");
  log(await travado(), "Começar bloqueado sem respostas");
  log((await p.inputValue("#f-projeto")) === "" && (await p.inputValue("#f-nome")) === "", "nada pré-preenchido quando o aparelho não tem outras fichas");
  await conferirTela("abertura");
  await p.screenshot({ path: path.join(OUT, "01-abertura-celular.png") });

  // ---------- a Marina pelo botão ----------
  await p.click("#ver-exemplo");
  log((await p.inputValue("#f-projeto")) === "Cabanas da Marina" && (await texto(".faixa-ex")) === Z.TEXTOS.exemplo, "botão do exemplo carrega a Marina, com o rótulo «Exemplo ilustrativo · dados fictícios»");
  log(!(await travado()), "com o exemplo, Começar liberado");
  await avancar();
  // tela 1
  log((await kv("#r-veredito6b")) === "Redesenhar" && /6B/.test(await texto('[data-veio="veredito6B"]')), "tela 1: veredito da 6B Redesenhar, «Veio da 6B»");
  log((await p.inputValue("#f-investimento")) === "844.655,02" && (await p.inputValue("#f-capex")) === "791.131", "tela 1: investimento 844.655,02 (6B) e CAPEX 791.131 (6A)");
  log((await kv("#r-sobra")) === "R$ 57.819,79" && (await kv("#r-decisao7")) === "Avançar" && (await kv("#r-socio7")) === "Não preciso de sócio agora" && (await kv("#r-limite7")) === "em branco", "tela 1: sobra 57.819,79; página 7: avançar, não preciso de sócio, limite em branco");
  log((await p.locator("#etapas li.on").count()) === 1 && /cadastro no banco de áreas/.test(await texto("#etapas li.on")), "tela 1: linha do tempo das seis etapas, na etapa 1 (cadastro)");
  log(/O dinheiro muda de quem é o risco/.test(await p.textContent("body")), "tela 1: a frase central do Pilar 7");
  await conferirTela("de onde você parte");
  await p.screenshot({ path: path.join(OUT, "02-de-onde-parte-celular.png") });
  await avancar();
  // tela 2
  log(await p.locator('input[data-multi="querResolver"][value="filhos"]').isChecked() && await p.locator('input[data-multi="querResolver"][value="terra_produzindo"]').isChecked() && await p.locator('input[name=r-condicaoArea][value="condicao"]').isChecked(), "tela 2: deixar para os filhos, ver a terra produzindo; a área como condição");
  await p.locator('input[data-multi="querResolver"][value="filhos"]').uncheck(); await p.locator('input[data-multi="querResolver"][value="terra_produzindo"]').uncheck();
  log(await travado() && /pelo menos uma/.test(await texto("#falta")), "tela 2: sem nada marcado, o Avançar trava");
  await p.locator('input[data-multi="querResolver"][value="filhos"]').check(); await p.locator('input[data-multi="querResolver"][value="terra_produzindo"]').check();
  log(!(await travado()), "tela 2: marcado de novo, libera");
  await conferirTela("o que quer resolver"); await avancar();
  // tela 3
  const encs = await p.$$eval("[id^=enc-] .enc", (x) => x.map((e) => e.dataset.status));
  let st = await estado();
  log(encs.join() === "condicao,condicao,condicao" && encs.join() === Z.calcular(st.respostas, HOJE).encaixe.map((x) => x.status).join(), "tela 3: as três «encaixa com condição», iguais a logic.js");
  log(/a conta vem antes/.test(await texto("#enc-1")) && /nenhum investidor lê só a área/.test(await texto("#enc-2")) && /limite de perda/.test(await texto("#enc-3")), "tela 3: os motivos de cada modalidade aparecem");
  log(await p.locator('input[name=r-preferida][value="1"]').isChecked() && await p.locator('input[name=r-alternativa][value="3"]').isChecked(), "tela 3: a Marina escolheu a 1, com a 3 de alternativa");
  await op("#fs-qDividir", "Não").click();
  log((await p.getAttribute("#enc-1 .enc", "data-status")) === "nao" && (await p.getAttribute("#enc-2 .enc", "data-status")) === "nao" && (await p.getAttribute("#enc-3 .enc", "data-status")) === "condicao", "à mão: «não aceito dividir» bloqueia a 1 e a 2, não a 3");
  await op("#fs-qDividir", "Depende").click();
  await p.fill("#f-motivo", "curto");
  log(await travado(), "tela 3: motivo curto trava");
  await p.fill("#f-motivo", Z.exemplo(HOJE).motivo);
  await conferirTela("modalidades");
  await p.screenshot({ path: path.join(OUT, "03-modalidades-celular.png"), fullPage: true });
  await avancar();
  // tela 4 · o quadro
  const somaTxt = async (l) => ((await p.textContent(`#soma-${l} b`)) || "").trim();
  log((await somaTxt("voce")) === "R$ 179.200,00" && (await somaTxt("zion")) === "R$ 321.700,00" && (await somaTxt("a_definir")) === "R$ 343.755,02" && (await somaTxt("total")) === "R$ 844.655,02", "tela 4: Marina R$ 179.200, Zion R$ 321.700, a definir R$ 343.755,02, total R$ 844.655,02");
  log(((await texto("#conferencia")).match(/Bate\./g) || []).length === 2, "tela 4: conferência com a 6A e com a 6B: «Bate.» duas vezes");
  log(/sem percentual|Sem número de divisão/.test(await p.textContent("#app")) && !/\d\s*%/.test(await p.textContent("#app")), "tela 4: «Sem número de divisão» e nenhum percentual na tela");
  const opts7 = await p.$$eval("#lado-7 option", (x) => x.map((o) => o.value).filter(Boolean));
  log(!opts7.includes("investidor") && opts7.includes("zion"), "tela 4: na modalidade 1 não existe o lado «investidor»");
  log((await p.locator("#lado-1").count()) === 0 && /sempre/.test(await texto("#it-1")), "tela 4: a área fica travada do lado da pessoa");
  log(/cotação fictícia da 6A/.test(await texto("#rot-cabanas")), "tela 4: rótulo da linha das cabanas");
  await p.selectOption("#lado-2", "zion");
  log((await somaTxt("voce")) === "R$ 145.600,00" && (await somaTxt("zion")) === "R$ 355.300,00" && /Bate\./.test(await texto("#conferencia")), "à mão (exercício E3): o deck para a Zion: 145.600 / 355.300, e a conferência continua batendo");
  await p.selectOption("#lado-2", "voce");
  await p.fill("#val-8", "50.000");
  log(/Não bate com a 6A: diferença de -R\$ 2\.200,00/.test(await texto("#conferencia")), "à mão: um valor trocado mostra «Não bate com a 6A», com a diferença em reais");
  st = await estado();
  log(Z.alertas(st.respostas).some((a) => a.id === "Q1"), "a lógica sobre o estado salvo dá o alerta Q1");
  await p.fill("#val-8", "52.200");
  log((await somaTxt("a_definir")) === "R$ 343.755,02" && !(await travado()), "valor de volta: soma e conferência voltam");
  await conferirTela("quadro");
  await p.screenshot({ path: path.join(OUT, "04-quadro-celular.png"), fullPage: true });
  await avancar();
  // tela 5
  log(await p.locator('input[name=r-opera][value="depende_do_caso"]').isChecked() && /A definir/.test(await texto("#item16")), "tela 5: «depende do caso», item 16 a definir");
  await p.locator('input[name=r-opera][value="gerente_zion"]').check();
  log(/Zion/.test(await texto("#item16")), "à mão: gerente formado pela Zion leva o item 16 para o lado da Zion");
  await p.locator('input[name=r-opera][value="depende_do_caso"]').check();
  await conferirTela("quem opera"); await avancar();
  // tela 6
  log(await p.locator('input[name=r-areaEntra][value="nao_sei"]').isChecked() && (await p.locator('#alerta-area [data-id="A1"]').count()) === 1, "tela 6: como a área entra «não sei» (alerta A1)");
  log(/Sociedade em conta de participação, a SCP/.test(await texto("#scp")) && /Sociedade de propósito específico, a SPE/.test(await texto("#spe")) && await p.isVisible(".juridico"), "tela 6: SCP e SPE por extenso e o aviso jurídico");
  await p.locator('input[name=r-areaEntra][value="capital"]').check();
  log((await p.locator('#alerta-area [data-id="A2"]').count()) === 1 && /Integralizar é transferir a área à sociedade/.test(await texto('#alerta-area [data-id="A2"]')), "à mão: «a área continua minha» + capital da sociedade dispara o alerta jurídico A2");
  await conferirTela("sociedade A2");
  await p.screenshot({ path: path.join(OUT, "05-alerta-area-celular.png") });
  await p.locator('input[name=r-areaEntra][value="nao_sei"]').check();
  await conferirTela("sociedade"); await avancar();
  // tela 7
  log((await texto("#n-tenho")) === "5" && (await texto("#n-falta")) === "5" && (await texto("#n-na")) === "2", "tela 7: documentos 5 / 5 / 2");
  await p.fill("#dd-1", Z.somaDias(HOJE, 3));
  log(await travado() && /futuro/.test(await texto("#falta")), "tela 7: data futura num documento trava");
  await p.fill("#dd-1", Z.somaDias(HOJE, -79));
  log(!(await travado()), "tela 7: data corrigida libera");
  await conferirTela("documentos"); await avancar();
  // tela 8
  log((await texto("#n-zion")) === "5" && (await texto("#n-adv")) === "4" && /Redesenhar/.test(await texto("#auto-zion")) && /mantém a área na minha matrícula/.test(await texto("#auto-adv")), "tela 8: 5 perguntas à Zion e 4 ao advogado, com as que vieram das respostas");
  await p.locator('input[data-multi="perguntasAdvogado"][value="1"]').uncheck(); await p.locator('input[data-multi="perguntasAdvogado"][value="4"]').uncheck();
  log((await texto("#n-adv")) === "2" && await travado(), "tela 8: com 2 ao advogado, trava");
  await p.locator('input[data-multi="perguntasAdvogado"][value="1"]').check(); await p.locator('input[data-multi="perguntasAdvogado"][value="4"]').check();
  await conferirTela("perguntas"); await avancar();
  // tela 9
  log(await p.locator('input[name=r-cadastro][value="vou_fazer"]').isChecked() && (await p.inputValue("#f-dataPlanejada")) === Z.somaDias(HOJE, 30), "tela 9: vou fazer o cadastro até hoje + 30");
  log((await p.getAttribute("#link-cadastro", "href")) === Z.LINK_CADASTRO && (await p.getAttribute("#link-cadastro", "target")) === "_blank", "tela 9: «Abrir o cadastro do terreno» é só um link (o mesmo do Pilar 7)");
  await conferirTela("próximo passo"); await avancar();
  // resultado
  st = await estado();
  const C = Z.calcular(st.respostas, HOJE);
  log((await texto("#r-soma-voce")) === Z.brl(C.somas.soma.voce) && (await texto("#r-soma-zion")) === "R$ 321.700,00" && (await texto("#r-soma-a_definir")) === "R$ 343.755,02" && (await texto("#r-total")) === "R$ 844.655,02", "resultado: somas por lado iguais a logic.js");
  log((await texto("#r-significado")) === Z.significado(st.respostas, C) && /modalidade 1, com 8 itens em aberto e 5 documentos faltando/.test(await texto("#r-significado")), "resultado: o significado em uma frase (modalidade 1, 8 em aberto, 5 faltando)");
  const top = await p.$$eval("#p-atencao > .alerta[data-id]", (x) => x.map((a) => a.dataset.id));
  log(top.join() === "T1,S1,A1" && top.join() === Z.tresPrimeiros(Z.alertas(st.respostas, C)).map((a) => a.id).join(), "Atenção: T1, S1 e A1, iguais aos de logic.js");
  log((await texto("#r-acao")) === Z.acaoSugerida(st.respostas, C).acao && /Cadastrar o terreno no banco de áreas da Zion/.test(await texto("#r-acao")), "o que fazer: cadastrar o terreno (ordem 2)");
  for (const id of ["p-resultado", "p-significado", "p-atencao", "p-fazer", "p-verificar"]) log(await p.isVisible("#" + id), "parte do feedback visível: " + id);
  log(await p.isVisible("#info") && /A Zion avalia cada caso/.test(await texto("#info")), "bloco fixo INFO");
  log(!/\d\s*%/.test(await p.textContent("#app")), "resultado sem nenhum percentual");
  await conferirTela("resultado");
  await p.screenshot({ path: path.join(OUT, "06-resultado-celular.png"), fullPage: true });
  await avancar();
  // ação, critério, PDF e selo
  log(/Cadastrar o terreno/.test(await p.inputValue("#f-acao30")) && (await p.inputValue("#f-prazo")) === Z.somaDias(HOJE, 30), "ação de 30 dias pré-preenchida e editável, prazo em hoje + 30");
  log(/pasta Meu Dossiê, ao lado da página 7/.test(await texto("#lembrete")) && /Esta ficha não envia nada/.test(await texto("#lembrete")), "lembrete da pasta Meu Dossiê e «Esta ficha não envia nada»");
  let crit = await p.$$eval("#criterio li", (x) => x.map((l) => l.classList.contains("ok")));
  log(crit.length === 11 && crit.slice(0, 10).every(Boolean) && !crit[10], "critério: 10 de 11 antes do PDF (falta baixar)");
  log((await p.locator("#selo-ok").count()) === 0, "sem selo antes do PDF");
  await p.fill("#f-acao30", "curta");
  log(/10 a 300/.test(await texto("#falta")), "ação curta é apontada");
  await p.click("#usar-sug");
  const [dl] = await Promise.all([p.waitForEvent("download"), p.click("#pdf")]);
  const arq = path.join(TMP, dl.suggestedFilename());
  await dl.saveAs(arq);
  const pdf = fs.readFileSync(arq), pdfTxt = textosDoPDF(pdf);
  log(pdf.slice(0, 5).toString() === "%PDF-" && pdf.length > 5000, `PDF baixado (${dl.suggestedFilename()}, ${(pdf.length / 1024).toFixed(1)} KB)`);
  const info = await p.evaluate(() => window.__ultimoPDF);
  const nPag = (pdf.toString("latin1").match(/\/Type \/Page\b(?!s)/g) || []).length;
  log(nPag === 2 && info.paginas === 2, `PDF com a página 7A e o anexo «Perguntas para o advogado» (${nPag} páginas)`);
  log(info.yPagina1 <= info.limitePagina1, `página 7A cabe em uma folha (fim em ${info.yPagina1.toFixed(1)} mm de ${info.limitePagina1} mm)`);
  log(/Página 7A · Parcerias/.test(pdfTxt) && /A sua parceria/.test(pdfTxt) && /Anexo · Perguntas para o advogado/.test(pdfTxt) && /PRONTO PARA LEVAR AO CADASTRO/.test(pdfTxt) && /EXEMPLO ILUSTRATIVO/.test(pdfTxt), "PDF traz cabeçalho Página 7A, título, anexo, selo e o rótulo do exemplo");
  log(/R\$ 179\.200,00/.test(pdfTxt) && /R\$ 321\.700,00/.test(pdfTxt) && /R\$ 343\.755,02/.test(pdfTxt) && /R\$ 844\.655,02/.test(pdfTxt) && /Bate\./.test(pdfTxt) && /Redesenhar/.test(pdfTxt), "PDF traz as somas por lado, a conferência «Bate.» e o veredito da 6B");
  log(/encaixa com condi/.test(pdfTxt) && /Modalidade 1 · A Zion como parceira/.test(pdfTxt) && /Qual instrumento mant/.test(pdfTxt) && /SCP ou SPE/.test(pdfTxt), "PDF traz o encaixe, a preferida e as perguntas ao advogado e ao contador");
  log(!/\d\s*%/.test(pdfTxt) && !/participacao_ilustrativa|41,7|0\.4173/i.test(pdfTxt), "PDF sem nenhum «número + %» e sem a participação ilustrativa da página 7");
  log(/Meu Dossi/.test(pdfTxt) && /envia nada/.test(pdfTxt) && /Não é oferta de investimento/.test(pdfTxt) && /A Zion avalia cada caso/.test(pdfTxt), "PDF traz a pasta Meu Dossiê, «não envia nada» e o aviso educativo");
  log(await p.isVisible("#selo-ok") && /Pronto para levar ao cadastro e ao advogado/.test(await texto("#selo-ok")), "selo «Pronto para levar ao cadastro e ao advogado» depois do PDF");
  crit = await p.$$eval("#criterio li", (x) => x.map((l) => l.classList.contains("ok")));
  log(crit.every(Boolean), "critério de conclusão: 11 de 11");
  await conferirTela("ação");
  await p.locator("#selo").scrollIntoViewIfNeeded();
  await p.screenshot({ path: path.join(OUT, "07-acao-selo-celular.png") });

  // ---------- persistência ao recarregar ----------
  await p.reload(); await p.waitForFunction(() => !!window.ZPARC);
  log(await p.isVisible("#continuar") && (await p.inputValue("#f-projeto")) === "Cabanas da Marina", "ao recarregar: «Continuar de onde parei», respostas mantidas");
  await p.click("#continuar");
  log(await p.isVisible("#selo-ok") && (await p.inputValue("#f-prazo")) === Z.somaDias(HOJE, 30), "continuar volta à tela da ação, com selo e prazo");
  st = await estado();
  const d = st.resumo && st.resumo.dados;
  log(d && d.soma_voce === 179200 && d.soma_zion === 321700 && d.soma_a_definir === 343755.02 && d.total_com_giro === 844655.02 && d.preferida === 1 && d.alertas.join() === "T1,S1,A1,O1" && st.respostas.pdfBaixado === true && st.resumo.selo === true, "salvo em zion-t1-pilar7a com respostas e resumo.dados (somas, preferida, alertas, selo)");
  log(!/particip|divisao|_pct"/i.test(JSON.stringify(st)), "nada de participação, divisão ou percentual no que fica salvo");

  // ---------- refazer e o caminho à mão, sem a 6A e a 6B ----------
  await p.click("#refazer");
  log((await texto("h1")) === "A sua parceria" && (await p.inputValue("#f-projeto")) === "", "Refazer apaga e volta à abertura vazia");
  await p.fill("#f-projeto", "Meu terreno");
  await op("#fs-situacao", "Tenho um terreno e ainda não hospedo ninguém").click();
  for (const [id, r] of [["d1", "Não"], ["d2", "Sim"], ["d3", "Não"], ["d4", "Não"]]) await op("#fs-" + id, r).click();
  log(!(await travado()), "abertura preenchida à mão libera o Começar");
  await avancar();
  log(/Sem a 6B neste aparelho/.test(await texto("#lido-p6b")) && (await p.locator('.alerta[data-id="T2"]').count()) === 1 && await p.locator('input[name=r-veredito6B][value="nao_fiz"]').isChecked(), "tela 1 sem 6A e 6B: alerta T2 (não bloqueia) e «não fiz» marcado");
  log(!(await travado()) && (await p.inputValue("#f-investimento")) === "", "tela 1: segue sem bloquear, investimento vazio para digitar");
  await conferirTela("sem 6A e 6B");
  await p.screenshot({ path: path.join(OUT, "08-sem-6a-6b-celular.png") });
  await avancar();
  await p.locator('input[data-multi="querResolver"][value="renda"]').check();
  await op("#fs-condicaoArea", "Não sei").click(); await op("#fs-dedicacao", "Quero operar no dia a dia").click();
  await avancar();
  log((await p.locator('input[name=r-preferida]:checked').count()) === 0 && await travado(), "tela 3 à mão: nenhuma modalidade pré-marcada e o Avançar trava");
  await op("#fs-qInfra", "Sim").click(); await op("#fs-qCapital", "Tenho").click(); await op("#fs-qDividir", "Sim").click(); await op("#fs-qConduzir", "Sim").click();
  log(/A ficha não escolhe por você/.test(await texto("#falta")), "a ficha pede a escolha: «A ficha não escolhe por você»");
  await p.locator('input[name=r-preferida][value="3"]').check();
  await p.fill("#f-motivo", "Tenho o capital e quero conduzir com o método do curso.");
  log(!(await travado()), "preferida escolhida pela pessoa e motivo escrito liberam");
  await avancar();
  const opts7b = await p.$$eval("#lado-7 option", (x) => x.map((o) => o.value).filter(Boolean));
  log(!opts7b.includes("zion") && opts7b.includes("investidor"), "tela 4 na modalidade 3: não existe o lado «Zion» (a Zion não é sócia)");
  log(await travado(), "tela 4: itens sem lado travam");
  await p.click("#sugerir");
  st = await estado();
  log(!st.respostas.quadro.some((q) => q.lado === "zion") && [13, 14, 15].every((id) => st.respostas.quadro[id - 1].lado === "voce") && st.respostas.quadro.every((q) => q.valor === "") && !(await travado()), "sugestão da modalidade 3: só lados (13 a 15 com você), nenhum valor, nenhum lado Zion");
  await p.selectOption("#lado-8", "investidor");
  await p.click("#sugerir");
  st = await estado();
  log(st.respostas.quadro[7].lado === "a_definir", "a sugestão pede confirmação antes de trocar um lado escolhido à mão (aceita aqui)");
  await avancar();
  const opsOpera = await p.$$eval("input[name=r-opera]", (x) => x.map((i) => i.value));
  log(!opsOpera.includes("gerente_zion") && !opsOpera.includes("depende_do_caso"), "tela 5 na modalidade 3: só você ou quem você contratar");
  await p.locator('input[name=r-opera][value="eu"]').check();
  st = await estado();
  const L = Z.alertas(st.respostas).map((a) => a.id);
  log(L.includes("T2") && L.includes("M3") && st.respostas.quadro[15].lado === "voce", "à mão: alertas T2 e M3 (limite de perda em branco) e item 16 com você");
  log(st.respostas.preferida === 3 && st.respostas.instrumentoEntender === null, "estado salvo: preferida escolhida pela pessoa; nenhum instrumento sugerido");
  await ctx.close();

  /* ======================= Caso 2 · com 6A, 6B, páginas 7, 5 e 1 e Marco Zero no aparelho ======================= */
  console.log("Caso 2 · com a 6A, a 6B, as páginas 7, 5 e 1 e o Marco Zero no aparelho");
  ({ ctx, p } = await novoContexto());
  await p.goto(URL);
  const CHAVES = ["zion-t1-pilar6a", "zion-t1-pilar6b", "zion-t1-pilar7", "zion-t1-pilar5", "zion-t1-aula1", "zion-t1-marco-zero"];
  const sem = [PAG6A, PAG6B, PAG7, PAG5, PAG1, MZ].map((x) => JSON.stringify(x));
  await p.evaluate(([ks, vs]) => { localStorage.clear(); ks.forEach((k, i) => localStorage.setItem(k, vs[i])); }, [CHAVES, sem]);
  await p.reload(); await p.waitForFunction(() => !!window.ZPARC && !!window.jspdf);
  log(await p.locator('input[name=r-situacao][value="terreno"]').isChecked() && /Veio do seu Marco Zero/.test(await p.textContent("body")), "situação pré-marcada a partir do Marco Zero");
  log((await p.inputValue("#f-nome")) === "Marina" && (await p.inputValue("#f-cidadeUF")) === "Cidade do exemplo/SC", "nome e «Terreno em» lidos dos perfis salvos");
  await p.fill("#f-projeto", "Cabanas da Marina");
  for (const [id, r] of [["d1", "Não"], ["d2", "Sim"], ["d3", "Não"], ["d4", "Sim"]]) await op("#fs-" + id, r).click();
  await avancar();
  const lidos = await p.$$eval(".lidos div", (x) => x.map((e) => e.classList.contains("sim")));
  log(lidos.length === 5 && lidos.every(Boolean), "tela 1: encontrou a 6B, a 6A, a página 7, a página 5 e a página 1");
  log((await kv("#r-veredito6b")) === "Redesenhar" && (await p.inputValue("#f-investimento")) === "844.655,02" && /6B, 28\/11\/2026/.test(await texto("#origem-invest")) && (await p.inputValue("#f-capex")) === "791.131", "tela 1 lê da 6B: Redesenhar e o investimento 844.655,02 (origem 6B, com a data); CAPEX 791.131 da 6A");
  log((await kv("#r-decisao7")) === "Avançar" && (await kv("#r-socio7")) === "Não preciso de sócio agora" && (await kv("#r-limite7")) === "em branco" && /Matrícula atualizada, CAR com o mapa/.test(await kv("#r-docs1")) && (await kv("#r-unidades")) === "3 · 5", "tela 1 lê da página 7 (avançar, não preciso de sócio, limite em branco), da página 1 (documentos) e as unidades");
  const corpo = await p.textContent("body");
  log(!/41,7|0\.4173|0,4173|participacao|participação ilustrativa/i.test(corpo), "participacao_ilustrativa da página 7 não aparece em lugar nenhum");
  await conferirTela("leituras presentes");
  await p.screenshot({ path: path.join(OUT, "09-leituras-celular.png"), fullPage: true });
  await avancar();
  await p.locator('input[data-multi="querResolver"][value="terra_produzindo"]').check();
  await op("#fs-condicaoArea", "é condição").click(); await op("#fs-dedicacao", "acompanhar").click();
  await avancar();
  log((await p.locator('input[name=r-preferida]:checked').count()) === 0 && (await p.locator('input[name=r-alternativa]:checked').count()) === 0, "tela 3: com todas as leituras, nenhuma modalidade pré-marcada");
  await op("#fs-qInfra", "Em parte").click(); await op("#fs-qCapital", "Não sei").click(); await op("#fs-qDividir", "Depende").click(); await op("#fs-qConduzir", "Com ajuda contratada").click();
  const encs2 = await p.$$eval("[id^=enc-] .enc", (x) => x.map((e) => e.dataset.status));
  log(encs2.join() === "condicao,condicao,condicao", "tela 3: com as respostas da Marina à mão, as três encaixam com condição (a 6B lida dá Redesenhar)");
  const depois = await p.evaluate((ks) => ks.map((k) => localStorage.getItem(k)), CHAVES);
  log(depois.join("§") === sem.join("§"), "a ficha não altera a 6A, a 6B, as páginas 7, 5 e 1 nem o Marco Zero");
  st = await estado();
  log(st.respostas.veredito6B === "Redesenhar" && st.respostas.investimentoOrigem === "6B" && st.respostas.docs1.join() === "matricula,car" && st.respostas.documentos[0].status === "tenho" && st.respostas.documentos[2].status === null && !/particip|0\.4173/.test(JSON.stringify(st)), "estado salvo: leituras com a origem, documentos 1 e 2 vindos da página 1, nada da participação");
  await ctx.close();

  /* ======================= Caso 3 · 6B quebrada e só a página 6 ======================= */
  console.log("Caso 3 · 6B com JSON quebrado e só a página 6 no aparelho");
  ({ ctx, p } = await novoContexto());
  await p.goto(URL);
  await p.evaluate(([b6, p6]) => { localStorage.clear(); localStorage.setItem("zion-t1-pilar6b", "{quebrado"); localStorage.setItem("zion-t1-pilar6", p6); localStorage.setItem("zion-t1-pilar7", "nao e json"); }, [null, JSON.stringify(PAG6)]);
  await p.reload(); await p.waitForFunction(() => !!window.ZPARC);
  await p.fill("#f-projeto", "Teste");
  await op("#fs-situacao", "Já opero uma hospedagem").click();
  for (const [id, r] of [["d1", "Não sei"], ["d2", "Não"], ["d3", "Não"], ["d4", "Não"]]) await op("#fs-" + id, r).click();
  await avancar();
  log(/Sem a 6B/.test(await texto("#lido-p6b")) && /página 6: Avançar/.test(await texto("#veredito-p6")) && (await p.inputValue("#f-investimento")) === "690.529,18", "6B quebrada: ficha segue, mostra o veredito da página 6 e o total como investimento (origem página 6)");
  log((await p.locator('.alerta[data-id="T2"]').count()) === 1 && !(await travado()), "sem 6A e sem 6B: alerta T2, sem bloquear");
  await conferirTela("6B quebrada");
  await ctx.close();

  // ---------- fechamento ----------
  log(telasSemRolagem.length >= 16 && telasSemRolagem.every(Boolean), `sem rolagem horizontal em ${telasSemRolagem.length} telas`);
  log(erros.length === 0, "sem erro de JavaScript" + (erros.length ? ": " + erros.join(" | ") : ""));
  log(externos.length === 0, "nada enviado para fora (só o jsPDF e as fontes, servidos localmente; nenhum POST)" + (externos.length ? ": " + externos.join(" ") : ""));
  await b.close(); srv.kill();
  console.log(`\n${ok} verificações aprovadas, ${fal} falharam (ponta a ponta no celular, iPhone 13).`);
  process.exit(fal ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(1); });
