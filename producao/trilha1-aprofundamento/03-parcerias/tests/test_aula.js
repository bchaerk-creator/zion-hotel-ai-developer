/* Teste de ponta a ponta da aula interativa do Aprofundamento 7A · Parcerias com a Zion (docs/trilha1/apresentacao/pilar7a-aula/).
   Uso: node producao/trilha1-aprofundamento/03-parcerias/tests/test_aula.js
   Sobe um servidor local (python3 -m http.server servindo docs/), abre a aula no Chromium em
   390x844 (celular) e 1280x800 (computador), percorre os 38 slides e confere: zero erros de JS na aula,
   sem rolagem horizontal, nenhum texto transbordando do slide, número de slides igual ao do roteiro,
   data-bloco na ordem do plano, sem sigla interna (ECROI, nomes com ™ das fontes) nem siglas técnicas (NOI,
   EBITDA, VPL, TIR, payback, ROI), «Bloco» só como «Bloco 1 · As três modalidades e a sociedade» e
   «Bloco 2 · A parceria da Marina» (nunca «Bloco 3» em diante nem com outro sentido), SCP e SPE por extenso
   com o aviso jurídico, nenhum número de divisão (nenhum «%», nenhum «50/50»), nenhuma promessa de parceria
   ou investimento, rótulos fixos (Exemplo ilustrativo, linha das cabanas, sem número de divisão, advogado e
   contador, A Zion avalia cada caso, não é oferta de investimento), os números da Marina (PLANO, seção 7),
   interações (retomada, previsão que volta, quizzes, cartões, jornada das seis etapas, quadro clicável,
   cadastro, advogado, nome, ficha embutida), teclado, toque, notas, modo apresentador e salvamento local
   depois de recarregar, gravando só respostas.d1, respostas.d3 e respostas.nome na chave da ficha
   (zion-t1-pilar7a), sem apagar o que a ficha guardou.
   Qualquer domínio externo é bloqueado e anotado. A ficha embutida (../../pilar7a/, construída e testada em
   paralelo) é servida por uma página substituta, para que um erro dela não conte como erro da aula.
   As somas do quadro clicável são comparadas com o PLANO 7.4 e com o caso da Marina da ficha (QUADRO_MARINA).
   Salva capturas a 1x em ../demonstracao/aula-*.png. */
'use strict';
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const http = require('http');

const RAIZ = path.resolve(__dirname, '../../../..');
const DOCS = path.join(RAIZ, 'docs');
const ROTEIRO = path.resolve(__dirname, '../ROTEIRO_APRESENTACAO.md');
const DEMO = path.resolve(__dirname, '../demonstracao');
const PORTA = 8000 + Math.floor(Math.random() * 900);
const BASE = `http://127.0.0.1:${PORTA}`;
const URL_AULA = `${BASE}/trilha1/apresentacao/pilar7a-aula/`;
const URL_FICHA = `${BASE}/trilha1/pilar7a/`;
const URL_CADASTRO = 'https://airtable.com/appNazhHg9mqWAt9h/pageylHbg89JNYm81/form';
const N_SLIDES = 38;
// índices (base 0) dos slides usados nas interações
const SL = { retomada1: 3, retomada2: 4, retomada3: 5, previsao: 7, jornada: 9, modalidades: 11, quiz1: 15, sociedade: 16, quiz2: 19, encaixe: 22, quadroTab: 23, quadro: 24, risco: 25, quiz3: 30, cadastro: 33, advogado: 34, nome: 35, ficha: 36 };

/* As somas do quadro da Marina, lidas do plano (PLANO 7.4, «Somas por lado») e do caso da ficha (QUADRO_MARINA), em centavos. */
const centavos = (t) => Math.round(parseFloat(String(t).replace(/\./g, '').replace(',', '.')) * 100);
function referencias() {
  const md = fs.readFileSync(path.resolve(__dirname, '../PLANO.md'), 'utf8');
  const sec = md.slice(md.indexOf('**Somas por lado**'), md.indexOf('**Conferência (primeira vez'));
  const pega = (re) => { const m = sec.match(re); return m ? centavos(m[1]) : NaN; };
  const plano = { marina: pega(/- Marina[^\n]*\*\*R\$ ([\d.,]+)\*\*/), zion: pega(/- Zion[^\n]*\*\*R\$ ([\d.,]+)\*\*/), adef: pega(/- A definir, com reserva e giro[^\n]*\*\*R\$ ([\d.,]+)\*\*/) };
  plano.total = plano.marina + plano.zion + plano.adef;
  const m6b = md.match(/investimento refeito \*\*R\$ ([\d.,]+)\*\*/);
  plano.investimento6B = m6b ? centavos(m6b[1]) : NaN;
  let ficha = null;
  const fp = path.join(RAIZ, 'docs/trilha1/pilar7a/logic.js');
  if (fs.existsSync(fp)) {
    const js = fs.readFileSync(fp, 'utf8');
    const m = js.match(/var QUADRO_MARINA = (\[[\s\S]*?\]\]);/);
    if (m) {
      const arr = JSON.parse(m[1]);
      ficha = { voce: 0, zion: 0, a_definir: 0, linhas: arr.length };
      arr.forEach((x) => { if (x[1] !== '' && ficha[x[0]] !== undefined) ficha[x[0]] += centavos(x[1]); });
      ficha.total = ficha.voce + ficha.zion + ficha.a_definir;
    }
  }
  return { plano, ficha };
}
const REF = referencias();

const resultado = { ok: 0, falhas: [], bloqueados: new Set(), erros: [], daFicha: [] };
function confere(cond, nome, detalhe) {
  if (cond) resultado.ok++;
  else { resultado.falhas.push(nome + (detalhe !== undefined ? ' · ' + JSON.stringify(detalhe) : '')); }
}
const espera = (ms) => new Promise((r) => setTimeout(r, ms));

function sobeServidor() {
  const srv = spawn('python3', ['-m', 'http.server', String(PORTA), '--bind', '127.0.0.1', '--directory', DOCS], { stdio: 'ignore' });
  return new Promise((resolve, reject) => {
    let n = 0;
    const tenta = () => http.get(BASE + '/', (r) => { r.resume(); resolve(srv); }).on('error', () => { if (++n > 50) reject(new Error('servidor não subiu')); else setTimeout(tenta, 100); });
    tenta();
  });
}

