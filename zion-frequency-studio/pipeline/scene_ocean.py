"""OCEAN FREQUENCY · cena procedural (protótipo). Função de (tempo, duração, câmera) → quadro RGB.
Nascer do sol → ondas → mergulho → recife, cardumes, tartarugas, baleias ao longe → retorno → pôr do sol."""
import numpy as np
from PIL import ImageFilter, Image
from zfs_common import keyframes, smoothstep
from visual_engine import (Camera, make_tex, sample, grad_tex, tonemap, to_img, SpriteLayer)

# ------------------------------------------------------------------ texturas globais
_T = {}
def tex():
    if not _T:
        _T["w1"] = make_tex(512, 2.6, 11); _T["w1g"] = grad_tex(_T["w1"])
        _T["w2"] = make_tex(256, 2.1, 12); _T["w2g"] = grad_tex(_T["w2"])
        _T["cloud"] = make_tex(512, 2.5, 13)
        _T["ridge"] = 1 - np.abs(make_tex(512, 1.7, 14))
        _T["sand"] = make_tex(512, 2.3, 15)
        _T["patch"] = make_tex(256, 3.0, 16)
        _T["shaft"] = make_tex(512, 1.0, 17)
    return _T

# ------------------------------------------------------------------ jornada (u = t/D)
def journey_arr(u):
    """Versão vetorial de journey() para o áudio e a timeline: retorna (y, sun_elev)."""
    return _journey(np.asarray(u, dtype=np.float64))

def journey(u):
    """Estado da câmera/luz ao longo da sessão. Pontos seguem o exemplo do prompt (30 min):
    00:00 nascer do sol · 03:00 oceano · 05–10 mergulho · 10–20 profundezas · 20–25 retorno · 25–30 pôr do sol."""
    y, sun = _journey(u)
    return float(y), float(sun)

def _journey(u):
    y = keyframes([(0, 1.5), (.10, 1.25), (.1667, .75), (.20, -.35), (.233, -2.6), (.333, -9), (.5, -18.0),
                   (.667, -12.5), (.75, -4.2), (.80, -.9), (.822, .45), (.833, 1.15), (1.0, 1.7)], u)
    sun = keyframes([(0, -2.8), (.04, 1.5), (.09, 8), (.14, 15), (.30, 31), (.60, 35), (.75, 22), (.833, 10),
                     (.92, 4), (.985, -.2), (1.0, -3.0)], u)
    return y, sun

_ZC = {}
def _zint(t, D):
    """Posição à frente = integral da velocidade (sem saltos)."""
    if D not in _ZC:
        g = np.arange(0, D + 3, 1.0)
        uu = g / D
        sp = 0.12 + 0.30 * smoothstep(.15, .3, uu) * (1 - smoothstep(.72, .82, uu))
        _ZC[D] = (g, np.concatenate([[0], np.cumsum(sp)[:-1]]))
    g, c = _ZC[D]
    return float(np.interp(t, g, c))

def cam_pose(t, D):
    """Posição (x,y,z), yaw, pitch (graus) da câmera. Movimento lento e orgânico."""
    u = t / D
    y, sun = journey(u)
    depth = max(0.0, -y)
    yaw = 14 * np.sin(2 * np.pi * t / 410.0) + 9 * np.sin(2 * np.pi * t / 157.0 + 1.3)
    zpos = _zint(t, D)
    x = 2.2 * np.sin(2 * np.pi * t / 233.0)
    z = zpos
    # pitch: olha pro horizonte no nascer; desce olhando o recife; sobe ao retornar
    pitch = keyframes([(0, 9), (.15, 6), (.22, -10), (.3, -13), (.42, -9), (.5, -6), (.6, -4), (.667, 6), (.78, 14), (.85, 7), (1, 6)], u)
    pitch += 1.8 * np.sin(2 * np.pi * t / 37.0)
    yaw_blend = yaw
    return np.array([x, y + 0.07 * np.sin(2 * np.pi * t / 8.5) * (1 if y > 0 else 0.4), z]), yaw_blend, float(pitch), sun

# ------------------------------------------------------------------ céu
def sky_colors(sun_e):
    zen = np.stack([keyframes([(-4, .012), (0, .06), (6, .10), (20, .12), (40, .13)], sun_e),
                    keyframes([(-4, .02), (0, .10), (6, .22), (20, .33), (40, .38)], sun_e),
                    keyframes([(-4, .07), (0, .24), (6, .46), (20, .75), (40, .90)], sun_e)])
    hor = np.stack([keyframes([(-4, .35), (0, .90), (6, .98), (20, .72), (40, .66)], sun_e),
                    keyframes([(-4, .16), (0, .42), (6, .60), (20, .78), (40, .80)], sun_e),
                    keyframes([(-4, .18), (0, .30), (6, .50), (20, .92), (40, .96)], sun_e)])
    sunc = np.stack([keyframes([(-4, 1.0), (0, 1.0), (6, 1.0), (20, 1.0), (40, 1.0)], sun_e),
                     keyframes([(-4, .35), (0, .52), (6, .70), (20, .90), (40, .96)], sun_e),
                     keyframes([(-4, .15), (0, .25), (6, .45), (20, .78), (40, .90)], sun_e)])
    return zen, hor, sunc

def sun_dir(sun_e, az=0.0):
    e, a = np.radians(sun_e), np.radians(az)
    return np.array([np.sin(a) * np.cos(e), np.sin(e), np.cos(a) * np.cos(e)])

