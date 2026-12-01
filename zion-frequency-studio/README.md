# ZION FREQUENCY STUDIO

**Produção audiovisual e sonora de experiências multissensoriais** · Zion Wellness Club · responsável: Bruno Chaerk

> *Uma imersão sensorial para desacelerar corpo, mente e emoções.*

Esta pasta é **independente**: não altera o Zion Frequency OS, a ZAIOS, sistemas comerciais, ClickMax, site institucional nem outros projetos Zion.

---

## Leia primeiro: o que é e o que não é

Tudo aqui foi **efetivamente renderizado e sintetizado** neste ambiente, mas com **geração procedural** (NumPy + Pillow + FFmpeg, CPU): são **PROTÓTIPOS FUNCIONAIS**, não conteúdo cinematográfico final.

| Tipo | O que é | Onde |
|---|---|---|
| **Protótipo procedural (entregue)** | Vídeos e trilhas gerados por código próprio: estilizados, não fotorrealistas; serve para ensaiar a jornada, o ritmo, a sincronização, a projeção fulldome e a produção dos sensores. | Todas as pastas de `experiences/` |
| **Cinematografia final (NÃO produzida)** | Veo/Flow/Imagen/Lyria/Runway/Kling/Suno etc. **não estavam disponíveis** (sem credenciais) e nenhum crédito pago foi autorizado. Só existem **prompts escritos, não executados** em cada `generation_prompts.md`. | — |

## Auditoria de ferramentas (feita no início da sessão)

| Ferramenta pedida | Situação | Uso |
|---|---|---|
| Google Veo / Flow / Imagen / Lyria | Indisponíveis (sem API/chave) | Não usado |
| OpenAI Image, Runway, Kling, ElevenLabs, Suno, Udio | Indisponíveis (sem API/chave) | Não usado |
| Blender, Manim, OpenGL/GPU, SciPy | Não instalados / sem GPU | Substituídos por NumPy (CPU) |
| **FFmpeg 6.1** (x264, x265, AAC, MP3, filtros) | Disponível | **Usado** |
| **Python 3 + NumPy + Pillow** | Disponível | **Usado** (motor visual e de síntese) |
| fontTools/brotli (pip, só para converter as fontes Zion woff2→TTF) | Instalado | Usado nos textos promocionais |
| Conectores presentes (Canva, Figma, Gamma, HyperFrames, ClickMax `speech_generate`…) | Existem, mas podem consumir créditos/planos | **Não usados** (sem autorização) |
| Bancos de imagem/vídeo/som | Rede restrita / sem autorização | Não usado — nenhum material de terceiros |

**Custos efetivamente incorridos: R$ 0** (nenhuma compra, plano, crédito ou API externa).

## O que foi produzido

| Experiência | Demo 60 s (FHD + áudio) | Marketing (capa, thumb, 5 stills, teaser 60 s, reels 15/30 s) | Timeline sensorial 30 min | Sessão 30 min (vídeo + áudio) |
|---|---|---|---|---|
| **01 OCEAN FREQUENCY** | ✅ + **4K** + **fulldome 4096²** + stems | ✅ + vídeo institucional | ✅ + variantes 15/20/45/60 min | ✅ **vídeo FHD 30:00 + 6 trilhas WAV 24-bit** (4K e fulldome de 30 min: pendentes) |
| 02 FOREST FREQUENCY | ✅ | ✅ | ✅ | ⏳ pendente |
| 03 UNIVERSE FREQUENCY | ✅ | ✅ | ✅ | ⏳ pendente |
| 04 AURORA FREQUENCY | ✅ | ✅ | ✅ | ⏳ pendente |
| 05 AMAZON FREQUENCY | ✅ | ✅ | ✅ | ⏳ pendente |
| 06 ZEN FREQUENCY | ✅ | ✅ | ✅ | ⏳ pendente |
| 07 DEEP RELAX | ✅ | ✅ | ✅ | ⏳ pendente |
| 08 PURE FREQUENCY | ✅ | ✅ | ✅ | ⏳ pendente |

