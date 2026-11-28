# Trilha 1 · Pilar 7 · Aprofundamento 7A · Parcerias com a Zion · Plano da lição

Status: plano de produção, versão 1 (28/11/2026), escrito pelo arquiteto pedagógico para o roteirista, o construtor e o designer. Nada foi produzido nem publicado. O ClickMax não foi tocado. **Todo o conteúdo jurídico desta lição depende da revisão de um advogado e do "aprovado" de Bruno antes de qualquer aula ser ligada** (seção 13). As decisões marcadas **[a confirmar por Bruno]** já orientam a produção, mas podem mudar antes do "aprovado".

Base lida: `CLAUDE.md`; `producao/trilha1-aprofundamento/GUIA_COERENCIA.md` (inteiro); planos e relatórios da 6A (`01-capex/`) e da 6B (`02-viabilidade/`), usados como molde de estrutura, nomes e caso; a ficha do Pilar 7 (`docs/trilha1/pilar7/index.html`: `QUESTOES`, `FONTES6`, `FALTAS`, `calcular`, `alertas`, `montarResumo`); a aula do Pilar 7 (`docs/trilha1/apresentacao/pilar7-aula/index.html`, inclusive o slide «O próximo passo · banco de áreas da Zion»); o e-book `Pilar-7-Capital-e-Dossie-ebook.pdf` (caps. 00, 07 e 08); o Kit do Investidor (`docs/trilha1/materiais/kit-investidor/index.html`, data room, «Como a Zion lê este documento», «Último passo»); o inventário da turma (`producao/zion-collection/club-97/mini-mentoria/INVENTARIO.md`: formulário do cadastro, consentimentos, tema 7); as fichas das páginas 1 e 5 (`docs/trilha1/aula1/index.html`, `docs/trilha1/pilar5/index.html`) e o `resumoDados` da 6B (`docs/trilha1/pilar6b/logic.js`); os materiais de parceria `producao/clube/video-2min/ROTEIRO_PARCEIRO.md`, `producao/clube/FORMULARIO_META_PARCEIRO.md` e `producao/clube/ads/COPY_PARCEIRO.md`; as fichas D06, F06, Produto 01 (R3-P01a/b), B02, B04, Kit de Captação (R3-KC) e Checklist Jurídico (R4c-15) de `exportacao-zion/ZIP01_Desenvolvimento/04_MATRIZ_DETALHADA.md`; as fontes `fontes/repositorio/docs/escola/d06/index.html` e `f06/index.html` (lidas para conferir definições; nenhum texto bruto copiado).

**Do `COPY_PARCEIRO.md` não entra nada numérico nem promocional:** «até R$ 400 mil por ano em uma única cabana», «mais de 20 anos no setor», «pool de investidores», «Radar do Land Bank» e «reunião estratégica» como benefício ficam fora de todas as peças. Do `ROTEIRO_PARCEIRO.md` entra só a lista «quem entra com o quê» da modalidade 1; a frase «quem opera é um gerente local contratado pela Zion» foi substituída pela decisão de Bruno de 28/11 («depende do caso: mostrar as duas possibilidades»).

Códigos de fonte: **BR** decisões de Bruno de 28/11 (texto do pedido); **P1, P5, P6, P7** e-books, aulas e fichas dos Pilares; **6A, 6B** as lições de aprofundamento; **MZ** Marco Zero; **CA** Comece aqui; **KIT** Kit do Investidor; **CAD** formulário «Cadastro do terreno · banco de áreas da Zion» (Airtable `pageylHbg89JNYm81`, descrito no `INVENTARIO.md`); **INV** `INVENTARIO.md`; **RP** `ROTEIRO_PARCEIRO.md`; **FMP** `FORMULARIO_META_PARCEIRO.md`; **D06** e-book D06 · Estruturação Jurídica, Societária e Land Bank; **F06** e-book F06 · Sócios, Fundos e Captação; **VOL04** Volume 04 · Estratégia, citado pelo D06 (caps. 09, 10 e 11); **PAN** Panorama, citado pelo D06 e pelo F06; **VOL05p** Volume 05 · edição do projeto, citado pelo F06; **P01** Produto 01 · Você tem terra. Falta capital?; **B02, B04** ferramentas da linha B; **KC** Kit Inicial de Captação; **CJ** Checklist Jurídico · Modelo Developer Glamping (briefing interno, não é aula); **GUIA** guia de coerência. O resto é **elaboração própria** e vem marcado assim.

**Atenção sobre as fontes jurídicas:** D06, F06, B02, P01 e CJ estão, eles mesmos, sem aprovação e marcados na matriz como «exige revisão de advogado». A 7A usa deles **só definições, perguntas e listas de verificação**, nunca regra, prazo, percentual ou recomendação de veículo, e manda cada ponto ao advogado e ao contador.

---

## 0. Encaixe na sequência do curso

| Item | Valor |
|---|---|
| Nome da lição | «Aprofundamento 7A · Parcerias com a Zion · Aprenda o passo a passo para estruturar uma parceria no seu terreno» |
| Página do Dossiê | «Página 7A · Parcerias» (irmã da página 7; não muda a contagem de sete páginas, GUIA 3.4) |
| Ferramenta | «Faça agora · A sua parceria» em `docs/trilha1/pilar7a/` |
| Chave salva | `zion-t1-pilar7a` |
| Aula | `docs/trilha1/apresentacao/pilar7a-aula/` |
| PDFs | `docs/trilha1/materiais/Pilar-7A-Parcerias-ebook.pdf`, `Pilar-7A-Parcerias-checklist.pdf` |
| Capas | `docs/trilha1/capas/p7a-c-aula.jpg`, `p7a-c-faca.jpg`, `p7a-c-tutorial.jpg`, `p7a-c-ebook.jpg`, `p7a-c-check.jpg` |
| Tutorial | `docs/trilha1/videos/tutoriais/tutorial-ficha-pilar7a.mp4` (roteiro em `03-parcerias/tutorial/parcerias.json`, como `capex.json` e `viabilidade.json`) |
| Pergunta do pilar (continua a mesma, GUIA 5.3) | «Como pagar, com quem, e avançar, ajustar ou parar?», abrindo a parte **«com quem»**: em qual modalidade de parceria o seu caso se encaixa, quem entra com o quê e o que levar à análise |
| Recebe (só lê, nunca grava) | da 6A (`zion-t1-pilar6a`, `resumo.dados`): `capex_fase`, `giro`, `investimento_total`, `terreno`, `unidades`, `unidades_projeto`, `parte1` a `parte6`, `reserva`; da 6B (`zion-t1-pilar6b`): `veredito_sugerido`, `veredito_pessoa`, `criterio_parar`, `sobra` (lista), `investimento_6b`, `giro_6b`, `menor_acum`, `volta_escada`; da página 7 (`zion-t1-pilar7`): `respostas.falta`, `respostas.socio`, `respostas.fontes`, `respostas.garantia`, `respostas.decisao`, `respostas.criterio`, `resumo.dados.pedido`, `resumo.dados.limite`, `resumo.dados.caminho`; da página 5 (`zion-t1-pilar5`): `unidades_fase1`, `unidades_projeto_completo`, `area_usavel`, `escopo`; da página 1 (`zion-t1-aula1`): `respostas.area_matricula`, `respostas.preco_terreno`, `respostas.documentos`, `respostas.limite_infra`; do Marco Zero: a situação; de qualquer página: o perfil (nome, cidade, UF). **Não lê** `participacao_ilustrativa` da página 7 (regra 6.0.4). |
| Devolve | a página 7A em PDF, para a pasta Meu Dossiê, para o cadastro do banco de áreas da Zion (anexo, se o formulário tiver o campo) e para a conversa com o advogado |
| Prepara | o cadastro do terreno no banco de áreas da Zion (CAD), que já é o último slide do Pilar 7, e o alinhamento de perspectiva com a equipe Zion, se a Zion avaliar que há aderência |
| Onde entra | depois da aula «Cadastre o seu terreno no banco de áreas da Zion», no fim do módulo do Pilar 7 (GUIA 5.8) |

---

## 1. A lição em uma frase e o entregável

**Frase (promessa):** Aprenda o passo a passo para estruturar uma parceria no seu terreno: entender as três modalidades com que a Zion trabalha, ver em qual o seu caso se encaixa, montar o quadro de quem entra com o quê, juntar o que a análise pede e preparar as perguntas do alinhamento e do advogado, sabendo como a sua área continua sua.

**Começar a usar × resultado externo:** a primeira versão da página 7A sai em uma tarde, com o que você tem hoje (linhas «a definir» e «não sei» são respostas válidas). A análise da Zion, o alinhamento, a resposta do advogado e a do contador levam o tempo deles. **A lição não promete parceria, investimento, investidor, renda, retorno, ocupação, crédito nem aprovação. Não é oferta de investimento. A Zion avalia cada caso.** (BR; P7, slide final; KIT, rodapé.)

**Entregável:** a **«Página 7A · Parcerias»** do Dossiê de Desenvolvimento, PDF de uma página (mais o anexo opcional «Perguntas para o advogado», uma página). Ela serve sozinha numa conversa com a equipe Zion, com o advogado, com o contador ou com a família. Traz:
- de onde você parte: o veredito da 6B (ou da página 6), o investimento refeito e a decisão da página 7, com a data de cada um;
- o que você quer resolver com o terreno (alinhamento de perspectiva) e a sua condição sobre a área;
- as três modalidades com o encaixe do seu caso (encaixa · encaixa com condição · não encaixa agora) e o motivo, a **modalidade preferida** e a alternativa, escolhidas por você;
- o quadro **«quem entra com o quê»**, item por item, com o valor que veio da sua 6A quando houver, e a soma por lado **em reais, sem percentual e sem divisão**;
- quem opera (as possibilidades da modalidade) e como a área entra (contrato de uso, capital da sociedade ou «não sei»);
- a **lista de documentos para a análise**: o que você tem, com data, e o que falta, com quem e prazo;
- as perguntas do alinhamento com a Zion, as perguntas para o advogado e a pergunta para o contador;
- **o próximo passo no banco de áreas da Zion** (cadastro feito, com data, ou a data em que você vai fazer);
- a ação de 30 dias com verificação;
- o aviso fixo: «Material educativo. Não é oferta de investimento nem proposta de parceria. A divisão do resultado, o instrumento e os contratos de cada caso se definem depois da análise da Zion, com advogado e contador. A Zion avalia cada caso.»

**Termos na tela (sem sigla solta):** modalidade, parceria, sociedade, quem entra com o quê, quem opera, quem decide, como se sai, projeto que não sai do papel, a área continua sua, contrato de uso da área, capital da sociedade, banco de áreas da Zion, alinhamento de perspectiva, análise. **SCP e SPE** aparecem sempre por extenso na primeira vez de cada tela («sociedade em conta de participação, a SCP»; «sociedade de propósito específico, a SPE»), como o Pilar 6 faz com CAPEX (GUIA 3.2), porque o advogado vai usar essas siglas. Os nomes com ™ das fontes (Quatro Portas do Terreno™, Tabela de Contribuição e Participação™, Matriz de Alçadas Zion™, Mapa de Veículos Zion™) não vão para a tela; o e-book cita no máximo dois, nas notas.

---

## 2. Públicos e situações: o que muda para cada um

A primeira tela usa as palavras do Marco Zero, pré-marcadas de `zion-t1-marco-zero`. O curso não usa "Jornada A/B" na tela (GUIA 3.2).

| Situação (texto do Marco Zero) | Jornada (interna) | Público | O que a lição faz | O que muda na ficha |
|---|---|---|---|---|
| «Tenho um terreno e ainda não hospedo ninguém» | quero começar | desenvolvedor | Lê a 6B e a página 7, avalia as três modalidades, monta o quadro sobre a 6A e prepara o cadastro | Fluxo completo |
| «Tenho uma ideia, ou o capital, e ainda não tenho o terreno» | quero começar | desenvolvedor (investidor) | Mostra que as modalidades 1 e 2 **partem da matrícula do dono** (BR); a 3 pode ser vista do lado de quem traz o capital | Modalidades 1 e 2 aparecem como «não encaixa agora: partem da área de um dono»; aviso fixo «leia terrenos com o Pilar 1 antes» |
| «Já opero uma hospedagem e quero crescer» | já opero | gestor | A modalidade 1 parte de quem já tem área e infraestrutura (RP: «Você tem uma hospedagem ou um terreno que já tem infraestrutura»); o quadro marca o que **já existe** e a conta é **da ampliação** | Opção «já existe, sem custo novo» no quadro; alerta «separe a operação atual da ampliação: o que já existe também entra na conversa» (elaboração própria a partir de 6B, modo ampliação) |
| Caixa extra: «Estou fazendo para o terreno de outra pessoa» | ambas | operador | Prepara a 7A para levar ao dono; o operador aparece no quadro como possível «quem opera» | O lado «você» passa a se chamar «o dono»; o perfil do operador entra como pergunta do alinhamento |

No e-book e na aula, cada capítulo traz as duas aplicações com as frases do curso: «Se você ainda não hospeda: …» e «Se você já opera e quer crescer: …» (P6 cap. 00; P7 cap. 07, «Aplicação · No seu caso»; GUIA 5.7).

Reversão pela expertise: quem já tem advogado e o terreno cadastrado marca isso no diagnóstico e vê «pule para o quadro; o tutorial fica de consulta».

---

## 3. Objetivos (verbos observáveis) e onde a ficha mede cada um

