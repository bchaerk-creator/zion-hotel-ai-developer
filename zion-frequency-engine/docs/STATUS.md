# STATUS · ZION FREQUENCY ENGINE v0.1 (03/12/2026)

Sem maquiagem: o que **funciona (testado)**, o que é **simulação**, o que **depende de hardware** e o que **exige licenças/ferramentas adicionais**.

## ✅ Funciona e foi testado
| Item | Evidência |
|---|---|
| Motor WebGL2 com **12 universos** (partículas 3D, shaders próprios, ondas, campos de fluxo, geometrias) | `tools/smoke.js` renderiza os 12 em STANDARD e FULLDOME; capturas em `tests/e2e_out/` e vídeos em `demos/` |
| **Análise musical em tempo real** (FFT, 4 bandas, energia, batida, BPM, silêncio, transições, croma) | 6 testes unitários (seno→bin, bandas, kick a 72 BPM ±4, silêncio, transição, croma) + e2e com MP3 real (energia/graves/BPM lidos) |
| **Limites de segurança** (brilho, contraste, velocidade, variação de luminância, pulso de batida filtrado, baixa estimulação) | 3 testes (estímulo de 4 Hz → sem flash); vídeos de demo medidos: variação máx. de luminância < 10% por 0,1 s |
| **Fulldome real** (fisheye equidistante 180°, k1/k2, rotação, centro, raio, espelhamento) | teste de ida-e-volta exata (domeProject/domeUnproject), renderização visual verificada |
| STANDARD, WIDE, FULLDOME, **MULTI-PROJECTION** (2 projetores de exemplo com edge blend) | e2e + capturas (a multiprojeção não foi testada com projetores reais) |
| Ferramentas de **calibração** (grade, círculos, pontos, rampa, cores) | e2e + capturas |
| **Painel** (universo, música, duração, intensidade, aromas/brisa/vibração, INICIAR, pausa/retoma/encerra, interromper efeitos, auto/manual, baixa estimulação, equalizador, cronômetro, ajustes ao vivo, paleta) | e2e (Playwright) clica e verifica o efeito |
| **Saída do cliente** independente, só a imagem | e2e: página sem botões/inputs; recebe comandos do painel |
| **Modos:** LIVE MUSIC, PRESET, INFINITE GENERATIVE (sem música), VIDEO EXPERIENCE, CUSTOM | e2e (live, infinite e vídeo); presets carregáveis; custom via editor |
| **Música própria do operador** (MP3/WAV/FLAC) → imagem automática | e2e com MP3 enviado; upload salvo em `media/user/` |
| **Editor de experiências** + timeline de estímulos + exportar/importar JSON + salvar preset | implementado e exercitado no e2e (parcial); 16 presets em `app/presets/` |
| **Servidor de automação**, **simulador**, **guarda** (tetos, opt-in, aromas independentes, bloqueio de ventilação/insuflação, kill, falha → desliga não essenciais, sem retomada) | 8 testes + e2e |
| **Qualidade adaptativa** (nº de partículas × tempo de quadro) | observada no e2e: preview caiu para ≈ 10 mil partículas em CPU; limite de partículas pelo operador |
| **Codificadores** OSC 1.0, ArtDMX, MQTT 3.1.1 (CONNECT/PUBLISH) | 3 testes de bytes |
| **12 trilhas originais** (síntese procedural própria; versões de 20 e 30 min = 24 arquivos WAV 24-bit/48 kHz + MP3) | `audio/trilhas/` (fora do Git), prévias de 60 s em `audio/previas/`, medições em `docs/QA_TRILHAS.md`: **todas em −23,0 LUFS, pico ≤ −3,6 dBFS**. **Ressalva:** degraus de volume de até ~11 dB em 1 s em Golden, Zen e Water Flow (sinos/gotas em trechos calmos) — **pendente de suavização** e de **escuta humana** (nenhuma trilha foi ouvida) |
| 4 vídeos de demonstração × 2 modos, gravações de tela | `demos/` |

## 🧪 Simulado
- **Toda a automação física** roda no **simulador** (luz, brisa, aroma, vibração). Os adaptadores OSC/MQTT/Art-Net existem, mas **nunca foram testados com equipamentos reais**.
- **Multi-projeção:** arquitetura e shader de mistura de bordas; calibração fina não validada.
- **Desempenho:** ambiente **sem GPU** (WebGL2 por software). **30/60 fps com centenas de milhares de partículas não foi medido**; aqui o preview roda ~14–20 fps com 10–60 mil partículas (adaptativas). Os vídeos de demo foram renderizados quadro a quadro (offline) em 20 fps.
- **Gravações de tela** feitas por Playwright (renderização por software, sem áudio, taxa de quadros baixa).

## 🔧 Depende de equipamentos físicos
Projetor/lente fisheye ou espelho esférico, computador com GPU, nó Art-Net/DMX e luminárias RGBW, ventilador auxiliar + relé, difusor de aroma + relé/ESP32, amplificador + transdutores, caixas/subwoofer, superfície interna (pano preto × branco), **medição da Bubble** e **calibração em campo**. Nada disso existe neste ambiente.

## 💳 Exige licenças ou ferramentas adicionais (nada foi comprado)
- **TouchDesigner / MadMapper** (alternativa/complemento): licenças pagas para uso comercial — não adquiridas.
- **IA musical** (Lyria, Suno etc.) e **IA de imagem/vídeo** para música/cinematografia final e **imagens conceituais fotorrealistas** — indisponíveis/não autorizadas.
- Fontes: **Aventa** com licença a confirmar.

## ❌ Não feito / incompleto (sem enrolação)
- **Imagens conceituais realistas** (Bubble na natureza, clientes, interior com projeção de galáxia/aurora/ouro): **não foram geradas** (exigem ferramenta de imagem/3D autorizada). Entreguei **desenhos técnicos** (corte, planta, fluxo) e **ilustrações conceituais por código** do interior, **não fotorrealistas**. A imagem de referência da Risea não estava acessível.
- **Pesquisa de equipamentos** parcial: **Fulldome Planetários (Florianópolis) não foi localizado**; vários itens "a cotar"; **orçamentos MVP/Premium/Signature são estruturais com totais parciais**.
- **Home Assistant** não integrado (usar MQTT); **DMX direto** (só via nó Art-Net); sensores ambientais não integrados.
- Qualidade visual dos universos é **de primeira versão**: alguns (ex.: Aurora, Forest) são menos polidos que Ocean/Golden/Sacred Geometry; sem iluminação volumétrica real.
- Detecção de **BPM** é aproximada e só útil para música com pulso; música ambiente muito etérea pode não gerar batida (o motor então segue energia/bandas).
- O sistema **não verifica direitos autorais** de músicas importadas.