Também: **vídeos de calibração** (`shared_library/calibration/`: fulldome 4096² geométrico + plano 1080p), **biblioteca compartilhada** (`shared_library/`) e **pipeline documentado** (`pipeline/`, `docs/PIPELINE.md`).

Números exatos (duração, resolução, codec, flashes, loudness, pico, espectro): **`qa/QA_REPORT.md`**.

## Estrutura

```
zion-frequency-studio/
├─ pipeline/                 scripts reutilizáveis (cenas, síntese, render, mix, timeline, marketing, QA)
├─ docs/PIPELINE.md          como usar e como adicionar uma experiência
├─ qa/                       QA_REPORT.md / qa_report.json / sync_check.json
├─ shared_library/           texturas, sons (FLAC), paletas, composições, fontes, calibração
└─ experiences/<slug>/
   ├─ demo_60s/              master_fullhd.mp4 · (Ocean: master_4k.mp4, fulldome_experimental.mp4) · music_master/stems · sensory_timeline.json
   ├─ stills/                5 imagens (Ocean em 3840×2160; demais em 1920×1080)
   ├─ cover.jpg · thumbnail.jpg · teaser_60s.mp4 · reel_15s.mp4 · reel_30s.mp4
   ├─ sensory_timeline.json  (sessão de 30 min, modo SIMULAÇÃO)
   ├─ storyboard.md · generation_prompts.md · commercial_licenses.md
   └─ (Ocean) master_fullhd.mp4 30:00 · music_master/instrumental/atmosphere/nature/sfx/vibro .wav · .mp3/.m4a · timelines/ · institutional.mp4
```

Os nomes pedidos que **não existem** em uma pasta ainda **não foram produzidos** (não há arquivos vazios para simular entrega). `master_4k.mp4` e `fulldome_experimental.mp4` existem apenas para o demo do Oceano.

## Como reproduzir / tocar

- **Vídeo convencional:** `master_fullhd.mp4` (H.264, 1920×1080, 30 fps, AAC 48 kHz). Qualquer player (VLC, mpv). Para projeção em Bubble, use a saída fulldome.
- **Fulldome:** `fulldome_experimental.mp4` é 4096×4096 (H.264 level 6.0): exige um servidor/placa que decodifique 4096² (a maioria dos players de domo; em PCs comuns use `mpv --hwdec=no`). Centro = zênite da cúpula; borda = horizonte (equidistante 180°). **Rode antes o `calibration_fulldome_4096.mp4`** (grade, círculos, foco, contraste, cores, orientação) e ajuste `DOME_PITCH`/orientação conforme a Bubble real.
- **Áudio:** `music_master.wav` (48 kHz/24-bit, −23 LUFS, pico ≤ −3 dBFS) para estéreo; os stems `.wav` (instrumental, atmosfera, natureza, efeitos, vibroacústica opcional) estão prontos para mixagem multicanal futura (somam o master; a vibroacústica é exportada normalizada a −6 dBFS para canal dedicado — ver `stems_levels.json`).
- **Timeline sensorial:** `sensory_timeline.json` (7 canais: VIDEO, MUSIC, SOUND_EFFECTS, LIGHT_RGBW, WIND, SCENT, VIBRATION). Validar: `python3 pipeline/validate_timeline.py <arquivo>`.
- **Regerar tudo:** ver `docs/PIPELINE.md`.

## Sincronização dos estímulos (modo SIMULAÇÃO)

