# Zion Wellness Retreat | Founders V01 · relatório (29/11/2026)

Só produção criativa. Nada publicado, nenhum anúncio, campanha, público, orçamento, formulário, pixel ou automação alterado. Nenhum arquivo original tocado (cópia independente em `producao/zion-wellness-founders/v01/`).

## Entregas
- `cards/zion-founders-v01-card-01..08.png` (1080×1350, PNG) · `previa.jpg` (sequência completa)
- `src/card-0N.html` + `build.js` = arquivos editáveis (`node build.js` regera tudo)
- `COPY.md` (copy principal, headlines, CTA, regiões)

## Matriz usada
Carrossel C campeão (anúncio `120250620570510016`), lido pelos cards versionados em `docs/ads/inscricao-270/campeao-narrativa/` e pelo `build.js` deles (Playfair Display + Aventa, blocos dourado/verde/oliva/lilás/bege, botão amarelo, lua crescente com estrela, caixas pretas). Não consultei o anúncio ao vivo no Meta.

## Fotos
| Card | Foto | Origem |
|---|---|---|
| 1 | vista aérea das bolhas com piscina (foto enviada; mesmos 730 px do arquivo antigo, ampliada ~1,4×) | `aerea-bolhas-piscina` |
| 2 | bubble com palmeiras e piscina | IMG_1914 |
| 3 | yoga na floresta + imersão fria (fotos novas, ilustrativas) | `yoga-floresta`, `imersao-fria` |
| 4 | cabana com cama | IMG_1908 |
| 5 | arco e piscina | IMG_1907 + IMG_1916 (Florianópolis, sem pessoas) |
| 6 | sauna, ofurô, massagem (fotos novas, rotuladas "Imagem conceitual"); **a vista aérea com piscina parcialmente coberta não veio** | `sauna`, `ofuro`, `massagem-spa` |
| 7 | pôr do sol no bubble | `store/noturna.webp` (**tem pessoa**) |
| 8 | piscina circular na floresta (foto nova, "Imagem ilustrativa") | `piscina-circular-floresta` |

## Pendências
1. **Falta a imagem conceitual aérea** (piscina parcialmente coberta). Quando vier, salve em `fotos-novas/conceito-aerea.jpg` e rode `node build.js`: ela substitui o mosaico do card 6. Para o card 8, `conceito-cta.jpg` (vertical).
2. **Origem e licença das fotos de wellness.** Pela aparência, `sauna`, `ofuro` e `massagem-spa` são geradas por IA; `imersao-fria`, `yoga-floresta`, `massagem-floresta` e `piscina-circular-floresta` parecem de banco de imagem ou terceiros. Estão rotuladas "ilustrativa/conceitual" nos cards, mas Bruno precisa confirmar que pode usá-las em anúncio. O `CLAUDE.md` diz que imagens de terceiros ou de IA não entram no repositório: por isso `fotos-novas/` fica fora do git (`.gitignore`). Os PNGs dos cards contêm essas imagens, então **não fiz push desta rodada**.
3. **Dado do Global Wellness Institute (card 3):** não incluído (não verificado na fonte oficial).
4. **Pessoas nas fotos** (cards 3, 6, 7 e 8): confirmar o uso. Não são apresentadas como clientes ou equipe.
5. **Validação jurídica** antes de publicar.
6. Aprovar a V01 antes de qualquer variação.
