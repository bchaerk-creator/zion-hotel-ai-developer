# RELATORIO_QA · Zion Collection Investors · 3 anúncios (30/11/2026)

Status: **rascunho para aprovação de Bruno. Nada publicado, nenhuma campanha tocada, nada ativado.** A apresentação pública ainda precisa de validação jurídica e comercial (exigência do próprio comando master).

## 1. Entregáveis (esta pasta)
- `01_VERTICAIS/` 1080×1920 · `02_FEED/` 1080×1350 · `03_HORIZONTAL/` 1920×1080 (MP4 H.264/AAC, 30 fps, legendas gravadas na imagem). **9 arquivos.**
- `04_NARRACOES/` voz isolada (MP3 e WAV) · `05_SRT/` legendas · `06_CAPAS/` 3 capas 1080×1350 e 3 capas 1080×1920 · `08_ROTEIROS/` roteiros finais com tempos e ajustes.
- `07_EDITAVEIS/` scripts reproduzíveis (`python3 build.py audio`, `bash render_all.sh`), fontes Cormorant e Aventa, `spans.json` com os tempos de cada frase.
- Os vídeos, narrações, capas e mídia ficam **fora do Git** (`.gitignore`), porque o repositório é visível no GitHub.

## 2. Exportações verificadas (ffprobe, ebur128, blackdetect)
| Roteiro | Formato | Duração | Resolução | Tamanho | Loudness | Trechos pretos >0,5 s |
|---|---|---|---|---|---|---|
| V1 | V | 81.14s | 1080x1920 | 35.3 MB | -16.2 LUFS | 0 |
| V1 | F | 81.14s | 1080x1350 | 29.5 MB | -16.2 LUFS | 0 |
| V1 | H | 81.14s | 1920x1080 | 35.5 MB | -16.2 LUFS | 0 |
| V2 | V | 85.33s | 1080x1920 | 35.3 MB | -16.1 LUFS | 0 |
| V2 | F | 85.33s | 1080x1350 | 30.0 MB | -16.1 LUFS | 0 |
| V2 | H | 85.33s | 1920x1080 | 35.2 MB | -16.1 LUFS | 0 |
| V3 | V | 73.04s | 1080x1920 | 32.3 MB | -16.0 LUFS | 0 |
| V3 | F | 73.04s | 1080x1350 | 27.4 MB | -16.0 LUFS | 0 |
| V3 | H | 73.04s | 1920x1080 | 33.3 MB | -16.0 LUFS | 0 |

Sincronização legenda × voz (meio de cada legenda cai em trecho com voz):
- V1: 28/29 legendas com voz no ponto médio · pausas entre frases (s): [1.0, 1.8, 0.9, 1.9, 0.9, 1.7, 0.9, 1.6]
- V2: 27/28 legendas com voz no ponto médio · pausas entre frases (s): [1.0, 1.7, 1.3, 1.0, 0.9, 1.7, 0.9]
- V3: 29/29 legendas com voz no ponto médio · pausas entre frases (s): [1.3, 1.0, 1.0, 1.1, 1.4, 1.0]

Todos ≤ 90 s (maior: 85,3 s). Áudio estéreo 48 kHz, −16 LUFS, pico ≤ −1,5 dBFS. Nenhum trecho preto.
A sincronia é por proporção do texto dentro de cada frase (sem alinhamento forçado): desvio estimado de até ~0,3 s. A 1 legenda em V1 e a 1 em V2 caem numa vírgula, onde a voz faz pausa curta.

## 3. Inventário de cenas

**V01_seja_socio_marca_em_expansao**

