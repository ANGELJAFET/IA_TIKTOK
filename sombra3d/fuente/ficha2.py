from base import *; import personajes,criatura,mama as MM; personajes.S=criatura.S=MM.S=lib.S=S
from mama import *
q=sys.argv[1]; DOS=q=='dos'; w,h,spp=[int(x) for x in sys.argv[3:6]]
mundo('#d5e9f5',.6); area((-2.4,-3.4,3.4),(0,0,1.0),150,1.6,'#fff0d8'); area((3,-2.4,2),(0,0,1.0),55,2,'#d6e4ff'); area((1.5,2.0,3.0),(0,0,1.1),110,1.2,'#ffe2b8')
v=[];N=40
for i in range(N): a=R(90)*i/(N-1); v+=[(-9,2+1.5*sn(a),1.5-1.5*cs(a)),(9,2+1.5*sn(a),1.5-1.5*cs(a))]
v=[(-9,-8,0),(9,-8,0)]+v+[(-9,3.5,10),(9,3.5,10)]; malla('Cic',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(v)//2-1)],mat('Fondo','#f4d9b4',.9))
if q in('mama','cara'):
    A=mama(); A.pon(1,(0,0,0,4),lean=(1,0,0),cab=(0,4,-3),mira=(2,-2),ceja=(.006,-6),boca=(.45,.95,0,0),lid=(0,4,0),R_=dict(pos=(-.18,-.34,.30),dedos=(.35,-.45,.55),palma=(.6,.7,.2),forma='toma',polo=(-1,.3,-.6)),L_=dict(pos=(.36,-.02,.02),dedos=(-.55,-.65,-.45),palma=(-.5,.3,-.8),forma='suelta',polo=(1,.7,.1)))
    m=mango(); T,de,pa=A.mw[-1]; m.location=T+de*.075+pa*.050; m.rotation_euler=(0,R(-20),R(20))
    cam((-.02,-5.2,1.3),(-.02,0,.93),84,11,(0,-.2,1.2)) if q=='mama' else cam((.25,-3.0,1.62),(0,0,1.48),85,11,(0,-.2,1.5))
else:
    G_=lora(1.6); G_.pon((0,0,0,-10),cab=(-3,4,5),mira=(0,2),pico=.85,ceja=(.006,-4),L_=dict(E=(.19,-.03,.25),H=(.235,-.06,.36),atras=(.9,.1,-.5),cara=(0,-1,.1),abre=80),cola=(26,22)); cam((.10,-4.4,.95),(.05,0,.52),84,11,(0,-.2,.6))
rinde(sys.argv[2],w,h,spp,.42)
