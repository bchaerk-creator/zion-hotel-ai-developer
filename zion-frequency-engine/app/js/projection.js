/* ZION FREQUENCY ENGINE · geometria de projeção e configuração da Bubble (UMD). Matemática idêntica à dos shaders (testada em Node). */
(function (root, factory) { if (typeof module === 'object' && module.exports) module.exports = factory(); else root.ZProjection = factory(); })(typeof self !== 'undefined' ? self : this, function () {
  const D2R = Math.PI / 180;
  const DEFAULT_BUBBLE = {
    diameterM: 4.0, heightM: 2.6, curvature: 'esfera', projector: { position: [0, 0.0, 0], orientation: 'zenite', throwToApexM: 2.4, lens: 'fisheye', lensCoverageDeg: 180, resolution: [1920, 1080] },
    output: { mode: 'fulldome', coverageDeg: 180, domePitchDeg: 90, rotationDeg: 0, centerOffset: [0, 0], radiusScale: 1.0, k1: 0.0, k2: 0.0, mirror: false, maskSoftness: 0.01, brightness: 1.0, contrast: 1.0, gamma: 1.0, edge: { left: 0, right: 0, top: 0, bottom: 0 } },
    multi: { projectors: [] }
  };
  /** Mapeia uma direção (x,y,z) no espaço da cúpula (y = zênite) para NDC [-1,1] (fisheye equidistante). Retorna null se fora da cobertura. */
  function domeProject(dir, o) {
    const l = Math.hypot(dir[0], dir[1], dir[2]) || 1, x = dir[0] / l, y = dir[1] / l, z = dir[2] / l;
    const theta = Math.acos(Math.max(-1, Math.min(1, y))), cov = (o.coverageDeg || 180) * D2R / 2; if (theta > cov) return null;
    const phi = Math.atan2(z, x) + (o.rotationDeg || 0) * D2R; let r = theta / cov; r = r * (1 + (o.k1 || 0) * r * r + (o.k2 || 0) * r ** 4);
    r *= (o.radiusScale ?? 1); let px = r * Math.cos(phi), py = r * Math.sin(phi); if (o.mirror) px = -px;
    return [px + (o.centerOffset?.[0] || 0), py + (o.centerOffset?.[1] || 0), theta / D2R];
  }
  /** Inversa (pixel → direção), usada pelos shaders de fundo e para validar ida-e-volta. */
  function domeUnproject(ndc, o) {
    let px = ndc[0] - (o.centerOffset?.[0] || 0), py = ndc[1] - (o.centerOffset?.[1] || 0); if (o.mirror) px = -px; px /= (o.radiusScale ?? 1); py /= (o.radiusScale ?? 1);
    let r = Math.hypot(px, py), phi = Math.atan2(py, px) - (o.rotationDeg || 0) * D2R; if (r > 1) return null;
    let r0 = r; for (let i = 0; i < 12; i++) { const f = r0 * (1 + (o.k1 || 0) * r0 * r0 + (o.k2 || 0) * r0 ** 4) - r; r0 -= f / (1 + 3 * (o.k1 || 0) * r0 * r0 + 5 * (o.k2 || 0) * r0 ** 4); }
    const theta = r0 * (o.coverageDeg || 180) * D2R / 2; return [Math.sin(theta) * Math.cos(phi), Math.cos(theta), Math.sin(theta) * Math.sin(phi)];
  }
  /** Projeção panorâmica cilíndrica (modo WIDE). */
  function widePanorama(dir, hfovDeg, vfovDeg) { const az = Math.atan2(dir[0], dir[2]), l = Math.hypot(dir[0], dir[2]) || 1e-9, el = Math.atan2(dir[1], l); if (Math.abs(az) > hfovDeg * D2R / 2) return null; return [az / (hfovDeg * D2R / 2), el / (vfovDeg * D2R / 2)]; }
  /** Dados práticos da instalação (a partir da config): ajuda no dimensionamento antes da compra. NÃO substitui medição em campo. */
  function bubbleInfo(cfg) {
    const R = cfg.diameterM / 2, o = cfg.output, P = cfg.projector, S = Math.min(P.resolution[0], P.resolution[1]);
    const area = 2 * Math.PI * R * R * (1 - Math.cos((o.coverageDeg / 2) * D2R)) ;
    const pxZenithMm = (R * 1000 * (Math.PI / 2) / (S / 2)) ; // mm por pixel no raio (equidistante, em torno do zênite, cúpula esférica)
    return { raioM: R, areaCobertaM2: +area.toFixed(2), pixelsUteis: Math.round(Math.PI * (S / 2) ** 2), mmPorPixelNoZenite: +(pxZenithMm * 1).toFixed(2),
      aviso: 'Valores geométricos ideais (esfera perfeita, projetor no centro do piso, lente 180° equidistante). Calibre com grade/círculos na Bubble real.' };
  }
  return { DEFAULT_BUBBLE, domeProject, domeUnproject, widePanorama, bubbleInfo };
});
