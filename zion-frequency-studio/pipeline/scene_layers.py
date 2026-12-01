"""Cenas de natureza em camadas (protótipos procedurais): FOREST, ZEN, AMAZON.
Céu/solo/água/raios/névoa por raio + troncos, bambus, copas, pedras, aves e partículas como sprites com profundidade e névoa.
NÃO é fotografia nem cinematografia final."""
import numpy as np
from PIL import Image, ImageFilter
from zfs_common import keyframes, smoothstep
from visual_engine import Camera, make_tex, sample, tonemap, to_img, SpriteLayer, _rot
from scene_sky import hsh, tex as skytex, bloom, vignette

_L = {}
def T():
    if not _L:
        _L["a"] = make_tex(512, 2.5, 71); _L["b"] = make_tex(256, 2.0, 72); _L["c"] = make_tex(512, 1.2, 73); _L["g"] = make_tex(512, 2.8, 74)
    return _L

def speed(D):
    return 0.35 * float(np.clip(1800.0 / D, 1.0, 4.0))

def cam_state(t, D, pitch0=4.0):
    z = speed(D) * t
    yaw = 10 * np.sin(2 * np.pi * t / 330.0) + 5 * np.sin(2 * np.pi * t / 121.0 + 1)
    return np.array([1.8 * np.sin(2 * np.pi * t / 190.0), 1.65 + 0.05 * np.sin(2 * np.pi * t / 7.0), z]), yaw, pitch0 + 1.5 * np.sin(2 * np.pi * t / 41.0)

def pal(u, K):
    """K: dict canal -> keyframes por u; retorna vetor 3."""
    return np.array([float(keyframes(K[c], u)) for c in range(3)])

def sky_and_ground(cam, rays, pos, t, D, P, water=None):
    """P: dict com zen/hor/sunc (listas de 3 keyframes), sun_e keyframes, mist. Retorna cor linear HxWx3 e distância ao solo."""
    dx, dy, dz = rays[..., 0], rays[..., 1], rays[..., 2]
    u = t / D
    zen, hor, sunc = pal(u, P["zen"]), pal(u, P["hor"]), pal(u, P["sun"])
    se = float(keyframes(P["sun_e"], u)); e = np.radians(se)
    sd = np.array([0.15, np.sin(e), np.cos(e)]); sd /= np.linalg.norm(sd)
    g = np.clip(np.maximum(dy, 0), 0, 1) ** 0.5
    sky = hor[None, None, :] * (1 - g[..., None]) + zen[None, None, :] * g[..., None]
    cs = np.clip(dx * sd[0] + dy * sd[1] + dz * sd[2], 0, 1)
    sky = sky + sunc[None, None, :] * (np.power(cs, 10) * 0.45 + np.power(cs, 120) * 0.8)[..., None] * P.get("sun_gain", 1.0)
    # céu coberto (nuvens suaves)
    tx = T()
    dyc = np.maximum(dy, 0) + 0.15
    cl = sample(tx["a"], (dx / dyc * 30 + t * 0.5).astype(np.float32), (dz / dyc * 30).astype(np.float32))
    dens = smoothstep(-0.1, 0.6, cl) * np.clip(dy * 5, 0, 1) * P.get("cloud", 0.5)
    sky = sky * (1 - 0.5 * dens[..., None]) + (hor * 0.8)[None, None, :] * 0.5 * dens[..., None]
    # solo
    h = pos[1]
    below = dy < -0.001
    dist = np.where(below, h / np.maximum(-dy, 1e-3), 1e4)
    gx, gz = pos[0] + dx * dist, pos[2] + dz * dist
    patch = sample(tx["g"], (gx * 0.6).astype(np.float32), (gz * 0.6).astype(np.float32))
    fine = sample(tx["b"], (gx * 4).astype(np.float32), (gz * 4).astype(np.float32))
    gc0, gc1 = np.array(P["ground"][0]), np.array(P["ground"][1])
    m = smoothstep(-0.3, 0.4, patch)[..., None]
    ground = (gc0[None, None, :] * (1 - m) + gc1[None, None, :] * m) * (0.45 + 0.5 * fine[..., None])
    if water is not None:
        # água plana (lago/rio) numa faixa em x, com reflexo do céu (espelho) e ondulação leve
        wx0, wx1, wz0, wz1 = water(gx, gz, t, D)
        wm = smoothstep(wx0, wx1, 1.0) if False else None
        mask = wx1   # máscara 0..1 vinda da função
        rip = sample(tx["b"], (gx * 7 + t * 2).astype(np.float32), (gz * 7 - t).astype(np.float32)) * 0.04
        rdy = np.maximum(-dy + rip, 0.001)
        gr = np.clip(rdy, 0, 1) ** 0.5
        refl = 0.55 * (hor[None, None, :] * (1 - gr[..., None]) + zen[None, None, :] * gr[..., None]) + sunc[None, None, :] * (np.power(np.clip(dx * sd[0] + rdy * sd[1] + dz * sd[2], 0, 1), 60) * 0.7)[..., None]
        fres = (0.06 + 0.30 * np.power(1 - np.clip(-dy, 0, 1), 4))[..., None]
        wcol = np.array(P.get("water_col", (0.02, 0.05, 0.05)))[None, None, :] * (1 - fres) + refl * fres
        ground = ground * (1 - mask[..., None]) + wcol * mask[..., None]
    fogk = P.get("fog", 0.02)
    fog = (1 - np.exp(-dist * fogk * 0.55))[..., None]
    mist_c = (hor * 0.9 + sunc * 0.1)[None, None, :]
    col = np.where(below[..., None], ground * (1 - fog) + mist_c * fog, sky)
    hz = smoothstep(0.0, 0.012, -dy)[..., None]
    col = sky * (1 - hz) + col * hz
    return col, sd, hor, sunc, zen

