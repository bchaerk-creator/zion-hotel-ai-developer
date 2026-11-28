# Sincronização · formulário Meta → ClickMax

Leads dos formulários "Land Bank | Diagnóstico do terreno" (Meta Lead Ads, página 576944608845537) enviados ao link de captação do ClickMax e marcados com a tag `META | FORM LAND BANK`, que dispara o fluxo "Club · Lead do formulário Meta → Zaya abre a conversa (menu) + lembrete em 48h".

- `processados.json`: ids do Meta e do ClickMax já sincronizados (sem dados pessoais).
- Tarefa agendada na sessão do Claude: a cada hora (minuto 17), puxa os leads novos via Windsor e envia ao ClickMax; a tag não é aplicada entre 22h e 8h.
- Disparo inicial dos 74 leads: agendado para 07/11/2026 às 9h (Brasília).

## Canais de WhatsApp (configuração oficial de 28/11/2026, ver `producao/zion-collection/CONTROLE_OPERACIONAL_ZC.md`, seção 0)
- **+55 48 98872-9883**: WhatsApp oficial da Zion Collection, atendimento humano; é o destino dos botões finais dos formulários do Meta. Não trocar.
- **+55 48 6137-1061**: WhatsApp da Bela (automatizado), canal ClickMax `96346b98…`.
- Esta sincronização deve registrar no CRM todo lead do Meta, tenha ele clicado ou não no WhatsApp, e não deve reaplicar a etiqueta de formulário em quem já entrou pela integração nativa do ClickMax (dedupe pelo id do lead Meta). Formulário da campanha atual: 1341552788042214 (etiqueta `98989b7a…`).
