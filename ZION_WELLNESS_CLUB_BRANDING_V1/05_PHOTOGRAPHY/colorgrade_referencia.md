# Color grade de referência

Valores de **ponto de partida** (ajustar por foto, nunca aplicar em lote às cegas):

| Parâmetro | Valor |
|---|---|
| Temperatura | +150 a +300 K em relação ao neutro (quente leve); noturnas 2200–2700 K preservadas |
| Tom (tint) | 0 a −3 (levemente esverdeado) |
| Sombras | direção Forest Green `#243D32`, ~10% de mistura; preto nunca totalmente chapado |
| Altas luzes | direção Natural Sand `#E7DDCB`, ~8%; sem estourar o branco |
| Saturação global | −10% a −15% (verdes −15%, laranjas/madeira −5%); azul de piscina/céu −20% |
| Contraste | suave, curva em "S" curta; clareza 0 a +5 |
| Grão | leve (opcional, só em vídeo/peças editoriais) |

Aplicado em `colorgrade_antes_depois.png` (op08 e store-hero, fotos reais) por script simples em PIL (`_src/f4_moodboards.py`): mistura de sombras e altas luzes, canal azul −3%, saturação ×0,88. É um ajuste de **referência visual**, não um preset de produção.
