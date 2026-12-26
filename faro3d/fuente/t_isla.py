import sys
from pez_f import *
from base3 import farolito
_ar=area
def area(*a,**k): o=_ar(*a,**k); o.visible_glossy=False; return o
def suelo(g,x,y,rz=0,z=None): g.root.location=(x,y,Z(x,y)+.03 if z is None else z); g.root.rotation_euler[2]=R(rz); return g
def mundo_isla(noche=True,luz=2.4,tapa=0.,abre=0.,sube=0.,flo=True,rem=0.,mira=(0,0),luzo=0.,mr=True):
    terreno(); pasto(); L=torre(luz,tapa); casa_f(noche); pozo(); muelle(); O=loma(abre,mira,luzo); dientes(sube)
    if flo: flores()
    if mr: mar(noche=noche,remolino=rem,bru='#17324a' if noche else '#b7cbd8')
    return L,O
def cubeta(x,y,z,c):
    g=vac('Cubeta',(x,y,z)); m=mat('Lata','#c9ced0',.35,metal=.8); loft('Cub',[(0,.13,.13,0),(.27,.175,.175,0),(.275,.185,.185,0)],m,g,36,tapa=False); cil('CubF',(0,0,.01),.13,.02,m,g); cil('CubP',(0,0,.215),.158,.02,pinta('PintR',c,.25),g); toro('CubA',(0,0,.275),.18,.009,m,g,nu=36,nv=8); return g
def brocha(p,c='#c93f30'):
    g=vac('Brocha',(0,0,0),p); cil('BrM',(0,0,.02),.020,.30,madera('MadE','#c08548'),g,nu=12); bl('BrF',(0,0,.20),(.12,.045,.07),mat('Lata','#c9ced0',.35,metal=.8),g,.01); bl('BrC',(0,0,.285),(.115,.045,.11),pinta('PintR',c,.4),g,.018); return g
def cuerda_mano(L,z0=.62,x=-1.62):
    ti=L['ti']; tubo('CuC',[(x,0,ti+.03),(x,0,ti-1.),(x,0,z0)],.018,L['cum'],L['g'],nr=8,nu=8); esfera('CuN',(x,0,z0),(.045,.045,.06),L['cum'],L['g'],nu=16,nv=10)
def e_dia():
    RL.cielo(38,215,.13,.55,1.,3.,3.8,'#ffe9c8'); mundo_isla(False,.5); cam((15,-40,9.5),(3.5,0,4.6),40)
def e_dos():
    RL.cielo(40,222,.13,.55,1.,5.,3.9,'#ffe9c8'); mundo_isla(False,.5); a=suelo(marina(),10.55,-3.35,28); b=suelo(simon(),9.05,-2.65,2); cubeta(8.25,-3.2,Z(8.25,-3.2)+.0,'#c93f30')
    a.mano(-1,(-.33,-.14,.02)); a.mano(1,(.33,-.14,.02)); a.cab.rotation_euler=(R(-9),0,R(-22)); a.mira(-.9,.7); a.cejas(.6,0); a.boc(.1,.35,.05)
    b.mano(1,(.40,-.10,.02)); b.mano(-1,(-.46,-.20,.20),(-.8,.3,-.6)); b.cab.rotation_euler=(R(6),0,R(24)); b.mira(.9,-.6); b.cejas(-.1,.3); b.boc(-.2,0)
    br=brocha(b.tor); br.location=(-.485,-.255,.27); br.rotation_euler=(R(18),R(-14),0); cam((11.75,-7.3,1.92),(9.5,-1.8,2.02),43,(10,-3,1.8),4.5)
def e_luz():
    noche_f(.6,(-42,26),.9); L,O=mundo_isla(True,.85,.36,mr=True); cuerda_mano(L,.50); D.objects['Torre'].hide_render=True; a=suelo(marina(),0,0,0,0); a.root.parent=L['g']; a.root.location=(-1.10,.25,.047); a.root.rotation_euler[2]=R(6)
    bpy.context.view_layer.update(); iv=a.tor.matrix_world.inverted(); q=lambda z: iv@(L['g'].matrix_world@V((-1.62,0,z))); a.mano(-1,q(.98)+V((.068,.015,-.02)),(-.5,.3,-.8)); a.mano(1,(.35,-.13,.03)); a.cab.rotation_euler=(R(2),0,R(-14)); a.mira(.75,.05); a.cejas(-.1,-.35); a.boc(-.25,0,.055)
    area(TOP+V((-1.0,-1.9,2.6)),TOP+V((-1.35,.4,1.0)),70,1.2,'#a9c8ff'); cam(TOP+V((-.98,-1.66,1.30)),TOP+V((-.66,.45,1.12)),26,TOP+V((-1.2,.3,1.2)),4)
def e_inicio():
    e_luz(); barco_grande((-29.5,61.5,.1),-50,5.)
