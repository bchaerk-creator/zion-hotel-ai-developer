"""Motor visual procedural (NumPy). Tudo é função de DIREÇÃO do raio, então a mesma cena
renderiza em câmera plana 16:9, vertical 9:16 e FULLDOME (fisheye equidistante real)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from zfs_common import smoothstep

# ---------------------------------------------------------------- câmeras
def _rot(yaw, pitch):
    cy, sy, cp, sp = np.cos(yaw), np.sin(yaw), np.cos(pitch), np.sin(pitch)
    fwd = np.array([sy * cp, sp, cy * cp])
    right = np.array([cy, 0.0, -sy])
    up = np.cross(fwd, right)
    return right, up, fwd

class Camera:
    """kind: 'persp' (hfov em graus) | 'fisheye' (equidistante 180°, centro = zênite da cúpula).
    Para a cúpula, `pitch` inclina o zênite da cúpula para cima do horizonte da cena (parâmetro de calibração)."""
    def __init__(self, kind, W, H, hfov=100.0, yaw=0.0, pitch=0.0):
        self.kind, self.W, self.H, self.hfov = kind, W, H, hfov
        self.right, self.up, self.fwd = _rot(np.radians(yaw), np.radians(pitch))
        self.f = (W / 2) / np.tan(np.radians(hfov) / 2) if kind == "persp" else None
        self.R = min(W, H) / 2.0
        self.mask = None

    def rays(self):
        W, H = self.W, self.H
        xs = (np.arange(W, dtype=np.float32) + 0.5 - W / 2)
        ys = (np.arange(H, dtype=np.float32) + 0.5 - H / 2)
        X, Y = np.meshgrid(xs, -ys)
        if self.kind == "persp":
            d = X[..., None] * self.right + Y[..., None] * self.up + self.f * self.fwd
            d /= np.linalg.norm(d, axis=-1, keepdims=True)
        else:  # fisheye equidistante: r = θ/(π/2) · R ; θ medido a partir do zênite da cúpula (fwd)
            r = np.hypot(X, Y) / self.R
            th = r * (np.pi / 2)
            ph = np.arctan2(Y, X)
            s = np.sin(th)
            d = (s * np.cos(ph))[..., None] * self.right + (s * np.sin(ph))[..., None] * self.up \
                + np.cos(th)[..., None] * self.fwd
            self.mask = (r <= 1.0).astype(np.float32)
        return d.astype(np.float32)

    def project(self, P):
        """P: (N,3) vetores relativos à câmera → (px, py, ppr) = pixel x,y e pixels-por-radiano; ok=visível."""
        dist = np.linalg.norm(P, axis=1) + 1e-9
        d = P / dist[:, None]
        a, b, c = d @ self.right, d @ self.up, d @ self.fwd
        if self.kind == "persp":
            ok = c > 0.05
            cc = np.where(ok, c, 1)
            px = self.W / 2 + self.f * a / cc
            py = self.H / 2 - self.f * b / cc
            ppr = self.f / np.maximum(cc, 0.05)
        else:
            th = np.arccos(np.clip(c, -1, 1))
            ok = th < np.pi / 2 * 0.995
            ph = np.arctan2(b, a)
            r = th / (np.pi / 2) * self.R
            px = self.W / 2 + r * np.cos(ph)
            py = self.H / 2 - r * np.sin(ph)
            ppr = np.full_like(px, self.R / (np.pi / 2))
        return px, py, ppr, ok, dist

# ---------------------------------------------------------------- texturas tileáveis
def make_tex(n, beta, seed, octave_cut=None):
    """Ruído tileável 1/f^beta via FFT. Retorna float32 normalizado em ~[-1,1]."""
    rng = np.random.default_rng(seed)
    fx = np.fft.fftfreq(n)[:, None]; fy = np.fft.rfftfreq(n)[None, :]
    f = np.sqrt(fx ** 2 + fy ** 2); f[0, 0] = 1
    spec = (rng.standard_normal((n, n // 2 + 1)) + 1j * rng.standard_normal((n, n // 2 + 1))) / f ** (beta / 2)
    spec[0, 0] = 0
    if octave_cut:
        spec *= (f < octave_cut)
    t = np.fft.irfft2(spec, s=(n, n))
    t /= (np.abs(t).max() + 1e-9)
    return t.astype(np.float32)

def sample(tex, u, v):
    """Amostragem bilinear tileável. u,v em unidades de texel (arrays)."""
    n = tex.shape[0]
    u0 = np.floor(u); v0 = np.floor(v)
    fu = (u - u0).astype(np.float32); fv = (v - v0).astype(np.float32)
    i0 = (u0.astype(np.int32)) % n; j0 = (v0.astype(np.int32)) % n
    i1 = (i0 + 1) % n; j1 = (j0 + 1) % n
    a = tex[j0, i0]; b = tex[j0, i1]; c = tex[j1, i0]; d = tex[j1, i1]
    return (a * (1 - fu) + b * fu) * (1 - fv) + (c * (1 - fu) + d * fu) * fv

def grad_tex(tex):
    gx = (np.roll(tex, -1, 1) - np.roll(tex, 1, 1)) * 0.5
    gy = (np.roll(tex, -1, 0) - np.roll(tex, 1, 0)) * 0.5
    m = max(np.abs(gx).max(), np.abs(gy).max()) + 1e-9
    return (gx / m).astype(np.float32), (gy / m).astype(np.float32)

# ---------------------------------------------------------------- utilidades de cor
def tonemap(c, exposure=1.0):
    """Filmic suave (Hable-lite) + gamma sRGB."""
    c = np.maximum(c * exposure, 0)
    a, b, cc, d, e = 2.51, 0.03, 2.43, 0.59, 0.14
    c = np.clip((c * (a * c + b)) / (c * (cc * c + d) + e), 0, 1)
    return np.power(c, 1 / 2.2)

def normalize(v):
    return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-9)

def to_img(rgb01):
    return np.clip(rgb01 * 255 + 0.5, 0, 255).astype(np.uint8)

# ---------------------------------------------------------------- sprites (PIL, supersample 2x)
class SpriteLayer:
    def __init__(self, W, H, ss=2):
        self.W, self.H, self.ss = W, H, ss
        self.img = Image.new("RGBA", (W * ss, H * ss), (0, 0, 0, 0))
        self.dr = ImageDraw.Draw(self.img)

    def poly(self, pts, color, alpha):
        s = self.ss
        self.dr.polygon([(x * s, y * s) for x, y in pts], fill=(*color, int(alpha)))

    def ellipse(self, cx, cy, rx, ry, color, alpha, ang=0.0):
        n = 14
        t = np.linspace(0, 2 * np.pi, n, endpoint=False)
        ca, sa = np.cos(ang), np.sin(ang)
        pts = [(cx + rx * np.cos(a) * ca - ry * np.sin(a) * sa, cy + rx * np.cos(a) * sa + ry * np.sin(a) * ca) for a in t]
        self.poly(pts, color, alpha)

    def blur(self, r):
        self.img = self.img.filter(ImageFilter.GaussianBlur(r * self.ss))

    def composite(self, base_u8):
        im = self.img.resize((self.W, self.H), Image.LANCZOS) if self.ss != 1 else self.img
        a = np.asarray(im).astype(np.float32) / 255.0
        al = a[..., 3:4]
        base = base_u8.astype(np.float32) / 255.0
        out = base * (1 - al) + a[..., :3] * al
        return out
