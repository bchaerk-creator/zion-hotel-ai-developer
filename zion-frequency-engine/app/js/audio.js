/* ZION FREQUENCY ENGINE · motor de áudio (Web Audio API): reprodução + análise em tempo real. Aceita MP3/WAV/FLAC do operador (que deve ter os direitos de uso comercial). */
class ZAudio {
  constructor() { this.ctx = null; this.el = new Audio(); this.el.crossOrigin = 'anonymous'; this.el.preload = 'auto'; this.fe = null; this.vol = 0.8; this.fade = 1; this.loaded = false; }
  _init() { if (this.ctx) return; const C = window.AudioContext || window.webkitAudioContext; this.ctx = new C(); this.src = this.ctx.createMediaElementSource(this.el); this.an = this.ctx.createAnalyser(); this.an.fftSize = 2048; this.an.smoothingTimeConstant = 0.0; this.gain = this.ctx.createGain();
    this.src.connect(this.an); this.an.connect(this.gain); this.gain.connect(this.ctx.destination); this.freq = new Float32Array(this.an.frequencyBinCount); this.td = new Float32Array(this.an.fftSize); this.fe = new ZFeatures.FeatureExtractor(this.ctx.sampleRate, this.an.fftSize); this._last = performance.now(); }
  async load(url) { this._init(); await this.ctx.resume(); this.el.src = url; await new Promise((res, rej) => { this.el.oncanplay = res; this.el.onerror = () => rej(new Error('falha ao carregar áudio')); this.el.load(); }); this.loaded = true; this.fe = new ZFeatures.FeatureExtractor(this.ctx.sampleRate, this.an.fftSize); return this.el.duration; }
  async loadFile(file) { return this.load(URL.createObjectURL(file)); }
  async play() { this._init(); await this.ctx.resume(); await this.el.play(); } pause() { this.el.pause(); } stop() { this.el.pause(); try { this.el.currentTime = 0; } catch (e) {} }
  setVolume(v) { this.vol = v; this._apply(); } setFade(f) { this.fade = f; this._apply(); } _apply() { if (this.gain) this.gain.gain.value = this.vol * this.fade; }
  get playing() { return !!this.ctx && !this.el.paused && !this.el.ended; }
  /** Lê o analisador e devolve features suavizadas (mesmo extrator usado no Node). */
  features() { if (!this.fe || !this.loaded) return null; const now = performance.now(), dt = Math.min(0.1, (now - this._last) / 1000); this._last = now; this.an.getFloatFrequencyData(this.freq); this.an.getFloatTimeDomainData(this.td);
    const mag = new Float32Array(this.freq.length); for (let i = 0; i < mag.length; i++) mag[i] = Math.pow(10, this.freq[i] / 20); let r = 0; for (let i = 0; i < this.td.length; i++) r += this.td[i] * this.td[i]; r = Math.sqrt(r / this.td.length);
    if (!this.playing) { r = 0; mag.fill(0); } return this.fe.update(mag, r, dt || 1 / 60); }
  spectrum(n = 8) { if (!this.an || !this.playing) return new Array(n).fill(0); this.an.getFloatFrequencyData(this.freq); const out = [], bins = this.freq.length; for (let i = 0; i < n; i++) { const a = Math.floor(Math.pow(bins, i / n)), b = Math.floor(Math.pow(bins, (i + 1) / n)); let m = -140; for (let k = a; k <= Math.max(a, b); k++) m = Math.max(m, this.freq[k]); out.push(Math.min(1, Math.max(0, (m + 100) / 70))); } return out; }
}
