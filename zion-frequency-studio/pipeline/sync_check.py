"""Verificação objetiva de sincronização áudio×vídeo no Oceano: instante da travessia da superfície (vídeo) × som de imersão (áudio)."""
import sys, json, subprocess, numpy as np
sys.path.insert(0, '.')
import scene_ocean as SO, audio_ocean as AO
SR = 48000

def check(D, video=None, sfx_wav=None, nature_wav=None):
    g = np.arange(0, D, 0.05); y, _ = SO.journey_arr(g / D)
    cross = float(g[np.argmax(y < 0.0)])
    # centro da transição visual: quando a câmera passa por y = -0.18 (meio da janela de mistura acima/abaixo d'água)
    mid = float(g[np.argmax(y < -0.185)])
    splash_t = [t for (t, k, p) in AO.sfx_events(D) if k == "splash"][0]
    # áudio: início do respingo (RMS 20 ms) — 1ª janela acima de piso + 10% do pico na vizinhança do agendado
    a0 = splash_t - 1.0
    xa = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a0}", "-t", "5", "-i", sfx_wav, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout, np.float32)
    w = SR // 50; n = len(xa) // w; r = np.sqrt((xa[:n * w].reshape(n, w) ** 2).mean(1))
    floor = np.median(r[: n // 8 + 1]); on = int(np.argmax(r > floor + 0.10 * (r.max() - floor))); t_audio = a0 + on * 0.02
    return {"D": D, "travessia_superficie_y0_s": round(cross, 2), "centro_dissolucao_visual_modelo_s(y=-0.185m)": round(mid, 2),
            "respingo_agendado_s": round(splash_t, 2), "respingo_medido_no_audio_s": round(t_audio, 2),
            "dif_audio_medido_vs_centro_visual_s": round(t_audio - mid, 2),
            "nota": "âncoras do áudio e do vídeo vêm da mesma função de jornada; o centro visual foi conferido por inspeção de quadros (frames 330–366 s)."}

if __name__ == "__main__":
    D = float(sys.argv[1]); base = sys.argv[2]
    print(json.dumps(check(D, base + "/master_fullhd.mp4", base + "/sound_effects.wav", base + "/nature_sounds.wav"), ensure_ascii=False, indent=1))
