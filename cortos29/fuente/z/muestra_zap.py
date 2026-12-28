import sys; sal=sys.argv[1]
from zapatos import *
limpiar(); mundo('#cfe0ea',.8); malla('Piso',[(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)],pinta('Pis','#e8d2a4',.9),None,None,False); sol((-.5,.6,-1),3.4,'#fff0d8',4)
L=TIPOS+[ROJO]
for k,q in enumerate(L): c,r=k%5,k//5; [zap(q,s,((c-2)*1.15+s*.24,2.2-r*1.35+(.0),0),0,1.0*.72) for s in(-1,1)]
K=cam((0,-4.6,6.4),(0,-.15,.1),50); listo(sal,1000,900,16,.0,'AgX - Punchy')
