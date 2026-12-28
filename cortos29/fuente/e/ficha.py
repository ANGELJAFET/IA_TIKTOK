from render import *
limpiar(); mundo('#cfe0ee',.7); sol((-.5,.7,-.9),3.2,'#fff0d8',6); area((2.5,-3,2.2),(0,0,.8),60,2,'#ffd9b8')
v=mat('Fondo','#8fc0cf',.9); malla('F',[(-9,-9,0),(9,-9,0),(9,2,0),(-9,2,0),(-9,3.5,.6),(9,3.5,.6),(9,4,9),(-9,4,9)],[(0,1,2,3),(3,2,5,4),(4,5,6,7)],v)
g=lia(); g.root.location=(-.34,0,0); g.root.rotation_euler[2]=R(12); e=escoba(g.tor); e.location=(-.42,-.12,.28); e.rotation_euler=(0,R(-8),0); g.mano(-1,(-.40,-.12,.2)); g.mano(1,(.30,-.16,.02)); g.mira(.3,-.2)
d=Domingo(); d.root.location=(.52,-.3,0); d.root.rotation_euler[2]=R(-22); d.root.scale=(1.25,)*3; d.mira(-.4,.5)
cam((0.05,-4.2,1.25),(.08,0,.78),62); W=int(sys.argv[2]); listo(sys.argv[1],W,int(W*1.2),int(sys.argv[3]))
