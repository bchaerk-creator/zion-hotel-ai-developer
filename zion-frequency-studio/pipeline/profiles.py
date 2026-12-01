"""Perfis sensoriais por experiência (luz, brisa, aroma, vibração, marcos de cena). Fonte única p/ timeline."""
import numpy as np

def ocean_profile(D):
    import audio_ocean as AO
    sfx = []
    for (t, kind, p) in AO.sfx_events(D):
        if kind in ("splash", "swish_up", "whale", "swoosh"):
            sfx.append((t, {"splash": "immersion_splash", "swish_up": "surface_breach", "whale": "whale_call_distant", "swoosh": "turtle_pass"}[kind],
                        {"g": p.get("g", 0.4), "pan": p.get("pan", 0.0), "dur": 7 if kind == "whale" else 3.5}))
    sfx.sort(key=lambda x: x[0])
    return {
        "scenes": [(0, "amanhecer_no_horizonte"), (.1, "chegada_ao_oceano"), (1/6, "aproximacao_da_superficie"), (AO.crossings(D)[0] / D, "mergulho"),
                   (1/3, "imersao_subaquatica"), (.5, "profundezas_contemplacao"), (2/3, "retorno_gradual"), (AO.crossings(D)[1] / D, "emersao"),
                   (5/6, "horizonte_e_por_do_sol"), (1.0, "fim")],
        "sfx": sfx,
        "light": [(0.0, (255, 150, 55, 4), .12), (.04, (255, 150, 60, 6), .30), (.10, (255, 190, 120, 12), .42),
                  (.16, (110, 205, 225, 10), .45), (.20, (0, 175, 195, 0), .50), (1/3, (0, 125, 175, 0), .45),
                  (.50, (0, 70, 150, 0), .34), (2/3, (0, 115, 170, 0), .44), (.78, (70, 190, 210, 6), .52),
                  (5/6, (255, 175, 95, 10), .50), (.92, (255, 112, 62, 8), .36), (.97, (255, 165, 95, 40), .26),
                  (.985, (255, 205, 150, 110), .30)],
        "wind": [(.10, .9, .22, .03)],
        "scent": [(.10, .017, .25), (.25, .017, .20), (.40, .017, .20), (.55, .017, .18), (.70, .017, .18)],
        "scent_name": "oceanic_light",
        "vibration": [(.20, .27, .25, .02), (.27, .42, .40, .05), (.42, .62, .50, .05), (.62, .80, .35, .05), (.80, .88, .12, .04)],
    }

def _base(scenes, light, wind, scent, scent_name, vibration, sfx=None):
    return {"scenes": scenes, "light": light, "wind": wind, "scent": scent, "scent_name": scent_name, "vibration": vibration, "sfx": sfx or []}

def _lt(*k): return list(k)
_SC = [(.10, .017, .22), (.25, .017, .18), (.40, .017, .18), (.55, .017, .16), (.70, .017, .16)]

def forest_frequency_profile(D):
    return _base([(0, "floresta_ao_amanhecer"), (.1, "raios_entre_as_arvores"), (.25, "nevoa_e_folhagens"), (.4, "cachoeira"), (.55, "agua_corrente"), (.65, "chuva_suave"), (.85, "por_do_sol_entre_arvores"), (1.0, "fim")],
        _lt((0.0, (255, 170, 80, 6), .15), (.06, (255, 185, 100, 10), .35), (.2, (120, 190, 90, 8), .45), (.5, (40, 150, 80, 0), .45), (.65, (70, 140, 95, 0), .38), (.82, (255, 150, 60, 4), .42), (.95, (255, 140, 60, 10), .25), (.985, (255, 205, 150, 110), .30)),
        [(.06, .9, .22, .03)], [(u, d, g) for (u, d, g) in _SC], "cedar_light", [(.30, .45, .25, .03), (.45, .70, .35, .05), (.70, .85, .15, .04)])

def universe_frequency_profile(D):
    return _base([(0, "ceu_estrelado"), (.1, "viagem_entre_estrelas"), (.2, "nebulosas"), (.4, "galaxia_e_saturno"), (.65, "constelacoes"), (.85, "espaco_profundo"), (1.0, "fim")],
        _lt((0.0, (20, 20, 70, 0), .10), (.08, (40, 50, 150, 0), .30), (.3, (90, 60, 190, 0), .40), (.5, (110, 50, 200, 0), .38), (.75, (50, 70, 170, 0), .32), (.95, (30, 30, 100, 20), .18), (.985, (255, 205, 150, 110), .30)),
        [(.10, .88, .08, .04)], [(u, d, g) for (u, d, g) in _SC], "sandalwood_light", [(.20, .35, .25, .03), (.35, .65, .40, .05), (.65, .85, .20, .04)])

