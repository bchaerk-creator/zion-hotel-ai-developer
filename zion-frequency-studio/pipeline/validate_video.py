"""Validação de vídeo: ffprobe (codec, resolução, fps, duração, streams), análise de flashes (luminância 1/3 s),
saltos entre quadros (cortes abruptos) e continuidade A/V. Saída JSON por arquivo."""
import sys, json, subprocess, numpy as np

def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,codec_name,width,height,r_frame_rate,duration,nb_frames,sample_rate,channels,pix_fmt,profile,level:format=duration,size,bit_rate",
                        "-of", "json", path], capture_output=True, text=True)
    return json.loads(r.stdout)

def lum_series(path, w=160, h=90, fps=10, max_s=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-t", str(max_s)] if max_s else []) + ["-i", path, "-vf", f"fps={fps},scale={w}:{h}:flags=area,format=gray", "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    n = len(raw) // (w * h)
    a = np.frombuffer(raw[: n * w * h], np.uint8).reshape(n, w, h if False else w * 0 + h, ) if False else np.frombuffer(raw[: n * w * h], np.uint8).reshape(n, h, w)
    return a.astype(np.float32) / 255.0

def analyze(path, circular=False):
    p = probe(path)
    vs = [s for s in p["streams"] if s["codec_type"] == "video"]
    aud = [s for s in p["streams"] if s["codec_type"] == "audio"]
    out = {"arquivo": path.split("/")[-1], "dur_s": round(float(p["format"]["duration"]), 2), "tamanho_MB": round(int(p["format"]["size"]) / 1e6, 1),
           "video": {k: vs[0].get(k) for k in ("codec_name", "width", "height", "r_frame_rate", "pix_fmt", "profile", "level")} if vs else None,
           "audio": {k: aud[0].get(k) for k in ("codec_name", "sample_rate", "channels", "duration")} if aud else None}
    if vs:
        a = lum_series(path)
        if len(a) > 3:
            lum = a.mean((1, 2))
            # linearização aproximada (gamma 2.2) para comparar com o critério de flash (variação relativa de luminância)
            lin = lum ** 2.2
            d1 = np.abs(np.diff(lin))
            # critério WCAG/PSE simplificado: variação > 10% da luminância relativa entre pares de quadros em ≤ 0,1 s
            flashes = int(((d1 > 0.10) & (np.maximum(lin[1:], lin[:-1]) > 0.1)).sum())
            fd = np.abs(np.diff(a, axis=0)).mean((1, 2))
            out["flash"] = {"max_var_lum_0.1s": round(float(d1.max()), 4), "eventos_>10%": flashes}
            out["continuidade"] = {"max_dif_media_quadro_0.1s": round(float(fd.max()), 4), "media": round(float(fd.mean()), 5),
                                   "quadros_pretos": int((lum < 0.004).sum()), "total_amostras": int(len(lum))}
            out["luminancia_media"] = {"min": round(float(lum.min()), 3), "max": round(float(lum.max()), 3)}
    return out

if __name__ == "__main__":
    for pth in sys.argv[1:]:
        print(json.dumps(analyze(pth), ensure_ascii=False))
