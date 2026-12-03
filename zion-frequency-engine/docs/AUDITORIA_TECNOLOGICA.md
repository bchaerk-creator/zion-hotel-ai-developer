# Auditoria tecnológica (FASE 1) · 03/12/2026

Ambiente de desenvolvimento: contêiner Linux **sem GPU** (4 CPUs, 16 GB). Verificado por execução, não por suposição.

| Tecnologia | Situação aqui | Uso no projeto | Licença / custo |
|---|---|---|---|
| **WebGL 2 / GLSL ES 3.00** | **Funciona** (Chromium + ANGLE/SwiftShader por CPU: "WebGL 2.0 … SwiftShader") | **Núcleo gráfico** (partículas 3D e fundo em shaders) | Padrão aberto; grátis |
| **Web Audio API** | **Funciona** (Chromium) | Reprodução + FFT em tempo real | Padrão aberto |
| **Node.js 22** | Instalado | Servidor local, automação, testes, render offline | MIT |
| **Playwright/Chromium** | Instalado | Testes ponta a ponta e render offline determinístico | Apache-2.0 |
| **FFmpeg 6.1** | Instalado | Codificação dos vídeos de demonstração | LGPL/GPL (ferramenta; a saída não herda a licença) |
| **Python 3 + NumPy + Pillow** | Instalados | Síntese procedural das trilhas (ZION FREQUENCY STUDIO) e desenhos conceituais | BSD/HPND |
| **WebGPU** | **Não disponível** (`navigator.gpu` ausente no navegador headless) | Não usado (o motor não depende dele; migração possível) | — |
| **Three.js** | Disponível no npm (0.187.0), **não instalado** | Não usado: motor próprio é menor, sem dependências e sem build | MIT |
| **ModernGL / OpenGL nativo** | **Não instalados** (sem contexto GL nativo/GPU) | Não usado; WebGL2 cobre o caso | — |
| **Blender** | **Não instalado** | Não usado | GPL |
| **TouchDesigner** | **Não instalado** (e exige Windows/macOS com GPU) | **Alternativa/complemento profissional** (ver abaixo); **nenhuma licença comprada** | Versão gratuita não comercial; uso comercial exige licença paga — **verificar condições e preço no site do fabricante** (não consultado) |
| **MadMapper** | **Não instalado** | Complemento possível para mapeamento/warping em instalações maiores | Licença paga — **verificar** |
| **OSC / MQTT / Art-Net (DMX)** | Protocolos implementados **sem dependências** em `server/protocols.js` (OSC 1.0, ArtDMX, MQTT 3.1.1 CONNECT/PUBLISH) e **testados por codificação** | Adaptadores de luz (Art-Net), brisa/aroma (MQTT), vibração (OSC) | Sem custo |
| **Home Assistant** | Não disponível | Integração via MQTT (mesmo tópico) | Open source |

## Arquitetura escolhida e por quê

**Local, modular, sem serviços pagos:** painel + saída do cliente em **WebGL2/Web Audio** (navegador em tela cheia), **servidor Node** local para automação. Vantagens: roda em qualquer PC/mini PC com GPU, sem licenças, sem build, código-fonte documentado e proprietário, atualização por arquivo; qualidade adaptativa à capacidade do computador. **Limitação:** não há ferramentas visuais de VJ/mapeamento como TouchDesigner/MadMapper; para projeção multiprojetor sofisticada, esses programas podem **complementar** (receber a saída do motor via Spout/NDI/captura) — **não avaliados na prática**.

## TouchDesigner como alternativa profissional
Prós: editor visual, GPU compute, mapeamento e DMX/OSC nativos, ecossistema. Contras: licença comercial paga, dependência de plataforma/GPU, projeto não versionável como código simples. Recomendação: manter o **motor próprio** como produto e usar TouchDesigner **só se** a Zion quiser um editor visual para criar novos universos (a decidir; licença não comprada).
