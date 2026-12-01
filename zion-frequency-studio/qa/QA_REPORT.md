# ZION FREQUENCY STUDIO · Relatório de QA

Gerado por `pipeline/qa_report.py`. Verificação objetiva (ffprobe, análise de luminância/áudio, validador de timeline). **Não substitui revisão visual e escuta humanas.**

## amazon_frequency

| Entregável | Sessão 30 min (pasta da experiência) | Demo 60 s (`demo_60s/`) |
|---|---|---|
| `master_4k.mp4` | — pendente | — |
| `master_fullhd.mp4` | — pendente | ✅ 39.3 MB |
| `fulldome_experimental.mp4` | — pendente | — |
| `music_master.wav` | — pendente | ✅ 17.3 MB |
| `music_instrumental.wav` | — pendente | ✅ 17.3 MB |
| `nature_sounds.wav` | — pendente | ✅ 17.3 MB |
| `sound_effects.wav` | — pendente | ✅ 17.3 MB |
| `vibroacoustic_optional.wav` | — pendente | — |
| `sensory_timeline.json` | ✅ 0.0 MB | ✅ 0.0 MB |
| `cover.jpg` | ✅ 0.4 MB | — |
| `thumbnail.jpg` | ✅ 0.1 MB | — |
| `teaser_60s.mp4` | ✅ 10.3 MB | — |
| `reel_15s.mp4` | ✅ 5.1 MB | — |
| `reel_30s.mp4` | ✅ 9.6 MB | — |
| `storyboard.md` | ✅ 0.0 MB | — |
| `generation_prompts.md` | ✅ 0.0 MB | — |
| `commercial_licenses.md` | ✅ 0.0 MB | — |

### Vídeos (ffprobe + flashes + continuidade)

| Arquivo | Dur. | Resolução | Codec | fps | Flash máx. Δlum/0,1 s | Eventos >10% | Quadros pretos | Áudio |
|---|---|---|---|---|---|---|---|---|
| `demo_60s/master_fullhd.mp4` | 60.0 s | 1920×1080 | h264 High | 30/1 | 0.0112 | 0 | 0/600 | aac |
| `reel_15s.mp4` | 15.0 s | 1080×1920 | h264 High | 30/1 | 0.0115 | 0 | 0/150 | aac |
| `reel_30s.mp4` | 30.0 s | 1080×1920 | h264 High | 30/1 | 0.0108 | 0 | 0/300 | aac |
| `teaser_60s.mp4` | 60.0 s | 1280×720 | h264 High | 30/1 | 0.015 | 0 | 0/600 | aac |

### Áudio (WAV 24-bit / 48 kHz)

| Arquivo | Dur. | Pico dBFS | RMS dBFS | Degrau máx. 1 s (dB)* | Centroide Hz | <60 Hz % | Clipping |
|---|---|---|---|---|---|---|---|
| `demo_60s/music_atmosphere.wav` | 60.0 | -32.42 | -53.59 | 16.6 | 1356 | 0.0 | 0 |
| `demo_60s/music_instrumental.wav` | 60.0 | -9.01 | -30.47 | 17.59 | 315 | 0.01 | 0 |
| `demo_60s/music_master.wav` | 60.0 | -7.9 | -29.32 | 17.11 | 1110 | 0.01 | 0 |
| `demo_60s/nature_sounds.wav` | 60.0 | -16.97 | -37.0 | 14.42 | 4950 | 0.0 | 0 |
| `demo_60s/sound_effects.wav` | 60.0 | -24.59 | -41.56 | 86.71 | 353 | 0.0 | 0 |

\* inclui fade-in/out progressivos nas pontas (variação grande ali é esperada).

- Timeline `amazon_frequency/demo_60s/sensory_timeline.json`: 25 eventos · ✅ válida
- Timeline `amazon_frequency/sensory_timeline.json`: 26 eventos · ✅ válida

## aurora_frequency

