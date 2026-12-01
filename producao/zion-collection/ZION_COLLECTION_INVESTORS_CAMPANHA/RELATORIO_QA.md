# RELATORIO_QA · Zion Collection Investors · 4 anúncios (atualizado em 01/12/2026)

Status: **rascunho para aprovação de Bruno. Nada publicado, nenhuma campanha tocada, nada ativado.** A apresentação pública ainda precisa de validação jurídica e comercial (exigência do próprio comando master).

## 1. Entregáveis (esta pasta)
- `01_VERTICAIS/` 1080×1920 · `02_FEED/` 1080×1350 · `03_HORIZONTAL/` 1920×1080 (MP4 H.264/AAC, 30 fps, legendas gravadas na imagem). **12 arquivos** (4 roteiros × 3 formatos).
- `04_NARRACOES/` voz isolada (MP3 e WAV) · `05_SRT/` legendas · `06_CAPAS/` 4 capas 1080×1350 e 4 capas 1080×1920 · `08_ROTEIROS/` roteiros finais com tempos e ajustes.
- `07_EDITAVEIS/` scripts reproduzíveis (`python3 build.py audio [V1..V4]`, `bash render_all.sh`, `python3 build.py render V4 V`), fontes Cormorant e Aventa, `spans.json`.
- Os vídeos, narrações, capas e mídia ficam **fora do Git** (`.gitignore`): o repositório é visível no GitHub.
- Os vídeos V01–V03 vêm do PDF de roteiros; o **V04** vem do texto que Bruno enviou depois na conversa.

## 2. Exportações verificadas (ffprobe, ebur128, blackdetect)
| Roteiro | Formato | Duração | Resolução | Tamanho | Loudness | Trechos pretos >0,5 s |
|---|---|---|---|---|---|---|
| V1 | V | 81.14s | 1080x1920 | 41.9 MB | -16.2 LUFS | 0 |
| V1 | F | 81.14s | 1080x1350 | 34.6 MB | -16.2 LUFS | 0 |
| V1 | H | 81.14s | 1920x1080 | 46.5 MB | -16.2 LUFS | 0 |
| V2 | V | 85.33s | 1080x1920 | 42.6 MB | -16.1 LUFS | 0 |
| V2 | F | 85.33s | 1080x1350 | 34.9 MB | -16.1 LUFS | 0 |
| V2 | H | 85.33s | 1920x1080 | 46.4 MB | -16.1 LUFS | 0 |
| V3 | V | 73.04s | 1080x1920 | 38.5 MB | -16.0 LUFS | 0 |
| V3 | F | 73.04s | 1080x1350 | 32.0 MB | -16.0 LUFS | 0 |
| V3 | H | 73.04s | 1920x1080 | 43.1 MB | -16.0 LUFS | 0 |
| V4 | V | 87.77s | 1080x1920 | 42.3 MB | -16.3 LUFS | 0 |
| V4 | F | 87.77s | 1080x1350 | 34.6 MB | -16.3 LUFS | 0 |
| V4 | H | 87.77s | 1920x1080 | 46.9 MB | -16.3 LUFS | 0 |

Sincronização legenda × voz (meio de cada legenda cai em trecho com voz):
- V1: 28/29 legendas com voz no ponto médio · pausas entre frases (s): [1.0, 1.8, 0.9, 1.9, 0.9, 1.7, 0.9, 1.6]
- V2: 27/28 legendas com voz no ponto médio · pausas entre frases (s): [1.0, 1.7, 1.3, 1.0, 0.9, 1.7, 0.9]
- V3: 29/29 legendas com voz no ponto médio · pausas entre frases (s): [1.3, 1.0, 1.0, 1.1, 1.4, 1.0]
- V4: 31/31 legendas com voz no ponto médio · pausas entre frases (s): [1.5, 0.7, 1.3, 1.3, 0.7, 1.5, 0.8, 1.5, 0.8, 1.0, 1.1, 1.2]

