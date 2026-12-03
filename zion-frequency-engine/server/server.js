/* ZION FREQUENCY ENGINE · servidor local (Node, sem dependências): estáticos, API, SSE, simulador de equipamentos e adaptadores OSC/MQTT/Art-Net.
   Estado inicial SEMPRE ocioso: nenhuma sessão é retomada automaticamente após reinício ou falta de energia. */
const http = require('http'), fs = require('fs'), path = require('path'), dgram = require('dgram'), net = require('net');
const { Guard } = require('./guard'), P = require('./protocols');
const ROOT = path.join(__dirname, '..'), APP = path.join(ROOT, 'app');
const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.woff2': 'font/woff2', '.mp3': 'audio/mpeg', '.wav': 'audio/wav', '.flac': 'audio/flac', '.mp4': 'video/mp4', '.svg': 'image/svg+xml', '.png': 'image/png' };
function createServer(opts = {}) {
  const cfg = JSON.parse(fs.readFileSync(opts.configPath || path.join(__dirname, 'config', 'automation.json'), 'utf8')); if (opts.override) Object.assign(cfg, opts.override);
  const physical = !!(cfg.physicalEnabled && process.env.ZION_PHYSICAL === '1');
  const guard = new Guard(cfg), logDir = opts.logDir || path.join(ROOT, 'logs'); fs.mkdirSync(logDir, { recursive: true });
  const log = (type, data) => { const line = JSON.stringify({ t: new Date().toISOString(), type, ...data }); fs.appendFileSync(path.join(logDir, 'engine.log'), line + '\n'); sse({ type: 'log', ...JSON.parse(line) }); };
  const clients = new Set(); const sse = (o) => { const s = `data: ${JSON.stringify(o)}\n\n`; clients.forEach(c => c.write(s)); };
  const udp = dgram.createSocket('udp4'); let seq = 0;
  const sim = { light: { r: 0, g: 0, b: 0, w: 0, i: 0 }, wind: 0, vibration: 0, scent: { on: false, fragrance: null }, physical, sent: [] };
  function dispatch(channel, cmd) {
    Object.assign(sim.light, channel === 'light' ? cmd : {}); if (channel === 'wind') sim.wind = cmd.level; if (channel === 'vibration') sim.vibration = cmd.level; if (channel === 'scent') sim.scent = { on: !!cmd.on, fragrance: cmd.fragrance || null };
    sse({ type: 'sim', sim }); if (!physical) return 'simulado'; const a = cfg.adapters[channel]; if (!a) return 'sem adaptador';
    try {
      if (a.type === 'artnet') { const d = Buffer.alloc(a.startChannel + a.map.length - 1); a.map.forEach((k, i) => d[a.startChannel - 1 + i] = k === 'w' ? cmd.w : Math.round(cmd[k] * cmd.i)); udp.send(P.encodeArtDmx(a.universe, seq++, d), a.port, a.host); }
      else if (a.type === 'osc') udp.send(P.encodeOSC(a.address, [cmd.level ?? 0]), a.port, a.host);
      else if (a.type === 'mqtt') { const s = net.connect(a.port, a.host); s.on('error', (e) => log('erro_adaptador', { channel, e: e.message })); s.on('connect', () => { s.write(P.mqttConnect('zion-engine-' + process.pid)); s.write(P.mqttPublish(a.topic.replace('{fragrance}', cmd.fragrance || ''), JSON.stringify(cmd))); setTimeout(() => s.end(), 200); }); }
    } catch (e) { log('erro_adaptador', { channel, e: String(e) }); for (const [c, v] of guard.fail(e)) dispatch(c, v); return 'erro'; }
    return 'enviado';
  }
  function handle(req, res) {
    const u = new URL(req.url, 'http://x'), p = u.pathname; const json = (o, c = 200) => { res.writeHead(c, { 'content-type': 'application/json' }); res.end(JSON.stringify(o)); };
    const body = () => new Promise(r => { const b = []; req.on('data', d => b.push(d)); req.on('end', () => r(Buffer.concat(b))); });
    if (p === '/api/events') { res.writeHead(200, { 'content-type': 'text/event-stream', 'cache-control': 'no-cache' }); res.write(`data: ${JSON.stringify({ type: 'hello', sim, physical })}\n\n`); clients.add(res); req.on('close', () => clients.delete(res)); return; }
    if (p === '/api/state') return json({ sim, physical, errors: guard.errors, optIn: guard.optIn, session: 'ociosa (nunca retomada automaticamente)' });
    if (p === '/api/config') return json({ caps: cfg.caps, scent: cfg.scent, physicalEnabled: cfg.physicalEnabled, physicalActive: physical });
    if (p === '/api/optin' && req.method === 'POST') return body().then(b => { guard.setOptIn(JSON.parse(b || '{}')); log('opt_in', { optIn: guard.optIn }); json({ ok: true, optIn: guard.optIn }); });
    if (p === '/api/stimuli' && req.method === 'POST') return body().then(b => { const { channel, value, meta } = JSON.parse(b); const r = guard.check(channel, value, meta || {}); if (!r.ok) { log('recusado', { channel, reason: r.reason }); return json(r, 422); } const how = dispatch(channel, r.cmd); log('estimulo', { channel, cmd: r.cmd, how }); json({ ok: true, cmd: r.cmd, how }); });
    if (p === '/api/kill' && req.method === 'POST') { for (const [c, v] of guard.killCmds()) dispatch(c, v); log('interrupcao_imediata', {}); return json({ ok: true, nota: 'estímulos não essenciais encerrados; ventilação/insuflação da Bubble não são afetadas' }); }
    if (p === '/api/log') { const f = path.join(logDir, 'engine.log'); return json(fs.existsSync(f) ? fs.readFileSync(f, 'utf8').trim().split('\n').slice(-200).map(JSON.parse) : []); }
    if (p === '/api/client-error' && req.method === 'POST') return body().then(b => { log('falha_cliente', { e: String(b).slice(0, 500) }); for (const [c, v] of guard.fail('falha no cliente')) dispatch(c, v); json({ ok: true }); });
    if (p === '/api/presets') { const dir = path.join(APP, 'presets'); const walk = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap(e => e.isDirectory() ? walk(path.join(d, e.name)) : e.name.endsWith('.json') ? [path.relative(dir, path.join(d, e.name))] : []); if (req.method === 'POST') return body().then(b => { const o = JSON.parse(b); const n = String(o.id || o.nome || 'custom').toLowerCase().replace(/[^a-z0-9_-]+/g, '_').slice(0, 60); fs.mkdirSync(path.join(dir, 'user'), { recursive: true }); fs.writeFileSync(path.join(dir, 'user', n + '.json'), JSON.stringify(o, null, 1)); json({ ok: true, file: 'user/' + n + '.json' }); }); return json(walk(dir)); }
    if (p === '/api/videos') { const d = path.join(ROOT, 'demos'); return json(fs.existsSync(d) ? fs.readdirSync(d).filter(f => /\.mp4$/i.test(f)).map(f => ({ name: f, url: '/demos/' + f })) : []); }
    if (p === '/api/tracks') { const out = []; for (const d of [path.join(ROOT, 'audio', 'trilhas'), path.join(ROOT, 'media', 'user')]) if (fs.existsSync(d)) fs.readdirSync(d).filter(f => /\.(mp3|wav|flac)$/i.test(f)).forEach(f => out.push({ name: f, url: '/' + path.relative(ROOT, path.join(d, f)).split(path.sep).join('/'), user: d.includes('user') })); return json(out); }
    if (p.startsWith('/api/media/') && req.method === 'PUT') return body().then(b => { const n = path.basename(decodeURIComponent(p.slice(11))).replace(/[^\w.\- ]+/g, '_'); if (!/\.(mp3|wav|flac)$/i.test(n)) return json({ ok: false, reason: 'formato não suportado' }, 415); fs.mkdirSync(path.join(ROOT, 'media', 'user'), { recursive: true }); fs.writeFileSync(path.join(ROOT, 'media', 'user', n), b); json({ ok: true, url: '/media/user/' + n }); });
    // estáticos: app/, audio/trilhas, media/user (nada fora dessas pastas)
    let f = p === '/' ? path.join(APP, 'index.html') : path.join(APP, p); if (p.startsWith('/audio/') || p.startsWith('/media/') || p.startsWith('/demos/') || p.startsWith('/concept/')) f = path.join(ROOT, p);
    f = path.normalize(f); if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end('não encontrado'); }
    const ext = path.extname(f).toLowerCase(), size = fs.statSync(f).size, range = req.headers.range;
    if (range && /bytes=/.test(range)) { const [a, b] = range.replace('bytes=', '').split('-'); const s = +a, e = b ? +b : size - 1; res.writeHead(206, { 'content-type': MIME[ext] || 'application/octet-stream', 'content-range': `bytes ${s}-${e}/${size}`, 'accept-ranges': 'bytes', 'content-length': e - s + 1 }); return fs.createReadStream(f, { start: s, end: e }).pipe(res); }
    res.writeHead(200, { 'content-type': MIME[ext] || 'application/octet-stream', 'content-length': size, 'accept-ranges': 'bytes' }); fs.createReadStream(f).pipe(res);
  }
  const server = http.createServer((q, r) => { try { handle(q, r); } catch (e) { log('erro_servidor', { e: String(e) }); r.writeHead(500); r.end('erro'); } });
  log('inicio', { physical, nota: 'sessão ociosa; nenhuma retomada automática' });
  return { server, guard, sim, cfg, dispatch, log, close: () => { udp.close(); clients.forEach(c => c.end()); server.close(); } };
}
module.exports = { createServer };
if (require.main === module) { const s = createServer(); const port = +(process.env.PORT || s.cfg.port); s.server.listen(port, process.env.HOST || '0.0.0.0', () => console.log(`ZION FREQUENCY ENGINE em http://localhost:${port}  (físico: ${s.sim.physical ? 'ATIVO' : 'desativado/simulação'})`)); }