| # | Objetivo | Nível | Onde a ficha mede |
|---|---|---|---|
| O1 | Descrever, com as palavras do curso, as seis etapas com que a Zion olha um terreno (do cadastro às etapas do desenvolvimento) | lembrar | Tela 1 (linha do tempo) e quiz da aula. Exercício E2 |
| O2 | Explicar as três modalidades: quem entra com o quê, quem opera e se a Zion é sócia em cada uma | compreender | Tela 3 (cartões e perguntas de encaixe). Exercício E2 |
| O3 | Explicar, em linguagem simples, o que é uma sociedade (SCP e SPE): quem entra com o quê, quem decide, como se sai, e os dois jeitos de a área entrar | compreender | Tela 6 (escolha de como a área entra, com o alerta de contradição). Exercício E4 |
| O4 | Classificar cada item do projeto no lado certo do quadro para a modalidade escolhida, e somar por lado sem confundir soma com divisão | aplicar | Tela 4 (quadro) e conferência «bate com a 6A». Exercício E3 |
| O5 | Avaliar em qual modalidade o seu caso se encaixa e por quê, sem que a ficha escolha por você | avaliar | Tela 3 (encaixe com motivos; escolha da preferida e da alternativa) |
| O6 | Analisar a sua pasta: o que já existe com documento e o que falta, com dono e prazo | analisar | Tela 7 (documentos) |
| O7 | Produzir a página 7A com as perguntas do alinhamento e do advogado, a ação de 30 dias e o próximo passo no banco de áreas | criar | Telas 8 e 9, critério de conclusão (6.6), PDF baixado. Exercício E5 |

---

## 4. As seis etapas

| Etapa | O que a pessoa faz | Peça | Duração alvo | Fonte |
|---|---|---|---|---|
| **1 · Diagnosticar** | Abre com as páginas dela («veio da 6B», «veio da página 7»), confere o veredito e responde 4 perguntas: já cadastrou o terreno? tem a matrícula atualizada? já falou com advogado? a 6B está feita? | Telas 0 e 1; na aula, «Retomada · Pilar 7» e um slide de previsão | 3 min | P7 (caps. 04 e 07); 6B; GUIA 5.2 |
| **2 · Compreender** | Entende as seis etapas da Zion, as três modalidades, a sociedade em linguagem simples e como a área continua sua | Aula (15 a 20 min); e-book (caps. 00 a 10) | 20 min de aula; 50 a 70 min de leitura | BR; RP; P7; D06; F06; VOL04; PAN; KIT |
| **3 · Observar** | Vê a Marina avaliar as três modalidades e montar o quadro dela na ficha | Tutorial (roteiro 5.7); cap. 12 do e-book; Bloco 2 da aula | 4 min de vídeo | Exemplo ilustrativo (seção 7) |
| **4 · Executar** | Resolve os exercícios e preenche a ficha com o caso dela; usa o checklist para montar a pasta | Cap. 13 do e-book; ficha; checklist | 15 min de exercícios; ficha com 25 a 35 min na primeira passada **[a confirmar por Bruno]** | P1 (documentos); KIT (data room); D06 |
| **5 · Validar** | Lê o feedback em cinco partes, resolve as contradições apontadas e cumpre o critério de conclusão | Resultado, selo «Pronto para levar ao cadastro e ao advogado» | 3 a 5 min | FABRICA 3.2; alertas (6.4) |
| **6 · Entregar** | Baixa a página 7A, salva na pasta Meu Dossiê ao lado da página 7, cadastra o terreno no banco de áreas da Zion (ou marca a data) e leva as perguntas ao advogado | PDF; próxima etapa; link do cadastro (CAD) | 2 min (mais o cadastro) | P7 (slide final); KIT («Último passo»); CAD |

---

## 5. Pacote da lição: especificação de cada peça

### 5.1 Identidade e voz comuns (GUIA 1.4 e 4; igual à 6A e à 6B)
- Identidade da Trilha 1: Playfair Display (títulos, ênfase em itálico dourado) e Inter (texto, `font-variant-numeric: lining-nums`); paleta das fichas (`#16261C`, `#22382A`, `#F5F1E8`, `#EBE4D4`, `#E0BE5E`, `#7A5E12`, `#46564B`, `#D6CDB8`, `#FFFDF8`, ok `#1F5A33`/`#E1EFE3`, crítico `#9B2C1F`/`#F8E3DE`); aula com os tokens de `_motor/deck.css`. O construtor reaproveita `02-viabilidade/src/estilo.py`, `build_ebook.py`, `build_checklist.py`, `render.js` e `build_capas.js` (já na identidade do curso). Sem foto de hospedagem nas capas; na aula, as fotos já usadas no Pilar 7 (`../fotos/`), sem pessoas apresentadas como clientes ou equipe.
- Voz: "você", "nós", "a Zion"; frases curtas; "cerca de" antes de número arredondado; toda conta fecha com «Conferência: … Bate.».
- **Rótulos fixos:**
  - números da Marina: «Exemplo ilustrativo · dados fictícios. Não são preços de referência.» (os da 6A e da 6B já publicados repetem o rótulo da lição de origem);
  - **sobre a unidade da Zion na conta da Marina:** «A linha das cabanas é a cotação fictícia da 6A. Não é o preço nem o valor da unidade que a Zion põe: tipo e valor saem da análise de cada caso.»;
  - sobre a loja: «A Zion também vende esse tipo de estrutura. Compare com as outras cotações, como na 6A.» Nunca como argumento para escolher a modalidade nem a estrutura (GUIA 2.1, regras 1 e 2);
  - em toda tela com a palavra divisão, participação ou resultado: «Sem número de divisão: ela se define caso a caso, depois da análise e da conta (6A e 6B).»;
  - em toda tela jurídica: «O modelo de cada caso é definido com advogado e contador.»
- **Frases-assinatura citadas com a origem:**
  - «O dinheiro muda de quem é o risco. Não muda a conta.» (Pilar 7, cap. 00) · a frase central da lição;
  - «Não confunda precisar de dinheiro com precisar de um sócio.» · «Escolha o sócio pela década, não pelo cheque.» · «O sócio leva resultado, decisão, informação e saída.» · «Não existe percentual universal: pesa o que cada um põe, o risco, a responsabilidade e a dedicação.» · «Um sim sem documento ao lado vale um não.» · «Terra, trabalho, conhecimento: também tem o que pôr na mesa.» (Pilar 7, aula e e-book);
  - «Quem opera é a primeira pergunta de qualquer banco ou investidor.» (Pilar 7, aula, «Pré-venda e parceria»);
  - «Não é quanto você quer pelo terreno. É o que você quer resolver com esse terreno.» (Volume 04 · Estratégia, cap. 10, citado no D06) · abre o alinhamento de perspectiva;
  - «Sociedade desfeita raramente se desfaz por dinheiro. Desfaz-se porque o que cada um entregou nunca foi escrito.» (Volume 04 · Estratégia, cap. 11, citado no D06);
  - «SPE separa o projeto do seu patrimônio. SCP organiza a entrada de sócio participante.» (Panorama, citado no D06 e no F06);
  - «A estrutura jurídica não é o freio do negócio. É o chassi.» (Volume 05 · edição do projeto, citado no F06);
  - «Escolha a mais simples que resolva o seu risco real, e confirme com advogado e contador.» (Volume 04 · Estratégia, cap. 09, citado no D06);
  - «Participação não é poder.» (D06, cap. 05) · «Liste as cláusulas críticas antes de falar de valor.» (Volume 04 · Estratégia, cap. 10, citado no D06);
  - «Quando a conta não fecha, a conta está certa.» (Jornada do COMO, citada na 6B) · «Onde não souber, marque "Não sei": vira a sua tarefa da semana.» (Comece aqui) · «A Zion avalia cada caso.»
- **Não usar:** qualquer número do `COPY_PARCEIRO.md`; «Seja o próximo destino»; «parceiro Zion» como título que a pessoa ganha; «garantido», «renda passiva», «sociedade com a Zion» como fato; Rodrigo e Priscila (GUIA 2.2); «Land Bank Zion» (o e-book do Pilar 7 usa esse nome, mas a aula, o Kit e o formulário usam «banco de áreas da Zion»: a 7A segue os três últimos, ver 13.B).
- **Aviso educativo** (e-book em «Como ler» e nas notas, checklist, ficha, aula): «Material educativo. Não é oferta de investimento, proposta de parceria nem recomendação de sociedade ou de qualquer fonte de capital. Não é promessa de parceria, investimento, investidor, renda, retorno, ocupação, crédito, compra, venda ou entrada no banco de áreas da Zion. Sociedade, contratos, uso da área, garantias e impostos: quem confirma no seu caso é o advogado e o contador. A Zion avalia cada caso.» (a partir do rodapé do slide final do Pilar 7). Sem rodapé corrido no e-book (GUIA O1). Sem travessão no texto das peças.

### 5.2 E-book (PDF A4, molde do Pilar 7 e da 6B)
- **Capa:** verde `#16261C` com margem branca, sem logo e sem foto; sobretítulo «TRILHA 1 · PILAR 7 · APROFUNDAMENTO 7A · MÉTODO ZION»; título «Parcerias com a Zion: *quem entra com o quê, e a área continua sua*» (ênfase `#E0BE5E`); deck: «As três modalidades com que a Zion trabalha, a sociedade em linguagem simples, o quadro de quem entra com o quê e o que levar para a análise. Ao fim deste e-book você está pronto para a página 7A do seu Dossiê, Parcerias.»; numeral gigante «7A»; rodapé «Zion Hospitality Business · Transforme Seu Terreno em um Projeto de Hospedagem de Sucesso · Aprenda o passo a passo com o Método Zion» **[a confirmar por Bruno: nome do curso, GUIA 1.1]**.
- **Anatomia de cada capítulo** (GUIA I10): «CAPÍTULO NN · RÓTULO», título que afirma com ênfase em itálico, deck, régua dourada, numeral, tabela «Por que fazer isso / Como vamos fazer / Para que serve», «Neste capítulo», capitular, «Exemplo ilustrativo», «Pare e pense» com «Ver a resposta», «Aplicação · No seu caso» (as duas situações), «Faça agora», «Para levar», e nos capítulos 08 a 10 a caixa **«Leve ao advogado»**.
- **Tamanho:** 40 a 50 páginas no tamanho de letra do Pilar 7 **[a confirmar por Bruno]**.

