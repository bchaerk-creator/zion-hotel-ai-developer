"""Materiais de marketing: stills 4K, capa, thumbnail, teasers, reels e vídeo institucional (sobreposições de texto
só nos materiais promocionais; as sessões imersivas não têm texto). Identidade Zion: musgo, preto, dourado discreto."""
import os, sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, "..", "shared_library", "fonts")
LOGO = os.path.join(HERE, "..", "shared_library", "zion-logo-claro.png")
CREME, DOUR, MUSGO, PRETO = (254, 245, 240), (201, 179, 126), (27, 33, 23), (4, 6, 5)
SLOGAN = "Uma imersão sensorial para desacelerar corpo, mente e emoções."
TAG = "Immersive Sensory Wellness Experience"

def F(name, size, wght=None):
    f = ImageFont.truetype(os.path.join(FD, name + ".ttf"), int(size))
    if wght is not None:
        try: f.set_variation_by_axes([wght])
        except Exception: pass
    return f

def tracked(draw, xy, text, font, fill, track=0.2, anchor="mm", stroke=0):
    """Texto com espaçamento entre letras; xy é o centro (anchor mm) ou esquerda (anchor lm)."""
    widths = [draw.textlength(c, font=font) for c in text]
    gap = font.size * track
    total = sum(widths) + gap * (len(text) - 1)
    x, y = xy
    x0 = x - total / 2 if anchor == "mm" else x
    for c, w in zip(text, widths):
        draw.text((x0, y), c, font=font, fill=fill, anchor="lm")
        x0 += w + gap
    return total

def gradient_overlay(W, H, top=0.0, bottom=0.62, tint=PRETO):
    ys = np.linspace(0, 1, H)[:, None]
    a = np.clip(top * (1 - ys) ** 1.6 + bottom * ys ** 1.7, 0, 1)
    arr = np.zeros((H, W, 4), np.uint8); arr[..., :3] = tint
    arr[..., 3] = (np.repeat(a, W, 1) * 255).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")

def fit_size(draw, text, fname, wght, size, track, max_w):
    f = F(fname, size, wght)
    tot = sum(draw.textlength(c, font=f) for c in text) + f.size * track * (len(text) - 1)
    return size if tot <= max_w else size * max_w / tot

def title_layer(W, H, exp_title, vertical=False):
    im = gradient_overlay(W, H, 0.25, 0.55)
    d = ImageDraw.Draw(im)
    s = min(W, H) if W > H else W * 0.72
    cy = H * (0.76 if not vertical else 0.80)
    tracked(d, (W / 2, cy), "ZION FREQUENCY", F("cormorant", fit_size(d, "ZION FREQUENCY", "cormorant", 400, s * 0.085, 0.28, W * 0.82), 400), CREME, 0.28)
    d.line([(W / 2 - s * 0.07, cy + s * 0.075), (W / 2 + s * 0.07, cy + s * 0.075)], fill=DOUR, width=max(1, int(s * 0.002)))
    tracked(d, (W / 2, cy + s * 0.125), exp_title, F("aventa", s * 0.032, 400), DOUR, 0.42)
    return im

def end_layer(W, H, exp_title, vertical=False):
    im = Image.new("RGBA", (W, H), (*MUSGO, 150))
    d = ImageDraw.Draw(im)
    s = min(W, H)
    lg = Image.open(LOGO).convert("RGBA")
    lw = int(s * (0.34 if not vertical else 0.5)); lh = int(lg.height * lw / lg.width)
    lg = lg.resize((lw, lh), Image.LANCZOS)
    im.alpha_composite(lg, (int(W / 2 - lw / 2), int(H * 0.30)))
    tracked(d, (W / 2, H * 0.50), "ZION FREQUENCY", F("cormorant", s * 0.07, 400), CREME, 0.28)
    tracked(d, (W / 2, H * 0.50 + s * 0.085), exp_title, F("aventa", s * 0.028, 400), DOUR, 0.42)
    fi = F("cormorant-italic", s * (0.040 if not vertical else 0.042), 400)
    # quebra de linha do slogan
    words, lines, cur = SLOGAN.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fi) > W * 0.78 and cur:
            lines.append(cur); cur = w
        else:
            cur = t
    lines.append(cur)
    for i, ln in enumerate(lines):
        d.text((W / 2, H * 0.50 + s * 0.20 + i * s * 0.055), ln, font=fi, fill=CREME, anchor="mm")
    tracked(d, (W / 2, H * 0.88), TAG.upper(), F("aventa", s * 0.017, 400), DOUR, 0.35)
    return im

