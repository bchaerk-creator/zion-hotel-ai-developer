"""OCEAN FREQUENCY · composição e camadas sonoras (síntese procedural original, sem samples de terceiros)."""
import numpy as np
from zfs_common import SR, smoothstep, act_edges
import audio_synth as A
import scene_ocean as SO

CHORDS = {
    "D":   [38, 50, 57, 64, 66],      # Dmaj9
    "A":   [45, 52, 57, 61, 64],      # Aadd9/…
    "Bm":  [47, 54, 57, 61, 66],      # Bm9
    "G":   [43, 50, 54, 59, 61],      # Gmaj7#11
    "Em":  [40, 52, 59, 62, 66],      # Em9
    "Ds":  [42, 50, 57, 62, 64],      # Dsus2/F#
}
SEQ = ["D", "A", "G", "Bm", "Em", "G", "D", "Ds", "A", "Bm", "G", "D"]
ROOT_VIB = {"D": 36.71, "A": 55.0, "Bm": 61.74, "G": 49.0, "Em": 41.2, "Ds": 36.71}
SCALE = [62, 64, 66, 69, 71, 73, 74, 76, 78, 81]   # D maior pentatônica + extensões

def chord_plan(D):
    P = float(np.clip(D / 24.0, 11.0, 78.0))
    t, i, out = 0.0, 0, []
    rng = np.random.default_rng(77)
    while t < D + P:
        L = P * rng.uniform(0.85, 1.2)
        out.append((t, t + L, SEQ[i % len(SEQ)]))
        t += L; i += 1
    return out

_XC = {}
def crossings(D):
    """Instantes (s) em que a câmera atravessa a superfície, derivados da MESMA jornada do vídeo.
    t_down/t_up = centro da dissolução visual acima↔abaixo d'água (y = -0.185 m, onde wa = 0,5)."""
    if D not in _XC:
        g = np.arange(0, D, 0.05)
        y, _ = SO.journey_arr(g / D)
        i_down = int(np.argmax(y < -0.185))
        i_up = i_down + int(np.argmax(y[i_down:] > -0.185))
        _XC[D] = (float(g[i_down]), float(g[i_up]))
    return _XC[D]

def intensity(u):
    return SO.keyframes([(0, 0.0), (.02, .25), (.1, .55), (.2, .72), (.333, .95), (.5, 1.0), (.667, .92), (.8, .62), (.9, .40), (.97, .22), (1.0, .1)], u)

def bright(u):
    return SO.keyframes([(0, .55), (.1, .6), (.2, .38), (.35, .22), (.5, .18), (.667, .25), (.8, .5), (1, .55)], u)

# ----------------------------------------------------------------- pad
def pad_layer(s0, n, D):
    t = A.tgrid(s0, n)
    out = np.zeros((n, 2), np.float32)
    u = t / D
    I = intensity(u)
    br = bright(u)
    chords = chord_plan(D)
    ov = float(np.clip(D / 90.0, 3.0, 16.0))
    for ci, (a, b, name) in enumerate(chords):
        ta, tb = a - ov / 2, b + ov / 2
        if tb < t[0] or ta > t[-1]:
            continue
        env = np.clip((t - ta) / ov, 0, 1) * np.clip((tb - t) / ov, 0, 1)
        env = env * env * (3 - 2 * env)
        if env.max() <= 0:
            continue
        rng = np.random.default_rng(1000 + ci)
        for ni, m in enumerate(CHORDS[name]):
            f = float(A.midi_hz(m))
            amp_note = 1.0 if ni else 0.7
            for cp, (cents, pl) in enumerate([(-5, 0.78), (0.0, 0.5), (5, 0.22)]):
                fc = f * 2 ** (cents / 1200.0)
                trem = 1 + 0.18 * np.sin(2 * np.pi * rng.uniform(0.05, 0.16) * t + rng.uniform(0, 6.28))
                sig = np.zeros(n)
                for h in range(1, 6):
                    if fc * h > 5200:
                        break
                    ah = (h ** -1.35) * np.exp(-h * (1 - br) * 1.25)
                    ph = ((2 * np.pi * fc * h * t) % (2 * np.pi)) + rng.uniform(0, 6.28)
                    sig += ah * np.sin(ph)
                sig = sig * trem * env
                out[:, 0] += (sig * pl).astype(np.float32) * amp_note * 0.075
                out[:, 1] += (sig * (1 - pl)).astype(np.float32) * amp_note * 0.075
    out *= (0.35 + 0.65 * I)[:, None].astype(np.float32)
    return out

