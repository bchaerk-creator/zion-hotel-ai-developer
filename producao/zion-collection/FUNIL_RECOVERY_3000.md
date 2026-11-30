# ZION RECOVERY 3000 | DO TERRENO AO PROJETO · estratégia de demonstração de valor (rascunho, 30/11/2026)

Sessão Funil Zion. **Tudo em rascunho. Nada foi enviado, ativado, movido ou aplicado a lead.** Disparo real só com "aprovado" de Bruno. Marcação: **[E]** evidência lida agora, **[NA]** arquivo existe mas **não assisti nem abri o conteúdo**, **[H]** hipótese, **[NC]** não confirmado. Sem dados pessoais neste arquivo.

## 1. O que foi criado no ClickMax (workspace `e87e8ba9…`)
| Peça | ID | Estado |
|---|---|---|
| Fluxo `[RASCUNHO] ZION RECOVERY 3000 \| DO TERRENO AO PROJETO` | `662a8649-32ca-4de7-9e6c-1ec32a032f7e` | **rascunho**, `flows_validate` válido (19 passos, 1 aviso: o último passo não tem próximo, intencional). Entrada **manual**: ninguém entra sozinho. Nenhuma etapa envia mensagem: são marcadores e esperas de 24 h. Caiu no projeto padrão `4cb0c346…`; mover para "Infoprodutos Zion" se preferir. |
| Etiqueta `RECOVERY3000 \| GRUPO A · tradicional` | `07279579-b824-40e8-a53c-5ea8e6e6a5e4` | criada, sem uso |
| Etiqueta `RECOVERY3000 \| GRUPO B · demonstração` | `f44d73fe-286b-454d-9324-599f18ab2722` | criada, sem uso |
| Etiqueta `RECOVERY3000 \| GRUPO C · expansão + demonstração` | `414299e5-f81c-485f-b045-08b4a5254f88` | criada, sem uso |

Reversão: `flows_delete` no fluxo; `tags_delete` nas três etiquetas. Nada mais foi tocado (Bela, jornada 24h `b1961186`, modelos, campanhas, rotina horária ficam como estão).

**O que a API não deixa montar (fazer no editor):** passos de **Condição** (elegibilidade, janela do WhatsApp, "respondeu", "comprou") e o **Randomizer** A/B/C; o `flows_graph_apply` recusou o formato de condição (limitação já registrada em `FLUXOS_HIB.md`). Por isso os passos 0 e "sorteio" são marcadores com a regra escrita. Os envios (WhatsApp e e-mail) também **não** foram ligados: três modelos novos ainda não existem aprovados (seção 6).

## 2. Princípio
Não vender o acesso: vender o **conhecimento, o direcionamento e a capacidade de organizar profissionalmente um projeto hoteleiro**, mostrando o produto antes do preço. Cada mensagem entrega **um** material que responde **uma** dúvida. Preço, periodicidade (pagamento único) e entregáveis são confirmados antes de qualquer condição comercial.

## 3. ECROI aplicado (resumo; a skill ECROI fica como referência)
| Etapa ECROI | Objetivo na conversa | Como a Bela conduz |
|---|---|---|
| 1 Espelhamento | O lead se reconhece | Descreve a situação dele com as palavras que ele usou no formulário (terreno, pousada, sem capital, sem projeto). Uma frase, sem preço. |
| 2 Colapso da crença | "Só falta dinheiro" deixa de ser a única explicação | Pergunta e mostra que, sem projeto, orçamento e viabilidade, fica mais difícil conversar com qualquer parceiro ou banco. Sem prometer que haverá parceiro. |
| 3 Reconhecimento | Admite a necessidade de conhecimento e estrutura | Pergunta qual é a maior dificuldade (capital, projeto, orçamento, viabilidade, por onde começar) e devolve a resposta dele. |
| 4 Orientação | Vê o entregável antes de comprar | Um material por dificuldade (seção 5). |
| 5 Implementação | Inscreve-se | Confirma R$ 47, pagamento único, Pix/cartão à vista, reembolso de 7 dias, entregável; só então o link `https://www.zionhotelgroup.com/inscricao`. |

