# Landing page Wellness Founders · proposta estrutural (NÃO publicar; independente das páginas de reservas e hospedagem)
**Headline:** SEJA UM SÓCIO FUNDADOR DO ZION WELLNESS RETREAT EM FLORIANÓPOLIS.
**Subheadline:** Invista no futuro do bem-estar, da natureza e da longevidade.
| # | Seção | Conteúdo (somente texto já aprovado nos cards) | Imagem |
|---|---|---|---|
| 1 | Apresentação da oportunidade | headline + subheadline + botão para o formulário | bolha inteira (aérea) |
| 2 | O novo luxo está na natureza | "O mundo está redescobrindo o valor da saúde, do bem-estar, da longevidade e da qualidade de vida. O verdadeiro luxo é viver melhor." | foto emocional Zion |
| 3 | Mercado de wellness e longevidade | texto do card; **dado do Global Wellness Institute só depois de verificado na fonte oficial** | yoga, imersão fria (ilustrativas) |
| 4 | Credibilidade da operação existente | "A Zion já opera em Florianópolis…" ; só fatos documentados (sem número sem prova) | fotos reais de Florianópolis |
| 5 | Futuro empreendimento | lista das estruturas previstas + "Imagem conceitual. Projeto em desenvolvimento. Sujeito à validação final do projeto e do orçamento." | imagens conceituais (a aérea ainda falta) |
| 6 | Glamping + Wellness | "Diferentes fontes potenciais de receita em um único empreendimento" (sem valores, sem retorno) | duas fotos |
| 7 | Participação societária | "Estamos selecionando empresários e potenciais investidores…" ; **sem valores, rentabilidade, payback, benefícios ou garantias**; mínimo só se o jurídico aprovar | — |
| 8 | Formulário de interesse | mesmos campos do formulário Meta + consentimento LGPD específico; envio → ClickMax (pipeline Wellness) + WhatsApp 98872-9883 | — |
Requisitos: mobile primeiro; sem preço, checkout, plataforma, Clube ou Land Bank; rodapé "Projeto em desenvolvimento."; privacidade; `noindex` até aprovação; UTMs preservadas; sem pixel de Lead antes de aprovação; fotos só com origem/licença confirmadas. **Hospedagem a decidir:** pasta própria em `docs/` (como `/oportunidades`, que exige merge na `main`) ou página no ClickMax. Nada foi publicado.

## Atualização 29/11 (noite, 5) · rascunho de landing produzido (NÃO publicado)
`producao/zion-wellness-founders/landing/index.html`: mesma sequência, fotos e identidade dos cards V02 (hero com a aérea das bubbles; novo luxo; mercado com yoga e imersão fria; glamping + wellness com as 2 fotos de glamping; credibilidade; futuro empreendimento com sauna, ofurô e massagem; participação societária; formulário). Mobile primeiro (390 px sem rolagem lateral, testado com Playwright), `noindex`, formulário **protótipo** (envio desligado). Fotos: `landing/img/` (fora do git; `prep_imagens.py` regera).
**Clareza de investidor:** faixa fixa no topo ("Seja um investidor"), selo "Apresentação reservada a investidores" no hero, "Para investidores" na seção de mercado, "Reservado a investidores" na de sócio e no formulário.
**Mercado:** título "Invista no mercado de experiências, longevidade e bem-estar." **sem** "o que mais cresce no Brasil": nenhuma fonte sustenta o superlativo (CDC art. 37 e CONAR tratam afirmação sem prova como publicidade enganosa; o Meta também reprova). Dado de mercado só com fonte confirmada (campo reservado no HTML).
Pendentes: dado de mercado com fonte; parecer jurídico; onde hospedar; ligar o formulário (ClickMax + WhatsApp); escopo (expansão × operações).
