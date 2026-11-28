# Trilha 1 · Pilar 7 · Aprofundamento 7A · Parcerias com a Zion · Roteiro da aula interativa

Status: versão 1 (28/11/2026), construída em `docs/trilha1/apresentacao/pilar7a-aula/index.html`. Nada foi publicado; o ClickMax não foi tocado. **Todo o conteúdo jurídico desta aula depende da revisão de um advogado e do "aprovado" de Bruno antes de a aula ser ligada** (PLANO, seção 13).
Base: `PLANO.md` desta pasta, seção 5.1 (rótulos e frases), 5.3 (sequência), 6.1 (campos da ficha), 7 (o caso da Marina, os únicos números do caso) e 13 (o que depende do advogado e de Bruno); `GUIA_COERENCIA.md`, seções 1 a 5 e itens I7 a I9 e I14.
Molde: a aula da 6B (`docs/trilha1/apresentacao/pilar6b-aula/index.html` e `02-viabilidade/ROTEIRO_APRESENTACAO.md`) e o motor `docs/trilha1/apresentacao/_motor/` (sem mudança no motor).
Título: «Aprofundamento 7A · Parcerias com a Zion» (`<title>`, `data-titulo`; `data-deck="t1-pilar7a-aula"`).
Saída da aula: a ficha **«Faça agora · A sua parceria»** em `docs/trilha1/pilar7a/` (em construção em paralelo), aberta dentro da aula (slide 37) e pelo último botão.
Teste: `tests/test_aula.js` (celular 390 × 844 e computador 1280 × 800). Capturas: `demonstracao/aula-*.png`.

---

## 0. Regras que valem para todos os slides

- **Tamanho:** até cerca de 40 palavras na tela; o resto nas notas (`<aside>`). 38 slides, cerca de 18 minutos, mais a ficha.
- **Caso:** a Marina, sempre (GUIA 2.4), partindo da página 7 e das páginas 6A e 6B dela. Selo «Exemplo ilustrativo» em todo slide com número dela; os números da 6A e da 6B são os já publicados nessas lições, com o rótulo delas.
- **Sem número de divisão em lugar nenhum** (PLANO 6.0.4 e 7): nenhum «%» na tela nem nas notas, nenhum «50/50». O quadro mostra **somas por lado, em reais**, sempre com «Somar mostra o tamanho do que cada lado põe. Não é a divisão.» Em toda tela com divisão: «Sem número de divisão: ela se define caso a caso, depois da análise e da conta (6A e 6B).»
- **Rótulos fixos** (PLANO 5.1): a linha das cabanas («A linha das cabanas é a cotação fictícia da 6A. Não é o preço nem o valor da unidade que a Zion põe: tipo e valor saem da análise de cada caso.»); a loja («A Zion também vende esse tipo de estrutura. Compare com as outras cotações, como na 6A.»), nunca como argumento; em toda tela jurídica, «O modelo de cada caso é definido com advogado e contador.»
- **Em toda tela que fala das modalidades:** «A Zion avalia cada caso.» e «Não é oferta de investimento» (PLANO 13.B).
- **SCP e SPE** por extenso na tela em que são explicadas («Sociedade em conta de participação, a SCP»; «Sociedade de propósito específico, a SPE»), com o aviso jurídico. A aula não recomenda instrumento.
- **Sem promessa** de parceria, investimento, investidor, renda, retorno, ocupação, crédito ou entrada no banco de áreas. Proibidos (o teste reprova): «garantido», «renda passiva», «sócio da Zion», «sociedade com a Zion», «parceiro Zion», «aprovado», «Land Bank», qualquer número ou frase do `COPY_PARCEIRO.md`.
- **Sem sigla interna:** nenhum «ECROI», nenhum nome com ™ das fontes, nenhum NOI, EBITDA, VPL, TIR, payback ou ROI. «CAPEX» aparece como o nome que a 6A já explicou.
- **«Bloco 1» e «Bloco 2»** são as duas partes da aula, no sentido do curso (GUIA 3.2 e I8): «Bloco 1 · As três modalidades e a sociedade» e «Bloco 2 · A parceria da Marina». Nenhum «Bloco 3» em diante e nenhum «Bloco» com outro sentido (o teste reprova). As seis etapas da Zion são «etapas»; as três modalidades, «modalidades».
- **`data-bloco`**, na ordem de primeira aparição: «Abertura», «Como funciona esta aula», «Retomada · Pilar 7», «Bloco 1 · As três modalidades e a sociedade», «Quiz relâmpago», «Bloco 2 · A parceria da Marina», «Resumo», «O 7A em cinco frases», «A sua página 7A», «Próximo». O «Quiz relâmpago» aparece três vezes (slides 16, 20 e 31).
- **Fotos:** nenhuma (as do Pilar 7 têm pessoas). Sem produto avulso nem bônus fora da turma (GUIA 5.10; PLANO 9).
- **Sem travessão** no texto da tela. **Toda conta fecha com «Bate.»** nas notas.

## 1. O que a aula grava (combinado com a ficha)

Chave `zion-t1-pilar7a`, a mesma da ficha. Cada gravação relê a chave antes de escrever, para não desfazer o que a ficha salvou.