Todos ≤ 90 s (maior: 87,8 s). Áudio estéreo 48 kHz, cerca de −16 LUFS. Nenhum trecho preto. O render horizontal do V02 foi morto por falta de memória durante o lote e foi refeito sozinho; os 12 arquivos atuais têm duração e áudio íntegros.
A sincronia é por proporção do texto dentro de cada frase (sem alinhamento forçado): desvio estimado de até ~0,3 s. A 1 legenda do V1 e a 1 do V2 caem numa vírgula, onde a voz faz uma pausa curta.

## 3. Inventário de cenas

**V01_seja_socio_marca_em_expansao**

| Trecho | Cena | Tipo |
|---|---|---|
|   0.0–  4.8 s | store/ceu.webp | foto real Zion Bubble Glamping |
|   4.8–  9.1 s | C7043.MP4 (a partir de 0 s) | vídeo real, Zion Bubble Glamping (Urubici) |
|   9.1– 13.8 s | operacoes/op09.webp | foto real Zion Bubble Glamping |
|  13.8– 18.6 s | operacoes/op08.webp | foto real Zion Bubble Glamping |
|  18.6– 24.3 s | C7045.MP4 (a partir de 1 s) | vídeo real, Zion Bubble Glamping (Urubici) |
|  24.3– 29.0 s | operacoes/op11.webp | foto real Zion Bubble Glamping |
|  29.0– 39.6 s | cartão gráfico: circuits | PERSPECTIVA DO PROJETO (conceito, sem imagem) |
|  39.6– 50.4 s | cartão gráfico: dual | conceito gráfico, não financeiro |
|  50.4– 54.1 s | C7040.MP4 (a partir de 0 s) | vídeo real, Zion Bubble Glamping (Urubici) |
|  54.1– 57.8 s | reel_pilula1.m4v (a partir de 56 s) | vídeo real, Zion Bubble Glamping (Urubici) |
|  57.8– 65.4 s | operacoes/op05.webp | foto real Zion Bubble Glamping |
|  65.4– 69.4 s | store/deck.webp | foto real Zion Bubble Glamping |
|  69.4– 72.0 s | C7033.MP4 (a partir de 0 s) | vídeo real, Zion Bubble Glamping (Urubici) |
|  72.0– 75.1 s | store/noturna.webp | foto real Zion Bubble Glamping |
|  75.1– 81.1 s | encerramento | tipografia |

**V02_dois_mercados_uma_oportunidade**

| Trecho | Cena | Tipo |
|---|---|---|
|   0.0–  6.4 s | cafe_manha.mp4 | vídeo real, Zion Bubble Glamping (Urubici) |
|   6.4– 10.9 s | operacoes/op14.webp | foto real Zion Bubble Glamping |
|  10.9– 15.5 s | C7046.MP4 (a partir de 0 s) | vídeo real, Zion Bubble Glamping (Urubici) |
|  15.5– 19.5 s | operacoes/op03.webp | foto real Zion Bubble Glamping |
|  19.5– 22.8 s | C7042.MP4 (a partir de 0 s) | vídeo real, Zion Bubble Glamping (Urubici) |
|  22.8– 27.0 s | operacoes/op08.webp | foto real Zion Bubble Glamping |
|  27.0– 31.4 s | C7043.MP4 (a partir de 0 s) | vídeo real, Zion Bubble Glamping (Urubici) |
|  31.4– 47.3 s | cartão gráfico: circuits | PERSPECTIVA DO PROJETO (conceito, sem imagem) |
|  47.3– 66.9 s | cartão gráfico: dual | conceito gráfico, não financeiro |
|  66.9– 72.1 s | reel_pilula1.m4v (a partir de 56 s) | vídeo real, Zion Bubble Glamping (Urubici) |
|  72.1– 79.3 s | operacoes/op12.webp | foto real Zion Bubble Glamping |
|  79.3– 85.3 s | encerramento | tipografia |

**V03_invista_sem_comecar_do_zero**

