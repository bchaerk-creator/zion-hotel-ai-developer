"""Motor de áudio parametrizado por configuração (cfg) para as experiências não-oceânicas.
Mesma arquitetura do Ocean: pad aditivo + instrumento melódico + atmosfera + natureza + efeitos + vibroacústica."""
import numpy as np
from zfs_common import SR, smoothstep, keyframes, act_edges
import audio_synth as A

def chord_plan(D, cfg):
    P = float(np.clip(D / 24.0, 11.0, cfg.get("chord_max", 78.0)))
    t, i, out = 0.0, 0, []
    rng = np.random.default_rng(cfg.get("seed", 7))
    seq = cfg["seq"]
    while t < D + P:
        L = P * rng.uniform(0.85, 1.2)
        out.append((t, t + L, seq[i % len(seq)]))
        t += L; i += 1
    return out

# ---------------------------------------------------------------- instrumentos extras
_INS = {}
def flute_note(m, dur=7.0):
    key = ("fl", int(m))
    if key in _INS: return _INS[key]
    n = int(dur * SR); t = np.arange(n) / SR; f0 = float(A.midi_hz(m))
    rng = np.random.default_rng(int(m))
    vib = 1 + 0.004 * np.sin(2 * np.pi * 4.8 * t) * np.clip(t / 1.2, 0, 1)
    ph = 2 * np.pi * np.cumsum(f0 * vib) / SR
    w = np.sin(ph) + 0.28 * np.sin(2 * ph) + 0.10 * np.sin(3 * ph)
    noise = rng.standard_normal(n); X = np.fft.rfft(noise); fr = np.fft.rfftfreq(n, 1 / SR)
    X *= np.exp(-((fr - f0 * 2.0) / (f0 * 1.2)) ** 2); breath = np.fft.irfft(X, n=n); breath /= np.abs(breath).max() + 1e-9
    env = np.clip(t / 0.45, 0, 1) ** 1.5 * np.exp(-t / (dur * 0.38)) * np.clip((dur - t) / 0.8, 0, 1)
    out = (w * 0.5 + breath * 0.10 * np.clip(t / 0.2, 0, 1)) * env
    _INS[key] = (out * 0.5 / (np.abs(out).max() + 1e-9)).astype(np.float32); return _INS[key]

def pluck_note(m, dur=6.0):
    key = ("pl", int(m))
    if key in _INS: return _INS[key]
    n = int(dur * SR); t = np.arange(n) / SR; f0 = float(A.midi_hz(m))
    w = np.zeros(n)
    for r, a, tau in [(1.0, 1.0, 2.6), (2.0, .25, 1.2), (5.4, .18, 0.35), (8.9, .05, 0.2)]:
        if f0 * r < 8000: w += a * np.exp(-t / tau) * np.sin(2 * np.pi * f0 * r * t)
    w *= np.clip(t / 0.004, 0, 1) * np.clip((dur - t) / 0.6, 0, 1)
    _INS[key] = (w * 0.5 / (np.abs(w).max() + 1e-9)).astype(np.float32); return _INS[key]

def string_note(m, dur=12.0):
    key = ("st", int(m))
    if key in _INS: return _INS[key]
    n = int(dur * SR); t = np.arange(n) / SR; f0 = float(A.midi_hz(m)); rng = np.random.default_rng(int(m) + 5)
    w = np.zeros(n)
    for cents in (-6, 0, 6):
        fc = f0 * 2 ** (cents / 1200); vib = 1 + 0.003 * np.sin(2 * np.pi * 5.1 * t + rng.uniform(0, 6))
        ph = 2 * np.pi * np.cumsum(fc * vib) / SR
        for h in range(1, 8):
            if fc * h < 6000: w += (h ** -1.2) * np.sin(h * ph + rng.uniform(0, 6)) / 3
    env = np.clip(t / 3.0, 0, 1) ** 2 * np.clip((dur - t) / 4.0, 0, 1)
    out = w * env
    _INS[key] = (out * 0.5 / (np.abs(out).max() + 1e-9)).astype(np.float32); return _INS[key]

