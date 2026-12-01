import sys, time, importlib, numpy as np
sys.path.insert(0, '.')
from PIL import Image
from visual_engine import Camera
mod = importlib.import_module(sys.argv[1]); out = sys.argv[2]; kind = sys.argv[3]
W, H = (640, 360) if kind == "persp" else (512, 512)
D = 1800
tiles = []
for u in [float(x) for x in sys.argv[4:]]:
    cam = Camera(kind, W, H, hfov=100)
    t0 = time.time(); img = mod.render_frame(cam, u * D, D)
    tiles.append(img); print(sys.argv[1], u, "%.1fs" % (time.time() - t0), "mean %.3f" % (img.mean() / 255), flush=True)
n = len(tiles); cols = 2 if kind == "persp" else 3
rows = (n + cols - 1) // cols
sheet = np.zeros((rows * H, cols * W, 3), np.uint8)
for i, im in enumerate(tiles):
    sheet[(i // cols) * H:(i // cols + 1) * H, (i % cols) * W:(i % cols + 1) * W] = im
Image.fromarray(sheet).save(out, quality=88)
