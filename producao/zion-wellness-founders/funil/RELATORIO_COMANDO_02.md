# Relatório · Comando 02 · Zion Wellness Retreat Founders (29/11/2026)
**Nada publicado, ativado, disparado ou investido.** Nenhuma estrutura existente foi alterada (Zion Investors, Zion Collection, campanhas, pipelines, agentes, automações, formulários). Fluxo `cd2fa28f…` intocado.

## 1. O que já existia (conferido, só leitura)
Fluxo Investors `cd2fa28f` (modo **active**, gatilho tag `ZI_NOVO_LEAD`); 6 fluxos ativos com gatilho de tag, todos presos a tag específica; pipeline Zion Investors `05a8c52d` (2 cards); formulário v3 `2402615837235072`; Bela `a8a076d4` (único posto ativo, canal 1061); Bela · Investidores `ac23f31d` (sem posto); página `/oportunidades`.

## 2. O que foi preparado (tudo inativo)
| Item | Referência |
|---|---|
| Formulário Meta (29/11, 1ª rodada) | `1687046443148836` |
| Pipeline (8 etapas, 0 cards) | `c9859bec-765e-4464-995a-43a42856b4f5` |
| 8 tags `ZW_*` | ver `PLANO_FUNIL.md` / `ingestao/mapeamento.json` (IDs conferidos contra o ClickMax) |
| 5 campos de lead `ZW …` (faixa, perfil, interesse, prazo, autoriza WhatsApp) | `d4afa4a2…`, `0d439dd1…`, `fa7087ec…`, `4f37f34a…`, `f0306d03…` |
| Mapeamento, regras e conciliação (código) | `ingestao/ingestao.js`, `mapeamento.json` |
| Integração Meta × ClickMax (mecanismo, mapa, riscos, teste) | `INTEGRACAO_META_CLICKMAX.md` |
| Auditoria do pipeline × proposta | `PIPELINE_AUDITORIA.md` (nenhuma etapa alterada) |
| Agente de IA: levantamento + instrução em modo sugestão | `AGENTE_IA_WELLNESS.md` |
| Três frentes geográficas | `CAMPANHAS_PLANO.md` |
| Landing (estrutura e narrativa) | `LANDING_PROPOSTA.md` |
| Carrossel `ZWR | FOUNDERS | CARROSSEL C | V01` (8 PNGs + prévia) | entregue na conversa (não está no repositório) |

## 3. O que foi testado
- `node ingestao/test_ingestao.js`: **9 testes, 0 falhas** (dados fictícios; sem rede, sem ClickMax, sem Meta, sem mensagem). Cobrem telefone, e-mail, consentimento, etapa preliminar, formulário errado, lead sem contato, duplicados e conciliação.
- Leitura: nenhum fluxo cita `ZW_*`; gatilhos de tag restritos; consulta Windsor ao formulário novo: 0 leads (autenticação OK).
- **Não testado:** envio real de lead (exige a Ferramenta de Teste de Leads do Meta + ligar a integração) e a conexão do Meta no ClickMax (sem API para ver).

## 4. O que permanece inativo
Integração nativa (chave do formulário desligada), qualquer fluxo Wellness (nenhum criado), agentes/respostas/follow-ups, campanhas, conjuntos, anúncios, orçamento, landing, pixel de lead.

## 5. Falhas e divergências encontradas
1. `cd2fa28f` está **ativo**; o mapa o chamava de rascunho.
2. `Bela · Investidores (rascunho)` está **ativa** (sem posto); Zaya está **pausada** (o mapa dizia ativa).
3. O formulário Meta v1 **pergunta "a partir de R$ 50 mil"**: o valor fica visível a quem preencher. A etapa 2 do pipeline também carrega o valor (interno).
4. Windsor não traz `ad_id`; `faixa_50k` e `whatsapp_ok` só aparecem no catálogo depois do 1º lead.
5. Não há API para ligar a integração nativa; o comportamento sobre contato já existente (sobrescrever nome/telefone?) não é documentado: testar com contato fictício.
6. Fluxo "Entrada de Lead — Meta → CRM → Funil" está ativo e vazio (só gatilho).
7. Push de PNGs/ZIP com as fotos foi **negado** pelo classificador; nada de imagem foi para o repositório público.

## 6. Dependências e pendências de validação
Parecer jurídico (participação societária, "sócio fundador", faixa R$ 50 mil, política de serviços financeiros do Meta); aprovação comercial do parâmetro de R$ 50 mil; origem e licença das fotos de wellness; confirmação de uso de fotos com pessoas; dado do Global Wellness Institute (não incluído); imagem conceitual aérea do empreendimento (ainda não recebida); decisão: aplicar ou não a proposta de etapas; decisão sobre formulário v2 com faixas neutras; confirmar conta/página Meta e o WhatsApp 98872-9883; decidir hospedagem da landing; orçamento por frente.

## 7. Próximos passos (só com "aprovado" + jurídico)
(1) escolher as etapas; (2) teste do Meta com lead fictício, integração ainda desligada; (3) ligar a chave; (4) fluxo Wellness em rascunho (tags por resposta, card, tarefa, aviso); (5) campanhas pausadas; (6) landing.