| Trecho | Cena | Tipo |
|---|---|---|
|   0.0–  4.8 s | store/ceu.webp | foto real Zion Bubble Glamping |
|   4.8–  9.1 s | operacoes/op12.webp | foto real Zion Bubble Glamping |
|   9.1– 13.8 s | operacoes/op09.webp | foto real Zion Bubble Glamping |
|  13.8– 18.6 s | operacoes/op08.webp | foto real Zion Bubble Glamping |
|  18.6– 24.3 s | operacoes/op07.webp | foto real Zion Bubble Glamping |
|  24.3– 29.0 s | operacoes/op11.webp | foto real Zion Bubble Glamping |
|  29.0– 39.6 s | cartão gráfico: circuits | PERSPECTIVA DO PROJETO (conceito, sem imagem) |
|  39.6– 50.4 s | cartão gráfico: dual | conceito gráfico, não financeiro |
|  50.4– 57.8 s | store/dentro.webp | foto real Zion Bubble Glamping |
|  57.8– 65.4 s | operacoes/op05.webp | foto real Zion Bubble Glamping |
|  65.4– 69.4 s | store/deck.webp | foto real Zion Bubble Glamping |
|  69.4– 75.1 s | store/noturna.webp | foto real Zion Bubble Glamping |
|  75.1– 81.1 s | encerramento | tipografia |

**V02_dois_mercados_uma_oportunidade**

| Trecho | Cena | Tipo |
|---|---|---|
|   0.0–  6.4 s | cafe_manha.mp4 | vídeo real (cabana de bolha, manhã) |
|   6.4– 15.5 s | operacoes/op14.webp | foto real Zion Bubble Glamping |
|  15.5– 22.8 s | operacoes/op03.webp | foto real Zion Bubble Glamping |
|  22.8– 27.0 s | operacoes/op08.webp | foto real Zion Bubble Glamping |
|  27.0– 31.4 s | operacoes/op07.webp | foto real Zion Bubble Glamping |
|  31.4– 47.3 s | cartão gráfico: circuits | PERSPECTIVA DO PROJETO (conceito, sem imagem) |
|  47.3– 66.9 s | cartão gráfico: dual | conceito gráfico, não financeiro |
|  66.9– 72.1 s | store/dentro.webp | foto real Zion Bubble Glamping |
|  72.1– 79.3 s | operacoes/op12.webp | foto real Zion Bubble Glamping |
|  79.3– 85.3 s | encerramento | tipografia |

**V03_invista_sem_comecar_do_zero**

| Trecho | Cena | Tipo |
|---|---|---|
|   0.0– 11.2 s | operacoes/op09.webp | foto real Zion Bubble Glamping |
|  11.2– 19.7 s | operacoes/op08.webp | foto real Zion Bubble Glamping |
|  19.7– 25.8 s | operacoes/op07.webp | foto real Zion Bubble Glamping |
|  25.8– 33.7 s | store/dentro.webp | foto real Zion Bubble Glamping |
|  33.7– 43.0 s | cartão gráfico: circuits | PERSPECTIVA DO PROJETO (conceito, sem imagem) |
|  43.0– 51.2 s | operacoes/op11.webp | foto real Zion Bubble Glamping |
|  51.2– 63.4 s | cartão gráfico: capex | conceito gráfico, não financeiro |
|  63.4– 68.1 s | operacoes/op12.webp | foto real Zion Bubble Glamping |
|  67.0– 73.0 s | encerramento | tipografia |


Tipos: **foto real** = acervo da Zion Bubble Glamping do repositório (`docs/assets`); **cartão gráfico** = tipografia e formas, sem imagem simulada. As cenas do Wellness Club são só cartões marcados "PERSPECTIVA DO PROJETO" ou "CONCEITO GRÁFICO"; nenhuma foto ou vídeo de operação inaugurada foi usada para o Wellness. Fotos reais levam a tag "ZION BUBBLE GLAMPING · IMAGEM REAL". Conteúdo do cartão do Wellness vem do conceito do master: três circuitos independentes, até duas pessoas por circuito, sauna, ducha, imersão gelada, descanso e massagem; jacuzzi não citada; a foto `store/hero.webp` (jacuzzi em primeiro plano) foi retirada da edição.