function slidesDoRoteiro() {
  const md = fs.readFileSync(ROTEIRO, 'utf8');
  const nums = new Set();
  for (const m of md.matchAll(/^#{3,4} Slide (\d+)\b/gm)) nums.add(+m[1]);
  return nums.size;
}

async function novoContexto(browser, vp, extra) {
  const ctx = await browser.newContext(Object.assign({ viewport: vp, deviceScaleFactor: 1 }, extra || {}));
  await ctx.route('**/*', (route) => {
    const u = new URL(route.request().url());
    // a ficha embutida (construída e testada em paralelo) é trocada por uma página simples: um erro dela não conta como erro da aula
    if (u.hostname === '127.0.0.1' && u.pathname === '/trilha1/pilar7a/') return route.fulfill({ status: 200, contentType: 'text/html; charset=utf-8', body: '<!doctype html><meta charset="utf-8"><title>Faça agora · A sua parceria</title><p>ficha (substituta no teste da aula)</p>' });
    if (u.hostname === '127.0.0.1' || u.protocol === 'data:' || u.protocol === 'blob:') return route.continue();
    resultado.bloqueados.add(u.hostname);
    return route.abort();
  });
  return ctx;
}
function vigia(page, rotulo) {
  page.on('pageerror', (e) => {
    const daFicha = /\/trilha1\/pilar7a\//.test(String(e.stack || ''));
    (daFicha ? resultado.daFicha : resultado.erros).push(`[${rotulo}] pageerror: ${e.message}`);
  });
  page.on('console', (m) => {
    if (m.type() !== 'error') return;
    const u = (m.location() && m.location().url) || '';
    const daFicha = u.startsWith(URL_FICHA) || (/Failed to load resource/.test(m.text()) && !u.startsWith(BASE));
    (daFicha ? resultado.daFicha : resultado.erros).push(`[${rotulo}] console: ${m.text()} ${u}`);
  });
}

/* Mede um slide já revelado por inteiro. */
async function medeSlide(page, i, celular) {
  return page.evaluate(({ i, celular }) => {
    const slides = Array.from(document.querySelectorAll('.s'));
    const s = slides[i];
    const out = { on: slides.filter((x) => x.classList.contains('on')).length === 1 && s.classList.contains('on'), probs: [] };
    const de = document.documentElement;
    out.hscroll = Math.max(de.scrollWidth, document.body.scrollWidth) - innerWidth;
    const nb = s.querySelector('.num-bg'); if (nb) nb.style.display = 'none';
    out.sh = s.scrollHeight - s.clientHeight; out.sw = s.scrollWidth - s.clientWidth;
    if (nb) nb.style.display = '';
    const R = s.getBoundingClientRect();
    const tol = 2;
    for (const el of s.querySelectorAll('*')) {
      if (el.closest('aside, .bg, .num-bg, .fx')) continue;
      const cs = getComputedStyle(el);
      if (cs.display === 'none') continue;
      const r = el.getBoundingClientRect();
      if (!r.width && !r.height) continue;
      const nome = (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).join('.') : el.tagName.toLowerCase()) + ' "' + (el.textContent || '').trim().slice(0, 40) + '"';
      if (celular) {
        if (r.right > innerWidth + tol || r.left < -tol) out.probs.push('fora na largura: ' + nome);
      } else if (r.bottom > R.bottom + tol || r.top < R.top - tol || r.right > R.right + tol || r.left < R.left - tol) out.probs.push('fora do slide: ' + nome);
      const corta = ['hidden', 'auto', 'scroll', 'clip'];
      if (el.tagName !== 'INPUT' && el.tagName !== 'SELECT' && el.tagName !== 'TEXTAREA') {
        if (corta.includes(cs.overflowY) && el.scrollHeight > el.clientHeight + tol) out.probs.push('texto cortado na altura: ' + nome);
        if (corta.includes(cs.overflowX) && el.scrollWidth > el.clientWidth + tol) out.probs.push('texto cortado na largura: ' + nome);
      }
    }
    // faces dos cartões que viram (absolutas): o texto precisa caber
    for (const f of s.querySelectorAll('.pq .fr, .pq .vs')) {
      const hIn = Array.from(f.children).reduce((a, c) => a + c.getBoundingClientRect().height, 0);
      if (f.scrollHeight > f.clientHeight + tol || hIn > f.getBoundingClientRect().height + tol) out.probs.push('cartão transbordando: "' + f.textContent.trim().slice(0, 40) + '"');
    }
    return out;
  }, { i, celular });
}

async function percorre(page, rotulo, celular) {
  const total = await page.evaluate(() => document.querySelectorAll('.s').length);
  for (let i = 0; i < total; i++) {
    await page.evaluate((i) => ZD.vai(i, 'tudo'), i);
    await espera(750);
    const m = await medeSlide(page, i, celular);
    confere(m.on, `${rotulo} slide ${i + 1}: é o único visível`);
    confere(m.hscroll <= 1, `${rotulo} slide ${i + 1}: sem rolagem horizontal`, m.hscroll);
    if (!celular) confere(m.sh <= 1 && m.sw <= 1, `${rotulo} slide ${i + 1}: conteúdo cabe no slide (scrollHeight/clientHeight)`, { sh: m.sh, sw: m.sw });
    confere(m.probs.length === 0, `${rotulo} slide ${i + 1}: nenhum texto transbordando`, m.probs.slice(0, 5));
  }
  return total;
}

async function interacoes(page, rotulo, celular) {
  const vai = (i) => page.evaluate((i) => ZD.vai(i), i);
  const atual = () => page.evaluate(() => Array.from(document.querySelectorAll('.s')).findIndex((s) => s.classList.contains('on')));
  const est = () => page.evaluate(() => JSON.parse(localStorage.getItem('zion-t1-pilar7a')));
  const fb = () => page.locator('.s.on .fb').innerText();

  // navegação pelo botão Avançar: o slide 12 (as três modalidades) tem 4 itens; o 5º clique troca de slide
  await vai(SL.modalidades);
  for (let k = 0; k < 5; k++) await page.click('#n-prox');
  confere(await atual() === SL.modalidades + 1, `${rotulo}: botão Avançar revela os itens e troca de slide`);
  await page.click('#n-ant');
  confere(await atual() === SL.modalidades, `${rotulo}: botão Voltar volta um slide`);

  // slides 4 a 6: retomada do Pilar 7 (quiz que grava em aulaExtras)
  await vai(SL.retomada1);
  await page.click('.s.on .opc[data-v="a"]');
  confere(/a resposta é outra/i.test(await fb()) && /precisar de um sócio/.test(await fb()), `${rotulo}: retomada errada mostra a certa`, await fb());
  await page.click('.s.on .opc[data-v="b"]');
  confere(/^isso/i.test(await fb()) && /precisar de um sócio/.test(await fb()), `${rotulo}: retomada certa confirma`, await fb());
  await vai(SL.retomada2); await page.click('.s.on .opc[data-v="a"]');
  confere(/^isso/i.test(await fb()) && /resultado, decisão, informação e saída/i.test(await fb()), `${rotulo}: retomada do que o sócio leva`, await fb());
  await vai(SL.retomada3); await page.click('.s.on .opc[data-v="a"]');
  confere(/a resposta é outra/i.test(await fb()) && /A Zion avalia cada caso/.test(await fb()), `${rotulo}: retomada do banco de áreas`, await fb());

  // slide 8: previsão (aulaExtras), que volta no slide «O dinheiro muda de quem é o risco»
  await vai(SL.previsao);
  await page.click('.s.on .opc[data-v="fecha"]');
  confere(/previsão guardada/i.test(await fb()), `${rotulo}: previsão guardada`, await fb());
  await vai(SL.risco); await espera(100);
  let eco = await page.locator('#prev-eco').innerText();
  confere(/conta passa a fechar/.test(eco) && /errada também ensina/.test(eco), `${rotulo}: a previsão volta no slide do risco`, eco);
  await vai(SL.previsao); await page.click('.s.on .opc[data-v="nao"]');
  await vai(SL.risco); await espera(100);
  eco = await page.locator('#prev-eco').innerText();
  confere(/Foi isso/.test(eco), `${rotulo}: previsão certa confirmada`, eco);

  // slide 10: a jornada das seis etapas (linha do tempo do motor)
  await vai(SL.jornada);
  await page.locator('.s.on .fases .bt').nth(3).click();
  const painel = await page.locator('.s.on .fases .painel').innerText();
  confere(/advogado/i.test(painel) && await page.locator('.s.on .fases .bt.on').count() === 1, `${rotulo}: a etapa 4 da jornada abre no painel`, painel);

  // slide 17: os cartões da sociedade viram no toque
  await vai(SL.sociedade);
  await page.locator('.s.on .pq').nth(2).click();
  confere(await page.locator('.s.on .pq.aberto').count() === 1 && /Participação não é poder/.test(await page.locator('.s.on .pq.aberto').textContent()), `${rotulo}: cartão «Quem decide» vira no toque`);
  // slide 16: quiz em qual modalidade a Zion não é sócia
  await vai(SL.quiz1);
  await page.locator('.s.on .op[data-certa]').click();
  confere(await page.locator('.s.on .op.certa').count() === 1 && /3 · Você e um investidor/.test(await page.locator('.s.on .op.certa').textContent()) && await page.locator('.s.on .quiz.resp .exp').isVisible(), `${rotulo}: quiz 1 (a 3) revela a explicação`);
  // slide 20: quiz da área no capital
  await vai(SL.quiz2);
  await page.locator('.s.on .op:not([data-certa])').first().click();
  confere(await page.locator('.s.on .op.errada').count() === 1 && await page.locator('.s.on .op.certa').count() === 1, `${rotulo}: quiz 2 marca a errada e mostra a certa`);
  // slide 23: as três modalidades no caso dela
  await vai(SL.encaixe);
  await page.locator('.s.on .pq').nth(0).click();
  confere(/Encaixa com condição/i.test(await page.locator('.s.on .pq.aberto').textContent()), `${rotulo}: encaixe da modalidade 1 vira`);
  // slide 31: ação de 30 dias
  await vai(SL.quiz3);
  await page.locator('.s.on .op[data-certa]').click();
  confere(/Cadastrar o terreno/.test(await page.locator('.s.on .op.certa').innerText()) && /28\/12\/2026/.test(await page.locator('.s.on .exp').innerText()), `${rotulo}: quiz 3 (cadastro, 28/12/2026)`);

  // slide 25: o quadro clicável (PLANO 7.4 e E3)
  await vai(SL.quadro);
  const poe = (nome, v) => page.evaluate(({ nome, v }) => { const el = document.querySelector(`.s.on [name="${nome}"]`); el.value = v; el.dispatchEvent(new Event('input', { bubbles: true })); }, { nome, v });
  const leQ = () => page.evaluate(() => { const s = document.querySelector('.s.on .sim'); const t = (k) => s.querySelector(`[data-r=${k}]`).textContent; return { marina: t('marina'), zion: t('zion'), adef: t('adef'), total: t('total'), txt: s.querySelector('[data-aviso]').textContent, opts: Array.from(s.querySelectorAll('select option')).map((o) => o.value) }; });
  let q = await leQ();
  confere(q.marina === 'R$ 179.200 · 5 itens' && q.zion === 'R$ 321.700 · 4 itens' && q.adef === 'R$ 343.755,02 · 8 itens' && q.total === 'R$ 844.655,02' && /investimento da 6B/.test(q.txt) && /Bate/.test(q.txt) && /Não é a divisão/.test(q.txt), `${rotulo}: quadro começa no da Marina (179.200 / 321.700 / 343.755,02 = 844.655,02)`, q);
  // as três somas por lado e o total batem com o plano (PLANO 7.4) e com o caso da Marina da ficha (QUADRO_MARINA)
  const fmt = (c) => 'R$ ' + (c % 100 ? (c / 100).toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) : (c / 100).toLocaleString('pt-BR'));
  confere(q.marina.startsWith(fmt(REF.plano.marina) + ' ·') && q.zion.startsWith(fmt(REF.plano.zion) + ' ·') && q.adef.startsWith(fmt(REF.plano.adef) + ' ·') && q.total === fmt(REF.plano.total), `${rotulo}: somas por lado e total do quadro = PLANO 7.4`, { aula: q, plano: REF.plano });
  if (REF.ficha) confere(q.marina.startsWith(fmt(REF.ficha.voce) + ' ·') && q.zion.startsWith(fmt(REF.ficha.zion) + ' ·') && q.adef.startsWith(fmt(REF.ficha.a_definir) + ' ·') && q.total === fmt(REF.ficha.total) && REF.ficha.linhas === 18, `${rotulo}: somas por lado e total do quadro = caso da Marina da ficha (QUADRO_MARINA, 18 linhas)`, { aula: q, ficha: REF.ficha });
  confere(!q.opts.includes('investidor') && q.opts.every((o) => ['marina', 'zion', 'a_definir'].includes(o)), `${rotulo}: na modalidade 1 não existe o lado do investidor`, Array.from(new Set(q.opts)));
  await poe('i2', 'zion'); q = await leQ();
  confere(q.marina === 'R$ 145.600 · 4 itens' && q.zion === 'R$ 355.300 · 5 itens' && q.adef === 'R$ 343.755,02 · 8 itens' && q.total === 'R$ 844.655,02', `${rotulo}: deck para a Zion (E3): 145.600 / 355.300 / 343.755,02, total igual`, q);
  await poe('i7', 'a_definir'); q = await leQ();
  confere(q.total === 'R$ 844.655,02' && !/%/.test(q.marina + q.zion + q.adef + q.txt), `${rotulo}: qualquer troca mantém o total e nunca mostra percentual`, q);
  confere(await page.locator('.s.on .sim.mexeu').count() === 1, `${rotulo}: aparece "Ajustado por você"`);
  await page.click('.s.on .reset'); q = await leQ();
  confere(q.marina === 'R$ 179.200 · 5 itens' && q.zion === 'R$ 321.700 · 4 itens' && q.total === 'R$ 844.655,02', `${rotulo}: botão volta ao quadro da Marina`, q);

  // slide 34: critério de conclusão e cadastro (respostas.d1)
  await vai(SL.cadastro);
  await page.click('.s.on .opc[data-v="nao"]');
  confere(/ação de 30 dias/.test(await fb()), `${rotulo}: "cadastro" grava com feedback`, await fb());
  // slide 35: advogado (respostas.d3)
  await vai(SL.advogado);
  await page.click('.s.on .opc[data-v="nao"]');
  confere(/Nada assinado antes do advogado/.test(await fb()), `${rotulo}: "advogado" grava com feedback`, await fb());
  const nav = await page.locator('#n-resp').innerText();
  confere(/6 de 6/.test(nav), `${rotulo}: barra mostra 6 de 6 respondidas`, nav);

  // slide 36: o nome (respostas.nome)
  await vai(SL.nome);
  await page.locator('#p-nome').fill('Ana Teste');
  await espera(100);
  confere((await est()).respostas.nome === 'Ana Teste', `${rotulo}: nome gravado em respostas.nome`);

  // slide 37: a ficha dentro da aula
  await vai(SL.ficha); await espera(400);
  const src = await page.evaluate(() => document.getElementById('diag-fr').src);
  confere(src === URL_FICHA, `${rotulo}: a ficha embutida abre ../../pilar7a/`, src);

  // teclado (computador) e toque (celular)
  await vai(1);
  if (!celular) {
    await page.keyboard.press('ArrowRight');
    confere(await atual() === 2, `${rotulo}: seta para a direita avança`);
    await page.keyboard.press('ArrowLeft');
    confere(await atual() === 1, `${rotulo}: seta para a esquerda volta`);
    await page.keyboard.press('End');
    confere(await atual() === N_SLIDES - 1, `${rotulo}: End vai ao último slide`);
    await page.keyboard.press('Home');
    confere(await atual() === 0, `${rotulo}: Home vai ao primeiro slide`);
    await page.keyboard.press('n');
    const notas = await page.locator('.zd-notas').innerText();
    confere(/abre a parte «com quem» da página 7/.test(notas), `${rotulo}: tecla N mostra as notas do apresentador`);
    await page.keyboard.press('n');
  } else {
    const swipe = (dx) => page.evaluate((dx) => {
      const t0 = new Touch({ identifier: 1, target: document.body, clientX: 200, clientY: 400 });
      const t1 = new Touch({ identifier: 1, target: document.body, clientX: 200 + dx, clientY: 405 });
      document.body.dispatchEvent(new TouchEvent('touchstart', { touches: [t0], changedTouches: [t0], bubbles: true }));
      document.body.dispatchEvent(new TouchEvent('touchend', { touches: [], changedTouches: [t1], bubbles: true }));
    }, dx);
    await swipe(-150);
    confere(await atual() === 2, `${rotulo}: deslizar para a esquerda avança`);
    await swipe(150);
    confere(await atual() === 1, `${rotulo}: deslizar para a direita volta`);
  }

  // último slide: link da ficha, link do cadastro e botão final
  await vai(N_SLIDES - 1);
  const links = await page.evaluate(() => ({ ficha: document.getElementById('abrir-ficha').href, cad: document.getElementById('abrir-cadastro').href, alvo: document.getElementById('abrir-cadastro').target }));
  confere(links.ficha === URL_FICHA, `${rotulo}: último slide leva a ../../pilar7a/`, links.ficha);
  confere(links.cad === URL_CADASTRO && links.alvo === '_blank', `${rotulo}: último slide tem o link do cadastro do banco de áreas (o mesmo do Pilar 7)`, links);
  confere((await page.locator('#n-prox').innerText()).includes('Abrir a ficha'), `${rotulo}: botão final vira "Abrir a ficha"`);
  const txtProx = await page.locator('.s.on').innerText();
  confere(/Meu Dossiê/.test(txtProx) && /ao lado da página 7/.test(txtProx) && /não envia nada/.test(txtProx) && /banco de áreas da Zion/.test(txtProx) && /advogado/.test(txtProx) && /Material educativo/.test(txtProx), `${rotulo}: slide Próximo lembra a pasta Meu Dossiê, o cadastro, o advogado e o aviso educativo`);

  // persistência: recarrega e confere
  await vai(SL.cadastro);
  await espera(200);
  const antes = await est();
  confere(antes.respostas.d1 === 'nao' && antes.respostas.d3 === 'nao' && antes.respostas.nome === 'Ana Teste' && antes.aulaExtras.slide === SL.cadastro && antes.aulaExtras.r_dinheiro === 'b' && antes.aulaExtras.r_socio === 'a' && antes.aulaExtras.r_banco === 'a' && antes.aulaExtras.previsao === 'nao', `${rotulo}: estado gravado na chave zion-t1-pilar7a`, antes);
  await page.reload();
  await espera(800);
  confere(await atual() === SL.cadastro, `${rotulo}: depois de recarregar, volta ao mesmo slide`);
  confere(await page.locator('.s.on .opc[data-v="nao"]').getAttribute('aria-pressed') === 'true', `${rotulo}: escolha continua marcada depois de recarregar`);
  confere(/6 de 6/.test(await page.locator('#n-resp').innerText()), `${rotulo}: contagem de respondidas persiste`);
  await page.goto(URL_AULA); // sem número no endereço: usa o slide salvo
  await espera(800);
  confere(await atual() === SL.cadastro, `${rotulo}: abrindo sem # no endereço, volta ao slide salvo`);
  await vai(SL.retomada1); await espera(200);
  confere(await page.locator('.s.on .opc[data-v="b"]').getAttribute('aria-pressed') === 'true', `${rotulo}: retomada continua marcada depois de recarregar`);
  await vai(SL.nome); await espera(200);
  confere(await page.locator('#p-nome').inputValue() === 'Ana Teste', `${rotulo}: nome continua no campo depois de recarregar`);
}