| Entregável | Sessão 30 min (pasta da experiência) | Demo 60 s (`demo_60s/`) |
|---|---|---|
| `master_4k.mp4` | — pendente | — |
| `master_fullhd.mp4` | — pendente | ✅ 13.1 MB |
| `fulldome_experimental.mp4` | — pendente | — |
| `music_master.wav` | — pendente | ✅ 17.3 MB |
| `music_instrumental.wav` | — pendente | ✅ 17.3 MB |
| `nature_sounds.wav` | — pendente | ✅ 17.3 MB |
| `sound_effects.wav` | — pendente | ✅ 17.3 MB |
| `vibroacoustic_optional.wav` | — pendente | ✅ 17.3 MB |
| `sensory_timeline.json` | ✅ 0.0 MB | ✅ 0.0 MB |
| `cover.jpg` | ✅ 0.3 MB | — |
| `thumbnail.jpg` | ✅ 0.1 MB | — |
| `teaser_60s.mp4` | ✅ 4.2 MB | — |
| `reel_15s.mp4` | ✅ 2.7 MB | — |
| `reel_30s.mp4` | ✅ 4.8 MB | — |
| `storyboard.md` | ✅ 0.0 MB | — |
| `generation_prompts.md` | ✅ 0.0 MB | — |
| `commercial_licenses.md` | ✅ 0.0 MB | — |

### Vídeos (ffprobe + flashes + continuidade)

| Arquivo | Dur. | Resolução | Codec | fps | Flash máx. Δlum/0,1 s | Eventos >10% | Quadros pretos | Áudio |
|---|---|---|---|---|---|---|---|---|
| `demo_60s/master_fullhd.mp4` | 60.0 s | 1920×1080 | h264 High | 30/1 | 0.0003 | 0 | 0/600 | aac |
| `reel_15s.mp4` | 15.0 s | 1080×1920 | h264 High | 30/1 | 0.0005 | 0 | 0/150 | aac |
| `reel_30s.mp4` | 30.0 s | 1080×1920 | h264 High | 30/1 | 0.0005 | 0 | 0/300 | aac |
| `teaser_60s.mp4` | 60.0 s | 1280×720 | h264 High | 30/1 | 0.0007 | 0 | 0/600 | aac |

### Áudio (WAV 24-bit / 48 kHz)

| Arquivo | Dur. | Pico dBFS | RMS dBFS | Degrau máx. 1 s (dB)* | Centroide Hz | <60 Hz % | Clipping |
|---|---|---|---|---|---|---|---|
| `demo_60s/music_atmosphere.wav` | 60.0 | -22.0 | -41.98 | 18.14 | 1186 | 0.0 | 0 |
| `demo_60s/music_instrumental.wav` | 60.0 | -12.64 | -30.21 | 15.37 | 435 | 0.14 | 0 |
| `demo_60s/music_master.wav` | 60.0 | -10.46 | -27.89 | 19.02 | 484 | 4.29 | 0 |
| `demo_60s/nature_sounds.wav` | 60.0 | -20.2 | -40.07 | 16.24 | 795 | 0.09 | 0 |
| `demo_60s/sound_effects.wav` | 60.0 | -18.59 | -33.64 | 23.89 | 477 | 0.0 | 0 |
| `demo_60s/vibroacoustic_optional.wav` | 60.0 | -6.0 | -17.57 | 72.08 | 48 | 89.47 | 0 |

\* inclui fade-in/out progressivos nas pontas (variação grande ali é esperada).

- Timeline `aurora_frequency/demo_60s/sensory_timeline.json`: 23 eventos · ✅ válida
- Timeline `aurora_frequency/sensory_timeline.json`: 26 eventos · ✅ válida

## deep_relax

