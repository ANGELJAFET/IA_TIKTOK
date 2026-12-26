#!/bin/bash
# cerca.sh salida.jpg momentos tomas...: hoja grande para ver de cerca
O=$1; M=$2; shift 2; cd ~/s/src; for t in "$@"; do rm -rf /tmp/ce/$t; done
printf '%s\n' "$@" | xargs -P4 -I{} sh -c "timeout 110 ../v/bin/python tomas.py {} /tmp/ce/{} --res 432,768,3 --en $M >/dev/null 2>&1"
F=$(for t in "$@"; do ls /tmp/ce/$t/[0-9]*.png; done); set -- $F; I=""; for f in "$@"; do I="$I -i $f"; done
N=$#; ffmpeg -v error -y $I -filter_complex "$(for i in $(seq 0 $((N-1))); do printf "[$i]crop=432:648:0:70[c$i];"; done)$(for i in $(seq 0 $((N-1))); do printf "[c$i]"; done)concat=n=$N:v=1,tile=6x$(((N+5)/6))" -frames:v 1 $O
