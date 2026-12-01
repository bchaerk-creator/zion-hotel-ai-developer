# Pipeline ZION FREQUENCY STUDIO

Tudo é reproduzível a partir de `pipeline/`. Pré-requisitos: Python 3 + NumPy + Pillow, FFmpeg (x264, AAC, MP3). Sem GPU, sem APIs pagas.

## Visão geral

```
perfil sensorial ──► timeline_gen.py ──► sensory_timeline.json ──► validate_timeline.py
cena (scene_*.py) ─► render_video.py ──► segmentos H.264 ──► finalize_video.py ──► master_*.mp4
música (audio_*.py)► render_audio.py ──► stems WAV 24-bit + master (−23 LUFS) + MP3/AAC
                     marketing.py ──► cover / thumbnail / teaser / reels
                     qa_report.py ──► qa/QA_REPORT.md
```

## Módulos

| Módulo | Papel |
|---|---|
| `zfs_common.py` | Constantes (paleta Zion, 48 kHz, atos 0–3–10–20–27–30 min proporcionais), keyframes suaves. |
| `visual_engine.py` | Câmera **plana** (`persp`) e **fisheye equidistante 180° (fulldome)**; ruído tileável; sprites com supersampling. Toda cena é função da *direção do raio*, então a mesma cena sai em 16:9, 9:16 e cúpula sem recortar vídeo plano. |
| `scene_ocean.py` | Oceano: céu, mar, mergulho (janela de Snell), raios de luz, recife, cardumes, tartarugas, baleias, bolhas. |
| `scene_sky.py` | Universe, Aurora, Deep Relax, Pure. |
| `scene_layers.py` | Forest, Zen, Amazon (diorama em camadas com névoa e profundidade). |
| `audio_synth.py` | Primitivas: ruído colorido com forma espectral variável, piano aditivo, sinos, canto de baleia, bolhas, reverb de convolução em fluxo. |
| `audio_engine.py` | Renderização paralela por trechos de 30 s, reverb, mixagem, medição EBU R128, normalização (−23 LUFS, pico ≤ −3 dBFS), exportação WAV/MP3/AAC. |
| `audio_ocean.py`, `audio_generic.py`+`experiences_cfg.py` | Composição e camadas por experiência. |
| `profiles.py`, `timeline_gen.py`, `validate_timeline.py` | Comandos sensoriais (simulação) e validação. |
| `calibration.py` | Vídeos de calibração (fulldome geométrico + plano 16:9). |
| `marketing.py` | Capa, thumbnail, teaser, reels (texto só nos promocionais). |
| `make_demo_package.py` | Pacote completo de uma experiência a partir do demo de 60 s. |
| `build.py` | Etapas isoladas (audio, timeline, video, fhd, uhd, dome, domefin, stills). |
| `qa_report.py`, `validate_*.py` | Controle de qualidade. |

## Receitas

```bash
cd zion-frequency-studio/pipeline
W=/caminho/para/trabalho              # pasta temporária (fora do git)

# 1) pacote de demonstração de 60 s (qualquer experiência registrada em registry.py)
python3 make_demo_package.py ocean_frequency --work $W --rsize 1280x720 --fps 15

# 2) sessão de 30 min (ou 15/20/45/60: mude --D)
python3 build.py ocean_frequency audio    --D 1800 --work $W --out ../experiences/ocean_frequency
python3 build.py ocean_frequency timeline --D 1800 --work $W --out ../experiences/ocean_frequency
python3 build.py ocean_frequency video    --D 1800 --fps 10 --rsize 960x540 --procs 4 --work $W
python3 build.py ocean_frequency fhd      --D 1800 --fps 10 --work $W --out ../experiences/ocean_frequency

# 3) fulldome experimental (renderização fisheye real + master 4096×4096)
python3 build.py ocean_frequency dome    --D 60 --fps 15 --dsize 1024 --work $W
python3 build.py ocean_frequency domefin --D 60 --fps 15 --work $W

# 4) calibração
python3 calibration.py ../shared_library/calibration 4096

# 5) QA
python3 qa_report.py
```

## Como adicionar uma nova experiência

1. `scene_<x>.py` com `render_frame(cam, t, D)` → `uint8 HxWx3` (use `visual_engine.Camera`; para cúpula respeite `cam.mask`).
2. Entrada em `experiences_cfg.py` (acordes, escala, instrumento, natureza, vibroacústica) + `audio_<slug>.py` de 3 linhas (veja os existentes).
3. Perfil sensorial em `profiles.py` (luz, brisa, aroma, vibração, marcos de cena).
4. Registro em `registry.py`. Pronto: `make_demo_package.py <slug>`.

## Versões de duração (15 / 20 / 45 / 60 min)

Os atos são **proporcionais** à duração (`act_edges`). A fauna/eventos são agendados em função de `D` (sessões longas têm **mais** eventos distintos; não há loop de clipe curto), os acordes mudam a cada `clip(D/24, 11, 78)` s e a densidade de notas escala por ato. `timelines/` traz as timelines válidas de 15/20/30/45/60 min do Oceano; a mídia dessas durações é gerada com os mesmos comandos acima (apenas tempo de CPU).

## Fulldome: o que foi feito

- Projeção **equidistante** (raio ∝ ângulo a partir do zênite; borda = 90° = horizonte), definida em `Camera('fisheye')`.
- O zênite da cúpula é inclinado em relação ao horizonte da cena por `DOME_PITCH` (parâmetro de calibração; depende da cúpula e do posicionamento do público deitado).
- O vídeo é renderizado **em coordenadas angulares** (não é um recorte de vídeo plano) em 1024×1024 e ampliado para o master de 4096×4096 (ver limitações no README).
- Os padrões de calibração são desenhados analiticamente em 4096×4096.

## Segurança sensorial

- Sem flashes: transições de luz ≥ 4 s; análise de luminância em `validate_video.py`.
- `timeline_gen.py`: modo SIMULAÇÃO, tetos de intensidade até validação, comportamento em pausa/interrupção por canal, **nenhum comando de insuflação/ventilação essencial**; `validate_timeline.py` rejeita termos relacionados.
- Aroma e vibração são opcionais, condicionados a opt-in e a validação técnica dos equipamentos; sem alegações médicas.
