# Formulário v2 · Wellness Founders · filtro de investidor × curioso (PROPOSTA, nada criado no Meta)
O v1 `1687046443148836` não pode ser editado (Meta): o v2 seria um formulário novo e o v1 seria arquivado (nunca foi ligado a anúncio).

## Princípios do filtro
1. **Fricção certa:** "Alta intenção" (tela de revisão antes de enviar) ligada. Cartão de abertura diz para quem é: conversa de apresentação reservada a quem pretende participar com aporte.
2. **Perguntar o que separa quem pode de quem só olha:** faixa, disponibilidade do valor, poder de decisão, prazo, experiência e aceite de reunião. Não pedir CPF, comprovante, extrato nem renda.
3. **Nada de promessa:** sem rentabilidade, retorno, payback, prazo de retorno ou garantia.
4. **Faixas em vez de "cotas":** chamar de "cota" numa peça pública sugere oferta de valores mobiliários (CVM 86/88/160). Usar "faixa de aporte que você consideraria" até o parecer jurídico dizer outra coisa.

## Perguntas (11 + contato)
Contato: nome, telefone (WhatsApp), e-mail, cidade, estado.
| # | Pergunta | Opções | Para quê |
|---|---|---|---|
| 1 | Qual é o seu perfil? | Empresário · Investidor · Profissional de saúde (médico, dentista…) · Executivo/sócio de empresa · Outro | segmento |
| 2 | Qual é a sua experiência com investimentos? | Ainda não invisto · Invisto em renda fixa ou bolsa · Já investi em imóveis ou negócios · Sou sócio de empresa(s) | experiência |
| 3 | Qual faixa de aporte você consideraria neste projeto? | Menos de R$ 10 mil · R$ 10 a 30 mil · R$ 30 a 50 mil · R$ 50 a 100 mil · R$ 100 a 200 mil · Acima de R$ 200 mil · Prefiro conversar primeiro | **faixa** |
| 4 | Esse valor está disponível hoje? | Sim, disponível · Em parte · Precisaria levantar | **liquidez** |
| 5 | Quem decide sobre esse investimento? | Eu decido sozinho(a) · Decido com sócio ou família · Estou pesquisando para outra pessoa | **decisor** |
| 6 | Em quanto tempo você pretende decidir? | Até 30 dias · 1 a 3 meses · 3 a 6 meses · Só estou conhecendo | **prazo** |
| 7 | Em que você tem interesse em investir? | Glamping · Wellness · Nos dois: glamping e wellness | interesse (atualizado 30/11) |
| 8 | Você já conhece a Zion? | Já me hospedei · Conheço pelas redes · Conheci agora | aquecimento |
| 9 | Aceita uma apresentação de 30 minutos com a nossa equipe? | Sim · Prefiro receber o material antes | **aceite de reunião** |
| 10 | Posso falar com você pelo WhatsApp? | Sim · Não | consentimento |
Cartão de abertura (um parágrafo; limite da API): "Conversa de apresentação para quem pretende participar do Zion Wellness Retreat, em Florianópolis. Projeto em desenvolvimento, sem garantia de resultado." Botão final → WhatsApp 98872-9883.

## Classificação (preliminar, sujeita a aprovação comercial e jurídica; resposta declarada não comprova capacidade)
| Classe | Regra | Ação |
|---|---|---|
| **A+** | faixa ≥ R$ 100 mil **e** disponível **e** decide sozinho **e** prazo ≤ 3 meses **e** aceita reunião | contato humano prioritário |
| **A** | faixa ≥ R$ 50 mil **e** (disponível ou em parte) **e** decide (sozinho ou com sócio) **e** aceita reunião | contato humano |
| **B** | faixa ≥ R$ 50 mil mas prazo > 3 meses, ou "prefiro conversar", ou só pesquisando | qualificar por WhatsApp |
| **C** | faixa < R$ 50 mil | nutrir; sem atendimento prioritário |
| **Curioso** | "só conhecendo" + não aceita reunião + sem experiência, ou "pesquisando para outra pessoa" | nutrir; sem contato humano |
Mapeamento no ClickMax: campos `ZW …` (faixa, perfil, interesse, prazo, autoriza WhatsApp) + novos a criar (experiência, liquidez, decisor, aceite de reunião, classe) e tags de classe (`ZW_A_PLUS`, `ZW_A`, `ZW_B`, `ZW_C`, `ZW_CURIOSO`) e de faixa (100 mil, 200 mil). A classe é calculada por fluxo (rascunho) a partir das respostas.

## Pendências
Parecer jurídico sobre faixas e a palavra "cota"; limite de perguntas e lógica condicional do formulário do Meta (conferir no Gerenciador); verificação de telefone; confirmar se o formulário deve mostrar as faixas (R$ 50/100/200 mil) ao público: expõe o valor mínimo.