def e_pez():
    noche_f(.62,(-19,8.2),1.3,hor='#24506a'); terreno(); pasto(lejos=True); L=torre(2.4,0); casa_f(True); pozo(); muelle(); loma(.0); D_=dientes(.36); D_[1][-1].hide_render=True; pez_f(.6); dientes_lado(); bajo_agua(); barquito((21.5,0,.05),180); punto((23.2,0,1.4),60,'#ffb45e',.2)
    area((-10,-45,30),(-10,0,-14),170000,40,'#4fc0c8'); area((-30,30,-8),(-10,0,-14),130000,30,'#3aa0d8'); area((30,-60,-20),(8,0,-16),90000,30,'#6a86e0'); spot((TOP.x+5,TOP.y,TOP.z+2),(21,0,-10),260000,'#7ff5e2',62,.5,.8); haz((TOP.x+.8,0,TOP.z+1.0),(22.5,0,-20),.6,7.5,fu=.32); punto((13.5,0,-9),22000,'#ff6a7a',1.5); c=cam((-20,-98,2.),(-20,0,2.),54); shift(c,-.20)
def en_barco(B,x=.55,rz=90):
    m=mama(); m.root.parent=B; m.root.location=(x,0,-.06); m.root.rotation_euler[2]=R(rz); return m
def e_dientes():
    noche_f(.6,(-120,20),1.0,hor='#1d4a5e'); mundo_isla(True,3.2,0.,0.,.52,rem=.5); B=barquito((23.3,-1.1,-.28),200); m=en_barco(B,.15,90); m.mano(1,(.34,-.12,.03)); m.mano(-1,(-.30,-.36,.42),(-.8,.2,-.5)); farolito(m,-1,(-.315,-.41,.28),40); m.cab.rotation_euler=(R(-3),0,R(14))
    spot(TOP+V((1.2,0,1.2)),(21,0,0),15000,'#7ff5e2',58,.4,.8); haz(TOP+V((.8,0,1.2)),(22,0,0),.5,5.5,fu=.16); area((40,-22,9),(20,0,2),22000,8,'#7fbcec'); cam((35.2,-11.8,7.6),(18.4,.6,3.9),38,(22,-1.9,1),9)
def e_ojo():
    noche_f(.62,(150,28),1.5,hor='#1d4a5e'); mundo_isla(True,2.2,0.,.92,0.,mira=(-9,9),luzo=.55); a=suelo(marina(),-.35,-10.35,160); a.mano(-1,(-.34,-.14,.02)); a.mano(1,(.34,-.14,.02)); a.cab.rotation_euler=(R(-10),0,R(-6)); a.boc(.1,.4,.05)
    area((-6,-17,6),(1.6,-7,2.5),1000,4,'#8fd8e8'); punto((3.4,-12.6,2.6),60,'#7ff5e2',.6); cam((-2.0,-15.6,1.45),(1.45,-7.2,2.55),38,(1.8,-9,2.6),6)
def e_mama():
    noche_f(.62,(35,17),1.4,hor='#24506a'); mundo_isla(True,1.5,.0); B=barquito((-7.35,-14.6,.06),84); m=en_barco(B,.35,-62-84); 
    bpy.context.view_layer.update(); farolito(m,1,(.39,-.27,.10),30); m.mano(1,(.375,-.23,.235)); m.mano(-1,(-.34,-.14,.02)); m.cab.rotation_euler=(R(-4),0,0); m.boc(.8,0); m.cejas(.5,-.3)
    a=suelo(marina(),-9.20,-14.75,24,.755+.02); a.mano(1,(.34,-.14,.02)); a.mano(-1,(-.03,-.405,.530),(-.8,-.2,-.6)); de=tubo('Indice',[(-.012,-.415,.575),(-.008,-.405,.635),(-.006,-.392,.690)],[.026,.024,.019],a.P,a.tor,nr=10,nu=10); a.cab.rotation_euler=(R(4),0,R(6)); a.mira(.7,-.1); a.cejas(.5,0); a.boc(.5,0,.04)
    b=suelo(simon(),-9.85,-12.2,24,.755+.02); b.mano(1,(.40,-.10,.02)); b.mano(-1,(-.40,-.10,.02)); b.boc(.6,0); b.cejas(.4,-.4)
    area((-15,-21,5),(-8.5,-14.5,1.5),1500,3,'#a9c8ff'); punto((-8.0,-16.2,2.3),35,'#ffc98a',.5); cam((-10.6,-20.4,2.05),(-7.1,-12.6,2.25),44,(-8.4,-14.6,1.7),5)
def e_tres():
    RL.cielo(38,215,.13,.55,1.,3.,3.4,'#ffe9c8'); esfera('Pi',(0,0,-400),400,mat('Pis','#b9c7cf',.8)); a=marina(); b=mama(); c=simon(); d=mama()
    for g,x,r in((a,-1.35,0),(b,-.35,0),(c,.75,0),(d,1.75,60)): g.root.location=(x,0,.0); g.root.rotation_euler[2]=R(r); [g.mano(s,(s*.36,-.10,.02)) for s in(-1,1)]
    b.boc(.9,0); b.cejas(.4,-.2); d.boc(.7,.0); cam((.2,-7.2,1.35),(.2,0,1.08),40)
if __name__=='__main__':
    w,h,s=map(int,sys.argv[3].split(',')); limpiar(); random.seed(1); globals()['e_'+sys.argv[1]](); listo(sys.argv[2],w,h,s,float(sys.argv[4]) if len(sys.argv)>4 else 0)
