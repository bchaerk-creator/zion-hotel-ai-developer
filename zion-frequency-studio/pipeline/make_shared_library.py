"""Biblioteca compartilhada: texturas tileáveis (PNG), sons reutilizáveis (WAV 24-bit 48 kHz), paletas e composições (JSON)."""
import os, sys, json, subprocess, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from PIL import Image
from zfs_common import LIB, SR, PALETTE
import visual_engine as V, audio_synth as A, audio_ocean as AO, audio_generic as AG, experiences_cfg as EC
os.makedirs(f"{LIB}/textures", exist_ok=True); os.makedirs(f"{LIB}/sounds", exist_ok=True); os.makedirs(f"{LIB}/palettes", exist_ok=True); os.makedirs(f"{LIB}/compositions", exist_ok=True)
# texturas (tileáveis, 8 bits, escala de cinza)
for name, (n, beta, seed) in {"ondas_grande": (512, 2.6, 11), "ondas_fina": (256, 2.1, 12), "nuvens": (512, 2.5, 13), "areia": (512, 2.3, 15), "manchas_leito": (256, 3.0, 16), "raios_de_luz": (512, 1.0, 17), "fluido_organico": (512, 2.4, 40)}.items():
    t = V.make_tex(n, beta, seed); Image.fromarray(((t * 0.5 + 0.5) * 255).astype(np.uint8)).save(f"{LIB}/textures/{name}_{n}.png")
c = 1 - np.abs(V.make_tex(512, 1.7, 14)); Image.fromarray((c * 255).astype(np.uint8)).save(f"{LIB}/textures/caustica_ridge_512.png")
# sons
def save(name, x, norm=0.5):
    x = np.asarray(x, np.float32)
    if x.ndim == 1: x = np.stack([x, x], 1)
    x = x * (norm / (np.abs(x).max() + 1e-9))
    raw = f"/tmp/_zfs_{name}.f32"; x.astype(np.float32).tofile(raw)
    A.write_wav24(raw, f"{LIB}/sounds/{name}.wav"); os.remove(raw)
for i in range(3):
    save(f"baleia_distante_{i + 1}", AO.A.whale_call(100 + 15 * i, 220 + 25 * i, 7.0 + i, seed=i))
save("sino_D4", A.bell_note(62)); save("sino_A4", A.bell_note(69))
for m in (50, 57, 66, 74): save(f"piano_macio_m{m}", A.piano_note(m, 0.5))
for nm, f in [("flauta_D5", AG.flute_note(74)), ("pluck_A4", AG.pluck_note(69)), ("cordas_D3", AG.string_note(50))]: save(nm, f)
save("bolhas_aglomerado", np.sum([np.pad(A.bubble(500 + 80 * k), (int(k * 0.2 * SR), 0))[:int(3 * SR)] if int(k * 0.2 * SR) + len(A.bubble(500 + 80 * k)) <= int(3 * SR) else np.zeros(int(3 * SR)) for k in range(12)], axis=0) if False else np.concatenate([np.pad(A.bubble(500 + 80 * k), (0, int(0.2 * SR) - len(A.bubble(500 + 80 * k)))) for k in range(12)]))
save("respingo_imersao", A.swish(3.6, 250, 3200, 17)); save("nadadeira_tartaruga", A.swish(6.5, 90, 520, 3), 0.35)
import audio_ocean
n = SR * 20
for nm, fn in [("ondas_na_praia_20s", lambda: AO.nature_layer(int(3 * SR), n, 1800)), ("submerso_20s", lambda: AO.nature_layer(int(900 * SR), n, 1800))]:
    save(nm, fn(), 0.5)
mod = AG.build(EC.CFG["amazon_frequency"]); save("chuva_tropical_20s", mod["LAYERS"]["nature"](int(700 * SR), n, 1800), 0.5)
mod = AG.build(EC.CFG["forest_frequency"]); save("floresta_passaros_agua_20s", mod["LAYERS"]["nature"](int(400 * SR), n, 1800), 0.5)
# paletas e composições
json.dump({"zion": PALETTE, "oceano": {"turquesa": "#1FB6C1", "azul_profundo": "#0A4C8F", "areia": "#9A8C66", "sol_nascente": "#FF9640"},
           "aurora": {"verde": "#1AFF6B", "azul": "#1A8CFF", "violeta": "#B838FF"}, "pure": {"turquesa": "#1A758A", "champanhe": "#C9A862", "violeta": "#613D94"}},
          open(f"{LIB}/palettes/paletas.json", "w"), indent=1, ensure_ascii=False)
comp = {k: {"acordes": {n: AG.C.get(n) or AO.CHORDS.get(n) for n in v["chords"]}, "sequencia": v["seq"], "escala_melodia_midi": v["scale"], "instrumento": v["instrument"]} for k, v in EC.CFG.items()}
comp["ocean_frequency"] = {"acordes": AO.CHORDS, "sequencia": AO.SEQ, "escala_melodia_midi": AO.SCALE, "instrumento": "piano"}
json.dump(comp, open(f"{LIB}/compositions/composicoes.json", "w"), indent=1, ensure_ascii=False)
open(f"{LIB}/README.md", "w").write("""# Biblioteca compartilhada

Todo material é **original, gerado por código** deste repositório (sem samples, sem bancos de imagem/som, sem IA generativa).

- `textures/`: ruído tileável 1/f (PNG 8 bits) usado nas cenas (ondas, nuvens, areia, fluido, raios, cáusticas).
- `sounds/`: sons reutilizáveis em WAV 24 bit/48 kHz (canto de baleia sintético, sinos, piano macio, flauta, pluck, cordas, bolhas, respingo, chuva, ondas, submerso, floresta).
- `palettes/paletas.json`: paleta Zion e paletas das experiências.
- `compositions/composicoes.json`: acordes, sequências e escalas de cada experiência (MIDI).
- Ambientes 3D: as cenas são **procedurais em código** (`pipeline/scene_*.py`), não malhas exportadas.
- `fonts/`: Cormorant e Aventa convertidas de `docs/assets/fonts` para TTF (só para materiais promocionais).
- `calibration/`: vídeos de calibração (planos e fulldome).
""")
print("ok")
