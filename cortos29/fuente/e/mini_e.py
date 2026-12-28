import sys; from motor_e import *; import lib
sal,w,h,sp=sys.argv[1],*map(int,sys.argv[2:5]); limpiar(); random.seed(1); lib.FALDA=True
TARDE(3.2); K=Cam(); g=L_(-.05,-3.55,0); m=D_(.62,-3.62,-16); o=Letras(['¡HOLA!'],.98,110)
o.pon(1.2,0,-1.1,2.30,1.,0,1.); mir(g,1.,0,cab=(-4,-4,0),oj=(0,.25),cej=(1.1,-.6),bo=(.1,1.05,.085)); manos(g,(-.36,-.24,.40),(.36,-.24,.40)); dv(m,1.,.2,(-4,0,16),(.3,.2),16,0)
for q,tr in g.trenzas: tr.rotation_euler=(R(-6),R(-q*22),0)
K.pon((.10,-7.3,1.05),(.04,-3.4,1.30),36)
bpy.context.view_layer.update(); B3.fino(); B3.listo(sal,w,h,sp,0)
