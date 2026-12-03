"""Desenhos técnicos (corte, planta, fluxo) e ilustrações conceituais do interior da Bubble projetadas com os próprios frames fulldome do motor.
NÃO são fotografias nem renders fotorrealistas: são esquemas e ilustrações geradas por código."""
import os, sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); FONT = os.path.join(HERE, '..', '..', 'zion-frequency-studio', 'shared_library', 'fonts')
MUSGO, PRETO, CREME, DOUR, AREIA = (27, 33, 23), (4, 6, 5), (254, 245, 240), (201, 179, 126), (222, 214, 191)
F = lambda n, s: ImageFont.truetype(os.path.join(FONT, n + '.ttf'), s)
def title(d, W, t, sub=None):
    d.text((W / 2, 46), t, font=F('cormorant', 40), fill=CREME, anchor='mm'); 
    if sub: d.text((W / 2, 86), sub, font=F('aventa', 18), fill=DOUR, anchor='mm')
def lab(d, xy, text, to=None, anchor='lm', size=17, col=CREME):
    d.text(xy, text, font=F('aventa', size), fill=col, anchor=anchor)
    if to: d.line([xy, to], fill=DOUR, width=1)
def corte():
    W, H = 2000, 1000; im = Image.new('RGB', (W, H), PRETO); d = ImageDraw.Draw(im); title(d, W, 'CORTE ESQUEMÁTICO · BUBBLE ZION FREQUENCY', 'Sem escala · valores de exemplo (Ø 4,0 m) · a medir na Bubble real')
    cx, cy, R = 520, 560, 330  # esfera (círculo); piso a y=cy+170
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=AREIA, width=4); d.ellipse([cx - R - 14, cy - R - 14, cx + R + 14, cy + R + 14], outline=(70, 80, 60), width=10)
    fy = cy + 170; d.rectangle([cx - 300, fy, cx + 300, fy + 14], fill=(60, 52, 36), outline=DOUR)           # piso
    d.pieslice([cx - R, cy - R, cx + R, cy + R], 190, 350, fill=(14, 20, 24))                                  # área de projeção
    # feixe do projetor (fisheye 180°) do piso ao domo
    px, py = cx, fy - 6; d.polygon([(px, py), (cx - 280, cy - 165), (cx + 280, cy - 165)], fill=(16, 38, 52)); 
    for a in np.linspace(-80, 80, 9): x = px + math.sin(math.radians(a)) * 400; y = py - math.cos(math.radians(a)) * 480; d.line([(px, py), (x, y)], fill=(40, 120, 150), width=1)
    d.rectangle([px - 30, py - 20, px + 30, py], fill=DOUR); d.ellipse([px - 14, py - 34, px + 14, py - 10], fill=CREME)  # projetor + lente
    for sx in (-1, 1):  # espreguiçadeiras reclinadas
        x0 = cx + sx * 130; d.polygon([(x0 - 75, fy - 34), (x0 + 75, fy - 62), (x0 + 75, fy - 48), (x0 - 75, fy - 22)], fill=(110, 90, 60), outline=AREIA); d.rectangle([x0 - 70, fy - 22, x0 - 60, fy], fill=AREIA); d.rectangle([x0 + 60, fy - 48, x0 + 70, fy], fill=AREIA)
        d.ellipse([x0 + 78, fy - 80, x0 + 112, fy - 50], fill=(150, 130, 100))
    d.arc([cx - R + 40, cy - R + 40, cx + R - 40, cy + R - 40], 200, 340, fill=DOUR, width=3)
    # periféricos
    d.rectangle([cx - 260, fy - 70, cx - 220, fy - 14], fill=(90, 90, 90)); d.rectangle([cx + 230, fy - 70, cx + 270, fy - 14], fill=(90, 90, 90))
    d.rectangle([cx + 150, fy - 6, cx + 210, fy + 28], fill=(70, 60, 40), outline=DOUR)
    d.ellipse([cx - R + 8, cy - 20, cx - R + 36, cy + 8], fill=DOUR); d.ellipse([cx + R - 36, cy - 20, cx + R - 8, cy + 8], fill=DOUR)
    d.rectangle([cx + R + 40, cy + 20, cx + R + 140, cy + 120], outline=DOUR, width=2)
    lab(d, (cx + R + 150, cy - 130), '1  Cobertura blackout externa', (cx + R + 14, cy - 135)); lab(d, (cx + R + 150, cy - 80), '2  Superfície interna de projeção (pano preto OU branco: a testar)', (cx + R - 30, cy - 100))
    lab(d, (cx + R + 150, cy - 30), '3  Projetor no piso → zênite (lente fisheye 180° ou espelho esférico)', (px + 30, py - 10)); lab(d, (cx + R + 150, cy + 20), '4  Espreguiçadeiras de luxo (2)  ·  transdutores vibroacústicos opcionais', (cx + 205, fy - 55))
    lab(d, (cx + R + 150, cy + 70), '5  Anel de luz RGBW (periferia)', (cx + R - 22, cy - 6)); lab(d, (cx + R + 150, cy + 120), '6  Caixas de som + subwoofer', (cx + 240, fy - 40)); lab(d, (cx + R + 150, cy + 170), '7  Ventilador auxiliar de brisa (silencioso)', (cx - 240, fy - 55))
    lab(d, (cx + R + 150, cy + 220), '8  Difusor de aroma (opcional, sequência controlada)', (cx + 180, fy + 10)); lab(d, (cx + R + 150, cy + 270), '9  Insuflação/ventilação essencial da Bubble: INDEPENDENTE do software', None, col=(255, 160, 150))
    lab(d, (cx + R + 150, cy + 320), 'Mini PC/GPU, rede e tablet de controle: fora da Bubble (rack ao lado)', None, col=AREIA); im.save(os.path.join(HERE, '01_corte_esquematico.png'))