def shafts(cam, rays, t, sd, sunc, strength, hor):
    dx, dy, dz = rays[..., 0], rays[..., 1], rays[..., 2]
    q = np.clip(dx * sd[0] + dy * sd[1] + dz * sd[2], 0, 1)
    e1 = np.cross(sd, [0, 1.0, 0]); e1 /= np.linalg.norm(e1); e2 = np.cross(sd, e1)
    a = dx * e1[0] + dy * e1[1] + dz * e1[2]; b = dx * e2[0] + dy * e2[1] + dz * e2[2]
    az = np.arctan2(b, a); tx = T()
    s1 = sample(tx["c"], (az * 50 + t * 1.5).astype(np.float32), np.full_like(az, 5.0) + t * 0.7)
    s2 = sample(tx["c"], (az * 21 - t * 1.0).astype(np.float32), np.full_like(az, 31.0) - t * 0.4)
    sh = 0.2 + 0.8 * smoothstep(-0.3, 0.7, s1 * 0.55 + s2 * 0.45)
    return (np.power(q, 2.4) * sh * strength)[..., None] * sunc[None, None, :]

def mist_layer(cam, rays, t, hor, amount):
    dy = rays[..., 1]
    tx = T()
    band = np.exp(-np.abs(dy - 0.02) * 9)
    m = sample(tx["a"], (rays[..., 0] * 18 + t * 0.6).astype(np.float32), (rays[..., 2] * 18 + dy * 40).astype(np.float32))
    return (band * (0.55 + 0.45 * m) * amount)[..., None] * hor[None, None, :]

def project_vert(cam, x, y0, y1, z, cpos):
    P0 = np.array([[x, y0, z]]) - cpos; P1 = np.array([[x, y1, z]]) - cpos
    a = cam.project(P0); b = cam.project(P1)
    return a, b