def sky(dx, dy, dz, sun_e, sdir, t, with_sun=True):
    T = tex()
    zen, hor, sunc = sky_colors(sun_e)
    h = np.clip(dy, 0, 1)
    g = np.power(h, 0.55)[..., None]
    col = hor[None, None, :] * (1 - g) + zen[None, None, :] * g
    cs = np.clip(dx * sdir[0] + dy * sdir[1] + dz * sdir[2], -1, 1)
    glow = (np.power(np.maximum(cs, 0), 14) * .22 + np.power(np.maximum(cs, 0), 90) * .5)[..., None]
    bright = float(0.35 + 0.65 * smoothstep(-4, 12, sun_e))
    col = col * bright + sunc[None, None, :] * glow * (0.6 + 0.4 * bright)
    # horizonte quente em direção ao sol
    horizon_band = np.exp(-np.abs(dy) * 7)[..., None]
    col = col + sunc[None, None, :] * horizon_band * np.power(np.maximum(cs, 0), 3)[..., None] * .35 * bright
    # nuvens finas (plano a altura fixa)
    dyc = np.maximum(dy, 0.0) + 0.12
    u = dx / dyc * 55 + t * 0.9; v = dz / dyc * 55 + t * 0.35
    c1 = sample(T["cloud"], u.astype(np.float32), v.astype(np.float32))
    c2 = sample(T["cloud"], (u * 2.3 + 40).astype(np.float32), (v * 2.3 + 17).astype(np.float32))
    dens = smoothstep(0.02, 0.55, c1 * .75 + c2 * .25) * np.clip(dy * 5, 0, 1) * (1 - 0.75 * np.clip(dy, 0, 1) ** 2)
    lit = np.clip(0.5 + 0.9 * (sample(T["cloud"], (u + 3).astype(np.float32), (v + 2).astype(np.float32)) - c1), 0.2, 1.2)
    ccol = (hor * 0.7 + sunc * 0.5 * np.maximum(cs, 0)[..., None] ** 1.5 * 1.4 + 0.25)
    ccol = ccol[None, None, :] if ccol.ndim == 1 else ccol
    col = col * (1 - 0.6 * dens[..., None]) + (ccol * lit[..., None] * bright) * 0.62 * dens[..., None]
    if with_sun:
        disc = smoothstep(0.99935, 0.99975, cs)[..., None]
        col = col + sunc[None, None, :] * disc * 2.2 * (0.5 + 0.5 * bright)
    return col

# ------------------------------------------------------------------ água
def wave_normal(px, pz, t, amp, fade):
    T = tex()
    g1x, g1y = T["w1g"]; g2x, g2y = T["w2g"]
    u1 = (px * 6.0 + t * 7.0).astype(np.float32); v1 = (pz * 6.0 + t * 3.0).astype(np.float32)
    u2 = (px * 21.0 - t * 11.0).astype(np.float32); v2 = (pz * 21.0 + t * 6.0).astype(np.float32)
    gx = sample(g1x, u1, v1) * 0.55 + sample(g2x, u2, v2) * 0.45
    gz = sample(g1y, u1, v1) * 0.55 + sample(g2y, u2, v2) * 0.45
    k = amp * fade
    nx, nz = -gx * k, -gz * k
    nrm = 1.0 / np.sqrt(nx * nx + 1 + nz * nz)
    return nx * nrm, nrm, nz * nrm

WATER_SCAT = np.array([.035, .52, .60], np.float32)

def water_atten(dist, depth_cam):
    """Atenuação por canal (vermelho some primeiro)."""
    k = np.array([.115, .042, .028], np.float32)
    return np.exp(-dist[..., None] * k[None, None, :])

def render_above(dx, dy, dz, cam, t, sun_e, sdir, sea_amp):
    h = max(cam[1], 0.05)
    sk = sky(dx, np.maximum(dy, 0), dz, sun_e, sdir, t)
    below = dy < -0.002
    dyn = np.where(below, -dy, 1.0)
    dist = h / np.maximum(dyn, 1e-3)
    px = cam[0] + dx * dist; pz = cam[2] + dz * dist
    fade = 1.0 / (1.0 + dist * 0.02)
    nx, ny, nz = wave_normal(px, pz, t, sea_amp, fade)
    ndotd = dx * nx + dy * ny + dz * nz
    rx, ry, rz = dx - 2 * ndotd * nx, dy - 2 * ndotd * ny, dz - 2 * ndotd * nz
    ry = np.abs(ry)
    refl = sky(rx, ry, rz, sun_e, sdir, t, with_sun=False)
    cosv = np.clip(-ndotd, 0, 1)
    fres = (0.02 + 0.98 * np.power(1 - cosv, 5))[..., None]
    bright = float(0.25 + 0.75 * smoothstep(-4, 14, sun_e))
    body = (WATER_SCAT * 0.42 * bright)[None, None, :] * np.ones_like(refl)
    # subsuperfície mais clara nas cristas
    body = body * (1.0 + 0.35 * (nx * -0.5 + 0.0))[..., None]
    zen, hor, sunc = sky_colors(sun_e)
    spec = np.power(np.clip(rx * sdir[0] + ry * sdir[1] + rz * sdir[2], 0, 1), 900) * 7.0
    col = body * (1 - fres) + refl * fres + (sunc[None, None, :] * spec[..., None]) * (0.4 + 0.6 * fres)
    # horizonte: mistura com o céu para evitar linha dura
    hz = smoothstep(0.0, 0.030, -dy)[..., None]
    col = sk * (1 - hz) + col * hz
    # névoa de horizonte
    fog = (1 - np.exp(-dist * 0.0045))[..., None] * hz
    fogc = (hor * 0.9 * bright + sunc * 0.1)[None, None, :]
    col = col * (1 - fog) + fogc * fog
    return col

