/* ZION FREQUENCY ENGINE · renderizador WebGL2: partículas 3D procedurais + fundo + calibração + 4 modos de saída + qualidade adaptativa. */
class ZEngine {
  constructor(canvas, opts = {}) {
    this.canvas = canvas; const gl = this.gl = canvas.getContext('webgl2', { antialias: false, alpha: false, preserveDrawingBuffer: !!opts.preserve, powerPreference: 'high-performance' });
    if (!gl) throw new Error('WebGL2 indisponível');
    this.prog = this._link(ZShaders.VERT, ZShaders.FRAG); this.bg = this._link(ZShaders.QUAD_V, ZShaders.BG_F); this.mp = this._link(ZShaders.QUAD_V, ZShaders.MP_F);
    this.vao = gl.createVertexArray(); this.U = {}; this.pointMax = Math.min(64, gl.getParameter(gl.ALIASED_POINT_SIZE_RANGE)[1]);
    this.maxCount = opts.maxCount || 400000; this.quality = 1; this.uni = 0; this.uniB = -1; this.mix = 1; this.phase = 0; this.time = 0; this.yaw = 0; this.pitch = 0;
    this.mode = opts.mode || 'standard'; this.cal = 0; this.bubble = JSON.parse(JSON.stringify(ZProjection.DEFAULT_BUBBLE)); this.userCount = 1; this.hue = 0; this.sat = 1; this.bgAmt = 0.55;
    this.colorOverride = null; this.fov = 100 * Math.PI / 180; this.breathPeriod = 10; this.perf = { ema: 16, over: 0, under: 0, lastAdj: 0 }; this.adaptive = opts.adaptive !== false; this.targetFps = opts.targetFps || 30; this.fbo = null;
    gl.disable(gl.DEPTH_TEST); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE);
  }
  _link(vs, fs) { const gl = this.gl, mk = (t, s) => { const sh = gl.createShader(t); gl.shaderSource(sh, s); gl.compileShader(sh); if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(sh)); return sh; };
    const p = gl.createProgram(); gl.attachShader(p, mk(gl.VERTEX_SHADER, vs)); gl.attachShader(p, mk(gl.FRAGMENT_SHADER, fs)); gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p)); p.u = {}; return p; }
  _u(p, n) { if (!(n in p.u)) p.u[n] = this.gl.getUniformLocation(p, n); return p.u[n]; }
  u1(p, n, v) { const l = this._u(p, n); if (l !== null) this.gl.uniform1f(l, v); } u1i(p, n, v) { const l = this._u(p, n); if (l !== null) this.gl.uniform1i(l, v); }
  u2(p, n, a, b) { const l = this._u(p, n); if (l !== null) this.gl.uniform2f(l, a, b); } u3(p, n, a) { const l = this._u(p, n); if (l !== null) this.gl.uniform3f(l, a[0], a[1], a[2]); } u4(p, n, a, b, c, d) { const l = this._u(p, n); if (l !== null) this.gl.uniform4f(l, a, b, c, d); }
  setMode(m) { this.mode = m; } setBubble(cfg) { this.bubble = Object.assign(this.bubble, cfg); if (cfg.output) this.bubble.output = Object.assign({}, ZProjection.DEFAULT_BUBBLE.output, cfg.output); }
  setUniverse(key) { const u = typeof key === 'number' ? ZUniverses.list[key] : ZUniverses.byKey[key]; this.uni = u.index; this.uniB = -1; this.mix = 1; this.breathPeriod = u.breathPeriod || 10; }
  transition(key, seconds) { const u = ZUniverses.byKey[key]; if (u.index === this.uni) return; this.uniB = u.index; this.mix = 0; this.transDur = Math.max(2, seconds); }
  _modeId() { return this.mode === 'dome' || this.mode === 'multi' ? 2 : this.mode === 'wide' ? 1 : 0; }
  count() { return Math.max(2000, Math.floor(this.maxCount * this.quality * this.userCount)); }
  /** Chamar a cada quadro com o tempo real (ms) para ajustar a quantidade de partículas à capacidade do computador. */
  tickPerf(ms) { const p = this.perf; p.ema += (ms - p.ema) * 0.1; const budget = 1000 / this.targetFps; if (!this.adaptive) return; const now = performance.now ? performance.now() : Date.now();
    if (p.ema > budget * 1.15) { p.over++; p.under = 0; } else if (p.ema < budget * 0.70) { p.under++; p.over = 0; } else { p.over = p.under = 0; }
    if (p.over > 20 && now - p.lastAdj > 400) { this.quality = Math.max(0.03, this.quality * 0.85); p.over = 0; p.lastAdj = now; }
    else if (p.under > 90 && now - p.lastAdj > 1500 && this.quality < 1) { this.quality = Math.min(1, this.quality * 1.08); p.under = 0; p.lastAdj = now; } }
  _setCommon(p, prm, uniIdx, w, dims) {
    const u = ZUniverses.list[uniIdx], o = this.bubble.output; const pal = this.colorOverride || u.palRGB;
    this.u1(p, 'uTime', this.time); this.u1(p, 'uPhase', this.phase); this.u1(p, 'uGain', prm.gain); this.u1(p, 'uBass', prm.bass); this.u1(p, 'uSub', prm.sub); this.u1(p, 'uMid', prm.mid); this.u1(p, 'uHigh', prm.high); this.u1(p, 'uTurb', prm.turbulence); this.u1(p, 'uBeat', prm.beat);
    const bp = this.breathPeriod, bt = 0.5 - 0.5 * Math.cos(2 * Math.PI * this.time / bp); this.u1(p, 'uBreath', bt);
    this.u1i(p, 'uMode', this._modeId()); this.u1i(p, 'uUni', uniIdx); this.u1i(p, 'uCount', this.count()); this.u3(p, 'uC0', pal[0]); this.u3(p, 'uC1', pal[1]); this.u3(p, 'uC2', pal[2]);
    this.u3(p, 'uCam', [0, 0, 0]); this.u2(p, 'uLook', this.yaw, this.pitch); this.u4(p, 'uP', u.p[0] * (prm.size || 1), u.p[1], u.p[2], u.p[3]); this.u1(p, 'uWeight', w);
    const cov = (o.coverageDeg || 180) * Math.PI / 360; this.u4(p, 'uDome', cov, (o.rotationDeg || 0) * Math.PI / 180, o.k1 || 0, o.radiusScale ?? 1); this.u2(p, 'uDomeC', o.centerOffset[0], o.centerOffset[1]); this.u1(p, 'uK2', o.k2 || 0); this.u1(p, 'uMirror', o.mirror ? 1 : 0); this.u1(p, 'uMaskSoft', o.maskSoftness ?? 0.01);
    this.u1(p, 'uHue', (this.hue + (prm.hueFollow || 0)) * 2 * Math.PI); this.u1(p, 'uSat', this.sat); this.u2(p, 'uWide', (this.bubble.wide?.hfovDeg || 160) * Math.PI / 360, (this.bubble.wide?.vfovDeg || 60) * Math.PI / 360);
    this.u1(p, 'uFov', this.fov); this.u1(p, 'uAspect', dims.w / dims.h); this.u1(p, 'uPointMax', this.pointMax);
    const pxRad = this._modeId() === 2 ? dims.h * 0.5 * (o.radiusScale ?? 1) / cov : dims.h / this.fov; this.u1(p, 'uPxScale', pxRad * 0.5 * (this.pxBoost || 1));
    this.u1(p, 'uContrast', prm.contrast * (o.contrast || 1)); this.u1(p, 'uGamma', o.gamma || 1);
  }
  _scene(prm, dims, org) {
    const gl = this.gl; gl.viewport(org[0], org[1], dims.w, dims.h); gl.enable(gl.SCISSOR_TEST); gl.scissor(org[0], org[1], dims.w, dims.h); gl.clearColor(0, 0, 0, 1); gl.clear(gl.COLOR_BUFFER_BIT);
    const o = this.bubble.output, u = ZUniverses.list[this.uni];
    // fundo/calibração
    gl.useProgram(this.bg); this._setCommon(this.bg, prm, this.uni, 1, dims); this.u2(this.bg, 'uRes', dims.w, dims.h); this.u2(this.bg, 'uOrg', org[0], org[1]); this.u3(this.bg, 'uBG0', u.palRGB[0].map(x => x * 0.10)); this.u3(this.bg, 'uBG1', u.palRGB[1].map(x => x * 0.16));
    this.u1(this.bg, 'uBgAmt', this.cal ? 0 : this.bgAmt * prm.gain); this.u1(this.bg, 'uCal', this.cal); this.u1(this.bg, 'uEnergy', prm.energy); gl.bindVertexArray(this.vao); gl.drawArrays(gl.TRIANGLES, 0, 3);
    if (!this.cal) { gl.useProgram(this.prog); const n = this.count();
      if (this.uniB >= 0) { const a = this.mix, e = a * a * (3 - 2 * a);
        this._setCommon(this.prog, prm, this.uni, 1 - e, dims); this.u1i(this.prog, 'uCount', Math.max(2, Math.floor(n * (1 - e)))); gl.drawArrays(gl.POINTS, 0, Math.max(2, Math.floor(n * (1 - e))));
        this._setCommon(this.prog, prm, this.uniB, e, dims); this.u1i(this.prog, 'uCount', Math.max(2, Math.floor(n * e))); gl.drawArrays(gl.POINTS, 0, Math.max(2, Math.floor(n * e))); }
      else { this._setCommon(this.prog, prm, this.uni, 1, dims); gl.drawArrays(gl.POINTS, 0, n); } }
    gl.disable(gl.SCISSOR_TEST);
  }
  _ensureFbo(S) { const gl = this.gl; if (this.fbo && this.fbo.S === S) return; this.fbo = { S, tex: gl.createTexture(), fb: gl.createFramebuffer() }; gl.bindTexture(gl.TEXTURE_2D, this.fbo.tex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, S, S, 0, gl.RGBA, gl.UNSIGNED_BYTE, null);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    gl.bindFramebuffer(gl.FRAMEBUFFER, this.fbo.fb); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, this.fbo.tex, 0); gl.bindFramebuffer(gl.FRAMEBUFFER, null); }
  /** prm: saída do VisualLimiter.apply(); dt em segundos. */
  frame(prm, dt) {
    const gl = this.gl, W = this.canvas.width, H = this.canvas.height; this.time += dt; this.phase += dt * (0.25 + prm.speed * 1.5); this.yaw += dt * 0.012 * (0.5 + prm.speed); this.pitch = (this._modeId() === 2 ? 0 : (ZUniverses.list[this.uni].look || 0)) + 0.08 * Math.sin(this.time * 0.021);
    if (this.mix < 1) { this.mix = Math.min(1, this.mix + dt / this.transDur); if (this.mix >= 1) { this.uni = this.uniB; this.uniB = -1; this.breathPeriod = ZUniverses.list[this.uni].breathPeriod || 10; } }
    const mode = this.mode; gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.disable(gl.SCISSOR_TEST); gl.viewport(0, 0, W, H); gl.clearColor(0, 0, 0, 1); gl.clear(gl.COLOR_BUFFER_BIT);
    if (mode === 'multi' && this.bubble.multi.projectors.length) { const S = this.bubble.multi.domeResolution || 1024; this._ensureFbo(S); gl.bindFramebuffer(gl.FRAMEBUFFER, this.fbo.fb); this._scene(prm, { w: S, h: S }, [0, 0]); gl.bindFramebuffer(gl.FRAMEBUFFER, null);
      gl.viewport(0, 0, W, H); gl.clearColor(0, 0, 0, 1); gl.clear(gl.COLOR_BUFFER_BIT); gl.useProgram(this.mp); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, this.fbo.tex); this.u1i(this.mp, 'uTex', 0); gl.disable(gl.BLEND);
      for (const pj of this.bubble.multi.projectors) { const v = pj.viewport; const x = Math.round(v.x * W), y = Math.round(v.y * H), w = Math.round(v.w * W), h = Math.round(v.h * H); gl.viewport(x, y, w, h); gl.enable(gl.SCISSOR_TEST); gl.scissor(x, y, w, h);
        this.u2(this.mp, 'uRes', w, h); this.u2(this.mp, 'uOrg', x, y); this.u4(this.mp, 'uMap', pj.src.cx, pj.src.cy, pj.src.sx, pj.src.sy); this.u1(this.mp, 'uRot', (pj.src.rotDeg || 0) * Math.PI / 180); this.u1(this.mp, 'uK1', pj.k1 || 0);
        this.u4(this.mp, 'uEdge', pj.edge.left || 0, pj.edge.right || 0, pj.edge.bottom || 0, pj.edge.top || 0); this.u1(this.mp, 'uEdgeGamma', pj.edgeGamma || 1.8); this.u1(this.mp, 'uBlack', pj.blackLevel || 0); this.u1(this.mp, 'uSrcBright', pj.brightness ?? 1); gl.drawArrays(gl.TRIANGLES, 0, 3); gl.disable(gl.SCISSOR_TEST); }
      gl.enable(gl.BLEND); return; }
    if (mode === 'dome') { const S = Math.min(W, H); this._scene(prm, { w: S, h: S }, [Math.floor((W - S) / 2), Math.floor((H - S) / 2)]); }
    else this._scene(prm, { w: W, h: H }, [0, 0]);
  }
}
if (typeof module === 'object' && module.exports) module.exports = ZEngine;