| Cap. | Título que afirma | Conteúdo | Fontes |
|---|---|---|---|
| (capa) | Capa e sumário | como acima | P7 (molde) |
| 00 | Como usar este aprofundamento | «Este pilar em três respostas»; capitular: «Seja bem-vindo ao aprofundamento 7A. Você já fez a página 7 no Pilar 7, com a decisão, as seis fontes e a diferença entre precisar de dinheiro e precisar de um sócio. Aqui ela ganha uma página irmã, a 7A, que abre a parte "com quem": a parceria.»; «Antes que você pense» («A Zion vai entrar no meu projeto?» → a Zion avalia cada caso; «Vou perder o meu terreno?» → cap. 09 e o advogado; «Quanto eu ganho?» → cap. 10: a divisão sai da análise, sem número aqui); «Duas situações, o mesmo método»; «Como ler» (rótulos e aviso educativo); «Revisite · Pilar 7 e 6B» (as seis fontes e a sexta, parceria com quem opera; os três tipos de sócio; o veredito da sua 6B) | P7 caps. 00, 03, 04; 6B; MZ; CA |
| 01 | A Marina parte da página 7 e da 6B | A página 7 dela (Avançar, cerca de R$ 690 mil, «procura dinheiro, não sócio»); a 6A (CAPEX R$ 791.131); a 6B (Redesenhar; o que sobra R$ 57.819,79; 15,0 anos; ajustado 8,3 anos em «Testar»); a frase-chave: «O dinheiro muda de quem é o risco. Não muda a conta.»; por que uma parceria não transforma Redesenhar em Avançar (seção 7.6) | P7; 6A; 6B |
| 02 | Como a Zion olha um terreno: seis etapas | As seis etapas da estratégia da Zion, na ordem de Bruno: 1 seleção pela plataforma (cadastro no banco de áreas); 2 potencial e infraestrutura; 3 alinhamento de perspectiva; 4 o instrumento jurídico explicado; 5 a área é sua, e como isso fica escrito; 6 as etapas do desenvolvimento. O que a análise olha primeiro, pelo Kit: índice de aproveitamento e custo por m² contra o preço do mercado; ocupação de equilíbrio contra a ocupação da região; tempo de volta no conservador («Como a Zion lê este documento»). «Estar no banco de áreas não garante investimento, venda ou sociedade.» | BR; KIT; P7 cap. 07; CAD |
| 03 | O alinhamento começa pelo que você quer resolver | «Não é quanto você quer pelo terreno. É o que você quer resolver com esse terreno.»: renda mensal, um valor de uma vez, deixar para os filhos, ver a terra produzindo, continuar morando ao lado; quanto você quer operar; por quanto tempo aceita a área comprometida com o projeto; a sua condição sobre a área; as seis perguntas antes de dividir (Pilar 7) | VOL04 cap. 10 (via D06); P7 |
| 04 | Modalidade 1 · A Zion como parceira | Você entra com a área e a infraestrutura (deck, luz, água, internet, fossa, mobília); a Zion entra com as cabanas, a marca e a reputação, o sistema e a gestão das reservas e a formação da equipe; quem opera depende do caso, com as duas possibilidades (você ou alguém contratado por você; um gerente local contratado e formado pela Zion); para quem já opera, a infraestrutura que já existe; é uma sociedade: as seis perguntas do Pilar 7 valem | BR; RP; FMP (pergunta 6); P7 |
| 05 | Modalidade 2 · Investidor, Zion e você | A partir da sua matrícula, a Zion avalia buscar investimento para estruturar o projeto na sua área: investidor, Zion e você; quem opera depende do caso; antes de qualquer investidor, a conta precisa sustentar o pedido (Pilar 7: «Três sim, ou um não»); o papel de cada um sai da análise; **não é oferta de investimento** | BR; P7 caps. 02 e 03; KIT |
| 06 | Modalidade 3 · Você e um investidor, com o método | Você faz com um investidor seu, seguindo as instruções da Zion, que são o próprio curso e a plataforma; pode comprar as estruturas da loja da Zion, como de qualquer fornecedor, com três cotações (6A); a Zion não é sócia; o limite de perda e o mapa das fontes do Pilar 7 mandam; «Escolha o sócio pela década» | BR; P7 caps. 03 e 04; 6A; KIT |
| 07 | Quem entra com o quê, e quem opera | O quadro de 18 itens (6.1, tela 4) com os lados possíveis em cada modalidade; somar por lado é ver o tamanho, não dividir; as quatro contribuições (capital com data; terra pelo laudo da terra nua; trabalho e gestão pela remuneração de mercado; marca, sistema e conhecimento com critério escrito); «pagar a mercado e também contar é cobrar duas vezes»; quem opera e como é pago | D06 cap. 05 (VOL04 cap. 11); P7; RP |
| 08 | A sociedade, em linguagem simples | O que é uma sociedade; **SCP**: «organiza a entrada de sócio participante»; um sócio aparece e opera (o ostensivo), os outros entram e participam (PAN; VOL05p via F06); **SPE**: a empresa de um só empreendimento, que separa o projeto do seu patrimônio e é o veículo que o capital de fora entende (VOL04 e PAN via D06); quem entra com o quê; **quem decide** (participação não é poder: o que se decide sozinho, com duas assinaturas, com todos); **como se sai** (prazo, avaliação, pagamento, preferência, morte ou incapacidade) e **o projeto que não sai do papel**; «Escolha a mais simples que resolva o seu risco real»; caixa «Leve ao advogado» | PAN; VOL04 caps. 09 e 11; VOL05p; D06 caps. 04 e 05; F06 (glossário) |
| 09 | A área continua sua: como isso fica escrito | As fontes mostram dois jeitos de a área entrar num projeto: **por contrato de uso**, com a área seguindo na sua matrícula, ou **no capital da sociedade** («integralizar é transferir um bem ao capital de uma empresa»: a área passa a ser da sociedade) (VOL04 cap. 10 via D06; D06, rascunho B: «a área entra por sociedade com a dona ou contrato longo, decidido com advogado»). O que perguntar em cada modalidade (ninguém afirma aqui qual instrumento vale para o seu caso); prazo, o que acontece com as cabanas no fim, garantia (Pilar 7: duas fontes podem pedir o mesmo terreno); caixa «Leve ao advogado» | VOL04 cap. 10; D06 caps. 03 e 04; P7 (garantia); CJ (só como lista de temas) |
| 10 | A divisão: o que entra na conversa | Sem números. O que pesa (Pilar 7): o que cada um põe, o risco, a responsabilidade e a dedicação; **sobre qual degrau da 6B se divide** (receita bruta, resultado antes da reserva ou o que sobra mudam tudo, elaboração própria a partir da 6B); quem paga a reserva de reposição; quem cobre o mês que aperta do primeiro ano; quem paga quem opera; por quanto tempo; saída e projeto que não sai do papel; «a proporção da conta é o ponto de partida da negociação, não o fim» (VOL04 via D06); «Liste as cláusulas críticas antes de falar de valor» | P7; 6B; D06 cap. 05; VOL04 caps. 10 e 11 |
| 11 | O que levar para a análise | A lista de documentos (6.1, tela 7) com quem emite cada um; o que só se pede depois (laudo de avaliação, só se a área for entrar no capital); o cadastro do banco de áreas: o campo «Dossiê do curso», a seção do Pilar 7 e a autorização para apresentar o terreno caso a caso; dados pessoais só para quem precisa | P1 (documentos); P7 cap. 07 (a pasta); KIT (data room); CAD; INV; D06 cap. 02 |
| 12 | A parceria da Marina, inteira | Exemplo resolvido (seção 7) com as conferências «Bate.» | Exemplo ilustrativo |
| 13 | Pratique com a Marina | Exercícios E2 a E5 com gabarito comentado (5.4) | Exemplo ilustrativo |
| 14 | A página 7A e o próximo passo | Como preencher a ficha; o próximo passo no banco de áreas; o advogado e o contador; o que fazer se o veredito da 6B é Redesenhar | P7; CAD; 6B |
| ✓ | Confira o que ficou | «Pare e pense» com «Ver a resposta»; «O 7A em dez linhas»; «Faça agora · A minha página 7A»; notas e fontes com o aviso educativo | (fecho) |

### 5.3 Aula interativa (molde `pilar7-aula/` + `_motor/`, igual à 6A e à 6B)
- `docs/trilha1/apresentacao/pilar7a-aula/index.html`; título «Aprofundamento 7A · Parcerias com a Zion»; 34 a 38 slides; 15 a 20 min; até cerca de 40 palavras por slide; texto longo nas notas.
- `data-bloco`, na ordem: «Abertura», «Como funciona esta aula», «Retomada · Pilar 7», «Bloco 1 · As três modalidades e a sociedade», «Bloco 2 · A parceria da Marina», «Quiz relâmpago», «Resumo», «O 7A em cinco frases», «A sua página 7A», «Próximo». Nenhuma sigla interna na barra; "Bloco" só no sentido do curso (GUIA I8).
- **Sequência:**
  1. Capa com o selo «Método Zion · Etapa 4 · Fechar a conta».
  2. «O que você vai fazer aqui»: Assistir · Responder · Sair com a página 7A.
  3. «Você já fez a página 7 no Pilar 7. Aqui ela ganha uma página irmã, a 7A, que abre a parte "com quem".»
  4. «Retomada · Pilar 7» («Responda de cabeça. Errar aqui também ensina.»): «Não confunda precisar de dinheiro com…» (precisar de um sócio); «O sócio leva quatro coisas. Quais?» (resultado, decisão, informação e saída); «Um terreno com o Dossiê feito entrou no banco de áreas da Zion. O que isso garante?» (nenhuma das três: a Zion avalia cada caso). Todas do Pilar 7.
  5. Previsão: «A conta da Marina deu Redesenhar na 6B. Se a Zion entrar com as cabanas, a conta do projeto passa a fechar?» (resposta no Bloco 2).
  6. Bloco 1: as seis etapas da Zion (linha do tempo); o alinhamento («o que você quer resolver»); Modalidade 1 (cartões «você entra com» / «a Zion entra com» / «quem opera: depende do caso»); Modalidade 2; Modalidade 3; Quiz relâmpago 1 («Em qual modalidade a Zion não é sócia?» → 3); a sociedade em quatro cartões (o que é · quem entra com o quê · quem decide · como se sai); SCP e SPE em uma frase cada; os dois jeitos de a área entrar; Quiz relâmpago 2 («A área entrou no capital da sociedade. Ela continua só sua?» → não: passou à sociedade; para continuar sua, ela entra por contrato de uso; quem confirma é o advogado); «A divisão: o que entra na conversa» (sem número).
  7. Bloco 2: a Marina parte da 6B; avalia as três modalidades (encaixe de cada uma, clique a clique); monta o quadro da modalidade 1 (as somas por lado, com o rótulo da linha das cabanas); a resposta à previsão: «O dinheiro muda de quem é o risco. Não muda a conta.» (seção 7.6); como a área dela entra (não sei → pergunta ao advogado); documentos; as perguntas; o próximo passo (cadastro); Quiz relâmpago 3 («Qual é a ação de 30 dias da Marina?»).
  8. «Resumo» e «O 7A em cinco frases».
  9. «A sua página 7A»: nome (sem e-mail, nada é enviado) e a ficha embutida **[a confirmar por Bruno, como na 6A e na 6B]**.
  10. «Próximo · o cadastro no banco de áreas da Zion e o advogado», com «Lembre: salve o PDF da página 7A na pasta Meu Dossiê, ao lado da página 7», «Esta ficha não envia nada: o PDF fica só com você.», o botão «Abrir o cadastro do terreno» (mesmo link do slide final do Pilar 7) e o aviso educativo.
- Simuladores do motor: escolha (quiz), marcar (as três modalidades com o encaixe), e um quadro clicável «quem entra com o quê» com as somas por lado (sem percentual). Selo «Exemplo ilustrativo · dados fictícios» em todo número da Marina.

### 5.4 Exercícios (dentro do e-book, cap. 13, com gabarito comentado)
- **E1 · Resolvido:** a parceria da Marina (cap. 12).
- **E2 · Classificação intercalada** (14 itens; para cada um: em qual etapa da Zion entra ou em qual modalidade cabe, com a explicação do erro): «a Zion entra com a marca e a gestão das reservas» → modalidade 1; «a Zion não é sócia» → modalidade 3; «parte da matrícula do dono e busca investimento» → modalidade 2; «quem opera é um gerente formado pela Zion» → possibilidade das modalidades 1 e 2, nunca regra; «comprar as estruturas na loja da Zion» → pode acontecer em qualquer uma, e na 3 é compra, não sociedade; «cadastro no banco de áreas» → etapa 1; «entender o potencial e a infraestrutura» → etapa 2; «o que você quer resolver com o terreno» → etapa 3; «SCP ou SPE» → etapa 4, com advogado e contador; «a área continua sua» → etapa 5; «projeto, licença, obra, pré-abertura» → etapa 6; «estar no banco de áreas garante sociedade» → falso; «a divisão é 50/50» → falso: não existe percentual universal; «a parceria resolve a conta que deu Redesenhar» → falso (seção 7.6).
- **E3 · Parcialmente resolvido (o quadro):** no quadro da modalidade 1 da Marina (seção 7.4), suponha, só para treinar, que no alinhamento o deck das cabanas passe para o lado da Zion. Pede-se a nova soma de cada lado e a conferência com a 6A.
  - Lado dela: 179.200 − 33.600 = **R$ 145.600**; lado da Zion: 321.700 + 33.600 = **R$ 355.300**; a definir (sem reserva e sem giro): **R$ 187.040**.
  - Conferência: 145.600 + 355.300 + 187.040 = 687.940 (subtotal da 6A); + 103.191 de reserva = 791.131 (CAPEX da 6A). Bate.
  - Pergunta de reflexão (gabarito): «Isso muda a divisão do resultado?» Não se sabe: a divisão não é a proporção do que cada um pôs; pesa também o risco, a responsabilidade e a dedicação (Pilar 7), e se define na análise.
- **E4 · Leve ao advogado (a área):** a Marina quer que a área continue dela. Para cada frase, diga se ela pode afirmar sozinha ou se é pergunta ao advogado: «Na SCP, a área continua minha» (pergunta); «Se a área entrar no capital da sociedade, ela passa à sociedade» (as fontes dizem isso: integralizar é transferir; mesmo assim, confirme); «Um contrato de uso por prazo longo mantém a área na minha matrícula» (pergunta: prazo, registro e o que acontece com as cabanas no fim); «Posso dar a área em garantia ao banco e também usá-la na parceria» (pergunta; Pilar 7: duas fontes podem pedir o mesmo terreno); «Se o projeto não sair do papel, a área volta livre para mim» (pergunta: é a cláusula do projeto que não sai do papel).
- **E5 · Em branco:** o seu quadro em 18 linhas, com o lado de cada item e a origem do valor; as cinco perguntas que você leva ao advogado; a frase «O que eu quero resolver com o meu terreno é…». É a ponte para a ficha.

### 5.5 Ficha «Faça agora · A sua parceria» (gera a página 7A)
- **Caminhos:** lógica pura em `producao/trilha1-aprofundamento/03-parcerias/src/logic.js` (sem DOM; testes em `tests/test_logic.js`, escritos antes da interface); interface em `docs/trilha1/pilar7a/index.html` + `logic.js`, no molde de `pilar6b/`; o caso da Marina num só arquivo de dados (`src/caso.py` → `EXEMPLO` de `logic.js` gerado ou conferido a partir dele), para que ficha, e-book, aula e tutorial usem os mesmos números.
- **Título e cabeçalhos:** «Faça agora · A sua parceria»; tela «Zion · Método Zion / Pilar 7 / Aprofundamento 7A · Parcerias»; PDF «Zion · Dossiê de Desenvolvimento · Página 7A · Parcerias», nome e «Terreno em cidade/UF», rodapé educativo e "k/n".
- **Leituras do aparelho** (origem escrita ao lado; leitura tolerante: `resumo.dados`, `dados` na raiz, JSON quebrado → campo vazio, sem erro): as chaves da seção 0. Sem a 6B, a ficha usa a página 6 (`zion-t1-pilar6`, `v` e `total`) e mostra o alerta T2.
- **Salvamento:** `zion-t1-pilar7a`, com `respostas` e `resumo.dados` (6.8). Nada é gravado nas outras chaves.
- **Sem envio de dados.** Tela final e PDF: «Esta ficha não envia nada: o PDF fica só com você.» e «Salve o PDF da página 7A na pasta Meu Dossiê, ao lado da página 7.» O cadastro do banco de áreas é um **link** para o formulário (CAD); a ficha não preenche nem envia o formulário **[a confirmar por Bruno: as fichas dos Pilares 1 a 7 têm "Enviar ao banco de áreas"; a 7A, como a 6A e a 6B, não envia]**. O montador do Pilar 7 não lê `zion-t1-pilar7a`.
- **Telas:** 0 Abertura · 1 De onde você parte · 2 O que você quer resolver · 3 As três modalidades · 4 Quem entra com o quê · 5 Quem opera · 6 A sociedade e a área · 7 O que levar para a análise · 8 As suas perguntas · 9 O próximo passo · Resultado · Ação de 30 dias · PDF.
- **A ficha nunca escolhe a modalidade, nunca sugere instrumento (SCP ou SPE), nunca calcula percentual, participação ou divisão, e nunca insere valor de referência** (6.0).
- Campo `turma` (`?turma=acompanhamento`): muda só o texto da próxima etapa (seção 8).

