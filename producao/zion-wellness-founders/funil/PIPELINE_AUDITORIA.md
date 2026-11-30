# Pipeline Wellness Founders · auditoria das etapas (29/11/2026)
Pipeline `c9859bec-765e-4464-995a-43a42856b4f5`: **vazio (0 cards)**, sem automações. **Nenhuma etapa foi alterada.** Abaixo, as diferenças para decisão.

| # | Proposta (Comando 02) | Etapa existente equivalente | Diferença |
|---|---|---|---|
| 1 | Novo investidor | 1 · Novo cadastro (Meta ou site) | só o nome |
| 2 | Aguardando qualificação | — | **não existe**: hoje o cadastro entra na 1 e a classificação sai da pergunta da faixa; quem responde "Prefiro conversar" não tem etapa |
| 3 | Investidor qualificado | 2 · Qualificado · a partir de R$ 50 mil | o nome atual **exibe o valor** (interno, mas o valor ainda é parâmetro preliminar) |
| 4 | Abaixo do mínimo de investimento | 7 · Abaixo do mínimo · nutrir | posição e nome |
| 5 | Primeiro contato | 3 · Contato no WhatsApp feito | o atual prende o canal; "primeiro contato" também cobre ligação |
| 6 | Reunião agendada | 4 · Apresentação agendada | nome |
| 7 | Projeto apresentado / negociação | 5 · Apresentação realizada + 6 · Em negociação | a proposta **funde duas etapas** |
| 8 | Sócio fundador formalizado | — | **não existe**; só pode ser usada com formalização efetiva |
| — | (não prevista) | 8 · Sem interesse / descartado | no ClickMax, perda é **status do card** (`lost` + motivo), não etapa: pode sair do quadro |

## Recomendação (aguarda aprovação)
Adotar a proposta e acrescentar o que ela não cobre: renomear 1, 3 (sem o valor), 4, 5, 6; criar "2 · Aguardando qualificação" e "8 · Sócio fundador formalizado"; fundir 5+6 em "7 · Projeto apresentado / negociação"; arquivar "Sem interesse / descartado" e tratar perda como status `lost` com motivo (lista de motivos em `pipelines_settings_update`). Como o pipeline está vazio, a troca não move nenhum card.
**Trava da última etapa:** usar o card em `won` e a etapa 8 **somente** com formalização: criar campo obrigatório "ZW Formalização (documento e data)" e regra de passagem (`stage_rules_upsert`) na etapa 8; só um responsável humano move.
**Valor de R$ 50 mil:** parâmetro **preliminar**, sujeito a aprovação comercial e jurídica; não aparece como condição definitiva em nenhuma peça pública. Atenção: o formulário v1 do Meta **pergunta** "disponibilidade a partir de R$ 50 mil" (exibido a quem preencher). Se o jurídico preferir, criar o formulário v2 com faixas neutras e arquivar o v1 **antes** de qualquer anúncio.
