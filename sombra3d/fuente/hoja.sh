#!/bin/bash
# hoja.sh salida.jpg momentos T1 T2 ...: borradores en paralelo
S=$1; M=$2; shift 2; cd ~/s/src; rm -rf /tmp/h; mkdir /tmp/h
printf '%s\n' "$@" | xargs -P4 -I{} sh -c "timeout 200 ../v/bin/python tomas.py {} /tmp/h/{} --res ${RES:-252,448,5} --rapido --en $M 2>&1 | grep -E 'line|Error:|Error ' | grep -v CUEW | sed 's/^/{} /'"
../v/bin/python - "$S" "$@" <<'P'
import sys,glob
from PIL import Image,ImageDraw
F=[]
for t in sys.argv[2:]: F+=[(t,f) for f in sorted(glob.glob(f'/tmp/h/{t}/[0-9]*.png'))]
w,h=Image.open(F[0][1]).size; c=min(len(F),8 if w<300 else 5); r=-(-len(F)//c); o=Image.new('RGB',(c*w,r*h))
for i,(t,f) in enumerate(F): m=Image.open(f).convert('RGB'); ImageDraw.Draw(m).text((6,6),t+' '+f[-8:-4],fill=(255,255,0)); o.paste(m,((i%c)*w,(i//c)*h))
o.save(sys.argv[1],quality=88)
P
