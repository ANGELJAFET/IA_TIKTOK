import json,os
TI=json.load(open(os.path.expanduser('~/q/z/tiempos.json')))
PRE='zap_'; CIERRE_T=next(a for i,a,b in TI['tomas'] if i=='Z27')/24+.25
COLOR='eq=contrast=1.05:saturation=1.14'
COLOR='eq=contrast=1.08:saturation=1.22:gamma=.97'
ALTO={'Z14':1590,'Z22':1630}