- Cada evento tem timestamp, canal/equipamento, ação, intensidade relativa, duração, tempo de transição, condição de execução e comportamento em pausa/interrupção.
- **Todos os comandos estão em `simulate: true`** até validação dos equipamentos; há tetos de intensidade (brisa 0,5; vibração 0,6; aroma 0,5; luz 0,8).
- **Nenhum comando toca a insuflação/ventilação essencial da Bubble**; o validador rejeita esses termos. `WIND` é um ventilador **auxiliar** de brisa.
- Aroma e vibração são opcionais (opt-in + equipamento validado) e **sem alegação médica**; encerram aos 90 % da sessão (27:00 em 30 min). A luz nunca muda em menos de 4 s (sem flashes).
- Ocean segue o roteiro do prompt: 00:00 amanhecer âmbar + início da música · 03:00 oceano + brisa · 05:00 aproximação → mergulho gradual (luz azul) · 10:00 imersão submersa · 15:00 profundezas (vibração opcional) · 20:00 retorno · 25:00 horizonte e pôr do sol · 27:00 fim de aromas/estímulos corporais · 30:00 fim e retorno da luz.
- Verificação A/V (`pipeline/sync_check.py`): o som de imersão (respingo) começa **0,1 s** (30 min) / **0,4 s** (demo) do centro da dissolução visual acima↔abaixo d'água; áudio e vídeo derivam da mesma função de jornada.

## Qualidade verificada (resumo; detalhes em `qa/QA_REPORT.md`)

- Existência, duração e resolução de todos os arquivos medidas com ffprobe.
- **Sem flashes:** variação máxima de luminância ≤ 0,1 s abaixo de 10 % em todos os vídeos analisados (30 min do Oceano: 0,47 %); **sem quadros pretos** nem cortes abruptos.
- **Áudio do Oceano (30 min):** −23,0 LUFS integrado, LRA 4,4 LU, pico −3,7 dBFS, 0 amostras clipadas; degraus de volume em 1 s: p99 2,9 dB, máx. 4,6 dB (fora das rampas de fade-in/out).
- Timelines validadas (estrutura, ordem, limites, segurança, STOP dos corpóreos).

## Limitações (sem maquiagem)

1. **Estilo procedural, não fotorrealista.** Corais, peixes, tartarugas, árvores, bambus etc. são sprites 2D com profundidade/névoa. A travessia da superfície é uma mistura de duas renderizações (acima/abaixo).
2. **Resolução não nativa:** Ocean demo renderizado em 1280×720; Ocean 30 min em 960×540; demais demos em 960×540; todos ampliados com Lanczos para FHD/4K; o **fulldome é renderizado em 1024² e ampliado para 4096²**. Os 4K/fulldome são *masters de formato*, não detalhe real de 4K.
3. **Taxa de quadros:** renderização a 10–15 fps e interpolação por mistura de quadros para 30 fps (movimento lento; não é interpolação por fluxo óptico).
4. **Áudio sem escuta humana:** validado objetivamente (LUFS, pico, degraus, espectro); instrumentos sintetizados soam sintéticos. Precisa de revisão auditiva e, para o produto final, composição/gravação ou ferramenta musical generativa autorizada.
5. **Sessões de 30 min completas só para o Ocean.** 4K e fulldome de 30 min do Ocean, e as sessões de 30 min das outras sete, estão pendentes (tempo de CPU e tamanho dos arquivos); os comandos estão documentados. Variantes 15/20/45/60 min: só timelines do Ocean (a mídia é a mesma receita com `--D`).
6. **Calibração depende da Bubble real** (dimensões, projetor, lente); `DOME_PITCH`, campo de visão e orientação são parâmetros; nada foi testado em cúpula física.
7. **Equipamentos físicos (brisa, aroma, vibração, luz) não foram testados**; tudo em simulação.
8. **Fonte Aventa:** licença não verificada (usada só nos textos promocionais) — ver `commercial_licenses.md`.

## O que está no Git e o que não está

O repositório recebe **código, documentação, JSON, imagens, teasers/reels, calibração e demos de áudio leves**. A mídia pesada fica **fora do Git** (`.gitignore`): WAVs, `master_4k`, `fulldome_experimental`, as sessões de 30 min e os demos FHD das experiências 02–08 (os teasers de 60 s cobrem esse conteúdo). Tudo é **reprodutível** com `pipeline/` (determinístico por seed) e o pacote ZIP completo foi gerado no ambiente da sessão.

## Licenças e origem

Ver `commercial_licenses.md` em cada experiência: material 100 % original por código, **sem samples, sem bancos, sem IA generativa**; titularidade final e registro de obra a confirmar por Bruno/jurídico.
