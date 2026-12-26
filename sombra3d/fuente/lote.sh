#!/bin/bash
# lote.sh w h spp salida.jpg pruebas... : varias pruebas a la vez, hoja de contacto
W=$1; H=$2; N=$3; S=$4; shift 4
printf '%s\n' "$@" | xargs -P3 -I{} sh -c "timeout 280 ../v/bin/python prueba.py {} /root/s/out/{}.png $W $H $N 2>&1 | grep -E 'LISTO|line|Error:|Error ' | grep -v CUEW | sed 's/^/{} /'"
../v/bin/python - $S "$@" <<'P'
import sys,os
from PIL import Image
F=[Image.open(f'/root/s/out/{q}.png').convert('RGB') for q in sys.argv[2:] if os.path.exists(f'/root/s/out/{q}.png')]; c=min(4,len(F)); r=-(-len(F)//c); w=max(f.width for f in F); h=max(f.height for f in F); o=Image.new('RGB',(c*w,r*h)); [o.paste(f,((i%c)*w,(i//c)*h)) for i,f in enumerate(F)]; o.save(sys.argv[1],quality=90)
P
