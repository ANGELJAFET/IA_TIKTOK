#!/bin/bash
cd ~/s/src; for x in "H4 .25" "D5 .25" "E8 .38" "J7 .85" "G2 .75"; do set -- $x; nice -n 5 ../v/bin/python tomas.py $1 /root/s/fin/$1 --res 1080,1920,24 --en $2 2>&1 | grep CUADRO >> /root/s/fin/fotos.log; done
