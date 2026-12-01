"""Registro das experiências: onde estão a cena, o áudio, o perfil sensorial e parâmetros de câmera/stills.
Para adicionar uma experiência: criar scene_<x>.py (render_frame), audio_<x>.py (LAYERS/REVERB/WET/GAINS/FILES),
perfil em profiles.py e registrar aqui."""
REG = {
 "ocean_frequency": dict(order=1, scene="scene_ocean", audio="audio_ocean", profile="ocean_profile", hfov=100,
                         still_times_u=[0.055, 0.255, 0.47, 0.48, 0.955], still_names=["amanhecer", "raios_na_agua", "recife_e_cardume", "tartaruga", "por_do_sol"], still_D=1800, reel_range=(6, 36), demo_D=60),

 "forest_frequency": dict(order=2, scene="scene_forest", audio="audio_forest_frequency", profile="forest_frequency_profile", hfov=100, still_times_u=[.03, .15, .35, .6, .9], still_names=["amanhecer", "raios", "cachoeira", "chuva", "por_do_sol"], still_D=1800, reel_range=(6, 36), demo_D=60),
 "universe_frequency": dict(order=3, scene="scene_universe", audio="audio_universe_frequency", profile="universe_frequency_profile", hfov=100, still_times_u=[.06, .2, .45, .55, .8], still_names=["estrelas", "nebulosa", "galaxia", "saturno", "espaco_profundo"], still_D=1800, reel_range=(6, 36), demo_D=60),
 "aurora_frequency": dict(order=4, scene="scene_aurora", audio="audio_aurora_frequency", profile="aurora_frequency_profile", hfov=100, still_times_u=[.05, .25, .5, .62, .85], still_names=["ceu", "aurora_verde", "aurora_azul", "aurora_violeta", "reflexos"], still_D=1800, reel_range=(6, 36), demo_D=60),
 "deep_relax": dict(order=5, scene="scene_deep_relax", audio="audio_deep_relax", profile="deep_relax_profile", hfov=100, still_times_u=[.05, .3, .5, .7, .9], still_names=["nuvens", "horizonte", "ondas", "particulas", "ambar"], still_D=1800, reel_range=(6, 36), demo_D=60),
 "zen_frequency": dict(order=6, scene="scene_zen", audio="audio_zen_frequency", profile="zen_frequency_profile", hfov=100, still_times_u=[.03, .15, .35, .6, .85], still_names=["jardim", "bambu", "lago", "nevoa", "templo"], still_D=1800, reel_range=(6, 36), demo_D=60),
 "amazon_frequency": dict(order=7, scene="scene_amazon", audio="audio_amazon_frequency", profile="amazon_frequency_profile", hfov=100, still_times_u=[.03, .2, .4, .6, .85], still_names=["floresta", "rio", "copa", "chuva", "cachoeira"], still_D=1800, reel_range=(6, 36), demo_D=60),
 "pure_frequency": dict(order=8, scene="scene_pure", audio="audio_pure_frequency", profile="pure_frequency_profile", hfov=100, still_times_u=[.08, .3, .45, .6, .85], still_names=["ondas", "geometrias", "fractal", "fluido", "particulas"], still_D=1800, reel_range=(6, 36), demo_D=60),
}
def get(slug):
    return REG[slug]
