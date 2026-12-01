"""Gera storyboard.md, generation_prompts.md e commercial_licenses.md por experiência (texto honesto sobre o que foi/não foi gerado)."""
import os, sys, json
from zfs_common import fmt_ts, act_edges, ACT_NAMES

EXPS = {
 "ocean_frequency": dict(
  title="OCEAN FREQUENCY", sens="estar dentro do oceano",
  journey=["Nascer do sol no horizonte (céu âmbar → dourado, mar calmo)", "Ondas suaves; câmera desliza rente à água",
           "Entrada gradual na água (travessia da superfície com bolhas)", "Mergulho contemplativo: raios solares atravessando a água",
           "Recife de corais, cardumes prateados e peixes tropicais", "Tartarugas marinhas passando a poucos metros",
           "Baleias ao longe, em silhueta na bruma azul", "Retorno gradual à superfície (janela de Snell)", "Pôr do sol sobre o mar"],
  music="Ambient oceânico em Ré maior (lídio/pentatônica): pads aditivos com batimentos lentos, piano delicado esparso, texturas aquáticas, graves suaves (D1–B1) em camada vibroacústica opcional.",
  stimuli="Brisa marinha (aux), iluminação azul/turquesa, aroma oceânico opcional, vibração corporal suave opcional.",
  veo="Cinematic nature documentary, equirectangular/180° fisheye, ultra-slow dolly: sunrise over a calm tropical ocean, golden light on gentle waves; camera glides forward and slowly submerges; sun rays piercing turquoise water; coral reef, silver fish school, sea turtle gliding past; distant humpback whale silhouette in blue haze; return to the surface at sunset. No text, no people, no brands, no cuts, no flashes.",
  audio_prompt="Instrumental ambient oceanic soundscape, 30 minutes, D major, delicate felt piano, slow evolving pads, underwater textures, soft sub-bass, no drums, no vocals, gradual fade in/out.",
  extra="Ícone de referência: nenhum material de terceiros."),
 "forest_frequency": dict(title="FOREST FREQUENCY", sens="estar no coração de uma floresta", journey=["Floresta ao amanhecer","Raios de sol entre as árvores","Folhagens em movimento e névoa natural","Mata Atlântica","Cachoeiras e água corrente","Chuva suave","Pôr do sol entre as árvores"],
  music="Instrumentos acústicos suaves (violão/kalimba sintetizados), pássaros, água corrente, vento nas folhas.", stimuli="Aroma de cedro, brisa natural, iluminação verde e âmbar.", veo="Cinematic Atlantic Forest at dawn, god rays through mist, slow dolly, waterfalls, soft rain, sunset through trees; no text/people/brands.", audio_prompt="Acoustic organic forest ambient, soft plucked strings, birds, flowing water, 30 min, no vocals.", extra=""),
 "universe_frequency": dict(title="UNIVERSE FREQUENCY", sens="flutuar pelo universo", journey=["Céu estrelado","Viagem lenta entre estrelas","Nebulosas","Galáxias","Planetas e Saturno","Constelações","Contemplação do espaço profundo"],
  music="Ambient espacial, sintetizadores atmosféricos, camadas harmônicas profundas.", stimuli="Iluminação azul e violeta, vibração delicada, aroma de sândalo opcional, movimento mínimo de ar.", veo="Slow drift through a starfield, nebulae, galaxies, ringed planet; photoreal astronomy look; no text.", audio_prompt="Deep space ambient synth pads, 30 min, no drums/vocals.", extra=""),
 "aurora_frequency": dict(title="AURORA FREQUENCY", sens="contemplar uma aurora boreal", journey=["Montanhas nevadas","Lago cristalino","Céu noturno e estrelas","Aurora boreal em movimento","Reflexos na água","Transições verde, azul e violeta"],
  music="Piano atmosférico, cordas suaves, texturas etéreas, sons naturais discretos.", stimuli="Iluminação sincronizada com a aurora, brisa leve, aroma de lavanda opcional.", veo="Aurora borealis over a crystal lake and snowy mountains, slow, reflections; no text.", audio_prompt="Atmospheric piano with soft strings, ethereal textures, 30 min.", extra=""),
 "amazon_frequency": dict(title="AMAZON FREQUENCY", sens="imersão na natureza tropical brasileira", journey=["Floresta amazônica","Rios","Chuvas tropicais","Copa das árvores","Fauna","Cachoeiras"],
  music="Percussões orgânicas extremamente suaves, sons naturais, instrumentos acústicos.", stimuli="Aroma vegetal, brisa tropical, iluminação verde e dourada.", veo="Amazon rainforest canopy, river, tropical rain, waterfalls, slow; no text.", audio_prompt="Very soft organic percussion, tropical nature ambience, 30 min.", extra=""),
 "zen_frequency": dict(title="ZEN FREQUENCY", sens="silêncio, equilíbrio e contemplação", journey=["Jardim japonês","Bambu","Pedras naturais","Lago","Flores","Água corrente e névoa"],
  music="Flautas suaves, instrumentos acústicos, água corrente, texturas meditativas.", stimuli="Aroma amadeirado, iluminação quente, brisa mínima.", veo="Japanese zen garden with bamboo, stones, mist, koi pond; slow; no text.", audio_prompt="Soft bamboo flute, water, meditative textures, 30 min.", extra=""),
 "deep_relax": dict(title="DEEP RELAX", sens="desaceleração profunda", journey=["Nuvens","Horizontes infinitos","Ondas abstratas","Texturas luminosas orgânicas","Partículas douradas","Respiração confortável (≈ 6 ciclos/min)"],
  music="Ambient minimalista, piano delicado, camadas harmônicas suaves.", stimuli="Aroma de lavanda opcional, iluminação âmbar, vibração mínima opcional, brisa suave.", veo="Slow luminous clouds and golden particles pulsing at 6 breaths/min; no text.", audio_prompt="Minimal ambient piano and soft pads, 30 min.", extra=""),
 "pure_frequency": dict(title="PURE FREQUENCY", sens="imersão em formas, sons e vibrações", journey=["Ondas luminosas","Geometrias orgânicas","Fractais lentos","Partículas flutuantes","Formas fluidas"],
  music="Composição generativa original, ondas harmônicas, texturas atmosféricas. Sem atribuição de benefícios médicos às frequências.", stimuli="Cores sincronizadas com a composição.", veo="Slow organic fractals and luminous waves; no text.", audio_prompt="Generative harmonic ambient, 30 min.", extra=""),
}

