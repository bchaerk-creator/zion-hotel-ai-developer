"""Monta a trilha de voz da sessão (480 s) a partir de um arquivo de áudio por bloco, posicionado no tempo do roteiro (adelay), e a mixa com a música
(com abaixamento automático da música quando a voz fala). Uso:
  python3 montar_locucao.py roteiro_blocos.json pasta_com_B1.mp3..B8.mp3 musica.wav saida_voz.wav saida_mix.mp4 [--music-only-wav saida_mix.wav]
Os blocos devem ser gerados (por TTS autorizado ou gravados pelo operador) com os nomes B1.mp3 … B8.mp3."""
import json, os, subprocess, sys
spec = json.load(open(sys.argv[1])); folder, music, out_voice, out_mix = sys.argv[2:6]; D = 480
ins, flt, labels = [], [], []
for i, b in enumerate(spec['blocos']):
    f = next((os.path.join(folder, b['id'] + e) for e in ('.mp3', '.wav', '.flac', '.m4a') if os.path.exists(os.path.join(folder, b['id'] + e))), None)
    if not f: sys.exit(f"falta o áudio do bloco {b['id']} em {folder}")
    ins += ['-i', f]; ms = int(b['t'] * 1000); flt.append(f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={ms}|{ms},apad=whole_dur={D}[v{i}]"); labels.append(f"[v{i}]")
n = len(labels); flt.append(''.join(labels) + f"amix=inputs={n}:normalize=0,atrim=0:{D},loudnorm=I=-20:TP=-3:LRA=7[voz]")
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *ins, '-filter_complex', ';'.join(flt), '-map', '[voz]', '-ar', '48000', '-c:a', 'pcm_s24le', out_voice], check=True)
# mix: música abaixa ~7 dB enquanto a voz fala (sidechain), voz levemente acima
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', music, '-i', out_voice, '-filter_complex',
                f"[0:a]atrim=0:{D},asetpts=PTS-STARTPTS[m];[1:a]asplit=2[vs][vk];[m][vk]sidechaincompress=threshold=0.02:ratio=4:attack=300:release=1500:makeup=1[md];[md][vs]amix=inputs=2:weights=1 1.1:normalize=0[a]",
                '-map', '[a]', '-t', str(D), '-ar', '48000', '-c:a', 'pcm_s24le', os.path.splitext(out_mix)[0] + '.wav'], check=True)
print('ok', out_voice, os.path.splitext(out_mix)[0] + '.wav')
