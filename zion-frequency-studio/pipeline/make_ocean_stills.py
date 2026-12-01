import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from visual_engine import Camera
import scene_ocean as S
out = sys.argv[1]; W, H = int(sys.argv[2]), int(sys.argv[3])
D = 1800
shots = [("still_01_amanhecer", 0.055 * D), ("still_02_raios_na_agua", 0.255 * D), ("still_03_recife_e_cardume", 0.47 * D),
         ("still_04_tartaruga", float(sys.argv[4]) if len(sys.argv) > 4 else 0.48 * D), ("still_05_por_do_sol", 0.955 * D)]
os.makedirs(out, exist_ok=True)
for name, t in shots:
    cam = Camera("persp", W, H, hfov=95)
    img = S.render_frame(cam, t, D)
    Image.fromarray(img).save(os.path.join(out, name + ".jpg"), quality=93)
    print(name, round(t), flush=True)