# ----------------------------------------------------------------- piano
def piano_events(D):
    rng = np.random.default_rng(31)
    ev = []
    chords = chord_plan(D)
    edges = act_edges(D)
    for (a, b, name) in chords:
        t = a + rng.uniform(1.0, 4.0)
        tones = [m + 12 * k for m in CHORDS[name][1:] for k in (0, 1) if 60 <= m + 12 * k <= 86]
        idx = int(rng.integers(0, len(SCALE)))
        while t < b - 2:
            act = int(np.searchsorted(edges, t, side="right") - 1)
            act = min(max(act, 0), 4)
            base = [clip_ev(D, 160, 3.5, 11), clip_ev(D, 260, 2.2, 7), clip_ev(D, 330, 1.7, 5.0), clip_ev(D, 220, 2.6, 8), clip_ev(D, 140, 4.0, 13)][act]
            if rng.random() < 0.55:
                m = int(rng.choice(tones))
            else:
                idx = int(np.clip(idx + rng.choice([-2, -1, 1, 2]), 0, len(SCALE) - 1)); m = SCALE[idx]
            vel = float(rng.uniform(0.32, 0.62) * (0.8 + 0.2 * act_weight(act)))
            ev.append((t, m, vel, float(rng.uniform(-0.55, 0.55))))
            if act == 2 and rng.random() < 0.35:  # arpejo curto na contemplação
                for j in range(1, 3):
                    idx2 = int(np.clip(idx + j * rng.choice([1, 2]), 0, len(SCALE) - 1))
                    ev.append((t + j * base * 0.42, SCALE[idx2], vel * 0.85, float(rng.uniform(-0.5, 0.5))))
            if rng.random() < 0.12:
                ev.append((t, int(CHORDS[name][1]), vel * 0.7, -0.15))
            t += base * rng.uniform(0.7, 1.5)
    return ev

def clip_ev(D, div, lo, hi):
    return float(np.clip(D / div, lo, hi))

def act_weight(act):
    return [0.5, 0.75, 1.0, 0.7, 0.4][act]

def piano_layer(s0, n, D):
    out = np.zeros((n, 2), np.float32)
    for (t, m, vel, pan) in piano_events(D):
        st = int(t * SR)
        if st + 9 * SR < s0 or st > s0 + n:
            continue
        u = t / D
        A.add_at(out, s0, A.piano_note(m, vel), st, gain=0.55 * (0.5 + 0.5 * float(intensity(u))), pan=pan)
    return out

def instrumental_layer(s0, n, D):
    return pad_layer(s0, n, D) + piano_layer(s0, n, D)

