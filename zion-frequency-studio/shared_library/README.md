# Biblioteca compartilhada

Todo material é **original, gerado por código** deste repositório (sem samples, sem bancos de imagem/som, sem IA generativa).

- `textures/`: ruído tileável 1/f (PNG 8 bits) usado nas cenas (ondas, nuvens, areia, fluido, raios, cáusticas).
- `sounds/`: sons reutilizáveis em FLAC 24 bit/48 kHz (sem perdas) (canto de baleia sintético, sinos, piano macio, flauta, pluck, cordas, bolhas, respingo, chuva, ondas, submerso, floresta).
- `palettes/paletas.json`: paleta Zion e paletas das experiências.
- `compositions/composicoes.json`: acordes, sequências e escalas de cada experiência (MIDI).
- Ambientes 3D: as cenas são **procedurais em código** (`pipeline/scene_*.py`), não malhas exportadas.
- `fonts/`: Cormorant e Aventa convertidas de `docs/assets/fonts` para TTF (só para materiais promocionais).
- `calibration/`: vídeos de calibração (planos e fulldome).
