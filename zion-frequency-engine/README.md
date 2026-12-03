# ZION FREQUENCY ENGINE

**Immersive Sensory Wellness Experience** · Zion Wellness Club
*Uma imersão sensorial para desacelerar corpo, mente e emoções.*

Motor audiovisual generativo, **local e proprietário**, que transforma música em imagens e movimento em tempo real para uma Bubble esférica fechada (blackout) com projeção interna, duas pessoas deitadas, e estímulos opcionais de luz, brisa, aroma e vibração. **Protótipo funcional** (v0.1) — leia `docs/STATUS.md` para saber, sem rodeios, o que funciona, o que é simulação e o que depende de hardware/licenças.

> Experiência de bem-estar. **Não é tratamento médico.** Sem alegações terapêuticas sobre frequências sonoras.
> Referência visual: a imagem anexada da Risea Yoga **não estava acessível** neste ambiente; o visual foi construído a partir da descrição do briefing (partículas luminosas, ondas 3D, profundidade, azul/turquesa/escuro). Nada foi copiado de marcas ou textos de terceiros.

## Rodar
```bash
node server/server.js            # http://localhost:8787  (painel)  ·  /display.html (saída do cliente)
npm test                         # 19 testes unitários
node tests/e2e.js                # ponta a ponta (Playwright/Chromium): painel + saída + música + simulador
```
Sem dependências npm. Navegador com **WebGL2**. Para o cliente: botão "Abrir tela cheia (2º monitor)".

## O que há aqui
- **Motor gráfico** (WebGL2): partículas 3D procedurais na GPU, **12 universos**, transições com crossfade, 4 saídas (**STANDARD, WIDE, FULLDOME 180° real, MULTI-PROJECTION**), calibração (grade, círculos, pontos, rampa, cores), qualidade adaptativa.
- **Análise musical em tempo real** (Web Audio + FFT): subgraves/graves/médios/agudos, volume, energia, batida, BPM, silêncio, transições, croma (matiz). Suavização temporal e **limites de segurança independentes**.
- **Painel** (tablet/PC) + **saída do cliente** independente (só a imagem) + **editor de experiências** com timeline de estímulos + presets exportáveis.
- **Servidor de automação** (Node): simulador de equipamentos (padrão), adaptadores **OSC / MQTT / Art-Net** implementados sem dependências, guarda de segurança, registro, interrupção imediata. **Físico desativado por padrão.**
- **Biblioteca de 12 trilhas** originais (síntese procedural; 20 e 30 min; WAV + MP3) — ver `audio/`.
- **Vídeos de demonstração** (4 universos × STANDARD/FULLDOME) e **gravações de tela** — `demos/`.
- **Desenhos técnicos e ilustrações conceituais** — `concept/`. **Pesquisa de equipamentos e 3 orçamentos (estrutura)** — `research/`.
- **Documentação:** `docs/` (auditoria, arquitetura, manuais, licenças, status).

## Pastas
`app/` (js, css, presets) · `server/` · `tools/` · `tests/` · `audio/` · `demos/` · `concept/` · `research/` · `docs/`

Parte do ecossistema Zion Frequency (pipeline de vídeos/sons: `../zion-frequency-studio/`). Não altera ZAIOS, ClickMax, sites ou sistemas operacionais existentes.
