import sys
from nubes import *; from elenco_n import *; from render import *
q,sal,W,N=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); limpiar(); ex=0
LEJOS=dict(x=6,y=128,h=52,ra=46,z=-17)
def baranda(x0,x1,y,z=0,s=1):
    """baranda de piedra con balaustres"""
    m=piedra('PiedB','#cbbfa8','#e8dec8'); n=int(abs(x1-x0)/.34); [loft('Bal',[(z+.10,.075,.075,0),(z+.16,.045,.045,0),(z+.30,.085,.085,0),(z+.46,.045,.045,0),(z+.58,.07,.07,0)],m,None,14,loc=(x0+(x1-x0)*(i+.5)/n,y,0)) for i in range(n)]
    L=Lote(); L.caja(((x0+x1)/2,y,z+.05),(abs(x1-x0),.30,.12)); L.caja(((x0+x1)/2,y,z+.64),(abs(x1-x0)+.1,.30,.12)); k=max(1,int(abs(x1-x0)/3.2)); [L.caja((x0+(x1-x0)*i/k,y,z+.40),(.36,.36,.84)) for i in range(k+1)]; L.sale('BarM',m,.02); [esfera('BarB',(x0+(x1-x0)*i/k,y,z+.94),.15,m) for i in range(k+1)]
def quemada(s,y0,y1):
    """la escuela quemada: paredes negras, sin techo, vigas caídas"""
    X=s*(A.AN+A.AC); m=_quem(); L=Lote(); ym=(y0+y1)/2; al=random.Random(2)
    pts=[(y0-ym,0),(y0-ym,3.1),(y0-ym+.7,3.3),(y0-ym+1.3,2.5),(y0-ym+2.1,2.9),(y0-ym+3.,1.9),(y1-ym-1.6,2.6),(y1-ym-.8,3.5),(y1-ym,3.2),(y1-ym,0)]
    poly('Quem',pts,.4,m,None,(X+s*.2,ym,0),(0,0,R(90)),.02)
    for y,w,z,h in((ym-1.6,.95,.8,1.3),(ym+1.7,.95,.8,1.3),(ym+.05,1.15,.13,2.0)): bl('Hu',(X-s*.02,y,z+h/2),(.08,w,h),mat('HuecoV','#0d0a09',.95),None,0); [L.caja((X-s*.09,y+q*(w/2+.06),z+h/2),(.08,.10,h+.1)) for q in(-1,1)]
    for i in range(5): L.barra((X+s*.4,y0+.5+i*(y1-y0-1)/4,3.0-.4*(i%2)),(X-s*(.35+.3*(i%2)),y0+.9+i*(y1-y0-1)/4,1.3+1.1*(i%3)),.075,6)
    L.sale('Vig',mad('Quem','#1a1512','#3a2c24',.1),.01); ta=mad('Tabla','#8a6a48','#a98a62',.3); [bl('Tab',(X-s*.11,ym+.05,.7+.5*i),(.05,1.6,.16),ta,None,.01,(R(12*(-1)**i),0,0)) for i in range(3)]
    ti=bl('Let',(X-s*.12,ym+.05,2.75),(.08,2.3,.46),ta,None,.02,(R(-7),0,0)); texto('EscT','ESCUELA',(X-s*.17,ym+.05,2.75),.36,mat('LetE','#2a211c',.8),None,.004,(R(90),R(0),R(90) if s<0 else R(-90)))
def _quem():
    def f(): g=G('Quem'); P=g.P; z=g.eje(P,2); c=g.mz(g.rg(g.ru(P,.9,7,.65),.3,.7),'#c9b892','#dccfae'); h=g.ma('ADD',g.ma('MULTIPLY',g.ru(P,1.1,7,.65),3.2),g.ma('MULTIPLY',z,-.55)); c=g.mz(g.rg(h,1.35,.55),c,g.mz(g.ru(P,8,5),'#141110','#3a322c')); return g.fin(c,.95,g.bu(g.ru(P,14,7,.7),.5,.015)).m
    return wm('QuemM',f)
