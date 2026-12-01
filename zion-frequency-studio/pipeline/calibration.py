"""Vídeos de calibração. FULLDOME: geometria fisheye equidistante real (centro = zênite, borda = horizonte a 90°).
Cada padrão é desenhado analiticamente em coordenadas angulares (nunca recorte de vídeo plano).
Saída: PNGs por padrão + MP4 (cada padrão 8 s, estático — sem flashes)."""
import os, sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "..", "shared_library", "fonts", "aventa.ttf")
ZION = {"musgo": (27, 33, 23), "creme": (254, 245, 240), "areia": (222, 214, 191), "terra": (139, 113, 78), "dourado": (201, 179, 126), "preto": (4, 6, 5)}

def font(sz):
    return ImageFont.truetype(FONT, int(sz))

def dome_coords(N):
    xs = (np.arange(N, dtype=np.float32) + 0.5 - N / 2) / (N / 2)
    X, Y = np.meshgrid(xs, -xs)
    r = np.hypot(X, Y)
    th = r * 90.0                     # graus a partir do zênite
    ph = (np.degrees(np.arctan2(Y, X)) + 360) % 360   # 0° = direita(E), 90° = topo (FRENTE/N)
    return X, Y, r, th, ph

def aa_lines(val, spacing, width_deg, ppd):
    """Intensidade antialiasada de linhas periódicas de `val` (graus) a cada `spacing`."""
    d = np.abs(((val + spacing / 2) % spacing) - spacing / 2)
    return np.clip(1.0 - (d * ppd - width_deg * ppd / 2 + 1.0) / 1.5 + 0.0, 0, 1) if False else np.clip((width_deg * ppd / 2 + 0.75 - d * ppd) / 1.5, 0, 1)

def to_px(N, th, ph):
    r = th / 90.0 * (N / 2)
    return N / 2 + r * np.cos(np.radians(ph)), N / 2 - r * np.sin(np.radians(ph))

def label(img, N, th, ph, text, sz, color=(255, 255, 255), anchor="mm"):
    d = ImageDraw.Draw(img)
    x, y = to_px(N, th, ph)
    d.text((x, y), text, fill=color, font=font(sz), anchor=anchor, stroke_width=max(1, int(sz / 14)), stroke_fill=(0, 0, 0))

def base(N):
    X, Y, r, th, ph = dome_coords(N)
    return X, Y, r, th, ph, (r <= 1.0)

def finish(arr, inside):
    arr = np.clip(arr, 0, 1) * inside[..., None]
    return Image.fromarray((arr * 255 + .5).astype(np.uint8))

def pat_grid(N):
    X, Y, r, th, ph, m = base(N); ppd = N / 2 / 90.0
    g = np.zeros((N, N, 3), np.float32) + 0.04
    lat = np.maximum(aa_lines(th, 15, 0.35, ppd), 0)          # círculos a cada 15° do zênite
    lon = aa_lines(ph, 15, 0.35, ppd) * np.clip(th / 2, 0, 1)     # meridianos a cada 15°
    major_lat = aa_lines(th, 45, 0.7, ppd); major_lon = aa_lines(ph, 90, 0.7, ppd) * np.clip(th / 2, 0, 1)
    g += (lat * 0.55 + lon * 0.55)[..., None] * np.array([0.8, 0.9, 1.0])
    g += (major_lat * 0.9 + major_lon * 0.9)[..., None] * np.array([1.0, 0.8, 0.3])
    g[np.abs(th - 90) < 0.5 / ppd * 2.0] = (1.0, 0.2, 0.2)   # borda = horizonte
    im = finish(g, m)
    for t in (15, 30, 45, 60, 75):
        label(im, N, t, 45, f"{t}°", N * 0.011, (255, 230, 150))
    label(im, N, 0, 0, "ZÊNITE 0°", N * 0.014, (255, 255, 255))
    for p, txt in [(90, "FRENTE (0°)"), (0, "DIREITA (90°)"), (270, "TRÁS (180°)"), (180, "ESQUERDA (270°)")]:
        label(im, N, 84, p, txt, N * 0.013, (255, 140, 140))
    label(im, N, 50, 90 + 180 + 0, "GRADE · lat/long 15° · linhas fortes 45°/90°", N * 0.010, (200, 220, 255))
    return im