def seabed(px, pz, t, depth_floor_cam, sun_e):
    T = tex()
    rip = sample(T["sand"], (px * 9).astype(np.float32), (pz * 9).astype(np.float32))
    patch = sample(T["patch"], (px * 0.9).astype(np.float32), (pz * 0.9).astype(np.float32))
    sand = np.array([.62, .55, .40], np.float32)
    rock = np.array([.18, .20, .17], np.float32)
    reef1 = np.array([.55, .22, .20], np.float32)
    reef2 = np.array([.28, .22, .38], np.float32)
    m = smoothstep(-.1, .35, patch)[..., None]
    m2 = smoothstep(.45, .8, patch)[..., None]
    base = sand[None, None, :] * (1 - m) + rock[None, None, :] * m
    base = base * (1 - m2) + (reef1[None, None, :] * 0.6 + reef2[None, None, :] * 0.4 * (rip[..., None] * 0.5 + 0.5)) * m2
    base = base * (0.82 + 0.35 * rip[..., None])
    return base

def render_below(dx, dy, dz, cam, t, sun_e, sdir, sea_amp, floor_y):
    T = tex()
    depth = max(-cam[1], 0.02)
    bright = float(0.22 + 0.78 * smoothstep(-3, 18, sun_e))
    # --- luz ambiente da água (visão horizontal): azul-turquesa, escurece e azula com a profundidade
    amb_att = np.exp(-depth * np.array([.10, .046, .030], np.float32))
    amb = np.array([.03, .42, .55], np.float32) * amb_att * bright
    up = np.clip(dy, -1, 1)
    gradient = np.where(up >= 0, 0.50 + 1.1 * np.clip(up, 0, 1) ** 0.8, 0.50 + 0.42 * np.clip(up, -1, 0))[..., None]
    col = amb[None, None, :] * gradient
    # --- olhar para cima: janela de Snell + reflexão interna total
    upm = dy > 0.0
    dyu = np.where(upm, dy, 1.0)
    tt = depth / np.maximum(dyu, 1e-3)
    px = cam[0] + dx * tt; pz = cam[2] + dz * tt
    fade = 1.0 / (1.0 + tt * 0.04)
    nx, ny, nz = wave_normal(px, pz, t, sea_amp * 1.6, fade)
    ex, ez = dx - 0.0, dz
    # direção refratada (n=1.33)
    sin_i2 = np.clip(1 - dy * dy, 0, 1)
    sin_o = np.sqrt(sin_i2) * 1.333
    tir = sin_o >= 1.0
    hxz = np.sqrt(np.maximum(dx * dx + dz * dz, 1e-8))
    ox = dx / hxz * np.minimum(sin_o, 1.0) + nx * 0.5
    oz = dz / hxz * np.minimum(sin_o, 1.0) + nz * 0.5
    oy = np.sqrt(np.clip(1 - np.minimum(sin_o, 1.0) ** 2, 0.0001, 1))
    nrm = 1 / np.sqrt(ox * ox + oy * oy + oz * oz)
    skyc = sky(ox * nrm, np.maximum(oy * nrm, 0.0), oz * nrm, sun_e, sdir, t)
    win = (~tir).astype(np.float32)
    edge = smoothstep(0.0, 1.0, np.clip((1.0 - sin_o) * 14, 0, 1))
    path_att = np.exp(-tt[..., None] * np.array([.115, .042, .028], np.float32)[None, None, :] * 0.75)
    skyc = np.minimum(skyc, 3.0) * 0.82
    window = skyc * path_att * (win * edge)[..., None]
    # reflexão interna: espelho do mar (turquesa prateado e brilhante, com ondulação)
    shimmer = 0.75 + 0.5 * sample(T["w2"], (px * 17 + t * 5).astype(np.float32), (pz * 17 - t * 3).astype(np.float32))
    mirror = (WATER_SCAT * 1.15 + 0.12) * shimmer[..., None] * bright * np.exp(-depth * 0.02)
    mix_tir = (1 - win * edge)[..., None]
    surf = window + mirror * mix_tir * 0.8
    up_w = smoothstep(0.0, 0.55, dy)[..., None]
    col = col * (1 - up_w * 0.55) + surf * up_w * 0.75
    # --- olhar para baixo: leito marinho
    dwn = dy < 0
    dyd = np.where(dwn, -dy, 1.0)
    dfloor = max(cam[1] - floor_y, 1.0)
    td = np.where(dwn, dfloor / np.maximum(dyd, 1e-4), 1e4)
    fx = cam[0] + dx * td; fz = cam[2] + dz * td
    bed = seabed(fx, fz, t, dfloor, sun_e)
    # cáusticas (luz refratada da superfície)
    r1 = sample(T["ridge"], (fx * 5 + t * 3).astype(np.float32), (fz * 5 + t * 2).astype(np.float32))
    r2 = sample(T["ridge"], (fx * 7.5 - t * 2.4).astype(np.float32), (fz * 7.5 + t * 3.1).astype(np.float32))
    caus = np.power(np.clip(r1 * r2, 0, 1), 5.0) * 6.5
    depth_floor_from_surf = -floor_y
    caus_k = float(np.exp(-depth_floor_from_surf * 0.075) * 2.2 + 0.0)
    lightcol = (np.array([.55, .95, 1.0]) * np.exp(-depth_floor_from_surf * np.array([.07, .03, .02])) * bright).astype(np.float32)
    lit = bed * lightcol[None, None, :] * (0.55 + caus[..., None] * caus_k * 0.5)
    att = water_atten(td, depth)
    fogc = amb[None, None, :] * 1.15
    floorcol = lit * att + col * (1 - att)
    dw = (dy < 0)[..., None].astype(np.float32)
    col = col * (1 - dw) + floorcol * dw
    # --- raios de luz (god rays) convergindo ao sol refratado
    sw = np.array([sdir[0] / 1.333, sdir[1], sdir[2] / 1.333]); sw /= np.linalg.norm(sw)
    q = np.clip(dx * sw[0] + dy * sw[1] + dz * sw[2], 0, 1)
    e1 = np.cross(sw, [0, 0, 1.0]); e1 /= np.linalg.norm(e1); e2 = np.cross(sw, e1)
    a = dx * e1[0] + dy * e1[1] + dz * e1[2]; b = dx * e2[0] + dy * e2[1] + dz * e2[2]
    az = np.arctan2(b, a)
    sh = sample(T["shaft"], (az * 52 + t * 2.2).astype(np.float32), (np.full_like(az, 7.0) + t * 1.3).astype(np.float32))
    sh2 = sample(T["shaft"], (az * 23 - t * 1.5).astype(np.float32), (np.full_like(az, 33.0) - t * 0.9).astype(np.float32))
    shafts = 0.25 + 0.75 * smoothstep(-0.35, 0.65, sh * .55 + sh2 * .45)
    ray_str = np.power(q, 2.6) * smoothstep(-0.1, 0.35, dy) * shafts * np.exp(-depth * 0.045) * (0.2 + 0.8 * smoothstep(-3, 14, sun_e)) * (0.5 + 0.5 * smoothstep(0, 4, depth))
    ray_col = np.array([.60, .92, .95], np.float32)
    col = col + ray_col[None, None, :] * (ray_str * 0.30)[..., None]
    # brilho do disco solar visto de baixo está na janela de Snell (sky com disco)
    return col