def losas(y0,y1,x0,x1,l=.62,sem=2):
    """piso de losas de barro y piedra, a cuadros en diagonal"""
    r=random.Random(sem); La,Lb=Lote(),Lote(); M=Matrix.Rotation(R(45),3,'Z'); n=int((abs(x1-x0)+abs(y1-y0))/l)
    for i in range(-n,n):
        for j in range(-n,n):
            p=M@V(((i+.5)*l,(j+.5)*l,0)); x,y=p.x+(x0+x1)/2,p.y+(y0+y1)/2
            if not(x0+.1<x<x1-.1 and y0<y<y1): continue
            (La if (i+j)%2 else Lb).caja((x,y,-.03+r.uniform(-.006,.006)),(l-.022,l-.022,.10),Matrix.Rotation(R(45+r.uniform(-.5,.5)),3,'Z')@Matrix.Rotation(R(r.uniform(-.5,.5)),3,'X'))
    La.sale('LosaA',wm('LosaA',lambda:_losa('LosaA','#b5674a','#cf8a63')),.012); Lb.sale('LosaB',wm('LosaB',lambda:_losa('LosaB','#d9c6a0','#ecdfc2')),.012); malla('TierraL',[(x0,y0,-.01),(x1,y0,-.01),(x1,y1,-.01),(x0,y1,-.01)],[(0,1,2,3)],tierra(),None,None,False)
def _losa(n,a,b):
    g=G(n); P=g.P; r=g.nd('ShaderNodeNewGeometry').outputs['Random Per Island']; c=g.mz(g.rg(r,0,1),a,b); c=g.mz(g.rg(g.ru(P,1.4,7,.65),.42,.72,0,.55),c,'#8a7660'); c=g.mz(g.rg(g.ru(P,14,6,.7),.55,.7,0,.35),c,'#5f5244'); return g.fin(c,g.rg(g.ru(P,3,5),.3,.7,.55,.85),g.bu(g.ru(P,18,7,.7),.35,.006)).m
def plaza(fondo_=True,noche_=False,casas=True,escuela=True):
    A.AN=4.6; A.ATRAS[0]=True; losas(-9,7.6,-A.AN,A.AN); [lajas(s,-9,7.6) for s in(-1,1)]; baranda(-A.AN-A.AC,A.AN+A.AC,7.75)
    m=roca(); bl('Peña',(0,-1,-8.1),(2*(A.AN+4.8),19,16),m,None,.8)
    if casas:
        [Casa(s,a,b,c,3.25+.35*sn(se*2.3),se,False,p,flores=fl) for s,a,b,c,se,p,fl in((1,-9,-3.6,'azul',3,'vpv',0),(1,-3.6,1.6,'ocre',6,'vpv',1),(1,1.6,7.2,'rosa',7,'vpv',1),(-1,-9,-4.4,'verde',5,'vp',0))]
        if escuela: quemada(-1,-4.2,2.2); Casa(-1,2.4,7.2,'crema',3.4,9,False,'pv',flores=1)
        buganvilia(A.AN+A.AC,1,2.0,3.2,2.4,3)
    if fondo_: CER.update(LEJOS); mar(-7.2,16,1500,az=(-70,70),hueco=lambda x,y: math.hypot(x-CER['x'],y-CER['y'])<40,det=200); cerro(); P=ciudad(n=300,noche=noche_); [cumulo((x,y,z),e,i,24) for i,(x,y,z,e) in enumerate(((-15,27,-4.,5.),(17,36,-4.5,6.),(-34,62,-5,10),(52,80,-5,12),(4,23,-5.2,3.2)))]; arboles_cerro(40,P=P); torre_iglesia(CER['x'],CER['y'],alt(CER['x'],CER['y'])-1,.95); return P
def pon(g,x,y,rz=0,z=.045,cab=None,oj=None,cej=None,bo=None):
    g.root.location=(x,y,z); g.root.rotation_euler[2]=R(rz)
    if cab: g.cab.rotation_euler=tuple(R(q) for q in cab)
    if oj: g.mira(*oj)
    if cej: g.cejas(*cej)
    if bo: g.boc(*bo)
    return g