### 5.6 Checklist em PDF (1 a 2 páginas, A4)
«Checklist da página 7A · antes do cadastro e da conversa com o advogado». Paleta e fontes do e-book; sobretítulo «TRILHA 1 · PILAR 7 · APROFUNDAMENTO 7A»; `Pilar-7A-Parcerias-checklist.pdf`. Nenhum percentual, nenhum preço, nenhum prazo de contrato.
1. **A conta antes da conversa:** a 6A e a 6B feitas (ou a página 6), com data; o veredito escrito; se é Redesenhar, os redesenhos da 6B na pasta.
2. **O que você quer resolver:** escrito em uma frase; a sua condição sobre a área; quanto você quer operar.
3. **A modalidade:** preferida e alternativa, com o motivo; a ficha não escolheu por você.
4. **O quadro:** todo item com um lado ou «a definir»; valores com origem (6A, cotação, estimativa); somar por lado não é dividir.
5. **A área:** como ela entra (contrato de uso, capital da sociedade ou «não sei»), e a pergunta ao advogado escrita.
6. **A pasta para a análise:** matrícula atualizada; CAR; zona confirmada; consulta prévia; certidões; ITR e CCIR (rural) ou IPTU (urbano); fotos do terreno; o que já existe de infraestrutura; o Dossiê das páginas 0 a 7; a 6A e a 6B; a 7A. Laudo de avaliação só se a área for entrar no capital, e depois da conversa (D06).
7. **Pergunte ao seu advogado** (a lista da tela 8, com data e nome de quem respondeu).
8. **Pergunte ao seu contador:** «Se eu entrar numa sociedade (SCP ou SPE) com a minha área, como eu recebo e qual imposto incide no meu caso?» (a partir de F06: «quem entra no capital, pessoa física ou empresa, pode mudar o regime tributário da sociedade?»).
9. **Depois da 7A:** salve o PDF; cadastre o terreno no banco de áreas da Zion e anexe o Dossiê; nada assinado antes do advogado. A Zion avalia cada caso.

### 5.7 Roteiro do tutorial da ficha (só o roteiro; sem gravar)
- Formato de `producao/clube/tutoriais-video/specs/ficha-pilar6.json` (`voice`: `pt-BR-FranciscaNeural`; cenas com `say` e `actions`: `card`, `goto`, `show`, `fillStart`, `click`, `wait`), igual ao `viabilidade.json` da 6B. Arquivos: `03-parcerias/tutorial/parcerias.json` e `ROTEIRO.md`; servidor local como na 6B (`http://localhost:8790/trilha1/pilar7a/`), com o `localStorage` semeado com as páginas 1, 5, 6A, 6B e 7 da Marina. 16:9; **alvo de 4 min, teto de 5**. Entra logo depois do Faça agora. Selo «Exemplo ilustrativo · dados fictícios» em toda cena com número.

| # | Ação na tela | Narração (ideia; o roteirista escreve o texto final) |
|---|---|---|
| 1 | Card «Aprofundamento 7A · Parcerias com a Zion · Quem entra com o quê, e a área continua sua» | O que você leva: a página 7A, irmã da página 7 |
| 2 | Abertura; situação «Tenho um terreno e ainda não hospedo ninguém» (veio do Marco Zero) | Esta ficha não envia nada |
| 3 | Tela 1: aparecem «6B: Redesenhar», investimento R$ 844.655,02, página 7 «Avançar», «não preciso de sócio agora» | De onde a Marina parte; a frase do Pilar 7: o dinheiro muda de quem é o risco, não muda a conta |
| 4 | Tela 2: «ver a terra produzindo», «deixar para os filhos», condição «a área continua minha», «acompanhar sem operar todo dia» | O alinhamento começa pelo que ela quer resolver |
| 5 | Tela 3: as três modalidades, cada uma em «encaixa com condição», com os motivos | A ficha não escolhe. Ela escolhe a 1 e deixa a 3 como alternativa |
| 6 | Tela 4: o quadro preenchido pela modalidade 1; valores da 6A; somas por lado | Somar é ver o tamanho, não dividir. A linha das cabanas é a cotação fictícia da 6A |
| 7 | Tela 5: quem opera, «depende do caso», as duas possibilidades | Quem opera é a primeira pergunta |
| 8 | Tela 6: SCP e SPE em uma frase; «como a área entra: não sei» vira pergunta ao advogado | O modelo de cada caso é definido com advogado e contador |
| 9 | Tela 7: documentos: matrícula e CAR com data; faltam zona, consulta prévia, certidões | A pasta para a análise |
| 10 | Tela 8: perguntas do alinhamento e do advogado | As perguntas certas, antes de falar de valor |
| 11 | Tela 9 e resultado: alertas, ação de 30 dias «cadastrar o terreno», prazo 28/12/2026 | O próximo passo no banco de áreas. A Zion avalia cada caso |
| 12 | PDF baixado; lembrete da pasta Meu Dossiê | Salvar ao lado da página 7 |

- Gravação só depois do "aprovado" de Bruno e da revisão jurídica do texto da narração.

### 5.8 Capas das aulas (ClickMax)
1280 × 720; Playfair + Inter; logo Zion no topo; ícone à direita; código de cor por tipo, igual à 6A e à 6B: aula `#0F1A14`, Faça agora `#F5F1E8`, e-book `#5B3A29`, checklist `#EBE4D4`, tutorial `#22382A`, dourado `#E0BC64`. Sobretítulo «PILAR 7 · APROFUNDAMENTO 7A»; selos «COMECE POR AQUI», «FERRAMENTA · PDF», «VÍDEO · PASSO A PASSO», «PDF · LEITURA», «PDF · CHECKLIST». Arquivos `p7a-c-*.jpg`, gerados pelo `build_capas.js` da 6B.

### 5.9 Onde cada peça entra no ClickMax (para o publicador; nada é feito agora)
- **Trilha 1** (conteúdo `fa9a6c54`), módulo **Pilar 7** `430dbc2f-7ba7-42d1-ae17-4cfdbe29c356`: cinco aulas novas, **`enabled=false`**, logo depois da aula «Cadastre o seu terreno no banco de áreas da Zion» (conferir a ordem real com `lessons_list` antes; o `INVENTARIO.md` lista, no Pilar 7, um tutorial depois do cadastro: as aulas da 7A entram depois do cadastro e de qualquer peça que pertença ao Pilar 7 propriamente).
- **Cópia Plataforma** (conteúdo `79d3e792`), módulo Pilar 7 `423f6a9f-c817-4a15-b678-874413b9514f`: as mesmas cinco, **`enabled=false`**, na mesma posição. Lembrete: essa cópia é entregue pela Mini Mentoria (R$ 47) e pelo Club.
- Nomes, na ordem: «Aprofundamento 7A · Parcerias com a Zion · Aula interativa» (link externo `pilar7a-aula/`) · «… · Faça agora · A sua parceria» (link externo `pilar7a/`, comentários ligados) · «… · Tutorial da ficha» (vídeo, depois de gravado) · «… · E-book (PDF)» · «… · Checklist (PDF)». Capas `p7a-c-*.jpg`.
- **Ligar só depois de duas coisas: a revisão jurídica das cinco peças (seção 13) e o "aprovado" de Bruno.** As aulas atuais do Pilar 7 ficam intocadas.

---

## 6. Regras da ferramenta (testáveis)

### 6.0 Convenções e proibições (cada uma vira teste)
1. Dinheiro em reais, até 2 casas; somas sem arredondar; nenhuma divisão por zero (não há divisão no cálculo).
2. `hoje` entra como parâmetro.
3. **"Não sei" e «a definir» são estados explícitos, nunca zero escondido nem lado escolhido pela ficha.**
4. **Proibições:** a ficha não lê `participacao_ilustrativa` da página 7; não calcula nem mostra percentual de contribuição, participação, divisão ou resultado; não mostra a soma de um lado dividida pelo total; nenhum campo de `resumo.dados` se chama `participacao*`, `divisao*` ou `*_pct` (exceto os percentuais lidos da 6B e mostrados como vieram, com a origem); o PDF não contém o padrão «número + %» ao lado das palavras «Zion», «você», «dono» ou «investidor».
5. A ficha **nunca pré-seleciona** `preferida` nem `alternativa`; nunca sugere SCP ou SPE; nunca preenche valor por referência; nunca usa as palavras «garantido», «aprovado» (sobre parceria) ou «sócio da Zion» como fato.
6. Na modalidade 3, o lado «Zion» não existe no quadro (a Zion não é sócia, BR); a compra de estruturas da loja aparece como fornecedor, não como lado.
7. Na modalidade 1, o lado «investidor» não existe no quadro (BR: dono e Zion).
8. A área (item 1) fica sempre do lado «você» (ou «o dono», se `paraOutro`), travada, nas três modalidades (BR: «a área é do dono»); o que muda é **como ela entra** (tela 6).

### 6.1 Entradas

**Tela 0 · Abertura:** `nome` (2 a 60, do perfil salvo), `projeto` (2 a 60, obrigatório), `cidadeUF` (2 a 60), `situacao` (`terreno` / `ideia` / `opero`, textos do Marco Zero, pré-marcada), `paraOutro` (booleano), diagnóstico `d1` a `d4` («já cadastrei o terreno no banco de áreas: sim / não / não sei»; «tenho a matrícula atualizada: sim / não»; «já falei com um advogado sobre o projeto: sim / não»; «a 6B está feita: sim / não»), `turma`.

**Tela 1 · De onde você parte** (lidos, com «veio de …», editáveis só onde indicado)

| Campo | Unidade | Obrigatório | Faixa e "não sei" |
|---|---|---|---|
| `veredito6B` | Avançar / Testar / Ajustar / Pausar / Redesenhar / «não fiz» | sim | de `veredito_pessoa` (ou `veredito_sugerido`) da 6B; sem 6B: «não fiz» e a ficha mostra o veredito da página 6, se houver |
| `investimento` | R$ ou «não sei» | não | 0 a 100.000.000; de `investimento_6b`, senão `investimento_total` da 6A, senão `total` da página 6 (origem escrita) |
| `capex` | R$ ou «não sei» | não | de `capex_fase` da 6A |
| `sobraCons` | R$ ou ausente | não | de `sobra[0]` da 6B (só leitura) |
| `decisao7` | avançar / ajustar / parar / ausente | não | da página 7 |
| `socio7` | não / dinheiro / opera / portas / ausente | não | da página 7 |
| `limite7` | R$ ou «em branco» | não | de `resumo.dados.limite` da página 7 |
| `docs1` | lista | não | de `respostas.documentos` da página 1 (`matricula`, `car`, `zoneamento`, `consulta_previa`) |
| `unidadesFase`, `unidadesProjeto` | inteiros | não | da 6A, senão da página 5 |

**Tela 2 · O que você quer resolver**

| Campo | Unidade | Obrigatório | Faixa e "não sei" |
|---|---|---|---|
| `querResolver` | múltipla: renda mensal · um valor de uma vez · deixar para os filhos · ver a terra produzindo · continuar morando ao lado · outro (texto 2 a 120) | sim (ao menos 1) | (lista fixa; fonte VOL04 cap. 10 via D06) |
| `condicaoArea` | «a área continua minha» é condição / não é condição / não sei | sim | (escolha) |
| `dedicacao` | quero operar no dia a dia / quero acompanhar sem operar / não quero me envolver na operação / não sei | sim | (escolha) |
| `horizonteAnos` | anos ou «não sei» | não | 1 a 50, inteiro; texto: «por quanto tempo você aceita a área comprometida com o projeto». A ficha não sugere prazo |

**Tela 3 · As três modalidades** (cartões com a descrição de Bruno; depois as perguntas de encaixe)

| Campo | Unidade | Obrigatório | Faixa e "não sei" |
|---|---|---|---|
| `qInfra` | «consigo entrar com a infraestrutura da unidade (deck, luz, água, internet, fossa, mobília)»: sim / em parte / não / não sei | sim | (escolha; texto do quadro de RP e FMP pergunta 6) |
| `qInfraExiste` | múltipla: energia · água · acesso por estrada · internet · construção existente · nada disso ainda | não | (lista de FMP pergunta 3) |
| `qCapital` | «tenho capital próprio, ou um investidor meu, para a obra»: tenho / em parte / não / não sei | sim | (escolha; liga ao limite de perda do Pilar 7) |
| `qDividir` | «aceito dividir resultado e decisões com um sócio»: sim / depende / não | sim | (escolha; Pilar 7, seis perguntas) |
| `qConduzir` | «quero conduzir a obra e a operação, com o método do curso»: sim / com ajuda contratada / não | sim | (escolha) |
| `preferida` | 1 / 2 / 3 | sim | **nunca pré-marcada** |
| `alternativa` | 1 / 2 / 3 / nenhuma | não | diferente de `preferida` |
| `motivo` | texto | sim | 10 a 300 caracteres |