| Entregável | Sessão 30 min (pasta da experiência) | Demo 60 s (`demo_60s/`) |
|---|---|---|
| `master_4k.mp4` | — pendente | — |
| `master_fullhd.mp4` | — pendente | ✅ 18.4 MB |
| `fulldome_experimental.mp4` | — pendente | — |
| `music_master.wav` | — pendente | ✅ 17.3 MB |
| `music_instrumental.wav` | — pendente | ✅ 17.3 MB |
| `nature_sounds.wav` | — pendente | ✅ 17.3 MB |
| `sound_effects.wav` | — pendente | ✅ 17.3 MB |
| `vibroacoustic_optional.wav` | — pendente | ✅ 17.3 MB |
| `sensory_timeline.json` | ✅ 0.0 MB | ✅ 0.0 MB |
| `cover.jpg` | ✅ 0.3 MB | — |
| `thumbnail.jpg` | ✅ 0.1 MB | — |
| `teaser_60s.mp4` | ✅ 4.8 MB | — |
| `reel_15s.mp4` | ✅ 3.1 MB | — |
| `reel_30s.mp4` | ✅ 5.7 MB | — |
| `storyboard.md` | ✅ 0.0 MB | — |
| `generation_prompts.md` | ✅ 0.0 MB | — |
| `commercial_licenses.md` | ✅ 0.0 MB | — |

### Vídeos (ffprobe + flashes + continuidade)

| Arquivo | Dur. | Resolução | Codec | fps | Flash máx. Δlum/0,1 s | Eventos >10% | Quadros pretos | Áudio |
|---|---|---|---|---|---|---|---|---|
| `demo_60s/master_fullhd.mp4` | 60.0 s | 1920×1080 | h264 High | 30/1 | 0.0023 | 0 | 0/600 | aac |
| `reel_15s.mp4` | 15.0 s | 1080×1920 | h264 High | 30/1 | 0.0182 | 0 | 0/150 | aac |
| `reel_30s.mp4` | 30.0 s | 1080×1920 | h264 High | 30/1 | 0.0148 | 0 | 0/300 | aac |
| `teaser_60s.mp4` | 60.0 s | 1280×720 | h264 High | 30/1 | 0.0234 | 0 | 0/600 | aac |

### Áudio (WAV 24-bit / 48 kHz)

| Arquivo | Dur. | Pico dBFS | RMS dBFS | Degrau máx. 1 s (dB)* | Centroide Hz | <60 Hz % | Clipping |
|---|---|---|---|---|---|---|---|
| `demo_60s/music_atmosphere.wav` | 60.0 | -24.23 | -43.28 | 18.15 | 1180 | 0.0 | 0 |
| `demo_60s/music_instrumental.wav` | 60.0 | -10.45 | -28.94 | 16.71 | 485 | 0.13 | 0 |
| `demo_60s/music_master.wav` | 60.0 | -9.48 | -28.08 | 13.42 | 508 | 1.76 | 0 |
| `demo_60s/nature_sounds.wav` | 60.0 | -29.9 | -49.92 | 16.58 | 708 | 0.1 | 0 |
| `demo_60s/sound_effects.wav` | 60.0 | -18.12 | -37.54 | 23.96 | 599 | 0.0 | 0 |
| `demo_60s/vibroacoustic_optional.wav` | 60.0 | -6.0 | -18.87 | 72.98 | 64 | 68.94 | 0 |

\* inclui fade-in/out progressivos nas pontas (variação grande ali é esperada).

- Timeline `deep_relax/demo_60s/sensory_timeline.json`: 27 eventos · ✅ válida
- Timeline `deep_relax/sensory_timeline.json`: 29 eventos · ✅ válida

## forest_frequency

| Entregável | Sessão 30 min (pasta da experiência) | Demo 60 s (`demo_60s/`) |
|---|---|---|
| `master_4k.mp4` | — pendente | — |
| `master_fullhd.mp4` | — pendente | ✅ 40.2 MB |
| `fulldome_experimental.mp4` | — pendente | — |
| `music_master.wav` | — pendente | ✅ 17.3 MB |
| `music_instrumental.wav` | — pendente | ✅ 17.3 MB |
| `nature_sounds.wav` | — pendente | ✅ 17.3 MB |
| `sound_effects.wav` | — pendente | ✅ 17.3 MB |
| `vibroacoustic_optional.wav` | — pendente | ✅ 17.3 MB |
| `sensory_timeline.json` | ✅ 0.0 MB | ✅ 0.0 MB |
| `cover.jpg` | ✅ 0.4 MB | — |
| `thumbnail.jpg` | ✅ 0.1 MB | — |
| `teaser_60s.mp4` | ✅ 11.8 MB | — |
| `reel_15s.mp4` | ✅ 4.6 MB | — |
| `reel_30s.mp4` | ✅ 9.3 MB | — |
| `storyboard.md` | ✅ 0.0 MB | — |
| `generation_prompts.md` | ✅ 0.0 MB | — |
| `commercial_licenses.md` | ✅ 0.0 MB | — |

