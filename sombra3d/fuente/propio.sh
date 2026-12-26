#!/bin/bash
mkdir -p /tmp/pr; cd ~/s/src; rm -f /tmp/prfin; L="$@"; [ -z "$L" ] && L=$(python3 -c "import json;print(*[i for i,a,b in json.load(open('tiempos.json'))['tomas']])")
printf '%s\n' $L | xargs -P4 -I{} sh -c "timeout 280 ../v/bin/python tomas.py {} /tmp/chx/{} --choques --propio --muestra ${N:-3} --rapido > /tmp/pr/{}.txt 2>&1"; echo > /tmp/prfin