def flotando(g,k=1): g.pie(-1,(-.13,.05*k,-.05*k),0,R(35*k)); g.pie(1,(.13,-.02*k,-.02*k),0,R(28*k))
if q=='plaza':
    RL.cielo(30,215,.15,.42,1.,2.,5.2,'#ffe2b8'); plaza(); g=pon(nico(),0,-3.4); cam((0,-8.4,1.5),(0,0,1.9),25)
def m_nube_n(): return m_nube('#5c6ca8','#8d9bd0',.05,900,'#26305c',.55,'NubeN')
def mundo_n(): mundo('#1b2650',.42)
def _mur_(n): return A._mur(n,'#b98a6a','#d0a486',None)
def lamp(g,p=(.40,-.16,.66)):
    g.mano(1,(p[0],p[1],p[2]-.02),(1,.2,-.2)); fa=vac('Farol',(p[0]+.02,p[1]-.03,p[2]-.10),g.tor); la=mat('Laton','#d9a441',.3,metal=.9); cil('b',(0,0,-.13),.075,.04,la,fa); cil('t',(0,0,.05),.075,.04,la,fa,r2=.03); esfera('lz',(0,0,-.04),(.055,.055,.075),mat('Llama','#ffb445',.5,em=16),fa); toro('as',(0,0,.13),.06,.008,la,fa,(R(90),0,0)); punto((0,-.12,-.04),26,'#ffa040',.08,fa); [cil('v',(.066*cs(tau*i/6),.066*sn(tau*i/6),-.04),.006,.16,la,fa,nu=6) for i in range(6)]; return fa
exec(open('noche.py',encoding='utf-8').read())
exec(open('luna.py',encoding='utf-8').read())
def luna_n(): luna((-70,420,215),17,e=3.2)
CAE=('#c86a50','#8f3f30')
if q=='inicio':      # Nico de espaldas en el mirador; gente que mintió flota sobre la ciudad
    RL.cielo(24,222,.15,.40,1.,2.,5.4,'#ffd9a4'); plaza(casas=False); Casa(1,1.6,7.2,'rosa',3.4,7,False,'vpv',flores=1); buganvilia(A.AN+A.AC,1,3.4,3.3,2.4,3)
    g=pon(nico(),-.95,2.9,176,cab=(-20,0,-12))
    for i,(k,x,y,z,rz,al) in enumerate(((1,1.75,9.5,3.7,-28,1.2),(3,-2.6,15,7.3,30,1.15),(4,3.6,24,12.6,-15,1.2),(2,-9.0,36,13.2,40,1.25),(5,12.5,46,17.5,-35,1.2),(0,-2.,50,25,10,1.2))):
        v=vecino(k,x,y,z,rz,al); flotando(v,1.4); [v.mano(s,(s*(.46+.05*sn(i)),-.05,.42+.10*sn(i*2+s))) for s in(-1,1)]; v.cejas(1.,-.6); v.boc(-.3,.9,.05); v.root.rotation_euler[0]=R(-8+5*sn(i)); v.root.rotation_euler[1]=R(9*cs(i*1.7))
    cam((.25,-2.3,1.05),(.15,14,4.6),25,(-.95,2.9,1),7)
if q=='recreo':
    RL.cielo(34,150,.15,.38,1.,2.,5.4,'#ffe6c2'); plaza(); O=V((-1.6,-1.6,0)); g=pon(nico(),-1.35,-3.0,38,cab=(17,0,3),oj=(0,-.8),cej=(.5,-1.),bo=(-.7,)); 
    n=pon(nino(0),-.25,-1.7,14,cab=(-3,0,-4),oj=(-.6,-.3),cej=(.7,.5),bo=(1.1,1.)); n.mano(-1,(-.40,-.40,.36)); bpy.context.view_layer.update(); n.mano(1,(.33,-.20,.50)); bpy.context.view_layer.update(); h=n.tor.matrix_world@V((.34,-.21,.54)); fi=h+V((-.10,.1,1.05)); tubo('Hil',[h,h+V((-.02,.02,.5)),fi-V((0,0,.27))],.007,mat('HiloG','#f5efe0',.8)); globo_n(None,fi,e=.28)
    m=pon(nino(1),-3.0,-2.15,70,cab=(-4,6,8),oj=(.6,-.2),cej=(.8,.2),bo=(1.2,.9)); m.mano(1,(.10,-.33,.42)); m.mano(-1,(-.12,-.34,.38)); k=pon(nino(2),-1.5,-.5,30,oj=(0,-.3),cej=(.6,.4),bo=(1.2,.8)); k.mano(1,(.40,-.34,.40)); cam((1.15,-6.7,1.15),(-2.85,0,1.62),24,(-1.3,-2.9,1),5)
