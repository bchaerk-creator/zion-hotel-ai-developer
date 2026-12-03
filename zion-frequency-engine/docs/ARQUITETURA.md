# Arquitetura · ZION FREQUENCY ENGINE

```
 música (MP3/WAV/FLAC) ──► <audio> ──► Web Audio AnalyserNode (FFT 2048)
                                         │  (magnitudes + RMS)
                                  features.js: bandas (sub/grave/médio/agudo), energia, batida, BPM, silêncio,
                                               transições, croma → matiz   (AGC + suavização ataque/relaxamento)
                                         │
                       safety.js (VisualLimiter): brilho máx., contraste, velocidade, slew de luminância,
                                         │         pulso de batida limitado e filtrado, modo baixa estimulação
                                         ▼
 runtime.js (modos LIVE / PRESET / INFINITE / CUSTOM, timeline, autopilot, transições entre universos)
                                         ▼
 engine.js (WebGL2): fundo/calibração (fragment) + partículas 3D (vertex, 12 universos, sem estado)
      saídas: STANDARD (perspectiva) · WIDE (panorama cilíndrico) · FULLDOME (fisheye equidistante real, 180°)
              MULTI-PROJECTION (cúpula → FBO → N projetores com mapeamento, k1, rotação, edge blend, gama)
                                         │ BroadcastChannel
 painel (index.html) ◄────────────────► saída do cliente (display.html, tela cheia, sem UI)
        │ HTTP/SSE
        ▼
 server/ (Node): guard.js (tetos, opt-in, aromas independentes, bloqueio de canais essenciais, kill)
        └─ simulador (padrão) | OSC | MQTT | Art-Net (só se physicalEnabled=true E ZION_PHYSICAL=1)
```

## Decisões-chave
- **Partículas procedurais e sem estado** (posição = f(id, tempo, features) no vertex shader): sem buffers a atualizar, estável, escalável; a quantidade de partículas (`quality`) é ajustada automaticamente por `tickPerf` conforme o tempo de quadro.
- **Fulldome real:** cada vértice é projetado por `θ = acos(y)`, `r = θ/(cobertura/2)`, com `k1/k2`, rotação, deslocamento de centro, raio útil e espelhamento (`projection.js` e shaders têm a mesma matemática; teste de ida-e-volta).
- **Segurança independente do conteúdo:** limites aplicados **depois** da análise musical e antes do desenho; a automação física passa por outro guarda no servidor.
- **Mesmo extrator de features no navegador e no Node** (`features.js` UMD): o render offline dos vídeos usa exatamente a mesma análise do tempo real.
- **Tempo real × offline:** o render offline (`tools/render_demo.js`) chama `zionOffline(t, dt, features)` de forma determinística.

## Arquivos
`app/js/{features,safety,projection,shaders,universes,engine,runtime,audio,panel}.js` · `app/{index,display}.html` · `app/presets/*.json` · `server/{server,guard,protocols}.js` + `config/automation.json` · `tools/{analyze_wav,render_demo,smoke}.js`, `make_demos.sh` · `tests/{unit.test.js,e2e.js}` · `audio/` (biblioteca de trilhas) · `concept/` · `research/` · `demos/`.

## Formato do arquivo de experiência (`*.zionexp.json` / `app/presets/*.json`)
`{ id, nome, versao, runMode, universe, track, duration, controls{intensity,brightness,particles,speed,sensitivity,contrast,hue,sat,bg,lowStim}, colors[3 hex]|null, stimuli{scent,wind,vibration,fragrance}, timeline[{t, action: universe|light|wind|scent|vibration, key|value, fade}], projecao{…} }`
