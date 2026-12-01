"""ZION FREQUENCY STUDIO · constantes e utilitários comuns."""
import os, json, math
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXP = os.path.join(ROOT, "experiences")
LIB = os.path.join(ROOT, "shared_library")
SR = 48000

# Paleta Zion (CLAUDE.md §2)
PALETTE = {"preto": "#040605", "musgo": "#1B2117", "creme": "#FEF5F0",
           "areia": "#DED6BF", "terra": "#8B714E", "dourado": "#C9B37E"}

# Cinco atos (fração da duração total; 30 min = 0-3-10-20-27-30)
ACT_EDGES_MIN_30 = [0, 3, 10, 20, 27, 30]
ACT_NAMES = ["ACOLHIMENTO", "IMERSÃO", "CONTEMPLAÇÃO", "RECONEXÃO", "RETORNO"]

def act_edges(duration_s):
    return [e / 30.0 * duration_s for e in ACT_EDGES_MIN_30]

def smoothstep(a, b, x):
    t = np.clip((np.asarray(x, dtype=np.float64) - a) / (b - a), 0.0, 1.0)
    return t * t * (3 - 2 * t)

def lerp(a, b, t):
    return a + (b - a) * t

def keyframes(points, u):
    """Interpolação suave (smoothstep) entre keyframes [(u, valor), ...]. u escalar ou array."""
    xs = np.array([p[0] for p in points], dtype=np.float64)
    ys = np.array([p[1] for p in points], dtype=np.float64)
    u = np.asarray(u, dtype=np.float64)
    i = np.clip(np.searchsorted(xs, u, side="right") - 1, 0, len(xs) - 2)
    t = np.clip((u - xs[i]) / (xs[i + 1] - xs[i]), 0, 1)
    t = t * t * (3 - 2 * t)
    return ys[i] + (ys[i + 1] - ys[i]) * t

def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))

def fmt_ts(sec):
    sec = int(round(sec))
    return f"{sec // 60:02d}:{sec % 60:02d}"

def exp_dir(slug):
    d = os.path.join(EXP, slug)
    os.makedirs(d, exist_ok=True)
    return d