**Tela 4 · Quem entra com o quê** (18 itens fixos; para cada item: `lado` e, se quiser, `valor` e `origem`)
- `lado` ∈ {`voce`, `zion`, `investidor`, `a_definir`, `existe` (só se `situacao = opero` ou `qInfraExiste` marcado), `nao_se_aplica`}, respeitando 6.0.6 a 6.0.8.
- `valor`: R$ de 0 a 100.000.000, ou vazio; `origem` ∈ {`6A`, `cotacao`, `estimativa`, `branco`}; dica ao lado: «na sua 6A: Parte N» (de `parteN`), sem preencher sozinha.
- **Os 18 itens** (com a parte da 6A em que a linha costuma estar): 1 A área (terreno; sem valor somado: «fora da conta, mas não de graça», P6) · 2 Deck das unidades (Parte 3) · 3 Luz: rede e ligação das unidades (Parte 2) · 4 Água e esgoto: poço, reservatório, fossa ou tratamento, ligações (Parte 2) · 5 Internet (Parte 2) · 6 Mobília e equipamentos da unidade (Parte 4) · 7 As unidades: cabanas ou estruturas (Parte 3) · 8 Infraestrutura comum: acesso, estacionamento, caminhos, drenagem (Parte 2) · 9 Áreas de apoio e comuns (Parte 3 e equipamentos do apoio da Parte 4) · 10 Projetos, licenças e documentação (Parte 1) · 11 Enxoval, utensílios e suprimentos (Parte 5) · 12 Pré-abertura, sem o treinamento (Parte 6) · 13 Formação da equipe (Parte 6) · 14 Marca e reputação (sem valor no CAPEX) · 15 Sistema e gestão das reservas (sem valor no CAPEX) · 16 Operação do dia a dia (sem valor no CAPEX; liga à tela 5) · 17 Reserva do imprevisto (Parte 7) · 18 Capital de giro (da 6B, senão da 6A).
- **Sugestão da modalidade** (marcada «sugestão da modalidade, confirme»; aplicada só quando a pessoa toca em «Preencher pela modalidade N»; ver 6.2.2).

**Tela 5 · Quem opera:** `opera` ∈ {`eu`, `contratado_por_mim`, `gerente_zion` (só modalidades 1 e 2), `depende_do_caso` (só 1 e 2), `nao_sei`}. Texto fixo: «Nas modalidades 1 e 2, quem opera depende do caso: pode ser você, ou alguém contratado por você; pode ser um gerente local contratado e formado pela Zion. Na 3, é você ou quem você contratar.» (BR; RP). `opera` sincroniza o lado do item 16 (eu e contratado → `voce`; gerente_zion → `zion`; depende e não sei → `a_definir`).

**Tela 6 · A sociedade e a área**

| Campo | Unidade | Obrigatório | Faixa e "não sei" |
|---|---|---|---|
| `areaEntra` | «por contrato de uso: a área segue na minha matrícula» / «no capital da sociedade: a área passa à sociedade» / «não sei» | sim | padrão vazio; «não sei» vira pergunta ao advogado (A1) |
| `instrumentoEntender` | SCP / SPE / as duas / não sei | não | só «o que eu quero entender com o advogado»; a ficha não recomenda |
| `querEscrito` | múltipla (10): o valor de cada contribuição · quem decide o quê · como se sai · o projeto que não sai do papel · o prazo · o que acontece com as cabanas no fim · a área continua minha · garantia sobre a área · quem paga quem opera · quem cobre o primeiro ano | sim (ao menos 3) | (lista a partir de D06 caps. 04 e 05, P7 e CJ) |

**Tela 7 · O que levar para a análise** (12 documentos; para cada um: `status` ∈ {`tenho`, `falta`, `nao_se_aplica`}; se `tenho`, `data` (não futura); se `falta`, `quem` (2 a 60) e `prazo` (data, hoje a hoje + 180)): 1 matrícula atualizada (pré-marcada de `docs1`) · 2 CAR com o mapa (de `docs1`) · 3 zona confirmada: permite hospedagem (de `docs1`) · 4 consulta prévia protocolada (de `docs1`) · 5 certidões do imóvel e do proprietário · 6 ITR e CCIR (rural) ou IPTU (urbano) · 7 fotos do terreno · 8 o que já existe de infraestrutura (energia, água, acesso, internet), por escrito · 9 levantamento topográfico, se houver · 10 o Dossiê das páginas 0 a 7 em PDF · 11 a 6A e a 6B em PDF · 12 laudo de avaliação do terreno (`nao_se_aplica` por padrão; aviso: «só se a área for entrar no capital da sociedade, e depois da conversa», D06). Fonte da lista: P1 (documentos), KIT (data room, pasta 1), P7 cap. 07 (a pasta).

**Tela 8 · As suas perguntas**
- `perguntasZion`: escolha de ao menos 3 entre 10 pré-escritas, mais até 3 próprias (10 a 200 caracteres cada). As 10: «Pelo que vocês viram do meu terreno, quais modalidades fazem sentido?» · «Quem opera no meu caso, e como essa pessoa é paga?» · «O que a análise olha primeiro no meu Dossiê?» · «Quais itens do quadro ficam com cada lado no meu caso?» · «Sobre qual número da conta a divisão é feita?» · «Quem cobre o primeiro ano, enquanto a operação ainda não paga o custo?» · «Por quanto tempo a área fica comprometida?» · «O que acontece se o projeto não sair do papel?» · «Quais são as etapas do desenvolvimento, do alinhamento à abertura?» · «O que muda se eu já tenho parte da infraestrutura?».
- `perguntasAdvogado`: ao menos 3 entre 12, mais até 3 próprias. As 12: «Qual instrumento mantém a área na minha matrícula nesta modalidade?» · «SCP ou SPE: qual é a mais simples que resolve o meu risco real, e por quê?» · «Quem decide o quê, e o que eu posso vetar?» · «Como eu saio, e como os outros saem?» · «O que acontece se o projeto não sair do papel?» · «De quem são as cabanas construídas na minha área, e o que acontece com elas no fim?» · «Qual prazo faz sentido, e o que acontece quando ele termina?» · «Posso dar a área em garantia enquanto ela está no projeto?» · «O contrato precisa ser registrado na matrícula?» · «O que muda se eu morrer ou ficar incapaz?» · «Como entra o uso da marca de outra empresa no meu terreno?» · «Que documentos eu preciso ter antes de assinar qualquer coisa?».
- `perguntaContador`: a do checklist (5.6, item 8) ou uma própria.
- **Perguntas automáticas** (entram sem a pessoa marcar, com o selo «veio das suas respostas»): ver 6.2.4.

**Tela 9 · O próximo passo:** `cadastro` ∈ {`feito`, `vou_fazer`, `nao_agora`}; se `feito`, `dataCadastro` (não futura); se `vou_fazer`, `dataPlanejada` (hoje a hoje + 30). Texto fixo: «No cadastro, anexe o Dossiê no campo "Dossiê do curso" e a página 7A **[a confirmar por Bruno: há campo para a 7A?]**. Você decide no cadastro se autoriza apresentar o seu terreno caso a caso **[a confirmar por Bruno: texto da autorização, INV]**. A Zion avalia cada caso. Não é promessa de investimento, crédito, compra ou sociedade.» Botão «Abrir o cadastro do terreno» (o mesmo link do slide final do Pilar 7 e do Kit).

**Ação:** `acao30` (10 a 300), `prazo` (hoje a hoje + 30), `verificacao` (10 ou mais), `pdfBaixado`.

### 6.2 Cálculo

**6.2.1 Encaixe de cada modalidade** (regras de BR; cada condição leva o motivo em uma frase). Para cada modalidade M: `bloqueios` e `condicoes`. Status = «não encaixa agora» se houver bloqueio; senão «encaixa com condição» se houver condição; senão «encaixa». A lista de motivos aparece inteira.

| Modalidade | Bloqueia («não encaixa agora») | Condição («encaixa com condição») |
|---|---|---|
| 1 · A Zion como parceira | `situacao = ideia` («parte da área de um dono»); `qInfra = não` («a infraestrutura é a sua parte; olhe a modalidade 2»); `qDividir = não` («é uma sociedade») | `qInfra` ∈ {em parte, não sei}; `qDividir = depende`; matrícula `falta`; `veredito6B` ∈ {Redesenhar, Pausar, não fiz} («a conta vem antes»); `situacao = opero` vira nota positiva: «a infraestrutura que já existe entra no quadro como "já existe"» |
| 2 · Investidor, Zion e você | `situacao = ideia`; `qDividir = não` | matrícula `falta` («parte da sua matrícula»); `qCapital = tenho` («se você tem o capital, compare com a modalidade 3»); `qDividir = depende`; `veredito6B` ∈ {Redesenhar, Pausar, não fiz} («nenhum investidor lê só a área: lê a conta»; P7: «Um não basta») |
| 3 · Você e um investidor, com o método | nenhum | `qCapital` ∈ {em parte, não, não sei} («começa pelo limite de perda e pelas fontes do Pilar 7»); `limite7` em branco; `qConduzir` ∈ {com ajuda contratada, não} («você vai contratar quem conduza»); `veredito6B` ∈ {Redesenhar, Pausar, não fiz} |

As condições e os bloqueios são **elaboração própria** a partir das definições de Bruno, do Pilar 7 e do Kit **[a confirmar por Bruno]**.

**6.2.2 Sugestão do quadro por modalidade** (só ao tocar no botão; cada lado sugerido leva o selo «sugestão da modalidade»):
- **Modalidade 1** (BR; RP): itens 1 a 6 → `voce` (ou `existe`, se marcado em `qInfraExiste`: energia → item 3; água → item 4; internet → item 5); itens 7, 13, 14, 15 → `zion`; item 16 → segue `opera`; itens 8 a 12, 17, 18 → `a_definir`.
- **Modalidade 2** (BR): item 1 → `voce`; item 16 → segue `opera`; todos os outros → `a_definir`, com o texto «na modalidade 2, quem põe cada linha (você, o investidor ou a Zion) sai da análise».
- **Modalidade 3** (BR): item 1 → `voce`; itens 13 a 15 → `voce` («você contrata»); item 16 → segue `opera`; itens 2 a 12, 17, 18 → `a_definir` (entre você e o investidor).

**6.2.3 Somas do quadro** (sem percentual, 6.0.4):
- `soma[lado]` = Σ `valor` dos itens com aquele lado e valor informado (item 1 nunca somado); `n[lado]` = quantidade de itens; `semValor[lado]` = itens sem valor.
- `totalSemGiro` = Σ `valor` dos itens 2 a 17; `totalComGiro` = `totalSemGiro` + valor do item 18.
- **Conferência com a 6A:** se `capex` existir e todos os itens 2 a 17 tiverem valor, `difCapex` = `totalSemGiro − capex`; |`difCapex`| ≤ 0,01 → «Bate com o CAPEX da sua 6A»; senão «Não bate com a 6A: diferença de R$ X. Confira se alguma linha ficou de fora ou entrou duas vezes.» Mesma conferência de `totalComGiro` com `investimento` (6B).
- **Texto fixo ao lado das somas:** «Somar mostra o tamanho do que cada lado põe. Não é a divisão: ela pesa também o risco, a responsabilidade e a dedicação, e se define depois da análise.» (P7; BR).

**6.2.4 Perguntas automáticas** (sem duplicar as já marcadas):
- `areaEntra = não sei` → advogado: «Qual instrumento mantém a área na minha matrícula nesta modalidade?»
- `condicaoArea = condição` e `areaEntra = capital` → advogado: «Eu quero que a área continue minha, mas marquei que ela entra no capital. Existe outro jeito, nesta modalidade?» e alerta A2.
- `opera` ∈ {depende_do_caso, nao_sei} → Zion: «Quem opera no meu caso, e como essa pessoa é paga?»
- cada item `a_definir` → entra na lista «O que entra na conversa» (Zion), agrupado.
- `veredito6B` ∈ {Redesenhar, Pausar} → Zion: «Com a minha conta em Redesenhar, faz sentido conversar agora ou depois dos redesenhos?»
- `garantia` da página 7 ∈ {terreno, ambos} → advogado: «Posso dar a área em garantia enquanto ela está no projeto?»

**6.2.5 Documentos:** `nTenho`, `nFalta`, `nNA`; `faltaCritico` = matrícula ou CAR em `falta` (mesma regra da página 1: `faltaMatCar`); documentos com `prazo` vencido (prazo < hoje) → lista «prazo passou».

**6.2.6 Linha do tempo das seis etapas** (BR): marca a etapa em que a pessoa está: sem cadastro → etapa 1; cadastro feito → etapa 2 («a análise do potencial e da infraestrutura é da Zion»); as etapas 3 a 6 aparecem como «depois da análise, se houver aderência». Elaboração própria a partir da ordem de Bruno **[a confirmar por Bruno]**.

### 6.3 Faixas de leitura (com a fonte)
A 7A quase não tem número próprio. As leituras são:

| Leitura | Faixa | Fonte |
|---|---|---|
| Veredito da 6B | Avançar · Testar · Ajustar → «a conta sustenta a conversa, com o que falta escrito»; Redesenhar · Pausar → «a conta vem antes: leve os redesenhos» | 6B (régua da Zion e vereditos) |
| Documentos | matrícula ou CAR faltando → atenção; demais faltando → lista com dono e prazo | P1 (regra `faltaMatCar` da ficha da página 1) |
| Itens «a definir» | 0 → «quadro sem lado em aberto: falta o contrato, com advogado»; 1 a 8 → «normal antes da análise»; mais de 8 → «muita coisa em aberto: o alinhamento serve para isso» | **elaboração própria** (cortes sem fonte) |
| Somas por lado | só em reais, nunca em percentual | BR («sem números de divisão») |
| Conferência com a 6A | diferença ≤ R$ 0,01 bate | 6A (CAPEX) e 6B (investimento) |

### 6.4 Alertas (ordem = prioridade; a tela «Atenção» e o PDF mostram os três primeiros, mais o INFO)

