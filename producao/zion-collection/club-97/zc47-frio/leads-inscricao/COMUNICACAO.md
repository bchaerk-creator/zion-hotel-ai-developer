# Comunicação e validação comercial · ZC2 Leads Inscrição (28/11) · campanha PAUSADA

## 1. Texto dos 6 anúncios (feito, via Windsor `update_ad_creative`, só o texto principal)
IDs dos anúncios, formulário 1341552788042214, vídeos/carrossel, títulos, botões, conjuntos e orçamento (R$ 30/dia cada) **intactos**. A Meta cria um criativo novo a cada edição de texto; o anúncio mantém o ID.

| Conjunto | Anúncio | Criativo anterior → novo |
|---|---|---|
| 01 Histórico campeão | V15 120250619229810016 | 1539595884644135 → 1702835944602571 |
| 01 Histórico campeão | V12B 120250619230000016 | 2364138531037016 → 2420521975353028 |
| 01 Histórico campeão | Carrossel 120250619230960016 | 1666700368278411 → 2542685799887103 |
| 02 LAL 1% | V15 120250619234630016 | 1719385446478255 → 1181743174537754 |
| 02 LAL 1% | V12B 120250619235230016 | 1178908527898430 → 1858802588773259 |
| 02 LAL 1% | Carrossel 120250619235470016 | 1663434805519013 → 2026174434732981 |

Texto aplicado nos seis:
```
Seu terreno pode ser o próximo destino da Zion.

A Zion está em expansão e seleciona novos destinos para parcerias e investimentos. As inscrições são feitas somente pela Plataforma de Formação e Estruturação de Projetos.

Você não precisa ter projeto pronto, capital ou infraestrutura. Queremos conhecer:
• seu perfil como proprietário
• a localização e o potencial turístico
• os atributos naturais do terreno
• acesso e infraestrutura
• fotos do lugar
• sua ideia ou visão para o terreno

Na plataforma você encontra vídeos tutoriais e monta um documento profissional em PDF para apresentar o seu terreno.

Inscrição: R$ 47, pagamento único.
A inscrição não garante seleção, parceria ou investimento.

👉 Realize sua inscrição e apresente seu terreno à nossa equipe.
Toque no botão abaixo ou acesse zionhotelgroup.com/inscricao
```

## 2. Atendimento
- Frente 1 (humano): WhatsApp +55 48 98872-9883, fora do ClickMax. A tela final do formulário já abre esse número.
- Frente 2 (Bela): número 1061, canal `96346b98-f801-4d5c-a1a1-ff97aa9ba348`.
- Etiqueta criada: **"Em atendimento humano · 9883"** `3cb67b0e-0ad0-47ab-a679-ff2b369a457a` (cor 8B714E). Pipeline não foi alterado. A equipe aplica a etiqueta à mão no contato (busca pelo telefone) quando começa a conversa no 9883.

## 3. Modelo da Bela (Gupshup)
- `zc_inscricao_bela_v1` · id `1fa5afd1-d85f-44a1-a957-8947fa84c2d7` · MARKETING · pt_BR · canal 1061.
- Texto exato de Bruno, {{1}} = primeiro nome; botão URL "Realizar minha inscrição" → https://zionhotelgroup.com/inscricao.
- **Status: aprovado pela Meta (28/11, 16:21 UTC).** Nenhum disparo feito.

## 4. Automação Bela 2h (RASCUNHO, não ativada)
Fluxo `86f796b7-c29b-4db8-a635-d67c2850363b` "[RASCUNHO] ZC2 Inscrição · Bela 2h após formulário…" · projeto Infoprodutos Zion · modo `draft` · `flows_validate` = válido (só aviso de fim de fluxo).
- Gatilho: oportunidade entra em "Leads de hoje" (`50d19a87…`) do Funil Zion (`40529cf1…`).
- Espera 2 h → Bela envia `zc_inscricao_bela_v1` pelo 1061 (número fixo), {{1}} = `{name}`.

**Falta antes de ativar (não dá para fazer pela API; o ClickMax recusa o passo de condição, como já registrado em `zion-sales-engine/05-funis/FLUXOS_HIB.md`):**
1. No editor, inserir entre a espera e a mensagem um passo **Condição** com três regras (todas "sim" seguem para a mensagem; "não" encerra):
   - etiqueta de pagamento `98a59958-293e-4a1b-8aeb-0d3bef2b5dd8` (aplicada pela automação "ZC47 · Pagamento confirmado R$ 47") **não** aplicada;
   - etiqueta "Em atendimento humano · 9883" **não** aplicada;
   - autorização de contato = sim (campo a confirmar no lead de teste).
2. Restringir a entrada ao formulário novo: "Leads de hoje" recebe leads de todos os formulários do Meta. O lead de teste mostra qual etiqueta, origem ou campo identifica o 1341552788042214; acrescentar essa regra na mesma condição.
3. Subir o intervalo entre execuções do mesmo contato (`executionDebounceSeconds`) de 1 h para 7 dias, para a Bela mandar uma vez só.
4. **Conflito:** existe outro rascunho, "[RASCUNHO] ZC47 · Bela · Lead do formulário Meta → 24h" (`b1961186…`, de outra sessão), também para leads de formulário. Ativar só um dos dois, para o lead não receber mensagens em dobro.

## 5. Pagamento (Ticto)
A oferta de R$ 47 (`668391e7…`) usa a Ticto como gateway **dentro do checkout do ClickMax**. A venda dispara o evento interno de pagamento aprovado, e a automação ativa `8314da1c…` aplica a etiqueta `98a59958…`, avisa e cria tarefa. Não há automação com gatilho de webhook da Ticto (nem é necessária). A automação ainda tem 0 execuções: só uma venda real ou de teste comprova o caminho.

## 6. Pendências finais (dependem de Bruno)
1. Lead de teste pela Ferramenta de Teste de Anúncios de Cadastro da Meta: conferir no ClickMax as 12 respostas, origem, campanha, conjunto e anúncio.
2. Montar a condição no editor (item 4) com base no lead de teste.
3. Uma compra (real ou de teste) para provar a etiqueta de pagamento.
4. "Aprovado" para ativar a campanha 120250619219380016 (R$ 60/dia, 2 × R$ 30).
5. "Aprovado" para ativar a automação da Bela (e decidir qual dos dois rascunhos fica).
