"""Verificação automática dos arquivos renderizados -> imprime tabela (usada no RELATORIO_QA.md)."""
import json, os, subprocess, sys, re, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build
info = json.load(open('spans.json'))
OUT = build.OUT
FM = {'V': ('01_VERTICAIS', '1080x1920'), 'F': ('02_FEED', '1080x1350'), 'H': ('03_HORIZONTAL', '1920x1080')}
rows = []
for k, sc in build.SCRIPTS.items():
    for fk, (folder, res) in FM.items():
        p = f'{OUT}/{folder}/{sc["name"]}_{res}.mp4'
        if not os.path.exists(p):
            rows.append((k, fk, 'AUSENTE', '', '', '', '')); continue
        j = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size:stream=codec_name,width,height,r_frame_rate', '-of', 'json', p], capture_output=True, text=True).stdout)
        dur = float(j['format']['duration']); size = int(j['format']['size']) / 1e6
        st = {s['codec_name']: s for s in j['streams']}
        l = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-vf', 'blackdetect=d=0.5:pic_th=0.98', '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
        lufs = re.findall(r'I:\s+(-?\d+\.\d) LUFS', l)[-1]
        black = len(re.findall(r'black_start', l))
        rows.append((k, fk, f'{dur:.2f}s', f'{st["h264"]["width"]}x{st["h264"]["height"]}', f'{size:.1f} MB', f'{lufs} LUFS', f'{black}'))
print('| Roteiro | Formato | Duração | Resolução | Tamanho | Loudness | Trechos pretos >0,5 s |')
print('|---|---|---|---|---|---|---|')
for r in rows:
    print('| ' + ' | '.join(r) + ' |')
# sincronização: legendas x energia da voz
print('\nSincronização legenda × voz (meio de cada legenda cai em trecho com voz):')
for k, sc in build.SCRIPTS.items():
    w = wave.open(f'audio/{sc["name"]}_voz.wav'); n = w.getnframes(); x = np.frombuffer(w.readframes(n), np.int16).astype(np.float32) / 32768
    sr = w.getframerate(); win = int(0.12 * sr)
    cues = build.cues_for(sc, info[k]['spans'])
    ok = 0
    for a, b, c in cues:
        m = int(((a + b) / 2) * sr); seg = x[max(m - win, 0):m + win]
        ok += float(np.sqrt((seg ** 2).mean())) > 0.01
    pauses = [round(info[k]['spans'][i + 1][0] - info[k]['spans'][i][1], 1) for i in range(len(info[k]['spans']) - 1)]
    print(f'- {k}: {ok}/{len(cues)} legendas com voz no ponto médio · pausas entre frases (s): {pauses}')
