# Integração Meta → ClickMax · Wellness Founders (preparação, 29/11/2026)
**Nada ligado.** Formulário `1687046443148836` · conta Meta `1271873041294684` (Zion Collection 2) · página `576944608845537` (Zion Glamping Collection).

## Mecanismo disponível (verificado)
| Item | Resultado |
|---|---|
| **Integração nativa do ClickMax** (Tráfego → Formulários de anúncio; [docs](https://docs.clickmax.io/features/traffic/receive-lead-ads)) | Recomendada. Liga-se **por formulário** (chave na tela): cada envio vira contato "em segundos", com origem "Formulário de anúncio (Meta)", `utm_source` instagram/facebook, `utm_medium=lead_ads`, `utm_campaign`/`utm_content` = nome da campanha e do anúncio, tags definidas no formulário, mapeamento pergunta → campo, reenvio automático, aba "Leads recebidos" (Recebido / Nos Contatos / Falhou / Ignorado). **Não há ferramenta de API para ligar:** é um clique na tela, e só deve ser dado com "aprovado". |
| Pré-requisitos (a conferir na tela) | Meta conectado em Tráfego Pago → Contas com a Página marcada; quem conectou é administrador da Página com acesso a leads; clicar "Atualizar formulários" para o formulário novo aparecer. Não consegui ver essa conexão por API. |
| **Autenticação Windsor** (leitura/conciliação) | OK: conector `facebook_leads`, página `576944608845537` acessível; consulta por `form_id` do formulário novo retornou 0 linhas (esperado: sem anúncio). |
| Webhook próprio do Meta (`leadgen`) | Exige app Meta + inscrição da página + token: **não existe neste ambiente**. Fica como plano B só se a integração nativa falhar. |
| Script próprio | Não necessário. Este repositório traz só o mapeamento, as regras e os testes (`ingestao/`), úteis para conciliar e auditar. |

## Verificações pedidas
| Requisito | Estado |
|---|---|
| Identificação exclusiva do formulário | `form_id` = `1687046443148836`; `mapLead` recusa qualquer outro `form_id`; a integração nativa liga por formulário. |
| Mapeamento de todos os campos | `ingestao/mapeamento.json`: nome, telefone, e-mail, cidade, estado (nativos) + perfil, interesse, faixa 50 mil, prazo, WhatsApp → campos `ZW …` (criados em 29/11: `0d439dd1…`, `fa7087ec…`, `d4afa4a2…`, `4f37f34a…`, `f0306d03…`). **Na janela "Conectar formulário", escolher cada destino; não deixar a resposta cair em campo de outro funil.** |
| Campanha, conjunto, anúncio | Nativa: **nomes** (`utm_campaign`, `utm_content`). Windsor `facebook_leads` traz `campaign_id`, `adset_id`, `ad_name` (**sem `ad_id`**). IDs do anúncio só pela API Graph (não disponível aqui). Registrar nomes padronizados `ZWR | FOUNDERS | …`. |
| Origem do lead (sem depender de tag) | Campo nativo **Origem = Formulário de anúncio (Meta)** + UTMs + id do lead Meta na conciliação. As tags `ZW_*` são só rótulo operacional, **não** a prova de origem. A origem só é gravada em contato novo. |
| Data e horário | Windsor `created_time` (UTC) → conversão para America/Sao_Paulo no `mapLead`; ClickMax guarda a data de criação do contato e de recebimento na aba "Leads recebidos". |
| Consentimento | Pergunta `whatsapp_ok` → campo **ZW Autoriza WhatsApp**. Regra testada: mensagem automática **só** se "Sim" **e** telefone válido. Consentimento de tratamento: política de privacidade `zionhotelgroup.com/privacidade` no formulário. Tag condicional por resposta não existe na integração nativa (tags são fixas por formulário): a tag `ZW_WHATSAPP_AUTORIZADO` e as de faixa dependem de um fluxo (rascunho a criar) que leia os campos. |
| Duplicados | Nativo: se e-mail ou telefone já existem, o lead **entra no contato existente** (não cria outro). Normalização E.164 testada. |
| **Risco de contaminação (decidir antes de ligar)** | Contato que já está em outros funis recebe os campos mapeados. Nome/e-mail/telefone/cidade/estado nativos podem **atualizar** dados do contato existente (comportamento não documentado). Mitigação: mapear só campos `ZW …` + contato; testar com contato fictício; ver "Teste" abaixo. |
| Falhas | Nativa: várias tentativas, depois "Falhou" na aba Leads recebidos. Rotina diária de conciliação (abaixo). Lead sem e-mail/telefone = "Ignorado". |
| Conciliação Meta × ClickMax | `reconciliar()` (testada): compara ids do Windsor com contatos do ClickMax e aponta faltando, presentes, duplicados no Meta, ignorados e quem já está em outro funil. Rodar com export do Windsor (`facebook_leads`, `form_id`) e a busca de leads do ClickMax. |
| Dados de contatos de outros pipelines | Nada é movido ou apagado. Regra: o funil Wellness só **acrescenta** campos/tags `ZW_*` e **um card próprio** no pipeline Wellness. |

## Segurança contra acionamento de fluxos existentes (verificado em 29/11)
- Nenhum fluxo cita as 8 tags `ZW_*` (consulta por `tagIds`: 0 resultados).
- Os 6 fluxos ativos com gatilho "tag aplicada" estão **presos a uma tag específica** (`tagId EQ …`): ZC47 Perfil Pousada, ZC47 Perfil Terreno, ZC47 Questionário, ZC47 Dossiê, Método Zion Comprou, Zion Investors `cd2fa28f` (tag `ZI_NOVO_LEAD`, `046bec8d…`). Nenhum usa `ZW_*`.
- Gatilho "lead capturado": "NM · Caminho A" (preso ao funil `5ac0c898…`) e "Entrada de Lead — Meta → CRM → Funil" (`e7e2dbd9…`, ativo mas **sem nenhuma ação**, só o gatilho). Sem efeito sobre o lead Wellness. Reconferir antes de ligar.
- Agente Bela `a8a076d4` (ativo, autopilot) responde no canal 1061 (`96346b98…`): o botão do formulário leva ao WhatsApp **98872-9883**, fora do ClickMax, então não passa pela Bela.

## Teste (sem disparo e sem contato de teste em fluxo comercial)
1. **Feito:** `node ingestao/test_ingestao.js` → 9 testes, 0 falhas (dados fictícios; sem rede).
2. **A fazer com "aprovado":** com a integração ainda **desligada**, criar lead de teste na Ferramenta de Teste de Leads do Meta (formulário `1687046443148836`, dados fictícios, telefone que não exista no CRM); ligar a chave só depois, com tags `ZW_NOVO_LEAD` + `ZW_ORIGEM_META`; conferir em "Leads recebidos", no contato (origem, UTMs, campos ZW) e que **nenhum** fluxo executou (`flows_executions_list`); apagar o contato fictício.
3. Conferir que os campos `ZW …` aparecem no Windsor depois do 1º lead (o catálogo só lista as chaves já recebidas: `faixa_50k`, `whatsapp_ok` ainda não existem lá).
