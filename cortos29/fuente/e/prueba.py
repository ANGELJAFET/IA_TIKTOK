import sys
from sets import *
W=int(sys.argv[3]); N=int(sys.argv[4]); q=sys.argv[1]; limpiar(); ex=0
if q=='tras':
    tras(); maquinas(); g=lia(); g.root.location=(-1,-8.2,zt(-1,-8.2)); d=Domingo(); d.root.location=(.0,-8.0,zt(0,-8)); g.root.rotation_euler[2]=R(170); d.root.rotation_euler[2]=R(190)
    tambor(None,(-7,2,zt(-7,2)),1.6); caja_peces(None,(6.5,1.5,zt(6.5,1.5)),rot=(0,0,R(-25)),e=1.5); farol_sol(None,(-9.5,7.5,zt(-9.5,7.5)+2.2),1.9); sabana(None,(-9.5,7.5,zt(-9.5,7.5)+2.2),1.95,2.2)
    for i,(x,y) in enumerate([(-3,-6.5),(3.5,-7),(8,-3),(-9,-3),(5,9),(-3,9.5),(11,5),(0,9.8)]): candil(None,(x,y,zt(x,y)),1.3,luz=60)
    cam((1.2,-13.5,2.6),(-.3,2,2.6),24)
if q=='afuera':
    afuera(); cupula(0,0,None,z=-.4,escot=False,alto=1); escotilla(None,(0,0,11.95),105); g=lia(); g.root.location=(-.9,-2.2,11.9); g.root.rotation_euler[2]=R(178); a=abuelo(); a.root.location=(2.2,.5,11.9); a.root.rotation_euler[2]=R(-20); m=martillo(a.tor); m.location=(-.36,-.2,.2)
    for i in range(3): u=Guara(1.6); u.r.location=(-6+3*i,14+4*i,17+i); u.vuela(i*.2,i); u.r.rotation_euler[2]=R(-70)
    cam((1.6,-24,34),(-1,70,6),24) if len(sys.argv)>5 else cam((.6,-9.5,15.2),(-1,30,12.5),24)
    area((3,-12,18),(0,0,12.5),500,6,'#ffe0c0')
if q=='gente':
    mundo('#cfe0ee',.8); sol((-.5,.7,-.9),3.2,'#fff0d8',6); plaza()
    for i,g in enumerate([berta(),abuelo(),abuelo(True),vecino(0,0,0),vecino(1,0,0,som=True)]): g.root.location=((i-2)*1.15,0,0)
    cam((0,-8.4,1.6),(0,0,.95),62)
listo(sys.argv[2],W,(W*16//9 if q!='gente' else W//2),N,ex)
