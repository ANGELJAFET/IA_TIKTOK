#!/bin/bash
cd ~/s/src; rm -f /tmp/ch/*; N=8 ./choca.sh $(python3 -c "import json;print(*[i for i,a,b in json.load(open('tiempos.json'))['tomas']])"); echo FIN > /tmp/chfin
