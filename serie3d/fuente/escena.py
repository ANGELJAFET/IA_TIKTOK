"""Uso: escena.py TOMA salida/ [--lista f1,f2 | --parte k/n] [--res w h spp]"""
from lib import *; import lib,time
S=limpiar(); lib.S=S; import elenco,sets; elenco.S=sets.S=S
from elenco import *; from sets import *
FPS=24; TI=json.load(open('tiempos.json')); TOMA=sys.argv[1]; F0,F1=next((a,b) for i,a,b in TI['tomas'] if i==TOMA) if TOMA!='FOTO' else (0,1); FR=TI['frases']
def fr(tx): return next(f for f in FR if f[3].startswith(tx))
def bo(q,f,k=1,s=0,asim=0):
    a=TI['boca'][q]; o,r=a[min(f,len(a)-1)]; return (min(1,o*k),s,r,asim)
def parp(t,seed,cada=2.9):
    k=0
    for i in range(40):
        g=random.Random(seed*100+i); c=(i+g.random()*.7)*cada; k=max(k,1-abs(t-c)/.10) if abs(t-c)<.10 else k
    return min(1,k*1.4)
def vivo(t,s=0,a=1): return (a*.9*sn(t*1.1+s),a*.7*sn(t*.83+s*2),a*1.0*sn(t*.67+s*3))
def mas(a,b): return tuple(x+y for x,y in zip(a,b))
cam=D.cameras.new('Cam'); cam.sensor_fit='VERTICAL'; cam.sensor_height=36; CO=D.objects.new('Cam',cam); S.collection.objects.link(CO); S.camera=CO; cam.dof.use_dof=True
def camara(loc,al,lens,f=2.8,foco=None,t=0,mano=1,rol=0):
    l=V(loc)+V((.006*sn(t*.9),0,.005*sn(t*1.3+1)))*mano; a=V(al)+V((.005*sn(t*.7+2),0,.004*sn(t*1.05)))*mano; CO.location=l; CO.rotation_euler=((a-l).to_track_quat('-Z','Y')@Quaternion((0,0,1),R(rol))).to_euler(); cam.lens=lens; cam.dof.aperture_fstop=f; cam.dof.focus_distance=(V(foco or al)-l).length
def luz_int(puerta=False,k=1):
    mundo('#ffe9cf',.34*k); area((-1.6,-2.3,2.55),(0,.6,1.2),75*k,1.3,'#fff0da'); area((1.9,-1.6,2.3),(0,.5,1.2),26*k,1.4,'#cfe2ff'); area((-1.5,1.35,2.7),(-.2,.6,1.3),26*k,.7,'#ffd9a0'); area((1.5,1.35,2.7),(.2,.6,1.3),26*k,.7,'#ffd9a0')
def luz_int_r(k=1,lejos=False):  # mirando hacia la calle
    mundo('#ffe9cf',.36*k); area((-1.3,.9,2.5),(0,-.7,1.3),48*k,1.2,'#fff0da'); area((1.6,.8,2.2),(0,-.7,1.3),16*k,1.2,'#cfe2ff'); area((.1,-2.85,1.5) if not lejos else (.1,-5.2,2.2),(0,-.5,1.3) if not lejos else (.1,-2.5,1.2),(75 if not lejos else 110)*k,1.0,'#ffe6b8',2.0); sol((-.25,1,-.55),2.1*k,'#ffe3b0',3)
def luz_ext(): mundo('#bcdcff',.75); sol((.55,.75,-.75),3.6,'#fff0cf',3); area((2.4,-3.4,1.9),(0,-1,1.4),35,2,'#ffdcb0')
# manos de uso frecuente
def caida(s): return dict(pos=(s*.235,-.02,-.05),dedos=(s*.04,-.2,-1),palma=(-s,0,0))
def con_baston(B,g,s,pie,t):  # mano sobre el puño del bastón; pie en mundo
    p=V(pie); return dict(w=1,pos=tuple(p+V((0,0,.895))),dedos=tuple(g.MRd@V((0,-1,-.25))) if hasattr(g,'MRd') else (0,-1,-.25),palma=(0,0,-1),forma='toma',polo=(s*.7,.7,-.5))
