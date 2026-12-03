#!/bin/bash
# Render dos 4 vídeos de demonstração (modo STANDARD 16:9 e FULLDOME). Música: demos de 60 s do ZION FREQUENCY STUDIO (síntese própria).
cd "$(dirname "$0")/.."; W=${1:?workdir}; S=${2:?studio experiences}; export NODE_PATH=$(npm root -g)
declare -A AUD=( [ocean_particles]=$S/ocean_frequency/demo_60s/music_master.wav [infinite_universe]=$S/universe_frequency/demo_60s/music_master.wav [golden_frequency]=$S/deep_relax/demo_60s/music_master.wav [aurora]=$S/aurora_frequency/demo_60s/music_master.wav )
for u in ocean_particles infinite_universe golden_frequency aurora; do
  node tools/analyze_wav.js ${AUD[$u]} $W/f_$u.json 24 > /dev/null
  for m in dome standard; do
    sz=720; [ $m = standard ] && sz=540; name=fulldome; [ $m = standard ] && name=standard
    node tools/render_demo.js --u $u --features $W/f_$u.json --audio ${AUD[$u]} --t0 10 --dur 40 --mode $m --size $sz --fps 20 --count 150000 --workers 2 --out demos/demo_${u}_${name}.mp4 > $W/demo_${u}_$m.log 2>&1 && echo "ok $u $m $(date +%H:%M)" >> $W/demos.status || echo "FALHA $u $m" >> $W/demos.status
  done
done; echo FIM >> $W/demos.status
