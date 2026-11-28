# CLAUDE.md · Máquina de produtos Zion Hotel Academy

Regras fixas para toda sessão neste repositório. Responsável: Bruno Chaerk · Zion Hotel Group International.
O prompt de cada produto só precisa dizer o que muda: produto, público, dor, preço, formato e autorizações.

## 0. Antes de começar
- Leia `docs/MAPA_DAS_SESSOES.md`: o que cada sessão do Claude Code já fez, onde está e qual é a fonte da verdade de cada tema. Ao terminar uma entrega, atualize a sua linha no mapa.
- **Zion Collection R$ 47 e Zion Investors:** antes de mexer em campanhas, formulários, fluxos, a Bela, modelos de WhatsApp, rotinas ou páginas, leia `producao/zion-collection/CONTROLE_OPERACIONAL_ZC.md` (documento mestre) e atualize a linha correspondente.

## 1. Regras inegociáveis
- **Autorização permanente de Bruno (06/11/2026), sem pedir "aprovado" a cada produto:**
  - produzir os produtos do catálogo, um por vez, e criar produto, oferta e página no ClickMax;
  - enviar a oferta para aprovação assim que `offers_get_incomplete_reason` voltar vazio;
  - publicar a página de vendas quando a oferta estiver **ativa** (aprovada), para ninguém cair num checkout que não vende;
  - usar nas copies que a sequência ou os scripts "partem da rotina usada nas unidades da Zion" (quando for verdade para o produto).
  - **Continua exigindo "aprovado" de Bruno:** gastar com anúncio, disparar mensagens para leads, ativar automações, mexer em qualquer coisa que já existe.
  - **Teto de anúncio (decisão de Bruno, 25/11/2026): Fase 1 · somente venda fria da Mini Mentoria de Estruturação Zion (R$ 47), até R$ 30 por dia e R$ 420 em 14 dias**, na conta de anúncios que Bruno confirmar. **Fora disso o teto continua R$ 0** (captação, venda quente, WhatsApp, outros produtos, outras contas, aumento de orçamento e prorrogação). Campanhas e anúncios nascem sempre pausados; ativar, aumentar orçamento ou religar só com "aprovado" de Bruno. Não tocar nas campanhas da Zion Bubble.
  - Depois de cada publicação ou envio, registrar no `OFERTA.md` e no resumo da sessão.
- **Não mexa no que já existe:** produtos, páginas, funis, automações, checkouts, Land Bank, Zion Collection, integrações com Asaas, o site institucional (`docs/`) e o Clube. Crie tudo novo e separado.
- **Sem invenção:** nada de números de mercado, depoimentos, resultados, garantias, preço "de" falso, bônus ou urgência falsa. Exemplos sempre marcados como "dados fictícios".
- **Sem promessa** de reservas, ocupação, renda, investimento ou valorização. Use a promessa "Aprenda o passo a passo para ...". Diferencie o tempo para começar a usar do resultado externo.
- **Teste de verdade** antes de dizer que funciona, e mostre o resultado. Nunca diga que testou sem ter executado.
- **Dados pessoais e credenciais:** não peça senha nem credencial no chat e não colete dados desnecessários.

## 2. Identidade Zion
- **Cores:** preto `#040605`, verde musgo `#1B2117`, creme `#FEF5F0`, areia `#DED6BF`, terra `#8B714E`, dourado champanhe `#C9B37E`.
- **Fontes:** Cormorant (títulos) e Aventa (texto) em `docs/assets/fonts/`. No ClickMax, use Cormorant Garamond e Jost (Google Fonts).
- **Logo oficial:** `docs/brand/zion-logo-claro.png` (fundo escuro) e `zion-logo-escuro.png` (fundo claro). Não crie outro logo.
- **Fotos reais da Zion Bubble Glamping** (Urubici e Florianópolis): `docs/assets/operacoes/op01..op14.webp` e `docs/assets/store/`. Também ficam públicas em `https://bchaerk-creator.github.io/zion-hotel-ai-developer/<caminho a partir de docs/>`. Não apresente pessoas como clientes ou equipe da Zion sem autorização. Nunca use imagem gerada como foto real.
- **Texto:** português brasileiro simples, voz "nós", pouco texto por tela, botões claros. Pense primeiro no celular.

