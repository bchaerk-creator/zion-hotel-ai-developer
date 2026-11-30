# 08 · Sistema editorial para redes sociais · Zion Wellness Club (V1, proposta para aprovação)

Logotipo usado: alternativa **A · Família** (recomendada, ainda não aprovada). Trocar a variável `ALT` em `_src/f2_build.py` para testar B a F.

## Conteúdo (conferido com `ls`)
| Pasta (`png/`) | Formato | Qtd |
|---|---|---|
| `feed/` | 1080×1350 | 12 |
| `stories/` | 1080×1920 | 6 |
| `carrosseis/` | 1080×1350 (A: 5 telas, B: 4, C: 5) | 14 |
| `reels-capas/` | 1080×1920 | 3 |
| `campanha-validacao/` | 1080×1350 | 3 |
| `institucionais/` | 1080×1350 | 3 |
| `futuros-membros/` | 1080×1350 | 3 |
| `apresentacao/` | 1920×1080 (2) e 1080×1080 (1) | 3 |

Seis linhas editoriais: Reset e desconexão · Recovery e movimento · Longevidade e hábitos saudáveis · Natureza e arquitetura · Experiências e lifestyle · Comunidade e membros fundadores (2 feeds + 1 story por linha).

## Sistema
- **Fonte editável:** `fonte/*.html` (uma peça por arquivo, fontes locais de `04_TYPOGRAPHY/fonts`, fotos de `05_PHOTOGRAPHY/assets`). Editar o texto no HTML e reexportar com `python3 _src/f2_build.py`.
- **Tipografia:** títulos Cormorant Garamond 500 (itálico para a palavra de apoio), textos Manrope 400, eyebrow Manrope 600 em caixa-alta com 24% de espaçamento.
- **Fundos:** alternar Forest `#243D32`, Off White `#F8F5EE` e Natural Sand `#E7DDCB`. Texto claro sobre Forest, Forest/Charcoal sobre os claros (contraste ≥ 10:1).
- **Layouts:** `top` (foto em cima, painel embaixo), `bottom`, `left`/`right` (meia foto), `arch` (foto no arco, motivo do símbolo), `type` (só tipografia), `story`.
- **Margens:** 64–72 px nas laterais. **Stories e Reels:** conteúdo fora de 250 px no topo e 340 px na base; a foto sangra no topo e o texto fica no painel, acima da zona de interface.
- **Foto e texto:** nenhum texto sobre foto. Texto sempre em painel sólido. Cada peça com foto traz o rótulo no próprio painel: "Imagem conceitual · projeto em desenvolvimento" (imagens do projeto) ou "Foto real · Zion Bubble Glamping" (acervo real).
- **Regras de conteúdo:** sem promessa de cura, tratamento ou longevidade; sem preço; sem dizer que está inaugurado; Sauna Bubble não aparece; sem depoimentos nem números.
- **Origem das fotos:** `conceito-*` e `futuro-*` vêm de `docs/wellness-founders/img/` (imagens conceituais; origem e licença a confirmar por Bruno). `op08` é foto real do acervo da Zion Bubble.
