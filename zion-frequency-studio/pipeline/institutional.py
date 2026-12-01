"""Vídeo institucional (≈45 s): stills com movimento lento + cartões de texto + trilha do demo. Sem locução (nenhuma ferramenta de voz autorizada)."""
import os, sys, subprocess
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import marketing as M

def bake(still, lines, out, W=2040, H=1148, small=None):
    im = Image.open(still).convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")
    im.alpha_composite(M.gradient_overlay(W, H, 0.15, 0.72))
    d = ImageDraw.Draw(im)
    y = H * 0.74
    for i, (txt, kind) in enumerate(lines):
        if kind == "h":
            M.tracked(d, (W / 2, y), txt, M.F("cormorant", M.fit_size(d, txt, "cormorant", 400, H * 0.075, 0.25, W * 0.8), 400), M.CREME, 0.25); y += H * 0.085
        elif kind == "s":
            M.tracked(d, (W / 2, y), txt, M.F("aventa", H * 0.026, 400), M.DOUR, 0.38); y += H * 0.06
        else:
            f = M.F("cormorant-italic", H * 0.04, 400)
            words, cur, ls = txt.split(), "", []
            for w in words:
                t = (cur + " " + w).strip()
                if d.textlength(t, font=f) > W * 0.72 and cur: ls.append(cur); cur = w
                else: cur = t
            ls.append(cur)
            for ln in ls: d.text((W / 2, y), ln, font=f, fill=M.CREME, anchor="mm"); y += H * 0.055
    im.convert("RGB").save(out, quality=94)

def build(slug_dir, exp_title, audio, out, work, scenes, end_note):
    os.makedirs(work, exist_ok=True)
    segs = []
    for i, (still, lines) in enumerate(scenes):
        p = os.path.join(work, f"inst_{i}.jpg"); bake(os.path.join(slug_dir, "stills", still), lines, p)
        s = os.path.join(work, f"inst_{i}.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-t", "9.5", "-i", p, "-vf",
                        "crop=1920:1080:x='(iw-1920)*t/9.5':y='(ih-1080)*(0.5+0.4*sin(t/3))',fps=30,format=yuv420p",
                        "-c:v", "libx264", "-crf", "20", "-preset", "medium", s], check=True)
        segs.append(s)
    end = os.path.join(work, "inst_end.png")
    im = M.end_layer(1920, 1080, exp_title).convert("RGBA")
    bg = Image.new("RGBA", (1920, 1080), (*M.MUSGO, 255)); bg.alpha_composite(im)
    d = ImageDraw.Draw(bg); d.text((960, 1030), end_note, font=M.F("aventa", 20, 400), fill=M.DOUR, anchor="mm"); bg.convert("RGB").save(end)
    se = os.path.join(work, "inst_end.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-t", "9.5", "-i", end, "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "20", se], check=True)
    segs.append(se)
    n = len(segs); xf = 1.5; cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for s in segs: cmd += ["-i", s]
    cmd += ["-i", audio]
    fc, prev, off = "", "[0:v]", 9.5 - xf
    for i in range(1, n):
        fc += f"{prev}[{i}:v]xfade=transition=fade:duration={xf}:offset={off:.2f}[v{i}];"; prev = f"[v{i}]"; off += 9.5 - xf
    total = 9.5 * n - xf * (n - 1)
    cmd += ["-filter_complex", fc.rstrip(";"), "-map", prev, "-map", f"{n}:a", "-af", f"afade=t=in:st=0:d=2,afade=t=out:st={total - 4:.1f}:d=4",
            "-t", f"{total:.2f}", "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True); print("institucional", total)

if __name__ == "__main__":
    import registry
    slug_dir, work = sys.argv[1], sys.argv[2]
    S = [("still_01_amanhecer.jpg", [("ZION FREQUENCY", "h"), ("IMMERSIVE SENSORY WELLNESS EXPERIENCE", "s")]),
         ("still_02_raios_na_agua.jpg", [("OCEAN FREQUENCY", "h"), ("Uma imersão sensorial para desacelerar corpo, mente e emoções.", "p")]),
         ("still_03_recife_e_cardume.jpg", [("SESSÃO DE 30 MINUTOS · CINCO ATOS", "s"), ("Acolhimento · Imersão · Contemplação · Reconexão · Retorno", "p")]),
         ("still_04_tartaruga.jpg", [("IMAGEM · SOM · LUZ · BRISA · VIBRAÇÃO", "s"), ("Sincronizados numa Bubble esférica fechada. Aroma e vibração são opcionais.", "p")]),
         ("still_05_por_do_sol.jpg", [("PARA ACOLHER, NÃO PARA ANUNCIAR", "s"), ("Sem publicidade, sem textos e sem flashes durante a sessão.", "p")])]
    build(slug_dir, "OCEAN FREQUENCY", os.path.join(slug_dir, "demo_60s", "music_master.wav"), os.path.join(slug_dir, "institutional.mp4"), work, S, "Protótipo procedural · imagens ilustrativas da experiência")