| Campo | Slide | Valores | Onde o plano diz que a ficha usa |
|---|---|---|---|
| `respostas.d1` | 34 | `"sim"`, `"nao"` ou `"nao_sei"` | PLANO 6.1, tela 0, diagnóstico: «já cadastrei o terreno no banco de áreas: sim / não / não sei» |
| `respostas.d3` | 35 | `"sim"` ou `"nao"` | PLANO 6.1, tela 0, diagnóstico: «já falei com um advogado sobre o projeto: sim / não» |
| `respostas.nome` | 36 | texto, até 60 caracteres | PLANO 6.1, tela 0: `nome` (do perfil salvo); trazido de outra página do Dossiê (7, 6B, 6A…), se houver |
| `aulaExtras.*` | 4 a 8, 34, 35, todos | `r_dinheiro`, `r_socio`, `r_banco`, `previsao`, `cadastro` e `advogado` (cópias), `slide` | só da aula |

Só esses três campos de `respostas` são gravados. A aula **nunca** grava `preferida`, `alternativa`, lado do quadro nem qualquer campo de modalidade (a ficha não pré-seleciona, PLANO 6.0.5), e não grava nas chaves das outras páginas. Os códigos seguem o texto do PLANO; se a ficha fixar outro código, basta trocar as chaves dos objetos `cadastro.opcoes` e `advogado.opcoes` e o mapa `CAMPO` no script da aula. Nada é enviado. Sem e-mail.

## 2. Mapa dos slides

| # | `data-bloco` | Função | Interação | Min |
|---|---|---|---|---|
| 1 | Abertura | capa com o selo da Etapa 4 | — | 0,3 |
| 2 | Como funciona esta aula | Assistir · Responder · Sair com a página 7A | — | 0,4 |
| 3 | Retomada · Pilar 7 | «Você já fez a página 7… irmã, a 7A» | — | 0,5 |
| 4 a 6 | Retomada · Pilar 7 | três perguntas de cabeça do Pilar 7 | quiz que grava | 1,5 |
| 7 | Retomada · Pilar 7 | o que a Marina trouxe da 6B: Redesenhar, ajustado em Testar | tabela clique a clique | 1,0 |
| 8 | Retomada · Pilar 7 | previsão | escolha que grava | 0,7 |
| 9 | Bloco 1 · As três modalidades e a sociedade | «Terra, trabalho, conhecimento…» | — | 0,5 |
| 10 | Bloco 1 | a jornada da parceria: seis etapas | linha do tempo clicável | 1,3 |
| 11 | Bloco 1 | o alinhamento: o que você quer resolver | — | 0,8 |
| 12 | Bloco 1 | as três modalidades | — | 0,7 |
| 13 | Bloco 1 | Modalidade 1 · A Zion como parceira | — | 0,8 |
| 14 | Bloco 1 | Modalidade 2 · Investidor, Zion e você | — | 0,8 |
| 15 | Bloco 1 | Modalidade 3 · Você e um investidor, com o método | — | 0,8 |
| 16 | Quiz relâmpago | em qual a Zion não é sócia? | escolha | 0,5 |
| 17 | Bloco 1 | a sociedade em quatro cartões | cartões | 1,0 |
| 18 | Bloco 1 | SCP e SPE em linguagem simples, com o aviso jurídico | — | 1,0 |
| 19 | Bloco 1 | dois jeitos de a área entrar; a pergunta ao advogado | — | 1,0 |
| 20 | Quiz relâmpago | a área no capital continua só sua? | escolha | 0,5 |
| 21 | Bloco 1 | a divisão: o que entra na conversa (sem número) | — | 1,0 |
| 22 | Bloco 2 · A parceria da Marina | de onde ela parte e o que quer resolver | tabela clique a clique | 1,0 |
| 23 | Bloco 2 | as três modalidades no caso dela | cartões | 1,2 |
| 24 | Bloco 2 | quem entra com o quê na modalidade 1 (somas por lado) | tabela clique a clique | 1,2 |
| 25 | Bloco 2 | mexa você: o quadro muda de lado, o total não | quadro clicável (simulador) | 1,2 |
| 26 | Bloco 2 | «O dinheiro muda de quem é o risco. Não muda a conta.»; a previsão volta | — | 1,0 |
| 27 | Bloco 2 | quem opera e como a área entra | — | 0,8 |
| 28 | Bloco 2 | o que levar para a análise | — | 0,8 |
| 29 | Bloco 2 | as perguntas, antes de falar de valor | — | 1,0 |
| 30 | Bloco 2 | o próximo passo: o cadastro no banco de áreas | — | 0,8 |
| 31 | Quiz relâmpago | a ação de 30 dias | escolha | 0,5 |
| 32 | Resumo | as três modalidades lado a lado | tabela clique a clique | 0,8 |
| 33 | O 7A em cinco frases | as cinco frases | — | 0,7 |
| 34 | A sua página 7A | critério de conclusão; o cadastro | escolha que grava | 0,6 |
| 35 | A sua página 7A | o advogado | escolha que grava | 0,4 |
| 36 | A sua página 7A | o nome | campo que grava | 0,3 |
| 37 | A sua página 7A | a ficha embutida | ficha | — |
| 38 | Próximo | a pasta Meu Dossiê, o cadastro e o advogado | botões «Abrir o cadastro do terreno» e «Abrir a ficha» | 0,5 |

