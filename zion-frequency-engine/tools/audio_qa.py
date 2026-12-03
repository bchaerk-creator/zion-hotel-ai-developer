"""QA da biblioteca de trilhas: duração, loudness integrado (EBU R128), pico, degrau máx. de volume e prévias de 60 s (MP3). Gera docs/QA_TRILHAS.md."""
import os, re, sys, subprocess, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(HERE, '..', 'audio', 'trilhas'); P = os.path.join(HERE, '..', 'audio', 'previas'); os.makedirs(P, exist_ok=True)
rows = []
for f in sorted(os.listdir(T)):
    if not f.endswith('.wav'): continue
    p = os.path.join(T, f); r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?\d+\.\d+) LUFS', r)[-1]); LRA = float(re.findall(r'LRA:\s+(\d+\.\d+) LU', r)[-1]); pk = float(re.findall(r'Peak:\s+(-?\d+\.\d+) dBFS', r)[-1])
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '8000', '-f', 'f32le', '-'], capture_output=True).stdout; x = np.frombuffer(raw, np.float32); n = len(x) // 8000
    db = 20 * np.log10(np.sqrt((x[:n * 8000].reshape(n, 8000) ** 2).mean(1)) + 1e-9); step = np.abs(np.diff(db))[40:n - 70].max() if n > 130 else 0
    prev = os.path.join(P, f.replace('.wav', '_previa60s.mp3')); mid = max(0, dur / 2 - 30)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(mid), '-t', '60', '-i', p, '-af', 'afade=t=in:d=2,afade=t=out:st=57:d=3', '-c:a', 'libmp3lame', '-b:a', '128k', prev], check=True)
    rows.append((f, dur, I, LRA, pk, step))
L = ['# QA das trilhas originais (biblioteca de 12 universos)', '', 'Medições objetivas (não substituem a escuta humana). Alvo: −23 LUFS integrado, pico ≤ −3 dBFS, sem mudanças bruscas de volume.', '', '| Arquivo | Duração | LUFS | LRA | Pico dBFS | Degrau máx. 1 s (dB, sem fades) |', '|---|---|---|---|---|---|']
for f, d, I, LRA, pk, s in rows: L.append(f'| `{f}` | {int(d // 60)}:{int(d % 60):02d} | {I:.1f} | {LRA:.1f} | {pk:.1f} | {s:.1f} |')
open(os.path.join(HERE, '..', 'docs', 'QA_TRILHAS.md'), 'w').write('\n'.join(L) + '\n'); print(len(rows), 'trilhas')
