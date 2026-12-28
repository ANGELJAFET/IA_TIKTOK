import sys; from motor_z import *; import lib
sal,w,h,sp=sys.argv[1],*map(int,sys.argv[2:5]); limpiar(); random.seed(1); lib.FALDA=True
DIAZ(.32,34,128); P_=Playa(fina=1.2); isla(24); K=Cam(); a=abril(); a.root.location=(0,-.75,zaf(0,-.75)); P_.pon(1.,-.05)
z=zap(ROJO,IZQ,(.40,-.40,.40),0,.40,a.tor); z.rotation_euler=(R(12),R(-6),R(24))
for i,x,y,rz,l in((1,-.62,-1.35,20,.36),(2,-.30,-1.72,-10,.34),(3,.10,-1.52,14,.42),(18,.46,-1.78,-16,.36),(9,.74,-1.36,-24,.30),(6,.05,-2.10,6,.32),(12,-.78,-1.85,24,.32)): zap(i,IZQ,(x,y,zaf(x,y)),rz,l)
mir(a,1.,.4,cab=(2,-5,6),oj=(.35,-.1),cej=(.9,-1.),bo=(-.35,.55,.06)); a.mano(1,(.40,-.36,.36),(.9,.2,-.5)); a.mano(-1,(-.34,-.30,.18),(-.9,.2,-.5)); cola_(a,1.)
K.pon((.02,-4.95,1.42),(.02,-.8,1.20),38)
bpy.context.view_layer.update(); B3.fino(); B3.listo(sal,w,h,sp,0)