if q=='piedras':     # se vacía las bolsas y sube
    RL.cielo(26,215,.15,.40,1.,2.,5.4,'#ffdcae'); plaza(); g=pon(nico(0),0,-3.0,0,z=1.35,cab=(14,0,-4),oj=(0,-.5),cej=(.8,-.9),bo=(-.2,.7,.05)); flotando(g,1.5); g.mano(-1,(-.47,-.12,.36)); g.mano(1,(.47,-.14,.40)); g.root.rotation_euler[1]=R(-5)
    r=random.Random(7); PP=[]
    while len(PP)<24:
        a,b=r.gauss(0,.80),-3.5+r.gauss(0,.46); e=r.uniform(.07,.14)
        if all(math.hypot(a-x,b-y)>(e+f)*1.55 for x,y,f in PP): PP.append((a,b,e)); piedra_n(e,None,(a,b,.05+e*.62),len(PP),mat('PieC%d'%(len(PP)%3),['#6f7d8c','#56606c','#8796a3'][len(PP)%3],.85,bump=.5,bumpe=14,ruido=.3))
    for i in range(5): piedra_n(.085,None,((-.15,.06,-.12,.03,-.08)[i],-3.25,(1.18,1.05,.78,.62,.42)[i]),40+i)
    al=pon(alcalde(),1.60,-1.5,-28,cab=(-16,0,0),oj=(-.6,.6),cej=(1.1,-.4),bo=(-.2,.9,.05)); v=pon(vecino(1,0,0),-1.65,-1.7,28,cab=(-16,0,6),oj=(.7,.6),cej=(1.1,-.5),bo=(-.2,1.,.05)); v.mano(1,(.16,-.33,.44)); v2=pon(vecino(4,0,0),-.85,.2,10,cab=(-14,0,0),oj=(.4,.7),cej=(1.,-.5),bo=(-.2,.9,.05)); n=pon(nino(0),.88,-.2,-10,cab=(-20,0,0),oj=(-.4,.8),cej=(1.,-.4),bo=(-.2,1.,.05))
    cam((-.30,-7.1,.55),(.05,-.5,1.72),25,(0,-3,1.6),6)
def telef(v,lx=.445,ly=-.10,lz=.27):
    """teléfono pegado a la oreja derecha, en coordenadas de la cabeza, y la mano por fuera"""
    bl('Cel',(lx,ly,lz),(.032,.14,.28),mat('CelN','#1b1d24',.25,coat=.5),v.cab,.014,(R(38),R(4),R(-10)))
    bpy.context.view_layer.update(); q=v.tor.matrix_world.inverted()@v.cab.matrix_world@V((lx+.075,ly-.02,lz-.06)); print('mano',q); v.mano(1,q,(1,.2,-.3))
def sudor(al):
    su=mat('Sudor','#8fcdf0',.05,coat=1)
    for x,y,z in((.215,-.318,.375),(-.265,-.300,.300)): esfera('Su',(x,y,z),(.017,.010,.024),su,al.cab,nu=16,nv=12)
