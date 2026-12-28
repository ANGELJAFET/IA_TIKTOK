import sys; W,H,SM,out=int(sys.argv[-4]),int(sys.argv[-3]),int(sys.argv[-2]),sys.argv[-1]
sys.argv=['x']; import tomas_g as m; from tomas_g import *
m.id_='M'; limpiar(); random.seed(1)
N(); K=Cam(); D_=Dm(.44,-4.46,-10,.86,k=9,luz=70); spot((.3,-7.0,1.6),(-.2,-4,1.0),150,'#ffcf96',40,.6); g=pon(lia(),-.42,-4.1,22); G_=corro('b'); b=G_['b']; pon(b,.98,-2.5,-20)
dv(D_,.3,1.5,(2,0,4),(-.35,.25),br=1.35); vida(g,.3,2); pon(g,-.42,-4.1,20,ZP,(6,0,-4),(.55,-.35),(1.2,.9),(.1,1.0,.10)); g.parp(0); manos(g,(-.44,-.14,.46),(.44,-.14,.46))
vida(b,.3,1); b.cab.rotation_euler[0]=R(10)
K.va(0,((.02,-7.6,1.10),(.03,-4,1.18),33.5),((.02,-7.6,1.10),(.03,-4,1.18),33.5),(0,-4.2,.8),5)
m.fino(); import dibujar_a as A; A.pon(m.lib.S,W,H,SM); m.lib.S.view_settings.exposure=m.EXA[0]+.15; m.lib.S.render.filepath=out; bpy.ops.render.render(write_still=True)