def planta():
    W, H = 1200, 900; im = Image.new('RGB', (W, H), PRETO); d = ImageDraw.Draw(im); title(d, W, 'PLANTA ESQUEMÁTICA', 'Vista de cima · sem escala'); cx, cy, R = 600, 480, 300
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=AREIA, width=4); d.ellipse([cx - 28, cy - 28, cx + 28, cy + 28], fill=DOUR); lab(d, (cx, cy + 50), 'Projetor (centro do piso, apontando ao zênite)', None, 'mm', 15)
    for sx in (-1, 1): x0 = cx + sx * 120; d.rounded_rectangle([x0 - 50, cy - 170, x0 + 50, cy + 120], 24, fill=(110, 90, 60), outline=AREIA); 
    lab(d, (cx - 120, cy - 190), 'Espreguiçadeira A', None, 'mm', 15); lab(d, (cx + 120, cy - 190), 'Espreguiçadeira B', None, 'mm', 15)
    for a, t in [(200, 'Caixa L'), (340, 'Caixa R'), (270, 'Sub')]: x = cx + (R - 40) * math.cos(math.radians(a)); y = cy - (R - 40) * math.sin(math.radians(a)); d.rectangle([x - 22, y - 22, x + 22, y + 22], fill=(90, 90, 90)); lab(d, (x, y - 34), t, None, 'mm', 14)
    for a, t in [(120, 'Brisa'), (60, 'Aroma')]: x = cx + (R - 36) * math.cos(math.radians(a)); y = cy - (R - 36) * math.sin(math.radians(a)); d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=DOUR); lab(d, (x, y - 28), t, None, 'mm', 14)
    d.arc([cx - R + 14, cy - R + 14, cx + R - 14, cy + R - 14], 0, 360, fill=(60, 140, 170), width=3); lab(d, (cx + R + 20, cy - 40), 'Anel RGBW', None, 'lm', 15); d.rectangle([cx - 30, cy + R - 16, cx + 30, cy + R + 20], fill=AREIA); lab(d, (cx, cy + R + 40), 'Entrada', None, 'mm', 15)
    im.save(os.path.join(HERE, '02_planta_esquematica.png'))
