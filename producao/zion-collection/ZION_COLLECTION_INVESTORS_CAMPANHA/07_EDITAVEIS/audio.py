"""Narração (montagem das frases com pausas), trilha sintetizada original e mixagem."""
import numpy as np, subprocess, os, wave

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))


def load_seg(path, tempo):
    af = f'rubberband=tempo={tempo}:formant=preserved' if tempo < 0.999 else 'anull'
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-af', af, '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'],
                         capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).copy()
    # corta silêncio de borda
    thr = 0.012
    idx = np.where(np.abs(x) > thr)[0]
    a = max(idx[0] - int(0.06 * SR), 0)
    b = min(idx[-1] + int(0.10 * SR), len(x))
    x = x[a:b]
    n = int(0.02 * SR)
    x[:n] *= np.linspace(0, 1, n)
    x[-n:] *= np.linspace(1, 0, n)
    return x


def build_voice(seg_paths, pauses, start=1.0, tail=1.4, max_total=88.0, tempos=(0.86, 0.88, 0.90, 0.93, 0.96, 1.0)):
    """Escolhe o andamento mais lento (nunca acelera: tempo <= 1.0) que cabe em max_total."""
    for tempo in tempos:
        segs = [load_seg(p, tempo) for p in seg_paths]
        t = start
        spans = []
        for s, p in zip(segs, pauses):
            spans.append((t, t + len(s) / SR))
            t += len(s) / SR + p
        end = spans[-1][1] + tail
        if end <= max_total:
            break
    total = end
    n = int(total * SR)
    v = np.zeros(n, np.float32)
    for s, (a, b) in zip(segs, spans):
        i = int(a * SR)
        v[i:i + len(s)] += s
    return v, spans, total, tempo


def lp_fft(x, fc, order=2):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (f / fc) ** (2 * order))
    return np.fft.irfft(X, len(x))


def hp_fft(x, fc, order=2):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    r = (f / fc) ** (2 * order)
    X *= r / (1 + r)
    return np.fft.irfft(X, len(x))


def reverb(x, secs=3.0, wet=0.35, seed=1):
    rng = np.random.default_rng(seed)
    n = int(secs * SR)
    t = np.arange(n) / SR
    ir = rng.normal(0, 1, n) * np.exp(-t * 3.2 / secs * 2)
    ir = lp_fft(ir, 3500)
    ir /= np.sqrt((ir ** 2).sum())
    N = len(x) + n
    y = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)[:len(x)]
    return x * (1 - wet) + y * wet


