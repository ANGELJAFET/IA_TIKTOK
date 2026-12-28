#!/bin/bash
# muestra.sh carpeta ancho alto muestras "tomas o nada" : dos cuadros por toma, en 4 partes
cd ~/q; O=$1; mkdir -p $O; L=$(v/bin/python - "$5" <<'P'
import sys; sys.path.insert(0,'t'); from tiempos_p import *
S=sys.argv[1].split() if len(sys.argv)>1 and sys.argv[1] else NOM; F=[]
for i,n in enumerate(NOM):
    if n in S:
        a,b=CORTES[i],CORTES[i+1]; F+=[int((a+(b-a)*k)*24+.01) for k in((.12,.5,.88) if len(S)<8 else (.22,.78))]
F=sorted(set(F)); print(' '.join(','.join(map(str,F[k::4]+[99999])) for k in range(4)))
P
)
for p in $L; do OMP_NUM_THREADS=1 v/bin/python t/tomas_t.py $O $2 $3 $4 $p 2>&1 | grep -E "Error|error|File|CUADROS" & done; wait
