# Funil de ativação dos leads · Zion Collection R$ 47 (pesquisa, 30/11/2026)

Sessão Funil Zion. **Só leitura e proposta. Nada foi enviado, ativado, movido ou alterado.** Ativar qualquer parte exige "aprovado" de Bruno. Sem dados pessoais neste arquivo. Marcação: **[E]** lido agora no ClickMax ou no repositório, **[H]** hipótese, **[NC]** não confirmado.

## 1. Retrato da base hoje [E]
- Funil Zion: 274 cards abertos. Maiores etapas: "Janela fechada · ligar" 100; "Não respondeu / Acumulados" 86; "Leads de hoje" 13; "Precisa de investimento" 13; "Zaya qualificando" 11; "Reunião agendada" 20; "Reunião feita" 9; "Comprou o acesso à plataforma" 6.
- Origem Meta: 259 contatos (segmento HIB 01). Etiquetas: FORMS FACEBOOK NATIVO 194; META FORM LAND BANK 106; INSCRIÇÃO 270 LEAD DO FORMULÁRIO 81 (todos sem compra); ZC2 INSCRIÇÃO PLATAFORMA 6.
- Base antiga: 2.925 contatos (e-mail), com lotes de reativação de 261 (quente) e 2.621 (restante). Engajamento medido pelo ClickMax: 0,04% a 2,7%.
- Canal: WhatsApp 1061 com a Bela (SDR) ativa. Modelos aprovados: `zc47_abertura_bela`, `zc47_duvida_bela`, `zc47_ultima` (texto com imprecisão leve), `zc_inscricao_bela_v1`, `zc47_retomar_24h`, `zc47_pix_pendente`. Em rascunho: `zc47_reativacao_lead`, `zc47_comprador_acesso`, `zc47_pagamento_recusado`.
- Já existe e está **desligado**: jornada 24h da Bela `b1961186` (rascunho), segmentos HIB 01 a 14, fluxo de educação em rascunho.
- Fluxos ativos que ainda falam de R$ 97 / R$ 270 / Zaya: ver CONTROLE seção 6 e `FUNIL_HIBRIDO.md` seção 5. Corrigir **antes** de qualquer disparo em massa.

## 2. Recomendação: funil em camadas por estado do lead, não um funil único
Um único funil para todos erraria o preço, a narrativa e a janela do WhatsApp. A ordem de entrada é: **excluir primeiro, depois qualificar, depois falar pelo canal certo**.

| Camada | Quem | Tamanho [E] | Caminho | Canal | Aprovação |
|---|---|---|---|---|---|
| 0 · Exclusão (sempre) | Compradores, reunião agendada ou feita, atendimento humano, "não receber", sem consentimento | 6 + 29 + etiquetas | Fora de qualquer automação comercial | nenhum | já em vigor |
| 1 · Lead novo da campanha ZC2 | Form 1341552788042214 | 6 (e 5 pendentes de entrada) | Jornada 24h da Bela: D0 WhatsApp, +30 min e-mail, +2h WhatsApp, +8h e-mail, +23h WhatsApp | WhatsApp + e-mail | ligar integração nativa "só novos"; interrupções no editor; teste ponta a ponta |
| 2 · Lead de inscrição R$ 270 sem compra | 81 (HIB 14) | 79 elegíveis | Reativação honesta: a oferta mudou para R$ 47, pagamento único, 7 dias de reembolso, entregável Meu Projeto Hoteleiro. Uma mensagem, uma lembrança, para | WhatsApp (modelo novo aprovado) + e-mail | aprovar texto e modelo `zc47_reativacao_lead` |
| 3 · Lead de terreno e pousada (formulários Meta) | 106 + 14 | por perfil | Mesma jornada, com a etiqueta de perfil já aplicada pela automação (ZC PERFIL TERRENO / POUSADA) para personalizar a primeira linha | WhatsApp + e-mail | idem camada 1 |
| 4 · Quente de conversa | "Janela aberta" 1, "Janela fechada · ligar" 100 | 101 | **Humano primeiro**: a equipe liga ou responde, a Bela só apoia | WhatsApp humano 9883 / ligação | rotina de equipe, sem disparo |
| 5 · Base antiga | 2.925 | lote 1 de 261 primeiro | Só e-mail, em lotes pequenos, medindo reclamação antes de aumentar | e-mail | aprovar lote e texto |
| 6 · Compradores | 6 | Meu Projeto Hoteleiro, onboarding, pesquisa no dia 30, oferta complementar só depois do uso | e-mail | já existe plano em `RELACIONAMENTO_BASE.md` |

## 3. Por que esta ordem [H, a validar com dados]
1. **Janela de 24 h do WhatsApp:** quem falou com a equipe nas últimas 24 h não deve receber modelo frio; a camada 4 e as interrupções protegem isso.
2. **Preço certo para cada história:** os 81 leads vieram de anúncios que citavam R$ 270; reencontrá-los com R$ 47 sem explicar a mudança gera desconfiança.
3. **A Bela já é o SDR oficial**; a Zaya e os fluxos antigos não devem competir pelo mesmo contato (CONTROLE seção 4: 1 execução por contato a cada 7 dias).
4. **Fluxo de maior retorno esperado:** camadas 1 e 4 (lead novo e lead que já conversou). A camada 5 tem o menor retorno por contato e o maior risco de reputação do e-mail.

## 4. Bloqueios antes de ligar qualquer coisa
1. Montar no editor do ClickMax as interrupções de cada envio (a API não cria; ver CONTROLE seção 8).
2. Corrigir ou pausar os fluxos que citam R$ 97, R$ 270 ou Zaya e atingem as mesmas etiquetas (`FUNIL_HIBRIDO.md` C1 a C5).
3. Aprovação do Meta para `zc47_reativacao_lead` (e texto aprovado por Bruno).
4. Confirmar consentimento e telefone válido por camada **[NC]**: não medi quantos dos 274 têm WhatsApp utilizável nem consentimento registrado. Essa contagem decide o tamanho real do disparo e precisa vir antes.
5. Teste ponta a ponta com contato de teste (compra, Pix pendente, recusa, interrupção por resposta).
6. Integração nativa do Meta com "Só os novos" ou a rotina horária cobrindo o formulário 1341552788042214.

## 5. Medição
- Por camada e por coorte de entrada: resposta, clique na inscrição, checkout efetivo, Pix gerado, pago, reembolso, descadastro, reclamação.
- Comparar custo por venda com R$ 47 menos taxas; faturamento não é lucro. Compra de teste não conta.
- Não declarar vencedora uma camada com menos de ~30 contatos expostos **[H]**.

## 6. Decisões que dependem de Bruno
1. Autorizar o desenho em camadas acima, ou escolher só uma camada para começar (recomendo 1 e 4).
2. Aprovar a entrada dos 5 leads pendentes do formulário 1341552788042214 e a inclusão desse formulário na rotina horária.
3. Aprovar o texto e a submissão do modelo `zc47_reativacao_lead`.
4. Decidir o que fazer com os fluxos ativos que ainda falam de R$ 97 / R$ 270 / Zaya.