| Trecho | Cena | Tipo |
|---|---|---|
|   0.0– 11.2 s | operacoes/op09.webp | foto real Zion Bubble Glamping |
|  11.2– 19.7 s | operacoes/op08.webp | foto real Zion Bubble Glamping |
|  19.7– 25.8 s | C7045.MP4 (a partir de 0.5 s) | vídeo real, Zion Bubble Glamping (Urubici) |
|  25.8– 30.5 s | C7043.MP4 (a partir de 0 s) | vídeo real, Zion Bubble Glamping (Urubici) |
|  30.5– 33.7 s | C7042.MP4 (a partir de 0 s) | vídeo real, Zion Bubble Glamping (Urubici) |
|  33.7– 43.0 s | cartão gráfico: circuits | PERSPECTIVA DO PROJETO (conceito, sem imagem) |
|  43.0– 51.2 s | operacoes/op11.webp | foto real Zion Bubble Glamping |
|  51.2– 63.4 s | cartão gráfico: capex | conceito gráfico, não financeiro |
|  63.4– 68.1 s | reel_pilula1.m4v (a partir de 56 s) | vídeo real, Zion Bubble Glamping (Urubici) |
|  67.0– 73.0 s | encerramento | tipografia |

**V04_toda_grande_historia_comeca_com_uma_visao**

| Trecho | Cena | Tipo |
|---|---|---|
|   0.0–  5.2 s | operacoes/op06.webp | foto real Zion Bubble Glamping |
|   5.2– 10.8 s | operacoes/op08.webp | foto real Zion Bubble Glamping |
|  10.8– 16.2 s | C7045.MP4 (a partir de 1 s) | vídeo real, Zion Bubble Glamping (Urubici) |
|  16.2– 19.8 s | C7040.MP4 (a partir de 0 s) | vídeo real, Zion Bubble Glamping (Urubici) |
|  19.8– 26.0 s | operacoes/op05.webp | foto real Zion Bubble Glamping |
|  26.0– 31.5 s | store/noturna.webp | foto real Zion Bubble Glamping |
|  31.5– 40.3 s | store/deck.webp | foto real Zion Bubble Glamping |
|  40.3– 50.7 s | cartão gráfico: circuits | PERSPECTIVA DO PROJETO (conceito, sem imagem) |
|  50.7– 57.3 s | cartão gráfico: dual | conceito gráfico, não financeiro |
|  57.3– 70.3 s | cartão gráfico: capex | conceito gráfico, não financeiro |
|  70.3– 74.8 s | reel_pilula1.m4v (a partir de 56 s) | vídeo real, Zion Bubble Glamping (Urubici) |
|  74.8– 79.6 s | C7046.MP4 (a partir de 0 s) | vídeo real, Zion Bubble Glamping (Urubici) |
|  81.8– 87.8 s | encerramento | tipografia |


Tipos: **vídeo/foto real** = acervo da Zion Bubble Glamping (fotos do repositório; vídeos das pastas "CLIP" e "ZION" do Drive, material filmado em Urubici); **cartão gráfico** = tipografia e formas, sem imagem simulada. Nenhuma cena do Wellness Club usa foto ou vídeo: só cartões marcados "PERSPECTIVA DO PROJETO" ou "CONCEITO GRÁFICO". Todas as cenas reais levam a tag "ZION BUBBLE GLAMPING · IMAGEM REAL". O cartão do Wellness mostra só o que está no master: três circuitos independentes, até duas pessoas por circuito, sauna, ducha, imersão gelada, descanso e massagem; jacuzzi não citada.

## 4. Voz e música
- Voz: ClickMax `speech_generate`, modelo `clickmax/voice-expressive`. V01 e V03: **Daniel** (masculino). V02 e V04: **Fernanda** (feminino). Nenhuma voz clonada. O catálogo não tem voz grave de documentário premium.
- Andamento: V01, V02 e V03 foram reduzidos a 0,86× (rubberband) para ficarem contemplativos; o **V04 está no andamento natural do modelo (1,0×)**, porque o texto quase integral não cabria nos 90 s com a voz reduzida. Nada foi acelerado. Pausas de 0,6 a 1,9 s (1,3 a 1,9 s após frases de impacto).
- Palavras por minuto contando as pausas: V01 98, V02 90, V03 106, V04 95. Ficam abaixo ou no limite inferior da faixa pedida (105–115), porque o limite de 90 s e as pausas contemplativas pedidas puxam em sentidos opostos.
- **Eu não consigo ouvir áudio.** Naturalidade, emoção e pronúncia de "Zion", "Glamping" e "Wellness" **não foram validadas por mim**; só medi durações, pausas e níveis. Ouça os quatro antes de aprovar. Se não agradar, troco a voz (Eduardo, Guilherme, Raquel) ou você treina uma voz própria no ClickMax e eu regravo.
- Trilha: **sintetizada por código (original, sem licença de terceiros)**: pads, sinos esparsos, vento e água sintéticos, abaixada sob a voz. Não é "orquestral licenciada". Para um resultado Aman/Six Senses, troque por uma trilha licenciada para publicidade e eu remixo.