def draw_trunks(layer, cam, cpos, base, kind, u, t, D, amb_img, P, fogk, density=1.0, cell=6.5, rng_seed=1, near=3.0, far=70.0):
    cx0, cz0 = int(np.floor(cpos[0] / cell)), int(np.floor(cpos[2] / cell))
    items = []
    rad = int(far / cell)
    for ix in range(cx0 - rad, cx0 + rad + 1):
        for iz in range(cz0 - 1, cz0 + rad + 1):
            for k in range(2):
                h = lambda s: float(hsh(ix * 5.31 + k * 2.7 + s, iz * 3.17 + s * 1.3 + rng_seed))
                if h(1) > density: continue
                x = (ix + h(2)) * cell; z = (iz + h(3)) * cell
                if P.get("clear") and P["clear"](x, z): continue
                items.append((x, z, h(4), h(5), h(6)))
    items.sort(key=lambda it: -(it[1] - cpos[2]) ** 2 - (it[0] - cpos[0]) ** 2)
    for (x, z, h4, h5, h6) in items:
        dxz = np.hypot(x - cpos[0], z - cpos[2])
        if dxz < near or dxz > far: continue
        height = (kind["h0"] + kind["h1"] * h4)
        rad_m = kind["r0"] + kind["r1"] * h5
        a, b = project_vert(cam, x, 0.0, height, z, cpos)
        if not (a[3][0] and b[3][0]) and not a[3][0]: continue
        if not a[3][0]:
            continue
        x0, y0, ppr0 = a[0][0], a[1][0], a[2][0]
        if b[3][0]:
            x1, y1 = b[0][0], b[1][0]
        else:
            x1, y1 = x0, -cam.H * 2
        w0 = max(1.0, rad_m * ppr0 / a[4][0]); w1 = max(0.8, w0 * kind["taper"])
        if x0 < -w0 * 3 - 50 or x0 > cam.W + w0 * 3 + 50: continue
        fog = float(np.exp(-dxz * fogk))
        bxi = int(np.clip(x0, 0, cam.W - 1)); byi = int(np.clip(y0 - 10, 0, cam.H - 1))
        amb = amb_img[byi, bxi].astype(np.float32)
        c = np.array(kind["col"], np.float32) * (0.6 + 0.8 * h6) * np.array(kind.get("lit", (1, 1, 1)))
        col = tuple(int(np.clip(c[i] * fog + amb[i] * (1 - fog), 0, 255)) for i in range(3))
        sway = np.sin(t * 0.5 + h6 * 20) * w0 * 0.2 * (1 if kind.get("sway") else 0)
        poly = [(x0 - w0, y0), (x0 + w0, y0), (x1 + w1 + sway, y1), (x1 - w1 + sway, y1)]
        layer.poly(poly, col, 255 * (0.35 + 0.65 * fog) if kind.get("fadeall") else 255)
        if kind.get("node"):   # nós do bambu
            n = int(height / 1.1)
            for j in range(1, n):
                yy = j * 1.1
                p = cam.project(np.array([[x, yy, z]]) - cpos)
                if p[3][0]:
                    ww = max(1.0, rad_m * 1.15 * p[2][0] / p[4][0])
                    dk = tuple(int(v * 0.72) for v in col)
                    layer.poly([(p[0][0] - ww, p[1][0] - ww * 0.18), (p[0][0] + ww, p[1][0] - ww * 0.18), (p[0][0] + ww, p[1][0] + ww * 0.18), (p[0][0] - ww, p[1][0] + ww * 0.18)], dk, 220)
        if kind.get("tuft"):  # folhas no topo
            fc = tuple(int(np.clip(kind["tuft"][i] * (0.7 + 0.5 * h6) * fog + amb[i] * (1 - fog), 0, 255)) for i in range(3))
            for j in range(5):
                ang = (j - 2) * 0.55 + sway * 0.01
                L = w0 * kind.get("tuft_len", 14)
                layer.poly([(x1, y1), (x1 + np.sin(ang) * L, y1 + abs(np.cos(ang)) * L * 0.5 + L * 0.2), (x1 + np.sin(ang) * L * 0.45, y1 + L * 0.1)], fc, 235)
        if kind.get("canopy"):
            r_c = w0 * kind["canopy"]
            fc = tuple(int(np.clip(kind["leaf"][i] * (0.7 + 0.6 * h6) * fog + amb[i] * (1 - fog), 0, 255)) for i in range(3))
            for j in range(4):
                ox = (hsh(j, h6) - 0.5) * r_c * 1.2; oy = (hsh(j, h6 + 3) - 0.3) * r_c * 0.5
                layer.ellipse(x1 + ox, y1 + oy, r_c * (0.5 + 0.3 * hsh(j, h6 + 1)), r_c * 0.38, fc, 230 * (0.4 + 0.6 * fog))

