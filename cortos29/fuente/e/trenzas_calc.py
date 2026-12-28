"""trenzas_calc.py A01: calcula las correcciones fijas de brazos y trenzas de esa toma (van en brazos.json y trenzas.json)"""
import sys; n=sys.argv[1]; sys.argv=['x']
from tomas_c import *
limpiar(); random.seed(1); an=REG[n](DU[n]); d=calcula_brazos(an.crudo,DU[n],an.GN); print('BRAZ',json.dumps({n:d}),flush=True); BRAZ[n]=d
an.T_.calcula(); print('TREN',json.dumps({n:an.T_.of}),flush=True)
