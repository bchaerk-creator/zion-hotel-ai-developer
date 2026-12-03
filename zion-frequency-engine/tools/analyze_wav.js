/* Extrai features musicais (mesmo FeatureExtractor do painel) de um arquivo de áudio qualquer (via ffmpeg) → JSON por quadro. Uso: node analyze_wav.js in.wav out.json [fps] [t0] [dur] */
const { spawnSync } = require('child_process'), fs = require('fs'), F = require('../app/js/features.js');
const [inp, out, fps = 24, t0 = 0, dur = 0] = process.argv.slice(2), SR = 22050;
const args = ['-v', 'error', ...(+t0 ? ['-ss', String(t0)] : []), ...(+dur ? ['-t', String(dur)] : []), '-i', inp, '-ac', '1', '-ar', String(SR), '-f', 'f32le', '-'];
const r = spawnSync('ffmpeg', args, { maxBuffer: 1 << 30 }); const buf = r.stdout; const pcm = new Float32Array(buf.buffer, buf.byteOffset, Math.floor(buf.length / 4));
const feats = F.analyzePCM(pcm, SR, +fps); fs.writeFileSync(out, JSON.stringify({ fps: +fps, sr: SR, n: feats.length, feats: feats.map(f => Object.fromEntries(Object.entries(f).map(([k, v]) => [k, +(+v).toFixed(4)]))) }));
console.log(`${feats.length} quadros de features → ${out}`);
