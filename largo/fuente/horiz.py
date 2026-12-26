"""Video largo horizontal: todas las tomas + ajuste de cámara por toma.
AJ[id]=dict(z=zoom, x=corrimiento horizontal del cuadro, y=corrimiento vertical, m=(dx,dy,dz) mueve la cámara)
x,y en fracción del ancho del cuadro: x>0 deja el tema a la izquierda."""
import base3 as B
from base3 import *
import tomas_a, tomas_b, tomas_c
from tomas_c import *
try: from ajustes_h import AJ
except ImportError: AJ={}
_calle=tomas_c.calle
def calle_(*a,**k):
    if k.get('atras') is None: k['atras']=True
    return _calle(*a,**k)
tomas_c.calle=calle_
AHORA=[{}]
_pon=B.Cam.pon
def pon_(s,loc,al,lens,foco=None,ap=3.2,roll=0):
    a=AHORA[0]; m=V(a.get('m',(0,0,0))); al2=V(al)+V(a.get('a',(0,0,0)))
    _pon(s,V(loc)+m,al2,lens*a.get('z',1),V(al) if foco is None else foco,ap,roll); s.c.shift_x=a.get('x',0); s.c.shift_y=a.get('y',0)
B.Cam.pon=pon_
try: import tomas_n
except ImportError: pass
def _con(n,f):
    def g(d):
        AHORA[0]=AJ.get(n,{}); an=f(d); e=AJ.get(n,{}).get('ex')
        if e: an.ex=getattr(an,'ex',0)+e
        f_=AJ.get(n,{}).get('f')
        if f_:
            def bn(t): AHORA[0]={**AJ[n],**f_(t,d)}; an(t)
            bn.__dict__.update(an.__dict__); return bn
        return an
    return g
import tomas_c as TC, lib
def _j(n): return json.load(open(n)) if os.path.exists(n) else {}
BRAZ_T,TREN_T=_j('brazos_h.json'),_j('trenzas_h.json')
def envuelve_h(n,f):
    """tomas de la primera historia y las nuevas: codos y trenzas corregidos, igual que en la segunda"""
    def ff(d):
        lib.LIAS.clear(); lib.GENTE.clear(); lib.FALDA=True
        try: an=f(d)
        finally: lib.FALDA=False
        GN=list(lib.GENTE)
        def cn(t):
            an(t)
            for q in GN: _brazos_h(q,BRAZ_T.get(n,{}))
        T_=TC.Trenzas(cn,d); T_.piso=False; T_.dos=False
        def bn(t):
            if T_.of is None: T_.of={k:tuple(v) for k,v in TREN_T.get(n,{}).items()}
            cn(t); T_.pon()
        bn.__dict__.update(getattr(an,'__dict__',{})); bn.T_=T_; bn.crudo=an; bn.GN=GN; return bn
    return ff
from tomas_c import _brazos as _brazos_h
for _n in list(REG):
    if _n[0] in 'TN': REG[_n]=envuelve_h(_n,REG[_n])
    REG[_n]=_con(_n,REG[_n])
if __name__=='__main__':
    B.main()
