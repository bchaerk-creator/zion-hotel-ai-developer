"""Motor de edição Zion Collection Investors.
Renderização por quadro (PIL + numpy) enviada ao ffmpeg. Tudo reproduzível."""
import numpy as np, math, os, subprocess, functools
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '../../../..'))
ASSETS = ROOT + '/docs/assets/'
LOGO = ROOT + '/docs/brand/zion-logo-claro.png'
FONTDIR = HERE + '/fonts/'
FPS = 30
C = dict(black=(4, 6, 5), moss=(27, 33, 23), cream=(254, 245, 240),
         sand=(222, 214, 191), earth=(139, 113, 78), gold=(201, 179, 126))


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def ease_out(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


class Ctx:
    def __init__(self, W, H, rs=1.0, cb=0.72):
        self.W, self.H, self.rs, self.cb = W, H, rs, cb
        self.vertical = H > W * 1.1
        self.wide = W > H * 1.1


@functools.lru_cache(None)
def font(name, size, wght=None):
    f = ImageFont.truetype(FONTDIR + name + '.ttf', max(int(size), 4))
    if wght is not None:
        f.set_variation_by_axes([wght])
    return f


def measure(txt, f, tr):
    if tr == 0:
        return f.getlength(txt)
    return sum(f.getlength(ch) for ch in txt) + tr * (len(txt) - 1)


def wrap(txt, f, tr, maxw):
    lines, cur = [], ''
    for w in txt.split(' '):
        t = (cur + ' ' + w).strip()
        if measure(t, f, tr) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


_tl_cache = {}


def text_layer(txt, fname, size, color, tracking=0, maxw=900, wght=None,
               leading=1.16, shadow=0.6, stroke=0, align='center'):
    key = (txt, fname, size, color, tracking, maxw, wght, leading, shadow, stroke, align)
    if key in _tl_cache:
        return _tl_cache[key]
    f = font(fname, size, wght)
    lines = []
    for para in txt.split('\n'):
        lines += wrap(para, f, tracking, maxw)
    lh = int(size * leading)
    pad = int(size * 0.5) + stroke
    w = int(max(measure(l, f, tracking) for l in lines)) + 2 * pad
    h = lh * len(lines) + 2 * pad
    mask = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(mask)
    for i, l in enumerate(lines):
        lw = measure(l, f, tracking)
        x = (w - lw) / 2 if align == 'center' else pad
        y = pad + i * lh
        if tracking == 0:
            d.text((x, y), l, font=f, fill=255)
        else:
            for ch in l:
                d.text((x, y), ch, font=f, fill=255)
                x += f.getlength(ch) + tracking
    out = Image.new('RGBA', (w, h), color + (0,))
    if stroke > 0:
        sm = Image.new('L', (w, h), 0)
        sd = ImageDraw.Draw(sm)
        for i, l in enumerate(lines):
            lw = measure(l, f, tracking)
            x = (w - lw) / 2 if align == 'center' else pad
            sd.text((x, pad + i * lh), l, font=f, fill=255, stroke_width=stroke)
        sm = sm.filter(ImageFilter.GaussianBlur(0.8))
        blk = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        blk.putalpha(sm.point(lambda v: int(v * 0.85)))
        out = Image.alpha_composite(out, blk)
    if shadow > 0:
        sh = mask.filter(ImageFilter.GaussianBlur(max(size * 0.07, 1)))
        sh = sh.point(lambda v: int(v * shadow))
        blk = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        blk.putalpha(sh)
        out = Image.alpha_composite(blk, out) if stroke <= 0 else Image.alpha_composite(blk, out)
    col = Image.new('RGBA', (w, h), color + (255,))
    col.putalpha(mask)
    out = Image.alpha_composite(out, col)
    arr = np.asarray(out)
    _tl_cache[key] = arr
    return arr


def blit(frame, layer, cx, cy, opacity=1.0, anchor='c'):
    """frame uint8 HxWx3; layer uint8 RGBA; (cx,cy) centro (ou canto sup-esq se anchor='tl')."""
    if opacity <= 0.003:
        return
    H, W = frame.shape[:2]
    h, w = layer.shape[:2]
    if anchor == 'c':
        x, y = int(cx - w / 2), int(cy - h / 2)
    else:
        x, y = int(cx), int(cy)
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0:
        return
    L = layer[y0 - y:y1 - y, x0 - x:x1 - x]
    a = (L[..., 3:4].astype(np.float32) / 255.0) * opacity
    reg = frame[y0:y1, x0:x1].astype(np.float32)
    frame[y0:y1, x0:x1] = (reg * (1 - a) + L[..., :3].astype(np.float32) * a).astype(np.uint8)


def add_glow(frame, cx, cy, r, color, alpha):
    """Brilho radial aditivo em frame float32."""
    H, W = frame.shape[:2]
    x0, y0, x1, y1 = int(max(cx - r, 0)), int(max(cy - r, 0)), int(min(cx + r, W)), int(min(cy + r, H))
    if x1 <= x0 or y1 <= y0:
        return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
    g = np.clip(1 - d, 0, 1) ** 2 * alpha
    for k in range(3):
        frame[y0:y1, x0:x1, k] += g * color[k]


# ---------- Grade, vinheta, grão ----------
def make_lut():
    x = np.arange(256) / 255.0
    y = x + 0.7 * x * (1 - x) * (2 * x - 1)
    y = 0.015 + 0.985 * y
    r = np.clip(y * 1.02, 0, 1)
    g = np.clip(y * 1.0, 0, 1)
    b = np.clip(y * 0.96, 0, 1)
    return [(c * 255).astype(np.uint8) for c in (r, g, b)]


LUT = make_lut()
_vig = {}
_grain = {}


def vignette(W, H):
    if (W, H) not in _vig:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = ((xx / W - 0.5) ** 2 + (yy / H - 0.5) ** 2) * 2
        _vig[(W, H)] = (1 - 0.42 * np.clip(d, 0, 1) ** 1.2)[..., None].astype(np.float32)
    return _vig[(W, H)]


_bgrad = {}


def bottom_grad(W, H, sub_y):
    k = (W, H, sub_y)
    if k not in _bgrad:
        y = np.linspace(0, 1, H, dtype=np.float32)
        a = np.clip((y - (sub_y - 0.16)) / 0.16, 0, 1) ** 1.3 * 0.55
        _bgrad[k] = (1 - a)[:, None, None]
    return _bgrad[k]


def grain(W, H, i):
    if (W, H) not in _grain:
        rng = np.random.default_rng(7)
        _grain[(W, H)] = [rng.normal(0, 2.6, (H, W, 1)).astype(np.float32) for _ in range(4)]
    return _grain[(W, H)][i % 4]


# ---------- Cenas ----------
class Scene:
    def __init__(self, t0, dur, fade=0.8):
        self.t0, self.dur, self.fade = t0, dur, fade

    @property
    def t1(self):
        return self.t0 + self.dur


_img_cache = {}
_bg_cache = {}


def load_img(path):
    if path not in _img_cache:
        _img_cache[path] = Image.open(path).convert('RGB')
    return _img_cache[path]


def feather_rgba(im, px=6):
    a = Image.new('L', im.size, 255)
    d = ImageDraw.Draw(a)
    w, h = im.size
    for i in range(px):
        v = int(255 * (i + 1) / (px + 1))
        d.rectangle([i, i, w - 1 - i, h - 1 - i], outline=v)
    out = im.convert('RGBA')
    out.putalpha(a)
    return out


def blurred_bg(im, W, H, key):
    if key in _bg_cache:
        return _bg_cache[key]
    sm = im.resize((max(W // 10, 8), max(H // 10, 8)))
    iw, ih = im.size
    s = max(W / iw, H / ih)
    cw, ch = W / s, H / s
    box = ((iw - cw) / 2, (ih - ch) / 2, (iw + cw) / 2, (ih + ch) / 2)
    cov = im.transform((W // 4, H // 4), Image.EXTENT, box, Image.BILINEAR)
    cov = cov.filter(ImageFilter.GaussianBlur(10))
    arr = np.asarray(cov.resize((W, H), Image.BILINEAR)).astype(np.float32) * 0.62
    _bg_cache[key] = arr
    return arr


def blurred_bg_nc(im, W, H):
    iw, ih = im.size
    s = max(W / iw, H / ih)
    cw, ch = W / s, H / s
    box = ((iw - cw) / 2, (ih - ch) / 2, (iw + cw) / 2, (ih + ch) / 2)
    cov = im.transform((W // 4, H // 4), Image.EXTENT, box, Image.BILINEAR).filter(ImageFilter.GaussianBlur(10))
    return np.asarray(cov.resize((W, H), Image.BILINEAR)).astype(np.float32) * 0.62


_ramp = {}


def feather_nc(im):
    if im.size not in _ramp:
        _ramp[im.size] = feather_rgba(Image.new('RGB', im.size), 6).getchannel('A')
    out = im.convert('RGBA')
    out.putalpha(_ramp[im.size])
    return out


def render_image_frame(im, W, H, zoom, panx, pany, key, force=None):
    """Compõe imagem em canvas WxH; cover se proporção próxima, senão fit com fundo desfocado."""
    iw, ih = im.size
    ar, cr = iw / ih, W / H
    mode = force or ('cover' if abs(math.log(ar / cr)) < 0.30 else 'fit')
    if mode == 'cover':
        s = max(W / iw, H / ih) * zoom
        cw, ch = W / s, H / s
        cx = iw / 2 + panx * (iw - cw) / 2
        cy = ih / 2 + pany * (ih - ch) / 2
        box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
        out = im.transform((W, H), Image.EXTENT, box, Image.BICUBIC)
        return np.asarray(out).astype(np.float32)
    # fit: imagem ampliada para preencher mais a tela, com pan lateral; fundo desfocado completa
    boost = 1.6 if H >= W * 1.5 else (1.25 if H >= W * 0.9 else 1.0)
    s = min(W / iw, H / ih) * zoom * boost
    bg = (blurred_bg_nc(im, W, H) if key is None else blurred_bg(im, W, H, key)).copy()
    cw, ch = W / s, H / s
    cx = iw / 2 + panx * max(iw - cw, 0) / 2
    cy = ih / 2 + pany * max(ih - ch, 0) / 2
    box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    fgsrc = feather_nc(im) if key is None else _feather_cache(key, im)
    fg = np.asarray(fgsrc.transform((W, H), Image.EXTENT, box, Image.BICUBIC)).astype(np.float32)
    a = fg[..., 3:4] / 255.0
    return bg * (1 - a) + fg[..., :3] * a


_fc = {}


def _feather_cache(key, im):
    if key not in _fc:
        _fc[key] = feather_rgba(im, 6)
    return _fc[key]


class PhotoScene(Scene):
    def __init__(self, t0, dur, path, motion='in', z=(1.0, 1.10), pan=(-0.8, 0.8), fade=0.8, force=None, tag=True):
        super().__init__(t0, dur, fade)
        self.path, self.motion, self.z, self.pan, self.force, self.tag = path, motion, z, pan, force, tag

    def render(self, u, ctx):
        im = load_img(ASSETS + self.path)
        p = ease(u / self.dur)
        z = self.z[0] + (self.z[1] - self.z[0]) * p
        px = self.pan[0] + (self.pan[1] - self.pan[0]) * p
        return render_image_frame(im, ctx.W, ctx.H, z, px, 0.0, (self.path, ctx.W, ctx.H), self.force)


class ClipScene(Scene):
    def __init__(self, t0, dur, path, speed=0.8, z=(1.0, 1.06), fade=0.8, tag=True):
        super().__init__(t0, dur, fade)
        self.path, self.speed, self.z, self.tag = path, speed, z, tag
        self.frames = None

    def load(self):
        if self.frames is None:
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', self.path, '-vf', f'fps={FPS}', '-f', 'rawvideo',
                                  '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
            n = len(raw) // (720 * 1280 * 3)
            self.frames = np.frombuffer(raw, np.uint8)[:n * 720 * 1280 * 3].reshape(n, 1280, 720, 3)

    def render(self, u, ctx):
        self.load()
        n = len(self.frames)
        f = u * FPS * self.speed
        # vai e volta para não congelar nem saltar
        period = 2 * (n - 1)
        f = f % period
        if f > n - 1:
            f = period - f
        i0 = int(f)
        i1 = min(i0 + 1, n - 1)
        a = f - i0
        fr = (self.frames[i0].astype(np.float32) * (1 - a) + self.frames[i1].astype(np.float32) * a).astype(np.uint8)
        im = Image.fromarray(fr)
        p = ease(u / self.dur)
        z = self.z[0] + (self.z[1] - self.z[0]) * p
        return render_image_frame(im, ctx.W, ctx.H, z, 0, 0, ('clip', self.path, ctx.W, ctx.H, int(f)), None)


class VideoScene(Scene):
    """Trecho de vídeo real (ss = início no arquivo). Decodifica só o trecho, em resolução reduzida, e libera ao terminar."""

    def __init__(self, t0, dur, path, ss=0.0, speed=1.0, z=(1.0, 1.07), pan=(-0.5, 0.5), fade=0.8):
        super().__init__(t0, dur, fade)
        self.path, self.ss, self.speed, self.z, self.pan = path, ss, speed, z, pan
        self.frames = None
        self.shape = None

    def load(self, ctx):
        if self.frames is not None:
            return
        pr = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                             'stream=width,height:stream_side_data=rotation', '-of', 'json', self.path],
                            capture_output=True, text=True).stdout
        import json as _j
        st = _j.loads(pr)['streams'][0]
        iw, ih = st['width'], st['height']
        rot = abs(int((st.get('side_data_list') or [{}])[0].get('rotation', 0)))
        if rot in (90, 270):
            iw, ih = ih, iw
        L = 1920 if ctx.wide else 1280
        f = L / max(iw, ih)
        ow, oh = int(iw * f) // 2 * 2, int(ih * f) // 2 * 2
        need = self.dur * self.speed + 0.3
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{self.ss}', '-t', f'{need}', '-i', self.path, '-an', '-vf',
                              f'fps={FPS},scale={ow}:{oh}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                             capture_output=True).stdout
        n = len(raw) // (ow * oh * 3)
        self.frames = np.frombuffer(raw, np.uint8)[:n * ow * oh * 3].reshape(n, oh, ow, 3)

    def render(self, u, ctx):
        self.load(ctx)
        n = len(self.frames)
        f = min(u * FPS * self.speed, n - 1)
        i0 = int(f)
        i1 = min(i0 + 1, n - 1)
        a = f - i0
        fr = (self.frames[i0].astype(np.float32) * (1 - a) + self.frames[i1].astype(np.float32) * a).astype(np.uint8)
        im = Image.fromarray(fr)
        p = ease(u / self.dur)
        z = self.z[0] + (self.z[1] - self.z[0]) * p
        px = self.pan[0] + (self.pan[1] - self.pan[0]) * p
        out = render_image_frame(im, ctx.W, ctx.H, z, px, 0, None, None)
        if u > self.dur + self.fade + 0.5:
            self.frames = None
        return out


# ----- Fundo institucional com partículas em profundidade -----
_bgm = {}


def moss_bg(ctx, u):
    W, H = ctx.W, ctx.H
    if (W, H) not in _bgm:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((xx / W - 0.5) * 1.1) ** 2 + ((yy / H - 0.42)) ** 2)
        g = np.clip(1 - d * 1.5, 0, 1)
        base = np.zeros((H, W, 3), np.float32)
        top = np.array(C['moss'], np.float32)
        bot = np.array((9, 12, 8), np.float32)
        t = (yy / H)[..., None]
        base = top * (1 - t) * 0.9 + bot * t + g[..., None] * np.array((22, 26, 16), np.float32)
        _bgm[(W, H)] = base
    f = _bgm[(W, H)].copy()
    rng = np.random.default_rng(3)
    sc = ctx.rs
    for i in range(34):
        z = 0.3 + 0.7 * rng.random()
        x0, y0 = rng.random() * W, rng.random() * H
        sp = 26 * z * sc
        y = (y0 - sp * u * 3) % H
        x = x0 + math.sin(u * 0.5 + i) * 14 * z * sc
        tw = 0.5 + 0.5 * math.sin(u * 1.3 + i * 2.1)
        add_glow(f, x, y, (14 + 22 * z) * sc, C['gold'], 0.16 * z * tw)
    return f


_ring_cache = {}


def ring_tile(rx, ry, width, color, alpha=1.0):
    key = (int(rx), int(ry), int(width), color, alpha)
    if key in _ring_cache:
        return _ring_cache[key]
    ss = 3
    pad = int(width) + 4
    w, h = int(2 * rx) + 2 * pad, int(2 * ry) + 2 * pad
    im = Image.new('RGBA', (w * ss, h * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([pad * ss, pad * ss, (pad + 2 * rx) * ss, (pad + 2 * ry) * ss],
              outline=color + (int(255 * alpha),), width=int(width * ss))
    arr = np.asarray(im.resize((w, h), Image.LANCZOS))
    _ring_cache[key] = arr
    return arr


def disc_mask(W, H, cx, cy, r):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
    return np.clip((r - d), 0, 1.5) / 1.5  # borda suave de ~1px, 0..1


def disc_region(frame, cx, cy, r, color, alpha, glow=0.0):
    """Disco com gradiente radial translúcido (região limitada)."""
    H, W = frame.shape[:2]
    x0, y0, x1, y1 = int(max(cx - r - 2, 0)), int(max(cy - r - 2, 0)), int(min(cx + r + 2, W)), int(min(cy + r + 2, H))
    if x1 <= x0 or y1 <= y0:
        return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
    m = np.clip(r - d, 0, 1.5) / 1.5
    g = (1 - np.clip(d / r, 0, 1)) ** 1.5
    a = (m * alpha * (0.55 + 0.45 * g))[..., None]
    col = np.array(color, np.float32)
    frame[y0:y1, x0:x1] = frame[y0:y1, x0:x1] * (1 - a) + col * a
    if glow:
        add_glow(frame, cx, cy, r * 1.35, C['gold'], glow)


def paste_ring(frame, cx, cy, rx, ry, width, color, alpha=1.0, op=1.0):
    t = ring_tile(rx, ry, width, color, alpha)
    blit_f(frame, t, cx, cy, op)


def blit_f(frame, layer, cx, cy, opacity=1.0):
    """versão float32 de blit (centro)."""
    H, W = frame.shape[:2]
    h, w = layer.shape[:2]
    x, y = int(cx - w / 2), int(cy - h / 2)
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0 or opacity <= 0.003:
        return
    L = layer[y0 - y:y1 - y, x0 - x:x1 - x]
    a = (L[..., 3:4].astype(np.float32) / 255.0) * opacity
    frame[y0:y1, x0:x1] = frame[y0:y1, x0:x1] * (1 - a) + L[..., :3].astype(np.float32) * a


def put_text(frame, txt, cx, cy, size, rs, op=1.0, fname='cormorant', color=None, tracking=0, wght=500,
             maxw=900, rise=0.0, **kw):
    color = color or C['cream']
    lay = text_layer(txt, fname, size * rs, color, tracking * rs, maxw * rs, wght, **kw)
    blit_f(frame, lay, cx, cy + rise, op)


def fade_at(u, t_in, dur=0.7):
    return ease((u - t_in) / dur)


class CardScene(Scene):
    """kind: circuits | dual | capex"""

    def __init__(self, t0, dur, kind, fade=0.9, **kw):
        super().__init__(t0, dur, fade)
        self.kind, self.kw = kind, kw

    def render(self, u, ctx):
        f = moss_bg(ctx, u)
        getattr(self, 'draw_' + self.kind)(f, u, ctx)
        return f

    # --- layout util
    def area(self, ctx):
        return ctx.H * 0.12, ctx.H * ctx.cb

    def draw_circuits(self, f, u, ctx):
        W, H, rs = ctx.W, ctx.H, ctx.rs
        kw = self.kw
        y0, y1 = self.area(ctx)
        g = ease_out
        put_text(f, kw.get('title', 'ZION WELLNESS CLUB'), W / 2, y0 + 20 * rs, 70 if not ctx.wide else 76, rs,
                 g((u - 0.2) / 0.9), tracking=7, wght=600, maxw=W / rs * 0.9, rise=(1 - g((u - 0.2) / 0.9)) * 22 * rs)
        put_text(f, 'PERSPECTIVA DO PROJETO', W / 2, y0 + 100 * rs, 24, rs, g((u - 0.5) / 0.8), fname='aventa',
                 color=C['gold'], tracking=6, wght=500)
        if ctx.wide:
            centers = [(W * (0.22 + 0.28 * i), H * 0.47) for i in range(3)]
            rx = W * 0.115
        else:
            sp = (y1 - y0) * 0.215
            centers = [(W / 2, y0 + 200 * rs * (1.0 if ctx.vertical else 0.75) + sp * i) for i in range(3)]
            rx = W * 0.22
        ry = rx * 0.40
        for i, (cx, cy) in enumerate(centers):
            tt = 0.9 + 0.55 * i
            a = g((u - tt) / 0.9)
            bob = math.sin(u * 1.1 + i * 1.7) * 7 * rs
            sc_ = 0.7 + 0.3 * a
            disc_region(f, cx, cy + bob, rx * sc_ * 0.98, C['moss'], 0.0)  # reserva
            # elipse preenchida suave (perspectiva)
            add_glow(f, cx, cy + bob, rx * 1.5, C['gold'], 0.10 * a)
            paste_ring(f, cx, cy + bob, rx * sc_, ry * sc_, max(3 * rs, 2), C['gold'], 0.95, a)
            paste_ring(f, cx, cy + bob + 12 * rs, rx * sc_ * 0.78, ry * sc_ * 0.78, max(2 * rs, 1), C['sand'], 0.55, a)
            put_text(f, f'CIRCUITO {i + 1:02d}', cx, cy + bob, 25, rs, a, fname='aventa', color=C['cream'],
                     tracking=5, wght=500)
        items = ['Sauna', 'Ducha', 'Imersão gelada', 'Descanso', 'Massagem']
        if ctx.wide:
            lyc = H * 0.70
            txt = '  ·  '.join(items)
            for k, it in enumerate(items):
                a = g((u - (2.6 + 0.35 * k)) / 0.6)
                put_text(f, it, W * (0.14 + 0.18 * k), lyc, 46, rs, a, color=C['cream'], wght=500, maxw=500)
        else:
            base = centers[-1][1] + ry * 2.0 + 70 * rs
            put_text(f, 'Em cada circuito, de forma privativa', W / 2, base, 26, rs, g((u - 2.4) / 0.7), fname='aventa',
                     color=C['sand'], tracking=2, wght=400, maxw=W / rs * 0.9)
            line = '  ·  '.join(items[:3])
            line2 = '  ·  '.join(items[3:])
            put_text(f, line, W / 2, base + 62 * rs, 44, rs, g((u - 2.8) / 0.7), wght=500, maxw=W / rs * 0.94)
            put_text(f, line2, W / 2, base + 120 * rs, 44, rs, g((u - 3.3) / 0.7), wght=500, maxw=W / rs * 0.94)
        put_text(f, 'Até duas pessoas por circuito', W / 2, y1 - (10 if not ctx.wide else -10) * rs, 28, rs,
                 g((u - 3.8) / 0.7), fname='aventa', color=C['gold'], tracking=3, wght=400, maxw=W / rs * 0.9)

    def draw_dual(self, f, u, ctx):
        W, H, rs = ctx.W, ctx.H, ctx.rs
        kw = self.kw
        y0, y1 = self.area(ctx)
        g = ease_out
        put_text(f, kw.get('headline', 'GLAMPING + WELLNESS'), W / 2, y0 + 30 * rs, 56, rs, g((u - 0.1) / 0.9),
                 tracking=6, wght=600, maxw=W / rs * 0.88, rise=(1 - g((u - 0.1) / 0.9)) * 20 * rs)
        if ctx.wide:
            A, B = (W * 0.30, H * 0.50), (W * 0.70, H * 0.50)
            r = H * 0.25
        else:
            A, B = (W / 2, y0 + (y1 - y0) * 0.30), (W / 2, y0 + (y1 - y0) * 0.78)
            r = min(W * 0.25, (y1 - y0) * 0.19)
        for i, (c, title, sub, tag) in enumerate([(A, kw.get('a_title', 'ZION BUBBLE\nGLAMPING'), kw.get('a_sub', 'Hospedagem de experiências'), None),
                                                  (B, kw.get('b_title', 'ZION WELLNESS\nCLUB'), kw.get('b_sub', 'Bem-estar'), 'PERSPECTIVA DO PROJETO')]):
            a = g((u - (0.6 + 0.6 * i)) / 1.0)
            bob = math.sin(u * 1.0 + i * 2.2) * 8 * rs
            rr = r * (0.8 + 0.2 * a)
            disc_region(f, c[0], c[1] + bob, rr, C['moss'] if i == 0 else C['earth'], 0.55 * a, glow=0.12 * a)
            paste_ring(f, c[0], c[1] + bob, rr, rr, max(3 * rs, 2), C['gold'], 0.9, a)
            put_text(f, title, c[0], c[1] + bob - 18 * rs, 40, rs, a, tracking=3, wght=600, maxw=r * 1.7 / rs, leading=1.08)
            put_text(f, sub, c[0], c[1] + bob + 52 * rs, 24, rs, a, fname='aventa', color=C['sand'], tracking=1, wght=400,
                     maxw=r * 1.7 / rs)
            if tag:
                put_text(f, tag, c[0], c[1] + bob + r * 0.62, 19, rs, a, fname='aventa', color=C['gold'], tracking=4, wght=500,
                         maxw=r * 1.8 / rs)
        # conexão
        la = g((u - 1.6) / 1.2)
        mx, my = (A[0] + B[0]) / 2, (A[1] + B[1]) / 2
        if ctx.wide:
            L = (B[0] - A[0] - 2 * r) * la
            x0 = mx - L / 2
            f[int(my) - 1:int(my) + 1, int(x0):int(x0 + L)] = np.array(C['gold'], np.float32)
        else:
            L = (B[1] - A[1] - 2 * r) * la
            yy0 = my - L / 2
            f[int(yy0):int(yy0 + L), int(mx) - 1:int(mx) + 1] = np.array(C['gold'], np.float32)
        put_text(f, '+', mx, my, 64, rs, la, color=C['gold'], wght=500)
        put_text(f, 'ZION COLLECTION', W / 2, y1 + (4 if not ctx.wide else 10) * rs, 30, rs, g((u - 2.4) / 0.9),
                 fname='aventa', color=C['gold'], tracking=9, wght=500)

    def draw_capex(self, f, u, ctx):
        W, H, rs = ctx.W, ctx.H, ctx.rs
        g = ease_out
        y0, y1 = self.area(ctx)
        put_text(f, 'CAPITAL + EXPERIÊNCIA OPERACIONAL', W / 2, y0 + 30 * rs, 50, rs, g((u - 0.1) / 0.9), tracking=5,
                 wght=600, maxw=W / rs * 0.86, rise=(1 - g((u - 0.1) / 0.9)) * 20 * rs)
        if ctx.wide:
            r = H * 0.25
            cA0, cA1 = (W * 0.18, H * 0.52), (W * 0.405, H * 0.52)
            cB0, cB1 = (W * 0.82, H * 0.52), (W * 0.595, H * 0.52)
        else:
            r = W * 0.20
            mid = y0 + (y1 - y0) * 0.56
            cA0, cA1 = (W / 2, mid - r * 1.25), (W / 2, mid - r * 0.62)
            cB0, cB1 = (W / 2, mid + r * 1.25), (W / 2, mid + r * 0.62)
        p = ease((u - 0.6) / 2.2)
        cA = (cA0[0] + (cA1[0] - cA0[0]) * p, cA0[1] + (cA1[1] - cA0[1]) * p)
        cB = (cB0[0] + (cB1[0] - cB0[0]) * p, cB0[1] + (cB1[1] - cB0[1]) * p)
        a_in = g((u - 0.4) / 0.9)
        rr = r * (0.85 + 0.15 * a_in)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        mA = np.clip(rr - np.sqrt((xx - cA[0]) ** 2 + (yy - cA[1]) ** 2), 0, 1.5) / 1.5
        mB = np.clip(rr - np.sqrt((xx - cB[0]) ** 2 + (yy - cB[1]) ** 2), 0, 1.5) / 1.5
        lens = mA * mB
        colA, colB, colL = np.array(C['earth'], np.float32), np.array(C['sand'], np.float32), np.array(C['gold'], np.float32)
        aA, aB = (mA * 0.55 * a_in)[..., None], (mB * 0.45 * a_in)[..., None]
        f[:] = f * (1 - aA) + colA * aA
        f[:] = f * (1 - aB) + colB * aB
        aL = (lens * 0.6 * ease((u - 2.4) / 1.2))[..., None]
        f[:] = f * (1 - aL) + colL * aL
        paste_ring(f, cA[0], cA[1], rr, rr, max(3 * rs, 2), C['gold'], 0.9, a_in)
        paste_ring(f, cB[0], cB[1], rr, rr, max(3 * rs, 2), C['gold'], 0.9, a_in)
        # rótulos
        if ctx.wide:
            tA, tB = (cA[0] - r * 0.35, cA[1]), (cB[0] + r * 0.35, cB[1])
        else:
            tA, tB = (cA[0], cA[1] - r * 0.45), (cB[0], cB[1] + r * 0.45)
        put_text(f, 'CAPITAL', tA[0], tA[1], 40, rs, a_in, tracking=6, wght=600, color=C['cream'])
        put_text(f, 'EXPERIÊNCIA\nOPERACIONAL', tB[0], tB[1], 42, rs, a_in, tracking=4, wght=600, color=C['cream'], leading=1.1)
        ml = ((cA[0] + cB[0]) / 2, (cA[1] + cB[1]) / 2)
        la = ease((u - 3.0) / 0.9)
        put_text(f, 'SOCIEDADE', ml[0], ml[1], 26, rs, la, fname='aventa', color=C['black'], tracking=6, wght=700, shadow=0)
        put_text(f, 'Condições apresentadas aos interessados', W / 2, y1 + (4 if not ctx.wide else 20) * rs, 25, rs,
                 g((u - 3.8) / 0.8), fname='aventa', color=C['sand'], tracking=2, wght=400, maxw=W / rs * 0.9)


class EndCard(Scene):
    def __init__(self, t0, dur, fade=0.7):
        super().__init__(t0, dur, fade)

    def render(self, u, ctx):
        W, H, rs = ctx.W, ctx.H, ctx.rs
        f = moss_bg(ctx, u + 4)
        g = ease_out
        cy0 = H * (0.30 if not ctx.wide else 0.27)
        la = g(u / 0.9)
        lw = W * 0.5
        put_text(f, 'ZION\nCOLLECTION' if not ctx.wide else 'ZION COLLECTION', W / 2, cy0 - (1 - la) * 18 * rs + 20 * rs,
                 104 if not ctx.wide else 96, rs, la, tracking=10, wght=600, leading=1.05, maxw=W / rs * 0.92)
        put_text(f, 'GLAMPING & WELLNESS', W / 2, cy0 + (182 if not ctx.wide else 100) * rs, 28, rs, g((u - 0.5) / 0.8), fname='aventa',
                 color=C['gold'], tracking=10, wght=500)
        ly = cy0 + (232 if not ctx.wide else 150) * rs
        la2 = g((u - 0.9) / 0.8)
        L = W * 0.12 * la2
        f[int(ly):int(ly) + 2, int(W / 2 - L):int(W / 2 + L)] = np.array(C['gold'], np.float32)
        put_text(f, 'FAÇA PARTE DA\nNOSSA EXPANSÃO.', W / 2, ly + (150 if not ctx.wide else 130) * rs, 78 if not ctx.wide else 70, rs,
                 g((u - 1.2) / 0.9), tracking=5, wght=600, leading=1.12, maxw=W / rs * 0.9,
                 rise=(1 - g((u - 1.2) / 0.9)) * 20 * rs)
        put_text(f, 'Preencha o formulário e conheça\nnossa proposta de sociedade.', W / 2, ly + (330 if not ctx.wide else 290) * rs, 34, rs,
                 g((u - 2.0) / 0.9), fname='aventa', color=C['cream'], wght=400, leading=1.4, maxw=W / rs * 0.86)
        put_text(f, 'Sem promessa de retorno. Condições conforme a proposta de cada projeto.', W / 2, H * (0.80 if not ctx.wide else 0.90), 20, rs,
                 g((u - 2.6) / 0.9) * 0.8, fname='aventa', color=C['sand'], wght=300, maxw=W / rs * 0.86)
        return f


# ---------- Overlays ----------
class Over:
    def __init__(self, kind, text, t0, t1, **kw):
        self.kind, self.text, self.t0, self.t1, self.kw = kind, text, t0, t1, kw


def over_opacity(o, t, fin=0.7, fout=0.6):
    fin = o.kw.get('fin', fin)
    fout = o.kw.get('fout', fout)
    if t < o.t0 or t > o.t1:
        return 0.0
    return min(ease((t - o.t0) / fin), ease((o.t1 - t) / fout))


def draw_overlay(frame, o, t, ctx):
    op = over_opacity(o, t)
    if op <= 0:
        return
    W, H, rs = ctx.W, ctx.H, ctx.rs
    kw = o.kw
    if o.kind == 'big':
        size = kw.get('size', 84) if not ctx.wide else kw.get('size', 84) * 0.9
        lay = text_layer(o.text, 'cormorant', size * rs, C['cream'], 6 * rs, W * (0.86 if not ctx.wide else 0.72), 600, shadow=0.75)
        rise = (1 - ease_out((t - o.t0) / 0.9)) * 26 * rs
        blit(frame, lay, W / 2, H * kw.get('y', 0.40) + rise, op)
    elif o.kind == 'gold':
        lay = text_layer(o.text, 'aventa', kw.get('size', 30) * rs, C['gold'], 8 * rs, W * 0.86, 500, shadow=0.7)
        blit(frame, lay, W / 2, H * kw.get('y', 0.30), op)
    elif o.kind == 'tag':
        lay = text_layer(o.text, 'aventa', 21 * rs, C['cream'], 4 * rs, W * 0.8, 500, shadow=0.8, align='left')
        yy = H * (0.135 if ctx.vertical else 0.07)
        blit(frame, lay, W * 0.07, yy, op * 0.9, anchor='tl')
    elif o.kind == 'logo':
        lay = text_layer('ZION COLLECTION', 'cormorant', 100 * rs, C['cream'], 10 * rs, W * 0.92, 600, shadow=0.8)
        blit(frame, lay, W / 2, H * kw.get('y', 0.5) + (1 - ease_out((t - o.t0) / 1.0)) * 20 * rs, op)
    elif o.kind == 'list':
        # lista cinética: itens aparecem em sequência
        items = o.text.split('|')
        n = len(items)
        span = (o.t1 - o.t0 - 0.6)
        for i, it in enumerate(items):
            ti = o.t0 + span * i / n
            a = min(ease((t - ti) / 0.5), ease((o.t1 - t) / 0.5))
            if a <= 0:
                continue
            lay = text_layer(it, 'cormorant', 54 * rs, C['cream'], 4 * rs, W * 0.94, 600, shadow=0.8)
            y = H * kw.get('y', 0.40) + (i - (n - 1) / 2) * 92 * rs
            blit(frame, lay, W / 2, y + (1 - ease_out((t - ti) / 0.6)) * 14 * rs, a)
    elif o.kind == 'sub':
        lay = text_layer(o.text, 'aventa', 38 * rs, C['cream'], 0, W * (0.86 if not ctx.wide else 0.66), 500,
                         shadow=0.9, stroke=max(int(3 * rs), 1), leading=1.22)
        blit(frame, lay, W / 2, H * ctx.sub_y, op)


# ---------- Compositor ----------
def render_video(spec, ctx, out_path, audio_path, total, log=None, preview_times=None):
    W, H = ctx.W, ctx.H
    scenes = sorted(spec['scenes'], key=lambda s: s.t0)
    for i, s in enumerate(scenes):
        s.t_ext = (scenes[i + 1].t0 + scenes[i + 1].fade) if i + 1 < len(scenes) else s.t1 + 1.0
    overs = spec['overs']
    nfr = int(math.ceil(total * FPS))
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-i', audio_path, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '22',
           '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart',
           '-t', f'{total:.3f}', out_path]
    proc = None
    stills = {}
    if preview_times is None:
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    frames_iter = range(nfr) if preview_times is None else [int(p * FPS) for p in preview_times]
    for i in frames_iter:
        t = i / FPS
        fr = None
        active = [s for s in scenes if s.t0 <= t < s.t_ext]
        if not active:
            active = [scenes[-1]]
        for s in active:
            img = s.render(t - s.t0, ctx)
            a = ease((t - s.t0) / s.fade) if s.t0 > 0 else 1.0
            fr = img if fr is None else fr * (1 - a) + img * a
        scrim = 0.0
        for o in overs:
            if o.kw.get('scrim') and o.kind in ('big', 'list', 'logo'):
                scrim = max(scrim, over_opacity(o, t) * o.kw['scrim'])
        if scrim:
            fr = fr * (1 - scrim)
        fr = fr * vignette(W, H) * bottom_grad(W, H, ctx.sub_y)
        u8 = np.clip(fr, 0, 255).astype(np.uint8)
        u8 = np.stack([LUT[0][u8[..., 0]], LUT[1][u8[..., 1]], LUT[2][u8[..., 2]]], -1)
        gr = grain(W, H, i)
        u8 = np.clip(u8.astype(np.float32) + gr, 0, 255).astype(np.uint8)
        # tags automáticas de cena real
        for o in overs:
            draw_overlay(u8, o, t, ctx)
        # fade final
        fo = ease((total - t) / 0.7)
        if fo < 1:
            u8 = (u8.astype(np.float32) * fo).astype(np.uint8)
        if preview_times is None:
            proc.stdin.write(u8.tobytes())
            if log and i % 300 == 0:
                log(f'{i}/{nfr}')
        else:
            stills[i] = Image.fromarray(u8)
    if proc:
        proc.stdin.close()
        proc.wait()
    return stills
