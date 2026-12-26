#!/bin/bash
# local.sh tomas...: cuadros finales aquí mismo, 2 a la vez
cd ~/s/src; mkdir -p ~/s/cua; printf '%s\n' "$@" | xargs -P2 -I{} sh -c "../v/bin/python tomas.py {} /root/s/cua/{} --res 810,1440,8 2>&1 | grep -E 'CUADRO|Traceback|Error:' >> /root/s/cua/log.txt"; echo FIN >> ~/s/cua/log.txt