# ----------------------------------------------------------------- atmosfera
def atmosphere_layer(s0, n, D):
    t = A.tgrid(s0, n)
    u = t / D
    y, sun = SO.journey_arr(u)
    I = intensity(u)
    out = np.zeros((n, 2), np.float32)
    # 1) brilho em alturas de acorde (sinos longos de seno, batimentos lentos)
    plan = chord_plan(D)
    ov = float(np.clip(D / 70.0, 4.0, 20.0))
    for ci, (a, b, name) in enumerate(plan):
        ta, tb = a - ov / 2, b + ov / 2
        if tb < t[0] or ta > t[-1]:
            continue
        env = np.clip((t - ta) / ov, 0, 1) * np.clip((tb - t) / ov, 0, 1)
        env = env * env * (3 - 2 * env)
        rng = np.random.default_rng(2000 + ci)
        for m in CHORDS[name][2:]:
            for k, (cents, pl) in enumerate([(-7, .8), (7, .2)]):
                f = float(A.midi_hz(m + 24)) * 2 ** (cents / 1200)
                ph = ((2 * np.pi * f * t) % (2 * np.pi)) + rng.uniform(0, 6.28)
                lfo = 0.5 + 0.5 * np.sin(2 * np.pi * rng.uniform(0.02, 0.07) * t + rng.uniform(0, 6.28))
                sg = np.sin(ph) * env * lfo * 0.020
                out[:, 0] += (sg * pl).astype(np.float32); out[:, 1] += (sg * (1 - pl)).astype(np.float32)
    # 2) "ar": ruído de banda larga muito suave, mais brilhante acima d'água, mais escuro submerso
    above = smoothstep(-0.5, 0.4, y)
    def shape(tc):
        yy, _ = SO.journey_arr(tc / D)
        ab = float(smoothstep(-0.5, 0.4, yy))
        return A.bp(250 + 900 * ab, 2200 + 3800 * ab, 2) + 1e-9
    nz = A.stereo_noise(s0, n, shape, seed=91)
    lfo = 0.55 + 0.45 * np.sin(2 * np.pi * t / 29.0 + 1.0)
    out += nz * (lfo * (0.014 + 0.012 * above) * (0.4 + 0.6 * I))[:, None].astype(np.float32)
    # 3) textura aquática: faixa 120–600 Hz com ondulação lenta, só submerso
    under = smoothstep(0.2, -1.5, y)
    def shape2(tc):
        return A.bp(110, 650, 2) + 1e-9
    nz2 = A.stereo_noise(s0, n, shape2, seed=92)
    lfo2 = 0.5 + 0.5 * np.sin(2 * np.pi * t / 17.0 + 0.4) * np.sin(2 * np.pi * t / 41.0)
    out += nz2 * (under * lfo2 * 0.05)[:, None].astype(np.float32)
    return out

# ----------------------------------------------------------------- natureza
def wave_times(D):
    rng = np.random.default_rng(55)
    t, out = 3.0, []
    while t < D + 20:
        out.append(t); t += float(rng.uniform(8.5, 13.5))
    return np.array(out)

def wave_env(tt, wt):
    e = np.zeros_like(tt)
    for w in wt:
        x = tt - w
        m = x >= 0
        if m.any():
            xx = x[m]
            e[m] += (1 - np.exp(-xx / 2.2)) * np.exp(-xx / 4.6)
    return np.clip(e / 0.42, 0, 1.5)

def nature_layer(s0, n, D):
    t = A.tgrid(s0, n)
    u = t / D
    y, sun = SO.journey_arr(u)
    wt = wave_times(D)
    surf_amp = 0.10 + 0.90 * smoothstep(-4.0, -0.1, y)
    def shape(tc):
        yy, _ = SO.journey_arr(tc / D)
        c = 0.04 + 0.96 * float(smoothstep(-0.85, -0.05, yy))
        e = float(np.clip(wave_env(np.array([tc]), wt)[0], 0, 1.2))
        return A.lp((350 + 5200 * e) * c + 60, 2) * A.hp(70, 2) + 1e-9
    surf = A.stereo_noise(s0, n, shape, seed=101)
    swell = wave_env(t, wt)
    surf *= (surf_amp * (0.16 + 0.84 * swell) * 0.55)[:, None].astype(np.float32)
    # brisa (vento suave) acima d'água
    def shape_w(tc):
        return A.bp(160, 900, 2) + 1e-9
    wind = A.stereo_noise(s0, n, shape_w, seed=102)
    wl = 0.5 + 0.5 * np.sin(2 * np.pi * t / 37.0 + 2.0)
    wind *= (smoothstep(-0.3, 0.6, y) * (0.04 + 0.05 * wl))[:, None].astype(np.float32)
    # submerso: leito de ruído escuro + "movimento d'água"
    under = smoothstep(-0.05, -1.2, y)
    depth = np.maximum(-y, 0)
    def shape_u(tc):
        yy, _ = SO.journey_arr(tc / D)
        d = max(0.0, -float(yy))
        return A.lp(520 * np.exp(-d * 0.028) + 90, 2) * A.hp(35, 2) + 1e-9
    ub = A.stereo_noise(s0, n, shape_u, seed=103)
    cur = 0.6 + 0.4 * np.sin(2 * np.pi * t / 23.0) * np.sin(2 * np.pi * t / 9.7 + 1.3)
    ub *= (under * cur * 0.26)[:, None].astype(np.float32)
    def shape_m(tc):
        return A.bp(300, 1300, 2) + 1e-9
    mv = A.stereo_noise(s0, n, shape_m, seed=104)
    mvl = np.clip(0.5 + 0.5 * np.sin(2 * np.pi * t / 13.0 + 0.7) * np.sin(2 * np.pi * t / 5.3), 0, 1) ** 2
    mv *= (under * mvl * np.exp(-depth * 0.02) * 0.11)[:, None].astype(np.float32)
    return (surf + wind + ub + mv) * 0.14