Total: cerca de 18 minutos de aula, mais a ficha.

---

## 3. Slide a slide

### Slide 1 · Abertura
- **Molde:** `section.s.esc.sem-topo`, logo claro, sem foto.
- **Tela:** `p.k` «Método Zion · Etapa 4 · Fechar a conta»; `h1` «Aprofundamento 7A<br><i>Parcerias com a Zion</i>»; lead «Quem entra com o quê, e a área continua sua: as três modalidades com que a Zion trabalha, a sociedade em linguagem simples e o que levar para a análise.»
- **Notas:** 20 s. A aula abre a parte «com quem» da página 7. A primeira versão sai em uma tarde («a definir» e «não sei» valem); a análise, o advogado e o contador levam o tempo deles. Não é oferta de investimento nem proposta de parceria.
- **Fonte:** PLANO 1 e 5.3 item 1; GUIA 1.4.

### Slide 2 · Como funciona esta aula
- **Tela:** «O que você vai fazer aqui» · «Assistir, responder *e sair com a página 7A*»; três cartões; dica: ter à mão a página 7 e as páginas 6A e 6B.
- **Fonte:** PLANO 5.3 item 2.

### Slide 3 · Retomada · Pilar 7
- **Tela:** «Você já fez a página 7 no Pilar 7. *Aqui ela ganha uma página irmã, a 7A, que abre a parte "com quem".*»; lead: a pergunta continua «como pagar, com quem, e avançar, ajustar ou parar?»; «Responda de cabeça. Errar aqui também ensina.»
- **Fonte:** PLANO 0 e 5.3 item 3; GUIA 5.1 a 5.3.

### Slide 4 · Retomada · dinheiro ou sócio (`aulaExtras.r_dinheiro`)
- **Pergunta:** «"Não confunda precisar de dinheiro com…"» · A) precisar de um banco · **B) precisar de um sócio** · C) precisar de um investidor.
- **Feedback:** o dinheiro pode vir de seis fontes; o sócio entra para ficar.
- **Fonte:** P7 (aula e e-book); PLANO 5.3 item 4.

### Slide 5 · Retomada · o que o sócio leva (`aulaExtras.r_socio`)
- **Pergunta:** «O sócio leva quatro coisas. Quais?» · **A) Resultado, decisão, informação e saída** · B) Só uma parte do resultado · C) O terreno, a obra, a marca e o caixa.
- **Fonte:** P7; PLANO 5.1 (frases-assinatura).

### Slide 6 · Retomada · o banco de áreas (`aulaExtras.r_banco`)
- **Pergunta:** «Um terreno com o Dossiê feito entrou no banco de áreas da Zion. O que isso garante?» · A) Investimento no projeto · B) A compra do terreno · **C) Nenhuma das duas: a Zion avalia cada caso**.
- **Fonte:** P7 (quiz relâmpago do Bloco 2); PLANO 5.3 item 4.

### Slide 7 · Retomada · o que a Marina trouxe da 6B
- **Tela:** selo «Exemplo ilustrativo · os números já publicados na 6A e na 6B»; tabela clique a clique: 6A CAPEX R$ 791.131,00 · 6B investimento refeito R$ 844.655,02 · o que sobra R$ 57.819,79 · tempo de volta 15,0 anos · **veredito escrito por ela: Redesenhar** · cenário ajustado, com premissas a provar: 8,3 anos · Testar. Rodapé: «Na página 7, escrita antes da conta aberta, ela decidiu avançar e disse que procura dinheiro, não sócio.»
- **Notas:** o critério para parar da 6B; por que o ajustado aparece como Testar; a ação de 30 dias da 6B (três redesenhos até 28/12/2026); na 7A ela não decide pela parceria.
- **Fonte:** PLANO 7.1 (nexo para o roteirista); 6B.

### Slide 8 · Previsão (`aulaExtras.previsao`)
- **Pergunta:** «A conta da Marina deu Redesenhar na 6B. Se a Zion entrar com as cabanas, a conta do projeto passa a fechar?»
- **Opções:** Sim: com a Zion pondo as cabanas, a conta passa a fechar · Não sozinha: muda quem põe e quem leva, e a conta do projeto continua a mesma · Depende só da divisão que for combinada. Sem certo ou errado aqui; a previsão volta no slide 26.
- **Fonte:** PLANO 4 (etapa 1) e 5.3 item 5.

### Slide 9 · Bloco 1 · As três modalidades e a sociedade (abertura)
- **Tela:** citação «"Terra, trabalho, conhecimento: *também tem o que pôr na mesa.*"» · «Pilar 7 · Capital e Dossiê» · lead (clique): «O Pilar 7 abriu a sexta fonte: a parceria com quem opera. A 7A mostra como a Zion olha um terreno e as três modalidades com que trabalha.»
- **Notas:** «Quem opera é a primeira pergunta de qualquer banco ou investidor.» (Pilar 7).
- **Fonte:** P7; PLANO 5.1.