# ------------------------------------------------------------------ fauna e partículas
def _hash(i, k):
    x = np.sin(i * 12.9898 + k * 78.233) * 43758.5453
    return x - np.floor(x)

def fauna_schedule(D):
    """Eventos determinísticos, escalados pela duração (sessões longas têm MAIS eventos, não repetição)."""
    rng = np.random.default_rng(2026)
    ev = []
    def place(kind, n, u0, u1, dur_s, **kw):
        for i in range(n):
            s = (u0 + (u1 - u0) * (i + rng.uniform(0.1, 0.9)) / n) * D
            ev.append(dict(kind=kind, t0=s, dur=dur_s * min(1.0, 0.45 + D / 3600.0 * 0.0 + D / 1800.0 * 0.55) if D < 1800 else dur_s,
                           seed=int(rng.integers(1, 1 << 30)), **kw))
    mins = D / 60.0
    place("school", max(2, int(round(mins / 4.2))), 0.215, 0.80, 80)
    place("tropical", max(2, int(round(mins / 4.0))), 0.24, 0.76, 65)
    place("turtle", max(1, int(round(mins / 7.5))), 0.30, 0.74, 70)
    place("whale", max(1, int(round(mins / 14.0))), 0.38, 0.62, 100)
    return ev

def ev_progress(ev, t):
    return (t - ev["t0"]) / ev["dur"]

def camera_vel(t, D):
    p0 = cam_pose(max(t - 0.5, 0), D)[0]; p1 = cam_pose(t + 0.5, D)[0]
    return (p1 - p0) / 1.0

def draw_fauna(layer, camobj, cam, t, D, sun_e, events, amb_col, depth_cam, att_k):
    """Desenha fauna como sprites projetados. Posições em coordenadas do mundo."""
    ppr_ref = camobj.H / np.radians(60) if camobj.kind == "persp" else camobj.R / (np.pi / 2)
    for ev in events:
        p = ev_progress(ev, t)
        if p < -0.02 or p > 1.02:
            continue
        env = float(smoothstep(0.0, 0.18, p) * (1 - smoothstep(0.82, 1.0, p)))
        if env <= 0.003:
            continue
        rng = np.random.default_rng(ev["seed"])
        kind = ev["kind"]
        # ponto de referência: relativo à câmera no instante t0 (mundo estático depois)
        cp0 = cam_pose(ev["t0"] + ev["dur"] * 0.5, D)[0]
        side = rng.choice([-1, 1]); yaw0 = rng.uniform(-0.5, 0.5)
        if kind == "school":
            n = int(rng.integers(70, 130)); dist0 = rng.uniform(9, 17); speed = rng.uniform(0.9, 1.5)
            base = cp0 + np.array([side * dist0 * np.cos(yaw0) * 0.8, rng.uniform(-1.5, 3.0), dist0 * 1.0 + 4])
            vel = np.array([-side * speed, rng.uniform(-0.05, 0.1), rng.uniform(-0.1, 0.2)])
            ctr = base + vel * (t - (ev["t0"] + ev["dur"] * 0.5))
            offs = rng.normal(size=(n, 3)) * np.array([1.5, 0.6, 1.1]) * (1 + 0.3 * np.sin(t / 7 + ev["seed"] % 7))
            ph = rng.uniform(0, 6.28, (n, 1))
            offs += np.sin(t * 0.6 + ph) * 0.18 * np.array([1, 1.4, 1])
            pts = ctr + offs
            length = 0.34; color = (196, 214, 226); color2 = (130, 164, 190)
        elif kind == "tropical":
            n = int(rng.integers(8, 20)); dist0 = rng.uniform(5.5, 10)
            base = cp0 + np.array([side * dist0 * 0.6, -depth_cam * 0.0 - rng.uniform(0.5, 3.0) + 0.0, dist0 + 3])
            ctr = base + np.array([0.0, 0.0, 0.4 * (t - (ev["t0"] + ev["dur"] / 2))])
            ang = t * rng.uniform(0.12, 0.25) + rng.uniform(0, 6.28, n)
            rad = rng.uniform(0.6, 2.6, n)
            pts = ctr + np.stack([np.cos(ang) * rad, np.sin(ang * 1.7) * 0.4, np.sin(ang) * rad], 1)
            length = 0.24; color = (246, 150, 50); color2 = (252, 214, 90)
        elif kind == "turtle":
            dist0 = rng.uniform(7, 11)
            vel = np.array([-side * 0.55, 0.0, 0.18])
            base = cp0 + np.array([side * dist0 * 0.8, rng.uniform(-2, 1.5), dist0 + 2])
            c = base + vel * (t - (ev["t0"] + ev["dur"] * 0.5))
            P = (c - cam)[None, :]
            px, py, ppr, ok, dist = camobj.project(P)
            if not ok[0]:
                continue
            _draw_turtle(layer, float(px[0]), float(py[0]), 1.15 * float(ppr[0]) / float(dist[0]), t, vel, camobj, cam, c,
                         amb_col, float(dist[0]), att_k, env, sun_e)
            continue
        elif kind == "whale":
            dist0 = rng.uniform(55, 80)
            vel = np.array([-side * 0.9, 0.0, 0.3])
            base = cp0 + np.array([side * dist0 * 0.85, rng.uniform(-4, 6), dist0 * 0.8 + 6])
            c = base + vel * (t - (ev["t0"] + ev["dur"] * 0.5))
            P = (c - cam)[None, :]
            px, py, ppr, ok, dist = camobj.project(P)
            if ok[0]:
                _draw_whale(layer, float(px[0]), float(py[0]), 14.0 * float(ppr[0]) / float(dist[0]), t, vel, camobj, cam, c,
                            amb_col, float(dist[0]), att_k, env)
            continue
        P = pts - cam
        px, py, ppr, ok, dist = camobj.project(P)
        v3 = (np.array([-1, 0, 0]) * side) if kind == "school" else None
        for i in range(len(pts)):
            if not ok[i]:
                continue
            Lpx = length * ppr[i] / dist[i]
            if Lpx < 1.2 or px[i] < -30 or px[i] > camobj.W + 30 or py[i] < -30 or py[i] > camobj.H + 30:
                continue
            fog = float(np.exp(-dist[i] * att_k))
            if kind == "school":
                vv = vel
            else:
                vv = np.array([-np.sin(ang[i]), 0.0, np.cos(ang[i])]) * 0.5 if kind == "tropical" else vel
            q = camobj.project(np.array([P[i], P[i] + vv * 0.3]))
            dxs, dys = q[0][1] - q[0][0], q[1][1] - q[1][0]
            a = np.arctan2(dys, dxs) if abs(dxs) + abs(dys) > 1e-6 else 0.0
            amb = np.asarray(amb_col) * 255
            col = tuple(int(c * fog + amb[k] * (1 - fog)) for k, c in enumerate(color))
            col2 = tuple(int(c * fog + amb[k] * (1 - fog)) for k, c in enumerate(color2))
            al = 235 * env * (0.35 + 0.65 * fog)
            layer.ellipse(px[i], py[i], Lpx * 0.5, Lpx * 0.15, col, al, a)
            tail_sw = np.sin(t * 6 + i) * 0.25
            ca, sa = np.cos(a), np.sin(a)
            bx, by = px[i] - ca * Lpx * 0.45, py[i] - sa * Lpx * 0.45
            tx, ty = -ca * Lpx * 0.38, -sa * Lpx * 0.38
            nx_, ny_ = -sa * Lpx * (0.18 + tail_sw), ca * Lpx * (0.18 + tail_sw)
            layer.poly([(bx, by), (bx + tx + nx_, by + ty + ny_), (bx + tx - nx_, by + ty - ny_)], col2, al * 0.9)

