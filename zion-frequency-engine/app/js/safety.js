/* ZION FREQUENCY ENGINE · limites de segurança visual (UMD). Independentes: brilho, contraste, velocidade, taxa de variação de luminância e pulso de batida. */
(function (root, factory) { if (typeof module === 'object' && module.exports) module.exports = factory(); else root.ZSafety = factory(); })(typeof self !== 'undefined' ? self : this, function () {
  const clamp = (x, a, b) => Math.min(b, Math.max(a, x));
  const DEFAULTS = { maxBrightness: 0.80, maxContrast: 1.15, maxSpeed: 1.0, maxLumaSlewPerSec: 0.10, maxBeatPulse: 0.06, beatLowpassHz: 1.2, lowStimulation: false };
  /** Limita variação temporal de um valor (slew) — impede saltos bruscos de luminosidade. */
  class Slew { constructor(rate) { this.rate = rate; this.v = null; } step(x, dt) { if (this.v === null) this.v = 0; const d = clamp(x - this.v, -this.rate * dt, this.rate * dt); this.v += d; return this.v; } }
  class VisualLimiter {
    constructor(cfg) { this.cfg = Object.assign({}, DEFAULTS, cfg); this.gainSlew = new Slew(this.cfg.maxLumaSlewPerSec); this.beatLP = 0; this.speedSlew = new Slew(0.25); this.eSlew = new Slew(0.35); }
    setConfig(c) { Object.assign(this.cfg, c); this.gainSlew.rate = this.cfg.maxLumaSlewPerSec * (this.cfg.lowStimulation ? 0.5 : 1); }
    /** Retorna parâmetros seguros para o renderizador a partir de features e controles do operador. */
    apply(f, ctl, dt) {
      const c = this.cfg, low = c.lowStimulation ? 0.55 : 1;
      const energy = this.eSlew.step(clamp(f.energy * (ctl.sensitivity ?? 1), 0, 1), dt);
      // pulso de batida: amplitude limitada e passa-baixa (≤ ~1,2 Hz) → nunca vira flash
      const target = Math.min(f.beat || 0, 1) * c.maxBeatPulse * low; this.beatLP += (target - this.beatLP) * (1 - Math.exp(-dt * 2 * Math.PI * c.beatLowpassHz));
      let gain = (0.55 + 0.45 * energy) * (ctl.brightness ?? 1) * (ctl.intensity ?? 1) * low; gain = Math.min(gain + this.beatLP, c.maxBrightness);
      gain = this.gainSlew.step(gain, dt);
      const speed = this.speedSlew.step(clamp((0.25 + 0.75 * energy) * (ctl.speed ?? 1), 0, c.maxSpeed) * low, dt);
      return { gain, speed, energy, beat: this.beatLP / Math.max(c.maxBeatPulse, 1e-6), contrast: Math.min(ctl.contrast ?? 1, c.maxContrast), turbulence: clamp(energy * 0.6 + (f.transition || 0) * 0.2, 0, 1) * low, sub: f.sub, bass: f.bass, mid: f.mid, high: f.high };
    }
  }
  /** Avalia risco de flash numa série de luminância relativa (0..1): conta pares com variação relativa > 10% e luminância > 0.1 por janela de 1 s (critério inspirado em WCAG/Harding). */
  function flashRisk(luma, fps) {
    let worst = 0, maxDelta = 0; const flags = luma.map((v, i) => i && Math.abs(v - luma[i - 1]) > 0.10 && Math.max(v, luma[i - 1]) > 0.1 ? 1 : 0);
    for (let i = 0; i < luma.length; i++) { maxDelta = Math.max(maxDelta, i ? Math.abs(luma[i] - luma[i - 1]) : 0); let s = 0; for (let k = i; k < Math.min(luma.length, i + fps); k++) s += flags[k]; worst = Math.max(worst, s); }
    return { maxDelta, worstFlashesPerSecond: worst, safe: worst <= 3 && maxDelta < 0.10 };
  }
  return { DEFAULTS, Slew, VisualLimiter, flashRisk, clamp };
});