def draw_ferns(layer, cam, cpos, amb, t, color, n_cells=7, cell=4.0, dens=0.55, size=1.0, seed=0, clear=None):
    cx0, cz0 = int(np.floor(cpos[0] / cell)), int(np.floor(cpos[2] / cell))
    items = []
    for ix in range(cx0 - 6, cx0 + 7):
        for iz in range(cz0, cz0 + n_cells + 5):
            for k in range(2):
                h = lambda q: float(hsh(ix * 3.3 + k + q + seed, iz * 5.1 + q * 1.9))
                if h(1) > dens: continue
                x = (ix + h(2)) * cell; z = (iz + h(3)) * cell
                if clear and clear(x, z): continue
                items.append((x, z, h(4), h(5)))
    items.sort(key=lambda it: -(it[1] - cpos[2]))
    for (x, z, h4, h5) in items:
        p = cam.project(np.array([[x, 0.0, z]]) - cpos)
        if not p[3][0] or p[4][0] < 2.0 or p[4][0] > 40: continue
        sc = (0.7 + 0.9 * h4) * size * p[2][0] / p[4][0]
        if sc < 4: continue
        fog = float(np.exp(-p[4][0] * 0.03))
        a = amb[int(np.clip(p[1][0] - 4, 0, cam.H - 1)), int(np.clip(p[0][0], 0, cam.W - 1))]
        c = np.array(color, np.float32) * (0.6 + 0.7 * h5)
        col = tuple(int(np.clip(c[i] * fog + a[i] * (1 - fog), 0, 255)) for i in range(3))
        x0, y0 = p[0][0], p[1][0]
        for j in range(9):
            ang = np.pi * (0.12 + 0.76 * j / 8) + np.sin(t * 0.6 + h5 * 9) * 0.04
            L = sc * (0.8 + 0.3 * np.sin(j * 1.7 + h4 * 5))
            tip = (x0 + np.cos(ang) * L * 0.9, y0 - np.sin(ang) * L * 0.9)
            mid = (x0 + np.cos(ang) * L * 0.5 + 0.1 * L, y0 - np.sin(ang) * L * 0.55)
            layer.poly([(x0, y0), (mid[0] - 0.08 * L, mid[1]), tip, (mid[0] + 0.1 * L, mid[1] + 0.05 * L)], col, 235)

def draw_particles(layer, cam, cpos, t, kind, n, col, size, fall, drift, amp=1.0):
    i = np.arange(n)
    ox = (hsh(i, 1.0) - .5) * 26; oz = hsh(i, 2.0) * 22 + 1.2; oy0 = hsh(i, 3.0) * 9
    y = (oy0 - t * fall + 0.0) % 9
    x = ox + np.sin(t * 0.3 + i) * drift; z = oz + np.cos(t * 0.23 + i * 1.7) * drift * 0.5
    pts = np.stack([x, y, z], 1) + np.array([0, 0, 0]) + np.array([cpos[0], 0, cpos[2]])
    px, py, ppr, ok, dist = cam.project(pts - cpos)
    for k in range(n):
        if not ok[k]: continue
        r = max(0.7, size * ppr[k] / dist[k])
        layer.ellipse(px[k], py[k], r * (1.6 if kind == "petal" else 1.0), r, col, 190 * amp * np.exp(-dist[k] * 0.04), angle := t * 0.6 + k)

def draw_rain(layer, cam, t, amount, fogcol):
    if amount < 0.02: return
    n = int(350 * amount)
    i = np.arange(n)
    x = hsh(i, 5.0) * cam.W; y0 = hsh(i, 6.0) * cam.H
    sp = 700 + 500 * hsh(i, 7.0)
    y = (y0 + t * sp * 0.4) % (cam.H + 120) - 60
    L = 26 + 40 * hsh(i, 8.0)
    d = layer.dr
    s = layer.ss
    for k in range(n):
        a = 70 * amount * (0.4 + hsh(k, 9.0))
        d.line([(x[k] * s, y[k] * s), ((x[k] - 4) * s, (y[k] + L[k]) * s)], fill=(*fogcol, int(a)), width=max(1, int(s)))

def base_out(cam, col, expo, bl=0.4):
    img = tonemap(col, expo)
    img = bloom(img, cam, bl, 0.75)
    img = vignette(img, cam, 0.2)
    return to_img(img)

def finalize(cam, out_u8, layer):
    res = layer.composite(out_u8)
    if cam.kind == "fisheye" and cam.mask is not None:
        res = res * cam.mask[..., None]
    return to_img(res)

