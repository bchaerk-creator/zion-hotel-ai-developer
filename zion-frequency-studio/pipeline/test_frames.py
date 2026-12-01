import sys, time, numpy as np
from PIL import Image
sys.path.insert(0, '.')
from visual_engine import Camera
import scene_ocean as S
D = 1800
W, H = 960, 540
cam = Camera("persp", W, H, hfov=100)
out = sys.argv[1]
ts = [float(x) for x in sys.argv[2:]]
for t in ts:
    t0 = time.time()
    img = S.render_frame(cam, t, D)
    Image.fromarray(img).save(f"{out}/f_{int(t):05d}.jpg", quality=90)
    print(t, "%.2fs" % (time.time() - t0), S.cam_pose(t, D)[0].round(1), flush=True)