## 5. Limitações reais
1. **Filmagem:** o conector do Drive só baixa até 10 MB, mas com sua autorização (01/12) baixei direto pelo link compartilhado. Usei a pasta ZION (reels) e os **18 clipes de 2024** da pasta CLIP. Os **46 clipes de 2023 (≈9 GB) não foram baixados nem revisados**; podem ter cenas melhores (estrutura, operação, atendimento).
2. **Clipes deixados de fora de propósito:** os de jacuzzi à noite com taça (C7035–C7038) e as poses de biquíni na vista (C7047–C7050), por não combinarem com um anúncio de captação de sócios. Os reels da pasta ZION são peças já editadas e etalonadas, com a modelo em quase todos os quadros; usei só um trecho (interior do domo com cortinas).
3. **Pessoa nas filmagens:** a mesma modelo aparece nos clipes e nos reels. Não sei se há autorização de imagem; ela não é apresentada como cliente ou equipe, mas **confirme a autorização** (ou eu troco as cenas por imagens só do espaço).
4. **Qualidade das fotos:** as fotos do repositório são versões web de ~900 px, ampliadas; no vertical ficam suaves. Originais ajudam.
5. **Logo:** só existe o logo "Zion Hotel Group International"; não há logo da Zion Collection. Para não sugerir vínculo societário (o master proíbe presumir), usei **ZION COLLECTION em tipografia** e nenhum logo.
6. **"Motion 3D":** é 2.5D moderado (profundidade por zoom e partículas em camadas, anéis em perspectiva, fusões). Não há renderização 3D real. O cartão "Capital + Experiência Operacional" do V04 fica estático por ~8 s depois de animar.
7. Sem URL e sem QR code no encerramento (não foram fornecidos). Acrescentei no encerramento uma linha pequena, **não prevista no master**: "Sem promessa de retorno. Condições conforme a proposta de cada projeto." Remova se preferir.
8. O ZIP citado no pedido original nunca chegou.

## 6. Roteiro: ajustes registrados
- V01–V03: cortados para ~130 palavras, mantendo a promessa; lista exata em `08_ROTEIROS/ROTEIRO_V0X_*.md`.
- **V04** (149 palavras no texto enviado): **um único corte**, a frase "O próximo capítulo da nossa história pode ser construído com você." O texto completo somava ~92 s mesmo com a voz no ritmo natural e pausas mínimas, acima de 90 s. Resultado: 139 palavras, 87,8 s. Todas as outras frases estão idênticas ao que Bruno enviou.
- Nada foi acrescentado (cifras, projeções, garantias, número de unidades, entidade jurídica).

## 7. Verificação real × conceitual
- Cenas reais: só fotos e vídeos da Zion Bubble Glamping (Urubici e acervo do repositório), com tag.
- Cenas conceituais: cartões do Wellness Club com "PERSPECTIVA DO PROJETO"; os cartões "HOSPEDAGEM + EXPERIÊNCIAS WELLNESS", "DOIS MODELOS/SEGMENTOS" e "CAPITAL + EXPERIÊNCIA OPERACIONAL" são gráficos não financeiros (sem valores, retorno ou dados).
- Sem emojis. Conferência ortográfica feita por leitura dos quadros e dos SRT, sem corretor automático.

## 8. Pendências para Bruno
1. Ouvir as 4 narrações e decidir voz e trilha.
2. Validação jurídica e comercial do texto (captação de sócios investidores).
3. Autorização de imagem da modelo dos clipes e dos reels.
4. Dizer se quer que eu revise os 46 clipes de 2023 (≈9 GB, download demorado) e as fotos originais em alta.
5. URL oficial do formulário para o encerramento, se houver.