def cover(still_path, out, exp_title, size=(2160, 2700)):
    W, H = size
    st = Image.open(still_path).convert("RGB")
    # recorte 4:5 centrado no terço central
    sw, sh = st.size
    cw = int(sh * W / H); x0 = int(sw * 0.5 - cw / 2)
    st = st.crop((max(x0, 0), 0, max(x0, 0) + cw, sh)).resize((W, H), Image.LANCZOS)
    st = st.convert("RGBA"); st.alpha_composite(title_layer(W, H, exp_title))
    d = ImageDraw.Draw(st)
    tracked(d, (W / 2, H * 0.95), "SESSÃO IMERSIVA · 30 MIN", F("aventa", W * 0.016, 400), CREME, 0.35)
    lg = Image.open(LOGO).convert("RGBA"); lw = int(W * 0.26); lg = lg.resize((lw, int(lg.height * lw / lg.width)), Image.LANCZOS)
    st.alpha_composite(lg, (int(W / 2 - lw / 2), int(H * 0.05)))
    st.convert("RGB").save(out, quality=93)

def thumbnail(still_path, out, exp_title, size=(1280, 720)):
    W, H = size
    st = Image.open(still_path).convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")
    st.alpha_composite(title_layer(W, H, exp_title))
    st.convert("RGB").save(out, quality=92)

def overlay_video(src, out, exp_title, W, H, dur, vertical=False, audio=None, a_ss=0.0, title_t=(0.8, 5.0), end_len=5.0, crf=18, extra_in=None):
    """Aplica título (fade in/out) e cartão final (slogan + logo) sobre `src`. Sem texto no meio do vídeo."""
    import tempfile
    tmp = tempfile.mkdtemp(prefix='zfs_ov_')
    tl, el = os.path.join(tmp, "_title.png"), os.path.join(tmp, "_end.png")
    title_layer(W, H, exp_title, vertical).save(tl); end_layer(W, H, exp_title, vertical).save(el)
    t_in, t_out = title_t
    e_st = dur - end_len
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-loop", "1", "-t", f"{dur}", "-i", tl, "-loop", "1", "-t", f"{dur}", "-i", el]
    if audio:
        cmd += ["-ss", f"{a_ss}", "-t", f"{dur}", "-i", audio]
    fc = (f"[1:v]format=rgba,fade=t=in:st={t_in}:d=1.5:alpha=1,fade=t=out:st={t_out}:d=1.5:alpha=1[ti];"
          f"[2:v]format=rgba,fade=t=in:st={e_st}:d=1.5:alpha=1[en];"
          f"[0:v]scale={W}:{H}:flags=lanczos,format=yuv420p[b];[b][ti]overlay=0:0:format=auto[b2];[b2][en]overlay=0:0:format=auto,format=yuv420p[v]")
    cmd += ["-filter_complex", fc, "-map", "[v]"]
    if audio:
        cmd += ["-map", "3:a", "-af", f"afade=t=in:st=0:d=1.5,afade=t=out:st={dur - 3}:d=3", "-c:a", "aac", "-b:a", "192k"]
    cmd += ["-t", f"{dur}", "-c:v", "libx264", "-preset", "medium", "-crf", str(crf), "-r", "30", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    import shutil; shutil.rmtree(tmp, ignore_errors=True)