/* A estrutura da aula: título, data-bloco, números do caso e regras de texto. */
async function estrutura(page, rotulo) {
  const e = await page.evaluate(() => {
    const semNotas = document.querySelector('.zd-stage').cloneNode(true);
    semNotas.querySelectorAll('aside').forEach((a) => a.remove());
    return {
      titulo: document.title, deck: document.body.dataset.titulo,
      blocos: Array.from(document.querySelectorAll('.s')).map((s) => s.dataset.bloco || ''),
      html: document.documentElement.outerHTML,
      tela: semNotas.textContent,
      notas: Array.from(document.querySelectorAll('.s aside')).map((a) => a.textContent).join(' '),
      visivel: document.body.innerText,
      porSlide: Array.from(document.querySelectorAll('.s')).map((s) => { const c = s.cloneNode(true); c.querySelectorAll('aside').forEach((a) => a.remove()); return c.textContent; }),
    };
  });
  const tudo = e.tela + ' ' + e.notas;
  const semCodigo = e.html.replace(/<script[\s\S]*?<\/script>/g, '').replace(/<style[\s\S]*?<\/style>/g, '');
  confere(e.titulo === 'Aprofundamento 7A · Parcerias com a Zion' && e.deck === 'Aprofundamento 7A · Parcerias com a Zion', `${rotulo}: título «Aprofundamento 7A · Parcerias com a Zion»`, [e.titulo, e.deck]);
  // siglas internas e técnicas
  confere(!/ECROI/i.test(e.html), `${rotulo}: nenhuma sigla ECROI na página (tela, notas e atributos)`);
  confere(!/\b(NOI|EBITDA|VPL|TIR|ROI)\b|payback/i.test(semCodigo), `${rotulo}: sem NOI, EBITDA, VPL, TIR, payback e ROI`);
  confere(!/™|Quatro Portas|Tabela de Contribuição|Matriz de Alçadas|Mapa de Veículos|Jornada [AB]\b|\bmembro|\baluno/i.test(tudo), `${rotulo}: sem nomes com ™ das fontes, «Jornada A/B», «membro» nem «aluno»`);
  // SCP e SPE: por extenso na tela em que aparecem, com o aviso jurídico
  const telasSigla = e.porSlide.map((t, i) => [i, t]).filter(([, t]) => /\b(SCP|SPE)\b/.test(t));
  confere(telasSigla.length > 0 && telasSigla.every(([, t]) => (!/\bSCP\b/.test(t) || /sociedade em conta de participação/i.test(t) || /SCP ou SPE/.test(t)) && (!/\bSPE\b/.test(t) || /sociedade de propósito específico/i.test(t) || /SCP ou SPE/.test(t))), `${rotulo}: SCP e SPE por extenso na tela em que são explicadas`, telasSigla.map(([i]) => i + 1));
  const telaJuri = e.porSlide.find((t) => /Sociedade em conta de participação, a SCP/.test(t)) || '';
  confere(/Sociedade de propósito específico, a SPE/.test(telaJuri) && /Não é parecer jurídico/.test(telaJuri) && /O modelo de cada caso é definido com advogado e contador/.test(telaJuri), `${rotulo}: SCP e SPE em linguagem simples, com o aviso jurídico`);
  // «Bloco» só no sentido do curso: as duas partes da aula, com estes nomes exatos (GUIA 3.2 e I8)
  const BLOCOS_OK = ['Bloco 1 · As três modalidades e a sociedade', 'Bloco 2 · A parceria da Marina'];
  const blocosDA = Array.from(new Set(e.blocos.filter((b) => /bloco/i.test(b))));
  confere(JSON.stringify(blocosDA) === JSON.stringify(BLOCOS_OK), `${rotulo}: data-bloco usa exatamente «Bloco 1» e «Bloco 2» como as duas partes da aula`, blocosDA);
  const fora = (txt) => (txt.replace(/Bloco 1 · As três modalidades e a sociedade|Bloco 2 · A parceria(?: da Marina)?|(?:no|o|ao) Bloco [12]\b/g, '').match(/.{0,30}\bbloco\b.{0,30}/gi) || []);
  confere(!/Bloco\s*[3-9]/i.test(e.tela + e.notas + e.visivel + e.blocos.join(' ')), `${rotulo}: nenhum «Bloco 3» em diante`);
  confere(fora(e.tela).length === 0 && fora(e.notas).length === 0 && fora(e.visivel).length === 0, `${rotulo}: nenhum «Bloco» com outro sentido (tela, barra do topo e notas)`, [fora(e.tela), fora(e.notas), fora(e.visivel)].flat().slice(0, 5));
  confere(/Bloco 1 · As três modalidades e a sociedade/.test(e.tela) && /Bloco 2 · A parceria/.test(e.tela), `${rotulo}: os títulos das duas partes dizem «Bloco 1» e «Bloco 2»`);
  // ordem de primeira aparição
  const esperados = ['Abertura', 'Como funciona esta aula', 'Retomada · Pilar 7', 'Bloco 1 · As três modalidades e a sociedade', 'Quiz relâmpago', 'Bloco 2 · A parceria da Marina', 'Resumo', 'O 7A em cinco frases', 'A sua página 7A', 'Próximo'];
  const unicos = Array.from(new Set(e.blocos));
  confere(JSON.stringify(unicos) === JSON.stringify(esperados), `${rotulo}: data-bloco na ordem do plano`, unicos);
  confere(e.blocos.filter((b) => b === 'Quiz relâmpago').length === 3, `${rotulo}: três quizzes relâmpago`);
  // estrutura pedida
  confere(/Método Zion · Etapa 4 · Fechar a conta/.test(e.tela) && /O 7A em cinco frases/.test(e.tela) && /Retomada · Pilar 7/.test(e.html), `${rotulo}: selo da Etapa 4, «Retomada · Pilar 7» e «O 7A em cinco frases»`);
  confere(/Você já fez a página 7 no Pilar 7\. Aqui ela ganha uma página irmã, a 7A/.test(e.tela), `${rotulo}: abertura «Você já fez a página 7 no Pilar 7…»`);
  confere(/trouxe da 6B/.test(e.tela) && /Redesenhar/.test(e.tela) && /8,3 anos · Testar/.test(e.tela), `${rotulo}: retomada do que a Marina trouxe da 6B (Redesenhar, ajustado em Testar)`);
  confere(['Cadastro no banco de áreas', 'Potencial e infraestrutura', 'Alinhamento de perspectiva', 'O instrumento jurídico explicado', 'A área é sua, por escrito', 'As etapas do desenvolvimento'].every((t) => e.tela.includes(t)), `${rotulo}: a jornada da parceria em seis etapas`);
  confere(/A Zion como parceira/.test(e.tela) && /Investidor, Zion e você/.test(e.tela) && /Você e um investidor, com o método/.test(e.tela) && (e.tela.match(/Você entra com/g) || []).length >= 2 && (e.tela.match(/Depende do caso/g) || []).length >= 2, `${rotulo}: as três modalidades, quem entra com o quê e «quem opera: depende do caso»`);
  confere(/Qual instrumento mantém a área na minha matrícula nesta modalidade\?/.test(e.tela) && /Pergunta ao seu advogado/.test(e.tela), `${rotulo}: a pergunta da área ao advogado`);
  confere(/A divisão: o que entra na conversa/.test(e.tela.replace(/\s+/g, ' ')) && /Sem número de divisão: ela se define caso a caso, depois da análise e da conta \(6A e 6B\)\./.test(e.tela), `${rotulo}: a divisão sem números, com o rótulo fixo`);
  confere(/O dinheiro muda de quem é o risco\. Não muda a conta\./.test(e.tela.replace(/\s+/g, ' ')), `${rotulo}: «O dinheiro muda de quem é o risco. Não muda a conta.»`);
  // rótulos fixos
  confere(/Exemplo ilustrativo · dados fictícios\. Não são preços de referência\./.test(e.tela) && /A linha das cabanas é a cotação fictícia da 6A\. Não é o preço nem o valor da unidade que a Zion põe: tipo e valor saem da análise de cada caso\./.test(e.tela) && /A Zion também vende esse tipo de estrutura\. Compare com as outras cotações, como na 6A\./.test(e.tela), `${rotulo}: rótulos fixos (exemplo ilustrativo, linha das cabanas, loja)`);
  confere((e.tela.match(/A Zion avalia cada caso/g) || []).length >= 8 && (e.tela.match(/[Nn]ão é oferta de investimento/g) || []).length >= 6, `${rotulo}: «A Zion avalia cada caso» e «não é oferta de investimento» nas telas das modalidades`);
  // sem número de divisão e sem promessa
  confere(!/%/.test(tudo), `${rotulo}: nenhum «%» na tela nem nas notas`);
  confere(!/(?<![\d\/])\d{1,3}\s*\/\s*\d{1,3}(?![\d\/])|meio a meio|metade d/i.test(tudo), `${rotulo}: nenhum «50/50», «meio a meio» ou «metade»`);
  confere(!/garantid|renda passiva|lucro certo|sócio da Zion|sociedade com a Zion|parceiro Zion|seja o próximo destino|aprovad|Land Bank|pool de investidores|Radar|400 mil|20 anos no setor|mais de 20 anos|reunião estratégica/i.test(tudo), `${rotulo}: nenhuma promessa nem texto promocional proibido`);
  confere(!/Helena|Ribeir|Rodrigo|Priscila/.test(e.html), `${rotulo}: sem Helena, Chalés do Ribeirão nem Rodrigo e Priscila`);
  confere(!/—/.test(e.tela), `${rotulo}: sem travessão no texto da tela`);
  confere(!/<img[^>]+(fotos|operacoes)\//.test(e.html) && !/data-bg=/.test(e.html), `${rotulo}: sem fotos de hospedagem nem de pessoas`);
  // os números do caso da Marina
  const numeros = ['791.131', '844.655,02', '57.819,79', '15,0 anos', '8,3 anos', '179.200', '321.700', '187.040', '343.755,02', '28/12/2026'];
  const faltam = numeros.filter((n) => !e.tela.includes(n));
  confere(faltam.length === 0, `${rotulo}: os números do caso da Marina (PLANO, seção 7) aparecem na tela`, faltam);
  confere(/Conferência: 179\.200 \+ 321\.700 \+ 187\.040 = 687\.940/.test(e.notas) && /179\.200 \+ 321\.700 \+ 343\.755,02 = 844\.655,02/.test(e.notas) && /Bate\./.test(e.notas), `${rotulo}: a conferência do quadro fecha com «Bate.» nas notas`);
}

(async () => {
  const srv = await sobeServidor();
  const browser = await chromium.launch();
  fs.mkdirSync(DEMO, { recursive: true });
  try {
    const nRoteiro = slidesDoRoteiro();
    confere(REF.plano.marina === 17920000 && REF.plano.zion === 32170000 && REF.plano.adef === 34375502 && REF.plano.total === REF.plano.investimento6B, 'o plano fecha o quadro da Marina no investimento da 6B (R$ 844.655,02)', REF.plano);
    confere(!!REF.ficha, 'a ficha (docs/trilha1/pilar7a/logic.js) tem o caso da Marina (QUADRO_MARINA)', REF.ficha);
    for (const [rotulo, vp, celular, extra] of [
      ['celular 390x844', { width: 390, height: 844 }, true, { hasTouch: true, isMobile: true }],
      ['computador 1280x800', { width: 1280, height: 800 }, false, {}],
    ]) {
      const ctx = await novoContexto(browser, vp, extra);
      const page = await ctx.newPage(); vigia(page, rotulo);
      const resp = await page.goto(URL_AULA);
      confere(resp && resp.ok(), `${rotulo}: página abre (HTTP 200)`);
      await espera(600);
      const nPagina = await page.evaluate(() => document.querySelectorAll('.s').length);
      confere(nPagina === nRoteiro && nPagina === N_SLIDES, `${rotulo}: número de slides igual ao do roteiro`, { pagina: nPagina, roteiro: nRoteiro });
      const img = await page.evaluate(() => Array.from(document.images).filter((i) => i.complete && i.naturalWidth === 0).map((i) => i.src));
      confere(img.length === 0, `${rotulo}: todas as imagens carregam`, img);
      await estrutura(page, rotulo);
      if (celular) {
        await page.evaluate(() => ZD.vai(0, 'tudo')); await espera(700);
        await page.screenshot({ path: path.join(DEMO, 'aula-celular-capa.png') });
      }
      await percorre(page, rotulo, celular);
      await interacoes(page, rotulo, celular);
      await page.evaluate(() => { const t = document.getElementById('toast'); if (t) t.classList.remove('on'); }); // o aviso de retomada não entra nas capturas
      const foto = async (i, nome, ms) => { await page.evaluate((i) => ZD.vai(i, 'tudo'), i); await espera(ms || 900); await page.screenshot({ path: path.join(DEMO, nome) }); };
      if (celular) {
        await foto(12, 'aula-celular-modalidade1.png', 700);
        await foto(SL.quadro, 'aula-celular-quadro.png', 700);
      } else {
        await page.evaluate((i) => ZD.vai(i), SL.jornada); await espera(300);
        await page.locator('.s.on .fases .bt').nth(2).click(); await espera(700);
        await page.screenshot({ path: path.join(DEMO, 'aula-jornada.png') });
        await foto(12, 'aula-modalidade1.png');
        await foto(17, 'aula-scp-spe.png');
        await foto(18, 'aula-area-advogado.png');
        await foto(20, 'aula-divisao.png');
        await foto(SL.encaixe, 'aula-encaixe.png');
        await page.evaluate(() => { document.querySelectorAll('.s.on .pq').forEach((p) => p.classList.add('aberto')); }); await espera(800);
        await page.screenshot({ path: path.join(DEMO, 'aula-encaixe-aberto.png') });
        await foto(SL.quadroTab, 'aula-quadro-marina.png');
        await page.evaluate((i) => ZD.vai(i), SL.quadro); await espera(300);
        await page.evaluate(() => { const el = document.querySelector('.s.on [name=i2]'); el.value = 'zion'; el.dispatchEvent(new Event('input', { bubbles: true })); });
        await espera(500);
        await page.screenshot({ path: path.join(DEMO, 'aula-quadro-clicavel.png') });
        await page.evaluate(() => { const s = document.querySelector('.s.on .sim'); s._reset && s._reset(); });
        await foto(SL.risco, 'aula-dinheiro-risco.png');
        await foto(32, 'aula-cinco-frases.png');
        await foto(N_SLIDES - 1, 'aula-proximo.png');
      }
      await ctx.close();
    }

    // a ficha já tem dados neste aparelho: a aula não apaga nada e grava só respostas.d1, respostas.d3 e respostas.nome
    {
      const ctx = await novoContexto(browser, { width: 390, height: 844 }, { hasTouch: true, isMobile: true });
      await ctx.addInitScript(() => {
        if (sessionStorage.getItem('semeado')) return; sessionStorage.setItem('semeado', '1');
        localStorage.setItem('zion-t1-pilar7', JSON.stringify({ atualizado: '2026-11-27T10:00:00Z', respostas: { nome: 'Marina Exemplo', socio: 'nao' }, resumo: { dados: { participacao_ilustrativa: 50 } } }));
        localStorage.setItem('zion-t1-pilar7a', JSON.stringify({ versao: 1, respostas: { projeto: 'Cabanas da Serra', situacao: 'terreno', preferida: '' }, resumo: { dados: { quadro: [1, 2, 3] } } }));
      });
      const page = await ctx.newPage(); vigia(page, 'ficha semeada');
      await page.goto(URL_AULA + '#' + (SL.nome + 1)); await espera(700);
      confere(await page.locator('#p-nome').inputValue() === 'Marina Exemplo', 'ficha semeada: o nome vem de outra página do Dossiê (página 7)');
      await page.evaluate((i) => ZD.vai(i), SL.retomada1); await page.click('.s.on .opc[data-v="b"]');
      await page.evaluate((i) => ZD.vai(i), SL.previsao); await page.click('.s.on .opc[data-v="divisao"]');
      await page.evaluate((i) => ZD.vai(i), SL.cadastro); await page.click('.s.on .opc[data-v="sim"]');
      await page.evaluate((i) => ZD.vai(i), SL.advogado); await page.click('.s.on .opc[data-v="sim"]');
      await espera(150);
      const d = await page.evaluate(() => JSON.parse(localStorage.getItem('zion-t1-pilar7a')));
      const chaves = Object.keys(d.respostas).sort().join(',');
      confere(chaves === 'd1,d3,nome,preferida,projeto,situacao' && d.respostas.d1 === 'sim' && d.respostas.d3 === 'sim' && d.respostas.nome === 'Marina Exemplo', 'a aula grava só respostas.d1, respostas.d3 e respostas.nome', d.respostas);
      confere(d.respostas.projeto === 'Cabanas da Serra' && d.respostas.situacao === 'terreno' && d.respostas.preferida === '' && d.versao === 1 && d.resumo && d.resumo.dados.quadro.length === 3, 'a aula não apaga o que a ficha guardou (e não escolhe a modalidade)', d);
      confere(d.aulaExtras.r_dinheiro === 'b' && d.aulaExtras.previsao === 'divisao' && d.aulaExtras.cadastro === 'sim' && d.aulaExtras.advogado === 'sim', 'retomada e previsão ficam em aulaExtras', d.aulaExtras);
      const p7 = await page.evaluate(() => JSON.parse(localStorage.getItem('zion-t1-pilar7')));
      confere(JSON.stringify(Object.keys(p7.respostas).sort()) === '["nome","socio"]' && !p7.aulaExtras, 'a aula não grava na chave da página 7');
      const txt = await page.evaluate(() => document.body.innerText);
      confere(!/50\s*%|participação ilustrativa/i.test(txt), 'a aula não mostra a participação ilustrativa da página 7');
      await ctx.close();
    }

    // JSON quebrado na chave: a aula abre e responde
    {
      const ctx = await novoContexto(browser, { width: 1280, height: 800 });
      await ctx.addInitScript(() => { if (!sessionStorage.getItem('q')) { sessionStorage.setItem('q', '1'); localStorage.setItem('zion-t1-pilar7a', '{quebrado'); } });
      const page = await ctx.newPage(); vigia(page, 'JSON quebrado');
      await page.goto(URL_AULA + '#' + (SL.retomada1 + 1)); await espera(600);
      await page.click('.s.on .opc[data-v="b"]');
      confere(/^isso/i.test(await page.locator('.s.on .fb').innerText()), 'JSON quebrado: a pergunta responde e não quebra');
      await ctx.close();
    }

    // turma de acompanhamento
    {
      const ctx = await novoContexto(browser, { width: 1280, height: 800 });
      const page = await ctx.newPage(); vigia(page, 'turma');
      await page.goto(URL_AULA + '?turma=acompanhamento#' + N_SLIDES); await espera(500);
      const t = await page.evaluate(() => ({ passo: document.getElementById('passo2').textContent, href: document.getElementById('abrir-ficha').href }));
      confere(/páginas 7 e 7A ao encontro do Pilar 7/.test(t.passo) && t.href === `${URL_FICHA}?turma=acompanhamento`, 'turma de acompanhamento: passo 2 e link trocados', t);
      await ctx.close();
    }

    // modo apresentador: a outra janela recebe as notas do slide atual
    {
      const ctx = await novoContexto(browser, { width: 1280, height: 800 });
      const page = await ctx.newPage(); vigia(page, 'aula com apresentador');
      await page.goto(URL_AULA + '#1'); await espera(500);
      const apr = await ctx.newPage(); vigia(apr, 'janela do apresentador');
      await apr.goto(URL_AULA + '?apresentador'); await espera(1500);
      await page.evaluate((i) => ZD.vai(i), SL.quadro); await espera(800);
      const nt = await apr.locator('#nt').innerText();
      const pos = await apr.locator('#pos').innerText();
      confere(/Peça que alguém passe o deck/.test(nt) && new RegExp(`Slide ${SL.quadro + 1} de ${N_SLIDES}`).test(pos), 'modo apresentador mostra o slide e as notas certas', { pos, nt: nt.slice(0, 60) });
      await apr.click('#prox'); await espera(500);
      const i2 = await page.evaluate(() => Array.from(document.querySelectorAll('.s')).findIndex((s) => s.classList.contains('on')));
      confere(i2 === SL.quadro + 1, 'botão Avançar do apresentador troca o slide da aula', i2);
      await ctx.close();
    }

    // sem armazenamento (navegação privada que bloqueia): a aula segue funcionando
    {
      const ctx = await novoContexto(browser, { width: 390, height: 844 }, { hasTouch: true, isMobile: true });
      await ctx.addInitScript(() => { const erro = () => { throw new Error('bloqueado'); }; Storage.prototype.getItem = erro; Storage.prototype.setItem = erro; });
      const page = await ctx.newPage(); vigia(page, 'sem armazenamento');
      await page.goto(URL_AULA + '#' + (SL.cadastro + 1)); await espera(600);
      await page.click('.s.on .opc[data-v="nao"]'); await espera(150);
      confere(/ação de 30 dias/.test(await page.locator('.s.on .fb').innerText()), 'sem armazenamento: a pergunta responde e não quebra');
      await ctx.close();
    }
  } finally {
    await browser.close();
    srv.kill();
  }
  confere(resultado.erros.length === 0, 'zero erros de JS na aula', resultado.erros.slice(0, 10));
  if (resultado.daFicha.length) console.log('Mensagens da ficha embutida (não contam como erro da aula): ' + resultado.daFicha.length + ' · ' + Array.from(new Set(resultado.daFicha.map((x) => x.replace(/^\[[^\]]*\] /, '')))).slice(0, 5).join(' | '));
  console.log('Domínios externos bloqueados no teste: ' + (resultado.bloqueados.size ? Array.from(resultado.bloqueados).join(', ') : 'nenhum pedido externo'));
  console.log(`Verificações aprovadas: ${resultado.ok} · reprovadas: ${resultado.falhas.length}`);
  resultado.falhas.forEach((f) => console.log('FALHA · ' + f));
  process.exit(resultado.falhas.length ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(2); });
