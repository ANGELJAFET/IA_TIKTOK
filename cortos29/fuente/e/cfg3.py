import json,os
TI=json.load(open(os.path.expanduser('~/q/e/tiempos.json')))
PRE='eco_'; CIERRE_T=next(a for i,a,b in TI['tomas'] if i=='E32')/24+.25
COLOR='eq=contrast=1.07:saturation=1.18:gamma=1.08'