### Vídeos (ffprobe + flashes + continuidade)

| Arquivo | Dur. | Resolução | Codec | fps | Flash máx. Δlum/0,1 s | Eventos >10% | Quadros pretos | Áudio |
|---|---|---|---|---|---|---|---|---|
| `demo_60s/master_fullhd.mp4` | 60.0 s | 1920×1080 | h264 High | 30/1 | 0.0357 | 0 | 0/600 | aac |
| `reel_15s.mp4` | 15.0 s | 1080×1920 | h264 High | 30/1 | 0.0095 | 0 | 0/150 | aac |
| `reel_30s.mp4` | 30.0 s | 1080×1920 | h264 High | 30/1 | 0.0115 | 0 | 0/300 | aac |
| `teaser_60s.mp4` | 60.0 s | 1280×720 | h264 High | 30/1 | 0.0348 | 0 | 0/600 | aac |

### Áudio (WAV 24-bit / 48 kHz)

| Arquivo | Dur. | Pico dBFS | RMS dBFS | Degrau máx. 1 s (dB)* | Centroide Hz | <60 Hz % | Clipping |
|---|---|---|---|---|---|---|---|
| `demo_60s/music_atmosphere.wav` | 60.0 | -31.99 | -51.73 | 18.22 | 1263 | 0.0 | 0 |
| `demo_60s/music_instrumental.wav` | 60.0 | -10.54 | -29.71 | 16.55 | 508 | 0.04 | 0 |
| `demo_60s/music_master.wav` | 60.0 | -8.79 | -28.74 | 13.69 | 870 | 2.21 | 0 |
| `demo_60s/nature_sounds.wav` | 60.0 | -16.97 | -38.24 | 19.5 | 3765 | 0.0 | 0 |
| `demo_60s/sound_effects.wav` | 60.0 | -22.0 | -41.09 | 23.97 | 606 | 0.0 | 0 |
| `demo_60s/vibroacoustic_optional.wav` | 60.0 | -6.0 | -17.96 | 74.43 | 61 | 75.98 | 0 |

\* inclui fade-in/out progressivos nas pontas (variação grande ali é esperada).

- Timeline `forest_frequency/demo_60s/sensory_timeline.json`: 30 eventos · ✅ válida
- Timeline `forest_frequency/sensory_timeline.json`: 33 eventos · ✅ válida

## ocean_frequency

| Entregável | Sessão 30 min (pasta da experiência) | Demo 60 s (`demo_60s/`) |
|---|---|---|
| `master_4k.mp4` | — pendente | ✅ 106.8 MB |
| `master_fullhd.mp4` | ✅ 434.1 MB | ✅ 35.7 MB |
| `fulldome_experimental.mp4` | — pendente | ✅ 100.0 MB |
| `music_master.wav` | ✅ 518.4 MB | ✅ 17.3 MB |
| `music_instrumental.wav` | ✅ 518.4 MB | ✅ 17.3 MB |
| `nature_sounds.wav` | ✅ 518.4 MB | ✅ 17.3 MB |
| `sound_effects.wav` | ✅ 518.4 MB | ✅ 17.3 MB |
| `vibroacoustic_optional.wav` | ✅ 518.4 MB | ✅ 17.3 MB |
| `sensory_timeline.json` | ✅ 0.0 MB | ✅ 0.0 MB |
| `cover.jpg` | ✅ 0.4 MB | — |
| `thumbnail.jpg` | ✅ 0.1 MB | — |
| `teaser_60s.mp4` | ✅ 7.2 MB | — |
| `reel_15s.mp4` | ✅ 4.0 MB | — |
| `reel_30s.mp4` | ✅ 8.5 MB | — |
| `storyboard.md` | ✅ 0.0 MB | — |
| `generation_prompts.md` | ✅ 0.0 MB | — |
| `commercial_licenses.md` | ✅ 0.0 MB | — |

