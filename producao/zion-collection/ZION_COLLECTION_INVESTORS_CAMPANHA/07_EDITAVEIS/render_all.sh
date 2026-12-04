#!/bin/bash
# Renderiza os 12 arquivos finais (4 roteiros x 3 formatos). Uso: bash render_all.sh
# Horizontais com 2 processos por vez (decodificação de 1920 px consome mais memória).
cd "$(dirname "$0")"
run() { python3 -I build.py render "$1" "$2" > /tmp/claude-0/work/r_$1_$2.log 2>&1; }
export -f run
printf "V1 V\nV2 V\nV3 V\nV4 V\nV1 F\nV2 F\nV3 F\nV4 F\n" | xargs -P3 -L1 bash -c 'run $0 $1'
printf "V1 H\nV2 H\nV3 H\nV4 H\n" | xargs -P2 -L1 bash -c 'run $0 $1'
echo done > /tmp/claude-0/work/render_all.done