### Slide 10 · A jornada da parceria: seis etapas
- **Molde:** `.fases.passo` do motor (linha do tempo; cada clique, ou Avançar, abre uma etapa no painel).
- **Tela:** «Como a Zion olha um terreno: *seis etapas*»: 1 Cadastro no banco de áreas · 2 Potencial e infraestrutura · 3 Alinhamento de perspectiva · 4 O instrumento jurídico explicado · 5 A área é sua, por escrito · 6 As etapas do desenvolvimento. Cada etapa: «Quem faz» e «O que sai» (na 2, «O que olha primeiro»). Rodapé: «Estar no banco de áreas não garante investimento, venda ou sociedade. A Zion avalia cada caso.»
- **Notas:** o que a análise olha primeiro (Kit do Investidor, «Como a Zion lê este documento»); etapas 3 a 6 só depois da análise, se houver aderência; marcos do Pilar 7.
- **Fonte:** BR (ordem de Bruno); KIT; P7 cap. 07; PLANO 5.2 cap. 02 e 6.2.6.

### Slide 11 · O alinhamento de perspectiva
- **Tela:** citação «"Não é quanto você quer pelo terreno. *É o que você quer resolver com esse terreno.*"» · «Volume 04 · Estratégia, capítulo 10» · seis itens: renda mensal · um valor de uma vez · deixar para os filhos · ver a terra produzindo · continuar morando ao lado · outro · «E mais: quanto você quer operar, por quanto tempo aceita a área comprometida e a sua condição sobre a área.»
- **Fonte:** VOL04 cap. 10 (via D06); PLANO 5.2 cap. 03 e 6.1 (tela 2).

### Slide 12 · As três modalidades
- **Tela:** «Três jeitos *de fazer junto*»: 1 A Zion como parceira (você entra com a área e a infraestrutura; a Zion, com as cabanas, a marca e a gestão) · 2 Investidor, Zion e você (a partir da sua matrícula, a Zion avalia buscar investimento para estruturar o projeto na sua área) · 3 Você e um investidor, com o método (curso e plataforma; a Zion não é sócia). Rodapé: «A Zion avalia cada caso. Não é oferta de investimento nem proposta de parceria.»
- **Fonte:** BR; PLANO 5.2 caps. 04 a 06; 13.B.

### Slide 13 · Modalidade 1 · A Zion como parceira
- **Tela:** três cartões: **Você entra com** a área e a infraestrutura (deck, luz, água, internet, fossa e mobília) · **A Zion entra com** as cabanas e a marca (a reputação, o sistema e a gestão das reservas, a formação da equipe) · **Quem opera: depende do caso** (você, ou alguém contratado por você; ou um gerente local contratado e formado pela Zion). Rodapé: «É uma sociedade: as seis perguntas do Pilar 7 valem antes de dividir. A Zion avalia cada caso. Não é oferta de investimento.»
- **Notas:** as duas situações («Se você ainda não hospeda…»; «Se você já opera e quer crescer…», a infraestrutura que já existe); o que fica «a definir».
- **Fonte:** BR; RP (lista «quem entra com o quê»); FMP (pergunta 6); BR 28/11 («quem opera: depende do caso»).

### Slide 14 · Modalidade 2 · Investidor, Zion e você
- **Tela:** **Você entra com** a área (tudo parte da sua matrícula, atualizada) · **Investidor e Zion:** o papel de cada um sai da análise; a Zion avalia buscar investimento para estruturar o projeto na sua área · **Quem opera: depende do caso**. Caixa «Atenção»: «Não é oferta de investimento. Antes de qualquer investidor, a conta precisa sustentar o pedido. A Zion avalia cada caso.»
- **Notas:** «Três sim, ou um não basta.» (Pilar 7); a lição não detalha o papel da Zion além de «buscar investimento para estruturar o projeto» (PLANO 11, lacuna 1).
- **Fonte:** BR; P7 caps. 02 e 03; KIT; PLANO 13.A item 13.

### Slide 15 · Modalidade 3 · Você e um investidor, com o método
- **Tela:** **Você e o seu investidor** fazem o projeto, com as instruções da Zion: o próprio curso e a plataforma · **A Zion não é sócia** · «A Zion também vende esse tipo de estrutura. Compare com as outras cotações, como na 6A.» · **Quem opera:** você, ou quem você contratar. Rodapé: limite de perda e mapa das fontes do Pilar 7; «A Zion avalia cada caso. Não é oferta de investimento.»
- **Notas:** «Escolha o sócio pela década, não pelo cheque.» (Pilar 7); a compra na loja é compra, não sociedade.
- **Fonte:** BR; P7 caps. 03 e 04; 6A; PLANO 5.1 (rótulo da loja) e 13.A item 14.

### Slide 16 · Quiz relâmpago · em qual a Zion não é sócia?
- **Interação:** **«3 · Você e um investidor, com o método»** · explicação: compra na loja não é sociedade.
- **Fonte:** PLANO 5.3 item 6 (Quiz relâmpago 1).