def orient(cam, t, D, pitch0, dome_pitch):
    pos, yaw, pitch = cam_state(t, D, pitch0)
    if cam.kind == "persp":
        cam.right, cam.up, cam.fwd = _rot(np.radians(yaw), np.radians(pitch))
    else:
        cam.right, cam.up, cam.fwd = _rot(np.radians(yaw * 0.6), np.radians(dome_pitch))
    return pos, cam.rays()

def canopy_overhead(rays, t, u, amount, leaf_col, sky_col):
    """Folhagem escura no alto do quadro, com clareiras que mostram o céu (profundidade por camadas de ruído)."""
    dy = rays[..., 1]; dx = rays[..., 0]; dz = rays[..., 2]
    tx = T()
    w = smoothstep(0.30, 0.70, dy)
    cl = sample(tx["a"], (dx / (dy + 0.3) * 14).astype(np.float32), (dz / (dy + 0.3) * 14 + t * 0.1).astype(np.float32))
    cl2 = sample(tx["b"], (dx / (dy + 0.3) * 40).astype(np.float32), (dz / (dy + 0.3) * 40).astype(np.float32))
    leaf = smoothstep(-0.15, 0.25, cl * 0.8 + cl2 * 0.35 + (w - 0.5) * 0.9) * w * amount
    shade = (0.5 + 0.8 * cl2[..., None] * 0.5) * np.array(leaf_col)[None, None, :]
    return leaf, shade

# ================================================================= FOREST
FOREST_P = dict(
    zen=[[(0, .22), (.3, .34), (.65, .30), (.9, .30), (1, .06)], [(0, .30), (.3, .55), (.65, .40), (.9, .26), (1, .06)], [(0, .45), (.3, .78), (.65, .42), (.9, .38), (1, .12)]],
    hor=[[(0, 1.0), (.3, .82), (.65, .42), (.9, 1.0), (1, .22)], [(0, .72), (.3, .90), (.65, .50), (.9, .52), (1, .14)], [(0, .42), (.3, .80), (.65, .46), (.9, .22), (1, .08)]],
    sun=[[(0, 1.0), (1, 1.0)], [(0, .78), (.3, .95), (.65, .7), (.9, .6), (1, .4)], [(0, .50), (.3, .80), (.65, .6), (.9, .25), (1, .2)]],
    sun_e=[(0, 2), (.1, 10), (.3, 30), (.6, 22), (.85, 8), (.97, 1), (1, -3)], ground=[(.02, .05, .015), (.05, .07, .02)], fog=0.026, cloud=0.4, sun_gain=1.0)
FOREST_TREE = dict(h0=14, h1=16, r0=0.22, r1=0.45, taper=0.85, col=(40, 32, 24), canopy=0, sway=0, lit=(1, 1, 1))

def forest_frame(cam, t, D):
    u = t / D
    pos, rays = orient(cam, t, D, 6.0, 62)
    col, sd, hor, sunc, zen = sky_and_ground(cam, rays, pos, t, D, FOREST_P)
    rain = float(keyframes([(0, 0), (.55, 0), (.65, .9), (.78, 1.0), (.9, 0), (1, 0)], u))
    leaf, shade = canopy_overhead(rays, t, u, 0.9, (0.05, 0.11, 0.04), zen)
    col = col * (1 - leaf[..., None]) + shade * leaf[..., None] * (0.35 + 0.65 * (1 - rain * 0.5))
    col = col + shafts(cam, rays, t, sd, sunc, 0.28 * (1 - rain), hor)
    col = col + mist_layer(cam, rays, t, hor, 0.38 + 0.25 * rain)
    base = base_out(cam, col, 0.75, 0.45)
    layer = SpriteLayer(cam.W, cam.H, ss=2 if cam.W * cam.H < 1.3e6 else 1)
    amb = (np.power(np.clip(base.astype(np.float32) / 255.0, 0, 1), 1.0) * 255)
    draw_ferns(layer, cam, pos, amb, t, (46, 92, 40), dens=0.7, size=1.2, seed=1)
    draw_trunks(layer, cam, pos, None, FOREST_TREE, u, t, D, amb, FOREST_P, 0.028, density=0.72, cell=6.5)
    draw_ferns(layer, cam, pos, amb, t, (34, 78, 32), n_cells=2, dens=0.8, size=1.6, seed=5)
    draw_particles(layer, cam, pos, t, "leaf", 90, (210, 190, 120), 0.018, 0.04, 0.5, 0.7)
    draw_rain(layer, cam, t, rain, (190, 205, 210))
    return finalize(cam, base, layer)

