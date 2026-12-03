#!/bin/bash
# Gera as 12 trilhas (20 e 30 min) com o motor procedural do ZION FREQUENCY STUDIO. Uso: make_library.sh WORKDIR
W=${1:?workdir}; HERE=$(cd "$(dirname "$0")" && pwd); P=$HERE/../../zion-frequency-studio/pipeline; OUT=$HERE/trilhas
declare -A MOD=( [01_ocean_particles]=audio_ocean [02_infinite_universe]=audio_universe_frequency [03_aurora]=audio_aurora_frequency [04_golden_frequency]=audio_golden_frequency
 [05_forest_energy]=audio_forest_frequency [06_cosmic_breath]=audio_cosmic_breath [07_water_flow]=audio_water_flow [08_sacred_geometry]=audio_sacred_geometry
 [09_nebula]=audio_nebula [10_zen]=audio_zen_frequency [11_deep_relax]=audio_deep_relax [12_zion_signature]=audio_zion_signature )
cd $P
for k in $(echo "${!MOD[@]}" | tr ' ' '\n' | sort); do for M in 20 30; do
  f=$OUT/trilha_${k}_${M}min
  [ -f $f.wav ] && continue
  python3 render_audio.py ${MOD[$k]} $((M*60)) $W/lib_$k --work $W/libw --procs 3 > $W/lib_$k.log 2>&1 || { echo "FALHA $k $M" >> $OUT/_status.txt; continue; }
  mv $W/lib_$k/music_master.wav $f.wav; mv $W/lib_$k/music_master.mp3 $f.mp3; cp $W/lib_$k/stems_levels.json $f.levels.json
  rm -rf $W/lib_$k $W/libw; echo "ok $k $M $(date +%H:%M)" >> $OUT/_status.txt
done; done; echo FIM >> $OUT/_status.txt
