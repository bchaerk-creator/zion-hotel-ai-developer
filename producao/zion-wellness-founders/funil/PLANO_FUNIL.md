# Wellness Founders · funil de investidores (29/11/2026)

**Estado: estrutura criada, nada ativo, nada publicado, nenhum anúncio, nenhum disparo, nenhum lead tocado.** Ativar só com "aprovado" de Bruno **e** parecer jurídico (o próprio comando original exige validação jurídica antes da divulgação pública).

## Fluxo desenhado
```
Anúncio (Meta) → formulário nativo (1687046443148836) → tela final → WhatsApp comercial +55 48 98872-9883 (mensagem pré-escrita)
                          └→ lead em Facebook Leads (Windsor `facebook_leads`, página 576944608845537)
                                └→ [A FAZER] ingestão própria → ClickMax: lead + tags ZW_* + card em "Wellness Founders · Investidores"
                                      └→ [A FAZER, só com "aprovado"] modelo WhatsApp da Bela (1061) + tarefa/aviso ao comercial
```

## Criado hoje
| Onde | Item | ID |
|---|---|---|
| Meta (página Zion Glamping Collection, conta Zion Collection 2) | Formulário "ZION WELLNESS FOUNDERS \| v1 (29/11)": nome, telefone, e-mail, cidade, estado + perfil, interesse (Wellness / expansão / os dois), "disponibilidade a partir de R$ 50 mil" (Sim / Ainda não / Prefiro conversar), prazo, autorização de WhatsApp. Alta intenção, pt_BR. Sem rentabilidade, sem promessa. Botão final → WhatsApp 98872-9883. **Não editável: para mudar, criar v2 e arquivar** | `1687046443148836` |
| ClickMax | Pipeline "Wellness Founders · Investidores" (8 etapas: Novo cadastro · Qualificado a partir de R$ 50 mil · Contato no WhatsApp feito · Apresentação agendada · Apresentação realizada · Em negociação · Abaixo do mínimo, nutrir · Sem interesse) | `c9859bec-765e-4464-995a-43a42856b4f5` |
| ClickMax | Tags `ZW_NOVO_LEAD`, `ZW_ORIGEM_META`, `ZW_ORIGEM_WEB`, `ZW_TICKET_50K_MAIS`, `ZW_TICKET_ABAIXO_50K`, `ZW_WHATSAPP_AUTORIZADO`, `ZW_ATENDIMENTO_PRIORITARIO`, `ZW_APRESENTACAO_AGENDADA` | `8c0bb018…`, `d4f71c9d…`, `9b862d8c…`, `155f9ef9…`, `1da44175…`, `070df939…`, `82dcc872…`, `ff87813e…` |
| ClickMax | Campo de lead "ZW Faixa de investimento" | `d4afa4a2-4e51-4e2d-a2cc-d8ed88a0f46b` |

Reaproveitado sem alterar: tags/campos `ZI_*`, Bela · Investidores (rascunho `ac23f31d…`), modelo `investidores_boas_vindas` (draft, não enviado à Meta), projeto "Zion Investors" `1809f361…`. Não mexi no pipeline Zion Investors (`05a8c52d…`), no formulário v3 `2402615837235072` nem nas campanhas Zion Investors Aberto/Lookalike.

## Regras (CLAUDE.md + separação já documentada)
- Lead Wellness **não** entra nos pipelines SDR/plataforma; um contato, uma conversa ativa; quem já comprou R$ 97/Mentoria não recebe disparo, vira tarefa para humano.
- Gatilho do fluxo novo restrito às tags `ZW_*` (nunca o gatilho geral de lead capturado).
- Anúncio: teto atual R$ 0 para esta frente (CLAUDE.md). Campanha, orçamento e ativação só com "aprovado" de Bruno; nasce pausada.

## Pendências e decisões
1. **Jurídico (bloqueia publicar e anunciar):** oferta de participação societária/investimento a público aberto (CVM 86/88/160); a faixa "a partir de R$ 50 mil"; "sócio fundador". **Rentabilidade: não citar** (nem número, nem "retorno", nem "faturar"): é promessa financeira, risco regulatório e de política do Meta para serviços financeiros. Só falar de rentabilidade com parecer jurídico e dados reais auditados.
2. **Landing/hospedagem:** o formulário já leva ao WhatsApp, então o funil funciona sem página. Página `/oportunidades` (Investors) segue no ar e fala de expansão; a de Wellness exigiria merge na `main` (fora da minha branch) e jurídico. Fotos de wellness: confirmar origem e licença antes de hospedar.
3. **Ingestão Meta → ClickMax** (script/rotina própria, sem usar a sincronização do Land Bank) ainda não existe.
4. **Fluxo ClickMax do Wellness:** criar em rascunho depois da ingestão (tags + tarefa + aviso). Atenção: o fluxo do Investors `cd2fa28f…` aparece com modo `active` no ClickMax, embora o mapa o chamasse de rascunho (gatilho: tag `ZI_NOVO_LEAD`). Bruno confirma.
5. Conta e página do Meta (Zion Collection 2 / Zion Glamping Collection) e WhatsApp 98872-9883 como destino: confirmar.
6. Criativos: cards V02 prontos (9). Campanha de leads pausada, conjuntos por região (Florianópolis; SC; PR/RS/SP/Sudeste): criar só com "aprovado" e orçamento definido.