def aurora_frequency_profile(D):
    return _base([(0, "montanhas_e_lago"), (.08, "ceu_noturno_e_estrelas"), (.25, "aurora_em_movimento"), (.5, "aurora_violeta_e_reflexos"), (.75, "aurora_suave"), (1.0, "fim")],
        _lt((0.0, (10, 40, 50, 0), .12), (.08, (20, 160, 90, 0), .32), (.3, (30, 170, 110, 0), .42), (.5, (70, 90, 200, 0), .42), (.62, (150, 70, 200, 0), .38), (.78, (30, 160, 140, 0), .34), (.93, (20, 90, 90, 10), .22), (.985, (255, 205, 150, 110), .30)),
        [(.10, .9, .15, .04)], [(u, d, g) for (u, d, g) in _SC], "lavender_light", [])

def amazon_frequency_profile(D):
    return _base([(0, "floresta_amazonica"), (.12, "rio"), (.3, "copa_das_arvores"), (.5, "chuva_tropical"), (.65, "cachoeira"), (.85, "vegetacao_e_fauna"), (1.0, "fim")],
        _lt((0.0, (200, 170, 70, 4), .14), (.1, (80, 170, 70, 6), .38), (.3, (50, 160, 70, 0), .45), (.5, (60, 140, 90, 0), .40), (.7, (190, 170, 60, 6), .42), (.9, (230, 170, 60, 10), .30), (.985, (255, 205, 150, 110), .30)),
        [(.08, .9, .28, .03)], [(u, d, g) for (u, d, g) in _SC], "green_botanical", [])

def zen_frequency_profile(D):
    return _base([(0, "jardim_japones"), (.12, "bambu"), (.3, "pedras_e_lago"), (.5, "flores_e_nevoa"), (.7, "agua_corrente"), (.85, "templo_na_nevoa"), (1.0, "fim")],
        _lt((0.0, (255, 190, 120, 20), .15), (.1, (255, 185, 110, 24), .32), (.5, (255, 170, 95, 16), .34), (.8, (255, 160, 90, 12), .30), (.93, (255, 150, 80, 24), .22), (.985, (255, 205, 150, 110), .30)),
        [(.10, .9, .10, .04)], [(u, d, g) for (u, d, g) in _SC], "woody_light", [])

def deep_relax_profile(D):
    return _base([(0, "nuvens"), (.1, "horizonte_infinito"), (.3, "ondas_abstratas"), (.5, "particulas_douradas_respiracao"), (.8, "luz_ambar_final"), (1.0, "fim")],
        _lt((0.0, (255, 170, 80, 10), .14), (.1, (255, 165, 70, 14), .30), (.5, (255, 150, 60, 12), .36), (.8, (255, 140, 60, 12), .30), (.93, (255, 150, 80, 24), .22), (.985, (255, 205, 150, 110), .30)),
        [(.10, .9, .18, .04)], [(u, d, g) for (u, d, g) in _SC], "lavender_light", [(.25, .40, .20, .03), (.40, .62, .30, .05), (.62, .80, .15, .04)])

def pure_frequency_profile(D):
    import colorsys
    import audio_pure_cfg as P
    plan = P.plan(D); light = []
    for i, (a, b, n) in enumerate(plan):
        if a / D > 0.97: break
        h = (0.55 + 0.14 * i) % 1.0
        r, g, bb = [int(255 * c) for c in colorsys.hsv_to_rgb(h, 0.65, 1.0)]
        light.append((a / D, (r, g, bb, 6), 0.34))
    light.append((0.985, (255, 205, 150, 110), .30))
    light[0] = (0.0, light[0][1], 0.12)
    return _base([(0, "ondas_luminosas"), (.15, "geometrias_organicas"), (.4, "fractais_lentos"), (.65, "formas_fluidas"), (.85, "particulas_flutuantes"), (1.0, "fim")],
        light, [], [], "none", [(.20, .35, .25, .03), (.35, .65, .40, .05), (.65, .85, .20, .04)])