def midi(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def music(total, root=50, mode='minor', seed=1, mood=1.0):
    """Trilha ambiente cinematográfica sintetizada (original): pads, baixo, sinos esparsos, vento e água."""
    rng = np.random.default_rng(seed)
    n = int(total * SR)
    t = np.arange(n) / SR
    if mode == 'minor':
        prog = [[0, 7, 10, 14], [-4, 3, 7, 10], [-2, 5, 9, 12], [-5, 2, 7, 10]]
        scale = [0, 2, 3, 7, 10, 12, 14, 15, 19]
    else:  # lídio, mais luminoso
        prog = [[0, 7, 11, 14], [2, 9, 12, 16], [-5, 4, 7, 11], [0, 4, 7, 14]]
        scale = [0, 2, 4, 7, 9, 12, 14, 16, 19]
    seglen = 11.0
    pad = np.zeros(n)
    nch = int(total / seglen) + 2
    for k in range(nch):
        ch = prog[k % len(prog)]
        c0 = k * seglen - 2.0
        env = np.zeros(n)
        a, b = max(int(c0 * SR), 0), min(int((c0 + seglen + 4.0) * SR), n)
        if a >= b:
            continue
        tt = (np.arange(a, b) / SR - c0) / (seglen + 4.0)
        env[a:b] = np.sin(np.pi * np.clip(tt, 0, 1)) ** 2
        for nt in ch:
            f0 = midi(root + 12 + nt)
            for det in (-0.0018, 0.0, 0.0018):
                f = f0 * (1 + det)
                ph = rng.random() * 6.28
                w = np.sin(2 * np.pi * f * t[a:b] + ph) + 0.45 * np.sin(2 * np.pi * 2 * f * t[a:b] + ph) + 0.18 * np.sin(2 * np.pi * 3 * f * t[a:b])
                pad[a:b] += w * env[a:b] * 0.05
        fb = midi(root - 12 + ch[0])
        pad[a:b] += np.sin(2 * np.pi * fb * t[a:b]) * env[a:b] * 0.16
    pad *= 1 + 0.12 * np.sin(2 * np.pi * 0.11 * t)
    pad = lp_fft(pad, 1800, 2)
    # sinos esparsos
    bells = np.zeros(n)
    tt = 4.0
    while tt < total - 4:
        nt = root + 24 + scale[rng.integers(len(scale))]
        f = midi(nt)
        i = int(tt * SR)
        d = int(3.2 * SR)
        m = min(d, n - i)
        tau = np.arange(m) / SR
        env = np.exp(-tau * 1.6)
        w = np.sin(2 * np.pi * f * tau) + 0.35 * np.sin(2 * np.pi * f * 2.76 * tau) * np.exp(-tau * 2)
        bells[i:i + m] += w * env * 0.05 * mood
        tt += rng.uniform(4.5, 8.5)
    both = reverb(pad + bells, 3.4, 0.4, seed)
    # vento
    wn = lp_fft(rng.normal(0, 1, n), 500, 2)
    wn *= 0.5 + 0.5 * np.sin(2 * np.pi * 0.07 * t + 1)
    wn = wn / (np.abs(wn).max() + 1e-9) * 0.06
    # água (ruído de faixa modulado por envoltória lenta/aleatória)
    wt = hp_fft(lp_fft(rng.normal(0, 1, n), 5500), 1800)
    mod = lp_fft(rng.normal(0, 1, n), 6)
    mod = (mod - mod.min()) / (mod.max() - mod.min() + 1e-9)
    wt = wt * mod ** 2
    wt = wt / (np.abs(wt).max() + 1e-9) * 0.03
    return both, wn + wt


def duck_env(voice, depth=0.55):
    a = np.abs(voice)
    k = int(0.25 * SR)
    sm = np.convolve(a, np.ones(k) / k, 'same')
    act = np.clip(sm / 0.02, 0, 1)
    k2 = int(0.5 * SR)
    act = np.convolve(act, np.ones(k2) / k2, 'same')
    return 1 - depth * np.clip(act * 1.5, 0, 1)


def fades(x, fin=1.5, fout=3.0):
    n = len(x)
    a, b = int(fin * SR), int(fout * SR)
    x[:a] *= np.linspace(0, 1, a)
    x[-b:] *= np.linspace(1, 0, b)
    return x


def write_wav(path, x):
    x = np.clip(x, -1, 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def write_wav_stereo(path, L, R):
    x = np.clip(np.stack([L, R], -1), -1, 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def make_mix(voice, total, out_wav, out_voice_wav, root, mode, seed, mood=1.0):
    n = len(voice)
    m, nat = music(total, root, mode, seed, mood)
    m = m[:n]
    nat = nat[:n]
    duck = duck_env(voice)
    mus = fades(m * duck * 1.0, 2.0, 3.5)
    nat = fades(nat * (0.6 + 0.4 * duck), 2.0, 3.5)
    # voz com leve calor/reverb curto
    vv = reverb(voice, 0.9, 0.08, seed + 9)
    vv = vv / (np.abs(vv).max() + 1e-9) * 0.9
    vmix = fades(vv, 0.02, 0.8)
    # estéreo leve na trilha
    sh = int(0.011 * SR)
    L = vmix + mus + nat
    R = vmix + np.roll(mus, sh) * 0.98 + np.roll(nat, -sh)
    write_wav(out_voice_wav, vmix)
    write_wav_stereo(out_wav + '.pre.wav', L, R)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out_wav + '.pre.wav', '-af',
                    'loudnorm=I=-16:TP=-1.5:LRA=9', '-ar', '48000', out_wav], check=True)
    os.remove(out_wav + '.pre.wav')