### Vídeos (ffprobe + flashes + continuidade)

| Arquivo | Dur. | Resolução | Codec | fps | Flash máx. Δlum/0,1 s | Eventos >10% | Quadros pretos | Áudio |
|---|---|---|---|---|---|---|---|---|
| `demo_60s/fulldome_experimental.mp4` | 60.0 s | 4096×4096 | h264 High | 30/1 | 0.0215 | 0 | 0/600 | aac |
| `demo_60s/master_4k.mp4` | 60.0 s | 3840×2160 | h264 High | 30/1 | 0.064 | 0 | 0/600 | aac |
| `demo_60s/master_fullhd.mp4` | 60.0 s | 1920×1080 | h264 High | 30/1 | 0.0642 | 0 | 0/600 | aac |
| `institutional.mp4` | 49.5 s | 1920×1080 | h264 High 4:4:4 Predictive | 30/1 | 0.0065 | 0 | 0/495 | aac |
| `master_fullhd.mp4` | 1800.0 s | 1920×1080 | h264 High | 30/1 | 0.0047 | 0 | 0/18000 | aac |
| `reel_15s.mp4` | 15.0 s | 1080×1920 | h264 High | 30/1 | 0.0061 | 0 | 0/150 | aac |
| `reel_30s.mp4` | 30.0 s | 1080×1920 | h264 High | 30/1 | 0.0116 | 0 | 0/300 | aac |
| `teaser_60s.mp4` | 60.0 s | 1280×720 | h264 High | 30/1 | 0.0635 | 0 | 0/600 | aac |

### Áudio (WAV 24-bit / 48 kHz)

| Arquivo | Dur. | Pico dBFS | RMS dBFS | Degrau máx. 1 s (dB)* | Centroide Hz | <60 Hz % | Clipping |
|---|---|---|---|---|---|---|---|
| `demo_60s/music_atmosphere.wav` | 60.0 | -18.35 | -40.08 | 16.32 | 735 | 0.07 | 0 |
| `demo_60s/music_instrumental.wav` | 60.0 | -12.95 | -31.72 | 16.62 | 467 | 0.14 | 0 |
| `demo_60s/music_master.wav` | 60.0 | -7.2 | -28.68 | 13.81 | 651 | 4.8 | 0 |
| `demo_60s/nature_sounds.wav` | 60.0 | -15.13 | -38.56 | 15.28 | 2329 | 1.45 | 0 |
| `demo_60s/sound_effects.wav` | 60.0 | -8.47 | -34.34 | 50.66 | 455 | 0.01 | 0 |
| `demo_60s/vibroacoustic_optional.wav` | 60.0 | -6.0 | -17.08 | 77.73 | 60 | 78.53 | 0 |
| `music_atmosphere.wav` | 1800.0 | -15.02 | -38.27 | 16.47 | 723 | 0.07 | 0 |
| `music_instrumental.wav` | 1800.0 | -10.96 | -30.63 | 16.73 | 391 | 0.17 | 0 |
| `music_master.wav` | 1800.0 | -3.72 | -28.44 | 16.69 | 690 | 7.25 | 0 |
| `nature_sounds.wav` | 1800.0 | -13.52 | -36.54 | 16.54 | 2290 | 1.24 | 0 |
| `sound_effects.wav` | 1800.0 | -4.96 | -41.04 | 84.99 | 380 | 0.01 | 0 |
| `vibroacoustic_optional.wav` | 1800.0 | -6.0 | -16.86 | 20.6 | 52 | 83.32 | 0 |

\* inclui fade-in/out progressivos nas pontas (variação grande ali é esperada).