| Id | Condição | Mensagem (ideia) | Fonte |
|---|---|---|---|
| T1 | `veredito6B` ∈ {Redesenhar, Pausar} | «Uma parceria não conserta uma conta que não fecha. O dinheiro muda de quem é o risco. Não muda a conta. Leve os redesenhos da 6B junto com esta página.» | P7 cap. 00; 6B |
| A2 | `condicaoArea = condição` e `areaEntra = capital` | «Você quer que a área continue sua, mas marcou que ela entra no capital da sociedade. Integralizar é transferir a área à sociedade. Leve isso ao advogado antes de qualquer conversa de valor.» | VOL04 cap. 10 (via D06) |
| D1 | `faltaCritico` | «A análise parte da matrícula. Peça a matrícula atualizada no cartório e o CAR antes do cadastro.» | BR (modalidade 2); P1 |
| T2 | sem 6B e sem 6A | «A análise começa pela conta. Faça a 6A e a 6B, ou leve a página 6, com a data.» (não bloqueia) | GUIA 5.1; KIT |
| S1 | `socio7 = nao` e `preferida` ∈ {1, 2} | «Na página 7 você escreveu que não precisa de sócio. Nas modalidades 1 e 2, a Zion (e, na 2, um investidor) entram numa sociedade com você. Faça as seis perguntas antes de dividir.» | P7 (seis perguntas) |
| M1 | `preferida` = 1 e `qInfra = não` | «Na modalidade 1, a infraestrutura é a sua parte. Sem ela, olhe a modalidade 2.» | BR; RP |
| M3 | `preferida` = 3 e `limite7` em branco | «Fazer com um investidor seu começa pelo seu limite de perda (Pilar 7).» | P7 |
| I1 | `situacao = ideia` e `preferida` ∈ {1, 2} | «As modalidades 1 e 2 partem da área de um dono. Sem terreno, leia terrenos com o Pilar 1, ou veja a 3 do lado de quem traz o capital.» | BR; P1 |
| G1 | `garantia` da página 7 ∈ {terreno, ambos} | «Duas fontes podem pedir o mesmo terreno. Pergunte ao advogado se a área pode ser garantia enquanto está no projeto.» | P7 (garantia) |
| A1 | `areaEntra = não sei` | «Como a área entra virou pergunta ao advogado.» (informativo) | BR |
| Q1 | `difCapex` fora da tolerância | «O quadro não bate com a sua 6A: diferença de R$ X.» | 6A |
| O1 | `opera` ∈ {depende_do_caso, nao_sei} | «Quem opera é a primeira pergunta de qualquer banco ou investidor. Ela foi para o alinhamento.» | P7 |
| P1 | `situacao = opero` e nenhum item `existe` | «Você já opera: marque no quadro o que já existe. A conta da parceria é a da ampliação.» | RP; 6B (modo ampliação) |
| INFO | sempre | «A Zion avalia cada caso. Não é oferta de investimento nem promessa de parceria, investimento, renda ou aprovação. O modelo de cada caso é definido com advogado e contador.» e «Esta ficha não envia nada: o PDF fica só com você.» | BR; P7 |

### 6.5 Feedback em cinco partes e ação de 30 dias
1. **Resultado:** de onde você parte (veredito, investimento, decisão da página 7); o encaixe das três modalidades com os motivos; a preferida e a alternativa; o quadro com as somas por lado e a conferência com a 6A; quem opera; como a área entra; documentos (tenho, falta, prazo passou); as perguntas.
2. **Significado:** em uma frase, o que a página diz: «Você leva à análise a modalidade N, com X itens em aberto e Y documentos faltando. A divisão, o instrumento e os contratos saem depois da análise.»
3. **Atenção:** os três primeiros alertas e o INFO.
4. **O que fazer:** a primeira situação verdadeira (ordem **elaboração própria**, a partir da estratégia de Bruno, que começa pelo cadastro):

| Ordem | Situação | Ação sugerida de 30 dias | Como verificar |
|---|---|---|---|
| 1 | `faltaCritico` (matrícula ou CAR) | Pedir a matrícula atualizada no cartório de registro de imóveis e o CAR | Os dois documentos, com data (P1) |
| 2 | `cadastro` ≠ `feito` | Cadastrar o terreno no banco de áreas da Zion, anexando o Dossiê e a página 7A | O cadastro enviado, com a data, e o PDF da 7A anexado (KIT: «Cadastro completo») |
| 3 | `veredito6B` ∈ {Redesenhar, Pausar} | Rodar a 6B com três redesenhos, uma alavanca por vez, e levar as versões à conversa | As três versões da 6B salvas, com data (6B, ação ordem 2) |
| 4 | `areaEntra = não sei` ou A2 | Marcar uma conversa com um advogado e levar a lista de perguntas da 7A | As respostas escritas, com a data e o nome de quem respondeu |
| 5 | documentos em `falta` | Pedir os documentos que faltam, começando pelos de prazo mais curto | A lista com as datas de pedido e de chegada |
| 6 | nenhuma das anteriores | Montar a pasta da análise (data room do Kit, pastas 1 e 7) | A pasta com as subpastas e a data de cada documento |

5. **Como verificar:** o critério da linha escolhida ou o escrito pela pessoa.

### 6.6 Critério de conclusão (selo «Pronto para levar ao cadastro e ao advogado»)
1. `projeto` e `situacao` informados.
2. `querResolver` (ao menos 1), `condicaoArea` e `dedicacao` respondidos.
3. As cinco perguntas de encaixe respondidas; `preferida` escolhida pela pessoa; `motivo` válido.
4. Quadro: os 18 itens com `lado` (vale `a_definir`); itens com `valor` têm `origem`; a área no lado da pessoa; regras 6.0.6 e 6.0.7 respeitadas.
5. `opera` respondido (vale `depende_do_caso` e `nao_sei`).
6. `areaEntra` respondido (vale «não sei») e `querEscrito` com ao menos 3.
7. Os 12 documentos com `status`; `tenho` com data; `falta` com quem e prazo.
8. Ao menos 3 `perguntasZion` e 3 `perguntasAdvogado` (contando as automáticas).
9. `cadastro` respondido, com a data correspondente.
10. `acao30`, `prazo` (até hoje + 30) e `verificacao` válidos.
11. `pdfBaixado`.

O selo **não exige** veredito Avançar, cadastro feito nem advogado consultado: exige que a página diga, por escrito, o que está aberto. Enquanto falta algo, a tela lista o que falta, um item por linha.

### 6.7 A volta (para onde a página 7A vai)
- **Pasta Meu Dossiê:** ao lado da página 7.
- **Cadastro do banco de áreas da Zion (CAD):** o Dossiê no campo «Dossiê do curso»; a 7A no campo indicado por Bruno (a confirmar); a modalidade preferida ajuda a responder «o que você busca da Zion» (KIT, «Último passo»). A ficha só mostra o link.
- **Advogado e contador:** o anexo «Perguntas para o advogado».
- **Página 7:** nada muda nela. Se a 7A mudar a resposta «O meu caminho» (por exemplo, de «sozinho» para «conversar com a Zion»), a pessoa refaz a página 7 na ficha do Pilar 7 (a 7A diz isso; não grava lá).

### 6.8 `resumo.dados` salvos em `zion-t1-pilar7a`
`situacao`, `veredito_6b`, `investimento`, `capex`, `decisao_7`, `quer_resolver`, `condicao_area`, `dedicacao`, `horizonte_anos`, `encaixe` (três objetos com `status` e `motivos`), `preferida`, `alternativa`, `motivo`, `quadro` (18 itens com `lado`, `valor`, `origem`), `soma_voce`, `soma_zion`, `soma_investidor`, `soma_a_definir`, `soma_existe`, `n_a_definir`, `total_sem_giro`, `total_com_giro`, `dif_capex`, `opera`, `area_entra`, `instrumento_entender`, `quer_escrito`, `documentos` (12 com `status`, `data`, `quem`, `prazo`), `n_falta`, `falta_critico`, `perguntas_zion`, `perguntas_advogado`, `pergunta_contador`, `cadastro`, `data_cadastro`, `acao30`, `prazo`, `verificacao`, `alertas` (ids), `exemplo`. **Nenhum campo de participação ou divisão** (6.0.4).

### 6.9 Testes mínimos para o construtor
Pelo menos 45 testes em Node antes da interface:
- **o caso da Marina inteiro, campo a campo** (seção 7): encaixe das três modalidades com os motivos exatos; o quadro da modalidade 1 com as somas e as duas conferências; as perguntas automáticas; os alertas na ordem (T1, S1, A1, e o INFO); a contagem dos documentos (5 / 5 / 2); a ação de 30 dias (ordem 2) e o prazo; E3;
- **proibições (6.0):** a ficha não lê `participacao_ilustrativa` (semear a página 7 com o campo e conferir que nada dele aparece); nenhum `%` ao lado de lado no texto do resultado e do PDF; nenhuma chave `participacao*`/`divisao*`; `preferida` vazia ao abrir, mesmo com tudo respondido; na modalidade 3 o lado `zion` é recusado; na modalidade 1 o lado `investidor` é recusado; o item 1 não aceita outro lado; o botão de sugestão não sobrescreve um lado já escolhido pela pessoa sem confirmação;
- **bordas:** `situacao = ideia` bloqueia 1 e 2; `qInfra = não` bloqueia 1 e não a 2; `qDividir = não` bloqueia 1 e 2 e não a 3; `qCapital = tenho` gera condição na 2; sem 6B e sem 6A (T2); 6B com `veredito_pessoa` vazio usa `veredito_sugerido`; `difCapex` = 0,01 (bate) e 0,02 (não bate); item sem valor não entra na soma; `existe` só aparece com `opero` ou `qInfraExiste`; documento `tenho` com data futura recusado; prazo em hoje + 30 (aceito) e + 31 (recusado); prazo de documento vencido;
- **leitura tolerante** de `zion-t1-pilar6a`, `zion-t1-pilar6b`, `zion-t1-pilar7`, `zion-t1-pilar5`, `zion-t1-aula1` e `zion-t1-marco-zero` (com `resumo.dados`, com `dados` na raiz, com JSON quebrado, ausentes);
- **identidade:** soma de todos os lados (itens 2 a 18) = `total_com_giro`.
- Depois: ponta a ponta no iPhone 13 (Playwright), como na 6A e na 6B, e o teste da aula (`data-bloco` sem sigla interna; slide «Próximo» com o link do cadastro e o aviso).

---

## 7. Exemplo didático · a Marina avalia a parceria (exemplo ilustrativo)

Rótulo em toda tela e página com número: **«Exemplo ilustrativo · dados fictícios. Não são preços de referência.»** Os números da 6A e da 6B são os já publicados nessas lições (com o rótulo delas). **Não há número de divisão em lugar nenhum do caso.** Estes são os únicos números do caso: ficha, e-book, aula, tutorial e checklist usam exatamente estes valores (arquivo único, 5.5). "Hoje" do exemplo: **28/11/2026**.

### 7.1 De onde ela parte
- **Fatos de continuidade** (GUIA 2.1, regra 4): 3 cabanas para casal, 38 m² + 16 m² de deck (P3), abre com 3 e desenha para 5 (P5), opera com uma pessoa local, terreno dela de R$ 600 mil e matrícula de 50.000 m² (P1), primeira obra.
- **Página 1:** tem a matrícula atualizada e o CAR (ficha da página 1, texto `marina` de `documentos`).
- **Página 7** (ficha do Pilar 7, textos `marina`): decisão «Avançar com a fase um»; pedido de cerca de R$ 690 mil pela referência; limite de perda em branco; recurso próprio e banco possíveis, investidor e sócio «fora por enquanto (não falta gestão nem operação)»; «Não precisa de sócio: procura dinheiro, não sócio»; garantia «ainda não decidiu»; caminho 1 agora, depois 2 ou 3.
- **6A:** CAPEX da fase **R$ 791.131** (subtotal R$ 687.940 + reserva de 15% R$ 103.191), com as linhas da tabela 7.3 do plano da 6A.
- **6B:** o que sobra no conservador **R$ 57.819,79** (margem 21,3%); menor saldo do primeiro ano **−R$ 22.356,81** (março); giro **R$ 53.524,02**; investimento refeito **R$ 844.655,02**; tempo de volta em escada **15,0 anos**; veredito **Redesenhar**; critério «Se nenhum redesenho passar de 12 para 8 anos com premissas provadas, eu não assino a obra.»; cenário ajustado (diária de cerca de R$ 716, 42%, cesta de café) em 8,3 anos, mostrado como **«Testar»**; ação de 30 dias da 6B: os três redesenhos, prazo 28/12/2026.
- **Nexo (para o roteirista):** no Pilar 7 ela decide «avançar» e diz que procura dinheiro, não sócio, porque o Pilar 7 foi escrito antes da conta aberta. A 6B mostrou que o critério dela dispara. Na 7A ela **não decide pela parceria**: olha as três modalidades para saber o que levar à análise, e descobre que a conta continua sendo a primeira página que qualquer parceiro lê.

### 7.2 As respostas dela (fictícias, salvo as de continuidade)

| Tela | Campo | Resposta |
|---|---|---|
| 0 | situação · diagnóstico | «Tenho um terreno e ainda não hospedo ninguém» · cadastro: não · matrícula: sim · advogado: não · 6B: sim |
| 2 | o que quer resolver | ver a terra produzindo; deixar para os filhos |
| 2 | condição sobre a área | «a área continua minha» é condição |
| 2 | dedicação · horizonte | quero acompanhar sem operar todo dia · «não sei» |
| 3 | qInfra · qInfraExiste | em parte (a energia e a água estão cotadas na 6A; a mobília ela ainda não decidiu) · nada disso ainda |
| 3 | qCapital · qDividir · qConduzir | não sei (o limite de perda está em branco) · depende · com ajuda contratada |
| 3 | preferida · alternativa · motivo | **1** · **3** · «A maior linha da minha 6A, as cabanas, muda de lado e a área continua comigo; a pessoa local pode seguir. A 3 fica de alternativa se eu escrever o limite de perda.» |
| 5 | quem opera | depende do caso: leva as duas possibilidades (a pessoa local dela; um gerente local formado pela Zion) |
| 6 | como a área entra · entender · querEscrito | não sei · as duas · o valor de cada contribuição, quem decide o quê, como se sai, o projeto que não sai do papel, o que acontece com as cabanas no fim, a área continua minha |
| 9 | cadastro | vou fazer, até 28/12/2026 |

