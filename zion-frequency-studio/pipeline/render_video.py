"""Renderizador de vídeo procedural em paralelo, com segmentos retomáveis.
Uso: python3 render_video.py CENA D SAIDA_DIR --kind persp|fisheye --size WxH --fps 15 [--t0 0 --t1 D] [--hfov 100]
Etapa 1 (este script): quadros → segmentos H.264 de alta qualidade na resolução de render.
Etapa 2 (finalize_video.py): concatena, reescala (lanczos), interpola fps, adiciona dither e áudio."""
import sys, os, argparse, subprocess, time, importlib
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def seg_worker(args):
    scene, D, kind, W, H, hfov, fps, f0, f1, path, crf = args
    if os.path.exists(path) and os.path.getsize(path) > 1000:
        return path, 0.0
    from visual_engine import Camera
    mod = importlib.import_module(scene)
    cam = Camera(kind, W, H, hfov=hfov)
    tmp = path + ".part.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", str(crf),
                          "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    t0 = time.time()
    for f in range(f0, f1):
        img = mod.render_frame(cam, f / fps, D)
        p.stdin.write(img.tobytes())
    p.stdin.close(); p.wait()
    os.rename(tmp, path)
    return path, time.time() - t0

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scene"); ap.add_argument("D", type=float); ap.add_argument("outdir")
    ap.add_argument("--kind", default="persp"); ap.add_argument("--size", default="1280x720")
    ap.add_argument("--fps", type=float, default=15); ap.add_argument("--hfov", type=float, default=100)
    ap.add_argument("--t0", type=float, default=0); ap.add_argument("--t1", type=float, default=None)
    ap.add_argument("--seg", type=float, default=20.0, help="segundos por segmento"); ap.add_argument("--procs", type=int, default=4)
    ap.add_argument("--crf", type=int, default=12)
    a = ap.parse_args()
    W, H = [int(v) for v in a.size.split("x")]
    t1 = a.D if a.t1 is None else a.t1
    os.makedirs(a.outdir, exist_ok=True)
    fps = a.fps
    F0, F1 = int(round(a.t0 * fps)), int(round(t1 * fps))
    step = int(round(a.seg * fps))
    tasks = []
    for i, f0 in enumerate(range(F0, F1, step)):
        tasks.append((a.scene, a.D, a.kind, W, H, a.hfov, fps, f0, min(f0 + step, F1), os.path.join(a.outdir, f"seg_{i:05d}.mp4"), a.crf))
    print(f"[vídeo] {len(tasks)} segmentos, {F1 - F0} quadros @ {fps} fps, {W}x{H} {a.kind}", flush=True)
    t0 = time.time(); done = 0
    with Pool(a.procs) as pool:
        for path, dt in pool.imap(seg_worker, tasks):
            done += 1
            print(f"  seg {done}/{len(tasks)} ok ({dt:.0f}s) · decorrido {time.time() - t0:.0f}s", flush=True)
    with open(os.path.join(a.outdir, "concat.txt"), "w") as fh:
        for t in tasks:
            fh.write(f"file '{os.path.abspath(t[9])}'\n")
    print(f"[vídeo] pronto em {time.time() - t0:.0f}s", flush=True)

if __name__ == "__main__":
    main()
