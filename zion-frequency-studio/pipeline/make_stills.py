import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from visual_engine import Camera
import registry
slug, out, W, H = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
R = registry.get(slug); S = importlib.import_module(R["scene"])
D = R["still_D"]; names = R.get("still_names", ["01", "02", "03", "04", "05"])
os.makedirs(out, exist_ok=True)
for i, u in enumerate(R["still_times_u"]):
    cam = Camera("persp", W, H, hfov=R["hfov"] - 5)
    img = S.render_frame(cam, u * D, D)
    p = os.path.join(out, f"still_{i + 1:02d}_{names[i] if i < len(names) else i}.jpg")
    Image.fromarray(img).save(p, quality=93); print(p, flush=True)