## 3. ClickMax (ids reais)
- Workspace: `e87e8ba9-37cf-4c54-9a97-3e4e1b01827a` (Bruno's Workspace).
- Projeto para todos os infoprodutos: **Infoprodutos Zion** `8d1152a4-4490-4666-bcb5-582b75c82660`, endereço `infoprodutos-zion.clickmax.space`.
- Padrão de oferta:
  - pagamento único, Pix e cartão à vista, sem boleto e sem recorrência;
  - `softDescriptor` `ZIONACADEMY`;
  - `supportPhone` `+55 48 6137-1061`;
  - e-mail de suporte da conta;
  - reembolso em 7 dias, como prevê o Código de Defesa do Consumidor.
- Carregue a skill do ClickMax antes de usar as ferramentas, e confira a conta de vendedor com `sellers_status`.
  - Status em 10/11/2026: vendedor em análise, mas `offers_get_incomplete_reason` voltou vazio para todas as ofertas; 17, 11, 13, 14, 29, 18 e 20 enviadas para aprovação (status `pending`). As ofertas criadas antes de 10/11 voltaram com erro de sincronização do gateway ("Token inválido ou ausente"); a 20, criada já com o gateway, não. em 11/11 as sete foram aprovadas (`canSell` true; vendedor ainda `pending`); página da 20 publicada, as demais seguram até o erro de sincronização ser resolvido; 30 aprovada e página publicada em 12/11; 15 aprovada e página publicada em 13/11; 19 aprovada e página publicada em 14/11; 12 aprovada e página publicada em 15/11; 22 aprovada e página publicada em 16/11; 23 aprovada e página publicada em 17/11; 16 aprovada e página publicada em 18/11; 28 aprovada e página publicada em 19/11; 10 aprovada e página publicada em 20/11; 24 aprovada e página publicada em 21/11; em 25/11, 13 ainda com o erro de sincronização; em 24/11, 11 ainda com o erro de sincronização; em 23/11, 17 ainda com o erro de sincronização; em 22/11, 18 ainda com o erro de sincronização; em 21/11, 29 ainda com o erro de sincronização; em 20/11, 14 ainda com o erro de sincronização; em 19/11, 13 ainda com o erro de sincronização; em 18/11, 29 ainda com o erro de sincronização; em 17/11, 14 ainda com o erro de sincronização; em 16/11, 18 ainda com o erro de sincronização; em 15/11, 29 ainda com o erro de sincronização; em 14/11, 17 e 11 ainda com o erro de sincronização; em 13/11, 13, 14, 29 e 18 conferidas e ainda com o erro de sincronização. Conta bancária aprovada e sem motivo de recusa (em 07/11 havia pedido de Contrato Social/MEI e Cartão CNPJ).
  - **Mini Mentoria `0c71eeba…` (25/11):** o `offers_update` (M76) tirou a oferta de `approved` e gerou erro de sincronização do gateway ("Esta oferta não pertence ao produto especificado"); revertido o texto e reenviada para aprovação (status `pending`, aguardando a pessoa do ClickMax). Não repetir `offers_update` em oferta aprovada sem avisar Bruno; B v3 não publicada até a oferta voltar a `approved`.
  - **Atenção (26/11):** `pages_update` e `pages_update_config` PUBLICAM sozinhas a página (a B v3 `e0933e71…` foi ao ar em 25/11 22:06Z ao trocar título e nome, sem `pages_publish`; despublicada em 26/11). Depois de qualquer edição de metadados de página, conferir `lastPublishedAt` e, se preciso, `pages_unpublish`.
  - **Oferta Club `668391e7…` (26/11):** `offers_update` só da descrição (nome intacto) manteve `approved` e sem erro; na Mini Mentoria, a troca de nome na oferta principal derrubou a aprovação. Em oferta aprovada, mudar só a descrição.
  - Com o vendedor pendente, nenhum checkout vende.
- Página de vendas: `pages_generation_context_get` → `pages_validate_html` → `pages_import_html_draft`, com o `offerId`.
  - Marque `data-cx-section` (hero, problem, solution, offer, cta, faq, social-proof), `data-cx-cta` nos botões e `<div data-cx-checkout></div>`.
  - O ClickMax pinta todo `<span>` de cinza: dê cor explícita aos spans da página.
- Entrega:
  - **área de membros**: `portals_*`, `classroom_*`, `content_*`, `lesson_*` e `offers_add_membership_delivery`;
  - **link**: `offers_add_link_delivery`;
  - **arquivo**: `offers_add_file_delivery` com URL pública, ou Bruno sobe em Produtos → oferta → "Cadastrar E-Books, PDFs ou Arquivos Digitais".
- Hospedagem dos entregáveis: no site, em `docs/p/adbc67069af26ae0/<produto>/` (endereço longo, com `noindex` e `Disallow: /p/` no robots.txt). URL pública: `https://bchaerk-creator.github.io/zion-hotel-ai-developer/p/adbc67069af26ae0/<produto>/`. O repositório é visível no GitHub, então esse endereço é discreto, não secreto.
- Uma tag isolada não comprova pagamento nem entrega: verifique o caminho completo, do pagamento confirmado até o acesso.
- A aprovação da oferta é feita por uma pessoa do ClickMax: envie para aprovação só depois que `offers_get_incomplete_reason` voltar vazio.
- Plano B: Hotmart, com o mesmo produto.

## 4. Produtos já existentes neste repositório
| Produto | Pasta | ClickMax |
|---|---|---|
| Arsenal Interativo 01 · Seu Airbnb Está Vazio? (40 telas, 7 pilares, dossiê em PDF) | `producao/academy01/arsenal/` | Oferta `1ff56fea-8d49-4018-b0cd-e64e408eddf3` (R$ 27, checkout `ySAkZG38VS`). Entrega por link: `p/adbc67069af26ae0/arsenal-01/` |
| Landing do Arsenal 01 | `producao/academy01/landing/` | Página `82e1bb5f-9f91-4dc7-9a3d-c6635dbee0e6` (rascunho, `/academy-01`) |
| Ferramenta 01 · Planilha Diária Mínima | `producao/low-ticket/01-diaria-minima/` | Oferta `974727ce-d051-4c86-99b6-c3b04fdf9d8e` (R$ 19, checkout `-e5nx6Wvi9`). Entrega por arquivo: `p/adbc67069af26ae0/planilha-01/` |
| Ferramenta 17 · Checklist de Limpeza, Inspeção e Liberação | `producao/utilitarios/17-checklist-limpeza/` | Oferta `08ad22e8-9f9a-4244-856f-1bca05234924` (R$ 19, checkout `uB0Db7Gpg4`), página `023476bb-0ea7-41b2-ba99-73c62a5aa94c` (rascunho, `/checklist-limpeza`). Entrega por arquivo: `p/adbc67069af26ae0/checklist-17/` |
| Ferramenta 11 · Kit de Mensagens de Chegada e Saída | `producao/utilitarios/11-mensagens-chegada-saida/` | Oferta `fad5df5a-49fa-442e-aed7-c08cf2f6f92f` (R$ 19, checkout `X4mTsfhUtb`), página `545010c0-a48c-4555-9b73-d501dac3c6a7` (rascunho, `/kit-mensagens`). Entrega por arquivo: `p/adbc67069af26ae0/kit-mensagens-11/` |
| Ferramenta 13 · Controle de Enxoval e Reposição | `producao/utilitarios/13-controle-enxoval/` | Oferta `b667369e-f024-47b8-a8d9-46020897b95b` (R$ 19, checkout `aIN6h2A0bT`), página `d816d6db-9283-43f7-b493-ea3afbc419cc` (rascunho, `/controle-enxoval`). Entrega por arquivo: `p/adbc67069af26ae0/enxoval-13/` |
| Ferramenta 14 · Quadro de Ocorrências e Manutenção | `producao/utilitarios/14-quadro-ocorrencias/` | Oferta `74460a23-4459-4b82-8d45-70d683d02002` (R$ 19, checkout `sdDDSurhAZ`), página `feb343db-8860-4bbf-891c-e6b359e37ea0` (rascunho, `/quadro-ocorrencias`). Entrega por arquivo: `p/adbc67069af26ae0/ocorrencias-14/` |
| Ferramenta 29 · Calculadora de Custos de Experiências | `producao/utilitarios/29-custos-experiencias/` | Oferta `a52ce33e-5340-43df-9318-bc6f4803145f` (R$ 19, checkout `zMFmcFiYq_`), página `9aadd649-0b23-4755-a7c7-cc083b344290` (rascunho, `/custos-experiencias`). Entrega por arquivo: `p/adbc67069af26ae0/experiencias-29/` |
| Ferramenta 05 · Orçamento da Cabana | `producao/utilitarios/05-orcamento-cabana/` | Oferta `a09778db-bc80-4b2a-bf32-be27e7c4a9e5` (R$ 19, checkout `aQxGaFEShH`), página `618d5a9b-fd2f-401f-953c-c35f762787c5` (rascunho, `/orcamento-cabana`). Entrega por arquivo: `p/adbc67069af26ae0/orcamento-05/` |
| Ferramenta 18 · Planner de Manutenção Preventiva | `producao/utilitarios/18-manutencao-preventiva/` | Oferta `a7beacee-6e6a-458a-aff4-6d7a62a4f94a` (R$ 19, checkout `9EgkyYXxs_`), página `5c8911fb-ab5d-4c81-be8e-b9f5dcc3c560` (rascunho, `/manutencao-preventiva`). Entrega por arquivo: `p/adbc67069af26ae0/manutencao-18/` |
| Ferramenta 20 · Kit de Treinamento do Primeiro Turno | `producao/utilitarios/20-treinamento-primeiro-turno/` | Oferta `e1cda5e6-af69-4c0e-84cf-12245e07022a` (R$ 19, checkout `AzLhCjcBtK`), página `c3670c67-fe99-4ca1-8522-ef50d204577e` (publicada em 11/11, `/treinamento-primeiro-turno`). Entrega por arquivo: `p/adbc67069af26ae0/treinamento-20/` |
| Ferramenta 30 · Gerador de Briefing de Experiência | `producao/utilitarios/30-briefing-experiencia/` | Oferta `f28b840b-cd7d-457f-bff5-6fd6636212e2` (R$ 19, checkout `IO3t7_0ZHV`), página `7531d1b2-1f19-44f3-a3ad-7d87c9b0911f` (publicada em 12/11, `/briefing-experiencia`). Entrega por arquivo: `p/adbc67069af26ae0/briefing-30/` |
| Zion Collection 06 · Seu Airbnb Está Vazio? (kit mestre de 20 produtos; e-book 60 p., Diagnóstico Zion de Oferta, aulas, criativos) + bump Calendário comercial de 30 dias | `producao/zion-collection/06-airbnb-vazio/` (auditoria em `producao/zion-collection/AUDITORIA.md`) | Oferta `75c27213-9c35-44c3-9825-9bbab1e6bafa` (R$ 47, checkout `QiaIwmZOFC`) + bump `ef27848a-37cc-4804-9941-52ac87f8d9ef` (R$ 19, checkout `f0KLWuYxRC`), página `14ab1a6a-34c0-44a8-892c-9bbd43ef079f` (landing low ticket, rascunho, `/seu-airbnb-esta-vazio`), ofertas `approved`. Entrega por área de membros: portal Zion Collection `a8e2157a-4b62-40de-955e-72662d99c195` (turmas `75cf8dc3…` e `ecdb5762…`); aulas apontam para os arquivos publicados em `p/adbc67069af26ae0/zc06-*` (automático, `UPLOAD_CLICKMAX.md`); link do GitHub fica de reserva |
| Ferramenta 15 · Comparador de Fornecedores | `producao/utilitarios/15-comparador-fornecedores/` | Oferta `8b5e30b2-2b7d-49e6-bc55-b97d8ed1db96` (R$ 19, checkout `CDr4NA5HC6`), página `ac3388c6-0079-4aab-8798-56c39c45a526` (publicada em 13/11, `/comparador-fornecedores`). Entrega por arquivo: `p/adbc67069af26ae0/fornecedores-15/` |
| Ferramenta 19 · Controle de Compras e Consumo Interno | `producao/utilitarios/19-controle-compras/` | Oferta `6c4de218-736d-4cd0-a6b2-a0e84b49d159` (R$ 19, checkout `Ni8Incw1xB`), página `3182a2d0-36e2-4b72-b30c-60ca0a275f8b` (publicada em 14/11, `/controle-compras`). Entrega por arquivo: `p/adbc67069af26ae0/compras-19/` |
| Ferramenta 12 · Checklist de Fotos e Comodidades do Anúncio | `producao/utilitarios/12-fotos-comodidades/` | Oferta `1651f122-ea41-417d-abb1-2838c6b793d3` (R$ 19, checkout `BduC1TgySd`), página `ee0a4b0e-4381-44ba-a6d0-7400b9c38e9f` (publicada em 15/11, `/fotos-comodidades`). Entrega por arquivo: `p/adbc67069af26ae0/fotos-12/` |
| Ferramenta 22 · Planner de Campanhas para Períodos de Baixa Procura | `producao/utilitarios/22-campanhas-baixa-procura/` | Oferta `b34854f5-1848-4596-ac9c-e592090db377` (R$ 19, checkout `DVd1Z5pOef`), página `e23ecfe2-8ea0-4120-9232-8491fa061b86` (publicada em 16/11, `/campanhas-baixa-procura`). Entrega por arquivo: `p/adbc67069af26ae0/campanhas-22/` |
| Ferramenta 23 · Kit de Roteiros de Conteúdo e Vídeos | `producao/utilitarios/23-roteiros-conteudo/` | Oferta `b0f2a1e3-424b-424d-a00b-74284182f210` (R$ 19, checkout `ujYWp_XYpj`), página `cc7b6b14-5777-42ed-a708-4a39770c3836` (publicada em 17/11, `/roteiros-conteudo`). Entrega por arquivo: `p/adbc67069af26ae0/roteiros-23/` |
| Ferramenta 16 · Kit Operacional de Parcerias | `producao/utilitarios/16-parcerias/` | Oferta `eca8f010-c236-4c55-ab0e-5db125661687` (R$ 19, checkout `pAGdV-2yw1`), página `ba973c0c-9dd5-4f47-b22d-3475d469000d` (publicada em 18/11, `/kit-parcerias`). Entrega por arquivo: `p/adbc67069af26ae0/parcerias-16/` |
| Ferramenta 28 · Planner de Capacidade e Atendimento | `producao/utilitarios/28-capacidade-atendimento/` | Oferta `2f851e16-746d-44e6-8448-a33c4cba92ae` (R$ 19, checkout `rcTdhslLRC`), página `4a1b7c4c-6c59-4d30-bb15-726754360ae9` (publicada em 19/11, `/capacidade-atendimento`). Entrega por arquivo: `p/adbc67069af26ae0/capacidade-28/` |
| Ferramenta 10 · Fechamento Mensal por Imóvel | `producao/utilitarios/10-fechamento-mensal/` | Oferta `2e335c78-25a4-411d-8f81-380b692f5648` (R$ 19, checkout `2BpmmqQLeG`), página `e150beeb-37a2-4527-833f-140c2c5c7711` (publicada em 20/11, `/fechamento-mensal`). Entrega por arquivo: `p/adbc67069af26ae0/financeiro-10/` |
| Ferramenta 24 · Assistente de IA para Atendimento | `producao/utilitarios/24-assistente-atendimento/` | Oferta `8ea1c87b-3309-475c-85e4-2764d3a7fbac` (R$ 19, checkout `VSiwxpwGew`), página `abfff20b-a876-4f2d-9e8e-5e915d1e2586` (publicada em 21/11, `/assistente-atendimento`). Entrega por arquivo: `p/adbc67069af26ae0/assistente-24/` |
| Produto 01 · Você tem terra. Falta capital? (guia 60 p., 20 microaulas, 10 ferramentas, Gerador de Dossiê; ofertas A R$ 47 × B R$ 67, rascunho) | `producao/produto-01-terra-capital/` (`RELATORIO.md`) | Produto `ff15b3c0-16fe-4edd-a505-0dd43f638fb0`; ofertas `1eb339a6-ba7e-4e01-b252-4694d0b53e6d` (A) e `338c9ed8-051b-4b56-80b2-a36faa2be6e0` (B), páginas `bd7bf43d-5c0c-4bb4-b751-cd91faf782f0` e `de068af2-af72-4cf5-9f10-179198b8e6b1` (rascunho), portal `fef2773f-754a-4b36-91c2-8cb220614cb9` (não publicado). Entrega: `p/adbc67069af26ae0/terra-capital/`. Ofertas A e B aprovadas em 21/11; páginas `/terra-capital-a` e `/terra-capital-b` e portal publicados em 21/11 (ao clonar página, reimportar com o `offerId` certo: o clone herda o checkout da original). Meta (conta Zion Collection 2): campanha `120250503993280016` e conjuntos `120250503994630016`/`120250503995570016`, 14 anúncios, tudo pausado |
| Catálogo de 10 e-books e 30 ferramentas | `producao/catalogo/CATALOGO.md` | Ordem de produção e pendências |
| Mapa de 30 oportunidades e priorização | `producao/low-ticket/MAPA_OPORTUNIDADES.md` | Fila dos próximos produtos |

Escada de preços (Estratégia Low Ticket Ladeira): ferramentas de R$ 19 → Arsenal R$ 27 → Trilhas. Cada degrau entrega a sua promessa sozinho.

## 5. Como construir (moldes já testados: reaproveite, não recomece)
- **Planilha:** gere com `openpyxl` como em `producao/low-ticket/01-diaria-minima/build_planilha.py`.
  - Sempre duas versões: em branco e com exemplo.
  - Inclua a aba "Comece aqui" e use amarelo para o que o comprador preenche e verde para o que é calculado.
  - Teste recalculando no LibreOffice (`soffice --headless --convert-to xlsx`) e compare com uma conta independente (`test_planilha.py`).
- **App interativo:** use o molde de `producao/academy01/arsenal/`:
  - telas, salvamento local, feedback em 5 partes (resultado, significado, atenção, o que fazer, como verificar) e PDF com jsPDF via cdnjs;
  - lógica em `src/logic*.js`, testada com Node;
  - teste de ponta a ponta com Playwright, servindo o jsPDF do pacote npm, porque o cdnjs é bloqueado aqui.
- **Landing page:** use o molde de `producao/academy01/landing/` (sete bandas, fotos reais por URL pública).
- **Testes de navegador:** o Playwright já vem instalado (`require('playwright')`).
- **Ferramenta utilitária (planilha + guia + PDF + página):** use os moldes `producao/utilitarios/17-checklist-limpeza/` e `producao/utilitarios/11-mensagens-chegada-saida/` (build_planilha, test_planilha contra regra independente, build_docs + render.js, empacotar.sh, landing/build_landing.py). Fotos sem pessoas: op04, op05, op07, op08, op09, op10, op11, op12 e `store/` (noite, noturna, hero, dentro, deck, ceu); op01, op02, op13 e op14 têm pessoas.
- **Imagens e público (decisão de 06/11/2026):** os produtos servem para Airbnb, casas, apartamentos, pousadas e glampings, e as imagens não podem dar a entender que são só para bubble ou glamping.
  - Capas (produto e guia): telas reais da ferramenta sobre fundo musgo, com a linha "Para Airbnb, casas, apartamentos, pousadas e glampings". Sem foto de hospedagem.
  - Página de vendas: topo sem foto de hospedagem; a foto real da Zion entra só no trecho que explica de onde vem o método, com legenda dizendo isso.
  - Fotos de banco (Unsplash via `pages_images_search`): só se der para conferir visualmente antes (o Unsplash é bloqueado neste ambiente) e sempre como "imagem ilustrativa".
  - As imagens de referência que Bruno mandou são de terceiros ou geradas por IA: servem só de inspiração e nunca entram nos produtos nem no repositório.
- **Capa e página de acesso:** acrescente o produto em `producao/utilitarios/build_entrega.py` e rode `python3 -I producao/utilitarios/build_entrega.py && node producao/utilitarios/render_capas.js`. Gera `capa.jpg` (1080×1080) e `index.html` (página de acesso) na pasta do produto em `docs/p/...`; ligue a página à oferta com `offers_add_link_delivery` e use a capa no bloco de oferta da página de vendas. `offers_set_product_image` só aceita imagem do armazenamento do ClickMax.
- **Página no ClickMax:** sem imagens embutidas em base64 (não cabem na chamada); demonstração em HTML puro.
- **Entrega:** copie os arquivos finais (planilhas e PDFs) para `docs/p/adbc67069af26ae0/<produto>/` e ligue cada um à oferta com `offers_add_file_delivery`, como na Ferramenta 01. O ZIP de `dist/` fica só como cópia. O que ainda depende de Bruno fica em `producao/catalogo/PENDENCIAS_BRUNO.md`.
- **Arquivos isolados por produto:** `producao/<linha>/<nn-nome>/` com `src/`, `dist/`, `tests/` e `OFERTA.md` (público, promessa, entregáveis, copy, perguntas frequentes, 3 anúncios, preço, custos e indicadores).

## 6. Anúncios no Meta
- **Formato:** cada criativo 1080×1350 é um anúncio. Todos levam à mesma landing, com `utm_source=meta&utm_medium=paid&utm_campaign=<produto>&utm_content=<criativo>`.
- **Botão:** no Meta o botão é de uma lista fixa; use "Saiba mais". A chamada personalizada vai na arte e na primeira linha do texto.
- **Criação de campanha:** pelo Windsor.ai (conector `facebook`, já conectado; contas de anúncio: Zion Bubble `1767208367384473`, Zion Collection 2, Bruno Ch, BRUNO 01). Confirme com Bruno qual conta usar. Crie sempre **pausada**, dentro do orçamento máximo do prompt, e ative só com "aprovado".
- **Medição:** compare o custo por venda com o preço menos taxas e impostos. Faturamento não é lucro.

## 7. Economia de créditos
- Uma sessão por produto. Faça as perguntas necessárias de uma vez no começo e depois execute sem idas e vindas.
- Reaproveite os moldes acima. Faça uma revisão visual, uma rodada de ajustes e entregue.
- No final, entregue: links dos rascunhos, arquivos, resultado dos testes, pendências e o que depende de Bruno.
