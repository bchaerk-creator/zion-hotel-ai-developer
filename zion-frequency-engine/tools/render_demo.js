/* Render offline determinístico: renderiza o motor (WebGL2 por software) quadro a quadro, com features da música, e gera MP4 com áudio.
   Uso: node render_demo.js --u ocean_particles --audio a.wav --t0 10 --dur 40 --mode dome|standard --size 720 --fps 20 --count 120000 --out out.mp4 [--workers 2] [--ctl '{"hue":0}'] */
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), { spawn, spawnSync } = require('child_process'), os = require('os');
const A = Object.fromEntries(process.argv.slice(2).reduce((a, x, i, r) => x.startsWith('--') ? [...a, [x.slice(2), r[i + 1]]] : a, []));
const [W, H] = A.mode === 'dome' ? [+A.size, +A.size] : [+A.size * 16 / 9 | 0, +A.size]; const fps = +(A.fps || 20), t0 = +(A.t0 || 0), dur = +A.dur, N = Math.round(dur * fps), workers = +(A.workers || 2);
const ctl = A.ctl ? JSON.parse(A.ctl) : { intensity: 1, brightness: 1.0, speed: 0.9, sat: 1, contrast: 1, particles: 1, bg: 0.5 };
const root = path.join(__dirname, '..', 'app'); const feats = JSON.parse(fs.readFileSync(A.features || '/dev/null', 'utf8')).feats;
function serve() { return new Promise(r => { const s = http.createServer((q, res) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end(); } res.writeHead(200, { 'content-type': f.endsWith('.js') ? 'text/javascript' : f.endsWith('.html') ? 'text/html' : 'application/octet-stream' }); res.end(fs.readFileSync(f)); }).listen(0, () => r(s)); }); }
async function worker(i0, i1, outFile) {
  const s = await serve(), b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }); const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.goto(`http://localhost:${s.address().port}/display.html?offline=1&mode=${A.mode}&w=${W}&h=${H}&count=${A.count || 120000}&u=${A.u}`); await p.waitForFunction(() => window.zionOffline);
  if (A.bubble) await p.evaluate((c) => engine.setBubble(c), JSON.parse(A.bubble)); await p.evaluate((c) => rt.setControl(c), ctl);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', outFile], { stdio: ['pipe', 'inherit', 'inherit'] });
  // pré-aquece o estado (fase/transições) como se a sessão já estivesse em andamento
  const FF = JSON.parse(fs.readFileSync(A.features, 'utf8')).fps, at = (t) => feats[Math.min(feats.length - 1, Math.max(0, Math.floor(t * FF)))];
  const warm = []; for (let k = -15 * fps; k < 0; k++) warm.push(at(t0 + (i0 + k) / fps)); await p.evaluate(([w, dt]) => zionWarm(w, dt), [warm, 1 / fps]);   // aquece o limitador como se a sessão já estivesse em curso
  for (let i = i0; i < i1; i++) { const t = t0 + i / fps; await p.evaluate(([t, dt, f]) => zionOffline(t, dt, f), [t, 1 / fps, at(t)]); const buf = await p.locator('#c').screenshot({ type: 'jpeg', quality: 93 }); ff.stdin.write(buf); if ((i - i0) % 100 === 0) console.error(`  w${i0} quadro ${i - i0}/${i1 - i0}`); }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); s.close();
}
(async () => {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'zrd-')); const per = Math.ceil(N / workers), segs = [];
  // cada worker começa um pouco antes (aquecimento) — não: o motor é determinístico por tempo; fase/yaw acumulam, então todos os workers simulam desde i=0 sem desenhar? Simplificação: avançam estado rápido
  await Promise.all(Array.from({ length: workers }, (_, k) => { const a = k * per, b = Math.min(N, (k + 1) * per); if (a >= b) return; const f = path.join(tmp, `seg${k}.mp4`); segs.push(f); return worker(a, b, f); }));
  const list = path.join(tmp, 'l.txt'); fs.writeFileSync(list, segs.map(f => `file '${f}'`).join('\n'));
  const ar = ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', list]; if (A.audio) ar.push('-ss', String(t0), '-t', String(dur), '-i', A.audio, '-c:a', 'aac', '-b:a', '192k', '-af', `afade=t=in:st=0:d=1.5,afade=t=out:st=${dur - 3}:d=3`); ar.push('-c:v', 'copy', '-shortest', A.out);
  spawnSync('ffmpeg', ar, { stdio: 'inherit' }); console.log('OK', A.out);
})();