### Slide 17 · A sociedade em quatro cartões
- **Interação:** quatro cartões que viram: O que é (uma sociedade junta o que cada um põe, com as regras escritas) · Quem entra com o quê (capital, área, trabalho e marca, com valor e critério escritos) · Quem decide (participação não é poder: sozinho, com duas assinaturas, com todos) · Como se sai (prazo, avaliação, pagamento, preferência, morte ou incapacidade; e o projeto que não sai do papel).
- **Notas:** «Sociedade desfeita raramente se desfaz por dinheiro…» (Volume 04 · Estratégia, cap. 11); «pagar a mercado e também contar é cobrar duas vezes»; «O modelo de cada caso é definido com advogado e contador.»
- **Fonte:** VOL04 cap. 11; D06 caps. 04 e 05; PLANO 5.2 cap. 08.

### Slide 18 · SCP e SPE, em linguagem simples
- **Tela:** cartão «Sociedade em conta de participação, a SCP»: organiza a entrada de sócio participante; um sócio aparece e opera, os outros entram e participam do resultado · cartão «Sociedade de propósito específico, a SPE»: uma empresa para um só empreendimento; separa o projeto do seu patrimônio · citação «"Escolha a mais simples que resolva o seu risco real, e confirme com advogado e contador."» · caixa «Aviso jurídico»: «Definições para você entender a conversa. Não é parecer jurídico nem recomendação de instrumento. O modelo de cada caso é definido com advogado e contador.»
- **Notas:** Panorama («SPE separa…, SCP organiza…»); o ostensivo; Volume 04 · Estratégia, cap. 09; «A estrutura jurídica não é o freio do negócio. É o chassi.» (Volume 05, edição do projeto); a ficha não sugere SCP nem SPE.
- **Fonte:** PAN; VOL04 cap. 09; VOL05p; F06 (glossário); PLANO 13.A itens 5 e 6.

### Slide 19 · Dois jeitos de a área entrar
- **Tela:** cartão «Por contrato de uso»: a área segue na sua matrícula · cartão «No capital da sociedade»: a área passa à sociedade; «Integralizar é transferir um bem ao capital de uma empresa.» · caixa **«Pergunta ao seu advogado»**: «"Qual instrumento mantém a área na minha matrícula nesta modalidade?"» · «O modelo de cada caso é definido com advogado e contador.»
- **Notas:** prazo, registro, destino das cabanas e garantia («duas fontes podem pedir o mesmo terreno», Pilar 7) são perguntas ao advogado.
- **Fonte:** VOL04 cap. 10 (via D06); D06 caps. 03 e 04; P7 (garantia); PLANO 6.2.4 e 13.A itens 1 a 4.

### Slide 20 · Quiz relâmpago · a área no capital continua só sua?
- **Interação:** Sim: a área é sempre do dono · **Não: passou à sociedade. Para continuar sua, ela entra por contrato de uso** · explicação: integralizar é transferir; quem confirma é o advogado.
- **Fonte:** PLANO 5.3 item 6 (Quiz relâmpago 2); alerta A2.

### Slide 21 · A divisão: o que entra na conversa
- **Tela:** oito itens, sem número: o que cada um põe · o risco, a responsabilidade e a dedicação · sobre qual número da conta se divide · quem cobre o primeiro ano · quem paga a reserva de reposição · quem paga quem opera · por quanto tempo · a saída e o projeto que não sai do papel. Caixa «Sem número»: «Sem número de divisão: ela se define caso a caso, depois da análise e da conta (6A e 6B).»
- **Notas:** «Não existe percentual universal…» (Pilar 7); os degraus da 6B; «Liste as cláusulas críticas antes de falar de valor.» (Volume 04 · Estratégia, cap. 10).
- **Fonte:** P7; 6B; D06 cap. 05; VOL04 caps. 10 e 11; PLANO 5.2 cap. 10.

### Slide 22 · Bloco 2 · A parceria da Marina
- **Tela:** selo; tabela clique a clique: página 7 (Avançar com a fase um · procura dinheiro, não sócio · limite de perda em branco) · 6B (Redesenhar · ajustado em Testar · três redesenhos até 28/12/2026) · o que ela quer resolver (ver a terra produzindo e deixar para os filhos) · **a condição dela: a área continua dela** · quanto quer operar (acompanhar, sem operar todo dia · por quanto tempo: não sei).
- **Notas:** fatos de continuidade (GUIA 2.1, regra 4); o nexo do PLANO 7.1.
- **Fonte:** PLANO 7.1 e 7.2.

### Slide 23 · As três modalidades no caso dela
- **Interação:** três cartões que viram, todos **«Encaixa com condição»**, com os motivos do PLANO 7.3 (1: infraestrutura em parte; dividir depende; a 6B deu Redesenhar · 2: dividir depende; nenhum investidor lê só a área, lê a conta · 3: capital não sei e limite de perda em branco; vai contratar quem conduza; a 6B deu Redesenhar). Rodapé: «A ficha não escolhe. Ela escolheu a 1, com a 3 de alternativa: "A maior linha da minha 6A, as cabanas, muda de lado e a área continua comigo."»
- **Notas:** a condição comum é a conta; o motivo inteiro dela.
- **Fonte:** PLANO 6.2.1 e 7.3.