def drum_soft(f=88.0, dur=0.7):
    n = int(dur * SR); t = np.arange(n) / SR
    fr = f * (1 + 0.6 * np.exp(-t / 0.04))
    w = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t / 0.16) * np.clip(t / 0.006, 0, 1)
    return (w * 0.6).astype(np.float32)

def bird(f0, f1, dur, seed):
    n = int(dur * SR); t = np.arange(n) / SR; u = t / dur
    f = f0 + (f1 - f0) * u + 180 * np.sin(2 * np.pi * (9 + seed % 5) * t) * (1 - u)
    ph = 2 * np.pi * np.cumsum(f) / SR
    w = np.sin(ph) + 0.25 * np.sin(2 * ph)
    return (w * np.sin(np.pi * u) ** 1.5 * 0.35).astype(np.float32)

def get_instr(kind, m, vel):
    if kind == "piano": return A.piano_note(m, vel), 0.55
    if kind == "flute": return flute_note(m), 0.50
    if kind == "pluck": return pluck_note(m), 0.60
    if kind == "strings": return string_note(m), 0.45
    if kind == "bell": return A.bell_note(m), 0.55
    return A.piano_note(m, vel), 0.55

def build(cfg):
    CH = cfg["chords"]; SCALE = cfg["scale"]; IKF = cfg["intensity"]; BKF = cfg["bright"]
    def I_(u): return keyframes(IKF, u)
    def B_(u): return keyframes(BKF, u)

    def pad_layer(s0, n, D):
        t = A.tgrid(s0, n); out = np.zeros((n, 2), np.float32); u = t / D; I = I_(u); br = B_(u)
        ov = float(np.clip(D / 90.0, 3.0, 16.0))
        for ci, (a, b, name) in enumerate(chord_plan(D, cfg)):
            ta, tb = a - ov / 2, b + ov / 2
            if tb < t[0] or ta > t[-1]: continue
            env = np.clip((t - ta) / ov, 0, 1) * np.clip((tb - t) / ov, 0, 1); env = env * env * (3 - 2 * env)
            rng = np.random.default_rng(1000 + ci)
            for ni, m in enumerate(CH[name]):
                f = float(A.midi_hz(m)); amp_note = 1.0 if ni else 0.7
                for cents, pl in [(-5, 0.78), (0.0, 0.5), (5, 0.22)]:
                    fc = f * 2 ** (cents / 1200.0)
                    trem = 1 + 0.18 * np.sin(2 * np.pi * rng.uniform(0.05, 0.16) * t + rng.uniform(0, 6.28))
                    sig = np.zeros(n)
                    for h in range(1, 6):
                        if fc * h > 5200: break
                        sig += (h ** -1.35) * np.exp(-h * (1 - br) * 1.25) * np.sin(((2 * np.pi * fc * h * t) % (2 * np.pi)) + rng.uniform(0, 6.28))
                    sig = sig * trem * env
                    out[:, 0] += (sig * pl).astype(np.float32) * amp_note * 0.075
                    out[:, 1] += (sig * (1 - pl)).astype(np.float32) * amp_note * 0.075
        out *= (0.35 + 0.65 * I)[:, None].astype(np.float32)
        if cfg.get('breath'):
            out *= (0.86 + 0.14 * (0.5 - 0.5 * np.cos(2 * np.pi * t / 10.0)))[:, None].astype(np.float32)
        return out

    def mel_events(D):
        rng = np.random.default_rng(cfg.get("seed", 7) + 31); ev = []; edges = act_edges(D)
        sp = cfg.get("spacing", [(160, 3.5, 11), (260, 2.2, 7), (330, 1.7, 5.0), (220, 2.6, 8), (140, 4.0, 13)])
        for (a, b, name) in chord_plan(D, cfg):
            t = a + rng.uniform(1.0, 4.0)
            tones = [m + 12 * k for m in CH[name][1:] for k in (0, 1) if cfg.get("lo", 58) <= m + 12 * k <= cfg.get("hi", 86)]
            idx = int(rng.integers(0, len(SCALE)))
            while t < b - 2:
                act = int(min(max(np.searchsorted(edges, t, side="right") - 1, 0), 4))
                div, lo, hi = sp[act]; base = float(np.clip(D / div, lo, hi))
                if rng.random() < 0.55 and tones: m = int(rng.choice(tones))
                else:
                    idx = int(np.clip(idx + rng.choice([-2, -1, 1, 2]), 0, len(SCALE) - 1)); m = SCALE[idx]
                vel = float(rng.uniform(0.32, 0.62) * (0.8 + 0.2 * [0.5, 0.75, 1.0, 0.7, 0.4][act]))
                ev.append((t, m, vel, float(rng.uniform(-0.55, 0.55))))
                if act == 2 and rng.random() < 0.35:
                    for j in range(1, 3):
                        i2 = int(np.clip(idx + j * rng.choice([1, 2]), 0, len(SCALE) - 1)); ev.append((t + j * base * 0.42, SCALE[i2], vel * 0.85, float(rng.uniform(-0.5, 0.5))))
                t += base * rng.uniform(0.7, 1.5)
        return ev

    def melody_layer(s0, n, D):
        out = np.zeros((n, 2), np.float32); kind = cfg.get("instrument", "piano")
        for (t, m, vel, pan) in mel_events(D):
            st = int(t * SR); w, g = get_instr(kind, m, vel)
            if st + len(w) < s0 or st > s0 + n: continue
            A.add_at(out, s0, w, st, gain=g * (0.5 + 0.5 * float(I_(t / D))), pan=pan)
        # percussão orgânica extremamente suave (opcional)
        if cfg.get("perc"):
            pr = cfg["perc"]; rng = np.random.default_rng(88); t = 2.0
            while t < D:
                st = int(t * SR)
                if s0 - SR < st < s0 + n:
                    g = pr["gain"] * float(I_(t / D)) * float(smoothstep(pr["u0"], pr["u0"] + 0.05, t / D) * (1 - smoothstep(pr["u1"] - 0.05, pr["u1"], t / D)))
                    A.add_at(out, s0, drum_soft(float(rng.choice(pr["f"]))), st, gain=g, pan=float(rng.uniform(-.5, .5)))
                t += pr["period"] * float(rng.choice([1.0, 1.0, 1.5, 0.5]))
        return out

    def instrumental_layer(s0, n, D):
        return pad_layer(s0, n, D) + melody_layer(s0, n, D)

    def atmosphere_layer(s0, n, D):
        t = A.tgrid(s0, n); u = t / D; I = I_(u); out = np.zeros((n, 2), np.float32)
        ov = float(np.clip(D / 70.0, 4.0, 20.0))
        for ci, (a, b, name) in enumerate(chord_plan(D, cfg)):
            ta, tb = a - ov / 2, b + ov / 2
            if tb < t[0] or ta > t[-1]: continue
            env = np.clip((t - ta) / ov, 0, 1) * np.clip((tb - t) / ov, 0, 1); env = env * env * (3 - 2 * env)
            rng = np.random.default_rng(2000 + ci)
            for m in CH[name][2:]:
                for cents, pl in [(-7, .8), (7, .2)]:
                    f = float(A.midi_hz(m + cfg.get("shimmer_oct", 24))) * 2 ** (cents / 1200)
                    lfo = 0.5 + 0.5 * np.sin(2 * np.pi * rng.uniform(0.02, 0.07) * t + rng.uniform(0, 6.28))
                    sg = np.sin(((2 * np.pi * f * t) % (2 * np.pi)) + rng.uniform(0, 6.28)) * env * lfo * cfg.get("shimmer_gain", 0.022)
                    out[:, 0] += (sg * pl).astype(np.float32); out[:, 1] += (sg * (1 - pl)).astype(np.float32)
        lo, hi = cfg.get("air_band", (250, 3000))
        nz = A.stereo_noise(s0, n, lambda tc: A.bp(lo, hi, 2) + 1e-9, seed=91)
        out += nz * ((0.55 + 0.45 * np.sin(2 * np.pi * t / 29.0 + 1.0)) * cfg.get("air_gain", 0.02) * (0.4 + 0.6 * I))[:, None].astype(np.float32)
        return out

    def nature_layer(s0, n, D):
        t = A.tgrid(s0, n); u = t / D; out = np.zeros((n, 2), np.float32)
        for k, spec in enumerate(cfg.get("nature", [])):
            kind = spec["kind"]; gate = keyframes(spec["gate"], u) * spec["gain"]
            if kind == "wind":
                nz = A.stereo_noise(s0, n, lambda tc: A.bp(120, 900, 2) + 1e-9, seed=300 + k)
                out += nz * (gate * (0.5 + 0.5 * np.sin(2 * np.pi * t / 37.0 + k)))[:, None].astype(np.float32)
            elif kind == "leaves":
                nz = A.stereo_noise(s0, n, lambda tc: A.bp(1500, 7000, 2) + 1e-9, seed=310 + k)
                am = 0.5 + 0.5 * np.sin(2 * np.pi * t / 11.0 + k) * np.sin(2 * np.pi * t / 4.3)
                out += nz * (gate * np.clip(am, 0, 1) ** 2)[:, None].astype(np.float32)
            elif kind == "water":
                nz = A.stereo_noise(s0, n, lambda tc: A.bp(250, spec.get("hi", 5500), 2) + 1e-9, seed=320 + k)
                am = 0.75 + 0.25 * np.sin(2 * np.pi * t / 3.1 + k) * np.sin(2 * np.pi * t / 7.3)
                out += nz * (gate * am)[:, None].astype(np.float32)
            elif kind == "rain":
                nz = A.stereo_noise(s0, n, lambda tc: A.hp(1400, 2) * A.lp(9000, 2) + 1e-9, seed=330 + k)
                am = 0.7 + 0.3 * np.sin(2 * np.pi * t / 19.0 + k) * np.sin(2 * np.pi * t / 6.1)
                out += nz * (gate * am)[:, None].astype(np.float32)
            elif kind == "insects":
                nz = A.stereo_noise(s0, n, lambda tc: A.bp(3000, 4600, 3) + 1e-9, seed=340 + k)
                am = np.clip(np.sin(2 * np.pi * 7.5 * t) , 0, 1) * (0.5 + 0.5 * np.sin(2 * np.pi * t / 13.0 + k))
                out += nz * (gate * am)[:, None].astype(np.float32)
            elif kind == "birds":
                rng = np.random.default_rng(350 + k); tt = rng.uniform(1, 6)
                while tt < D:
                    st = int(tt * SR)
                    if s0 - 2 * SR < st < s0 + n:
                        g = float(keyframes(spec["gate"], tt / D)) * spec["gain"] * 4.0
                        if g > 0.01:
                            f0 = float(rng.uniform(2100, 3600)); w = bird(f0, f0 * float(rng.uniform(0.7, 1.4)), float(rng.uniform(0.12, 0.35)), int(tt))
                            for j in range(int(rng.integers(1, 4))):
                                A.add_at(out, s0, w, st + int(j * 0.3 * SR), gain=g * 0.5 / (1 + j * 0.4), pan=float(rng.uniform(-0.8, 0.8)))
                    tt += float(rng.uniform(*spec.get("gap", (4.0, 14.0))))
        return out * 0.14

    def sfx_layer(s0, n, D):
        out = np.zeros((n, 2), np.float32); rng = np.random.default_rng(404)
        for fu in cfg.get("bell_us", [0.012, 0.1, 0.333, 0.667, 0.9, 0.985]):
            st = int(fu * D * SR)
            if s0 - 12 * SR < st < s0 + n: A.add_at(out, s0, A.bell_note(cfg.get("bell_notes", [62, 69])[int(fu * 7) % len(cfg.get("bell_notes", [62, 69]))]), st, gain=0.33, pan=0.0)
        for ev in cfg.get("chimes", []):
            t = ev["u0"] * D; gap = float(np.clip(D / ev["div"], ev["lo"], ev["hi"]))
            while t < ev["u1"] * D:
                st = int(t * SR)
                if s0 - 12 * SR < st < s0 + n:
                    A.add_at(out, s0, A.bell_note(int(rng.choice(ev["notes"]))), st, gain=ev["g"], pan=float(rng.uniform(-.7, .7)))
                else: rng.choice(ev["notes"]); rng.uniform(-.7, .7)
                t += gap * float(rng.uniform(0.6, 1.5))
        for ev in cfg.get("droplets", []):  # gotas / bolhas suaves
            t = ev["u0"] * D
            while t < ev["u1"] * D:
                st = int(t * SR); f0 = float(rng.uniform(700, 1500)); pan = float(rng.uniform(-.8, .8))
                if s0 - SR < st < s0 + n: A.add_at(out, s0, A.bubble(f0), st, gain=ev["g"], pan=pan)
                t += float(rng.uniform(*ev["gap"]))
        return out

    def vibro_layer(s0, n, D):
        t = A.tgrid(s0, n); u = t / D; vb = cfg["vibro"]
        gate = keyframes(vb["gate"], u); out = np.zeros(n)
        ov = float(np.clip(D / 40.0, 4, 24))
        breath = 0.35 + 0.65 * (0.5 + 0.5 * np.sin(2 * np.pi * t / 10.0 - 1.57))
        for ci, (a, b, name) in enumerate(chord_plan(D, cfg)):
            ta, tb = a - ov / 2, b + ov / 2
            if tb < t[0] or ta > t[-1]: continue
            env = np.clip((t - ta) / ov, 0, 1) * np.clip((tb - t) / ov, 0, 1); env = env * env * (3 - 2 * env)
            f = vb["roots"].get(name, 41.2)
            out += env * (np.sin((2 * np.pi * f * t) % (2 * np.pi)) + 0.35 * np.sin(2 * ((2 * np.pi * f * t) % (2 * np.pi)) + 0.4))
        out *= gate * breath * 0.16
        return np.stack([out, out], 1).astype(np.float32)

    return dict(LAYERS={"instrumental": instrumental_layer, "atmosphere": atmosphere_layer, "nature": nature_layer, "sfx": sfx_layer, "vibro": vibro_layer},
                REVERB=cfg.get("reverb", {"instrumental": dict(rt60=5.2, predelay=0.025, damp=5200, seed=5), "atmosphere": dict(rt60=6.5, predelay=0.03, damp=4500, seed=6),
                                          "sfx": dict(rt60=4.2, predelay=0.02, damp=4800, seed=7), "nature": dict(rt60=2.2, predelay=0.012, damp=6000, seed=8)}),
                DRY={"instrumental": 0.9, "atmosphere": 0.7, "sfx": 0.8, "nature": 1.0}, WET=cfg.get("wet", {"instrumental": 0.55, "atmosphere": 0.75, "sfx": 0.9, "nature": 0.18}),
                GAINS=cfg.get("gains", {"instrumental": 1.0, "atmosphere": 0.55, "nature": 0.85, "sfx": 0.75, "vibro": 0.35}),
                FILES={"master": "music_master", "instrumental": "music_instrumental", "atmosphere": "music_atmosphere", "nature": "nature_sounds", "sfx": "sound_effects", "vibro": "vibroacoustic_optional"},
                chord_plan=lambda D: chord_plan(D, cfg))