def fluxo():
    W, H = 1500, 800; im = Image.new('RGB', (W, H), PRETO); d = ImageDraw.Draw(im); title(d, W, 'FLUXO DE SINAIS · ZION FREQUENCY ENGINE', 'Integração física desativada por padrão (simulação) · segurança da Bubble independente')
    OY = 70
    def box(x, y, w, h, t, sub='', col=DOUR): y += OY; d.rounded_rectangle([x, y, x + w, y + h], 14, outline=col, fill=MUSGO, width=2); d.text((x + w / 2, y + h / 2 - (10 if sub else 0)), t, font=F('aventa', 18), fill=CREME, anchor='mm'); 
    def box2(x, y, w, h, t, sub, col=DOUR): box(x, y, w, h, t, sub, col); d.text((x + w / 2, y + OY + h / 2 + 16), sub, font=F('aventa', 13), fill=AREIA, anchor='mm')
    def arrow(a, b, t=''): a = (a[0], a[1] + OY); b = (b[0], b[1] + OY); d.line([a, b], fill=DOUR, width=3); ang = math.atan2(b[1] - a[1], b[0] - a[0]); d.polygon([b, (b[0] - 14 * math.cos(ang - .4), b[1] - 14 * math.sin(ang - .4)), (b[0] - 14 * math.cos(ang + .4), b[1] - 14 * math.sin(ang + .4))], fill=DOUR); 
    box2(40, 120, 230, 90, 'Tablet / PC do operador', 'Painel (navegador)'); box2(40, 300, 230, 90, 'Música', 'biblioteca / MP3·WAV·FLAC'); 
    box2(380, 200, 260, 120, 'ZION ENGINE', 'Web Audio FFT → features → limites de segurança'); box2(740, 80, 240, 90, 'Saída do cliente', 'WebGL2 · STANDARD/WIDE/FULLDOME/MULTI', DOUR); box2(740, 220, 240, 90, 'Servidor local', 'Node · guarda · registro · simulador'); box2(740, 360, 240, 90, 'Áudio', 'caixas + subwoofer + transdutor')
    for i, (t, s) in enumerate([('Projetor(es)', 'fisheye / espelho'), ('Luz RGBW', 'Art-Net / DMX'), ('Brisa aux.', 'MQTT / relé'), ('Aroma', 'MQTT / relé · sequência'), ('Vibração', 'OSC / amplificador')]): box2(1100, 70 + i * 100, 200, 78, t, s)
    arrow((270, 165), (380, 240)); arrow((270, 345), (380, 290)); arrow((640, 240), (740, 125)); arrow((640, 260), (740, 265)); arrow((640, 300), (740, 405)); arrow((980, 125), (1100, 108)); 
    for i in range(1, 5): arrow((980, 265), (1100, 108 + i * 100 - 0))
    box2(380, 520, 600, 90, 'GUARDA DE SEGURANÇA', 'tetos · opt-in · intervalos de aroma · interrupção imediata · bloqueia ventilação/insuflação', (255, 170, 160)); d.text((750, 760), 'Insuflação, pressurização, ventilação essencial e alarmes: sistema separado, fora do escopo e fora do alcance do software.', font=F('aventa', 16), fill=(255, 170, 160), anchor='mm')
    im.save(os.path.join(HERE, '03_fluxo_de_sinais.png'))