def pat_circles(N):
    X, Y, r, th, ph, m = base(N); ppd = N / 2 / 90.0
    g = np.zeros((N, N, 3), np.float32) + 0.0
    rings = aa_lines(th, 10, 0.4, ppd)
    g += rings[..., None] * np.array([0.9, 0.9, 0.9])
    g += aa_lines(th, 30, 1.0, ppd)[..., None] * np.array([1.0, 0.75, 0.2])
    g[:, :, :] += 0
    cross = np.maximum(aa_lines(X * 90, 360, 0.5, ppd), aa_lines(Y * 90, 360, 0.5, ppd))
    g += cross[..., None] * np.array([0.3, 1.0, 0.5]) * (th < 90)[..., None]
    g[th > 89.6] = (1, 0.15, 0.15)
    im = finish(g, m)
    label(im, N, 0, 0, "CENTRO = ZÊNITE", N * 0.012, (255, 255, 255))
    for t in (30, 60, 90):
        label(im, N, t, 135, f"{t}°", N * 0.012, (255, 200, 80))
    label(im, N, 40, 270, "CÍRCULOS CONCÊNTRICOS a cada 10°  (equidistante: raio ∝ ângulo)", N * 0.010, (200, 220, 255))
    return im

def pat_focus(N):
    X, Y, r, th, ph, m = base(N)
    g = np.zeros((N, N, 3), np.float32) + 0.5
    # estrela de Siemens no centro + 4 periféricos (a 55° do zênite) + barras de largura decrescente
    def siemens(cx, cy, R, spokes=48):
        dx, dy = X - cx, Y - cy
        rr, a = np.hypot(dx, dy), np.arctan2(dy, dx)
        v = (np.sin(a * spokes / 1) > 0).astype(np.float32)
        mask = rr < R
        return v, mask
    for (th0, ph0) in [(0, 0), (55, 90), (55, 0), (55, 270), (55, 180)]:
        rr0 = th0 / 90.0
        cx, cy = rr0 * np.cos(np.radians(ph0)), rr0 * np.sin(np.radians(ph0))
        v, mk = siemens(cx, cy, 0.17)
        g = np.where(mk[..., None], v[..., None] * np.ones(3), g)
    # barras de resolução: pares de linhas com espaçamentos crescentes (em pixels)
    px = np.arange(N)[None, :] * np.ones((N, 1))
    py = np.arange(N)[:, None] * np.ones((1, N))
    y0 = int(N * 0.62)
    for i, sp in enumerate([2, 3, 4, 6, 8, 12]):
        x0 = int(N * 0.27 + i * N * 0.075)
        box = (px > x0) & (px < x0 + N * 0.06) & (py > y0) & (py < y0 + N * 0.06)
        g = np.where(box[..., None], (((px // sp) % 2) > 0)[..., None].astype(np.float32) * np.ones(3), g)
    im = finish(g, m)
    d = ImageDraw.Draw(im)
    for i, sp in enumerate([2, 3, 4, 6, 8, 12]):
        d.text((int(N * 0.27 + i * N * 0.075), int(N * 0.615)), f"{sp}px", font=font(N * 0.011), fill=(255, 200, 0), anchor="ls")
    label(im, N, 15, 90, "FOCO: estrelas de Siemens (centro + 4 pontos a 55°)  ·  barras em px", N * 0.0095, (255, 80, 80))
    return im

def pat_contrast(N):
    X, Y, r, th, ph, m = base(N)
    g = np.zeros((N, N, 3), np.float32)
    # escada de cinzas em 11 passos (setores por azimute)
    step = np.clip((ph / 360.0 * 11).astype(int), 0, 10) / 10.0
    g += (step * (th > 35) * (th <= 85))[..., None]
    # centro: near-black 0,1,2,3,4,5 % e near-white 95..100 em anéis
    nb = np.clip((th / 35.0 * 6).astype(int), 0, 5) * 0.01
    g += (nb * (th <= 35))[..., None]
    g[(th > 85)] = 1.0 * (((ph // 15) % 2) > 0)[(th > 85)][..., None]   # xadrez de borda
    im = finish(g, m)
    label(im, N, 0, 0, "0–5%", N * 0.011, (90, 90, 90))
    label(im, N, 60, 30, "ESCADA 0–100% (11 passos por azimute)", N * 0.010, (255, 120, 0))
    label(im, N, 88, 90, "XADREZ", N * 0.009, (255, 0, 0))
    return im

def pat_color(N):
    X, Y, r, th, ph, m = base(N)
    cols = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1), (1, 0, 1), (1, 1, 0), (1, 1, 1), (0, 0, 0)]
    zion = [ZION["musgo"], ZION["creme"], ZION["areia"], ZION["terra"], ZION["dourado"], ZION["preto"]]
    g = np.zeros((N, N, 3), np.float32)
    idx = np.clip((ph / 360 * 8).astype(int), 0, 7)
    for i, c in enumerate(cols):
        g[(idx == i) & (th > 45)] = c
    idz = np.clip((ph / 360 * 6).astype(int), 0, 5)
    for i, c in enumerate(zion):
        g[(idz == i) & (th <= 45) & (th > 12)] = np.array(c) / 255.0
    g[th <= 12] = 0.5
    im = finish(g, m)
    names = ["R", "G", "B", "C", "M", "Y", "W", "K"]
    for i, n in enumerate(names):
        label(im, N, 70, i * 45 + 22.5, n, N * 0.016, (128, 128, 128))
    for i, n in enumerate(["musgo", "creme", "areia", "terra", "dourado", "preto"]):
        label(im, N, 28, i * 60 + 30, n, N * 0.010, (128, 128, 128))
    label(im, N, 0, 0, "CINZA 50%", N * 0.009, (0, 0, 0))
    return im

def pat_orient(N):
    X, Y, r, th, ph, m = base(N); ppd = N / 2 / 90.0
    g = np.zeros((N, N, 3), np.float32) + np.array([0.04, 0.07, 0.05])
    # quadrantes coloridos suaves: FRENTE=verde, DIREITA=azul, TRÁS=laranja, ESQUERDA=magenta
    q = (np.floor(((ph - 45) % 360) / 90)).astype(int)    # 0:direita(−45..45)...
    qc = {0: (0.05, 0.15, 0.45), 1: (0.05, 0.40, 0.15), 2: (0.55, 0.28, 0.05), 3: (0.40, 0.08, 0.35)}
    for k, c in qc.items():
        g[(q == k)] = np.array(c)
    g *= (0.35 + 0.65 * np.clip(th / 90, 0, 1))[..., None]
    g += (aa_lines(th, 30, 0.5, ppd) * 0.5)[..., None]
    # seta de FRENTE (topo)
    arrow = (np.abs(X) < (0.18 - (Y - 0.45) * 0.18)) & (Y > 0.45) & (Y < 0.8) | ((np.abs(X) < 0.035) & (Y > 0.1) & (Y <= 0.45))
    g[arrow & (r < 0.99)] = (1, 1, 1)
    im = finish(g, m)
    for p, txt, c in [(90, "FRENTE", (160, 255, 170)), (0, "DIREITA", (150, 190, 255)), (270, "TRÁS", (255, 200, 140)), (180, "ESQUERDA", (255, 160, 240))]:
        label(im, N, 70, p, txt, N * 0.028, c)
    label(im, N, 0, 0, "ZÊNITE", N * 0.016, (255, 255, 255))
    label(im, N, 30, 45, "Topo do quadro = FRENTE definida na instalação", N * 0.010, (230, 230, 230))
    return im

PATTERNS = [("01_grade_lat_long", pat_grid), ("02_circulos_concentricos", pat_circles), ("03_foco", pat_focus),
            ("04_contraste", pat_contrast), ("05_cores", pat_color), ("06_orientacao", pat_orient)]

def flat_patterns(W, H):
    """Padrões 16:9 convencionais (grade, círculos, foco, contraste, cores, orientação)."""
    out = []
    def newimg(bg=(10, 10, 10)):
        return Image.new("RGB", (W, H), bg)
    # grade
    im = newimg(); d = ImageDraw.Draw(im)
    for x in range(0, W + 1, W // 16): d.line([(x, 0), (x, H)], fill=(200, 200, 200), width=2 if x % (W // 4) == 0 else 1)
    for y in range(0, H + 1, H // 9): d.line([(0, y), (W, y)], fill=(200, 200, 200), width=2 if y % (H // 3) == 0 else 1)
    d.text((W / 2, H / 2), "GRADE 16×9 · centro", fill=(255, 220, 120), font=font(H * 0.04), anchor="mm"); out.append(("01_grade", im))
    # círculos
    im = newimg((0, 0, 0)); d = ImageDraw.Draw(im)
    for k in range(1, 7):
        rr = k * H / 12
        d.ellipse([W / 2 - rr, H / 2 - rr, W / 2 + rr, H / 2 + rr], outline=(255, 255, 255), width=2)
    d.line([(0, H / 2), (W, H / 2)], fill=(80, 255, 140)); d.line([(W / 2, 0), (W / 2, H)], fill=(80, 255, 140))
    d.text((W / 2, H * 0.06), "CÍRCULOS CONCÊNTRICOS", fill=(255, 220, 120), font=font(H * 0.04), anchor="mm"); out.append(("02_circulos", im))
    # foco
    a = np.zeros((H, W), np.float32) + 0.5
    X, Y = np.meshgrid(np.linspace(-W / H, W / H, W), np.linspace(-1, 1, H))
    for cx, cy in [(0, 0), (-1.4, -0.6), (1.4, -0.6), (-1.4, 0.6), (1.4, 0.6)]:
        rr = np.hypot(X - cx, Y - cy); aa = np.arctan2(Y - cy, X - cx)
        a = np.where(rr < 0.25, (np.sin(aa * 48) > 0).astype(np.float32), a)
    im = Image.fromarray((np.stack([a] * 3, -1) * 255).astype(np.uint8)); out.append(("03_foco", im))
    # contraste
    a = np.zeros((H, W, 3), np.float32)
    steps = np.clip((np.arange(W) / W * 11).astype(int), 0, 10) / 10.0
    a[: H // 2] = steps[None, :, None]
    nb = np.clip((np.arange(W) / W * 6).astype(int), 0, 5) * 0.01
    a[H // 2:] = nb[None, :, None]
    im = Image.fromarray((a * 255 + .5).astype(np.uint8)); d = ImageDraw.Draw(im)
    d.text((W / 2, H * 0.25), "ESCADA 0–100%", fill=(255, 120, 0), font=font(H * 0.04), anchor="mm")
    d.text((W / 2, H * 0.75), "NEAR-BLACK 0–5%", fill=(90, 90, 90), font=font(H * 0.04), anchor="mm"); out.append(("04_contraste", im))
    # cores
    cols = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (0, 255, 255), (255, 0, 255), (255, 255, 0), (255, 255, 255), (0, 0, 0)]
    zion = [ZION["musgo"], ZION["creme"], ZION["areia"], ZION["terra"], ZION["dourado"], ZION["preto"]]
    im = newimg(); d = ImageDraw.Draw(im)
    for i, c in enumerate(cols): d.rectangle([i * W / 8, 0, (i + 1) * W / 8, H / 2], fill=c)
    for i, c in enumerate(zion): d.rectangle([i * W / 6, H / 2, (i + 1) * W / 6, H], fill=c)
    out.append(("05_cores", im))
    # orientação
    im = newimg((6, 14, 10)); d = ImageDraw.Draw(im)
    d.polygon([(W / 2, H * 0.1), (W / 2 - H * 0.12, H * 0.32), (W / 2 + H * 0.12, H * 0.32)], fill=(255, 255, 255))
    d.rectangle([W / 2 - H * 0.03, H * 0.3, W / 2 + H * 0.03, H * 0.6], fill=(255, 255, 255))
    for (x, y, t) in [(W / 2, H * 0.08, "TOPO / FRENTE"), (W * 0.06, H / 2, "ESQUERDA"), (W * 0.94, H / 2, "DIREITA"), (W / 2, H * 0.94, "BASE / TRÁS")]:
        d.text((x, y), t, fill=(255, 220, 120), font=font(H * 0.04), anchor="mm")
    d.rectangle([0, 0, W - 1, H - 1], outline=(255, 60, 60), width=4)
    out.append(("06_orientacao", im))
    return out

def make_video(frames_dir, names, out, N_w, N_h, secs=8, fps=12, crf=22, codec="libx264", level=None):
    """Um clipe por padrão (imagem estática) e concatenação sem recodificar — baixo consumo de memória em 4096x4096."""
    import tempfile
    tmpd = tempfile.mkdtemp(prefix="zfs_cal_"); clips = []
    for n in names:
        c = os.path.join(tmpd, n + ".mp4")
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", str(fps), "-t", str(secs), "-i", os.path.join(frames_dir, n + ".png"),
               "-vf", "format=yuv420p", "-c:v", codec, "-preset", "veryfast", "-crf", str(crf), "-r", str(fps)]
        if codec == "libx264": cmd += ["-x264-params", "rc-lookahead=8:threads=2:sliced-threads=0"]
        if level: cmd += ["-level", level]
        cmd += [c]; subprocess.run(cmd, check=True); clips.append(c)
    lst = os.path.join(tmpd, "clips.txt")
    open(lst, "w").write("".join(f"file '{os.path.abspath(c)}'\n" for c in clips))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", out], check=True)
    import shutil; shutil.rmtree(tmpd, ignore_errors=True)

if __name__ == "__main__":
    outdir = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 4096
    os.makedirs(outdir, exist_ok=True)
    fd = os.path.join(outdir, "png_fulldome_4096"); os.makedirs(fd, exist_ok=True)
    names = []
    for name, fn in PATTERNS:
        names.append(name)
        if not os.path.exists(os.path.join(fd, name + ".png")):
            im = fn(N); im.save(os.path.join(fd, name + ".png"), optimize=False, compress_level=3); del im
        print("dome", name, flush=True)
    make_video(fd, names, os.path.join(outdir, f"calibration_fulldome_{N}.mp4"), N, N, codec="libx264", level="6.0" if N > 4000 else None, crf=20)
    ff = os.path.join(outdir, "png_flat_1920x1080"); os.makedirs(ff, exist_ok=True)
    fn_ = []
    for name, im in flat_patterns(1920, 1080):
        im.save(os.path.join(ff, name + ".png")); fn_.append(name)
    make_video(ff, fn_, os.path.join(outdir, "calibration_flat_1920x1080.mp4"), 1920, 1080, crf=20)