# ================================================================= ZEN
ZEN_P = dict(
    zen=[[(0, .55), (.3, .55), (.6, .55), (.9, .45), (1, .12)], [(0, .50), (.3, .60), (.6, .62), (.9, .45), (1, .10)], [(0, .56), (.3, .66), (.6, .70), (.9, .50), (1, .14)]],
    hor=[[(0, 1.0), (.3, .96), (.6, .98), (.9, 1.0), (1, .24)], [(0, .80), (.3, .86), (.6, .86), (.9, .66), (1, .14)], [(0, .62), (.3, .76), (.6, .76), (.9, .44), (1, .10)]],
    sun=[[(0, 1)], [(0, .8)], [(0, .55)]], sun_e=[(0, 10), (.4, 28), (.8, 12), (.97, 2), (1, -3)], ground=[(.10, .12, .07), (.20, .17, .10)], fog=0.018, cloud=0.5, sun_gain=0.5,
    water_col=(0.015, 0.03, 0.03))
ZEN_P["sun"] = [[(0, 1.0), (1, 1.0)], [(0, .85), (1, .7)], [(0, .6), (1, .4)]]
def zen_water(gx, gz, t, D):
    # lago: região larga à frente, com margem orgânica
    tx = T()
    edge = sample(tx["a"], (gx * 0.5).astype(np.float32), (gz * 0.5).astype(np.float32)) * 2.2
    inside = (np.abs(gx - 0.0) < 11 + edge) & (gz > 8 + 40 * (D < 0) ) & (gz < 1e6)
    z0 = np.zeros_like(gz)
    mask = smoothstep(0, 1, np.clip(((11 + edge) - np.abs(gx)) / 1.2, 0, 1))
    return 0, mask, 0, 0
ZEN_BAMBOO = dict(h0=9, h1=8, r0=0.05, r1=0.05, taper=0.9, col=(110, 150, 70), node=True, sway=True, tuft=(88, 130, 60), tuft_len=22, lit=(1, 1.05, 0.85))
ZEN_MAPLE = dict(h0=3.5, h1=2.5, r0=0.12, r1=0.1, taper=0.7, col=(60, 40, 34), canopy=26, leaf=(200, 70, 40), sway=1)

def zen_frame(cam, t, D):
    u = t / D
    pos, rays = orient(cam, t, D, 3.0, 55)
    def clear(x, z):
        return abs(x) < 9.5 and z > pos[2] + 3
    col, sd, hor, sunc, zen = sky_and_ground(cam, rays, pos, t, D, ZEN_P, water=zen_water)
    col = col + shafts(cam, rays, t, sd, sunc, 0.10, hor) + mist_layer(cam, rays, t, hor, 0.55 + 0.25 * float(keyframes([(0, .3), (.6, 1.0), (.85, 1.0), (1, .4)], u)))
    base = base_out(cam, col, 0.72, 0.4)
    layer = SpriteLayer(cam.W, cam.H, ss=2 if cam.W * cam.H < 1.3e6 else 1)
    amb = base.astype(np.float32)
    P2 = dict(ZEN_P); P2["clear"] = clear
    # templo ao longe (silhueta) no ato final
    tw = float(smoothstep(.55, .85, u))
    if tw > 0.02:
        _pagoda(layer, cam, pos, amb, tw)
    draw_ferns(layer, cam, pos, amb, t, (66, 110, 54), dens=0.5, size=0.9, seed=3, clear=clear)
    draw_trunks(layer, cam, pos, None, ZEN_BAMBOO, u, t, D, amb, P2, 0.02, density=0.55, cell=3.2, rng_seed=3, near=2.5, far=55)
    draw_trunks(layer, cam, pos, None, ZEN_MAPLE, u, t, D, amb, P2, 0.02, density=0.10, cell=9.0, rng_seed=9, near=4, far=45)
    _stones_koi(layer, cam, pos, t, amb, u)
    draw_particles(layer, cam, pos, t, "petal", 110, (250, 205, 215), 0.014, 0.05, 0.6, 0.9)
    return finalize(cam, base, layer)