def storyboard(slug, D, status):
    e = EXPS[slug]; ed = act_edges(D)
    L = [f"# {e['title']} · Storyboard", "", f"**Sensação:** {e['sens']}", "", f"**Estado da produção:** {status}", "",
         "## Jornada visual", ""] + [f"{i + 1}. {j}" for i, j in enumerate(e["journey"])]
    L += ["", f"## Cinco atos ({fmt_ts(D)} de duração de referência)", "", "| Ato | Tempo | Intenção |", "|---|---|---|"]
    intent = ["Introdução visual suave, música progressiva, adaptação ao ambiente.", "Entrada gradual no universo visual.",
              "Imersão mais profunda, música envolvente, movimentos lentos.", "Transição para paisagens tranquilas; redução progressiva dos estímulos.",
              "Encerramento suave; fade da música; retorno da iluminação ambiente."]
    for i in range(5):
        L.append(f"| {i + 1} · {ACT_NAMES[i]} | {fmt_ts(ed[i])} – {fmt_ts(ed[i + 1])} | {intent[i]} |")
    L += ["", "## Música", "", e["music"], "", "## Estímulos sincronizados (simulação)", "", e["stimuli"], "",
          "Regras: sem texto, sem publicidade, sem marcas, sem flashes e sem cortes bruscos durante a sessão."]
    return "\n".join(L) + "\n"