- Timeline `ocean_frequency/demo_60s/sensory_timeline.json`: 41 eventos · ✅ válida
- Timeline `ocean_frequency/sensory_timeline.json`: 54 eventos · ✅ válida
- Timeline `ocean_frequency/timelines/sensory_timeline_15min.json`: 49 eventos · ✅ válida
- Timeline `ocean_frequency/timelines/sensory_timeline_20min.json`: 50 eventos · ✅ válida
- Timeline `ocean_frequency/timelines/sensory_timeline_30min.json`: 54 eventos · ✅ válida
- Timeline `ocean_frequency/timelines/sensory_timeline_45min.json`: 59 eventos · ✅ válida
- Timeline `ocean_frequency/timelines/sensory_timeline_60min.json`: 64 eventos · ✅ válida

## pure_frequency

| Entregável | Sessão 30 min (pasta da experiência) | Demo 60 s (`demo_60s/`) |
|---|---|---|
| `master_4k.mp4` | — pendente | — |
| `master_fullhd.mp4` | — pendente | ✅ 19.1 MB |
| `fulldome_experimental.mp4` | — pendente | — |
| `music_master.wav` | — pendente | ✅ 17.3 MB |
| `music_instrumental.wav` | — pendente | ✅ 17.3 MB |
| `nature_sounds.wav` | — pendente | — |
| `sound_effects.wav` | — pendente | ✅ 17.3 MB |
| `vibroacoustic_optional.wav` | — pendente | ✅ 17.3 MB |
| `sensory_timeline.json` | ✅ 0.0 MB | ✅ 0.0 MB |
| `cover.jpg` | ✅ 0.4 MB | — |
| `thumbnail.jpg` | ✅ 0.1 MB | — |
| `teaser_60s.mp4` | ✅ 5.7 MB | — |
| `reel_15s.mp4` | ✅ 3.4 MB | — |
| `reel_30s.mp4` | ✅ 6.5 MB | — |
| `storyboard.md` | ✅ 0.0 MB | — |
| `generation_prompts.md` | ✅ 0.0 MB | — |
| `commercial_licenses.md` | ✅ 0.0 MB | — |

### Vídeos (ffprobe + flashes + continuidade)

| Arquivo | Dur. | Resolução | Codec | fps | Flash máx. Δlum/0,1 s | Eventos >10% | Quadros pretos | Áudio |
|---|---|---|---|---|---|---|---|---|
| `demo_60s/master_fullhd.mp4` | 60.0 s | 1920×1080 | h264 High | 30/1 | 0.0013 | 0 | 0/600 | aac |
| `reel_15s.mp4` | 15.0 s | 1080×1920 | h264 High | 30/1 | 0.0031 | 0 | 0/150 | aac |
| `reel_30s.mp4` | 30.0 s | 1080×1920 | h264 High | 30/1 | 0.0042 | 0 | 0/300 | aac |
| `teaser_60s.mp4` | 60.0 s | 1280×720 | h264 High | 30/1 | 0.0015 | 0 | 0/600 | aac |

### Áudio (WAV 24-bit / 48 kHz)

| Arquivo | Dur. | Pico dBFS | RMS dBFS | Degrau máx. 1 s (dB)* | Centroide Hz | <60 Hz % | Clipping |
|---|---|---|---|---|---|---|---|
| `demo_60s/music_atmosphere.wav` | 60.0 | -25.89 | -45.45 | 18.09 | 1184 | 0.0 | 0 |
| `demo_60s/music_instrumental.wav` | 60.0 | -9.89 | -29.05 | 22.71 | 699 | 0.03 | 0 |
| `demo_60s/music_master.wav` | 60.0 | -10.04 | -28.71 | 17.32 | 690 | 2.33 | 0 |
| `demo_60s/sound_effects.wav` | 60.0 | -23.26 | -42.42 | 16.04 | 629 | 0.0 | 0 |
| `demo_60s/vibroacoustic_optional.wav` | 60.0 | -6.0 | -18.12 | 74.37 | 58 | 85.28 | 0 |

\* inclui fade-in/out progressivos nas pontas (variação grande ali é esperada).

- Timeline `pure_frequency/demo_60s/sensory_timeline.json`: 20 eventos · ✅ válida
- Timeline `pure_frequency/sensory_timeline.json`: 40 eventos · ✅ válida