### Slide 24 · Quem entra com o quê na modalidade 1
- **Tela:** tabela clique a clique, com os mesmos lados e somas do PLANO 7.4 e da ficha (`QUADRO_MARINA`): Marina (deck, luz, água e esgoto, internet, mobília) R$ 179.200 · Zion (as cabanas e a formação da equipe; e mais marca, reputação e sistema de reservas, sem valor no CAPEX) R$ 321.700 · a definir (infraestrutura comum, apoio, projetos, enxoval, pré-abertura, operação, reserva do imprevisto e giro; R$ 187.040 sem a reserva e o giro) R$ 343.755,02 · **os lados somam o investimento da 6B, R$ 844.655,02**. Rótulo da linha das cabanas e «Somar mostra o tamanho do que cada lado põe. Não é a divisão.»
- **Notas:** oito itens em aberto; conferência por lado e linha a linha. **Bate.**
- **Fonte:** PLANO 6.2.3 e 7.4.

### Slide 25 · Mexa você · o quadro muda de lado, o total não
- **Molde:** `.sim[data-sim=quadro]` do motor, com uma escolha (`select`) por linha; a lógica em `ZD.sims.quadro`, na própria página.
- **Interação:** as mesmas 18 linhas, os mesmos lados e o mesmo total do quadro da Marina na ficha (PLANO 7.4; `QUADRO_MARINA` em `docs/trilha1/pilar7a/logic.js`): a área (item 1) fixa com a dona, fora da conta; os itens 2 a 18 com o lado Marina, Zion ou a definir (na modalidade 1 não existe o lado do investidor); marca, sistema e operação sem valor no CAPEX; reserva do imprevisto R$ 103.191 e giro da 6B R$ 53.524,02. Saídas: quanto cada lado põe e quantos itens, e o total. Aviso fixo: «Os três lados somam R$ 844.655,02, o investimento da 6B. Bate. Somar mostra o tamanho do que cada lado põe. Não é a divisão.» Botão «Voltar ao quadro da Marina»; tecla R.
- **Conferência (testada, e comparada pelo teste com o PLANO 7.4 e com a ficha):** início Marina R$ 179.200 (5 itens) / Zion R$ 321.700 (4 itens) / a definir R$ 343.755,02 (8 itens) = R$ 844.655,02 · deck para a Zion (E3): 145.600 / 355.300 / 343.755,02 (sem a reserva e o giro, 145.600 + 355.300 + 187.040 = 687.940, o subtotal da 6A) · qualquer troca: total R$ 844.655,02, nenhum percentual.
- **Fonte:** PLANO 5.3 (simuladores) e 5.4 (E3).

### Slide 26 · O dinheiro muda de quem é o risco
- **Tela:** citação «"O dinheiro muda de quem é o risco. *Não muda a conta.*"» · «Pilar 7 · Capital e Dossiê, capítulo 00» · para abrir a porta, nas três modalidades, R$ 791.131,00 · o que sobra por ano, no cenário medido, R$ 57.819,79 · tempo de volta do projeto inteiro, 15,0 anos · «A parceria muda quem põe e quem leva. Os 15 anos são do projeto, não de um lado.» · abaixo, a previsão do slide 8 («Foi isso» ou «a previsão errada também ensina»).
- **Notas:** a resposta à previsão (PLANO 7.6) com a conferência 179.200 + 321.700 + 343.755,02 = 844.655,02. **Bate.** O que pode mudar a conta é premissa, «a provar»; a 7A não afirma que a marca muda número nenhum.
- **Fonte:** P7 cap. 00; PLANO 7.6.

### Slide 27 · Quem opera e como a área entra
- **Tela:** cartão «Quem opera · depende do caso»: as duas possibilidades vão ao alinhamento (a pessoa local dela, ou um gerente local contratado e formado pela Zion) · cartão «Como a área entra · não sei»: vira pergunta ao advogado («Qual instrumento mantém a área na minha matrícula nesta modalidade?») · citação «"Quem opera é a primeira pergunta de qualquer banco ou investidor."»
- **Notas:** SCP e SPE (as duas, para entender); os seis pontos que ela quer escritos.
- **Fonte:** PLANO 6.1 (telas 5 e 6), 7.2 e 6.2.4; P7.

### Slide 28 · O que levar para a análise
- **Tela:** três cartões: **Tenho · 5** (matrícula atualizada, CAR com o mapa, fotos do terreno, o Dossiê das páginas 0 a 7, a 6A e a 6B) · **Falta · 5** (zona confirmada 15/01/2027, consulta prévia 31/01/2027, certidões 20/12/2026, ITR e CCIR 20/12/2026, topografia 31/01/2027) · **Não se aplica agora · 2** (infraestrutura existente: não há; laudo de avaliação: só se a área entrar no capital, e depois da conversa).
- **Notas:** datas fictícias; quem emite cada documento.
- **Fonte:** PLANO 6.1 (tela 7) e 7.7; P1; KIT; P7 cap. 07; D06.