def prompts(slug, executed_note):
    e = EXPS[slug]
    return f"""# {e['title']} · generation_prompts.md

> **ATENÇÃO — LEIA PRIMEIRO:** os prompts abaixo foram **apenas escritos** para uso futuro com ferramentas de geração cinematográfica
> (Google Veo/Flow, Imagen, Runway, Kling, Lyria, Suno, Udio…). **Nenhum deles foi executado.** Nenhuma dessas ferramentas estava
> disponível/autorizada neste ambiente (sem chaves de API, sem créditos autorizados). {executed_note}

## Vídeo (Veo/Runway/Kling · uso futuro)
```
{e['veo']}
```
Parâmetros sugeridos: 16:9 (3840×2160) e versão 180° fisheye 4096×4096; 24–30 fps; câmera extremamente lenta; sem cortes; sem texto; sem marcas; sem pessoas identificáveis.

## Música (Lyria/Suno/Udio · uso futuro)
```
{e['audio_prompt']}
```
Restrições: instrumental, sem letras, sem batidas agressivas, sem mudanças bruscas de volume, graves controlados, fade in/out.

## Negativo comum
`text, watermark, logo, brand, people faces, flashes, strobe, fast cuts, jump cuts, camera shake, harsh sound, vocals`

## Observação sobre a unicidade
Cada sessão longa deve ser gerada por **capítulos distintos** (um por ato/subcena) e unida com transições imperceptíveis,
nunca repetindo um clipe curto em loop perceptível.
"""

def licenses(slug, extra_rows=""):
    e = EXPS[slug]
    return f"""# {e['title']} · commercial_licenses.md

Registro de origem, licença e condições de exploração comercial. **Não é parecer jurídico**; a titularidade final deve ser confirmada por Bruno Chaerk / jurídico do Zion Hotel Group.

| Material | Origem | Licença / condição | Exploração comercial |
|---|---|---|---|
| Vídeos procedurais (flat, vertical, fulldome) | Gerados por código próprio (`pipeline/scene_*.py`, NumPy + Pillow + FFmpeg), sem imagens/vídeos/modelos de terceiros | Obra original produzida por código deste repositório | Livre para uso do Zion Hotel Group (titularidade a confirmar) |
| Música, efeitos, sons naturais, sub-grave | Síntese própria (`pipeline/audio_*.py`); **sem samples, sem loops de banco, sem IA generativa** | Obra original | Livre para uso do Zion Hotel Group (registro de obra/ECAD a avaliar) |
| Composição (acordes/melodias) | Gerada algoritmicamente a partir de escalas/acordes convencionais | Sem trecho de obra protegida | Livre |
| Texto e slogan | Zion (marca ZION FREQUENCY) | Marca do cliente | Uso próprio |
| Logo Zion | `docs/brand/zion-logo-claro.png` (oficial do repositório) | Marca do cliente | Uso próprio |
| Fontes Cormorant / Aventa | `docs/assets/fonts/*.woff2` (convertidas p/ TTF só para renderizar os materiais promocionais) | Cormorant: SIL OFL 1.1 (uso comercial permitido). **Aventa: licença não verificada neste ambiente — confirmar** | Só aparecem em materiais promocionais, nunca nas sessões |
| Software | Python, NumPy, Pillow (BSD/HPND), FFmpeg/x264/libmp3lame (GPL/LGPL) | A saída gerada não herda a licença das ferramentas | Para distribuição em larga escala, avaliar royalties de codecs (H.264/AAC/MP3) |
| Ferramentas de IA generativa | **Nenhuma utilizada** | — | — |
{extra_rows}
**Custos incorridos:** R$ 0 (nenhum plano contratado, nenhum crédito pago consumido, nenhuma API externa chamada).
"""

if __name__ == "__main__":
    slug, D, outdir, status = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]
    os.makedirs(outdir, exist_ok=True)
    open(os.path.join(outdir, "storyboard.md"), "w").write(storyboard(slug, D, status))
    open(os.path.join(outdir, "generation_prompts.md"), "w").write(prompts(slug, "As imagens e sons entregues nesta pasta são **protótipos procedurais**, não conteúdo cinematográfico final."))
    open(os.path.join(outdir, "commercial_licenses.md"), "w").write(licenses(slug))
