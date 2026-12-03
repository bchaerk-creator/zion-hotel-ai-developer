# Pesquisa de equipamentos · ZION FREQUENCY ENGINE

**Data da pesquisa: 03/12/2026.** Feita por busca na web a partir deste ambiente (sem acesso a cotações, portais de fornecedores nem telefone). Os preços abaixo são **anúncios encontrados nos resultados**, sem data própria e podem ter mudado; **nenhum foi confirmado com o fornecedor**. Onde não achei dado confiável, está escrito **"a cotar"**. Nada foi inventado.

> **Regra do projeto:** não comprar o projetor/lente definitivo antes de medir a Bubble (diâmetro, altura útil, curvatura, posição do projetor, superfície interna). O motor já calcula a geometria ideal (`bubbleInfo`) e traz os padrões de calibração.

## 1. Fornecedor pedido: Fulldome Planetários (Florianópolis)

**Não consegui confirmar** a existência nem o catálogo de uma empresa com esse nome em Florianópolis: as buscas não retornaram página própria, site, telefone ou CNPJ. **Ação para o Bruno:** informar o contato/site exato (ou o CNPJ) para eu consultar; ou ligar e pedir cotação para os itens da seção 2.
Fornecedores/referências de fulldome no Brasil e no exterior que apareceram (a verificar se atendem Bubble pequena):
- Urânia Fulldome (planetários móveis no Brasil; projetores Christie) — [InAVate](https://www.inavateonthenet.net/news/article/christie-projectors-power-urânias-mobile-planetariums-across-brazil)
- Planeta Fulldome Planetariums (fabricante de planetário portátil/cúpula inflável; local não informado) — [FDDB](https://www.fddb.org/organizations/planeta-fulldome-planetariums/)
- ZEISS Fulldome Systems (sistemas de alto padrão; sem preço público) — [ZEISS](https://www.zeiss.com/planetariums/int/products/planetarium-technique/fulldome-systems.html)

## 2. Projeção (o item crítico)

| Opção | O que é | Dado encontrado | Preço | Compatibilidade | Fonte |
|---|---|---|---|---|---|
| **A. Projetor + lente fisheye 180°** (projetor no piso, apontando ao zênite) | Padrão de planetário pequeno: imagem circular (domemaster) preenche a cúpula e fica focada em toda a superfície | NIMAX/ASToptics "FishEye Fulldome Projection System" com projetor Sony 1920×1200: **US$ ~9.500 + frete** (exterior, item **indisponível** na página) | a cotar no Brasil | O motor gera fisheye equidistante 180° em 1:1 (saída `FULLDOME`) | [Astroshop](https://astroshop.eu/instruments/astoptics-fisheye-fulldome-projection-system-with-sony-projector-/p,57677) |
| **B. Projetor convencional + espelho esférico** | Uma só caixa; espelho convexo espalha a luz; custo menor, mas exige foco/geometria especiais | Paul Bourke descreve o método; o caminho óptico varia (foco menos uniforme que a fisheye) | espelho: a cotar | Precisa de pré-distorção do domemaster (o motor tem `k1`, `k2`, centro e raio ajustáveis; para espelho será preciso um perfil específico) | [Bourke](https://paulbourke.net/papers/planetarian1/), [FAQ](https://paulbourke.net/dome/faq/) |
| **C. Projetor de curta/ultracurta distância** | Sem lente especial; **não resolve sozinho a geometria hemisférica** (precisa espelho ou múltiplos projetores) | Epson EpiqVision Ultra LS650 (4K PRO-UHD, laser): **R$ 8.499** (Magazine Luiza, anúncio); BenQ LU960UST (5.200 lm, sem preço); LG CineBeam 4K UST **~R$ 15 mil** (comentário de fórum, data incerta) | ver coluna | Só faz sentido com espelho ou como parte de arranjo multi-projeção | [Epson/MagaLu busca](https://m.magazineluiza.com.br/busca/projector+4k/), [BenQ](https://www.benq.com/pt-br/business/projector/lu960ust.html) |
| **D. Multi-projeção** | 2+ projetores com edge blend (o motor tem o pós-processo) | Arquitetura pronta (`multi` no `bubble.config.json`); precisa de calibração por câmera/manual | a cotar | Brilho por projetor + warping | — |

**Requisitos práticos do projetor para a Bubble (não verificados com fabricante):** alto contraste/nível de preto baixo (a cúpula escura ajuda, a clara espalha luz), brilho moderado (cabine pequena: excesso ofusca quem está deitado), resolução ≥ 1080×1080 úteis no círculo (ideal 2160), ruído de ventoinha baixo, instalação apontada para cima (verificar se o fabricante permite orientação vertical e ventilação).

## 3. Computador

| Item | Dado | Preço | Observação |
|---|---|---|---|
| GPU dedicada, ex.: GeForce RTX 4060 8 GB | NVIDIA Marketplace BR: Gigabyte Eagle OC **R$ 2.704,71**; Asus Dual OC **R$ 2.470,58** (ambos "pré-venda") | ver coluna | O motor foi desenvolvido para WebGL2; em GPU real alcança 30/60 fps com centenas de milhares de partículas; **não foi medido aqui (sem GPU)** | [NVIDIA BR](https://marketplace.nvidia.com/pt-br/consumer/graphics-cards/placa-de-video-gigabyte-geforce-rtx-4060-eagle-oc-8gb-gddr6-128-bit-gv-n4060eagle-oc-8gd-pre-venda) |
| Mini PC com GPU dedicada / PC compacto | não pesquisado em detalhe | a cotar | saída 2× vídeo (painel + projetor), Ethernet |
| MVP sem GPU dedicada | PC com GPU integrada moderna | a cotar | funciona com menos partículas (qualidade adaptativa) |

## 4. Som e vibração

| Item | Dado | Preço | Fonte |
|---|---|---|---|
| Subwoofer ativo 12" 300 W | Datrel SWA-300: **R$ 1.789,82** (Magalu); caixas ativas 12" genéricas: R$ 1.508–2.119; Frahm RD SW12 G2: R$ 3.258–3.860; JBL Stage 220P: R$ 4.179 (Pix) | ver coluna | [Magalu](https://www.magazineluiza.com.br/busca/subwoofer+audio+12), [Casas Bahia](https://www.casasbahia.com.br/caixa-de-som-subwoofer-ativo-datrel-swa-300-300w/p/1571235813) |
| Transdutor tátil (shaker) **Dayton Audio BST-1** | 50 W RMS, 4 Ω, 10–80 Hz; **US$ 61,93–114,99** em lojas dos EUA; **sem oferta em R$ encontrada** (exige importação/revendedor) | a cotar no Brasil | [Parts Express](https://parts-express.com/Dayton-Audio-BST-1-High-Power-Pro-Tactile-Bass-Shaker-50-Watts-295-244), [Staples](https://www.staples.com/dayton-dytbst1-50-watt-tactile-bass-shaker-4ohms-1-channel-black/product_24688272) |
| Amplificador para transdutor (canal próprio, 4 Ω) | não pesquisado | a cotar | — |
| Caixas estéreo/2.1 de baixa distorção | não pesquisado | a cotar | — |

## 5. Automação multissensorial

| Item | Dado | Protocolo | Observação |
|---|---|---|---|
| Nó **Art-Net → DMX** | LightShark LS-1 Node4: **€ 394**; Swisson XND-4R5: € 750–1.250; Cameo XNODE 4 e Obsidian Netron EP4: sem preço; preço no Brasil: **a cotar** | Art-Net / sACN | O motor envia ArtDMX (testado só com testes de codificação) — [LightShark](https://www.thomann.pt/work_lightshark_ls_1_node4.htm), [Swisson](https://www.thomann.pt/swisson_xnd_4r5_enode_19_4_port_5_pol.htm) |
| Luminária **RGBW** (DMX) | não pesquisada (depende do perfil de canais; o motor mapeia `r,g,b,w`) | DMX512 | a cotar |
| **Difusor de aroma** automatizável | **Não encontrei** difusor com MQTT/Home Assistant nativo no Brasil. Meross Wi-Fi (HomeKit/Alexa/Google; sem MQTT) em marketplace; difusores comuns **R$ 60–175** (sem Wi-Fi) | MQTT via **tomada inteligente/relé ESP32** controlando difusor comum (a validar tecnicamente), ou difusor profissional com entrada de contato seco | [Meross ML](https://www.mercadolivre.com.br/aroma-diffuser-meross-smart-wifi-essential-oil-400ml/p/MLB2002313648) |
| **Ventilador silencioso** (brisa auxiliar) | não pesquisado | PWM/relé via MQTT/ESP32 | **independente** da ventilação essencial da Bubble |
| Sensores ambientais (temperatura/CO₂/umidade) | não pesquisado | MQTT/ESP32 | recomendado, **somente leitura** |

## 6. Itens pendentes de pesquisa/cotação
Fulldome Planetários (contato), lente fisheye/projetor no Brasil, espelho esférico, amplificador do transdutor, ventiladores, sensores, luminárias RGBW, tela/pano interno de projeção (preto × branco), cabeamento, mini PC. **Para o Bruno:** autorizar cotações por e-mail/WhatsApp com os fornecedores; o projeto pode gerar o pedido padrão de cotação com a geometria da Bubble.
