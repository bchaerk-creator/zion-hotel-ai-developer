"""Orquestrador. Uso: python3 build.py SLUG ETAPA [--D 60|1800] [--work DIR] [--procs 4]
Etapas: audio | timeline | video | fhd | uhd | dome | domefin | stills | marketing | docs | validate"""
import sys, os, argparse, subprocess, json, glob, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import registry
from zfs_common import EXP

ap = argparse.ArgumentParser()
ap.add_argument("slug"); ap.add_argument("step")
ap.add_argument("--D", type=float, default=60); ap.add_argument("--work", required=True)
ap.add_argument("--procs", type=int, default=4); ap.add_argument("--fps", type=float, default=15)
ap.add_argument("--rsize", default="1280x720"); ap.add_argument("--dsize", type=int, default=1024)
ap.add_argument("--out", default=None)
a = ap.parse_args()
R = registry.get(a.slug)
D = a.D
OD = a.out or os.path.join(EXP, a.slug, "demo_60s" if D <= 120 else "")
os.makedirs(OD, exist_ok=True)
tag = f"{a.slug}_{int(D)}"
SEG_FLAT = os.path.join(a.work, f"seg_{tag}_flat")
SEG_DOME = os.path.join(a.work, f"seg_{tag}_dome")
py = sys.executable
def run(*cmd):
    print("$", " ".join(str(c) for c in cmd)[:200], flush=True)
    subprocess.run([str(c) for c in cmd], check=True)

s = a.step
if s == "audio":
    run(py, f"{HERE}/render_audio.py", R["audio"], D, OD, "--work", os.path.join(a.work, f"audio_{tag}"), "--procs", a.procs)
elif s == "timeline":
    run(py, f"{HERE}/make_timeline.py", a.slug, D, os.path.join(OD, "sensory_timeline.json"))
elif s == "video":
    run(py, f"{HERE}/render_video.py", R["scene"], D, SEG_FLAT, "--size", a.rsize, "--fps", a.fps, "--hfov", R["hfov"], "--procs", a.procs, "--seg", 10 if D <= 120 else 60)
elif s == "fhd":
    run(py, f"{HERE}/finalize_video.py", SEG_FLAT, os.path.join(OD, "master_fullhd.mp4"), "--size", "1920x1080", "--src_fps", a.fps,
        "--audio", os.path.join(OD, "music_master.wav"), "--t", D, "--crf", 19 if D <= 120 else 25, "--preset", "medium" if D <= 120 else "veryfast", "--noise", 1)
elif s == "uhd":
    run(py, f"{HERE}/finalize_video.py", SEG_FLAT, os.path.join(OD, "master_4k.mp4"), "--size", "3840x2160", "--src_fps", a.fps,
        "--audio", os.path.join(OD, "music_master.wav"), "--t", D, "--crf", 23, "--preset", "medium", "--level", "5.2")
elif s == "dome":
    run(py, f"{HERE}/render_video.py", R["scene"], D, SEG_DOME, "--kind", "fisheye", "--size", f"{a.dsize}x{a.dsize}", "--fps", a.fps, "--procs", a.procs, "--seg", 10 if D <= 120 else 60)
elif s == "domefin":
    run(py, f"{HERE}/finalize_video.py", SEG_DOME, os.path.join(OD, "fulldome_experimental.mp4"), "--size", "4096x4096", "--src_fps", a.fps,
        "--audio", os.path.join(OD, "music_master.wav"), "--t", D, "--crf", 24, "--preset", "veryfast", "--level", "6.0", "--noise", 1)
elif s == "stills":
    run(py, f"{HERE}/make_stills.py", a.slug, os.path.join(OD, "stills"), 3840, 2160)
else:
    raise SystemExit("etapa desconhecida")