def _draw_turtle(layer, x, y, L, t, vel, camobj, cam, c, amb_col, dist, att_k, env, sun_e):
    """Tartaruga de perfil (vista lateral): casco em cúpula, plastrão claro, cabeça, nadadeiras com batida lenta."""
    if L < 3:
        return
    fog = float(np.exp(-dist * att_k))
    amb = np.asarray(amb_col) * 255
    def mix(col):
        return tuple(int(np.clip(col[k] * fog + amb[k] * (1 - fog), 0, 255)) for k in range(3))
    q = camobj.project(np.array([c - cam, c - cam + vel * 0.5]))
    vx, vy = q[0][1] - q[0][0], q[1][1] - q[1][0]
    sgn = 1.0 if vx >= 0 else -1.0
    tilt = np.arctan2(vy, abs(vx) + 1e-6) * 0.5
    ct, st = np.cos(tilt), np.sin(tilt)
    al = 250 * env
    def R(ox, oy):
        px, py = sgn * ox * L, oy * L
        return (x + px * ct - py * st, y + px * st + py * ct)
    ph = 2 * np.pi * t / 4.2
    shell = mix((78, 86, 52)); shell2 = mix((122, 124, 80)); skin = mix((132, 146, 112)); skin_d = mix((96, 108, 84)); dark = mix((56, 64, 44)); plast = mix((190, 180, 140))
    # nadadeira distante (mais escura)
    f2 = 0.5 * np.sin(ph + 0.8)
    layer.poly([R(0.16, 0.08), R(0.16 - 0.40 * np.cos(f2 + .4), 0.10 + 0.40 * np.sin(f2 + .5)), R(0.24, 0.12)], skin_d, al * 0.9)
    layer.poly([R(-0.34, 0.07), R(-0.52, 0.12 + 0.04 * np.sin(ph)), R(-0.30, 0.12)], skin_d, al * 0.9)
    # plastrão e casco
    layer.ellipse(*R(0.0, 0.10), 0.43 * L, 0.085 * L, plast, al, tilt if sgn > 0 else -tilt)
    layer.ellipse(*R(0.0, 0.0), 0.46 * L, 0.27 * L, shell, al, tilt if sgn > 0 else -tilt)
    layer.ellipse(*R(0.02, -0.07), 0.34 * L, 0.15 * L, shell2, al * 0.85, tilt if sgn > 0 else -tilt)
    for k in (-1, 0, 1):
        layer.ellipse(*R(0.02 + k * 0.17, -0.06), 0.07 * L, 0.06 * L, dark, al * 0.7)
    # cabeça e pescoço
    layer.poly([R(0.40, -0.05), R(0.58, -0.04), R(0.58, 0.05), R(0.40, 0.10)], skin, al)
    layer.ellipse(*R(0.60, 0.0), 0.095 * L, 0.065 * L, skin, al)
    layer.ellipse(*R(0.64, -0.015), 0.012 * L, 0.012 * L, (20, 24, 18), al)
    # nadadeira dianteira (próxima) — maior, batida lenta
    f1 = 0.55 * np.sin(ph)
    layer.poly([R(0.20, 0.06), R(0.20 - 0.50 * np.cos(f1 + .35), 0.08 + 0.50 * np.sin(f1 + .45)), R(0.30 - 0.38 * np.cos(f1 + .35), 0.11 + 0.38 * np.sin(f1 + .45)), R(0.30, 0.13)], skin, al)
    layer.poly([R(-0.36, 0.06), R(-0.58, 0.12 + 0.05 * np.sin(ph + 1)), R(-0.30, 0.13)], skin, al)