# ---------------------------------------------------------------- acordes comuns
C = {"D": [38, 50, 57, 64, 66], "A": [45, 52, 57, 61, 64], "Bm": [47, 54, 57, 61, 66], "G": [43, 50, 54, 59, 61], "Em": [40, 52, 59, 62, 66], "Ds": [42, 50, 57, 62, 64],
     "Am": [45, 52, 57, 60, 64], "F": [41, 53, 57, 60, 64], "C": [48, 55, 59, 64, 67], "Dm": [38, 50, 57, 60, 65], "E": [40, 47, 56, 59, 64],
     "Fs": [42, 49, 54, 58, 61], "Cs": [37, 49, 56, 60, 63], "Gm": [43, 50, 55, 58, 62], "Bb": [46, 53, 58, 62, 65],
     "Dpent": [38, 50, 57, 62, 64], "Apent": [45, 52, 57, 59, 64], "Epent": [40, 52, 59, 61, 66]}
ROOTS = {"D": 36.71, "A": 55.0, "Bm": 61.74, "G": 49.0, "Em": 41.2, "Ds": 36.71, "Am": 55.0, "F": 43.65, "C": 32.7, "Dm": 36.71, "E": 41.2, "Fs": 46.25, "Cs": 34.65, "Gm": 49.0, "Bb": 58.27, "Dpent": 36.71, "Apent": 55.0, "Epent": 41.2}