### 7.3 O encaixe das três modalidades

| Modalidade | Status | Motivos |
|---|---|---|
| 1 · A Zion como parceira | encaixa com condição | infraestrutura «em parte»; dividir «depende»; a 6B deu Redesenhar: a conta vem antes |
| 2 · Investidor, Zion e você | encaixa com condição | dividir «depende»; a 6B deu Redesenhar: nenhum investidor lê só a área, lê a conta |
| 3 · Você e um investidor, com o método | encaixa com condição | capital «não sei» e limite de perda em branco: começa pelo Pilar 7; «com ajuda contratada»: ela vai contratar quem conduza; a 6B deu Redesenhar |

Leitura para o e-book: **nenhuma das três encaixa sem condição, e a condição comum é a conta.** A ficha não escolheu; ela escolheu a 1 e escreveu o motivo.

### 7.4 O quadro «quem entra com o quê» (modalidade 1, sugestão confirmada por ela; valores da 6A e da 6B)

| # | Item | Lado | Valor (R$) | De onde vem (linhas da 6A) |
|---|---|---|---|---|
| 1 | A área | Marina | fora da conta (terreno de R$ 600 mil, não somado) | P1; 6A |
| 2 | Deck das unidades | Marina | 33.600 | deck de cada cabana |
| 3 | Luz | Marina | 36.900 | energia, padrão e rede para 5 (31.500) + ligação de cada cabana (5.400) |
| 4 | Água e esgoto (fossa ou tratamento) | Marina | 39.100 | poço e rede (19.800) + esgoto (14.500) + água e esgoto de cada cabana (4.800) |
| 5 | Internet | Marina | 0 (em branco na 6A) | internet para o hóspede, em branco |
| 6 | Mobília e equipamentos da unidade | Marina | 69.600 | unidade-modelo × 3 (23.200 × 3) |
| 7 | As unidades (cabanas) | Zion | 319.200 | cabanas de madeira, cotação fictícia da 6A (rótulo 5.1) |
| 8 | Infraestrutura comum | a definir | 52.200 | acesso 24.000 + estacionamento 7.200 + caminho 16.800 + drenagem 4.200 |
| 9 | Áreas de apoio e comuns | a definir | 78.000 | apoio de 30 m² 66.000 + deck da crista 9.600 + equipamentos do apoio 2.400 |
| 10 | Projetos, licenças e documentação | a definir | 36.000 | Parte 1 |
| 11 | Enxoval, utensílios e suprimentos | a definir | 10.740 | Parte 5 |
| 12 | Pré-abertura, sem o treinamento | a definir | 10.100 | Parte 6 (12.600) − treinamento (2.500) |
| 13 | Formação da equipe | Zion | 2.500 | treinamento da pessoa local e manual |
| 14 | Marca e reputação | Zion | (sem valor no CAPEX) | RP |
| 15 | Sistema e gestão das reservas | Zion | (sem valor no CAPEX) | RP; na 6B, «internet e sistema de reservas» é custo fixo de R$ 350 por mês, que entra na conversa |
| 16 | Operação do dia a dia | a definir | (sem valor no CAPEX) | quem opera: depende do caso |
| 17 | Reserva do imprevisto | a definir | 103.191 | Parte 7 (15%) |
| 18 | Capital de giro | a definir | 53.524,02 | giro da 6B |

**Somas por lado** (sem percentual):
- Marina (itens 2 a 6): 33.600 + 36.900 + 39.100 + 0 + 69.600 = **R$ 179.200**.
- Zion (itens 7 e 13): 319.200 + 2.500 = **R$ 321.700**.
- A definir, sem reserva e sem giro (itens 8 a 12): 52.200 + 78.000 + 36.000 + 10.740 + 10.100 = **R$ 187.040**.
- A definir, com reserva e giro: 187.040 + 103.191 + 53.524,02 = **R$ 343.755,02**.
- Itens em aberto: **8** (itens 8 a 12, 16, 17, 18) → «normal antes da análise».

**Conferência (primeira vez, por lado):** 179.200 + 321.700 + 187.040 = 687.940 (subtotal da 6A); + 103.191 = 791.131 (CAPEX da 6A, `difCapex` = 0); + 53.524,02 = 844.655,02 (investimento da 6B). Bate.

**Conferência (segunda vez, linha a linha):** 33.600 + 31.500 + 5.400 + 19.800 + 14.500 + 4.800 + 0 + 69.600 = 179.200; 319.200 + 2.500 = 321.700; 24.000 + 7.200 + 16.800 + 4.200 + 66.000 + 9.600 + 2.400 + 36.000 + 10.740 + 12.600 − 2.500 = 187.040; as linhas da 6A por parte: Parte 1 36.000 + Parte 2 128.200 + Parte 3 428.400 + Parte 4 72.000 + Parte 5 10.740 + Parte 6 12.600 = 687.940; e 179.200 + 321.700 + 187.040 = 687.940. Bate.

**Pare e pense do e-book (opcional, elaboração própria):** «Se cada lado reservasse 15% sobre a própria parte, como a 6A faz no total: Marina 179.200 × 1,15 = 206.080; Zion 321.700 × 1,15 = 369.955; a definir 187.040 × 1,15 = 215.096. Conferência: 206.080 + 369.955 + 215.096 = 791.131. Bate.» A leitura é só que a reserva também precisa de dono escrito; **não** é proposta.

### 7.5 O que cada modalidade muda na conta dela (em quem entra com o quê, sem divisão)

| | Modalidade 1 · Zion parceira | Modalidade 2 · Investidor, Zion e Marina | Modalidade 3 · Marina e um investidor |
|---|---|---|---|
| A área | dela; como entra: pergunta ao advogado | dela; como entra: pergunta ao advogado (D06: «sociedade com a dona ou contrato longo, decidido com advogado») | dela; se o investidor entrar numa sociedade, a mesma pergunta |
| O que ela põe, listado | R$ 179.200 (itens 2 a 6), mais o que ficar com ela dos R$ 343.755,02 em aberto | a definir na análise | o que ela põe, contratado (em branco na página 7), dentro do limite de perda |
| O que o outro lado põe, listado | Zion: R$ 321.700 (cabanas e formação), mais marca, reputação, sistema e gestão das reservas | investidor e Zion: a definir na análise; o número que se estrutura é o investimento da 6B, R$ 844.655,02 | investidor: o que faltar dos R$ 844.655,02 (pedido do Pilar 7, linha por linha) |
| Quem opera | depende do caso: a pessoa local dela ou um gerente local formado pela Zion | depende do caso | ela ou quem ela contratar |
| A Zion é sócia? | sim, numa sociedade a definir com advogado | sim, numa sociedade a definir com advogado | não; as cabanas podem vir da loja da Zion, como de qualquer fornecedor, com três cotações (6A) |
| A divisão | sem número: sai da análise e da conta | sem número | sem número: entre ela e o investidor, com advogado (Pilar 7: «não existe percentual universal») |
| A conta do projeto | a mesma da 6B (Redesenhar) | a mesma da 6B | a mesma da 6B |

### 7.6 A resposta à previsão: «a conta do projeto passa a fechar?»
Não sozinha. Nas três modalidades, o projeto inteiro continua custando R$ 791.131 para abrir a porta (6A) e deixando R$ 57.819,79 por ano no cenário medido (6B). Na modalidade 1, o que muda é **quem põe** a maior linha e **quem leva** parte do que sobra. Se o projeto inteiro leva 15,0 anos para devolver o que custou, os dois lados juntos levam esse tempo: a divisão só reparte esses 15 anos entre eles. «O dinheiro muda de quem é o risco. Não muda a conta.» (Pilar 7, cap. 00.) Conferência: o investimento somado dos lados (179.200 + 321.700 + 343.755,02 = 844.655,02) é o mesmo da 6B, e nenhuma linha de receita ou custo da 6B mudou. Bate.
- O que **pode** mudar a conta é premissa: se alguém disser que a marca, a reputação ou o sistema de reservas mudam a diária, a ocupação ou a comissão, isso entra no cenário ajustado da 6B com o rótulo «a provar», como a diária de R$ 716 e os 42% já entraram. **A 7A não afirma que a marca muda número nenhum** (sem promessa de ocupação ou de diária).
- Leitura para o e-book: «Quando a conta não fecha, a conta está certa.» A Marina leva à análise a conta como ela é, os três redesenhos e o ajustado em «Testar».

### 7.7 Documentos, perguntas, alertas e ação dela
- **Documentos:** tenho · matrícula atualizada (data fictícia 10/09/2026), CAR (10/09/2026), fotos do terreno (20/11/2026), Dossiê 0 a 7 (28/11/2026), 6A e 6B (28/11/2026); falta · zona confirmada (prefeitura, Marina, 15/01/2027), consulta prévia (prefeitura, Marina, 31/01/2027), certidões (cartório, Marina, 20/12/2026), ITR e CCIR (Marina, 20/12/2026), levantamento topográfico (cotado na 6A, não feito; topógrafo, 31/01/2027); não se aplica · infraestrutura existente por escrito (não há: «nada disso ainda») e laudo de avaliação (agora não). → `nTenho` 5, `nFalta` 5, `nNA` 2; total 12. `faltaCritico` falso.
- **Perguntas à Zion** (marcadas): «Pelo que vocês viram do meu terreno, quais modalidades fazem sentido?»; «Sobre qual número da conta a divisão é feita?»; «Quem cobre o primeiro ano, enquanto a operação ainda não paga o custo?» (o menor saldo da 6B dela é −R$ 22.356,81); automáticas: «Quem opera no meu caso, e como essa pessoa é paga?»; «Com a minha conta em Redesenhar, faz sentido conversar agora ou depois dos redesenhos?»; «O que entra na conversa»: os 8 itens em aberto.
- **Perguntas ao advogado** (marcadas): «SCP ou SPE: qual é a mais simples que resolve o meu risco real, e por quê?»; «De quem são as cabanas construídas na minha área, e o que acontece com elas no fim?»; «O que acontece se o projeto não sair do papel?»; automática: «Qual instrumento mantém a área na minha matrícula nesta modalidade?».
- **Pergunta ao contador:** a do checklist.
- **Alertas, na ordem:** **T1** (6B Redesenhar), **S1** (página 7: «não preciso de sócio» e preferida 1), **A1** (como a área entra virou pergunta), O1 (quem opera foi para o alinhamento) e o INFO. Não disparam: A2 (ela não marcou capital), D1, T2, M1, M3, I1, G1 (garantia «não sei» na página 7), Q1 (`difCapex` = 0), P1.
- **Ação de 30 dias** (ordem 2: matrícula e CAR na mão, cadastro não feito): «Cadastrar o terreno no banco de áreas da Zion, anexando o Dossiê e a página 7A, e levar junto os três redesenhos da 6B quando ficarem prontos.» Prazo: **28/12/2026** (hoje + 30). Verificação: «o cadastro enviado, com a data, e o PDF da 7A anexado».
- **Frase da página 7A dela** (ideia): «Eu levo à análise a modalidade 1, com a 3 de alternativa, a área como condição e oito itens em aberto. A minha conta está em Redesenhar: o dinheiro muda de quem é o risco, não muda a conta.»

---

## 8. Versão autônoma e versão do acompanhamento Zion 360°

| Camada | Autônomo (Trilha 1) | Acompanhamento Zion 360° |
|---|---|---|
| Conteúdo e ferramentas | As cinco peças | Idênticas |
| Ritmo | Liberado no fim do Pilar 7, depois do cadastro; primeira versão em uma tarde; 30 dias para o cadastro e a primeira conversa com advogado | Na semana do Pilar 7 do calendário da turma; a 7A é levada ao encontro do Pilar 7 junto com a página 7 |
| Modelagem | Tutorial e exemplo da Marina | E mais: a equipe Zion comenta ao vivo um caso anonimizado, **sem análise de caso real nem proposta** |
| Marcos | Selo e PDF | Dois marcos comentados pela equipe Zion: a primeira versão (todos os itens com lado ou «a definir») e a versão com a resposta do advogado (antes de qualquer conversa de valor) |
| Comentário da equipe | Feedback automático; comentários da aula lidos como insumo de melhoria | Comentário escrito nos dois marcos, sobre coerência entre a 7A, a 6B e a página 7, documentos e perguntas. **Não é a análise do terreno, não diz se há aderência, não dá número de divisão, não recomenda instrumento** |
| Rubrica (FABRICA seção 7, adaptada) | Autoavaliação de 4 perguntas: a conta está na pasta? o quadro está completo, com «a definir» declarado? sei como a minha área entra, ou escrevi a pergunta? cadastrei o terreno, ou marquei a data? | **Coerência 40** (modalidade, quadro, quem opera e área sem contradição; quadro bate com a 6A; veredito da 6B lido); **Justificativa 30** (motivo da modalidade ligado ao que a pessoa quer resolver; origem dos valores); **Riscos 20** (documentos com dono e prazo; perguntas ao advogado cobrem área, saída e projeto que não sai do papel); **Clareza 10** (a página lida por um terceiro sem explicação) |
| Conclusão | Selo e PDF | Selo, PDF e comentário da equipe no segundo marco |
| Na ficha (`turma`) | «Salve o PDF na pasta Meu Dossiê, cadastre o terreno no banco de áreas da Zion e leve as perguntas ao advogado» | «Leve as páginas 7 e 7A ao encontro do Pilar 7; cadastre o terreno depois do comentário da equipe» |
| O que não se promete | Parceria, investimento, renda, retorno, ocupação, aprovação | Idem; nem parecer jurídico, análise do terreno, investidor ou entrada no banco de áreas |