## 4. Auditoria dos ativos [E]
Lido pelos nomes e pastas do repositório. **Não abri os vídeos nem os PDFs**; antes de usar qualquer um, alguém precisa assistir e conferir que fala R$ 47, "Meu Projeto Hoteleiro" e não promete investimento.

| Ativo | Onde está | Objeção que ajuda a responder | Situação |
|---|---|---|---|
| Página de inscrição (landing R$ 47) | `docs/p/adbc67069af26ae0/landing-zc47/pagina.html` (+ telas: painel, ficha, aula, pilar, agenda, perguntas, boas-vindas) | "O que é? É curso?" "Quanto custa?" | existe; servida em `www.zionhotelgroup.com/inscricao` [NC ao vivo] |
| Checkout vigente | oferta `668391e7…`, checkout `infoprodutos-zion.clickmax.space/checkout-zion-47` | "É seguro? Posso desistir?" | oferta aprovada (CONTROLE §1) [NC ao vivo] |
| Vídeo da plataforma | `docs/zion-collection/club/video/plataforma-v02.mp4` (e versão WhatsApp) | "Como é por dentro?" | [NA] confirmar que mostra a plataforma de R$ 47 e não o Club |
| Tutoriais em vídeo das fichas | `docs/trilha1/videos/tutoriais/` (Marco Zero, Pilares 1 a 7, mapa de direcionamento, kit do investidor, 2 planilhas) | "Não sei por onde começar" "Isso é difícil?" | [NA] 15 vídeos |
| Mapa de direcionamento | tutorial + `docs/trilha1/materiais/mapa-direcionamento` | "O que fazer primeiro?" | [NA] |
| Dossiê demonstrativo | `producao/zion-collection/sales-machine/dossie-demo/dist/Meu-Projeto-Exemplo*.pdf`; `docs/p/adbc67069af26ae0/meu-projeto-hoteleiro/exemplo-ficticio.pdf` e `prancha-1080x1350.png` | "O que eu recebo?" | existe; **é exemplo fictício** e deve sempre ser rotulado assim. O D1 real gera PDF no aparelho do aluno e fica sem foto e sem logo (auditoria de 28/11) |
| Carrosséis comerciais | `docs/ads/zc47-carrossel/`, `docs/ads/form47/` (cards "dossiê", "o que recebe", "jornada"), `docs/ads/venda-carrossel-c/` | "Mostra o produto", "Qual a jornada?" | existem; usar só cards com R$ 47 |
| Vídeos institucionais e de dor | `docs/videos-web/videos/` (16), `docs/trilha1/trailer/` (dor: capital, medo, parceiro, começar, parada) | "Não tenho capital", "Por onde começar", "Quem é a Zion" | [NA] |
| Vídeos de operação | `docs/videos-web/videos/06`, `10`, `11` (tour das operações, Floripa, "Zion por dentro") | "A Zion é confiável?" | [NA] |
| Cases reais da Zion | `docs/cases/index.html` (Zion Bubble Urubici e Florianópolis; avaliações listadas na página) | prova de que a Zion opera | são **cases da operação da Zion**, não de alunos nem de projetos de terceiros |
| Kit de captação / mapa de fontes de capital | `docs/p/adbc67069af26ae0/kit-captacao/` (xlsx em branco e com exemplo) | "Não tenho capital" | exemplo marcado como exemplo |
| Webinário | imagens de capa em `docs/assets/webinario/` | convite | **módulo de webinars do ClickMax desligado** (`RELACIONAMENTO_BASE.md`); sem webinário gravado |

## 5. Material certo para a dúvida certa (um por vez)
| Dificuldade que o lead declara | Material (passo 3) | Passo 4 |
|---|---|---|
| "Não sei por onde começar" | tutorial da ficha Marco Zero + mapa de direcionamento | dossiê de exemplo |
| "Falta capital" | vídeo "tenho terra, não tenho capital" + mapa das fontes de capital (exemplo) | página 7 do dossiê de exemplo |
| "Não tenho projeto/orçamento" | tutorial da planilha de orçamento de abertura | dossiê de exemplo |
| "Não sei se vale a pena" | tutorial da planilha de viabilidade | dossiê de exemplo |
| "Não confio / não conheço a Zion" | tour das operações + `docs/cases` | tela da plataforma |
| Sem resposta | um único e-mail com a prancha do dossiê de exemplo, rotulada como exemplo | encerra |

