const test = require('node:test'), assert = require('node:assert/strict'), http = require('http');
const F = require('../app/js/features.js'), S = require('../app/js/safety.js'), P = require('../app/js/projection.js'), Pr = require('../server/protocols.js'), { Guard } = require('../server/guard.js'), { createServer } = require('../server/server.js');
const SR = 22050;
const tone = (f, s, a = 0.5) => Float32Array.from({ length: SR * s }, (_, i) => a * Math.sin(2 * Math.PI * f * i / SR));
const mean = (a) => a.reduce((x, y) => x + y, 0) / a.length;

test('FFT: seno de 1 kHz cai no bin correto', () => { const n = 2048, b = tone(1000, 1).subarray(0, n), m = F.magnitude(b); let k = 0; for (let i = 1; i < m.length; i++) if (m[i] > m[k]) k = i; assert.ok(Math.abs(k * SR / n - 1000) < SR / n); });
test('bandas: grave excita sub/bass, agudo excita high', () => {
  const lo = F.analyzePCM(tone(45, 8), SR, 30), hi = F.analyzePCM(tone(5000, 8), SR, 30), L = lo[lo.length - 1], H = hi[hi.length - 1];
  assert.ok(L.sub > 0.5 && L.high < 0.05, JSON.stringify(L)); assert.ok(H.high > 0.5 && H.sub < 0.05, JSON.stringify(H)); });
test('batida e BPM: kick a 72 BPM é detectado (±4 BPM)', () => {
  const pcm = new Float32Array(SR * 24), per = 60 / 72; for (let k = 0; k * per < 24; k++) { const s0 = Math.floor(k * per * SR); for (let i = 0; i < SR * 0.25; i++) pcm[s0 + i] += 0.8 * Math.sin(2 * Math.PI * 60 * i / SR) * Math.exp(-i / (SR * 0.06)); }
  const f = F.analyzePCM(pcm, SR, 30), tail = f.slice(-60); assert.ok(f.some(x => x.beat > 0.9), 'sem batida'); const bpm = tail[tail.length - 1].bpm; assert.ok(Math.abs(bpm - 72) <= 4, 'bpm=' + bpm); });
test('silêncio é detectado após 1,5 s', () => { const f = F.analyzePCM(new Float32Array(SR * 4), SR, 30); assert.equal(f[f.length - 1].silent, 1); const g = F.analyzePCM(tone(220, 4), SR, 30); assert.equal(g[g.length - 1].silent, 0); });
test('mudança de intensidade gera sinal de transição', () => { const pcm = new Float32Array(SR * 20); pcm.set(tone(220, 10, 0.02), 0); pcm.set(tone(220, 10, 0.6), SR * 10); const f = F.analyzePCM(pcm, SR, 30); assert.ok(Math.max(...f.map(x => x.transition)) > 0.1); });
test('croma: nota Lá (440 Hz) puxa matiz estável', () => { const f = F.analyzePCM(tone(440, 20), SR, 30); const a = f[f.length - 30].hue, b = f[f.length - 1].hue; assert.ok(Math.abs(a - b) < 0.02); });

test('segurança visual: estímulo de 4 Hz não vira flash (variação de luminância < 10% e ≤ 3 por s)', () => {
  const L = new S.VisualLimiter(), luma = []; for (let i = 0; i < 600; i++) { const t = i / 60; luma.push(L.apply({ energy: Math.sin(t * 2 * Math.PI * 4) > 0 ? 1 : 0, beat: i % 15 === 0 ? 1 : 0 }, { intensity: 1, brightness: 1 }, 1 / 60).gain); }
  const r = S.flashRisk(luma, 60); assert.ok(r.safe, JSON.stringify(r)); assert.ok(Math.max(...luma) <= 0.8 + 1e-9); });
