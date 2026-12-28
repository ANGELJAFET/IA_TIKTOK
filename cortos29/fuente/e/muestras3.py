from gallo import *; from render import *
q,sal,W,N=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); limpiar(); ex=0; random.seed(1)
def P(g,x,y,rz=0,z=.045,cab=(0,0,0),oj=(0,0),cej=(0,0),bo=(.6,0)): g.root.location=(x,y,z); g.root.rotation_euler[2]=R(rz); g.cab.rotation_euler=tuple(R(a) for a in cab); g.mira(*oj); g.cejas(*cej); g.boc(*bo); return g
def Dm(x,y,rz=0,e=1.35,z=.07): d=Domingo(); d.root.location=(x,y,z); d.root.rotation_euler[2]=R(rz); d.root.scale=(e,)*3; return d
def manos(g,a,b): g.mano(-1,a); g.mano(1,b)
if q=='1':
    noche_calle(noche=False,vol=True); d=panza(Dm(0,-4.0,-8),6,luz=46); d.mira(.1,-.1); d.cab.rotation_euler=(R(4),0,R(6))
    g=P(lia(),-.83,-3.62,40,cab=(10,0,8),oj=(.4,-.6),cej=(1,-.8),bo=(-.3,.7,.05)); manos(g,(-.17,-.31,.30),(.17,-.31,.30))
    b=P(berta(),1.16,-2.45,-24,cab=(12,0,-4),oj=(-.3,-.7),cej=(.6,-.3),bo=(-.3,.8,.055)); manos(b,(-.42,-.12,.12),(.42,-.12,.12))
    p=P(panadero(),-1.05,-1.7,24,cab=(10,0,0),oj=(.2,-.7),cej=(1,-.6),bo=(-.2,.6,.05)); v=P(vecino(1,0,0),.35,-1.5,-6,cab=(8,0,0),oj=(0,-.7),cej=(1,-.6),bo=(-.2,.6,.05)); v2=P(vecino(4,0,0),1.75,-.9,-20,cab=(8,0,0),oj=(0,-.6),cej=(1,-.6),bo=(-.2,.4,.05))
    cam((.22,-7.3,1.25),(.08,-2,1.36),27,(0,-4.0,.6),5); ex=.95
if q=='2':
    noche_calle(noche=False); d=panza(Dm(-.98,-4.35,30,1.25),5.5,luz=42); d.mira(.6,.7); d.cab.rotation_euler=(R(-10),0,R(22))
    g=P(lia(),-.26,-3.74,36,cab=(-12,0,22),oj=(.6,.7),cej=(.1,.8),bo=(-.6,.45,.055)); manos(g,(-.46,-.16,.32),(.34,-.27,.36))
    spot((-.6,-7.2,2.6),(.9,-3,1.1),120,'#ffc98a',34,.5); b=P(berta(),1.20,-2.86,-42,cab=(16,0,-6),oj=(-.3,-.7),cej=(-.2,1.2),bo=(-1.0,.7,.06)); o=olla(b.tor,(0,-.68,.02),.72); manos(b,(-.345,-.66,.255),(.345,-.66,.255))
    cam((.02,-7.9,1.25),(.03,-2,1.42),28,(0,-4.0,1.0),5); ex=.95
if q=='3':
    noche_calle(noche=False); d=panza(Dm(.0,-3.9,0),6,luz=60); d.cab.rotation_euler=(R(-4),0,R(-16)); d.mira(-.4,.1)
    for i,(x,y,h) in enumerate(((-1.55,-4.5,1.0),(-1.25,-3.7,1.2),(-1.6,-3.0,1.35),(-.95,-2.7,1.3),(1.55,-4.4,1.05),(1.3,-3.5,1.25),(1.65,-2.8,1.4),(.9,-2.6,1.32))): girasol((x,y,.0),math.degrees(math.atan2(-(d.root.location[0]-x),(d.root.location[1]-y)))+180,h,1.25,-18,i)
    A,B=V((-3.05,-1.6,2.75)),V((3.05,-1.6,2.75)); so=[A.lerp(B,u/16)-V((0,0,.55*4*(u/16)*(1-u/16))) for u in range(17)]; tubo('Soga',so,.012,mat('Soga','#c9a46a',.9),None,nr=40,nu=6)
    def pre(u,w,h,m,tipo):
        c=A.lerp(B,u)-V((0,0,.55*4*u*(1-u)+.02)); pts={'cam':[(-w*.5,-h),(w*.5,-h),(w*.5,-h*.42),(w*.82,-h*.55),(w*.95,-h*.30),(w*.42,0),(-w*.42,0),(-w*.95,-h*.30),(-w*.82,-h*.55),(-w*.5,-h*.42)],'pan':[(-w*.5,0),(-w*.5,-h),(-w*.08,-h),(0,-h*.35),(w*.08,-h),(w*.5,-h),(w*.5,0)],'san':[(-w/2,0),(-w/2,-h),(w/2,-h),(w/2,0)]}[tipo]; poly('Ropa',pts if tipo=='cam' else pts,.02,m,None,tuple(c),(0,0,0),.006); [bl('Pinza',(c[0]+k*w*.35,c[1],c[2]+.02),(.025,.045,.09),madera(),None,.004) for k in(-1,1)]
    pre(.24,.42,.62,tela('Rp1','rayas2.png',(2,2)),'cam'); pre(.40,.44,.70,pinta('Rp2','#3c6ea5',.9),'pan'); pre(.57,.60,.62,tela('Rp3','cuadros.png',(2,2)),'san'); pre(.75,.42,.60,pinta('Rp4','#d9533f',.9),'cam')
    g=P(lia(),-.62,-4.75,150,cab=(8,0,0)); g.root.location=(99,0,0)
    cam((.35,-7.5,1.3),(.03,-2,1.42),30,(0,-3.9,.8),5); ex=.95
if q=='4':
    noche_calle(noche=False,k=.8); E=(.12,-4.45,.20); nido((E[0],E[1],.04),.245); h=huevo((E[0],E[1],.045+.135),.14,1.9,30,True)
    d=Dm(.60,-3.62,-26,1.3); d.cab.rotation_euler=(R(26),0,R(-14)); d.mira(-.3,-.9); palas(d,18)
    g=P(lia(),-.56,-3.95,44,cab=(24,0,4),oj=(.2,-.9),cej=(1,-.9),bo=(.6,.8,.055)); manos(g,(-.16,-.32,.28),(.16,-.32,.28))
    cam((.02,-6.9,1.55),(.02,-3.9,.80),33,(E[0],E[1]-.1,.25),4.5); ex=.95
if q=='5':
    RL.cielo(5,212,.17,.55,1.05,2.,4.6,'#ffae66',col_nube=('#c98f96','#ffdcae'),tinte='#ffd9b8'); C=calle(); crater(); Z=5.5+.06+.06; s=Solecito((-1.38,11.5,Z+1.25),.46,2.2,200); d=Dm(1.50,12.40,-24,2.2,Z+.02); d.cab.rotation_euler=(R(-24),0,R(-30)); pico(d,34); palas(d,40); d.mira(-.4,.7)
    cam((.15,5.5,5.55),(-.02,13,6.85),29.5,(.4,12.4,6.4),8); ex=.5
if q=='sol': mundo('#40508a',.4); Solecito((0,0,0),.36,3,0); cam((0,-3,.7),(0,0,.4),50)
choques() if N==0 else listo(sal,W,W*16//9,N,ex,'AgX - Punchy')
