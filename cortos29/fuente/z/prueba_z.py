import sys; from motor_z import *
sal,q=sys.argv[1:3]; W,H,N=[int(x) for x in (sys.argv[3] if len(sys.argv)>3 else '360,640,8').split(',')]
limpiar(); random.seed(1); lib.FALDA=True
if q=='gente':
    mundo('#cfe0ea',.8); malla('Piso',[(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)],pinta('Pis','#e8d2a4',.9),None,None,False); sol((.5,.7,-1),3.2,'#fff0d8',4); a=abril(); e=el(); t=tino(); a.root.location=(0,0,0); e.root.location=(-1.25,0,0); t.root.location=(1.35,0,0); a.boc(.8,.3); a.root.rotation_euler[2]=R(-6); e.root.rotation_euler[2]=R(8); cam((0,-6.2,1.35),(0,0,.78),50); a2=abril(); a2.root.location=(-.6,2.4,0); a2.root.rotation_euler[2]=R(180); listo(sal,W,H,N,.0,'AgX - Punchy')
elif q=='fuera':
    DIAZ(); P_=Playa(); P_.pon(0,.0,(5.2,.10,.6)); pr=taller(.6); fondo_tierra(); a=abril(); a.root.location=(0,FR_+.55,PI_); a.root.rotation_euler[2]=R(180); cam((1.2,6.6,1.6),(0,-2.6,1.55),30); listo(sal,W,H,N,EXA[0],'AgX - Punchy')
elif q=='mar':
    DIAZ(); P_=Playa(); P_.pon(1.,.03,(6.2,.16,.6)); isla(20); zap(1,IZQ,(0,1.2,zaf(0,1.2)),20); cam((0,-2.6,1.5),(0.3,5,.55),30); listo(sal,W,H,N,EXA[0],'AgX - Punchy')
elif q=='noche':
    NOCHEZ(); P_=Playa(True); P_.pon(0,.0,(5.2,.08,.6)); pr=taller(1.,True); fondo_tierra(); cam((1.2,8.6,2.0),(0,-2.6,1.55),30); listo(sal,W,H,N,EXA[0],'AgX - Punchy')