test('segurança visual: modo baixa estimulação reduz brilho e velocidade', () => { const a = new S.VisualLimiter(), b = new S.VisualLimiter({ lowStimulation: true }); let pa, pb; for (let i = 0; i < 600; i++) { pa = a.apply({ energy: 1, beat: 0 }, {}, 1 / 30); pb = b.apply({ energy: 1, beat: 0 }, {}, 1 / 30); } assert.ok(pb.gain < pa.gain * 0.7 && pb.speed < pa.speed * 0.7); });
test('segurança visual: limites independentes (brilho, velocidade, contraste)', () => { const L = new S.VisualLimiter({ maxBrightness: 0.4, maxSpeed: 0.3, maxContrast: 1.0 }); let p; for (let i = 0; i < 900; i++) p = L.apply({ energy: 1, beat: 1 }, { speed: 5, contrast: 3, brightness: 3 }, 1 / 30); assert.ok(p.gain <= 0.4 + 1e-9 && p.speed <= 0.3 + 1e-9 && p.contrast <= 1.0); });

test('fulldome: zênite no centro, horizonte na borda (equidistante), ida-e-volta exata', () => {
  const o = { coverageDeg: 180 }; assert.deepEqual(P.domeProject([0, 1, 0], o).slice(0, 2), [0, 0]); const h = P.domeProject([1, 0, 0], o); assert.ok(Math.abs(Math.hypot(h[0], h[1]) - 1) < 1e-9); assert.equal(P.domeProject([0, -1, 0], o), null);
  const half = P.domeProject([Math.sin(Math.PI / 4), Math.cos(Math.PI / 4), 0], o); assert.ok(Math.abs(Math.hypot(half[0], half[1]) - 0.5) < 1e-9, 'raio ∝ ângulo');
  for (const k1 of [0, 0.08, -0.05]) { const oo = { coverageDeg: 180, k1, rotationDeg: 20, centerOffset: [0.05, -0.03], radiusScale: 0.95 }; const d = P.domeUnproject([0.31, 0.22], oo), n = P.domeProject(d, oo); assert.ok(Math.abs(n[0] - 0.31) < 1e-6 && Math.abs(n[1] - 0.22) < 1e-6); } });
test('wide e info da Bubble', () => { assert.ok(P.widePanorama([0, 0, 1], 160, 60)); assert.equal(P.widePanorama([1, 0, -1], 160, 60), null); const i = P.bubbleInfo(P.DEFAULT_BUBBLE); assert.ok(i.areaCobertaM2 > 20 && i.mmPorPixelNoZenite > 0); });

test('OSC: /a ,f 0.5 codificado conforme a especificação', () => { const b = Pr.encodeOSC('/zion/v', [0.5]); assert.equal(b.length % 4, 0); assert.equal(b.slice(0, 8).toString('latin1').replace(/\0/g, ''), '/zion/v'); assert.equal(b.readFloatBE(b.length - 4), 0.5); });
test('Art-Net: cabeçalho ArtDMX, opcode 0x5000, universo e comprimento', () => { const b = Pr.encodeArtDmx(3, 7, [10, 20, 30, 40]); assert.equal(b.slice(0, 7).toString(), 'Art-Net'); assert.equal(b.readUInt16LE(8), 0x5000); assert.equal(b[12], 7); assert.equal(b.readUInt16LE(14), 3); assert.equal(b.readUInt16BE(16), 4); assert.deepEqual([...b.slice(18)], [10, 20, 30, 40]); });
test('MQTT 3.1.1: CONNECT e PUBLISH bem formados', () => { const c = Pr.mqttConnect('zion'); assert.equal(c[0], 0x10); assert.equal(c.slice(4, 8).toString(), 'MQTT'); const p = Pr.mqttPublish('a/b', '0.5'); assert.equal(p[0], 0x30); assert.equal(p.slice(-3).toString(), '0.5'); });

