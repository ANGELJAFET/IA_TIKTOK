from antigua import *; from render import *
sal,W,N=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); limpiar(); luz_dia(); calle()
g=lia(); g.root.location=(-.35,-4.6,.05); g.cab.rotation_euler=(R(12),0,R(-4)); g.mira(0,-.7); g.cejas(.8,-.6); g.boc(-.4,.35,.045)
g.mano(-1,(-.13,-.33,.20)); g.mano(1,(.13,-.33,.20))
d=Domingo(); d.root.location=(.62,-4.35,.07); d.root.rotation_euler[2]=R(-28); d.root.scale=(1.1,)*3; d.cab.rotation_euler=(R(-10),0,R(-24)); d.mira(-.5,.4)
cam((.35,-8.3,1.25),(.12,0,1.95),25,(-.35,-4.8,1.1),4); listo(sal,W,W*16//9,N,.0)