# ----------------------------------------------------------------- efeitos
def sfx_events(D):
    ev = []     # (t, tipo, params)
    rng = np.random.default_rng(404)
    tdive = crossings(D)[0]
    ev.append((tdive - 0.4, "splash", {}))
    for i in range(22):
        ev.append((tdive + 0.5 + i * 0.28 + rng.uniform(0, 0.3), "bubble", {"f0": float(rng.uniform(380, 1100)), "pan": float(rng.uniform(-0.7, 0.7)), "g": float(rng.uniform(0.25, 0.6))}))
    # bolhas esparsas submersas
    t = D * 0.26
    gap = float(np.clip(D / 95.0, 5, 18))
    while t < D * 0.76:
        k = int(rng.integers(3, 9))
        f0 = float(rng.uniform(420, 900)); pan = float(rng.uniform(-0.8, 0.8))
        for j in range(k):
            ev.append((t + j * rng.uniform(0.12, 0.3), "bubble", {"f0": f0 * (1 + rng.uniform(-.2, .2)), "pan": pan + rng.uniform(-.1, .1), "g": float(rng.uniform(0.15, 0.4))}))
        t += gap * rng.uniform(0.6, 1.6)
    # sinos suaves nas transições de ato
    for fu, m in [(0.012, 62), (0.1, 69), (0.333, 66), (0.667, 62), (0.9, 69), (0.985, 62)]:
        ev.append((fu * D, "bell", {"m": m, "g": 0.35, "pan": 0.0}))
    # retorno à superfície
    tb = crossings(D)[1]
    ev.append((tb - 0.4, "swish_up", {}))
    for i in range(14):
        ev.append((tb + 0.2 + i * 0.25 + rng.uniform(0, .2), "bubble", {"f0": float(rng.uniform(500, 1200)), "pan": float(rng.uniform(-.6, .6)), "g": 0.3}))
    # fauna sincronizada com o vídeo
    for e in SO.fauna_schedule(D):
        c = e["t0"] + e["dur"] * 0.5
        r = np.random.default_rng(e["seed"])
        if e["kind"] == "whale":
            side = r.choice([-1, 1])
            for j, fr in enumerate([0.22, 0.5, 0.78]):
                ev.append((e["t0"] + e["dur"] * fr, "whale", {"pan": float(side * 0.55), "seed": j, "g": 0.55}))
        elif e["kind"] == "turtle":
            ev.append((c - 3, "swoosh", {"pan": float(r.choice([-1, 1]) * 0.45)}))
        elif e["kind"] == "school" and r.random() < 0.6:
            for j in range(3):
                ev.append((c - 4 + j * 2.3, "bell", {"m": int([74, 76, 81][j]), "g": 0.12, "pan": float(r.uniform(-.6, .6))}))
    return ev

