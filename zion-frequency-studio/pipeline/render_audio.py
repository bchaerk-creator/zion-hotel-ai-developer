import sys, os, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio_engine as AE
ap = argparse.ArgumentParser()
ap.add_argument("module"); ap.add_argument("duration", type=float); ap.add_argument("outdir"); ap.add_argument("--work", required=True)
ap.add_argument("--procs", type=int, default=4)
a = ap.parse_args()
m = __import__(a.module)
AE.run(a.module, a.duration, a.outdir, a.work, m.FILES, a.procs)
