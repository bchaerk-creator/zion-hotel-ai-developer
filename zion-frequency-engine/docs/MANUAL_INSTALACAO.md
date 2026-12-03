# Manual de instalação · ZION FREQUENCY ENGINE

## Requisitos
- Computador com **GPU dedicada** recomendada (o motor roda sem GPU, mas com poucas partículas); **2 saídas de vídeo** (painel + projetor); Chromium/Chrome/Edge atual com **WebGL2**; **Node.js ≥ 20**; áudio estéreo + (opcional) subwoofer/transdutor; rede local.
- Nenhuma dependência npm (o projeto usa apenas Node e o navegador).

## Instalação
```bash
git clone … && cd zion-frequency-engine
npm test            # 19 testes unitários
node server/server.js
```
Abra `http://localhost:8787/`.

## Projetor e geometria
1. **Meça a Bubble** (diâmetro, altura útil, onde fica o piso) antes de escolher projetor/lente. Registre em `Projeção` (diâmetro, altura, posição do projetor, lente).
2. Posicione o projetor **no centro do piso apontando ao zênite** (lente fisheye 180° ou espelho esférico — ver `research/EQUIPAMENTOS.md`). Verifique ventilação do projetor na posição vertical conforme o fabricante.
3. Saída **FULLDOME 180°** (imagem circular no centro de um quadro quadrado). Para um projetor 16:9, o círculo ocupa a altura; ajuste **Máscara / raio útil** e **Deslocar centro**.
4. **Calibração** (aba Projeção + seletor): *Grade* (lat/long 15°; linhas fortes 45°/90°; borda vermelha = horizonte), *Círculos* (10°), *Pontos de referência* (zênite e 4 cardeais a 45° e 80°), *Rampa de cinza*, *Cores*. Ajuste **rotação** (orientação), **k1/k2** (distorção), **centro**, **raio**, **brilho/contraste/gama**, **espelhar** (necessário se a imagem aparecer invertida na superfície). Exporte `bubble.config.json`.
5. **Pano preto × pano branco:** teste os dois com a mesma música. Preto: estrelas/aurora brilham e a cúpula "some"; branco: a luz se espalha, o contraste cai e cenas escuras ficam acinzentadas.
6. **Multi-projeção:** botão "Config. 2 projetores (exemplo)" cria o esquema (viewport, mapeamento afim, k1, **edge blend** e gama por projetor). A calibração fina (por câmera ou manual) é trabalho de campo — **não foi validada com projetores reais**.

## Automação física (desativada por padrão)
Edite `server/config/automation.json` (hosts/portas/mapeamentos). Para **ativar**: `physicalEnabled: true` **e** iniciar o servidor com `ZION_PHYSICAL=1`. Faça **primeiro** com cargas inofensivas e acompanhe pelo registro (`logs/engine.log`).
- Luz: **Art-Net** (nó Art-Net→DMX; universo/canal inicial; ordem `r,g,b,w`).
- Brisa/aroma: **MQTT** (tópicos configuráveis) → relé/ESP32/tomada inteligente.
- Vibração: **OSC**.
- **Proibido por projeto:** qualquer comando de insuflação, pressurização, ventilação essencial ou segurança (o guarda recusa). Ligue o ventilador de brisa **auxiliar** em circuito próprio; a ventilação da Bubble permanece intocada.
- Teto de intensidades e regras de aroma em `caps`/`scent`. Após queda de energia, o sistema inicia **ocioso**.

## Pendências de campo
Medição da Bubble, escolha e teste do projetor/lente, calibração da cúpula, validação elétrica e de segurança dos equipamentos, teste dos adaptadores com hardware real, ajuste fino de brilho para a superfície escolhida.
