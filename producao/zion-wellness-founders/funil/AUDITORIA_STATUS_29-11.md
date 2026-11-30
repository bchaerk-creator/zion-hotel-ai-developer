# Auditoria · Zion Wellness Retreat Founders · status real (29/11/2026, noite)
Só leitura. Nada criado, alterado, publicado, ativado, disparado ou investido nesta auditoria. Nenhuma campanha da Zion tocada.

| # | Item | Status real | Evidência |
|---|---|---|---|
| 1 | Criativos | **Existem, mas fora do repositório público.** V01 (8 cards, estilo Carrossel C) e V02 (9 cards, estilo visual; "ficou ótimo" do Bruno). Nenhum outro criativo Wellness em nenhuma das 40 branches remotas. | V02: `producao/zion-wellness-founders/v02/cards/` (**só local**) + ZIP `v02/dist/zion-wellness-founders-v02.zip` (13,7 MB, local; Bruno tem cópia na conversa). V01 novo: `entrega/ZWR_FOUNDERS_CARROSSEL-C_V01_*` (local). No remoto só os PNGs **antigos** do V01 (commit `c93b0624`, só fotos do repositório, cards 6 e 8 provisórios). Fotos novas: `v01/fotos-novas/` (fora do git, 0 no remoto). Nenhuma imagem subida ao Meta (nenhum anúncio). |
| 2 | Página Wellness Founders | **Não existe.** | `…github.io/zion-hotel-ai-developer/wellness-founders/` → HTTP **404**; nenhum arquivo wellness na `main`. Existe só a página Investors: `…/investidores/` (HTTP 200) e `zionhotelgroup.com/oportunidades` (não verificável daqui: proxy 403). A página no ar tem **0** menções a Wellness, "sócio fundador" ou "50 mil". Estrutura proposta: `LANDING_PROPOSTA.md`. |
| 3 | Formulário nativo Meta | **Criado, sem anúncio, 0 leads.** | `1687046443148836` "ZION WELLNESS FOUNDERS \| v1 (29/11)", página `576944608845537`, conta `1271873041294684`; Windsor `facebook_leads` por `form_id` (29–30/11): 0 linhas. Meta não permite reler/editar formulário por API: conferir o conteúdo na prévia do Gerenciador. **Risco:** a pergunta exibe "a partir de R$ 50 mil" ao público. |
| 4 | Integração com ClickMax | **NÃO conectada.** | Tags `ZW_*`: `leadsCount` 0, `formsCount` 0, `flowsCount` 0 (`tags_manual_list`); pipeline `ingestConfig: {}`. A chave é manual em Tráfego → Formulários de anúncio (sem API). Pré-requisitos (Meta conectado em Tráfego Pago → Contas, Página marcada, acesso a leads) **não verificados**. Campos `ZW …` criados (5) e lógica testada offline (9 testes). Sem teste real de lead. |
| 5 | WhatsApp imediato | **Configurado como botão da tela final, não testado.** | Destino `wa.me/5548988729883` com texto pré-escrito. É um **botão** (a pessoa precisa tocar), não redirecionamento automático. O número 98872-9883 está **fora do ClickMax**: a conversa não gera registro no CRM. Mensagem da Bela (1061): modelo `investidores_boas_vindas` `814a0a86…` é rascunho, **não enviado à Meta**; sem fluxo. |
| 6 | Pipeline exclusivo | **Criado, vazio, sem regras.** | `c9859bec-765e-4464-995a-43a42856b4f5`, 8 etapas, 0 cards, `attendantIds []`, sem regra de passagem. Etapas × proposta do Comando 02: `PIPELINE_AUDITORIA.md` (nada alterado, aguarda decisão). Zion Investors `05a8c52d…` intacto (2 cards). |
| 7 | Atendimento comercial | **Não estruturado.** | Único posto ativo = Bela `a8a076d4…` (vende R$ 97, canal 1061, piloto automático). Bela · Investidores `ac23f31d…`: status `active`, **sem posto**. Zaya `db450d9a…`: pausada. Nenhum fluxo Wellness (0 fluxos por nome e por tag). Sem responsável, SLA, agenda própria ou tarefa. Instrução de IA em modo sugestão: `AGENTE_IA_WELLNESS.md` (rascunho). |
| 8 | Campanhas geográficas | **Só planejamento.** | `CAMPANHAS_PLANO.md` (C01 Floripa e Grande Floripa; C02 SC excluindo C01; C03 PR, RS, SP, RJ, MG, ES). Windsor (conta 1271873041294684, 7 dias): 0 campanhas com ZWR/WELLNESS/FOUNDERS e gasto (campanha pausada sem gasto pode não aparecer: conferir no Gerenciador). Sem orçamento, público, exclusões, chaves de localização. Teto da frente: R$ 0. |
| 9 | Pendências | Ver abaixo. | |
| 10 | O que falta para ir ao ar | Ver abaixo. | |

## Preservação (verificada hoje)
Nenhum fluxo cita as 8 tags `ZW_*`; todos os fluxos com gatilho de tag estão presos a tag específica; `cd2fa28f…` segue **active** e intocado; deployments: só a Bela · WhatsApp.

## 9. Pendências
**Jurídicas:** parecer sobre oferta de participação societária a público aberto (CVM 86/88/160), "sócio fundador", faixa de R$ 50 mil (parâmetro preliminar, não pode aparecer como condição definitiva), política de serviços financeiros do Meta, e **proibição de falar de rentabilidade**.
**Comerciais:** aprovação do parâmetro de R$ 50 mil; decisão sobre as etapas do pipeline; responsável pelo WhatsApp 98872-9883 e SLA; texto da primeira mensagem; orçamento por frente; quem apresenta o projeto (reunião).
**Técnicas:** ligar a integração nativa (e conferir a conexão do Meta no ClickMax); teste com lead fictício da Ferramenta de Teste do Meta; fluxo Wellness em rascunho (tags por resposta, card no pipeline, tarefa, aviso); decidir hospedagem e publicar a página; formulário v2 sem o valor, se o jurídico pedir; subir criativos ao Meta; resolver divergências (`Bela · Investidores` ativa sem posto, `cd2fa28f` ativo); imagem conceitual aérea; origem e licença das fotos de wellness; dado do Global Wellness Institute (não incluído).

## 10. O que efetivamente falta para colocar a campanha no ar (ordem)
1. **Parecer jurídico** + aprovação comercial dos termos (bloqueia tudo que é público).
2. Fechar o **formulário final** (v1 ou v2 sem o valor) e confirmar na prévia do Meta, incluindo o botão do WhatsApp.
3. **Escolher o conjunto de criativos** (V01 de 8 ou V02 de 9) e confirmar licença das fotos.
4. **Ligar a integração** formulário → ClickMax e **testar** com lead fictício (nenhum fluxo deve disparar; apagar o contato depois).
5. **Pipeline e atendimento:** decidir etapas, definir responsável/SLA no 98872-9883, criar fluxo Wellness (rascunho → ativação com "aprovado").
6. **Página** (se for usada): construir, hospedar e validar; se não, o formulário leva direto ao WhatsApp.
7. **Campanhas pausadas** (C01, C02, C03) com orçamento aprovado, sem sobreposição; revisão do Meta.
8. **"Aprovado"** expresso de Bruno para ativar e para gastar.
