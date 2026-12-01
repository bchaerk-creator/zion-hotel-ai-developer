"""Gera sensory_timeline.json (modo SIMULAÇÃO) para o futuro Zion Frequency OS, a partir de um perfil por experiência.
Canais: VIDEO, MUSIC, SOUND_EFFECTS, LIGHT_RGBW, WIND, SCENT, VIBRATION.
SEGURANÇA: nenhum comando toca a insuflação/ventilação essencial da Bubble. WIND = ventilador AUXILIAR de brisa."""
import json, os, sys
from zfs_common import fmt_ts, act_edges, ACT_NAMES

CHANNELS = ["VIDEO", "MUSIC", "SOUND_EFFECTS", "LIGHT_RGBW", "WIND", "SCENT", "VIBRATION"]
DEVICES = {
    "VIDEO": "dome_projector_main", "MUSIC": "audio_matrix_stereo", "SOUND_EFFECTS": "audio_matrix_sfx",
    "LIGHT_RGBW": "light_ring_rgbw_ambient", "WIND": "aux_breeze_fan_low_power",
    "SCENT": "scent_diffuser_optional", "VIBRATION": "bass_transducer_optional"}
CAPS = {"WIND": 0.5, "VIBRATION": 0.6, "SCENT": 0.5, "LIGHT_RGBW": 0.8}   # tetos até validação técnica dos equipamentos

PAUSE = {"VIDEO": "HOLD_FRAME", "MUSIC": "PAUSE_FADE_1S", "SOUND_EFFECTS": "PAUSE_FADE_1S", "LIGHT_RGBW": "HOLD_CURRENT",
         "WIND": "RAMP_DOWN_TO_ZERO_3S", "SCENT": "STOP_DIFFUSION_HOLD", "VIBRATION": "RAMP_DOWN_TO_ZERO_2S"}
INTERRUPT = {"VIDEO": "FADE_OUT_5S", "MUSIC": "FADE_OUT_5S", "SOUND_EFFECTS": "FADE_OUT_3S", "LIGHT_RGBW": "FADE_TO_AMBIENT_10S",
             "WIND": "RAMP_DOWN_TO_ZERO_3S", "SCENT": "STOP_DIFFUSION", "VIBRATION": "RAMP_DOWN_TO_ZERO_2S"}
COND = {"VIDEO": "always", "MUSIC": "always", "SOUND_EFFECTS": "always", "LIGHT_RGBW": "always",
        "WIND": "wind_enabled==true && device_validated==true",
        "SCENT": "scent_opt_in==true && device_validated==true",
        "VIBRATION": "vibration_opt_in==true && transducer_validated==true"}

