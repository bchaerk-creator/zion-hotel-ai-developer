/* ZION FREQUENCY ENGINE · runtime: junta analisador + limitador de segurança + renderizador + modos (live/preset/infinite/custom) + timeline. */
class ZRuntime {
  constructor(engine, opts = {}) {
    this.engine = engine; this.limiter = new ZSafety.VisualLimiter(opts.safety); this.mode = 'live'; this.t = 0; this.paused = false; this.stopped = false;
    this.ctl = { intensity: 1, brightness: 1, speed: 1, sensitivity: 1, contrast: 1, hue: 0, sat: 1, particles: 1, lowStim: false, bg: 0.55 };
    this.timeline = []; this.tlIdx = 0; this.onStimulus = opts.onStimulus || (() => {}); this.onEvent = opts.onEvent || (() => {}); this.rng = ZRuntime.mulberry(opts.seed || 2026); this.auto = { next: 0, interval: 360, order: ZUniverses.list.map(u => u.key), cur: 0, drift: 0 };
    this.fe = null; this.lastFeat = { sub: 0, bass: 0, mid: 0, high: 0, energy: 0.2, loudness: 0.2, beat: 0, transition: 0, silent: 0, hue: 0 };
  }
  static mulberry(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  setControl(c) { Object.assign(this.ctl, c); this.limiter.setConfig({ lowStimulation: !!this.ctl.lowStim }); this.engine.hue = this.ctl.hue; this.engine.sat = this.ctl.sat; this.engine.userCount = this.ctl.particles; this.engine.bgAmt = this.ctl.bg; }
  setUniverse(key, transitionSec = 0) { if (transitionSec > 0) this.engine.transition(key, transitionSec); else this.engine.setUniverse(key); this.onEvent({ type: 'universe', key, t: this.t }); }
  loadPreset(p) { this.preset = p; this.mode = 'preset'; this.t = 0; this.tlIdx = 0; this.timeline = (p.timeline || []).slice().sort((a, b) => a.t - b.t); if (p.universe) this.setUniverse(p.universe); if (p.controls) this.setControl(p.controls); if (p.colors) this.engine.colorOverride = p.colors.map(ZUniverses.hex2rgb); else this.engine.colorOverride = null; }
  startInfinite(opts = {}) { this.mode = 'infinite'; this.t = 0; this.auto.interval = (opts.intervalMin || 6) * 60; this.auto.next = this.auto.interval; if (opts.order) this.auto.order = opts.order; }
  _runTimeline() { while (this.tlIdx < this.timeline.length && this.timeline[this.tlIdx].t <= this.t) { const e = this.timeline[this.tlIdx++]; if (e.action === 'universe') this.setUniverse(e.key, e.fade || 12); else if (e.action === 'control') this.setControl(e.values); else this.onStimulus(e); } }
  _autopilot(dt) { if (this.mode !== 'infinite') return; const a = this.auto; // evolução procedural contínua: matiz, velocidade e densidade variam lentamente; troca de universo com crossfade
    a.drift += dt; this.engine.hue = (this.ctl.hue + 0.06 * Math.sin(a.drift / 97) + 0.04 * Math.sin(a.drift / 41 + 1.3) + 1) % 1; this.engine.userCount = this.ctl.particles * (0.85 + 0.15 * Math.sin(a.drift / 131));
    if (this.t >= a.next) { a.cur = (a.cur + 1) % a.order.length; this.setUniverse(a.order[a.cur], 20); a.next = this.t + a.interval * (0.7 + 0.6 * this.rng()); } }
  /** Um passo: features do analisador (ou sintéticas) → limitador → renderização. dt em s. */
  step(feat, dt) { if (this.stopped) return null; if (this.paused) dt = 0; this.t += dt; this.lastFeat = feat || this.lastFeat; this._runTimeline(); this._autopilot(dt);
    const f = Object.assign({}, this.lastFeat); if (this.mode === 'infinite' && !feat) { const t = this.t; f.energy = 0.35 + 0.2 * Math.sin(t / 23) + 0.1 * Math.sin(t / 7.1); f.bass = f.sub = 0.3 + 0.2 * Math.sin(t / 11); f.mid = 0.3 + 0.2 * Math.sin(t / 17 + 1); f.high = 0.25; f.beat = 0; }
    const prm = this.limiter.apply(f, this.ctl, dt || 1e-3); if (f.hue !== undefined && this.ctl.followMusicColor) prm.hueFollow = f.hue * 0.15; this.engine.frame(prm, dt); return prm; }
}
if (typeof module === 'object' && module.exports) module.exports = ZRuntime;
