# Zion Sales Machine · Ativação comercial da Bela (R$ 47) · PROPOSTA para aprovação (28/11)

Nada foi ativado nem alterado. Tudo abaixo depende de "aprovado" de Bruno, conforme o CLAUDE.md (ativar automações e disparar mensagens).

## 1. O que existe hoje (ClickMax, levantado em 28/11)
| Peça | ID | Estado | Observação |
|---|---|---|---|
| Agente **Bela** (a única em uso) | `a8a076d4…` | ativa, SDR inbound no 1061 | Nome certo (Bela, um L), transparente sobre IA, R$ 47 único. **Conflitos com a narrativa nova:** diz que a oferta "NÃO inclui reunião… sessão… acompanhamento"; link `infoprodutos-zion.clickmax.space/inscricao` (anúncios usam `www.zionhotelgroup.com/inscricao`); chama o PDF de "Dossiê de Desenvolvimento" (novo nome: Meu Projeto Hoteleiro); cita um vídeo de boas-vindas que não é enviado. |
| Outra "Bela" | `adf143ae…` | rascunho | não usar (duplicidade). |
| "Bela · Investidores" | `ac23f31d…` | ativa, sem posto | operação Investors; fora deste escopo. |
| Jornada 24h | `b1961186…` "[RASCUNHO] ZC47 · Bela · Lead do formulário Meta → 24h" | rascunho | **já é a sequência pedida**: D0 WhatsApp `zc47_abertura_bela` → +30 min e-mail → +2 h WhatsApp `zc47_duvida_bela` → +8 h e-mail → +23 h WhatsApp `zc47_ultima`. Gatilho: etiquetas dos formulários terreno e pousada. Falta o formulário novo. |
| Bela 2h (minha) | `86f796b7…` | rascunho | **duplicaria a jornada**: não ativar; fica de reserva. |
| Pagamento confirmado R$ 47 | `8314da1c…` | ativo | alerta + etiqueta `98a59958…` + tarefa; sem mensagem ao comprador. |
| Não concluiu a compra (R$ 47 e R$ 97) | `477b7177…` | ativo | carrinho abandonado e Pix expirado → **só etiqueta**, nenhuma mensagem. |
| MM47 carrinho / Pix / pós-compra | `845e3b70…` `d98795db…` `50e32512…` | rascunho | são da Mini Mentoria (outra oferta): preservar, não reaproveitar. |
| Ingestão Meta → ClickMax | rotina de outra sessão `trig_01Uydzp4…` | ativa | aceita só os formulários terreno 1627911948376725 e pousada 1127602653227754. **Não inclui o 1341552788042214** da campanha nova. Hoje: Vander entrou sem telefone; Ronaldo (16h13) não entrou. |
| Etiqueta do formulário novo | `98989b7a…` META \| FORM ZC2 INSCRIÇÃO PLATAFORMA | criada | ainda não ligada a nada. |
| Etiqueta atendimento humano | `3cb67b0e…` Em atendimento humano · 9883 | criada | aplicada à mão pela equipe. |

### Modelos de WhatsApp aprovados (canal 1061)
| Modelo | Uso proposto | Observação |
|---|---|---|
| `zc47_abertura_bela` | D0 | Bela, gancho oficial, R$ 47 com reembolso, botão "Acessar a plataforma" e "Não quero receber". |
| `zc47_duvida_bela` | +2 h | dúvida/objeção "não sei responder tudo". |
| `zc47_ultima` | +23 h | último convite, botão direto ao pagamento. |
| `zc_inscricao_bela_v1` | alternativa ao D0 (texto aprovado por Bruno hoje) | sem botão "Não quero receber" (opt-out só por texto). |
| `zc47_retomar_24h` | interessado que não comprou / checkout abandonado | |
| `zc47_pix_pendente` | Pix pendente/expirado | botão "Gerar novo Pix". |
| `zc47_abertura_d0`, `zc47_duvida_2h` | **não usar** | escritos com "Bella". |
Faltam modelos para: pagamento recusado, comprador sem acesso, lead antigo (reativação). Precisam ser criados e aprovados pela Meta (horas a dias).

## 2. Decisões que precisam de Bruno antes de tudo
1. **Sessão estratégica:** os anúncios novos dizem que, concluída a estruturação, a pessoa participa de uma sessão estratégica com a equipe. A Bela hoje nega qualquer sessão. Qual é a regra? (a) toda pessoa que concluir os formulários tem a sessão (conforme agenda); (b) só projetos qualificados. A Bela, a página e os anúncios precisam dizer a mesma coisa.
2. **Link de fechamento:** usar `https://www.zionhotelgroup.com/inscricao` (o que Bruno pediu) em vez de `infoprodutos-zion.clickmax.space/inscricao`.
3. **Nome do entregável:** "Meu Projeto Hoteleiro" no lugar de "Dossiê de Desenvolvimento" nas falas da Bela e nos e-mails.
4. **Integração:** liberar a criação de tarefa agendada nesta sessão, ou pedir na sessão do Funil Zion para incluir o formulário 1341552788042214 e completar telefone pelo campo `phone`.