def build(profile, D, exp_name, slug, files):
    events = []
    def add(t, ch, action, intensity=None, duration=0.0, transition=0.0, params=None, note=None):
        cap = CAPS.get(ch)
        if intensity is not None and cap is not None:
            intensity = min(intensity, cap)
        e = {"t": round(float(t), 2), "timecode": fmt_ts(t), "channel": ch, "device": DEVICES[ch], "action": action,
             "intensity": None if intensity is None else round(float(intensity), 3),
             "duration_s": round(float(duration), 2), "transition_s": round(float(transition), 2),
             "params": params or {}, "condition": COND[ch], "on_pause": PAUSE[ch], "on_interrupt": INTERRUPT[ch], "simulate": True}
        if note:
            e["note"] = note
        events.append(e)
    # VIDEO
    add(0, "VIDEO", "PLAY", 1.0, D, 3, {"file": files["video"], "fulldome_file": files.get("dome")})
    for u, name in profile["scenes"]:
        add(u * D, "VIDEO", "SCENE_MARKER", None, 0, 0, {"scene": name})
    # MUSIC
    add(0, "MUSIC", "PLAY", 1.0, D, min(30, D * 0.02 + 2), {"file": files["music"], "stems": files["stems"]})
    if profile["vibration"]:
        add(profile["vibration"][0][0] * D, "MUSIC", "ENABLE_LAYER", 0.6, 0, D * 0.01 + 4, {"layer": "vibroacoustic_optional", "route": "VIBRATION"},
            "camada vibroacústica só roteada se VIBRATION estiver habilitado")
    add(max(D - min(60, D * 0.035) , 0), "MUSIC", "FADE_OUT", 0.0, min(60, D * 0.035), min(60, D * 0.035))
    # SOUND_EFFECTS (marcadores de eventos principais, já embutidos em sound_effects.wav)
    for (t, kind, p) in profile.get("sfx", []):
        if t < 0 or t > D - 1:
            continue
        add(t, "SOUND_EFFECTS", "CUE_MARKER", p.get("g", 0.5), p.get("dur", 0), 0, {"cue": kind, "pan": round(float(p.get("pan", 0.0)), 2)},
            "evento já mixado em sound_effects.wav; marcador p/ futura espacialização multicanal")
    # LIGHT
    L = []
    for kf in profile["light"]:   # mantém ≥ 5 s entre keyframes (sem flashes); o último sempre entra
        if not L or (kf[0] - L[-1][0]) * D >= 5.0:
            L.append(kf)
        elif kf is profile["light"][-1]:
            L[-1] = (L[-1][0], kf[1], kf[2]) if len(L) > 1 else kf
    if len(L) > 1 and (1.0 - L[-1][0]) * D < 5.0:
        L.pop()
    for i, (u, (r, g, b, w), inten) in enumerate(L):  # noqa
        nxt = L[i + 1][0] if i + 1 < len(L) else 1.0
        dur = max((nxt - u) * D, 1)
        add(u * D, "LIGHT_RGBW", "FADE_TO", inten, dur, dur, {"r": r, "g": g, "b": b, "w": w})
    # WIND / SCENT / VIBRATION: lista de (u0,u1,intensidade, transição_u)
    for (u0, u1, inten, tr) in profile["wind"]:
        add(u0 * D, "WIND", "SET_LEVEL", inten, (u1 - u0) * D, tr * D)
        add(u1 * D, "WIND", "SET_LEVEL", 0.0, 0, tr * D)
    for (u0, dur_u, inten) in profile["scent"]:
        add(u0 * D, "SCENT", "DIFFUSE_PULSE", inten, dur_u * D, 5, {"profile": profile["scent_name"]})
    if profile["scent"]:
        add(0.9 * D, "SCENT", "STOP", 0.0, 0, 5, {"purge": "natural_decay_only"}, "encerramento dos aromas (27:00 na sessão de 30 min)")
    for (u0, u1, inten, tr) in profile["vibration"]:
        add(u0 * D, "VIBRATION", "RAMP_TO", inten, (u1 - u0) * D, tr * D, {"waveform": "sine_follow_stem", "band_hz": [30, 80]})
    if profile["vibration"]:
        add(0.9 * D, "VIBRATION", "STOP", 0.0, 0, 20 if D > 600 else 4, {}, "encerramento dos estímulos corporais")
    add(D, "VIDEO", "END", 0.0, 0, 0, {})
    events.sort(key=lambda e: (e["t"], CHANNELS.index(e["channel"])))
    for i, e in enumerate(events):
        e["id"] = f"E{i:04d}"
    ed = act_edges(D)
    acts = [{"name": ACT_NAMES[i], "start_s": round(ed[i], 1), "end_s": round(ed[i + 1], 1), "start": fmt_ts(ed[i]), "end": fmt_ts(ed[i + 1])} for i in range(5)]
    return {
        "schema_version": "1.0", "experience": exp_name, "slug": slug, "duration_s": D, "mode": "SIMULATION",
        "generated_by": "zion-frequency-studio/pipeline/timeline_gen.py",
        "acts": acts, "channels": CHANNELS, "devices": DEVICES,
        "safety": {
            "essential_bubble_air_supply": "FORA DO ESCOPO: esta timeline nunca contém comandos de insuflação/ventilação essencial da Bubble.",
            "simulation_only": "Todos os eventos têm simulate=true até validação dos equipamentos físicos.",
            "intensity_caps_until_validated": CAPS,
            "scent_and_vibration": "opcionais; parâmetros físicos sujeitos à validação técnica; nenhuma promessa de benefício médico.",
            "pause_interrupt": "on_pause/on_interrupt definem o comportamento seguro de cada canal; luz ambiente sempre retorna.",
            "no_strobe": "luz com transições ≥ 4 s; sem flashes."},
        "events": events}

def save(tl, path):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(tl, fh, indent=1, ensure_ascii=False)
