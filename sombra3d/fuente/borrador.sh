#!/bin/bash
# borrador.sh: todas las tomas en chico, 1 de cada 3 cuadros
cd ~/s/src; mkdir -p ~/s/bor; cat /tmp/ids | tr ' ' '\n' | xargs -P4 -I{} sh -c "../v/bin/python tomas.py {} /root/s/bor/{} --res 270,480,4 --rapido --cada 3 2>&1 | grep -E 'Error|line' >> /root/s/bor/log.txt"; echo FIN >> ~/s/bor/log.txt
