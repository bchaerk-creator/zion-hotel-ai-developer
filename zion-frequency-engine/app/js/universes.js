/* ZION FREQUENCY ENGINE · os 12 universos visuais (metadados + parâmetros padrão). Identidade Zion: verde musgo, preto, dourado discreto, azul/turquesa. */
const ZUniverses = (() => {
  const h = (x) => [parseInt(x.slice(1, 3), 16) / 255, parseInt(x.slice(3, 5), 16) / 255, parseInt(x.slice(5, 7), 16) / 255];
  const U = [
    { key: 'ocean_particles', look: 0.55, nome: 'Ocean Particles', desc: 'Milhões de partículas azuis formando ondas oceânicas tridimensionais; flutuar dentro do oceano.', pal: ['#0b4f9c', '#19c6d6', '#c9f4ff'], p: [2.6, 1.0, 1.0, 1.0], tela: 'branco ou preto', trilha: '01_ocean_particles' },
    { key: 'infinite_universe', look: 0.1, nome: 'Infinite Universe', desc: 'Estrelas, nebulosas e galáxias em movimento lento; profundidade infinita.', pal: ['#3a56d8', '#9a4fd6', '#ff9f6b'], p: [3.0, 1.0, 1.0, 1.0], tela: 'preto', trilha: '02_infinite_universe' },
    { key: 'aurora', look: 0.45, nome: 'Aurora', desc: 'Ondas luminosas verdes, violetas e azuis inspiradas nas auroras boreais.', pal: ['#2bff8c', '#2a8cff', '#b85cff'], p: [2.6, 1.0, 1.0, 1.0], tela: 'preto', trilha: '03_aurora' },
    { key: 'golden_frequency', look: 0.15, nome: 'Golden Frequency', desc: 'Partículas douradas e formas fluidas sobre fundo escuro; sofisticado e contemplativo.', pal: ['#c9a85c', '#f2d79a', '#fff2cf'], p: [1.0, 0.9, 1.0, 1.0], tela: 'preto', trilha: '04_golden_frequency' },
    { key: 'forest_energy', look: 0.2, nome: 'Forest Energy', desc: 'Partículas verdes, formas orgânicas, raios de luz e movimentos da natureza.', pal: ['#35c46a', '#9be06f', '#ffe9a8'], p: [2.6, 1.0, 1.0, 1.0], tela: 'preto', trilha: '05_forest_energy' },
    { key: 'cosmic_breath', look: 0.0, nome: 'Cosmic Breath', desc: 'Universo luminoso que se expande e contrai acompanhando uma respiração confortável (≈ 6 ciclos/min).', pal: ['#2a6bd6', '#8f6bff', '#ffd9a0'], p: [2.8, 1.0, 1.0, 1.0], tela: 'preto', trilha: '06_cosmic_breath', breathPeriod: 10 },
    { key: 'water_flow', look: 0.55, nome: 'Water Flow', desc: 'Ondulações aquáticas, reflexos, transparências e raios de luz subaquáticos.', pal: ['#0f7fb0', '#35e0d0', '#e8ffff'], p: [1.0, 1.0, 1.0, 1.0], tela: 'branco ou preto', trilha: '07_water_flow' },
    { key: 'sacred_geometry', look: 1.0, nome: 'Sacred Geometry', desc: 'Geometrias simétricas, mandalas e formas matemáticas em transformação lenta (sem estroboscopia).', pal: ['#c9a85c', '#52a8ff', '#ffffff'], p: [1.0, 0.7, 1.0, 1.0], tela: 'preto', trilha: '08_sacred_geometry' },
    { key: 'nebula', look: 0.1, nome: 'Nebula', desc: 'Nuvens cósmicas tridimensionais, partículas e cores atmosféricas.', pal: ['#d6407f', '#6a5cff', '#2ab6ff'], p: [1.0, 1.0, 1.0, 1.0], tela: 'preto', trilha: '09_nebula' },
    { key: 'zen', look: 0.8, nome: 'Zen', desc: 'Formas minimalistas, cores naturais, ondas suaves e movimentos contemplativos.', pal: ['#e8dcb8', '#9fbf8a', '#7fb7b0'], p: [1.0, 0.8, 1.0, 1.0], tela: 'branco', trilha: '10_zen' },
    { key: 'deep_relax', look: 0.15, nome: 'Deep Relax', desc: 'Texturas orgânicas, luz âmbar, partículas delicadas e baixa estimulação visual.', pal: ['#e08a3c', '#ffc27a', '#fff0d8'], p: [2.6, 0.6, 1.0, 1.0], tela: 'preto', trilha: '11_deep_relax', breathPeriod: 10, lowStim: true },
    { key: 'zion_signature', look: 0.3, nome: 'Zion Signature', desc: 'Partículas douradas, ondas azuis, formas naturais e expansão espacial; a assinatura Zion.', pal: ['#c9a85c', '#1fa8d8', '#2f6b3a'], p: [1.5, 0.9, 1.0, 1.0], tela: 'preto', trilha: '12_zion_signature', breathPeriod: 10 }
  ];
  U.forEach((u, i) => { u.index = i; u.palRGB = u.pal.map(h); });
  return { list: U, byKey: Object.fromEntries(U.map(u => [u.key, u])), hex2rgb: h };
})();
if (typeof module === 'object' && module.exports) module.exports = ZUniverses;
