"""Análise objetiva de áudio (não substitui escuta humana): pico, RMS, saltos de volume, espectro, graves, silêncio."""
import sys, json, subprocess, numpy as np
SR = 48000

def load_mono_stereo(path, max_s=None):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"]
    if max_s: cmd[3:3] = ["-t", str(max_s)]
    raw = subprocess.run(cmd, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)

def analyze(path, win=0.1):
    x = load_mono_stereo(path)
    n = len(x)
    pk = float(np.abs(x).max())
    m = x.mean(1)
    w = int(win * SR)
    k = n // w
    rms = np.sqrt((m[:k * w].reshape(k, w) ** 2).mean(1) + 1e-12)
    db = 20 * np.log10(rms + 1e-9)
    # salto de volume em 1 s (média móvel de 1 s) — detecta mudanças súbitas
    sm = np.convolve(db, np.ones(10) / 10, mode="valid")
    jump = float(np.abs(np.diff(sm[::5])).max()) if len(sm) > 10 else 0.0
    # janelas de 1 s vs janela anterior
    sec = np.sqrt((m[: (n // SR) * SR].reshape(-1, SR) ** 2).mean(1) + 1e-12)
    sdb = 20 * np.log10(sec + 1e-9)
    max_step_1s = float(np.abs(np.diff(sdb)).max()) if len(sdb) > 1 else 0.0
    # espectro médio
    seg = m[: (n // 4096) * 4096].reshape(-1, 4096)
    P = (np.abs(np.fft.rfft(seg * np.hanning(4096), axis=1)) ** 2).mean(0)
    f = np.fft.rfftfreq(4096, 1 / SR)
    tot = P.sum() + 1e-18
    centroid = float((f * P).sum() / tot)
    def band(a, b): return float(P[(f >= a) & (f < b)].sum() / tot)
    clip = int((np.abs(x) >= 0.999).sum())
    return {"arquivo": path.split("/")[-1], "dur_s": round(n / SR, 2), "pico_dBFS": round(20 * np.log10(pk + 1e-12), 2),
            "rms_medio_dBFS": round(float(20 * np.log10(np.sqrt((m ** 2).mean()) + 1e-12)), 2),
            "max_degrau_1s_dB": round(max_step_1s, 2), "centroide_Hz": round(centroid), "energia_<60Hz_%": round(100 * band(0, 60), 2),
            "energia_60-250Hz_%": round(100 * band(60, 250), 2), "energia_>6kHz_%": round(100 * band(6000, 24000), 3),
            "amostras_clipadas": clip, "nan": bool(np.isnan(x).any())}

if __name__ == "__main__":
    out = [analyze(p) for p in sys.argv[1:]]
    for o in out: print(json.dumps(o, ensure_ascii=False))