def _pagoda(layer, cam, cpos, amb, w):
    z = cpos[2] + 55; x = 6.0
    base = cam.project(np.array([[x, 0, z]]) - cpos)
    if not base[3][0]: return
    px, py, ppr, _, dist = [v[0] for v in base]
    s = ppr / dist
    bxi = int(np.clip(px, 0, cam.W - 1)); byi = int(np.clip(py - 20, 0, cam.H - 1)); a = amb[byi, bxi]
    col = tuple(int(0.55 * a[i] + 0.08 * 255 * 0.2) for i in range(3))
    for k in range(4):
        wid = (4.0 - k * 0.7) * s; y = py - (2.2 + k * 2.6) * s
        layer.poly([(px - wid, y), (px + wid, y), (px + wid * 0.78, y - 1.0 * s), (px - wid * 0.78, y - 1.0 * s)], col, 235 * w)
        layer.poly([(px - wid * 1.25, y + 0.35 * s), (px + wid * 1.25, y + 0.35 * s), (px + wid * 0.8, y - 0.2 * s), (px - wid * 0.8, y - 0.2 * s)], col, 235 * w)
        layer.poly([(px - wid * 0.55, y + 0.35 * s), (px + wid * 0.55, y + 0.35 * s), (px + wid * 0.55, y + 2.4 * s), (px - wid * 0.55, y + 2.4 * s)], col, 220 * w)

def _stones_koi(layer, cam, cpos, t, amb, u):
    # pedras na margem
    for i in range(14):
        x = ((hsh(i, 1.0) - .5) * 28); z = cpos[2] + 6 + hsh(i, 2.0) * 30
        if abs(x) < 9.0 and False: continue
        p = cam.project(np.array([[x, 0.15, z]]) - cpos)
        if not p[3][0]: continue
        s = (0.5 + 1.2 * hsh(i, 3.0)) * p[2][0] / p[4][0]
        fog = float(np.exp(-p[4][0] * 0.02)); a = amb[int(np.clip(p[1][0] - 4, 0, cam.H - 1)), int(np.clip(p[0][0], 0, cam.W - 1))]
        c = tuple(int(np.clip(95 * fog + a[k] * (1 - fog), 0, 255)) for k in range(3))
        layer.ellipse(p[0][0], p[1][0] - s * 0.15, s * 0.6, s * 0.34, c, 255)
        layer.ellipse(p[0][0] - s * 0.15, p[1][0] - s * 0.25, s * 0.28, s * 0.12, tuple(min(255, int(v * 1.25)) for v in c), 200)
    # carpas (koi) sob a superfície
    for i in range(7):
        ang = t * (0.05 + 0.02 * i) + i * 1.3
        x = 4 * np.cos(ang) + (hsh(i, 5.0) - .5) * 6; z = cpos[2] + 12 + 5 * np.sin(ang * 0.8) + 3 * i
        p = cam.project(np.array([[x, -0.1, z]]) - cpos)
        if not p[3][0] or abs(x) > 8.5: continue
        L = 0.7 * p[2][0] / p[4][0]
        q = cam.project(np.array([[x, -0.1, z], [x - 0.6 * np.sin(ang), -0.1, z + 0.6 * np.cos(ang)]]) - cpos)
        a = np.arctan2(q[1][1] - q[1][0], q[0][1] - q[0][0])
        col = [(238, 120, 50), (245, 235, 225), (240, 160, 60)][i % 3]
        layer.ellipse(p[0][0], p[1][0], L * 0.5, L * 0.14, col, 190, a)

# ================================================================= AMAZON
AMZ_P = dict(
    zen=[[(0, .30), (.3, .38), (.5, .24), (.85, .40), (1, .08)], [(0, .50), (.3, .62), (.5, .38), (.85, .36), (1, .10)], [(0, .55), (.3, .70), (.5, .40), (.85, .38), (1, .12)]],
    hor=[[(0, .92), (.3, .86), (.5, .46), (.85, 1.0), (1, .22)], [(0, .84), (.3, .92), (.5, .55), (.85, .72), (1, .16)], [(0, .55), (.3, .78), (.5, .50), (.85, .40), (1, .10)]],
    sun=[[(0, 1)], [(0, .9), (.5, .7), (1, .8)], [(0, .6), (.5, .5), (1, .4)]], sun_e=[(0, 12), (.3, 38), (.55, 26), (.85, 10), (1, -2)],
    ground=[(.02, .06, .02), (.05, .09, .03)], fog=0.020, cloud=0.8, sun_gain=0.7, water_col=(0.02, 0.05, 0.03))