const cfg = require('../server/config/automation.json');
test('guarda: tetos de intensidade e opt-in', () => { const g = new Guard(cfg); assert.equal(g.check('wind', { level: 0.4 }).ok, false); g.setOptIn({ wind: true, vibration: true }); assert.equal(g.check('wind', { level: 0.9 }).cmd.level, cfg.caps.wind); assert.equal(g.check('vibration', { level: 1 }).cmd.level, cfg.caps.vibration); assert.equal(g.check('light', { r: 300, g: 0, b: 0, w: 0, i: 1 }).cmd.i, cfg.caps.light); });
test('guarda: bloqueia ventilação/insuflação/segurança', () => { const g = new Guard(cfg); for (const c of ['ventilation', 'insuflacao', 'inflation', 'pressurization', 'safety_alarm', 'exhaust_fan']) assert.equal(g.check(c, { level: 0 }).ok, false, c); assert.equal(g.check('wind', { level: 0 }, { target: 'ventilacao_essencial' }).ok, false); });
test('guarda: aromas não disparam por batida; intervalo, duração, limite/hora e renovação do ar', () => { let t = 0; const g = new Guard(cfg, () => t); g.setOptIn({ scent: true });
  assert.equal(g.check('scent', { on: true, fragrance: 'cedro' }, { source: 'beat' }).ok, false);
  const a = g.check('scent', { on: true, fragrance: 'cedro', durationSec: 999 }); assert.ok(a.ok && a.cmd.durationSec === cfg.scent.maxOnSec);
  t += 30; assert.equal(g.check('scent', { on: true, fragrance: 'cedro' }).ok, false, 'renovação');
  t += cfg.scent.maxOnSec + cfg.scent.renewalPauseSec + 1; assert.equal(g.check('scent', { on: true, fragrance: 'lavanda' }).ok, true);
  let n = 1; for (let i = 0; i < 9; i++) { t += cfg.scent.maxOnSec + cfg.scent.renewalPauseSec + 1; if (g.check('scent', { on: true, fragrance: 'cedro' }).ok) n++; } assert.ok(n <= cfg.scent.maxPerHour, 'n=' + n); });
test('guarda: falha encerra estímulos não essenciais e não toca ventilação', () => { const g = new Guard(cfg), k = g.fail('x'); assert.deepEqual(k.map(x => x[0]).sort(), ['light', 'scent', 'vibration', 'wind']); assert.ok(k.every(([c]) => !/vent|inflat|insufl/.test(c))); });

test('servidor: físico desativado por padrão; simulador recebe comandos; kill; sem retomada; log', async () => {
  const fs = require('fs'), os = require('os'), path = require('path'); const logDir = fs.mkdtempSync(path.join(os.tmpdir(), 'zlog-')); const s = createServer({ logDir }); await new Promise(r => s.server.listen(0, r)); const port = s.server.address().port;
  const call = (m, p, b) => new Promise((res) => { const rq = http.request({ port, path: p, method: m, headers: { 'content-type': 'application/json' } }, (r) => { let d = ''; r.on('data', c => d += c); r.on('end', () => res({ code: r.statusCode, body: d ? JSON.parse(d) : null })); }); if (b) rq.write(JSON.stringify(b)); rq.end(); });
  assert.equal(s.sim.physical, false); assert.match((await call('GET', '/api/state')).body.session, /nunca retomada/);
  assert.equal((await call('POST', '/api/stimuli', { channel: 'wind', value: { level: 0.3 } })).code, 422);
  await call('POST', '/api/optin', { wind: true }); const r = await call('POST', '/api/stimuli', { channel: 'wind', value: { level: 0.9 } }); assert.equal(r.code, 200); assert.equal(r.body.how, 'simulado'); assert.equal(s.sim.wind, 0.5);
  assert.equal((await call('POST', '/api/stimuli', { channel: 'ventilation', value: { level: 0 } })).code, 422);
  await call('POST', '/api/kill'); assert.equal(s.sim.wind, 0); const log = (await call('GET', '/api/log')).body; assert.ok(log.some(l => l.type === 'interrupcao_imediata') && log.some(l => l.type === 'recusado')); s.close(); });