def sfx_layer(s0, n, D):
    out = np.zeros((n, 2), np.float32)
    for (t, kind, p) in sfx_events(D):
        st = int(t * SR)
        if st > s0 + n or st + 14 * SR < s0:
            continue
        if kind == "bubble":
            A.add_at(out, s0, A.bubble(p["f0"], seed=int(t * 10)), st, gain=p["g"] * 0.5, pan=p["pan"])
        elif kind == "splash":
            A.add_at(out, s0, A.swish(3.6, 250, 3200, 17), st, gain=0.35, pan=0.0)
        elif kind == "swish_up":
            A.add_at(out, s0, A.swish(3.2, 300, 3500, 19), st, gain=0.28, pan=0.0)
        elif kind == "bell":
            A.add_at(out, s0, A.bell_note(p["m"]), st, gain=p["g"], pan=p["pan"])
        elif kind == "whale":
            r = np.random.default_rng(p["seed"] + 9)
            w = A.whale_call(float(r.uniform(85, 130)), float(r.uniform(190, 280)), float(r.uniform(5.5, 8.5)), seed=p["seed"])
            A.add_at(out, s0, w, st, gain=p["g"], pan=p["pan"])
        elif kind == "swoosh":
            A.add_at(out, s0, A.swish(6.5, 90, 520, int(t)), st, gain=0.22, pan=p["pan"])
    return out

# ----------------------------------------------------------------- vibroacústica (opcional)
def vibro_layer(s0, n, D):
    t = A.tgrid(s0, n)
    u = t / D
    gate = smoothstep(0.20, 0.27, u) * (1 - smoothstep(0.80, 0.88, u))
    gate *= (0.55 + 0.45 * np.clip(SO.keyframes([(0.2, 0.3), (0.35, 0.9), (0.5, 1.0), (0.667, 0.85), (0.8, 0.3)], u), 0, 1))
    out = np.zeros(n)
    plan = chord_plan(D)
    ov = float(np.clip(D / 40.0, 4, 24))
    breath = 0.5 + 0.5 * np.sin(2 * np.pi * t / 10.0 - 1.57) ** 2 * 0 + 0.5 * np.sin(2 * np.pi * t / 10.0 - 1.57)
    breath = 0.35 + 0.65 * breath          # respiração confortável ≈ 6 ciclos/min
    for ci, (a, b, name) in enumerate(plan):
        ta, tb = a - ov / 2, b + ov / 2
        if tb < t[0] or ta > t[-1]:
            continue
        env = np.clip((t - ta) / ov, 0, 1) * np.clip((tb - t) / ov, 0, 1)
        env = env * env * (3 - 2 * env)
        f = ROOT_VIB[name]
        ph = (2 * np.pi * f * t) % (2 * np.pi)
        out += env * (np.sin(ph) + 0.35 * np.sin(2 * ((2 * np.pi * f * t) % (2 * np.pi)) + 0.4))
    out *= gate * breath * 0.16
    return np.stack([out, out], 1).astype(np.float32)

LAYERS = {"instrumental": instrumental_layer, "atmosphere": atmosphere_layer, "nature": nature_layer,
          "sfx": sfx_layer, "vibro": vibro_layer}
REVERB = {"instrumental": dict(rt60=5.2, predelay=0.025, damp=5200, seed=5),
          "atmosphere": dict(rt60=6.5, predelay=0.03, damp=4500, seed=6),
          "sfx": dict(rt60=4.2, predelay=0.02, damp=4800, seed=7),
          "nature": dict(rt60=2.2, predelay=0.012, damp=6000, seed=8)}
DRY = {"instrumental": 0.9, "atmosphere": 0.7, "sfx": 0.8, "nature": 1.0}
WET = {"instrumental": 0.55, "atmosphere": 0.75, "sfx": 0.9, "nature": 0.18}
GAINS = {"instrumental": 1.0, "atmosphere": 0.55, "nature": 0.85, "sfx": 0.75, "vibro": 0.35}
FILES = {"master": "music_master", "instrumental": "music_instrumental", "atmosphere": "music_atmosphere",
         "nature": "nature_sounds", "sfx": "sound_effects", "vibro": "vibroacoustic_optional"}