### Slide 29 · As perguntas, antes de falar de valor
- **Tela:** três cartões: **À Zion** (quais modalidades fazem sentido para o meu terreno? · sobre qual número da conta a divisão é feita? · quem cobre o primeiro ano?) · **Ao advogado** (qual instrumento mantém a área na minha matrícula? · SCP ou SPE: qual é a mais simples para o meu risco? · de quem são as cabanas no fim?) · **Ao contador** (se eu entrar numa sociedade com a minha área, como eu recebo e qual imposto incide no meu caso?) · «"Liste as cláusulas críticas antes de falar de valor." Volume 04 · Estratégia, capítulo 10».
- **Notas:** as perguntas automáticas dela (PLANO 6.2.4 e 7.7).
- **Fonte:** PLANO 6.1 (tela 8), 5.6 (item 8) e 7.7.

### Slide 30 · O próximo passo: o cadastro no banco de áreas
- **Tela:** cadastro do terreno: vou fazer, até 28/12/2026 · no campo «Dossiê do curso»: o Dossiê e a página 7A · junto, quando ficarem prontos: os três redesenhos da 6B · frase da página 7A dela: «"Eu levo à análise a modalidade 1, com a 3 de alternativa, a área como condição e oito itens em aberto."» · «A Zion avalia cada caso. Não é promessa de investimento, crédito, compra ou sociedade.»
- **Notas:** a frase completa; o campo da 7A no cadastro e a autorização para apresentar o terreno caso a caso estão a confirmar por Bruno.
- **Fonte:** PLANO 6.1 (tela 9), 7.7 e 13.B; P7 (slide final).

### Slide 31 · Quiz relâmpago · a ação de 30 dias
- **Interação:** **«Cadastrar o terreno no banco de áreas da Zion, anexando o Dossiê e a página 7A.»** Prazo 28/12/2026; verificação: o cadastro enviado, com a data, e o PDF da 7A anexado.
- **Fonte:** PLANO 6.5 (ordem 2) e 7.7.

### Slide 32 · Resumo · as três modalidades lado a lado
- **Tela:** tabela clique a clique (linhas: a área · quem opera · a Zion é sócia? · a divisão · a conta do projeto) com as três modalidades; última linha: «a mesma da 6B» nas três. Rodapé: «A Zion avalia cada caso. Não é oferta de investimento nem proposta de parceria.»
- **Fonte:** PLANO 7.5.

### Slide 33 · O 7A em cinco frases
- **Tela:** (1) A 7A abre a parte "com quem" da página 7: em qual modalidade o seu caso se encaixa e o que levar à análise. (2) Três modalidades. Em todas, a área é sua, e quem opera depende do caso. (3) Uma sociedade se escreve antes: quem entra com o quê, quem decide e como se sai. O instrumento se decide com advogado e contador. (4) Somar o quadro mostra o tamanho do que cada lado põe. Não é a divisão: ela sai da análise. (5) O dinheiro muda de quem é o risco. Não muda a conta. O próximo passo é o cadastro.
- **Fonte:** PLANO 5.3 item 8; GUIA 1.4.

### Slide 34 · A sua página 7A · critério de conclusão e o cadastro (`respostas.d1`)
- **Tela:** «Pronto *para levar ao cadastro e ao advogado*»: quatro critérios, um por clique (PLANO 6.6, agrupados); pergunta «Você já cadastrou o terreno no banco de áreas da Zion?» (Sim, já cadastrei · Ainda não · Não sei).
- **Feedback:** Sim → anote a data na ficha; Ainda não → o cadastro pode ser a sua ação de 30 dias; Não sei → «Onde não souber, marque "Não sei": vira a sua tarefa da semana.»
- **Por que perguntamos:** o selo não exige cadastro feito nem advogado consultado (PLANO 6.6).
- **Fonte:** PLANO 6.1 (tela 0, `d1`) e 6.6; Comece aqui.

### Slide 35 · A sua página 7A · o advogado (`respostas.d3`)
- **Tela:** «Você já falou com um advogado sobre o projeto?» (Sim · Ainda não).
- **Feedback:** Sim → leve a lista e anote as respostas, com data e nome; Ainda não → «A 7A monta a lista para a primeira conversa. Nada assinado antes do advogado.»
- **Fonte:** PLANO 6.1 (tela 0, `d3`) e 9.

### Slide 36 · A sua página 7A · o nome (`respostas.nome`)
- **Tela:** «O seu nome *na página 7A*», opcional. «Sem e-mail: esta ficha não envia nada, o PDF fica só com você.»
- **Fonte:** PLANO 5.3 item 9 e 5.5; GUIA I14.

### Slide 37 · A sua página 7A · a ficha embutida
- **Molde:** o encaixe `s.diag` da 6B: `iframe` com `../../pilar7a/` (`?turma=acompanhamento` quando a aula vier com esse parâmetro), carregado só ao chegar no slide e recarregado ao voltar; link «Abrir em tela cheia».
- **Tela:** «Faça agora · A sua parceria. A página 7, a 6B, as suas respostas e o seu nome já estão na ficha. Monte o quadro de quem entra com o quê e baixe a página 7A.»

