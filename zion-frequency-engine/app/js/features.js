/* ZION FREQUENCY ENGINE · análise musical (FFT → parâmetros). UMD: roda no navegador (Web Audio) e no Node (render offline/testes). */
(function (root, factory) { if (typeof module === 'object' && module.exports) module.exports = factory(); else root.ZFeatures = factory(); })(typeof self !== 'undefined' ? self : this, function () {
  const BANDS = { sub: [20, 60], bass: [60, 250], mid: [250, 2000], high: [2000, 10000] };
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));

  /** FFT radix-2 in-place (re, im Float64Array/Float32Array, n potência de 2). */
  function fft(re, im) {
    const n = re.length;
    for (let i = 1, j = 0; i < n; i++) { let bit = n >> 1; for (; j & bit; bit >>= 1) j ^= bit; j ^= bit; if (i < j) { let t = re[i]; re[i] = re[j]; re[j] = t; t = im[i]; im[i] = im[j]; im[j] = t; } }
    for (let len = 2; len <= n; len <<= 1) {
      const ang = -2 * Math.PI / len, wr = Math.cos(ang), wi = Math.sin(ang);
      for (let i = 0; i < n; i += len) { let cr = 1, ci = 0;
        for (let k = 0; k < len / 2; k++) { const a = i + k, b = a + len / 2; const xr = re[b] * cr - im[b] * ci, xi = re[b] * ci + im[b] * cr;
          re[b] = re[a] - xr; im[b] = im[a] - xi; re[a] += xr; im[a] += xi; const t = cr * wr - ci * wi; ci = cr * wi + ci * wr; cr = t; } } }
  }
  /** Espectro de magnitude (n/2) de um bloco de PCM mono com janela de Hann. */
  function magnitude(block) {
    const n = block.length, re = new Float64Array(n), im = new Float64Array(n);
    for (let i = 0; i < n; i++) re[i] = block[i] * (0.5 - 0.5 * Math.cos(2 * Math.PI * i / (n - 1)));
    fft(re, im); const m = new Float32Array(n / 2);
    for (let i = 0; i < n / 2; i++) m[i] = Math.hypot(re[i], im[i]) / (n / 4);
    return m;
  }

  /** Suavizador com ataque/relaxamento (s) independente de fps. */
  class Smoother { constructor(att = 0.15, rel = 1.2) { this.a = att; this.r = rel; this.v = 0; }
    step(x, dt) { const tau = x > this.v ? this.a : this.r; this.v += (x - this.v) * (1 - Math.exp(-dt / Math.max(tau, 1e-3))); return this.v; } }

  /** Normalização adaptativa (AGC lento) para que música suave e música intensa ocupem a faixa 0..1. */
  class AutoGain { constructor(decay = 40, floor = 1e-4) { this.peak = floor; this.floor = floor; this.decay = decay; }
    step(x, dt) { this.peak = Math.max(x, this.peak * Math.exp(-dt / this.decay), this.floor); return clamp(x / this.peak); } }

  class FeatureExtractor {
    constructor(sampleRate = 44100, fftSize = 2048) {
      this.sr = sampleRate; this.n = fftSize; this.binHz = sampleRate / fftSize;
      this.sm = { sub: new Smoother(0.12, 1.4), bass: new Smoother(0.10, 1.1), mid: new Smoother(0.18, 1.0), high: new Smoother(0.20, 0.9), energy: new Smoother(0.3, 1.5), loud: new Smoother(0.6, 3.0) };
      this.ag = { sub: new AutoGain(), bass: new AutoGain(), mid: new AutoGain(), high: new AutoGain(), energy: new AutoGain() };
      this.prevBass = null; this.fluxAvg = 0; this.lastBeat = -9; this.t = 0; this.onsets = []; this.beat = 0; this.bpm = 0; this.bpmConf = 0;
      this.silenceT = 0; this.silent = false; this.eFast = new Smoother(0.5, 0.5); this.eSlow = new Smoother(6, 6); this.transition = 0;
      this.chroma = new Float32Array(12); this.hue = 0; this.out = {};
    }
    _band(mag, [lo, hi]) { const a = Math.max(1, Math.floor(lo / this.binHz)), b = Math.min(mag.length - 1, Math.ceil(hi / this.binHz)); let s = 0; for (let i = a; i <= b; i++) s += mag[i] * mag[i]; return Math.sqrt(s / (b - a + 1)); }
    /** mag: espectro linear (n/2); rms: volume RMS do bloco; dt: s desde a última chamada. */
    update(mag, rms, dt) {
      this.t += dt; const raw = {}; for (const k in BANDS) raw[k] = this._band(mag, BANDS[k]);
      const f = {}; for (const k in BANDS) f[k] = this.sm[k].step(this.ag[k].step(raw[k], dt), dt);
      const eRaw = 0.35 * raw.sub + 0.3 * raw.bass + 0.25 * raw.mid + 0.1 * raw.high;
      f.energy = this.sm.energy.step(this.ag.energy.step(eRaw, dt), dt);
      f.loudness = this.sm.loud.step(clamp(rms * 4), dt);
      // batida: fluxo espectral positivo nos graves com limiar adaptativo; intervalo mínimo 0,3 s
      let flux = 0; const a = 1, b = Math.ceil(250 / this.binHz); if (this.prevBass) for (let i = a; i < b; i++) flux += Math.max(0, mag[i] - this.prevBass[i]);
      this.prevBass = Float32Array.from(mag.subarray(0, b + 1));
      this.fluxAvg += (flux - this.fluxAvg) * (1 - Math.exp(-dt / 1.0)); let beatNow = false;
      if (flux > this.fluxAvg * 1.8 + 1e-4 && this.t - this.lastBeat > 0.3 && !this.silent) { beatNow = true; this.lastBeat = this.t; this.onsets.push(this.t); }
      this.beat += ((beatNow ? 1 : 0) - this.beat) * (beatNow ? 1 : 1 - Math.exp(-dt / 0.35)); if (beatNow) this.beat = 1; else this.beat *= Math.exp(-dt / 0.35);
      // BPM por autocorrelação dos intervalos entre onsets recentes (50–140 BPM; ritmo "ambiental" costuma ser lento)
      this.onsets = this.onsets.filter(x => this.t - x < 16);
      if (this.onsets.length >= 5) { const iv = []; for (let i = 1; i < this.onsets.length; i++) iv.push(this.onsets[i] - this.onsets[i - 1]);
        const bins = {}; iv.forEach(d => { let bpm = 60 / d; while (bpm > 140) bpm /= 2; while (bpm < 50) bpm *= 2; const k = Math.round(bpm / 2) * 2; bins[k] = (bins[k] || 0) + 1; });
        let best = 0, bc = 0; for (const k in bins) if (bins[k] > bc) { bc = bins[k]; best = +k; } this.bpm = best; this.bpmConf = bc / iv.length; } else { this.bpm = 0; this.bpmConf = 0; }
      // silêncio
      if (rms < 0.002) this.silenceT += dt; else this.silenceT = 0; this.silent = this.silenceT > 1.5;
      // transições/mudanças de intensidade: diferença entre energia rápida e lenta
      const ef = this.eFast.step(f.energy, dt), es = this.eSlow.step(f.energy, dt); this.transition = clamp((ef - es) * 3, -1, 1);
      // croma (evolução harmônica): 12 classes de altura entre 55 e 2000 Hz; matiz acompanha a classe dominante, lentamente
      const ch = new Float32Array(12); for (let i = Math.ceil(55 / this.binHz); i < Math.min(mag.length, Math.floor(2000 / this.binHz)); i++) { const fr = i * this.binHz; const pc = ((Math.round(12 * Math.log2(fr / 440) + 69) % 12) + 12) % 12; ch[pc] += mag[i] * mag[i]; }
      const tot = ch.reduce((s, x) => s + x, 0) + 1e-9; for (let i = 0; i < 12; i++) this.chroma[i] += (ch[i] / tot - this.chroma[i]) * (1 - Math.exp(-dt / 3));
      let dom = 0; for (let i = 1; i < 12; i++) if (this.chroma[i] > this.chroma[dom]) dom = i;
      const target = dom / 12; let d = target - this.hue; d -= Math.round(d); this.hue = (this.hue + d * (1 - Math.exp(-dt / 8)) + 1) % 1;
      this.out = { sub: f.sub, bass: f.bass, mid: f.mid, high: f.high, energy: f.energy, loudness: f.loudness, beat: this.beat, bpm: this.bpm, bpmConf: this.bpmConf, silent: this.silent ? 1 : 0, transition: this.transition, hue: this.hue, t: this.t };
      return this.out;
    }
  }
  /** Extrai features de um PCM mono inteiro a `fps` quadros/s (usado no render offline e nos testes). */
  function analyzePCM(pcm, sr, fps = 30, fftSize = 2048) {
    const fe = new FeatureExtractor(sr, fftSize), hop = sr / fps, out = [];
    for (let i = 0; (i + 1) * hop + fftSize < pcm.length; i++) { const s = Math.floor(i * hop), blk = pcm.subarray(s, s + fftSize);
      let r = 0; for (let k = 0; k < fftSize; k++) r += blk[k] * blk[k]; r = Math.sqrt(r / fftSize); out.push(Object.assign({}, fe.update(magnitude(blk), r, 1 / fps))); }
    return out;
  }
  return { BANDS, fft, magnitude, Smoother, AutoGain, FeatureExtractor, analyzePCM, clamp };
});