def _draw_whale(layer, x, y, L, t, vel, camobj, cam, c, amb_col, dist, att_k, env):
    if L < 6:
        return
    fog = float(np.exp(-dist * att_k * 0.85))
    amb = np.asarray(amb_col) * 255
    col = tuple(int((38, 62, 84)[k] * 0.7 * fog + amb[k] * (1 - fog) * 0.9) for k in range(3))
    q = camobj.project(np.array([c - cam, c - cam + vel * 0.5]))
    a = np.arctan2(q[1][1] - q[1][0], q[0][1] - q[0][0])
    ca, sa = np.cos(a), np.sin(a)
    wag = np.sin(2 * np.pi * t / 9.0) * 0.06
    def R(ox, oy):
        return (x + ca * ox * L - sa * oy * L, y + sa * ox * L + ca * oy * L)
    body = [R(0.5, 0.0), R(0.40, 0.08), R(0.1, 0.12), R(-0.2, 0.09), R(-0.45, 0.025 + wag), R(-0.5, 0.0), R(-0.45, -0.03 + wag),
            R(-0.2, -0.07), R(0.1, -0.1), R(0.4, -0.07)]
    layer.poly(body, col, 215 * env * (0.25 + 0.75 * fog))
    layer.poly([R(-0.47, wag), R(-0.62, 0.12 + wag * 2), R(-0.57, wag), R(-0.62, -0.1 + wag * 2)], col, 205 * env * (0.25 + 0.75 * fog))
    layer.poly([R(0.12, 0.06), R(-0.02, 0.26), R(-0.1, 0.07)], col, 200 * env * (0.25 + 0.75 * fog))

def draw_particles(layer, camobj, cam, t, amb_col, depth, sun_e):
    """Neve marinha e bolhas."""
    n = 220
    i = np.arange(n)
    ox = (_hash(i, 1) - .5) * 24; oz = (_hash(i, 2) * 22 + 1.5); oy = (_hash(i, 3) - .5) * 14
    drift = np.stack([np.sin(t * 0.07 + i) * 0.4, -t * 0.05 + np.sin(t * 0.11 + i * 2.3) * 0.2, np.cos(t * 0.05 + i) * 0.3], 1)
    pts = np.stack([ox, oy, oz], 1) + drift
    pts[:, 1] = (pts[:, 1] + 7) % 14 - 7
    px, py, ppr, ok, dist = camobj.project(pts)
    amb = np.asarray(amb_col) * 255
    brightness = 0.25 + 0.75 * smoothstep(-3, 15, sun_e)
    for k in range(n):
        if not ok[k]:
            continue
        r = 0.012 * ppr[k] / dist[k]
        if r < 0.45:
            r = 0.45
        fogv = float(np.exp(-dist[k] * 0.07))
        a = 120 * fogv * brightness
        layer.ellipse(px[k], py[k], r, r, (235, 245, 240), a)

def draw_bubbles(layer, camobj, cam, t, D, amb_col):
    """Bolhas na travessia da superfície (≈ 05:30–08:00 na sessão de 30 min)."""
    tc = 0.2 * D
    win0, win1 = tc - 0.012 * D, tc + 0.03 * D
    if not (win0 - 20 < t < win1 + 20):
        return
    n = 90
    for i in range(n):
        tb = win0 + (win1 - win0) * _hash(i, 5)
        age = t - tb
        if age < 0 or age > 14:
            continue
        cp = cam_pose(tb, D)[0]
        p = cp + np.array([(_hash(i, 6) - .5) * 5.0, -1.0 + (_hash(i, 7) - .5) * 1.5, 2.0 + _hash(i, 8) * 5.0])
        p = p + np.array([np.sin(age * 1.7 + i) * 0.15, age * (0.55 + 0.4 * _hash(i, 9)), np.cos(age * 1.3 + i) * 0.1])
        px, py, ppr, ok, dist = camobj.project((p - cam)[None, :])
        if not ok[0]:
            continue
        r = (0.014 + 0.03 * _hash(i, 10)) * ppr[0] / dist[0]
        env = float(smoothstep(0, 1.2, age) * (1 - smoothstep(10, 14, age)))
        layer.ellipse(px[0], py[0], r, r, (225, 245, 250), 85 * env)
        layer.ellipse(px[0] - r * 0.3, py[0] - r * 0.3, r * 0.35, r * 0.35, (255, 255, 255), 150 * env)

# ------------------------------------------------------------------ corais (sprites)
def _coral_shape(kind, seed):
    rng = np.random.default_rng(seed)
    segs = []
    if kind == "branch":
        def grow(x, y, ang, ln, depth):
            x2, y2 = x + np.cos(ang) * ln, y + np.sin(ang) * ln
            segs.append((x, y, x2, y2, depth))
            if depth < 4:
                for s in (-1, 1):
                    grow(x2, y2, ang + s * rng.uniform(0.3, 0.7), ln * rng.uniform(0.62, 0.8), depth + 1)
        for k in range(rng.integers(2, 4)):
            grow(rng.uniform(-0.2, 0.2), 0, np.pi / 2 + rng.uniform(-0.5, 0.5), 0.45, 0)
    return segs

