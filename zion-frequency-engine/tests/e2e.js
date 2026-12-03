/* Teste ponta a ponta (Playwright/Chromium com WebGL2 por software): painel + saída do cliente + música + simulador. Gera capturas em tests/e2e_out/. */
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), assert = require('assert');
const { createServer } = require('../server/server.js'); const OUT = path.join(__dirname, 'e2e_out'); fs.mkdirSync(OUT, { recursive: true });
const rec = process.argv.includes('--record');
(async () => {
  const s = createServer({ logDir: fs.mkdtempSync(require('os').tmpdir() + '/zl-') }); await new Promise(r => s.server.listen(0, r)); const port = s.server.address().port, base = `http://localhost:${port}`;
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required', '--use-fake-ui-for-media-stream'] });
  const ctx = await b.newContext({ viewport: { width: 1360, height: 900 }, ...(rec ? { recordVideo: { dir: OUT, size: { width: 1360, height: 900 } } } : {}) }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/GPU stall|favicon/.test(m.text())) errs.push(m.text()); });
  const step = (n) => console.log('✔', n); const sleep = (ms) => new Promise(r => setTimeout(r, ms));
  await p.goto(base + '/'); await p.waitForSelector('#uniChips .chip'); assert.equal(await p.locator('#uniChips .chip').count(), 12); step('painel carrega com 12 universos');
  assert.match(await p.locator('#bPhys').textContent(), /SIMULA/); step('integração física: SIMULAÇÃO por padrão');
  await p.waitForFunction(() => document.querySelectorAll('#trackSel option').length > 1); await p.selectOption('#trackSel', { label: '★ teste_ocean_40s.mp3' }); step('música da pasta do operador listada');
  await p.screenshot({ path: path.join(OUT, '01_painel_inicial.png') });
  // modos de saída e calibração
  for (const m of ['standard', 'wide', 'dome']) { await p.selectOption('#outMode', m); await sleep(700); await p.locator('#pv').screenshot({ path: path.join(OUT, `02_modo_${m}.png`) }); } step('modos STANDARD / WIDE / FULLDOME');
  await p.selectOption('#outMode', 'dome'); for (const c of [1, 2, 3]) { await p.selectOption('#calSel', String(c)); await sleep(500); await p.locator('#pv').screenshot({ path: path.join(OUT, `03_calibracao_${c}.png`) }); } await p.selectOption('#calSel', '0'); step('padrões de calibração (grade, círculos, pontos)');
  await p.click('.tab[data-k="proj"]'); await p.click('#pjMulti'); await sleep(900); await p.locator('#pv').screenshot({ path: path.join(OUT, '04_multiprojecao.png') }); step('MULTI-PROJECTION (2 projetores + edge blend)'); await p.selectOption('#outMode', 'dome');
  await p.click('.tab[data-k="sessao"]');
  // saída do cliente (2ª janela)
  const d = await ctx.newPage(); d.on('pageerror', e => errs.push('display: ' + e.message)); await d.setViewportSize({ width: 800, height: 800 }); await d.goto(base + '/display.html?mode=dome&count=60000'); await sleep(1500); step('saída do cliente carrega (sem menus)');
  assert.equal(await d.locator('button, input, select').count(), 0); step('saída do cliente não contém controles nem informações técnicas');
  // sessão
  await p.selectOption('#durSel', '120'); await p.check('#optWind'); await p.check('#optVib'); await p.check('#optScent'); await p.click('#bStart'); await sleep(7000);
  const t1 = await p.evaluate(() => ({ el: __panel.rt.t, f: __panel.rt.lastFeat, playing: __panel.audio.playing, q: __panel.engine.quality })); assert.ok(t1.playing, 'áudio não tocou'); assert.ok(t1.f.energy > 0.05 && t1.f.sub !== undefined, 'features vazias'); step(`música tocando e analisada em tempo real (energia ${t1.f.energy.toFixed(2)}, graves ${t1.f.bass.toFixed(2)}, bpm ${t1.f.bpm})`);
  const st = await (await fetch(base + '/api/state')).json(); assert.ok(st.sim.light.i > 0, 'luz simulada não recebeu'); step('simulador de equipamentos recebeu comandos de luz'); await p.screenshot({ path: path.join(OUT, '05_painel_em_sessao.png') }); await d.screenshot({ path: path.join(OUT, '06_saida_cliente.png') });
  await p.fill('#c_intensity', '0.5'); await p.dispatchEvent('#c_intensity', 'input'); await p.click('#uniChips .chip[data-k="aurora"]'); await sleep(2500); await p.locator('#pv').screenshot({ path: path.join(OUT, '07_transicao_aurora.png') }); step('troca de universo com transição sem interromper a música'); assert.ok(await p.evaluate(() => __panel.audio.playing));
  await p.click('#bPause'); await sleep(600); assert.equal(await p.evaluate(() => __panel.audio.playing), false); await p.click('#bResume'); await sleep(800); assert.equal(await p.evaluate(() => __panel.audio.playing), true); step('pausa e retomada');
  await p.click('#bKill'); await sleep(600); const st2 = await (await fetch(base + '/api/state')).json(); assert.equal(st2.sim.wind, 0); assert.equal(st2.sim.vibration, 0); assert.equal(st2.sim.scent.on, false); step('INTERROMPER EFEITOS: brisa, aroma e vibração zerados imediatamente');
  await p.click('#bStop'); await sleep(500); await p.selectOption('#runMode', 'infinite'); await p.selectOption('#trackSel', ''); await p.click('#bStart'); await sleep(3000); const m = await p.evaluate(() => __panel.rt.mode); assert.equal(m, 'infinite'); step('modo INFINITE GENERATIVE sem música'); await p.click('#bStop');
  await p.waitForFunction(() => document.querySelectorAll('#videoSel option').length > 1); await p.selectOption('#runMode', 'video'); await p.selectOption('#videoSel', { index: 1 }); await p.click('#bStart'); await sleep(2500); assert.ok(await p.evaluate(() => { const v = document.getElementById('pvVideo'); return !v.classList.contains('hide') && !v.paused && v.currentTime > 0.5; }), 'vídeo não tocou'); step('modo VIDEO EXPERIENCE toca vídeo fulldome no preview'); await p.click('#bStop');
  assert.equal(errs.length, 0, 'erros de página: ' + errs.join(' | ')); step('nenhum erro de console/página');
  await ctx.close(); await b.close(); s.close(); console.log('\nE2E OK');
})().catch(e => { console.error('E2E FALHOU:', e.message); process.exit(1); });