## 3. Ajustes propostos na Bela (sem criar outra agente)
Trocas pontuais nas instruções (o resto fica como está):
- Link oficial → `https://www.zionhotelgroup.com/inscricao`.
- "Dossiê de Desenvolvimento" → **"Meu Projeto Hoteleiro"**: dossiê personalizado em PDF, construído pelo próprio cliente, com a visão dele, a propriedade, os atributos turísticos, a região, o modelo de empreendimento e os objetivos. Valor próprio, independente de parceria futura.
- Narrativa: "Não estamos vendendo um curso. É a oportunidade de apresentar seu terreno, projeto ou ideia de forma estruturada e profissional, com um produto de valor próprio. Todos os projetos são apresentados exclusivamente pela plataforma Zion Collection." Três funções: Formação, Estruturação, Qualificação.
- Sessão: conforme decisão 1 (substituir "NÃO inclui reunião/sessão").
- Remover a menção ao vídeo de boas-vindas que não é enviado.
- Manter: transparência sobre IA, sem promessa de investimento/sociedade/aprovação, parar ao "não quero receber", passagem para a equipe.

## 4. Jornada D0 a D0+23h (usa o rascunho `b1961186`, sem duplicar)
| Momento | Canal | Peça | Objetivo |
|---|---|---|---|
| D0 imediato | WhatsApp 1061 | `zc47_abertura_bela` | apresentação da Bela e oportunidade de expansão |
| D0 +30 min | e-mail | e-mail com a imagem do card "O que você recebe?" (PDF Meu Projeto Hoteleiro) | demonstração visual do entregável |
| D0 +2 h | WhatsApp | `zc47_duvida_bela` | reforço: a apresentação do projeto é pela inscrição |
| D0 +8 h | e-mail | e-mail "O valor do Meu Projeto Hoteleiro, com ou sem parceria" | valor independente do dossiê |
| D0 +23 h | WhatsApp | `zc47_ultima` | convite ao primeiro passo |
Alterações no rascunho: (1) gatilho também pela etiqueta `98989b7a…`; (2) e-mails reescritos com Meu Projeto Hoteleiro, link `www.zionhotelgroup.com/inscricao` e sessão conforme decisão 1; (3) intervalo entre execuções do mesmo contato de 1 h para 7 dias.
Interrupções (montar no editor do ClickMax, a API não cria condição): **comprou** (etiqueta `98a59958…`) → sai; **respondeu no WhatsApp** → sai e a Bela assume a conversa; **"Não quero receber"/SAIR** → etiqueta ZC \| NÃO RECEBER MENSAGEM e sai de todos os fluxos; **em atendimento humano** (`3cb67b0e…`) → sai. Horário: mensagens entre 8h e 21h (Brasília); o que cair fora espera.
Consentimento: a pergunta de autorização do formulário precisa estar marcada como "sim" (confirmar o nome do campo no primeiro lead real).

## 5. Recuperação (fluxos novos, todos em rascunho até aprovação)
| Situação | Gatilho | Mensagem | Estado |
|---|---|---|---|
| Lead sem resposta | fim da jornada 24h sem resposta | e-mail D+3 (1 toque) | a criar |
| Interessado que não comprou | Bela marca "interessado" e 24h sem compra | `zc47_retomar_24h` | modelo aprovado |
| Checkout abandonado (R$ 47) | `cart.abandonment` oferta 668391e7 | `zc47_retomar_24h` após 1 h | modelo aprovado; fluxo a criar (o atual só etiqueta) |
| Pix pendente/expirado | `pix.expired` oferta 668391e7 | `zc47_pix_pendente` | modelo aprovado; fluxo a criar |
| Pagamento recusado | `checkout.transaction.failed` oferta 668391e7 | modelo novo "tente de novo por Pix ou outro cartão" | modelo a criar |
| Lead antigo elegível | lista de quem autorizou contato e não comprou | modelo novo de reativação R$ 47 (substitui a mensagem de R$ 97 da rotina diária) | modelo a criar; disparo só com aprovação da lista e do texto |
| Comprador sem acesso | pagou e 48 h sem primeiro acesso ao portal | modelo novo de boas-vindas + passo a passo | modelo a criar |
Referências a R$ 97 e R$ 270: remover só dos fluxos da oferta de R$ 47 (ex.: nome do `477b7177…` e a rotina diária de reativação de outra sessão). Produtos independentes (Mini Mentoria, Investors, Bubble) ficam como estão.

## 6. Validação antes de ligar (com contato de teste)
Lead de teste pelo Meta → entra no CRM com telefone e as 12 respostas → etiqueta → D0 chega no WhatsApp → responder → sequência para e Bela responde → link → checkout → Pix gerado → (não pagar) Pix pendente dispara → pagamento de teste (ou simulação) → etiqueta de pagamento → toda a sequência para → "não quero receber" testado. Cada passo registrado com print/ID.

## 7. Indicadores diários (ClickMax + Meta, por criativo)
Leads recebidos (Meta), importados (CRM), atendidos, tempo até o primeiro atendimento, mensagens entregues, respostas, objeções (frases reais, sem nome), cliques no link, checkouts, Pix gerados, pagamentos confirmados, conversão por anúncio (utm_content = nome do anúncio), CPA real = gasto ÷ pagamentos confirmados. Zion Investors em bloco separado.

## 8. Ordem de execução após "aprovado"
1. Integração do formulário novo (decisão 4).
2. Ajustes na Bela (seção 3).
3. Ajustes no rascunho `b1961186` + condições no editor.
4. Teste completo (seção 6).
5. Ativar a jornada; depois os fluxos de recuperação, um por um.
6. Modelos novos enviados à Meta em paralelo.
