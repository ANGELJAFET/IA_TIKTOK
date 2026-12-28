#!/bin/bash
# borrador completo: video.sh carpeta ancho alto muestras paso  (4 procesos)
cd ~/q; O=$1; mkdir -p $O; N=$(v/bin/python -c "import sys;sys.path.insert(0,'o');from tiempos_p import NF;print(NF)")
for k in 0 1 2 3; do L=$(seq -s, $((k*$5)) $(($5*4)) $((N-1))); OMP_NUM_THREADS=1 v/bin/python o/tomas_o.py $O $2 $3 $4 $L,99999 2>&1 | grep -E "Error|line |CUADROS" & done; wait