if q=='papa':        # el papá baja; el alcalde se tapa las bolsas
    RL.cielo(16,205,.15,.42,1.,2.,5.8,'#ffc88a',col_nube=('#a7a6c6','#ffe9cf')); plaza(); p=pon(papa(),.30,-2.86,-32,z=.045,cab=(20,0,-14),oj=(-.3,-.7),cej=(.7,-.9),bo=(.8,.2)); p.tor.rotation_euler[0]=R(8); g=pon(nico(0),-.70,-3.30,96,cab=(-22,0,8),oj=(.3,.7),cej=(.9,-.9),bo=(.6,.3)); g.mano(1,(.26,-.36,.40)); g.mano(-1,(-.20,-.38,.36)); p.mano(-1,(-.38,-.44,.12)); p.mano(1,(.05,-.50,.10))
    al=pon(alcalde(),1.52,-2.75,-20,cab=(6,0,-8),oj=(.9,.2),cej=(1.0,-.9),bo=(-.8,.0)); [al.mano(s,(s*.19,-.43,.12),(s*1.,.1,-.2)) for s in(-1,1)]; su=mat('Sudor','#a9d8f2',.05,coat=1); [loft('Su',[(0,.028,.02,0),(.03,.03,.022,0),(.09,.003,.003,0)],su,al.cab,14,loc=(x,y,z)) for x,y,z in ()]; sudor(al)
    cam((.05,-7.8,.85),(.30,0,1.50),27,(0,-3,1.1),6)
if q=='zapato':      # de noche, en el techo, con la lámpara
    noche('#1d3170','#060a20',1.,1.4,0.,None,'#3b5aa8'); CER.update(LEJOS); wm('NubeM',lambda:m_nube_n()); m=m_nube_n(); mar(-7.2,16,1500,az=(-60,60),m=m,hueco=lambda x,y: math.hypot(x-CER['x'],y-CER['y'])<40,det=160); cerro(); P=ciudad(n=300,noche=True); luces_ciudad(P,12); torre_iglesia(CER['x'],CER['y'],alt(CER['x'],CER['y'])-1,.95)
    te=tejas('Techo',9,7,tejaR(),None,(0,3.4,1.05),(R(16),0,0),.27,.36,4); bl('Tb',(0,.0,-.15),(9,7,.1),mad('Osc','#4a2f1e','#6d4830',.2),None,0,(R(16),0,0)); tubo('Cum',[(-4.6,3.45,1.12),(0,3.45,1.08),(4.6,3.45,1.12)],.15,tejaR(),None,nr=20,nu=12); zt=lambda y: 1.05+(y-3.4)*math.tan(R(16))
    ch=_mur_('Chi'); bl('Chim',(2.0,2.2,1.1),(.7,.7,2.2),ch,None,.03); bl('ChimT',(2.0,2.2,2.25),(.9,.9,.14),ch,None,.03)
    g=pon(nico(),-.55,.9,-150,z=zt(.9)+.13,cab=(-24,0,10),oj=(.2,.8),cej=(1.,-.7),bo=(0,.7,.05)); g.root.rotation_euler[2]=R(-28); fa=lamp(g); z=zapato_papa(None,1.35); z.location=(.62,.55,2.55); z.rotation_euler=(R(38),R(-24),R(40)); sol((.45,.55,-.6),1.7,'#a9bcff',2); luna_n()
    cam((.15,-3.6,1.0),(.15,3,2.55),25,(-.4,.9,1.3),7); ex=.55