CORAL_COLORS = [(214, 92, 76), (222, 138, 58), (170, 70, 130), (110, 84, 170), (210, 180, 90), (206, 100, 112)]

def draw_corals(layer, camobj, cam, floor_y, t, amb_col, att_k, sun_e, base=None):
    cell = 9.0
    cx0, cz0 = int(np.floor(cam[0] / cell)), int(np.floor(cam[2] / cell))
    amb = np.asarray(amb_col) * 255
    items = []
    for ix in range(cx0 - 6, cx0 + 7):
        for iz in range(cz0 - 1, cz0 + 6):
            for k in range(3):
                h = lambda s: _hash(ix * 7.1 + k * 3.3 + s, iz * 5.7 + s * 1.7)
                x = (ix + h(1)) * cell; z = (iz + h(2)) * cell
                kind = [0, 0, 1, 3, 0, 1][int(h(3) * 6)]
                size = 1.1 + 2.0 * h(4)
                col = CORAL_COLORS[int(h(5) * len(CORAL_COLORS))]
                items.append((np.array([x, floor_y, z]), kind, size, col, int(h(6) * 1e6)))
    items.sort(key=lambda it: -np.linalg.norm(it[0] - cam))
    P = np.array([it[0] - cam for it in items])
    px, py, ppr, ok, dist = camobj.project(P)
    brightness = 0.28 + 0.72 * smoothstep(-3, 18, sun_e)
    depthf = max(0.0, -floor_y)
    for idx, (pos, kind, size, col, seed) in enumerate(items):
        if not ok[idx] or dist[idx] > 55 or dist[idx] < 3.0:
            continue
        s = size * ppr[idx] / dist[idx]
        if s < 3 or px[idx] < -s or px[idx] > camobj.W + s or py[idx] < -s * 0.2 or py[idx] > camobj.H + s * 2:
            continue
        fog = float(np.exp(-dist[idx] * att_k * 1.25))
        if base is not None:
            bx = int(np.clip(px[idx], 0, camobj.W - 1)); by = int(np.clip(py[idx] - s * 0.2, 0, camobj.H - 1))
            amb = base[by, bx].astype(np.float32)
        light = brightness * np.array([0.55, 0.9, 1.0]) * np.exp(-depthf * np.array([.04, .018, .012]))
        c = tuple(int(np.clip(col[k] * light[k] * fog + amb[k] * (1 - fog), 0, 255)) for k in range(3))
        c_dark = tuple(int(v * 0.7) for v in c)
        sway = np.sin(t * 0.7 + seed) * 0.02
        x0, y0 = px[idx], py[idx]
        al = 255 * (0.55 + 0.45 * fog)
        if kind == 0:  # ramificado
            segs = _coral_shape("branch", seed)
            for (x1, y1, x2, y2, d) in segs:
                w = max(1.0, s * 0.06 * (1 - d * 0.18))
                a1 = (x0 + (x1 + sway * y1) * s * 0.6, y0 - y1 * s * 0.6)
                a2 = (x0 + (x2 + sway * y2) * s * 0.6, y0 - y2 * s * 0.6)
                nx_, ny_ = -(a2[1] - a1[1]), (a2[0] - a1[0]); nl = np.hypot(nx_, ny_) + 1e-6
                nx_, ny_ = nx_ / nl * w, ny_ / nl * w
                layer.poly([(a1[0] - nx_, a1[1] - ny_), (a1[0] + nx_, a1[1] + ny_), (a2[0] + nx_ * .7, a2[1] + ny_ * .7), (a2[0] - nx_ * .7, a2[1] - ny_ * .7)], c, al)
        elif kind == 1:  # leque / gorgônia: raios finos e arcos de treliça
            ang_l = np.linspace(0.30, np.pi - 0.30, 13)
            rr_l = [s * 0.5 * (0.85 + 0.15 * np.sin(a_ * 5 + seed)) for a_ in ang_l]
            for ring in (1.0, 0.62, 0.34):
                pts_r = [(x0 + np.cos(a_) * r_ * ring * 0.85 + sway * s * np.sin(a_), y0 - np.sin(a_) * r_ * ring) for a_, r_ in zip(ang_l, rr_l)]
                for q in range(len(pts_r) - 1):
                    (xa, ya), (xb, yb) = pts_r[q], pts_r[q + 1]
                    wl = max(0.8, s * 0.012)
                    layer.poly([(xa, ya - wl), (xb, yb - wl), (xb, yb + wl), (xa, ya + wl)], c, al * 0.9)
            for a_, r_ in zip(ang_l, rr_l):
                tip = (x0 + np.cos(a_) * r_ * 0.85 + sway * s * np.sin(a_), y0 - np.sin(a_) * r_)
                wl = max(0.9, s * 0.016)
                layer.poly([(x0 - wl, y0), (x0 + wl, y0), (tip[0] + wl * 0.5, tip[1]), (tip[0] - wl * 0.5, tip[1])], c, al * 0.95)
        elif kind == 2:  # rocha/domo coberto de coral (escuro, assentado no leito)
            rc = tuple(int(v * 0.45 + amb[k] * 0.35) for k, v in enumerate(c))
            layer.ellipse(x0, y0 - s * 0.10, s * 0.55, s * 0.30, rc, al)
            layer.ellipse(x0 + s * 0.12, y0 - s * 0.20, s * 0.18, s * 0.09, c, al * 0.35)
        else:  # tubos
            for j in range(5):
                ox = (j - 2) * s * 0.11
                hh = s * (0.3 + 0.12 * ((seed >> j) & 3))
                layer.poly([(x0 + ox - s * .035, y0), (x0 + ox + s * .035, y0), (x0 + ox + s * .028 + sway * s, y0 - hh), (x0 + ox - s * .028 + sway * s, y0 - hh)], c, al)

