"""Primitivas de síntese sonora procedural (NumPy). Tudo determinístico (seed) e calculável por trecho,
para renderizar em paralelo. 48 kHz, estéreo float32."""
import numpy as np, os, subprocess
from zfs_common import SR

HOP = 1 << 16
SEG = 2 * HOP
_FREQS = np.fft.rfftfreq(SEG, 1.0 / SR)

# ----------------------------------------------------------------- ruído colorido com forma espectral variável no tempo
def lp(fc, order=2):
    return 1.0 / np.sqrt(1.0 + (_FREQS / max(fc, 20.0)) ** (2 * order))

def hp(fc, order=2):
    r = (_FREQS / max(fc, 5.0)) ** (2 * order)
    return np.sqrt(r / (1.0 + r))

def bp(lo, hi, order=2):
    return lp(hi, order) * hp(lo, order)

def colored_noise(s0, n, shape_fn, seed, ch):
    """Ruído estéreo-decorrelacionado por canal; shape_fn(tc_seconds) -> ganho por bin (normalizado a rms 1)."""
    out = np.zeros(n, np.float32)
    win = np.sin(np.pi * (np.arange(SEG) + 0.5) / SEG).astype(np.float32)
    k_first = max(s0 // HOP - 1, 0)
    k_last = (s0 + n - 1) // HOP
    for k in range(k_first, k_last + 1):
        ss = k * HOP
        rng = np.random.default_rng([seed, ch, k])
        spec = rng.standard_normal(len(_FREQS)) + 1j * rng.standard_normal(len(_FREQS))
        sh = shape_fn((ss + SEG / 2) / SR)
        sh = sh / (np.sqrt(np.mean(sh ** 2)) + 1e-12)
        seg = np.fft.irfft(spec * sh, n=SEG).astype(np.float32)
        seg *= win / (np.sqrt(np.mean(seg ** 2)) + 1e-12)
        a, b = max(ss, s0), min(ss + SEG, s0 + n)
        if b > a:
            out[a - s0:b - s0] += seg[a - ss:b - ss]
    return out

def stereo_noise(s0, n, shape_fn, seed):
    return np.stack([colored_noise(s0, n, shape_fn, seed, 0), colored_noise(s0, n, shape_fn, seed, 1)], 1)

# ----------------------------------------------------------------- utilitários
def midi_hz(m):
    return 440.0 * 2 ** ((np.asarray(m, dtype=np.float64) - 69) / 12)

def env_smooth(t, pts):
    """Envelope por keyframes (t_seg, valor) com interpolação suave."""
    xs = np.array([p[0] for p in pts], float); ys = np.array([p[1] for p in pts], float)
    i = np.clip(np.searchsorted(xs, t, side="right") - 1, 0, len(xs) - 2)
    u = np.clip((t - xs[i]) / (xs[i + 1] - xs[i] + 1e-12), 0, 1)
    u = u * u * (3 - 2 * u)
    return ys[i] + (ys[i + 1] - ys[i]) * u

def tgrid(s0, n):
    return (np.arange(s0, s0 + n, dtype=np.float64)) / SR

def add_at(buf, s0, wave, start_sample, gain=1.0, pan=0.0):
    """Soma `wave` (mono) em buf (n,2) cujo primeiro sample é s0; start_sample absoluto."""
    n = buf.shape[0]
    a = start_sample - s0
    i0, i1 = max(a, 0), min(a + len(wave), n)
    if i1 <= i0:
        return
    seg = wave[i0 - a:i1 - a] * gain
    th = (pan + 1) * np.pi / 4
    buf[i0:i1, 0] += seg * np.cos(th)
    buf[i0:i1, 1] += seg * np.sin(th)

# ----------------------------------------------------------------- instrumentos
_PIANO = {}
def piano_note(m, vel=0.6, dur=9.0):
    key = (int(m), int(vel * 10))
    if key in _PIANO:
        return _PIANO[key]
    n = int(dur * SR)
    t = np.arange(n) / SR
    f0 = midi_hz(m)
    B = 0.00018 + 0.00002 * max(0, 60 - m) / 10
    w = np.zeros(n)
    rng = np.random.default_rng(int(m) * 7 + 3)
    for h in range(1, 13):
        fh = f0 * h * np.sqrt(1 + B * h * h)
        if fh > 9000:
            break
        a = (h ** -0.95) * (1.0 if h <= 3 else vel ** (0.6 * (h - 3)) if vel < 1 else 1.0)
        tau = (7.5 - 0.035 * (m - 36)) * h ** -0.62
        tau = max(tau, 0.5)
        for dt in (-0.35, 0.35):  # 2 cordas levemente desafinadas → corpo
            ph = rng.uniform(0, 2 * np.pi)
            w += a * 0.5 * np.exp(-t / tau) * np.sin(2 * np.pi * fh * (1 + dt * 0.0004) * t + ph)
    att = np.clip(t / 0.012, 0, 1) ** 2
    w *= att
    # martelo macio: leve passa-baixa de ataque (média móvel curta no começo)
    k = 6
    w[: int(0.04 * SR)] = np.convolve(w[: int(0.04 * SR) + k], np.ones(k) / k, mode="same")[: int(0.04 * SR)]
    w *= 0.5 / (np.abs(w).max() + 1e-9) * vel
    # fade final suave
    w *= np.clip((dur - t) / 0.6, 0, 1)
    _PIANO[key] = w.astype(np.float32)
    return _PIANO[key]

_BELL = {}
def bell_note(m, dur=11.0, soft=1.0):
    key = (round(float(m), 1), dur)
    if key in _BELL:
        return _BELL[key]
    n = int(dur * SR); t = np.arange(n) / SR
    f0 = midi_hz(m)
    w = np.zeros(n)
    for r, a, tau in [(1.0, 1.0, 7.0), (2.0, .38, 4.5), (2.756, .25, 3.2), (4.1, .10, 2.0), (5.404, .06, 1.4)]:
        if f0 * r < 7500:
            w += a * np.exp(-t / tau) * np.sin(2 * np.pi * f0 * r * t)
    w *= np.clip(t / 0.02, 0, 1) * np.clip((dur - t) / 1.0, 0, 1)
    _BELL[key] = (w * 0.4 / (np.abs(w).max() + 1e-9)).astype(np.float32)
    return _BELL[key]

def whale_call(f_start, f_peak, dur, seed=0):
    n = int(dur * SR); t = np.arange(n) / SR
    u = t / dur
    contour = f_start + (f_peak - f_start) * np.sin(np.pi * np.clip(u * 1.1, 0, 1)) ** 1.5 + 14 * np.sin(2 * np.pi * 2.3 * t) * u
    vib = 1 + 0.012 * np.sin(2 * np.pi * 4.1 * t + seed)
    ph = 2 * np.pi * np.cumsum(contour * vib) / SR
    w = np.zeros(n)
    for h, a in [(1, 1.0), (2, .62), (3, .38), (4, .22), (5, .1)]:
        w += a * np.sin(h * ph + h * 0.7)
    env = np.sin(np.pi * np.clip(u, 0, 1)) ** 2.2
    w *= env
    return (w * 0.5 / (np.abs(w).max() + 1e-9)).astype(np.float32)

def bubble(f0, dur=0.11, seed=0):
    n = int(dur * SR); t = np.arange(n) / SR
    f = f0 * (1 + 3.5 * t / dur * 0.35 + 4 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    env = np.exp(-t / (dur * 0.38)) * np.clip(t / 0.003, 0, 1)
    return (np.sin(ph) * env * 0.5).astype(np.float32)

def swish(dur, f_lo, f_hi, seed):
    """Varredura de ruído banda-passante suave (nadadeira, respingo)."""
    n = int(dur * SR)
    rng = np.random.default_rng(seed)
    x = rng.standard_normal(n)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    X *= np.sqrt(1 / (1 + (f / f_hi) ** 4)) * np.sqrt((f / f_lo) ** 4 / (1 + (f / f_lo) ** 4))
    y = np.fft.irfft(X, n=n)
    t = np.arange(n) / SR
    env = np.sin(np.pi * t / dur) ** 2
    y *= env
    return (y * 0.6 / (np.abs(y).max() + 1e-9)).astype(np.float32)

# ----------------------------------------------------------------- reverb de convolução em fluxo
class StreamReverb:
    def __init__(self, rt60=4.8, predelay=0.022, damp=5500, seed=5, width=1.0):
        n = int((rt60 * 1.15) * SR)
        rng = np.random.default_rng(seed)
        t = np.arange(n) / SR
        ir = np.zeros((n, 2))
        f = np.fft.rfftfreq(n, 1 / SR)
        for c in range(2):
            x = rng.standard_normal(n) * np.exp(-6.9078 * t / rt60)
            X = np.fft.rfft(x)
            # amortecimento progressivo: graves duram mais; agudos decaem rápido (aproximação por filtro estático forte)
            X *= 1 / np.sqrt(1 + (f / damp) ** 2) / np.sqrt(1 + (f / 1800) ** 2) ** 0.7
            X *= np.sqrt((f / 90.0) ** 2 / (1 + (f / 90.0) ** 2))
            ir[:, c] = np.fft.irfft(X, n=n)
        pd = int(predelay * SR)
        ir = np.vstack([np.zeros((pd, 2)), ir])
        ir /= np.sqrt((ir ** 2).sum(0, keepdims=True)) + 1e-9
        if width < 1:
            m = ir.mean(1, keepdims=True); ir = m + (ir - m) * width
        self.ir = ir.astype(np.float32)
        self.L = len(ir)
        self.tail = None

    def process(self, x):
        N = x.shape[0]
        size = 1 << int(np.ceil(np.log2(N + self.L)))
        out = np.zeros((N + self.L - 1, 2), np.float32)
        for c in range(2):
            Xf = np.fft.rfft(x[:, c], size)
            Hf = np.fft.rfft(self.ir[:, c], size)
            # canal cruzado leve: mistura L/R do input (mono-sum) para difusão
            y = np.fft.irfft(Xf * Hf, size)[: N + self.L - 1]
            out[:, c] = y
        if self.tail is not None:
            out[: len(self.tail)] += self.tail
        self.tail = out[N:].copy()
        return out[:N]

    def flush(self):
        t = self.tail
        self.tail = None
        return t

# ----------------------------------------------------------------- E/S
def write_wav24(raw_f32_path, wav_path, n_ch=2, gain=1.0):
    """Converte raw float32 estéreo → WAV 24 bit 48 kHz (via ffmpeg; ganho linear opcional)."""
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", str(n_ch), "-i", raw_f32_path]
    if gain != 1.0:
        cmd += ["-af", f"volume={gain:.8f}"]
    cmd += ["-c:a", "pcm_s24le", wav_path]
    subprocess.run(cmd, check=True)