## Atualização 29/11 (noite) · rentabilidade no formulário
Pedido de Bruno: perguntar "qual nível de rentabilidade te atrai (14, 16, 18…)" e falar das operações com números sólidos. **Não recomendado no formulário/anúncio público:**
- Oferecer 14/16/18 % como opções **ancora e sugere** que a Zion entrega esses níveis: é promessa implícita de retorno (CVM 86/88/160, regras de publicidade do Meta para serviços financeiros, e regra do `CLAUDE.md`: sem promessa de renda/valorização).
- Já existe precedente de risco na conta: um formulário antigo de venda de operação citava "rentabilidade entre 30% e 35% ao ano" (campo `esta_é_a_aquisição_de_uma_operação_hoteleira…` no Windsor). Não repetir.
- Números das operações (faturamento, ocupação, diária) só se **documentados**, com data e fonte, como fato histórico, e com aval jurídico; nunca como projeção. Hoje o repositório só documenta: +23 destinos, +20 anos, desde 2020, +260 mil seguidores.

**Substituir por perguntas que dão o mesmo filtro sem citar taxa:**
| Pergunta | Opções | Para quê |
|---|---|---|
| Onde está a maior parte do seu patrimônio investido hoje? | Renda fixa/Tesouro · Bolsa e fundos · Imóveis · Meu próprio negócio · Outro | sofisticação e referência de comparação |
| O que você busca com este investimento? | Renda recorrente · Valorização do patrimônio · Participar de um negócio e de uma marca · Diversificar o patrimônio · Só quero conhecer | objetivo (não é promessa) |
| Por quanto tempo pretende manter o aporte? | Até 2 anos · 2 a 5 anos · Mais de 5 anos · Não sei | horizonte |
A expectativa de retorno **em número** fica para a conversa humana, depois da qualificação, como pergunta aberta e com material aprovado pelo jurídico. Trocam-se no desenho: sai "Você já conhece a Zion?" e entram estas três (total 12 perguntas + contato; conferir o limite no Meta).
Escopo: só o carrossel V02 e o formulário v2. V01 descartado do trabalho.

## Atualização 29/11 (noite, 2) · faixas a partir de R$ 10 mil
Pedido de Bruno: abrir a faixa por baixo (10 a 30 mil, 30 a 50 mil). **Pergunta 5 (faixa de aporte):** Menos de R$ 10 mil · R$ 10 a 30 mil · R$ 30 a 50 mil · R$ 50 a 100 mil · R$ 100 a 200 mil · Acima de R$ 200 mil · Prefiro conversar primeiro (7 opções).
**Decisão comercial pendente: qual é o mínimo real de entrada?** (R$ 30 mil ou R$ 50 mil). A classificação passa a usar um parâmetro `MINIMO_COMERCIAL`:
| Classe | Regra com o parâmetro |
|---|---|
| A+ | faixa ≥ R$ 100 mil + disponível + decide sozinho + prazo ≤ 3 meses + aceita reunião |
| A | faixa ≥ `MINIMO_COMERCIAL` + (disponível ou em parte) + decide + aceita reunião |
| B | faixa ≥ `MINIMO_COMERCIAL` mas prazo longo, "prefiro conversar" ou só pesquisando |
| C | faixa abaixo do mínimo, de R$ 10 mil até o mínimo: nutrir; mínimo ainda a definir |
| Curioso | faixa menor que R$ 10 mil, ou só conhecendo + sem reunião, ou pesquisando para outra pessoa |
**Efeito:** faixas baixas mostram ao público que há espaço para aportes menores e podem atrair mais curiosos; em troca, dão leitura do tamanho do interesse. A pergunta 6 (valor disponível) e a 11 (aceita reunião) seguram o filtro.
**Ajustes no ClickMax se o mínimo mudar:** nome da etapa 2 do pipeline ("a partir de R$ 50 mil"), tag `ZW_TICKET_50K_MAIS`, opções do campo "ZW Faixa de investimento". Nada alterado ainda.

## Atualização 29/11 (noite, 3) · perguntas extras (opcionais, máx. 3)
Mais perguntas = mais filtro, menos leads. Candidatas que ajudam a separar investidor de curioso sem citar rentabilidade:
| Pergunta | Opções | Para quê |
|---|---|---|
| Você investiria como pessoa física ou por empresa? | Pessoa física · Por empresa (CNPJ) · Ainda não sei | estrutura do aporte |
| Já investiu em hotelaria, turismo ou negócios de experiência? | Sim, hoje invisto · Já investi · Nunca investi | experiência no setor |
| Qual o melhor horário para falarmos com você? | Manhã · Tarde · Noite | taxa de contato |
Total com as extras: 15 perguntas + contato. **Conferir o limite do formulário no Meta** (fontes secundárias citam 15 perguntas; o v3 anterior foi aceito com 12 + contato). Se o limite apertar, tirar "Qual o melhor horário" e "Qual a sua experiência com investimentos" (a de patrimônio cobre).

