#!/bin/bash
cd ~/s/src; for x in "E10 .9" "G8 .8"; do set -- $x; nice -n 5 ../v/bin/python tomas.py $1 /root/s/fin/$1 --res 1080,1920,24 --en $2 2>&1 | grep CUADRO >> /root/s/fin/fotos.log; done
