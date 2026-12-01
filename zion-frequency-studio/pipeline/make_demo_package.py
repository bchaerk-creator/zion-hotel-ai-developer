"""Pacote completo de uma experiência a partir do demo de 60 s (protótipo procedural).
Uso: python3 make_demo_package.py SLUG --work DIR [--procs 4] [--rsize 960x540] [--fps 12] [--steps audio,timeline,video,fhd,stills,mk,reels,docs]"""
import sys, os, argparse, subprocess, json, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import registry, marketing as M
from zfs_common import EXP
ap = argparse.ArgumentParser()
ap.add_argument("slug"); ap.add_argument("--work", required=True); ap.add_argument("--procs", type=int, default=4)
ap.add_argument("--rsize", default="960x540"); ap.add_argument("--fps", type=float, default=12)
ap.add_argument("--steps", default="audio,timeline,video,fhd,stills,mk,reels,docs"); ap.add_argument("--reel_size", default="540x960")
a = ap.parse_args()
R = registry.get(a.slug); D = 60.0
TOP = os.path.join(EXP, a.slug); OD = os.path.join(TOP, "demo_60s"); os.makedirs(OD, exist_ok=True)
tag = a.slug; py = sys.executable
SEG = os.path.join(a.work, f"seg_{tag}_demo"); SEGV = os.path.join(a.work, f"seg_{tag}_vert")
title = a.slug.replace("_", " ").upper()
def run(*c):
    print("$", " ".join(str(x) for x in c)[:170], flush=True); subprocess.run([str(x) for x in c], check=True)
steps = a.steps.split(",")
if "audio" in steps and not os.path.exists(os.path.join(OD, "music_master.wav")):
    run(py, f"{HERE}/render_audio.py", R["audio"], D, OD, "--work", os.path.join(a.work, f"audio_{tag}"), "--procs", a.procs)
if "timeline" in steps:
    run(py, f"{HERE}/make_timeline.py", a.slug, 60, os.path.join(OD, "sensory_timeline.json"))
    run(py, f"{HERE}/make_timeline.py", a.slug, 1800, os.path.join(TOP, "sensory_timeline.json"))
if "video" in steps:
    run(py, f"{HERE}/render_video.py", R["scene"], D, SEG, "--size", a.rsize, "--fps", a.fps, "--hfov", R["hfov"], "--procs", a.procs, "--seg", 10)
if "fhd" in steps:
    run(py, f"{HERE}/finalize_video.py", SEG, os.path.join(OD, "master_fullhd.mp4"), "--size", "1920x1080", "--src_fps", a.fps, "--audio", os.path.join(OD, "music_master.wav"), "--t", D, "--crf", 22)
if "stills" in steps:
    run(py, f"{HERE}/make_stills.py", a.slug, os.path.join(TOP, "stills"), 1920, 1080)
if "mk" in steps:
    st = sorted(os.listdir(os.path.join(TOP, "stills")))
    M.cover(os.path.join(TOP, "stills", st[1]), os.path.join(TOP, "cover.jpg"), title)
    M.thumbnail(os.path.join(TOP, "stills", st[2]), os.path.join(TOP, "thumbnail.jpg"), title)
    M.overlay_video(os.path.join(OD, "master_fullhd.mp4"), os.path.join(TOP, "teaser_60s.mp4"), title, 1280, 720, 60.0, False, os.path.join(OD, "music_master.wav"), 0.0, (0.8, 5.0), 5.0, 27)
if "reels" in steps:
    t0, t1 = R["reel_range"]; vw, vh = [int(v) for v in a.reel_size.split("x")]
    run(py, f"{HERE}/render_video.py", R["scene"], D, SEGV, "--size", a.reel_size, "--fps", a.fps, "--hfov", 72, "--t0", t0, "--t1", t1, "--procs", a.procs, "--seg", 10)
    raw = os.path.join(a.work, f"{tag}_vertical_raw.mp4")
    run(py, f"{HERE}/finalize_video.py", SEGV, raw, "--size", "1080x1920", "--src_fps", a.fps, "--crf", 20, "--t", t1 - t0)
    M.overlay_video(raw, os.path.join(TOP, "reel_30s.mp4"), title, 1080, 1920, float(t1 - t0), True, os.path.join(OD, "music_master.wav"), float(t0), (0.8, 5.0), 5.0, 25)
    sub = os.path.join(a.work, f"{tag}_vert15.mp4")
    run("ffmpeg", "-y", "-loglevel", "error", "-ss", 8, "-t", 15, "-i", raw, "-c:v", "libx264", "-crf", 20, "-an", sub)
    M.overlay_video(sub, os.path.join(TOP, "reel_15s.mp4"), title, 1080, 1920, 15.0, True, os.path.join(OD, "music_master.wav"), float(t0 + 8), (0.5, 3.5), 4.0, 25)
if "docs" in steps:
    run(py, f"{HERE}/docs_gen.py", a.slug, 1800, TOP, "demo de 60 s e arquivos de marketing PRODUZIDOS (protótipos procedurais). Sessão completa de 30 min: sensory_timeline pronta; mídia de 30 min PENDENTE para esta experiência.")
print("[pacote] ok", a.slug, flush=True)
