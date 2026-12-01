"""Orquestrador de áudio: renderiza stems em paralelo (secos), aplica reverb em fluxo, mixa, mede e exporta
WAV 24-bit/48 kHz + MP3/AAC. Cada experiência fornece um módulo com LAYERS, WET, GAINS."""
import os, sys, json, time, subprocess, importlib, shutil, re
import numpy as np
from multiprocessing import Pool
from zfs_common import SR
import audio_synth as A

CHUNK_S = 30
STEMS = ["instrumental", "atmosphere", "nature", "sfx", "vibro"]

def _task(args):
    modname, stem, k, D, path, total = args
    mod = importlib.import_module(modname)
    s0 = int(k * CHUNK_S * SR)
    n = int(min(CHUNK_S * SR, total - s0))
    x = mod.LAYERS[stem](s0, n, D).astype(np.float32)
    mm = np.memmap(path, dtype=np.float32, mode="r+", shape=(total, 2))
    mm[s0:s0 + n] = x
    mm.flush()
    return stem, k

def render(modname, D, outdir, work, processes=4, only_dry=False):
    os.makedirs(work, exist_ok=True)
    total = int(round(D * SR))
    nchunks = int(np.ceil(total / (CHUNK_S * SR)))
    paths = {}
    for st in STEMS:
        p = os.path.join(work, f"dry_{st}.f32")
        np.memmap(p, dtype=np.float32, mode="w+", shape=(total, 2)).flush()
        paths[st] = p
    tasks = [(modname, st, k, D, paths[st], total) for k in range(nchunks) for st in STEMS]
    t0 = time.time()
    with Pool(processes) as pool:
        for i, (st, k) in enumerate(pool.imap_unordered(_task, tasks)):
            if (i + 1) % max(1, len(tasks) // 10) == 0:
                print(f"  síntese seca {i + 1}/{len(tasks)}  ({time.time() - t0:.0f}s)", flush=True)
    mod = importlib.import_module(modname)
    # reverb em fluxo
    wet = {}
    for st in STEMS:
        rv = A.StreamReverb(**mod.REVERB[st]) if st in mod.REVERB else None
        src = np.memmap(paths[st], dtype=np.float32, mode="r", shape=(total, 2))
        dst = np.memmap(os.path.join(work, f"wet_{st}.f32"), dtype=np.float32, mode="w+", shape=(total, 2))
        step = CHUNK_S * SR
        for s0 in range(0, total, step):
            x = np.array(src[s0:s0 + step])
            if rv is not None:
                w = rv.process(x)
                y = x * mod.DRY.get(st, 1.0) + w * mod.WET.get(st, 0.3)
            else:
                y = x
            dst[s0:s0 + len(x)] = y
        dst.flush()
        wet[st] = os.path.join(work, f"wet_{st}.f32")
    return wet, total

def fades(D):
    fin = float(np.clip(D * 0.02, 4, 30)); fout = float(np.clip(D * 0.035, 5, 60))
    return fin, fout

def mix_and_export(modname, wet, total, D, outdir, names, target_lufs=-23.0):
    mod = importlib.import_module(modname)
    os.makedirs(outdir, exist_ok=True)
    srcs = {st: np.memmap(wet[st], dtype=np.float32, mode="r", shape=(total, 2)) for st in STEMS}
    fin, fout = fades(D)
    step = CHUNK_S * SR
    master_raw = os.path.join(os.path.dirname(wet["sfx"]), "master_pre.f32")
    peak = 0.0
    with open(master_raw, "wb") as fh:
        for s0 in range(0, total, step):
            n = min(step, total - s0)
            m = np.zeros((n, 2), np.float32)
            for st in STEMS:
                m += np.array(srcs[st][s0:s0 + n]) * mod.GAINS[st]
            t = (np.arange(s0, s0 + n)) / SR
            f = np.minimum(1, t / fin) ** 2 * (3 - 2 * np.minimum(1, t / fin)) * 1.0
            f = np.clip(t / fin, 0, 1); f = f * f * (3 - 2 * f)
            g = np.clip((D - t) / fout, 0, 1); g = g * g * (3 - 2 * g)
            m *= (f * g)[:, None].astype(np.float32)
            peak = max(peak, float(np.abs(m).max()))
            fh.write(m.tobytes())
    # medição de loudness integrada (EBU R128) do master pré-normalizado
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", master_raw,
                        "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    I = float(re.findall(r"I:\s+(-?\d+\.\d+) LUFS", r.stderr)[-1])
    gain = 10 ** ((target_lufs - I) / 20)
    # limite de pico: ≤ -3 dBFS (sem clipping)
    if peak * gain > 10 ** (-3 / 20):
        gain = 10 ** (-3 / 20) / peak
    print(f"  loudness pré = {I:.1f} LUFS, pico pré = {20 * np.log10(peak + 1e-12):.1f} dBFS, ganho = {20 * np.log10(gain):.1f} dB", flush=True)
    out = {"lufs_pre": I, "gain_db": 20 * np.log10(gain)}
    # exporta stems (mesmo ganho → soma = master) e master
    def export_stem(st_name, st):
        raw = os.path.join(os.path.dirname(wet["sfx"]), f"out_{st_name}.f32")
        with open(raw, "wb") as fh:
            for s0 in range(0, total, step):
                n = min(step, total - s0)
                y = np.array(srcs[st][s0:s0 + n]) * (mod.GAINS[st] * gain)
                t = (np.arange(s0, s0 + n)) / SR
                f = np.clip(t / fin, 0, 1); f = f * f * (3 - 2 * f)
                g = np.clip((D - t) / fout, 0, 1); g = g * g * (3 - 2 * g)
                fh.write((y * (f * g)[:, None]).astype(np.float32).tobytes())
        return raw
    levels = {"master_lufs_alvo": target_lufs, "ganho_normalizacao_db": round(20 * np.log10(gain), 2), "stems": {}}
    for st, fname in names.items():
        if st == "master":
            continue
        raw = export_stem(fname, st)
        extra = 1.0
        if st == "vibro":   # canal dedicado ao transdutor: exportado a -6 dBFS de pico; o ganho no master está registrado
            pk = float(np.abs(np.memmap(raw, dtype=np.float32, mode="r")).max())
            extra = 10 ** (-6 / 20) / (pk + 1e-12)
        A.write_wav24(raw, os.path.join(outdir, fname + ".wav"), gain=extra)
        levels["stems"][fname] = {"ganho_no_master_db": round(20 * np.log10(mod.GAINS[st] * gain / (1.0)), 2),
                                  "normalizado_p/_canal_dedicado": st == "vibro", "ganho_extra_db": round(20 * np.log10(extra), 2)}
        os.remove(raw)
    with open(os.path.join(outdir, "stems_levels.json"), "w") as fh:
        json.dump(levels, fh, indent=1, ensure_ascii=False)
    A.write_wav24(master_raw, os.path.join(outdir, names["master"] + ".wav"), gain=gain)
    # versões simplificadas
    mw = os.path.join(outdir, names["master"] + ".wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mw, "-c:a", "libmp3lame", "-q:a", "2",
                    os.path.join(outdir, names["master"] + ".mp3")], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mw, "-c:a", "aac", "-b:a", "192k",
                    os.path.join(outdir, names["master"] + ".m4a")], check=True)
    return out

def run(modname, D, outdir, work, names, processes=4):
    t0 = time.time()
    print(f"[áudio] {modname} D={D}s → {outdir}", flush=True)
    wet, total = render(modname, D, outdir, work, processes)
    info = mix_and_export(modname, wet, total, D, outdir, names)
    for f in os.listdir(work):
        if f.endswith(".f32"):
            os.remove(os.path.join(work, f))
    print(f"[áudio] pronto em {time.time() - t0:.0f}s", flush=True)
    return info
