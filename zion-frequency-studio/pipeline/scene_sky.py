"""Cenas procedurais baseadas em céu/abstração: UNIVERSE, AURORA, DEEP RELAX, PURE. Tudo é função da direção do raio
(plana, vertical ou fulldome fisheye). Protótipos procedurais — não são cinematografia final."""
import numpy as np
from PIL import Image, ImageFilter
from zfs_common import keyframes, smoothstep
from visual_engine import Camera, make_tex, sample, tonemap, to_img, SpriteLayer, _rot

_T = {}
def tex():
    if not _T:
        for i, (n, b) in enumerate([(512, 2.4), (512, 2.9), (256, 2.0), (512, 1.6)]):
            _T[i] = make_tex(n, b, 40 + i)
        _T["ridge"] = 1 - np.abs(make_tex(512, 1.9, 99))
    return _T

def hsh(x, y, k=0.0):
    v = np.sin(x * 127.1 + y * 311.7 + k * 74.7) * 43758.5453
    return v - np.floor(v)

def tri(dx, dy, dz, ti, scale, ox=0.0):
    """Ruído triplanar sobre a esfera (sem emendas visíveis)."""
    T = tex()[ti]
    wx, wy, wz = np.abs(dx) ** 4, np.abs(dy) ** 4, np.abs(dz) ** 4
    s = wx + wy + wz + 1e-9
    f = lambda a, b: sample(T, (a * scale + ox).astype(np.float32), (b * scale).astype(np.float32))
    return (f(dy, dz) * wx + f(dx, dz) * wy + f(dx, dy) * wz) / s

def fbm(dx, dy, dz, scale, ox=0.0, oct=3, ti=0):
    v, a, tot = 0.0, 1.0, 0.0
    for o in range(oct):
        v = v + a * tri(dx, dy, dz, (ti + o) % 3, scale * (2.03 ** o), ox + 17.0 * o)
        tot += a; a *= 0.5
    return v / tot

def stars(dx, dy, dz, t, ppr, density=0.16, cell=0.011, sigma_px=0.85, gain=1.0, rate=0.0):
    density = density * 0.30
    sigma_px = sigma_px * 0.8
    az = np.arctan2(dx, dz) + rate * t
    el = np.arcsin(np.clip(dy, -1, 1))
    ce = np.cos(el)
    u = az * ce / cell; v = el / cell
    cx, cy = np.floor(u), np.floor(v)
    h1 = hsh(cx, cy, 1); h2 = 0.28 + 0.44 * hsh(cx, cy, 2); h3 = 0.28 + 0.44 * hsh(cx, cy, 3); h4 = hsh(cx, cy, 4); h5 = hsh(cx, cy, 5)
    pres = (h1 < density).astype(np.float32)
    sg = sigma_px / (cell * ppr)
    d2 = (u - cx - h2) ** 2 + (v - cy - h3) ** 2
    amp = pres * (0.04 + 0.96 * h4 ** 7.0) * 2.2 * np.exp(-d2 / (2 * sg * sg + 1e-6)) * (0.85 + 0.15 * np.sin(t * 0.35 + h5 * 60))
    col = np.stack([0.75 + 0.25 * h5, 0.82 + 0.1 * h5, 1.0 - 0.25 * h5], -1)
    return amp[..., None] * col * gain

def ppr_of(cam):
    return cam.f if cam.kind == "persp" else cam.R / (np.pi / 2)