## 6. O que ainda precisa ser produzido (não existe hoje)
1. **Caso real documentado de aluno ou cliente.** Vendas da oferta R$ 47: 0 [E, até 28/11]. Enquanto não houver, usar só a demonstração do produto e os cases da operação Zion. **Não inventar depoimento.**
2. **Depoimento autorizado por escrito** (fluxo no dia 30 já desenhado em `RELACIONAMENTO_BASE.md`).
3. **Vídeo curto (60 a 90 s) de gravação de tela da plataforma de R$ 47**, com a regra da sessão estratégica definida, se o `plataforma-v02` não servir.
4. **Dossiê de exemplo com identidade oficial** (o D1 usa fontes e cores fora da paleta; sem logo, sem foto) [E, auditoria 28/11].
5. **Três modelos de WhatsApp novos**, aprovados pelo Meta: reativação (`zc47_reativacao_lead`, em rascunho), "qual é a sua maior dificuldade" (pergunta com botões), "mostrar um exemplo" (envio do material). Os aprovados hoje (`zc47_retomar_24h`, `zc47_pix_pendente` etc.) servem à recuperação, não à reativação fria.
6. **Convite ao webinário:** ligar o módulo ou usar aula ao vivo por link; data, tema e gravação definidos por Bruno.
7. ~~Regra oficial da sessão estratégica~~ **Já definida:** Bruno aprovou a regra em 28/11 e ela está na Bela ativa (quem concluir integralmente a estruturação pode agendar sessão estratégica, mediante agendamento e disponibilidade; não é mentoria; investimento e parceria não são garantidos). Eu a tratei como pendente por ter lido `BELA_MAQUINA_VENDAS_47.md`, que é anterior. Correção feita em 30/11.

## 7. Jornada (versão do fluxo rascunho)
Passo 0: elegibilidade → sorteio A/B/C → 1 reativação → (24 h) 2 identificar a dificuldade → (24 h) 3 demonstração → (24 h) 4 dossiê de exemplo → (24 h) 5 benefícios profissionais → (24 h) 6 avaliação pela Zion (só grupo C, após regra definida) → (24 h) 7 conversão R$ 47 → 8 recuperação de checkout → 9 convite ao webinário (só interessado que não comprou).

**Adaptação:** a cada resposta a Bela sai do relógio e segue a conversa (no editor, ramo "respondeu" encerra a espera e entrega para a Bela); quem pedir para parar recebe a etiqueta `ZC | NÃO RECEBER MENSAGEM` e sai de todos os fluxos. Esperas de 24 h no rascunho são o teto, não uma promessa: a regra é "uma mensagem, só se não respondeu e não comprou".

**Recuperação de checkout (passo 8)** é um fluxo **separado**, por evento de carrinho abandonado e Pix expirado da oferta `668391e7`, com os modelos já aprovados; hoje o fluxo `477b7177…` só aplica etiqueta. O passo 8 do rascunho é apenas um lembrete do desenho.

