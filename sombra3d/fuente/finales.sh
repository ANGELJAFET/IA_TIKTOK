#!/bin/bash
# finales.sh spp pruebas...: imágenes finales 1080x1920, en fila
N=$1; shift; for q in "$@"; do ../v/bin/python prueba.py $q /root/s/fin/$q.png 1080 1920 $N 2>&1 | grep -E 'LISTO|line|Error:' | sed "s/^/$q /"; done