## universe_frequency

| Entregável | Sessão 30 min (pasta da experiência) | Demo 60 s (`demo_60s/`) |
|---|---|---|
| `master_4k.mp4` | — pendente | — |
| `master_fullhd.mp4` | — pendente | ✅ 9.9 MB |
| `fulldome_experimental.mp4` | — pendente | — |
| `music_master.wav` | — pendente | ✅ 17.3 MB |
| `music_instrumental.wav` | — pendente | ✅ 17.3 MB |
| `nature_sounds.wav` | — pendente | — |
| `sound_effects.wav` | — pendente | ✅ 17.3 MB |
| `vibroacoustic_optional.wav` | — pendente | ✅ 17.3 MB |
| `sensory_timeline.json` | ✅ 0.0 MB | ✅ 0.0 MB |
| `cover.jpg` | ✅ 0.3 MB | — |
| `thumbnail.jpg` | ✅ 0.1 MB | — |
| `teaser_60s.mp4` | ✅ 3.6 MB | — |
| `reel_15s.mp4` | ✅ 1.9 MB | — |
| `reel_30s.mp4` | ✅ 3.4 MB | — |
| `storyboard.md` | ✅ 0.0 MB | — |
| `generation_prompts.md` | ✅ 0.0 MB | — |
| `commercial_licenses.md` | ✅ 0.0 MB | — |

### Vídeos (ffprobe + flashes + continuidade)

| Arquivo | Dur. | Resolução | Codec | fps | Flash máx. Δlum/0,1 s | Eventos >10% | Quadros pretos | Áudio |
|---|---|---|---|---|---|---|---|---|
| `demo_60s/master_fullhd.mp4` | 60.0 s | 1920×1080 | h264 High | 30/1 | 0.0006 | 0 | 0/600 | aac |
| `reel_15s.mp4` | 15.0 s | 1080×1920 | h264 High | 30/1 | 0.0007 | 0 | 0/150 | aac |
| `reel_30s.mp4` | 30.0 s | 1080×1920 | h264 High | 30/1 | 0.0006 | 0 | 0/300 | aac |
| `teaser_60s.mp4` | 60.0 s | 1280×720 | h264 High | 30/1 | 0.0006 | 0 | 0/600 | aac |

### Áudio (WAV 24-bit / 48 kHz)

| Arquivo | Dur. | Pico dBFS | RMS dBFS | Degrau máx. 1 s (dB)* | Centroide Hz | <60 Hz % | Clipping |
|---|---|---|---|---|---|---|---|
| `demo_60s/music_atmosphere.wav` | 60.0 | -24.75 | -44.06 | 14.7 | 1104 | 0.0 | 0 |
| `demo_60s/music_instrumental.wav` | 60.0 | -10.34 | -29.32 | 15.38 | 354 | 0.05 | 0 |
| `demo_60s/music_master.wav` | 60.0 | -9.83 | -28.62 | 15.9 | 380 | 2.38 | 0 |
| `demo_60s/sound_effects.wav` | 60.0 | -21.18 | -38.94 | 27.92 | 481 | 0.0 | 0 |
| `demo_60s/vibroacoustic_optional.wav` | 60.0 | -6.0 | -18.3 | 72.06 | 48 | 88.38 | 0 |

\* inclui fade-in/out progressivos nas pontas (variação grande ali é esperada).

- Timeline `universe_frequency/demo_60s/sensory_timeline.json`: 28 eventos · ✅ válida
- Timeline `universe_frequency/sensory_timeline.json`: 31 eventos · ✅ válida

## zen_frequency