def interior(frame_path, out, label, W=1600, H=900):
    """Vista de quem está deitado: câmera no piso olhando ao zênite; imagem fulldome mapeada na cúpula (fisheye equidistante) + espreguiçadeiras + brilho no piso."""
    fr = np.asarray(Image.open(frame_path).convert('RGB')).astype(np.float32) / 255.0; S = fr.shape[0]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); fov = math.radians(115); f = (W / 2) / math.tan(fov / 2)
    dx = (xx - W / 2) / f; dy = -(yy - H / 2) / f; dz = np.ones_like(dx); n = np.sqrt(dx * dx + dy * dy + dz * dz); dx, dy, dz = dx / n, dy / n, dz / n
    tilt = math.radians(52); ct, st = math.cos(tilt), math.sin(tilt)   # câmera inclinada: olha para cima (zênite) a 52° do horizonte
    # eixo "up" do mundo = y; câmera aponta para (0, sin(tilt), cos(tilt))
    wx, wy, wz = dx, dy * ct + dz * st, -dy * st + dz * ct; wy, wz = wz * 0 + (dy * st + dz * ct), (dz * ct - dy * st)
    # origem da câmera a 0,35 m do piso, deslocada p/ lado; esfera de raio 2 centrada em y=0
    ox, oy, oz = -0.35, -1.3, -0.2; R = 2.0; b = ox * wx + oy * wy + oz * wz; c = ox * ox + oy * oy + oz * oz - R * R; disc = np.maximum(b * b - c, 0); t = -b + np.sqrt(disc)
    hx, hy, hz = ox + t * wx, oy + t * wy, oz + t * wz; hn = np.sqrt(hx * hx + hy * hy + hz * hz); ux, uy, uz = hx / hn, hy / hn, hz / hn
    theta = np.arccos(np.clip(uy, -1, 1)); r = theta / (math.pi / 2); phi = np.arctan2(uz, ux); u = 0.5 + 0.5 * r * np.cos(phi); v = 0.5 - 0.5 * r * np.sin(phi)
    ok = (uy > 0.0) & (r < 1)
    px = np.clip((u * (S - 1)).astype(int), 0, S - 1); py = np.clip((v * (S - 1)).astype(int), 0, S - 1); col = fr[py, px] * ok[..., None]
    col = col * (0.78 + 0.32 * (uy[..., None]))  # luz mais forte no zênite
    base = np.zeros((H, W, 3), np.float32) + np.array([0.012, 0.015, 0.014])
    # parede/piso: abaixo do horizonte da esfera, tom escuro com reflexo da imagem
    glow = col.reshape(-1, 3).mean(0) * 0.35; below = (uy <= 0.02)[..., None]; img = np.where(below, base + glow * 0.28 * (1 + uy[..., None] * 0), col + base * 0.4)
    im = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6)); d = ImageDraw.Draw(im, 'RGBA')
    for sx, ph in ((-1, 0.0), (1, 0.0)):  # silhuetas das duas espreguiçadeiras na parte de baixo do quadro
        x0 = W / 2 + sx * 330; d.polygon([(x0 - 330, H), (x0 + 330, H), (x0 + 230, H - 150), (x0 - 230, H - 190)], fill=(6, 6, 6, 235)); d.ellipse([x0 - 70, H - 215, x0 + 70, H - 120], fill=(4, 4, 4, 240))
    for k in range(3): d.rectangle([0, H - 14 + k, W, H], fill=(0, 0, 0, 60))
    d.text((20, 18), label, font=F('aventa', 22), fill=(254, 245, 240, 220)); d.text((20, H - 28), 'Ilustração conceitual gerada pelo motor ZION FREQUENCY (frames fulldome reais mapeados na cúpula). Não é fotografia.', font=F('aventa', 14), fill=(222, 214, 191, 200))
    im.save(out)
if __name__ == '__main__':
    corte(); planta(); fluxo()
    for key, label in [('ocean_particles', 'OCEAN PARTICLES'), ('infinite_universe', 'INFINITE UNIVERSE'), ('golden_frequency', 'GOLDEN FREQUENCY'), ('aurora', 'AURORA')]:
        fp = os.path.join(HERE, '..', 'demos', f'demo_{key}_fulldome.mp4')
        if os.path.exists(fp):
            tmp = os.path.join(HERE, f'_f_{key}.png'); os.system(f'ffmpeg -v error -y -ss 20 -i "{fp}" -frames:v 1 "{tmp}"'); interior(tmp, os.path.join(HERE, f'04_interior_{key}.png'), label); os.remove(tmp)
