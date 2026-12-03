/* ZION FREQUENCY ENGINE · guarda de segurança da automação: tetos de intensidade, whitelist de canais, regras olfativas e desligamento. */
const FORBIDDEN = /(inflat|insufl|ventila|pressur|blower|exhaust|air.?supply|alarm|safety|seguran)/i;
const CHANNELS = ['light', 'wind', 'scent', 'vibration'];
class Guard {
  constructor(cfg, now = () => Date.now() / 1000) { this.cfg = cfg; this.now = now; this.scentLog = []; this.scentOnUntil = 0; this.renewalUntil = 0; this.errors = []; this.state = { light: { r: 0, g: 0, b: 0, w: 0, i: 0 }, wind: 0, vibration: 0, scent: null }; this.optIn = { wind: false, vibration: false, scent: false }; }
  setOptIn(o) { Object.assign(this.optIn, o); }
  /** Valida e limita um comando. Retorna {ok, cmd, reason}. */
  check(channel, value, meta = {}) {
    if (FORBIDDEN.test(channel) || FORBIDDEN.test(JSON.stringify(meta))) return { ok: false, reason: 'canal/termo proibido: sistemas essenciais da Bubble não são controlados por este software' };
    if (!CHANNELS.includes(channel)) return { ok: false, reason: 'canal desconhecido' };
    const cap = this.cfg.caps[channel] ?? 0.5;
    if (channel === 'light') { const v = Object.assign({ r: 0, g: 0, b: 0, w: 0, i: 0 }, value); const i = Math.min(Math.max(+v.i || 0, 0), cap); return { ok: true, cmd: { r: clamp8(v.r), g: clamp8(v.g), b: clamp8(v.b), w: clamp8(v.w), i } }; }
    if (!this.optIn[channel] && (value && (value.level > 0 || value.on))) return { ok: false, reason: `${channel} não habilitado pelo operador (opt-in)` };
    if (channel === 'scent') return this._scent(value, meta);
    const lvl = Math.min(Math.max(+(value?.level ?? value) || 0, 0), cap); return { ok: true, cmd: { level: lvl } };
  }
  _scent(v, meta) {
    const t = this.now(), sc = this.cfg.scent;
    if (!v || !v.on) return { ok: true, cmd: { on: false } };
    if (meta.source === 'beat' || meta.source === 'music') return { ok: false, reason: 'aromas não são acionados por batida/música: use sequência olfativa independente' };
    if (!sc.fragrances.includes(v.fragrance)) return { ok: false, reason: 'fragrância desconhecida' };
    if (t < this.renewalUntil) return { ok: false, reason: 'pausa para renovação do ar em andamento' };
    const last = this.scentLog[this.scentLog.length - 1]; if (last !== undefined && t - last < sc.minIntervalSec) return { ok: false, reason: `intervalo mínimo de ${sc.minIntervalSec}s entre aromas` };
    this.scentLog = this.scentLog.filter(x => t - x < 3600); if (this.scentLog.length >= sc.maxPerHour) return { ok: false, reason: `limite de ${sc.maxPerHour} acionamentos por hora` };
    const dur = Math.min(v.durationSec || sc.maxOnSec, sc.maxOnSec); this.scentLog.push(t); this.scentOnUntil = t + dur; this.renewalUntil = t + dur + sc.renewalPauseSec;
    return { ok: true, cmd: { on: true, fragrance: v.fragrance, durationSec: dur, level: Math.min(v.level ?? 0.3, this.cfg.caps.scent) } };
  }
  fail(err) { this.errors.push({ t: this.now(), err: String(err) }); return this.killCmds(); }
  /** Desligamento de estímulos NÃO essenciais (luz vai para ambiente suave). Nunca toca ventilação/insuflação. */
  killCmds() { return [['wind', { level: 0 }], ['scent', { on: false }], ['vibration', { level: 0 }], ['light', { r: 255, g: 190, b: 120, w: 120, i: 0.25 }]]; }
}
const clamp8 = (x) => Math.min(255, Math.max(0, Math.round(+x || 0)));
module.exports = { Guard, FORBIDDEN, CHANNELS };