| Entregável | Sessão 30 min (pasta da experiência) | Demo 60 s (`demo_60s/`) |
|---|---|---|
| `master_4k.mp4` | — pendente | — |
| `master_fullhd.mp4` | — pendente | ✅ 39.3 MB |
| `fulldome_experimental.mp4` | — pendente | — |
| `music_master.wav` | — pendente | ✅ 17.3 MB |
| `music_instrumental.wav` | — pendente | ✅ 17.3 MB |
| `nature_sounds.wav` | — pendente | ✅ 17.3 MB |
| `sound_effects.wav` | — pendente | ✅ 17.3 MB |
| `vibroacoustic_optional.wav` | — pendente | — |
| `sensory_timeline.json` | ✅ 0.0 MB | ✅ 0.0 MB |
| `cover.jpg` | ✅ 0.4 MB | — |
| `thumbnail.jpg` | ✅ 0.2 MB | — |
| `teaser_60s.mp4` | ✅ 10.1 MB | — |
| `reel_15s.mp4` | ✅ 3.6 MB | — |
| `reel_30s.mp4` | ✅ 7.2 MB | — |
| `storyboard.md` | ✅ 0.0 MB | — |
| `generation_prompts.md` | ✅ 0.0 MB | — |
| `commercial_licenses.md` | ✅ 0.0 MB | — |

### Vídeos (ffprobe + flashes + continuidade)

| Arquivo | Dur. | Resolução | Codec | fps | Flash máx. Δlum/0,1 s | Eventos >10% | Quadros pretos | Áudio |
|---|---|---|---|---|---|---|---|---|
| `demo_60s/master_fullhd.mp4` | 60.0 s | 1920×1080 | h264 High | 30/1 | 0.018 | 0 | 0/600 | aac |
| `reel_15s.mp4` | 15.0 s | 1080×1920 | h264 High | 30/1 | 0.0259 | 0 | 0/150 | aac |
| `reel_30s.mp4` | 30.0 s | 1080×1920 | h264 High | 30/1 | 0.0215 | 0 | 0/300 | aac |
| `teaser_60s.mp4` | 60.0 s | 1280×720 | h264 High | 30/1 | 0.0217 | 0 | 0/600 | aac |

### Áudio (WAV 24-bit / 48 kHz)

| Arquivo | Dur. | Pico dBFS | RMS dBFS | Degrau máx. 1 s (dB)* | Centroide Hz | <60 Hz % | Clipping |
|---|---|---|---|---|---|---|---|
| `demo_60s/music_atmosphere.wav` | 60.0 | -29.46 | -49.87 | 15.99 | 1227 | 0.0 | 0 |
| `demo_60s/music_instrumental.wav` | 60.0 | -9.11 | -29.43 | 15.41 | 404 | 0.1 | 0 |
| `demo_60s/music_master.wav` | 60.0 | -9.09 | -28.69 | 13.52 | 541 | 0.08 | 0 |
| `demo_60s/nature_sounds.wav` | 60.0 | -21.28 | -41.08 | 13.63 | 2343 | 0.01 | 0 |
| `demo_60s/sound_effects.wav` | 60.0 | -19.77 | -39.33 | 16.17 | 611 | 0.0 | 0 |

\* inclui fade-in/out progressivos nas pontas (variação grande ali é esperada).

- Timeline `zen_frequency/demo_60s/sensory_timeline.json`: 23 eventos · ✅ válida
- Timeline `zen_frequency/sensory_timeline.json`: 25 eventos · ✅ válida


## Sincronização áudio × vídeo (Ocean)

`pipeline/sync_check.py`: o som de imersão é agendado no centro da dissolução visual acima↔abaixo d'água (y = −0,185 m), derivado da mesma função de jornada que move a câmera; o início do respingo foi **medido no WAV**.

| Sessão | Centro visual (modelo) | Respingo agendado | Respingo medido no áudio | Diferença |
|---|---|---|---|---|
| demo_60s | 11.55 s | 11.15 s | 11.99 s | 0.44 s |
| sessao_30min | 345.4 s | 345.0 s | 345.5 s | 0.1 s |

O centro visual também foi conferido por inspeção de quadros do vídeo de 30 min (330–366 s). Limitação: a sincronização do restante (bolhas, canto de baleia, tartaruga) é por construção (mesmo agendamento do vídeo), sem medição independente.

## Arquivos silenciosos removidos

Camadas que não existem por design (natureza em Universe e Pure; vibroacústica em Amazon e Zen) **não foram entregues como arquivo** (geravam silêncio digital).