if q=='cama':        # «Ya voy llegando»
    mundo('#a9c4e6',.55); pi=mad('PisoM','#8a5a36','#b07a4c',.3); [bl('Du',(0,-3+.30*i,-.03),(7,.29,.06),pi,None,.006,seg=2) for i in range(36)]; w=A._mur('ParC','#6fa39a','#8fc0b4',None,peso=.2); X=-1.35
    v_=[(-3.2,0),(-3.2,4.6),(4.6,4.6),(4.6,0),(2.35,0),(2.35,.0)]; y0,y1,y2,y3,z1,z2,z3=-2.6,.19,1.31,6.5,1.1,2.8,6.; malla('Pa',[(X,y,z) for y in(y0,y1,y2,y3) for z in(0,z1,z2,z3)],[(a*4+b,a*4+4+b,a*4+5+b,a*4+1+b) for a in range(3) for b in range(3) if (a,b)!=(1,1)],w,None,None,False); [bl('Pe',(X-.12,y,1.95),(.24,.02,1.7),w,None,0) for y in(.18,1.32)]; bl('Zo',(X+.02,1,.10),(.06,9,.20),mad('CamM','#6b4226','#96643c',.2),None,.01)
    ma=mat('MarcV','#f2ead8',.6); [bl('Mv',(X+.02,.75+q*.56,1.95),(.14,.10,1.80),ma,None,.015) for q in(-1,0,1)]; [bl('Mv',(X+.02,.75,z),(.128,1.2,.10),ma,None,.015) for z in(1.10,1.95,2.80)]; co=tela('Corti','flores.png',(2,3)); 
    for q in(-1,1): N_=26; vv=[(X+.12+.035*sn(i*1.35),.75+q*(.52+.42*i/(N_-1)),z) for z in(.95,1.6,2.3,2.98) for i in range(N_)]; o=malla('Cor',vv,rejilla(N_,4,False),co,None,[(i/N_,z/3) for z in range(4) for i in range(N_)]); 
    tubo('Bar',[(X+.14,-.45,3.0),(X+.14,1.95,3.0)],.022,mat('Laton','#d9a441',.3,metal=.9))
    CER.update(x=-150,y=40,h=52,ra=46,z=-14); mar(-7,14,900,az=(-150,-20),hueco=lambda x,y: math.hypot(x-CER['x'],y-CER['y'])<40,det=60); cerro(); P=ciudad(n=300); sol((.55,-.25,-.5),4.2,'#ffe0b0',1.5)
    m=mad('CamM','#6b4226','#96643c',.2)
    for y,h in((2.42,1.12),(-.30,.72)): bl('Cab_',(0,y,h/2+.05),(1.35,.12,h),m,None,.06); [esfera('Pom',(s*.62,y,h+.10),.075,m) for s in(-1,1)]
    bl('Lar',(0,1.06,.30),(1.2,2.62,.18),m,None,.03); bl('Col_',(0,1.0,.52),(1.22,2.4,.28),pinta('ColchN','#efe7d6',.95),None,.10); superel('Almo',(0,1.85,.75),(.46,.27,.12),pinta('AlmoN','#f7f1e4',.95),None,3.); esfera('Hund',(0,1.85,.86),(.18,.16,.02),pinta('AlmoN','#f7f1e4',.95),None)
    pj=tela('Pijama','rayas2.png',(1.4,1.4)); v=Muneco('Dorm','#d9a27a','#4a2c1c',pj,None,'#d9a27a',1.18,1.12,bigote); v.root.location=(0,.62,1.62); v.root.rotation_euler=(R(-90),0,0); flotando(v,.25); v.cejas(1.,-.2); v.boc(.9,.7); v.mira(.75,.1); v.cab.rotation_euler=(R(20),0,R(34)); v.mano(-1,(-.44,-.20,.30)); telef(v)
    cb=tela('Cobi','cuadros.png',(2.4,2.4)); NN=34; MM=16; vv=[];uv=[]    # la cobija cuelga del cuerpo
    for j in range(MM):
        yy=.42+1.02*j/(MM-1)
        for i in range(NN):
            t=-1+2*i/(NN-1); s_=abs(t); 
            if s_<.45: x=.395*sn(t/.45*math.pi/2); z=1.52+.40*cs(t/.45*math.pi/2)*(1-.10*(j/(MM-1)-.5)**2)
            else: u=(s_-.45)/.55; x=(.395+.05*sn(u*3)+.022*sn(yy*17+t*3)*u)*(1 if t>0 else -1); z=1.52-u*(.52+.05*sn(yy*9))
            vv.append((x,yy-.36+.02*sn(i*.9),z)); uv.append((i/NN,j/MM))
    o=malla('Cobija',vv,rejilla(NN,MM,False),cb,None,uv); qm=o.modifiers.new('s','SOLIDIFY'); qm.thickness=.03; qm.offset=1
    cam((3.9,-1.0,1.70),(-.45,1.22,1.42),28,(.3,.9,1.5),4.5); area((3.4,-2.4,3),(0,1,1.2),150,1.8,'#ffe9cc')
listo(sal,W,W*16//9,N,ex)