# ------------------------------------------------------------------ quadro
def frame(camobj, rays, t, D, mask=None):
    cam_pos, yaw, pitch, sun_e = cam_pose(t, D)
    u = t / D
    # câmera: yaw/pitch variam com o tempo (para cúpula, pitch = inclinação do zênite da cúpula; fixo em calibração)
    if camobj.kind == "persp":
        camobj.right, camobj.up, camobj.fwd = _rot_cam(yaw, pitch)
    else:
        camobj.right, camobj.up, camobj.fwd = _rot_cam(yaw, DOME_PITCH + 0.35 * pitch)
    dx, dy, dz = (rays[..., 0], rays[..., 1], rays[..., 2]) if rays is not None else None
    return cam_pos, sun_e

def _rot_cam(yaw, pitch):
    from visual_engine import _rot
    return _rot(np.radians(yaw), np.radians(pitch))

def _dome_pitch(t, D, pitch):
    """Inclinação do zênite da cúpula por fase: céu/horizonte no começo e no fim; olhar para baixo (recife, fauna) no mergulho.
    ZFS_DOME_PITCH=<graus> força um valor fixo (calibração)."""
    import os
    if os.environ.get('ZFS_DOME_PITCH'):
        return float(os.environ['ZFS_DOME_PITCH'])
    u = t / D
    return float(keyframes([(0, 38), (.15, 36), (.21, -6), (.30, -22), (.62, -22), (.75, -4), (.84, 30), (1, 38)], u)) + 0.3 * pitch

DOME_PITCH = 38.0   # inclinação do zênite da cúpula em relação ao horizonte da cena (parâmetro de calibração)

def render_frame(camobj, t, D, rays_cache=None, grain=True):
    """Renderiza um quadro (uint8 HxWx3)."""
    T = tex()
    cam_pos, yaw, pitch, sun_e = cam_pose(t, D)
    if camobj.kind == "persp":
        from visual_engine import _rot
        camobj.right, camobj.up, camobj.fwd = _rot(np.radians(yaw), np.radians(pitch))
    else:
        from visual_engine import _rot
        camobj.right, camobj.up, camobj.fwd = _rot(np.radians(yaw * 0.6), np.radians(_dome_pitch(t, D, pitch)))
    rays = camobj.rays()
    dx, dy, dz = rays[..., 0], rays[..., 1], rays[..., 2]
    sdir = sun_dir(sun_e, az=8 + 6 * np.sin(t / 300.0))
    u = t / D
    sea_amp = float(0.45 + 0.25 * np.sin(2 * np.pi * t / 190.0))
    sea_amp *= float(1.0 - 0.35 * smoothstep(.1, .2, u) * (1 - smoothstep(.8, .9, u)))
    y = cam_pos[1]
    wa = float(smoothstep(-0.55, 0.18, y))
    floor_y = -24.0
    col = None
    if wa > 0.001:
        ca = render_above(dx, dy, dz, cam_pos, t, sun_e, sdir, sea_amp)
        col = ca * wa
    if wa < 0.999:
        cb = render_below(dx, dy, dz, cam_pos, t, sun_e, sdir, sea_amp, floor_y)
        col = cb * (1 - wa) if col is None else col + cb * (1 - wa)
    exposure = float(0.70 + 0.30 * (1 - wa))
    img = tonemap(col, exposure)
    # bloom barato
    lum = img.mean(-1)
    thr = np.clip((lum - 0.80) * 2.4, 0, 1)[..., None] * img
    small = Image.fromarray(to_img(thr)).resize((max(2, camobj.W // 8), max(2, camobj.H // 8)), Image.BILINEAR)
    small = small.filter(ImageFilter.GaussianBlur(4)).resize((camobj.W, camobj.H), Image.BICUBIC)
    img = np.clip(img + np.asarray(small, np.float32) / 255.0 * 0.38, 0, 1)
    if camobj.kind == "persp":  # vinheta suave
        h, w = img.shape[:2]
        yy, xx = np.mgrid[0:h, 0:w]
        r2 = ((xx - w / 2) / (w / 2)) ** 2 * 0.55 + ((yy - h / 2) / (h / 2)) ** 2 * 0.65
        img = img * (1 - 0.22 * np.clip(r2, 0, 1.4))[..., None]
    base = to_img(img)
    # sprites
    depth = max(-y, 0.0)
    if depth > 0.05 or wa < 0.999:
        amb = (WATER_SCAT * np.exp(-max(depth, 0.5) * np.array([.075, .030, .020])) * float(0.22 + 0.78 * smoothstep(-3, 18, sun_e)))
        amb_disp = np.clip(np.power(amb * 1.9, 1 / 2.2), 0, 1)
        layer = SpriteLayer(camobj.W, camobj.H, ss=2 if camobj.W * camobj.H < 1.3e6 else 1)
        att_k = 0.022
        sprite_scale = camobj.W / 1280.0
        if wa < 0.5:
            draw_corals(layer, camobj, cam_pos, floor_y, t, amb_disp, att_k, sun_e, base)
            draw_fauna(layer, camobj, cam_pos, t, D, sun_e, fauna_events(D), amb_disp, depth, att_k)
            draw_particles(layer, camobj, cam_pos, t, amb_disp, depth, sun_e)
        draw_bubbles(layer, camobj, cam_pos, t, D, amb_disp)
        out = layer.composite(base)
    else:
        out = base.astype(np.float32) / 255.0
    if camobj.kind == "fisheye" and camobj.mask is not None:
        out = out * camobj.mask[..., None]
    return to_img(out)

_FE = {}
def fauna_events(D):
    if D not in _FE:
        _FE[D] = fauna_schedule(D)
    return _FE[D]
