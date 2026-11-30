#!/bin/bash
# Renderiza os 9 arquivos finais (3 roteiros x 3 formatos). Uso: bash render_all.sh
cd "$(dirname "$0")"
printf "V1 V\nV2 V\nV3 V\nV1 F\nV2 F\nV3 F\nV1 H\nV2 H\nV3 H\n" | xargs -P3 -L1 sh -c 'python3 -I build.py render $0 $1 > /tmp/claude-0/work/r_$0_$1.log 2>&1'
echo done > /tmp/claude-0/work/render_all.done