def bloom(img, cam, amt=0.4, thr=0.7):
    lum = img.mean(-1)
    b = np.clip((lum - thr) * 3.0, 0, 1)[..., None] * img
    sm = Image.fromarray(to_img(b)).resize((max(2, cam.W // 8), max(2, cam.H // 8)), Image.BILINEAR).filter(ImageFilter.GaussianBlur(3.5))
    sm = sm.resize((cam.W, cam.H), Image.BICUBIC)
    return np.clip(img + np.asarray(sm, np.float32) / 255.0 * amt, 0, 1)

def vignette(img, cam, k=0.22):
    if cam.kind != "persp":
        return img
    h, w = img.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    r2 = ((xx - w / 2) / (w / 2)) ** 2 * .55 + ((yy - h / 2) / (h / 2)) ** 2 * .65
    return img * (1 - k * np.clip(r2, 0, 1.4))[..., None]

def orient(cam, yaw, pitch, dome_pitch):
    if cam.kind == "persp":
        cam.right, cam.up, cam.fwd = _rot(np.radians(yaw), np.radians(pitch))
    else:
        import os as _os
        cam.right, cam.up, cam.fwd = _rot(np.radians(yaw * 0.6), np.radians(float(_os.environ.get('ZFS_DOME_PITCH', dome_pitch))))
    return cam.rays()

def finish(cam, col, exposure=1.0, bl=0.4, thr=0.7, vig=0.22):
    img = tonemap(col, exposure)
    img = bloom(img, cam, bl, thr)
    img = vignette(img, cam, vig)
    if cam.kind == "fisheye" and cam.mask is not None:
        img = img * cam.mask[..., None]
    return img

# ======================================================================= UNIVERSE
def universe_frame(cam, t, D):
    u = t / D
    r = orient(cam, 0.045 * t, 18 + 6 * np.sin(t / 211.0), 62)
    dx, dy, dz = r[..., 0], r[..., 1], r[..., 2]
    ppr = ppr_of(cam)
    I = float(keyframes([(0, 0.0), (.04, .55), (.12, .8), (.4, 1.0), (.8, .95), (.95, .5), (1, .0)], u))
    # céu base
    col = np.zeros(dx.shape + (3,), np.float32) + np.array([0.004, 0.006, 0.014], np.float32)
    # Via Láctea
    n_mw = np.array([0.35, 0.80, -0.48]); n_mw /= np.linalg.norm(n_mw)
    dm = dx * n_mw[0] + dy * n_mw[1] + dz * n_mw[2]
    band = np.exp(-dm * dm / (2 * 0.085 ** 2))
    dust = fbm(dx, dy, dz, 3.2, t * 0.02, 4, 0)
    lanes = smoothstep(0.0, 0.5, dust)
    mw = band * (0.55 + 0.7 * fbm(dx, dy, dz, 5.0, 3.0, 3, 1)) * (1 - 0.65 * lanes)
    col += np.array([0.12, 0.13, 0.20], np.float32) * np.clip(mw, 0, 1.4)[..., None] * 0.8
    # nebulosas coloridas (fases)
    neb_w = float(keyframes([(0, 0.0), (.10, 0.15), (.2, 0.9), (.45, 1.0), (.8, 0.7), (1, 0.2)], u))
    for (dirv, c1, c2, w, s) in [((0.6, 0.35, 0.72), (0.9, 0.18, 0.55), (0.25, 0.30, 0.95), 0.34, 2.6),
                                 ((-0.55, 0.45, 0.70), (0.15, 0.55, 0.95), (0.55, 0.20, 0.85), 0.30, 3.1),
                                 ((0.05, -0.15, -0.98), (1.0, 0.65, 0.25), (0.8, 0.25, 0.35), 0.38, 2.2)]:
        v = np.array(dirv); v /= np.linalg.norm(v)
        dd = dx * v[0] + dy * v[1] + dz * v[2]
        msk = np.exp(-(1 - dd) / (w * w))
        shape = np.clip(fbm(dx, dy, dz, s, t * 0.01 + 5, 4, 1) * 0.8 + 0.5, 0, 1) ** 1.8
        mix = np.clip(fbm(dx, dy, dz, s * 1.7, 9, 2, 2) * 0.6 + 0.5, 0, 1)[..., None]
        c = np.array(c1, np.float32) * (1 - mix) + np.array(c2, np.float32) * mix
        col += c * (msk * shape * neb_w * 0.30)[..., None]
    # estrelas (duas camadas em parallax)
    beta1, beta2 = 0.10 * np.sin(t / 130.0), 0.2 * np.sin(t / 170.0 + 1)
    f = cam.fwd
    for (beta, cell, dens, gain, rate) in [(beta1, 0.011, 0.14, 1.0, 0.0), (beta2, 0.021, 0.10, 1.5, 0.0004)]:
        sx, sy, sz = dx + beta * f[0], dy + beta * f[1], dz + beta * f[2]
        nrm = 1 / np.sqrt(sx * sx + sy * sy + sz * sz)
        col += stars(sx * nrm, sy * nrm, sz * nrm, t, ppr, dens, cell, 0.85, gain * (0.3 + 0.7 * I), rate)
    # galáxia espiral
    gv = np.array([-0.25, 0.28, 0.93]); gv /= np.linalg.norm(gv)
    e1 = np.cross(gv, [0, 1, 0]); e1 /= np.linalg.norm(e1); e2 = np.cross(gv, e1)
    dg = dx * gv[0] + dy * gv[1] + dz * gv[2]
    gw = float(keyframes([(0, 0), (.30, 0.0), (.42, 1.0), (.62, 1.0), (.78, 0.0), (1, 0)], u))
    if gw > 0.01:
        X = (dx * e1[0] + dy * e1[1] + dz * e1[2]) / np.maximum(dg, 0.2)
        Y = (dx * e2[0] + dy * e2[1] + dz * e2[2]) / np.maximum(dg, 0.2)
        ang = 0.5
        Xr, Yr = X * np.cos(ang) - Y * np.sin(ang), X * np.sin(ang) + Y * np.cos(ang)
        sc = 0.10 * (0.8 + 0.4 * smoothstep(.3, .6, u))
        rr = np.hypot(Xr / sc, Yr / (sc * 0.42)); th = np.arctan2(Yr / (sc * 0.42), Xr / sc)
        arms = 0.5 + 0.5 * np.cos(2 * th - 3.2 * np.log(rr + 0.15) + t * 0.01)
        gal = np.exp(-rr * 1.2) * (0.35 + 0.65 * arms) + 1.2 * np.exp(-rr * rr * 18)
        gal *= (dg > 0.2) * gw
        col += (np.array([1.0, 0.86, 0.66], np.float32) * np.exp(-rr * rr * 6)[..., None] + np.array([0.5, 0.65, 1.0], np.float32) * (1 - np.exp(-rr * rr * 6))[..., None]) * (gal * 0.55)[..., None]
    # Saturno
    sw = float(keyframes([(0, 0), (.36, 0.0), (.40, 1.0), (.64, 1.0), (.80, 0.0), (1, 0)], u))
    if sw > 0.01:
        pv = np.array([0.30, 0.18, 0.93]); pv /= np.linalg.norm(pv)
        p1 = np.cross(pv, [0, 1, 0]); p1 /= np.linalg.norm(p1); p2 = np.cross(pv, p1)
        dp = dx * pv[0] + dy * pv[1] + dz * pv[2]
        gx = (dx * p1[0] + dy * p1[1] + dz * p1[2]) / np.maximum(dp, 0.2)
        gy = (dx * p2[0] + dy * p2[1] + dz * p2[2]) / np.maximum(dp, 0.2)
        rho = 0.016 + 0.095 * float(smoothstep(.36, .62, u)) * (1 - 0.7 * float(smoothstep(.64, .80, u)))
        tilt = np.radians(24); ca, sa = np.cos(-0.35), np.sin(-0.35)
        X, Y = (gx * ca - gy * sa) / rho, (gx * sa + gy * ca) / rho
        r2 = X * X + Y * Y
        # esfera
        disc = r2 < 1.0
        zz = np.sqrt(np.clip(1 - r2, 0, 1))
        nx, ny = X, Y
        light = np.clip(nx * -0.55 + ny * 0.35 + zz * 0.75, 0, 1)
        bands = 0.5 + 0.5 * np.sin(Y * 9.0 + 0.8 * np.sin(Y * 3 + t * 0.01))
        pc = (np.array([0.86, 0.74, 0.52], np.float32) * bands[..., None] + np.array([0.68, 0.55, 0.38], np.float32) * (1 - bands[..., None]))
        planet = pc * (0.08 + 0.92 * light)[..., None] * disc[..., None]
        # anéis (plano inclinado)
        Yr_ = Y / np.sin(tilt)
        rr = np.sqrt(X * X + Yr_ * Yr_)
        ring_m = (rr > 1.28) & (rr < 2.35)
        gaps = 0.35 + 0.65 * smoothstep(0.1, 0.9, 0.5 + 0.5 * np.sin(rr * 38 + 1.0)) * (1 - 0.9 * ((rr > 1.92) & (rr < 2.0)))
        ring_a = ring_m * gaps * 0.8
        front = (Y > 0)   # metade frontal do anel passa à frente do planeta
        ring_c = np.array([0.80, 0.70, 0.55], np.float32)
        shadow = ((X < -0.0) & (np.abs(Y_ := Y) < 1.0)) * 0.0
        vis_planet = np.where(disc & ~(ring_m & front & (gaps > 0)), 1.0, 0.0)[..., None]
        col = col * (1 - disc[..., None].astype(np.float32) * 0.98) + planet * sw
        ra = (ring_a * np.where(disc & ~front, 0.0, 1.0) * (dp > 0.2))[..., None] * sw
        col = col * (1 - ra) + ring_c[None, None, :] * (0.25 + 0.75 * np.clip(0.6 - X * 0.2, 0, 1))[..., None] * ra
    return finish(cam, col * (0.35 + 0.65 * I) + 0.0, exposure=1.25, bl=0.35, thr=0.6, vig=0.18)

# ======================================================================= AURORA
def aurora_sky(dx, dy, dz, t, u, I, ppr, phase):
    az = np.arctan2(dx, dz)           # 0 = norte (frente)
    el = np.arcsin(np.clip(dy, -1, 1))
    col = np.zeros(dx.shape + (3,), np.float32)
    # céu noturno: gradiente + brilho do horizonte
    g = np.clip(dy, 0, 1)
    col += (np.array([0.004, 0.012, 0.030]) * (1 - g[..., None]) + np.array([0.001, 0.003, 0.012]) * g[..., None]).astype(np.float32)
    col += np.array([0.012, 0.050, 0.040], np.float32) * np.exp(-np.maximum(dy, 0) * 7)[..., None]
    col += stars(dx, dy, dz, t, ppr, 0.22, 0.010, 0.85, 1.0)
    # cortinas
    T = tex()
    for k, (scale, amp, drift) in enumerate([(1.0, 1.0, 0.020), (1.7, 0.7, -0.013), (2.6, 0.5, 0.009)]):
        c0 = 0.30 + 0.12 * np.sin(az * 1.6 + t * 0.03 * (k + 1) + k) + 0.10 * sample(T[2], ((az + 3.2) * 18 * scale + t * drift * 40).astype(np.float32), np.full_like(az, 3.0 + k, dtype=np.float32))
        x = el - c0
        prof = smoothstep(-0.010, 0.012, x) * np.exp(-np.maximum(x, 0) / (0.11 + 0.04 * k)) * (x > -0.02)
        rays = 0.5 + 0.5 * sample(T[3], ((az + 3.2) * 110 * scale + t * drift * 90).astype(np.float32), np.full_like(az, 11.0 + 5 * k, dtype=np.float32) + t * 0.15)
        wide = smoothstep(-0.05, 0.55, sample(T[2], ((az + 3.2) * 12 * scale + t * drift * 25).astype(np.float32), np.full_like(az, 20.0 + 7 * k, dtype=np.float32)))
        inten = prof * rays * wide * amp
        xx = np.clip(x / 0.38, 0, 1)
        cg = np.array([0.10, 1.0, 0.42]); cb = np.array([0.10, 0.55, 1.0]); cp = np.array([0.72, 0.22, 1.0])
        c_up = cb * (1 - phase) + cp * phase
        cc = cg[None, None, :] * (1 - xx[..., None]) + c_up[None, None, :] * xx[..., None]
        fade_az = np.exp(-(((az + np.pi) % (2 * np.pi) - np.pi) / 1.35) ** 2)
        col += (cc * (inten * fade_az * I * 0.85)[..., None]).astype(np.float32)
    return col

def mountains_h(az):
    T = tex()
    h = 0.055 + 0.050 * sample(T[3], ((az + 3.3) * 14).astype(np.float32), np.full_like(az, 4.0, dtype=np.float32))
    h += 0.030 * np.abs(np.sin(az * 2.3 + 0.6)) ** 1.3 + 0.012 * sample(T[3], ((az + 3.3) * 60).astype(np.float32), np.full_like(az, 9.0, dtype=np.float32))
    return np.clip(h, 0.012, 0.19)

def aurora_frame(cam, t, D):
    u = t / D
    r = orient(cam, 6 * np.sin(t / 260.0), 12 + 4 * np.sin(t / 190.0), 66)
    dx, dy, dz = r[..., 0], r[..., 1], r[..., 2]
    ppr = ppr_of(cam)
    I = float(keyframes([(0, 0.15), (.08, .55), (.25, .95), (.5, 1.0), (.75, .85), (.93, .45), (1, .12)], u))
    phase = float(keyframes([(0, 0.0), (.3, 0.1), (.5, 0.8), (.7, 0.35), (1, 0.0)], u))
    az = np.arctan2(dx, dz)
    sky = aurora_sky(dx, np.abs(dy), dz, t, u, I, ppr, phase)
    hz = mountains_h(az)
    # montanhas (acima do horizonte, dy>0) e seu reflexo (dy<0)
    ady = np.abs(dy)
    inside = ady < hz
    T = tex()
    snow = 0.3 + 0.7 * sample(T[3], ((az + 3.3) * 90).astype(np.float32), (ady * 300).astype(np.float32))
    top = np.clip(1 - ady / np.maximum(hz, 1e-4), 0, 1) ** 0.7
    auroral = np.array([0.04, 0.20, 0.14], np.float32) * I
    mcol = np.array([0.003, 0.005, 0.009], np.float32)[None, None, :] + (np.array([0.020, 0.032, 0.045], np.float32) * (snow * (1 - top) ** 3 * 0.9)[..., None]) * (0.3 + I)
    scene = np.where(inside[..., None], mcol, sky)
    # lago: reflexo espelhado com ondulação
    lake = dy < 0
    rip = sample(T[1], ((az + 3.3) * 160).astype(np.float32), (ady * 520 + t * 0.6).astype(np.float32)) * 0.006
    r2 = aurora_sky(dx, np.abs(dy) + rip + 0.002, dz, t, u, I, ppr, phase)
    inside2 = (ady + rip) < hz
    refl = np.where(inside2[..., None], mcol, r2)
    fres = (0.35 + 0.35 * np.exp(-ady * 14))[..., None]
    water = np.array([0.003, 0.010, 0.016], np.float32)[None, None, :]
    lakec = water * (1 - fres) + refl * fres
    col = np.where(lake[..., None], lakec, scene)
    # névoa leve sobre o lago
    col += np.array([0.02, 0.06, 0.05], np.float32) * np.exp(-ady * 30)[..., None] * 0.35 * I
    return finish(cam, col, exposure=1.35, bl=0.5, thr=0.5, vig=0.2)

# ======================================================================= DEEP RELAX
def breath(t):   # ≈ 6 ciclos/min, suave
    return 0.5 - 0.5 * np.cos(2 * np.pi * t / 10.0)

def deeprelax_frame(cam, t, D):
    u = t / D
    r = orient(cam, 8 * np.sin(t / 300.0), 6 + 2 * np.sin(t / 130.0), 55)
    dx, dy, dz = r[..., 0], r[..., 1], r[..., 2]
    T = tex()
    b = breath(t)
    warm = float(keyframes([(0, .2), (.15, .6), (.5, 1.0), (.85, .75), (1, .25)], u))
    top = np.array([0.05, 0.07, 0.18]) * (1 - warm) + np.array([0.12, 0.06, 0.16]) * warm
    mid = np.array([0.80, 0.42, 0.22]) * (0.5 + 0.5 * warm) + np.array([0.35, 0.40, 0.60]) * (0.5 - 0.5 * warm)
    low = np.array([0.20, 0.09, 0.07]) * (0.4 + 0.6 * warm)
    g = np.clip(np.maximum(dy, 0), 0, 1)
    sky = mid[None, None, :] * (1 - g ** 0.5)[..., None] + top[None, None, :] * (g ** 0.5)[..., None]
    # nuvens macias
    dyc = np.maximum(dy, 0) + 0.18
    uu = dx / dyc * 40 + t * 0.8; vv = dz / dyc * 40 + t * 0.3
    c1 = sample(T[0], uu.astype(np.float32), vv.astype(np.float32)); c2 = sample(T[2], (uu * 2.1 + 9).astype(np.float32), (vv * 2.1).astype(np.float32))
    dens = smoothstep(-0.05, 0.5, c1 * 0.7 + c2 * 0.3) * np.clip(dy * 6, 0, 1)
    lit = np.clip(0.55 + 0.7 * (sample(T[0], (uu + 4).astype(np.float32), (vv + 3).astype(np.float32)) - c1), 0.2, 1.3)
    ccol = (np.array([0.95, 0.60, 0.38]) * warm + np.array([0.55, 0.60, 0.80]) * (1 - warm))
    sky = sky * (1 - 0.55 * dens[..., None]) + (ccol[None, None, :] * lit[..., None]) * 0.62 * dens[..., None]
    # sol baixo difuso
    sdir = np.array([0.1, 0.12, 0.99]); sdir /= np.linalg.norm(sdir)
    cs = np.clip(dx * sdir[0] + dy * sdir[1] + dz * sdir[2], 0, 1)
    sky = sky + np.array([1.0, 0.72, 0.38]) * (np.power(cs, 24) * 0.30 + np.power(cs, 160) * 0.5)[..., None] * (0.6 + 0.4 * warm)
    # abaixo do horizonte: mar luminoso de ondas abstratas
    ady = np.maximum(-dy, 1e-3)
    dist = 1.0 / ady
    px, pz = dx * dist, dz * dist
    w1 = sample(T[1], (px * 4 + t * 3).astype(np.float32), (pz * 4 + t).astype(np.float32))
    w2 = sample(T[2], (px * 11 - t * 4).astype(np.float32), (pz * 11 + t * 2).astype(np.float32))
    ridge = np.power(np.clip(1 - np.abs(w1 * 2.2), 0, 1), 3) * 0.6 + np.power(np.clip(1 - np.abs(w2 * 2.6), 0, 1), 4) * 0.35
    fade = np.exp(-dist * 0.03)
    seac = low[None, None, :] * (0.55 + 0.45 * fade[..., None]) + np.array([1.0, 0.75, 0.40])[None, None, :] * (ridge * fade * (0.35 + 0.65 * warm))[..., None] * 0.9
    seac = seac + np.array([1.0, 0.7, 0.4]) * (np.power(np.clip(cs, 0, 1), 6) * 0.6 * fade)[..., None]
    hzb = smoothstep(-0.002, 0.01, -dy)[..., None]
    sea_mix = sky * (1 - hzb) + (seac * 0.8 + mid[None, None, :] * (1 - fade)[..., None] * 0.25) * hzb
    col = sea_mix * (0.94 + 0.06 * b)
    # partículas douradas (sprites) sincronizadas à respiração
    out = finish(cam, col, exposure=0.85, bl=0.5, thr=0.62, vig=0.22)
    layer = SpriteLayer(cam.W, cam.H, ss=1)
    n = 160; i = np.arange(n)
    ox = (hsh(i, 1.0) - .5) * 30; oy = (hsh(i, 2.0) - .45) * 14; oz = hsh(i, 3.0) * 20 + 2
    P = np.stack([ox + np.sin(t * 0.05 + i) * 0.6, ((oy + t * 0.08) + 7) % 14 - 7, oz + np.cos(t * 0.04 + i * 2) * 0.5], 1)
    px_, py_, ppr, ok, dist = cam.project(P)
    for k in range(n):
        if not ok[k]: continue
        rr = max(0.9, 0.025 * ppr[k] / dist[k])
        a = 175 * (0.35 + 0.65 * b) * np.exp(-dist[k] * 0.04)
        layer.ellipse(px_[k], py_[k], rr * 1.8, rr * 1.8, (255, 214, 140), a * 0.25)
        layer.ellipse(px_[k], py_[k], rr, rr, (255, 232, 180), a)
    layer.blur(0.6)
    res = layer.composite(to_img(out))
    if cam.kind == "fisheye" and cam.mask is not None:
        res = res * cam.mask[..., None]
    return to_img(res)

# ======================================================================= PURE
def hue_palette(x, phase):
    """Paleta elegante nas cores Zion: turquesa, dourado champanhe e violeta suave (mistura cíclica), sem neon."""
    teal = np.array([0.10, 0.46, 0.46]); gold = np.array([0.79, 0.66, 0.38]); viol = np.array([0.38, 0.24, 0.58])
    p = 2 * np.pi * (x + phase)
    w0 = np.clip(0.5 + 0.5 * np.cos(p), 0, 1) ** 1.5; w1 = np.clip(0.5 + 0.5 * np.cos(p - 2.094), 0, 1) ** 1.5; w2 = np.clip(0.5 + 0.5 * np.cos(p + 2.094), 0, 1) ** 1.5
    tot = w0 + w1 + w2 + 1e-6
    return (teal[None, None, :] * (w0 / tot)[..., None] + gold[None, None, :] * (w1 / tot)[..., None] + viol[None, None, :] * (w2 / tot)[..., None])

def pure_frame(cam, t, D):
    import audio_pure as AP
    u = t / D
    r = orient(cam, 3 * np.sin(t / 180.0), 0, 90)
    dx, dy, dz = r[..., 0], r[..., 1], r[..., 2]
    T = tex()
    phase = float(AP.hue_phase(t, D))
    # coordenadas esféricas suaves
    az = np.arctan2(dx, dz); el = np.arcsin(np.clip(dy, -1, 1))
    px, py = az * 1.2, el * 1.6
    w = 0.30
    qx = px + w * sample(T[0], (px * 14 + t * 1.1).astype(np.float32), (py * 14).astype(np.float32))
    qy = py + w * sample(T[1], (px * 14 + 40).astype(np.float32), (py * 14 + t * 0.9).astype(np.float32))
    f1 = sample(T[2], (qx * 22 - t * 1.4).astype(np.float32), (qy * 22 + t * 0.6).astype(np.float32))
    f2 = sample(T[0], (qx * 9 + 7).astype(np.float32), (qy * 9 - t * 0.7).astype(np.float32))
    ridge = np.power(np.clip(1 - np.abs(f1 * 2.0 + f2 * 1.2), 0, 1), 3.5)
    fluid = np.array([0.012, 0.022, 0.016], np.float32)[None, None, :] + hue_palette(f2 * 0.5 + t * 0.002, phase) * (ridge[..., None] ** 1.3) * 0.55
    # ondas luminosas concêntricas ao redor do zênite da cúpula/centro da tela
    th = np.arccos(np.clip(dz if cam.kind == "persp" else dy, -1, 1))
    wave = 0.5 + 0.5 * np.sin(th * 24 - t * 0.9 + 2.0 * f2)
    waves = np.power(wave, 14) * 0.6
    col = fluid + hue_palette(th * 0.6 - t * 0.01, phase + 0.2) * (waves * 0.45)[..., None] * 0.5
    # fractal de Julia (gnomônico) que surge no ato de contemplação
    jw = float(keyframes([(0, 0), (.30, 0.0), (.42, 0.75), (.62, 0.75), (.78, 0.0), (1, 0)], u))
    if jw > 0.01:
        den = np.maximum(dz if cam.kind == "persp" else dy, 0.25)
        zx = (dx if cam.kind == "persp" else dx) / den * 1.4; zy = (dy if cam.kind == "persp" else dz) / den * 1.4
        a = 0.5 * np.sin(t / 97.0) + 1.3
        c = 0.7885 * np.exp(1j * a)
        z = zx + 1j * zy
        it = np.zeros(z.shape, np.float32)
        alive = np.ones(z.shape, bool)
        for k in range(36):
            z = np.where(alive, z * z + c, z)
            esc = alive & (np.abs(z) > 4)
            it = np.where(esc, k + 1 - np.log2(np.maximum(np.log(np.abs(z) + 1e-9), 1e-6)), it)
            alive &= ~esc
        v = np.where(alive, 0.0, it / 36.0)
        edge = np.power(np.clip(v, 0, 1), 0.6) * np.exp(-v * 2.2)
        col += hue_palette(v + t * 0.002, phase + 0.45) * (edge * jw * 0.55)[..., None]
    # partículas flutuantes (brilhantes) em camadas
    col += stars(dx, dy, dz, t * 3, ppr_of(cam), 0.10, 0.017, 1.1, 0.5, 0.002) * np.array([1.0, 0.9, 0.6], np.float32)
    I = float(keyframes([(0, 0.0), (.04, .6), (.15, .9), (.4, 1.0), (.8, .85), (.95, .4), (1, 0)], u))
    return to_img(finish(cam, col * (0.25 + 0.75 * I), exposure=1.0, bl=0.4, thr=0.6, vig=0.18))

def _wrap(fn):
    def render_frame(cam, t, D):
        out = fn(cam, t, D)
        if out.dtype != np.uint8:
            out = to_img(out)
        return out
    return render_frame