## 8. Instruções complementares para a Bela · **GRAVADAS em 30/11 (aprovado por Bruno)**
Seção `DEMONSTRAÇÃO DE VALOR` acrescentada à persona da Bela oficial `a8a076d4…` (o resto do texto e as regras de passagem para a equipe ficaram idênticos; efeito imediato nas conversas). Conteúdo:
1. Não venda só o acesso. Venda o conhecimento, o direcionamento e a capacidade de organizar profissionalmente um projeto hoteleiro.
2. Demonstre antes de ofertar: sempre mostre um material que responda à dúvida atual antes de falar de preço.
3. Se o cliente não vê valor, pergunte e identifique qual benefício ainda não percebeu (entregável, direcionamento, organização profissional) e mostre só esse.
4. Nunca prometa investidores, financiamento, aprovação, sociedade, parceria ou rentabilidade. Use a frase: "Sujeito à análise e à agenda. Parceria e investimento não são garantidos."
5. Antes das condições: confirme preço (R$ 47), periodicidade (pagamento único), formas (Pix ou cartão à vista), reembolso de 7 dias e o entregável (Meu Projeto Hoteleiro).
6. Exemplo de dossiê é sempre "exemplo fictício".
7. Pare ao primeiro "não quero receber" e passe para a equipe quando o lead pedir atendimento humano.
8. O link oficial, o nome "Meu Projeto Hoteleiro" e a regra da sessão já estavam na Bela desde 28/11.

## 9. Teste comercial A/B/C
| Grupo | Narrativa | Material |
|---|---|---|
| A | Tradicional: mensagem de reativação com a oferta e o link, sem demonstração | só link |
| B | Demonstração da plataforma e do dossiê (passos 3 a 5) | um material por dificuldade + dossiê de exemplo |
| C | Oportunidade de desenvolvimento e expansão Zion (passo 6, com a regra da sessão e o aviso) **mais** a demonstração de B | igual a B + enquadramento da Zion |

**Desenho [H, validar antes]:** alocação aleatória 1/3 por contato (Randomizer do ClickMax), etiqueta de grupo aplicada na entrada; mesma janela de tempo e mesmo horário comercial; mesma elegibilidade nos três grupos. Para comparar, os grupos precisam ter tamanho parecido e a mesma origem (por exemplo, sortear dentro de cada camada de origem). O texto de cada grupo precisa de aprovação.
**Métricas por grupo:** respostas (taxa e tempo), cliques na inscrição, checkouts efetivos, Pix gerado, **vendas confirmadas** (Ticto, líquidas de reembolso), conversão sobre expostos, descadastros, reclamações, objeções registradas (lista fechada de 8 a 10 categorias, anotadas pela Bela no card), custo (custo do WhatsApp por modelo e do e-mail; **valores a confirmar**, não estimados aqui).
**Regra de leitura:** com 3.000 contatos e conversão baixa, a diferença entre grupos pode ser ruído. Não declarar vencedor com poucas vendas (**[H]** poucas dezenas de expostos por grupo não bastam). Medir primeiro respostas e cliques (mais frequentes que vendas) e olhar vendas como confirmação.

## 10. Proteções mantidas (ordem anterior, CONTROLE §8)
- **Elegibilidade:** fora quem comprou, está em reunião ou atendimento humano, pediu para não receber ou não tem consentimento; só WhatsApp utilizável; só contatos com origem e autorização registradas **[NC: contagem ainda não feita]**.
- **Consentimento e descadastro:** botão ou palavra de saída em toda mensagem; a saída aplica a etiqueta e tira o contato de todos os fluxos.
- **Duplicidade:** um fluxo por contato; as camadas 1 a 3 da `FUNIL_ATIVACAO_LEADS.md` não recebem o RECOVERY ao mesmo tempo que a jornada 24h da Bela; intervalo de 7 dias entre execuções; a base de 3.000 é a camada 5 daquele documento, só com e-mail e WhatsApp onde houver consentimento.
- **Conciliação financeira:** Meta × ClickMax × Ticto; compra de teste e reembolso não contam.
- **Janela do WhatsApp:** primeira mensagem só por modelo aprovado.

## 11. Precisa de "aprovado" de Bruno (nada disso foi feito)
1. O desenho em geral e a ordem dos passos.
2. Os textos dos três grupos e dos três modelos novos; enviar os modelos ao Meta.
3. ~~Regra da sessão~~ e ~~instruções da Bela~~: **feitas** (seção 8).
5. Montar no editor as condições e o Randomizer; ligar os envios; escolher a primeira fatia (sugestão: 200 contatos elegíveis, 1/3 por grupo) e o horário.
6. Data e formato do webinário.
7. Qualquer disparo real, e qualquer ativação do fluxo.