AMZ_P["sun"] = [[(0, 1.0), (1, 1.0)], [(0, .9), (1, .8)], [(0, .6), (1, .5)]]
def amz_water(gx, gz, t, D):
    tx = T()
    edge = sample(tx["a"], (gx * 0.3).astype(np.float32), (gz * 0.3).astype(np.float32)) * 3.0
    mask = smoothstep(0, 1, np.clip(((13 + edge) - np.abs(gx - 2.0)) / 1.5, 0, 1))
    return 0, mask, 0, 0
AMZ_TREE = dict(h0=22, h1=22, r0=0.35, r1=0.5, taper=0.8, col=(38, 30, 22), canopy=34, leaf=(36, 92, 40), sway=1)
AMZ_PALM = dict(h0=10, h1=10, r0=0.14, r1=0.1, taper=0.7, col=(90, 72, 50), tuft=(52, 120, 50), tuft_len=34, sway=True)

def amazon_frame(cam, t, D):
    u = t / D
    pos, rays = orient(cam, t, D, 5.0, 60)
    def clear(x, z):
        return abs(x - 2.0) < 14.5
    col, sd, hor, sunc, zen = sky_and_ground(cam, rays, pos, t, D, AMZ_P, water=amz_water)
    rain = float(keyframes([(0, 0.1), (.15, .5), (.4, 1.0), (.75, .8), (.9, .2), (1, 0)], u))
    leaf, shade = canopy_overhead(rays, t, u, 0.75, (0.04, 0.12, 0.05), zen)
    col = col * (1 - leaf[..., None]) + shade * leaf[..., None] * 0.7
    col = col + shafts(cam, rays, t, sd, sunc, 0.20 * (1 - 0.8 * rain), hor) + mist_layer(cam, rays, t, hor, 0.34 + 0.30 * rain)
    base = base_out(cam, col, 0.75, 0.4)
    layer = SpriteLayer(cam.W, cam.H, ss=2 if cam.W * cam.H < 1.3e6 else 1)
    amb = base.astype(np.float32)
    P2 = dict(AMZ_P); P2["clear"] = clear
    draw_ferns(layer, cam, pos, amb, t, (40, 100, 38), dens=0.7, size=1.6, seed=2, clear=clear)
    draw_trunks(layer, cam, pos, None, AMZ_TREE, u, t, D, amb, P2, 0.020, density=0.85, cell=5.5, rng_seed=5, near=3, far=75)
    draw_trunks(layer, cam, pos, None, AMZ_PALM, u, t, D, amb, P2, 0.020, density=0.5, cell=4.5, rng_seed=7, near=3, far=60)
    _birds(layer, cam, pos, t, D, amb)
    draw_rain(layer, cam, t, rain, (185, 205, 205))
    return finalize(cam, base, layer)

def _birds(layer, cam, cpos, t, D, amb):
    """Araras (vermelho/azul/amarelo) cruzando o rio devagar — silhuetas coloridas simples."""
    for i in range(3):
        t0 = (0.18 + 0.27 * i) * D; p_ = (t - t0) / (0.12 * D)
        if p_ < 0 or p_ > 1: continue
        x = cpos[0] - 18 + 36 * p_; z = cpos[2] + 22 + 6 * i; y = 7 + 2 * np.sin(p_ * 6 + i)
        q = cam.project(np.array([[x, y, z], [x + 0.5, y, z]]) - cpos)
        if not q[3][0]: continue
        L = 0.9 * q[2][0] / q[4][0]
        fl = np.sin(t * 5 + i)
        x0, y0 = q[0][0], q[1][0]
        for sgn in (-1, 1):
            layer.poly([(x0, y0), (x0 + sgn * L * 0.9, y0 - L * (0.25 + 0.2 * fl)), (x0 + sgn * L * 0.5, y0 + L * 0.05)], (30, 90, 200) if sgn > 0 else (230, 190, 40), 235)
        layer.ellipse(x0, y0, L * 0.38, L * 0.12, (210, 40, 30), 245)
        layer.poly([(x0 - L * 0.3, y0), (x0 - L * 0.9, y0 + L * 0.05), (x0 - L * 0.3, y0 + L * 0.1)], (210, 40, 30), 235)