### Slide 38 · Próximo · o cadastro no banco de áreas e o advogado
- **Tela:** baixe a página 7A · cadastre o terreno no banco de áreas da Zion, anexando o Dossiê e a página 7A · leve as perguntas ao advogado e ao contador; nada assinado antes · se a 6B deu Redesenhar ou Testar, os redesenhos e os 90 dias do Pilar 7 vão junto. Caixa «Lembre»: «Salve o PDF da página 7A na pasta Meu Dossiê, ao lado da página 7. Esta ficha não envia nada: o PDF fica só com você.» Botões «Abrir o cadastro do terreno» (o mesmo link do slide final do Pilar 7, `https://airtable.com/appNazhHg9mqWAt9h/pageylHbg89JNYm81/form`, em nova aba) e «Abrir a ficha» → `../../pilar7a/`. Aviso educativo do PLANO 5.1.
- **Último botão da barra:** «Abrir a ficha ›» → `../../pilar7a/`.
- **Turma de acompanhamento:** o passo 2 vira «Leve as páginas 7 e 7A ao encontro do Pilar 7 e cadastre o terreno depois do comentário da equipe.»
- **Fonte:** PLANO 5.3 item 10, 6.7, 8 e 9; GUIA 5.9.

---

## 4. Citações literais usadas

| Slide | Citação | Fonte |
|---|---|---|
| 4 | "Não confunda precisar de dinheiro com precisar de um sócio." | Pilar 7 |
| 5 | "O sócio leva resultado, decisão, informação e saída." | Pilar 7 |
| 9 | "Terra, trabalho, conhecimento: também tem o que pôr na mesa." | Pilar 7 |
| 9 (notas), 27 | "Quem opera é a primeira pergunta de qualquer banco ou investidor." | Pilar 7, aula, «Pré-venda e parceria» |
| 11 | "Não é quanto você quer pelo terreno. É o que você quer resolver com esse terreno." | Volume 04 · Estratégia, cap. 10 (citado no D06) |
| 14 (notas) | "Três sim, ou um não basta." | Pilar 7 |
| 15 (notas) | "Escolha o sócio pela década, não pelo cheque." | Pilar 7 |
| 17 | "Participação não é poder." | D06, cap. 05 |
| 17 (notas) | "Sociedade desfeita raramente se desfaz por dinheiro. Desfaz-se porque o que cada um entregou nunca foi escrito." | Volume 04 · Estratégia, cap. 11 (citado no D06) |
| 18 | "Escolha a mais simples que resolva o seu risco real, e confirme com advogado e contador." | Volume 04 · Estratégia, cap. 09 (citado no D06) |
| 18 (notas) | "SPE separa o projeto do seu patrimônio. SCP organiza a entrada de sócio participante." | Panorama (citado no D06 e no F06) |
| 18 (notas) | "A estrutura jurídica não é o freio do negócio. É o chassi." | Volume 05 · edição do projeto (citado no F06) |
| 19 | "Integralizar é transferir um bem ao capital de uma empresa." | Volume 04 · Estratégia, cap. 10 (citado no D06) |
| 21 (notas) | "Não existe percentual universal: pesa o que cada um põe, o risco, a responsabilidade e a dedicação." | Pilar 7 |
| 21 (notas), 29 | "Liste as cláusulas críticas antes de falar de valor." | Volume 04 · Estratégia, cap. 10 (citado no D06) |
| 26 | "O dinheiro muda de quem é o risco. Não muda a conta." | Pilar 7, cap. 00 |
| 26 (notas) | "Quando a conta não fecha, a conta está certa." | Jornada do COMO (citada na 6B) |
| 34 | "Onde não souber, marque "Não sei": vira a sua tarefa da semana." | Comece aqui |

## 5. Pendências
1. A ficha `docs/trilha1/pilar7a/` está sendo construída em paralelo: o slide 37 e o último botão apontam para ela; até ela existir, o iframe mostra a página de erro do servidor (o teste anota à parte, sem contar como erro da aula). Conferir, quando a ficha existir, que ela lê `respostas.d1` (`"sim"`, `"nao"`, `"nao_sei"`), `respostas.d3` (`"sim"`, `"nao"`) e `respostas.nome`, e que ignora `aulaExtras`.
2. **Revisão jurídica** (PLANO 13.A) antes de ligar a aula: em especial os slides 12 a 15 (modalidades e a palavra «parceria», itens 13, 14, 15 e 17), 17 (quem decide e saída, itens 9 e 10), 18 (definições de SCP e SPE, itens 5 e 6), 19 e 20 (integralização e contrato de uso, itens 1 a 4), 21 (divisão, item 16), 28 (laudo, item 18), 29 (pergunta ao contador, item 19), 30 e 38 (cadastro e dados pessoais, item 20) e o aviso educativo (item 22).
3. **A confirmar por Bruno** (PLANO 12 e 13.B): o quadro com valores por lado (slides 24 e 25) ou só com os lados; a Marina escolher a 1 com a 3 de alternativa; a ação de 30 dias ser o cadastro; o campo da 7A no formulário do cadastro e o texto da autorização (slide 30); o nome sem e-mail (slide 36, como na 6A e na 6B); o tamanho da aula (38 slides).
