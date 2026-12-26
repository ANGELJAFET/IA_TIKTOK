#!/bin/bash
# choca.sh tomas... : revisa cruces, de 4 en 4
mkdir -p /tmp/ch; printf '%s\n' "$@" | xargs -P4 -I{} sh -c "timeout 280 ../v/bin/python tomas.py {} /tmp/chx/{} --choques --muestra ${N:-5} --rapido > /tmp/ch/{}.txt 2>&1"