---

## 9. Próxima etapa (ficha, e-book e aula)
1. **Salvar** o PDF da página 7A na pasta Meu Dossiê, ao lado da página 7.
2. **Cadastrar** o terreno no banco de áreas da Zion (o mesmo link do Pilar 7 e do Kit), anexando o Dossiê e a 7A.
3. **Advogado:** levar o anexo «Perguntas para o advogado»; **contador:** a pergunta do checklist. Nada assinado antes.
4. **Se a 6B deu Redesenhar ou Testar:** os redesenhos da 6B e os 90 dias do Pilar 7 vêm junto («Dias 61 a 90 · Decidir: refaz a página 6 com os números cotados»).
5. **Se o caminho mudou:** refazer a página 7 (resposta «O meu caminho»).
- **Fora do próximo passo** (GUIA 5.10): B02, B04, Produto 01, Kit de Captação, D06 e F06 (produtos avulsos, bônus ou módulos fora da turma) não aparecem nas peças como passo; ficam só como fonte deste plano. A «Sessão de diagnóstico estratégico» citada num alerta da ficha do Pilar 7 não é mencionada na 7A **[a confirmar por Bruno]**.

---

## 10. Arquivos que a produção vai criar
`producao/trilha1-aprofundamento/03-parcerias/`: `PLANO.md`; `src/caso.py`, `src/logic.js`, `tests/test_logic.js`, `tests/test_e2e.js`, `tests/test_aula.js`; `src/build_ebook.py`, `src/build_checklist.py`, `src/render.js`, `src/build_capas.js` (a partir da 6B); `tutorial/parcerias.json` e `ROTEIRO.md`; `ROTEIRO_APRESENTACAO.md`; `RELATORIO.md`; `REVISAO_JURIDICA.md` (as perguntas da seção 13.A respondidas pelo advogado, com data e nome, antes de ligar as aulas).
Publicação: `docs/trilha1/pilar7a/index.html` e `logic.js`; `docs/trilha1/apresentacao/pilar7a-aula/index.html`; `docs/trilha1/materiais/Pilar-7A-Parcerias-ebook.pdf` e `Pilar-7A-Parcerias-checklist.pdf`; `docs/trilha1/capas/p7a-c-*.jpg`; `docs/trilha1/videos/tutoriais/tutorial-ficha-pilar7a.mp4` (depois de gravado).

---

## 11. Lacunas de fonte e padrões assumidos

**Lacunas (declaradas, não preenchidas):**
1. **As três modalidades** só existem na fala de Bruno de 28/11 e, para a modalidade 1, no `ROTEIRO_PARCEIRO.md` e no `FORMULARIO_META_PARCEIRO.md`. Nenhuma fonte escrita detalha o papel da Zion na modalidade 2 (além de «buscar investimento para estruturar o projeto») nem na 3 (além de «instruções = curso e plataforma» e «loja»). A lição não detalha mais do que isso.
2. **SCP:** as fontes Zion só têm uma frase (Panorama: «organiza a entrada de sócio participante») e uma linha de glossário (F06: o ostensivo opera; os participantes entram com capital). O D06 declara que a SCP «não está no Volume 04». Registro, tributação, responsabilidade e o que acontece com os bens: advogado e contador.
3. **Como a área continua do dono em cada modalidade:** as fontes mostram dois jeitos de entrar (capital da sociedade, que transfere; contrato longo de uso). Qual instrumento de uso (arrendamento, comodato, cessão, direito de superfície ou outro) não tem fonte Zion; o D06 declara a lacuna do direito de superfície. A lição só faz a pergunta.
4. **Prazo do contrato e destino das cabanas no fim:** sem fonte de aula (o CJ só lista «benfeitorias» como tema para a advogada). O `COPY_PARCEIRO.md` fala em «20 anos», não confirmado: **não usado**. A régua de arrendamento do Volume 04 (tempo de volta da benfeitoria até 60% do prazo) existe, mas não é aplicada à Marina sem «aprovado» (13.A, item 7).
5. **Divisão do resultado:** nenhuma fonte dá número para a parceria Zion (BR: caso a caso). A lição mostra só o que entra na conversa.
6. **Critérios da Zion para selecionar terrenos:** só o que o Kit diz que a Zion lê primeiro; não há régua pública de aderência. A ficha não calcula aderência.
7. **O que é "mobília" e "infraestrutura" na modalidade 1:** a lista de Bruno (deck, luz, água, internet, fossa, mobília) não diz se cozinha, metais do banheiro, enxoval, infraestrutura comum e apoio entram. No quadro eles ficam «a definir», exceto a unidade-modelo da 6A, lida como «mobília e equipamentos da unidade».
8. **Quem opera:** o RP diz «gerente local contratado e formado pela Zion»; Bruno diz «depende do caso». Vale a decisão de Bruno; como essa pessoa é contratada e paga não tem fonte.
9. **As etapas do desenvolvimento** (sexta etapa de Bruno): sem lista Zion própria para a parceria; a lição usa as partes da 6A e os marcos verificáveis do Pilar 7 («licença emitida, unidades entregues, abertura»).
10. **Campo da 7A no cadastro** e o texto da autorização «apresentar só com autorização caso a caso» (INV): a confirmar.
11. **Nome do banco:** «banco de áreas da Zion» (aula do Pilar 7, Kit, formulário) × «Land Bank Zion» (e-book do Pilar 7).

**Padrões assumidos (elaboração própria, rotulada):**
1. As regras de encaixe (6.2.1) e a sugestão do quadro por modalidade (6.2.2), a partir das definições de Bruno.
2. Os 18 itens do quadro, mapeados nas partes da 6A; marca, sistema e operação como itens sem valor no CAPEX.
3. Somas por lado só em reais; a conferência com a 6A e a 6B.
4. A ordem das ações de 30 dias, começando pela matrícula e pelo cadastro (estratégia de Bruno).
5. Os cortes de leitura dos itens «a definir» (0 / 1 a 8 / mais de 8).
6. As listas de perguntas ao advogado e à Zion (a partir de D06, P7, CJ e da 6B).
7. A leitura «sobre qual degrau da 6B se divide» e «quem cobre o mês que aperta» como temas da conversa.
8. A seção 7.6 (a parceria não muda a conta), como aritmética sobre a 6A e a 6B e a frase do Pilar 7.
9. Todos os números novos e as respostas fictícias do caso da Marina (seção 7).

---

## 12. Decisões a confirmar por Bruno (não jurídicas)
1. Nome e numeração: «Aprofundamento 7A · Parcerias com a Zion», página «7A · Parcerias», ferramenta «Faça agora · A sua parceria» (o GUIA propunha «7A Estrutura jurídica de parceria»).
2. As regras de encaixe (6.2.1) e a ficha que **não escolhe** a modalidade.
3. O quadro com os valores da 6A da Marina por lado (R$ 179.200 / R$ 321.700 / R$ 187.040 em aberto), com o rótulo da linha das cabanas; ou mostrar o quadro só com os lados, sem valores.
4. A Marina escolher a modalidade 1, com a 3 de alternativa; e a mensagem central «o dinheiro muda de quem é o risco, não muda a conta», que deixa claro que uma parceria não tira a Marina do Redesenhar.
5. A ação de 30 dias da Marina ser o cadastro (e não os redesenhos, que já são a ação da 6B).
6. A ficha só linkar o cadastro, sem enviar dados (diferente das fichas dos Pilares 1 a 7).
7. Tamanho: e-book de 40 a 50 páginas, aula de 34 a 38 slides, ficha de 25 a 35 min.
8. Posição no ClickMax: depois de «Cadastre o seu terreno no banco de áreas da Zion», nos módulos `430dbc2f` e `423f6a9f`, desligadas.
9. Nome do curso nas peças (GUIA 1.1) e «banco de áreas da Zion» × «Land Bank Zion».
10. Não citar a «Sessão de diagnóstico estratégico» na 7A.
11. Mostrar ou não, no e-book, a régua de prazo do Volume 04 aplicada à Marina (13.A, item 7).
12. A versão do acompanhamento: comentário da equipe nos dois marcos, sem análise de caso.

---

## 13. A confirmar por Bruno e pelo advogado

Cada item abaixo é uma afirmação, definição ou pergunta que aparece (ou pode aparecer) nas peças. **Nenhuma aula é ligada antes de o advogado responder cada item por escrito, com data e nome (`REVISAO_JURIDICA.md`), e de Bruno dar o "aprovado".**

### 13.A Itens jurídicos, um por um
1. **«A área continua do dono» na modalidade 1:** qual instrumento faz isso quando a Zion põe cabanas na área do dono (sociedade com a área cedida por contrato de uso? arrendamento? comodato? direito de superfície? outro?) e se o contrato precisa ser registrado na matrícula.
2. **«A área continua do dono» na modalidade 2:** se houver SPE com investidor, a área entra por contrato de uso com a SPE ou no capital? O que a lição pode dizer sem afirmar o instrumento.
3. **«A área continua do dono» na modalidade 3:** se o dono fizer sociedade com o investidor, a mesma pergunta.
4. **Integralização:** está correto dizer, em linguagem simples, que «se a área entrar no capital da sociedade, ela passa a ser da sociedade»? Há exceções que a frase precisa citar?
5. **Definição simples de SCP** usada nas peças («um sócio aparece e opera, o ostensivo; os outros entram e participam do resultado») e quem seria o ostensivo em cada modalidade. Se a SCP precisa de registro e se tem efeitos perante terceiros que a lição deva mencionar.
6. **Definição simples de SPE** usada nas peças («empresa criada para um só empreendimento, que separa o projeto do seu patrimônio e é o veículo que o capital de fora entende»): correta? Quando ela se aplica às modalidades 1 e 2.
7. **Prazo:** se a lição pode citar a régua do Volume 04 (tempo de volta da benfeitoria até 60% do prazo do contrato) como pergunta, e se pode aplicá-la à conta da Marina; qual prazo mínimo e máximo o instrumento admite.
8. **Benfeitorias:** de quem são as cabanas da Zion construídas na área do dono; o que acontece com elas no fim do contrato, na saída de uma das partes e no projeto que não sai do papel.
9. **Quem decide o quê:** se a lição pode dizer que a participação não define sozinha o poder de decisão, e que as decisões se escrevem por alçada (sozinho, duas assinaturas, todos), inclusive o que a Zion exige de padrão de marca.
10. **Saída e projeto que não sai do papel:** se a lista mínima (prazo, avaliação, pagamento, preferência, morte ou incapacidade; capital não gasto e projetos pagos com dono escrito) pode aparecer como lista de perguntas.
11. **Uso da marca Zion no terreno do dono:** que instrumento (licença de marca, contrato de padrão, outro) e o que a lição pode dizer sem mencionar valores (o CJ cita royalty: fora das peças).
12. **Garantia:** se a área pode ser dada em garantia a um banco enquanto está numa parceria; a frase do Pilar 7 «duas fontes podem pedir o mesmo terreno» aplicada à parceria.
13. **Modalidade 2 e regras de oferta de investimento:** se a Zion buscar investidores para estruturar o projeto na área de um dono pode configurar oferta de investimento sujeita a regra da CVM; como a lição deve falar disso; se a frase «não é oferta de investimento» basta; o que nunca pode aparecer (retorno ao investidor, convite a investir, número de rentabilidade).
14. **Modalidade 3:** que a compra de estruturas na loja da Zion é relação de compra e venda, sem sociedade; e que «seguir as instruções da Zion (o curso e a plataforma)» não cria responsabilidade da Zion pelo resultado do projeto. Texto do aviso.
15. **Quem opera:** se um gerente local contratado e formado pela Zion trabalha na área do dono, quem é o empregador e quem responde pela operação; o que a lição pode dizer além de «depende do caso».
16. **Divisão do resultado:** que a lição pode listar o que entra na conversa (o que cada um põe, risco, responsabilidade, dedicação, sobre qual número se divide, quem cobre o primeiro ano) sem que isso seja lido como proposta.
17. **A palavra «parceria»** e as frases «a Zion como parceira» e «a Zion entra como sócia»: se descrevem corretamente o vínculo de cada modalidade, ou se é preciso outro termo nas peças.
18. **Laudo de avaliação da terra nua:** quando faz sentido pedir (só se a área for entrar no capital?) e se a lição pode citar «de preferência dois».
19. **Tributação:** a pergunta ao contador (como o dono recebe numa SCP ou SPE e qual imposto incide) é suficiente e não induz regime.
20. **Dados pessoais:** o texto sobre o cadastro (anexar Dossiê e 7A; autorização para apresentar o terreno caso a caso; documentos só para quem assinou confidencialidade, como no Kit) e o aviso de que a ficha não envia nada.
21. **Fontes em revisão:** o uso de definições e frases do D06, do F06, do Volume 04 e do Panorama, que estão eles mesmos sem revisão jurídica.
22. **Aviso educativo** (5.1): se cobre parceria, sociedade, uso da área, garantia, oferta de investimento e operação, ou precisa de mais uma frase.

### 13.B Itens de Bruno ligados ao jurídico
- Confirmar que as três modalidades, como descritas na seção 5.2 (caps. 04 a 06), são as que a Zion pratica hoje, e que «a Zion avalia cada caso» e «não é oferta de investimento» aparecem em todas as telas que falam delas.
- Confirmar que nenhuma peça cita prazo, percentual, valor de cabana da Zion, faturamento ou número de unidades da Zion (inclusive os do `COPY_PARCEIRO.md`).
- Confirmar o nome «banco de áreas da Zion» e o que dizer sobre a autorização de apresentação no cadastro.
- Confirmar que as aulas ficam **desligadas** até a `REVISAO_JURIDICA.md` estar completa.
