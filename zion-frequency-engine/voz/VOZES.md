# Vozes para a locução guiada (prova)

**Situação:** a locução **ainda não foi gerada**. O conector de voz disponível (Algrow/ElevenLabs) está com **saldo US$ 0,00**; recarga mínima de US$ 25 (decisão do Bruno). O roteiro inteiro tem ≈ 2.100 caracteres: a US$ 4,27 por 1 M de caracteres, **gerar a sessão custaria menos de 1 centavo de dólar**; o obstáculo é só a recarga mínima. Nada foi comprado.

## Amostras gratuitas para provar (pasta `amostras/`)
Previews públicos dos próprios provedores (texto de exemplo, não do roteiro). Todas em português do Brasil.
| Arquivo | Voz | Perfil (descrição do provedor) | Indicação |
|---|---|---|---|
| `aninha_feminina_calma.mp3` | **Aninha** (`hgTbkcw2ddnzYh66cwCI`) | feminina, quente, calma e acolhedora; para meditações e narrações reflexivas | **1ª opção** para relaxamento guiado |
| `amor_vilas_masculina_reflexiva.mp3` | **Amor Vilas** (`l9WzDyZCKkHAiLKgJ2hg`) | masculina, calma, reflexiva, espiritual | alternativa masculina |
| `carla_suave_asmr.mp3` | **Carla** (`ZP7ctTmcovXNUmOj695o`) | feminina, sussurrada/ASMR, íntima | bom para o trecho final; pode ser suave demais para toda a sessão |
| `jorge_masculina_calma_calorosa.mp3` | **Jorge** (`gotf0JomgaBfixtlCkBo`) | masculina, calma e calorosa (amostra de 3,6 s) | narração geral |

**Direitos:** são vozes de terceiros no catálogo do provedor; o uso comercial segue os **termos do plano/ provedor** e **deve ser verificado** antes de vender a experiência (alternativa: voz própria do Bruno ou de profissional contratado).

## Como gerar quando houver saldo (ou outra ferramenta de voz)
1. Gerar **um áudio por bloco** (`B1`…`B8`, texto em `roteiro_blocos.json`; cada bloco ≥ 200 caracteres) com modelo `eleven_multilingual_v2`, `stability≈0.7`, `style≈0`, `speed≈0.85–0.9` (lento).
2. Salvar como `B1.mp3` … `B8.mp3` numa pasta.
3. `python3 montar_locucao.py roteiro_blocos.json <pasta> <musica.wav> voz.wav mix.mp4` → posiciona cada bloco no tempo certo, normaliza e abaixa a música quando a voz fala.
4. Alternativa sem custo: gravar a própria voz seguindo `roteiro_guiado_v2.md` (e `legendas_v2.srt` para o tempo).

A montagem foi **testada com uma amostra como dublê** (apenas para validar o encaixe no tempo e a mixagem; nenhum desses áudios é entregável).
