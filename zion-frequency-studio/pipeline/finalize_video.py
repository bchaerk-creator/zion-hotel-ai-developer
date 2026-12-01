"""Concatena segmentos, reescala, interpola para 30 fps, aplica dither fino e (opcional) mux de áudio."""
import sys, os, argparse, subprocess
ap = argparse.ArgumentParser()
ap.add_argument("segdir"); ap.add_argument("out"); ap.add_argument("--size", default="1920x1080")
ap.add_argument("--src_fps", type=float, default=15); ap.add_argument("--fps", type=float, default=30)
ap.add_argument("--audio", default=None); ap.add_argument("--crf", type=int, default=18); ap.add_argument("--preset", default="medium")
ap.add_argument("--codec", default="libx264"); ap.add_argument("--noise", type=int, default=1)
ap.add_argument("--extra_vf", default=""); ap.add_argument("--level", default=None)
ap.add_argument("--aq", default="aq-mode=3:aq-strength=1.1"); ap.add_argument("--t", type=float, default=None)
a = ap.parse_args()
vf = [f"scale={a.size.replace('x', ':')}:flags=lanczos"]
if a.src_fps != a.fps:
    vf.append(f"framerate=fps={a.fps:g}:interp_start=0:interp_end=255:scene=100")
if a.noise:
    vf.append(f"noise=alls={a.noise}:allf=t")
if a.extra_vf:
    vf.append(a.extra_vf)
vf.append("format=yuv420p")
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(a.segdir, "concat.txt")]
if a.audio:
    cmd += ["-i", a.audio]
cmd += ["-vf", ",".join(vf), "-c:v", a.codec, "-preset", a.preset, "-crf", str(a.crf), "-r", f"{a.fps:g}"]
if a.codec == "libx264":
    cmd += ["-x264-params", a.aq]
if a.level:
    cmd += ["-level", a.level]
if a.codec == "libx265":
    cmd += ["-tag:v", "hvc1"]
cmd += ["-movflags", "+faststart"]
if a.audio:
    cmd += ["-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-shortest"]
if a.t: cmd += ["-t", f"{a.t:g}"]
cmd += [a.out]
subprocess.run(cmd, check=True)