## 4. Voz e música: o que foi feito e o que eu não consegui validar
- Voz: ClickMax `speech_generate`, modelo `clickmax/voice-expressive`; V01 e V03 com **Daniel** (masculino), V02 com **Fernanda** (feminino). Nenhuma voz clonada. O catálogo não tem voz grave de documentário premium; Daniel é "adulto, cordial".
- Cada frase foi gerada separada; montei as pausas (0,9 a 1,9 s; ≥1,6 s após frases de impacto) e reduzi o andamento para 0,86× com `rubberband` (nunca acelerei). Resultado, contando pausas: V01 98, V02 90 e V03 106 palavras por minuto, abaixo ou no limite inferior da faixa pedida (105–115), porque os roteiros foram cortados para 128–133 palavras e o limite de 90 s só permite isso com pausas contemplativas.
- **Eu não consigo ouvir áudio.** A naturalidade, emoção e pronúncia de "Zion", "Glamping" e "Wellness" **não foram validadas por mim**; só medi durações, pausas e níveis. Ouça os três antes de aprovar; se não agradar, troco a voz (Eduardo, Guilherme, Raquel) ou você grava/treina uma voz própria no ClickMax e eu regravo.
- Trilha: **sintetizada por código (original, sem licença de terceiros)**, pads, sinos esparsos, vento e água sintéticos, abaixada sob a voz. É uma trilha de apoio; não é "orquestral licenciada". Para um resultado Aman/Six Senses, troque por uma trilha licenciada para publicidade e eu remixo.

## 5. Limitações reais
1. **Material de vídeo:** o conector do Drive só baixa arquivos de até 10 MB. Das pastas fornecidas (CLIP, com 64 clipes, e ZION), só consegui usar 1 vídeo (`GIF - COFFE 1`, mulher tomando café na cabana, 6 s). Os demais vídeos e reels ficaram inacessíveis, então **as imagens são principalmente fotos reais animadas** (zoom, pan, fusões), não filmagem. Se você subir proxies de até 10 MB cada, ou colocar os arquivos aqui, eu refaço com vídeo.
2. **Qualidade das fotos:** as fotos do repositório são versões web de ~900 px, ampliadas; no vertical ficam suaves. Originais em alta resolução melhoram muito.
3. **Pessoa no vídeo do café:** não sei se há autorização de imagem; o rótulo diz só "imagem real". Confirme antes de publicar, ou troco a cena.
4. **Logo:** só existe o logo "Zion Hotel Group International"; não há logo da Zion Collection. Para não sugerir vínculo societário com uma entidade específica (o master proíbe presumir), usei o nome **ZION COLLECTION em tipografia** (Cormorant) e nenhum logo.
5. **"Motion 3D":** o movimento é 2.5D moderado (profundidade por zoom e partículas em camadas, anéis em perspectiva, fusões). Não há renderização 3D real.
6. Sem URL e sem QR code no encerramento (não foram fornecidos). Acrescentei no encerramento uma linha pequena, **não prevista no master**: "Sem promessa de retorno. Condições conforme a proposta de cada projeto." Remova se preferir.
7. O ZIP citado no pedido não chegou; trabalhei só com o PDF `Zion_Collection_Roteiros_e_Comando.pdf`.

## 6. Roteiro: ajustes registrados
Cada roteiro foi encurtado para ~130 palavras, mantendo a promessa. A lista exata está em `08_ROTEIROS/ROTEIRO_*.md`. Nada foi acrescentado (cifras, projeções, garantias, número de unidades, entidade jurídica).

## 7. Verificação real × conceitual
- Cenas reais: só fotos/vídeo da Zion Bubble Glamping, com tag.
- Cenas conceituais: cartões do Wellness Club com "PERSPECTIVA DO PROJETO"; cartões "HOSPEDAGEM + EXPERIÊNCIAS WELLNESS" e "CAPITAL + EXPERIÊNCIA OPERACIONAL" são gráficos não financeiros (sem valores, retorno ou gráfico de dados).
- Sem emojis; texto em português; conferência ortográfica feita por leitura dos quadros e dos SRT, sem corretor automático.

## 8. Pendências para Bruno
1. Ouvir as 3 narrações e decidir voz e trilha.
2. Validação jurídica e comercial do texto (captação de sócios investidores).
3. Autorização de imagem da pessoa do clipe e confirmação de que as fotos podem aparecer em anúncio.
4. Vídeos brutos em até 10 MB (ou dentro do projeto) e fotos originais, se quiser mais filmagem.
5. URL oficial do formulário para o encerramento, se houver.