## Atualização 30/11 · interesse em glamping, wellness ou os dois; landing dentro de Investidores
- **Pergunta 7 reescrita:** "Em que você tem interesse em investir?" com **Glamping · Wellness · Nos dois**. O lead escolhe; "nos dois" cobre quem quer entrar em ambos (interpretação de "ele pode entrar nas duas"). Serve também para segmentar no ClickMax. Aparece também na landing (rascunho).
- **Atenção:** "Glamping" como opção de investimento envolve as operações existentes/glamping (escopo ampliado em 30/11): **depende do parecer jurídico**. Se o parecer restringir, voltar a só Wellness.
- **ClickMax (a ajustar quando o formulário for aprovado):** opções do campo "ZW Interesse" (`fa7087ec…`) hoje: "Wellness Retreat em Florianópolis / Expansão da Zion em outros destinos / Os dois"; trocar para Glamping / Wellness / Nos dois. Nenhum lead usa o campo.
- **Hospedagem da landing:** dentro da área Investidores. A rota `/oportunidades` (Lovable) carrega `docs/investidores/index.html`; uma subpágina (ex.: `docs/investidores/wellness/`) exige link ou rota própria e **merge na `main` = publicado**. Nada feito; só com "aprovado" e parecer jurídico.

## 30/11 · FORMULÁRIO V2 CRIADO NO META (aprovado por Bruno; sem anúncio, sem leads)
- **Criado:** `1716503039808024` "ZION WELLNESS FOUNDERS | v2 investidores (30/11)", página `576944608845537`, conta `1271873041294684`. "Alta intenção" ligada, idioma PT_BR, política `zionhotelgroup.com/privacidade`, botão final → WhatsApp `+55 48 98872-9883`.
- **Conteúdo:** contato (nome, telefone, e-mail, cidade, estado) + 12 perguntas: perfil, experiência, patrimônio, objetivo, faixa de aporte (7 faixas, de "menos de R$ 10 mil" a "acima de R$ 200 mil"), valor disponível, decisor, prazo, horizonte, interesse (Glamping/Wellness/Nos dois), aceite de reunião de 30 min, WhatsApp. Sem rentabilidade e sem a palavra "cota".
- **Arquivado:** v1 `1687046443148836` (nunca ligado a anúncio; reversível com `set_lead_form_status` active).
- **Pendente:** campos/tags no ClickMax para as novas respostas, opções do "ZW Interesse" (Glamping/Wellness/Nos dois), integração nativa (liga na UI) e teste com lead fictício; nenhum anúncio criado (teto R$ 0).

## 30/11 · ClickMax preparado para o formulário v2 (nada ativado)
Workspace `e87e8ba9…`, grupo de campos "Wellness Founders" (leads).
- **Campos atualizados (sem uso por nenhum lead):** ZW Interesse `fa7087ec…` (Glamping / Wellness / Nos dois), ZW Faixa de investimento `d4afa4a2…` (7 faixas), ZW Perfil `0d439dd1…` (5 opções), ZW Prazo `4f37f34a…` (renomeado "ZW Prazo para decidir", 4 opções).
- **Campos criados:** zw_experiencia `de68e7fa…`, zw_patrimonio `fad88bf6…`, zw_objetivo `8f27b2ad…`, zw_disponivel `30f443c3…`, zw_decisor `b62462d1…`, zw_horizonte `19157cd0…`, zw_aceita_reuniao `b78d6c44…`, zw_classe `5b87755e…` (A+/A/B/C/Curioso, calculada).
- **Tags criadas:** ZW_CLASSE_A_PLUS `382fadc8…`, ZW_CLASSE_A `84f7df5f…`, ZW_CLASSE_B `471b5973…`, ZW_CLASSE_C `0e725e21…`, ZW_CLASSE_CURIOSO `c50ce61d…`.
- **Pendente:** integração nativa "Formulários de anúncio" (Bruno liga na UI) mapeando as perguntas do form `1716503039808024` aos campos; fluxo (rascunho) que calcula a classe e aplica a tag; renomear/ajustar etapa 2 e a tag `ZW_TICKET_50K_MAIS` quando o mínimo comercial for definido; teste com lead fictício.

## 30/11 · Decisões de Bruno (perguntas de escolha)
- **Mínimo comercial = R$ 30 mil** (`MINIMO_COMERCIAL` = 30.000): faixa ≥ R$ 30 mil entra em A/B; abaixo vira C. A+ continua ≥ R$ 100 mil.
- **Fluxo de classificação:** tag + preenchimento de "ZW Classe" + tarefa de contato humano para A+ e A; **nenhuma mensagem automática** ao lead. Rascunho, desligado.
- **Campanha:** só público campeão, pausada, teto R$ 0 (a montar).
- **Publicação da landing:** resposta recebida foi "Glamping/wellness founders" (a confirmar: nome da rota? ou pergunta sobre o parecer?). Nada publicado.
- **Feito no ClickMax:** tag `ZW_TICKET_50K_MAIS` → `ZW_TICKET_30K_MAIS`; `ZW_TICKET_ABAIXO_50K` → `ZW_TICKET_ABAIXO_30K`; etapa 2 → "Qualificado · a partir de R$ 30 mil"; etapa 7 → "Abaixo de R$ 30 mil · nutrir".
- **Fluxo ainda NÃO criado:** a condição por campo personalizado (leadFilter) exige o nome exato do campo no motor; só dá para confirmar com um lead real de teste. Gatilho previsto: "Tag aplicada" `ZW_NOVO_LEAD` (`crm.tag.lead.apply.v1`).
