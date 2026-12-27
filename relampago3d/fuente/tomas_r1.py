"""R01 a R22"""
from motor_r import *
from sets import pez as pez_
S_=lib
def sup(x,y=0): return PISO+.008
NOCHE=dict(col=('#0a1636','#1d3d6a'))
def moja(ag,v=(0,0)): return lambda t: ag.an(t,v)
# ------------------------------------------------ la persecución
class Carrera:
    """Luz adelante con la campana, y atrás las lanchas furiosas. La cámara va con ella; el agua corre hacia +Y"""
    C=[(-2.35,5.6,-84,1),(1.85,6.6,-95,4),(-.55,10.4,-90,3),(-4.9,10.6,-80,2),(3.9,11.6,-99,0),(-2.7,15.5,-88,5),(1.6,16.5,-92,1),(5.8,17.5,-100,2),(-7.0,17.5,-80,3)]
    def __init__(s,rayos,n=9,luz_=True,dobles=6,casas=True,fondo=14,n_ag=480,cz=(-6,17),C=None,quien=(0,1),mas=0):
        s.ci=Cielo(rayos,cz[0],cz[1],1.0,.05); C=(C or s.C)[:n]; r=random.Random(8); C=C+[(-13+2.9*(i%10)+r.uniform(-.35,.35),23.6+5.9*(i//10)+r.uniform(-.4,.4),-90+r.uniform(-7,7),i%6) for i in range(mas)]; es=([(0,2.3,-90,9)] if luz_ else [])+[(x,y+2.0,rz,6) for x,y,rz,_ in C]; s.ag=Lago(0,0,n_ag,1.1,es); s.b=[]
        if luz_:
            s.B=Lancha(s.ag,0,0,-90,0,2.75,.92,bancas=(),faro=40,mrz=-20); s.g=luz(); s.g.root.parent=s.B.o; s.cam_=campana(s.B.o,(.80,0,-.055),1.0)
        for i,(x,y,rz,c) in enumerate(C):
            b=Lancha(s.ag,x,y,rz,c,sem=i,bancas=()); w=papa() if i==quien[0] else chela() if i==quien[1] else vecino_p(i,0,0,0); w.root.parent=b.o; T=[(w,.60 if i!=quien[1] else .10,i*1.3)]
            if i<dobles: w2=vecino_p(i+3,0,0,0); w2.root.parent=b.o; T.append((w2,-1.05,i*2.1+1))
            s.b.append((b,T)); 
            if i<4: llave((x,y-.6,1.3),130 if i<2 else 90,'#ffcf9c',(0,-2.2,.9),1.)
        [farol_(None,(random.uniform(-16,16),random.uniform(27,44),.8),60) for _ in range(fondo)]
        if casas: [palafito(x,y,0,4.,3.,CASAS[i],sem=i+20,cosas=False) for i,(x,y) in enumerate(((-9,58),(-3.5,62),(2.5,60),(8.5,57),(14,63),(-15,63)))]
        if luz_: llave((0,1.7,1.),150,'#ffd9b0',(.9,-2.6,1.5)); llave((0,-1.,.6),60,'#ffcf9c',(2.2,-2.4,1.2))
    def an(s,t,v=3.2,cerca=0.):
        s.ci.an(t); s.ag.an(t,(0,v))
        for i,(b,T) in enumerate(s.b):
            b.an(t,y=b.y-cerca+.22*sn(t*.9+i*2),pr=3)
            for j,(w,x,f) in enumerate(T): pon(w,x,0,-.040,90,cab=(2+3*sn(t*7+f),0,(-1)**(i+j)*6+4*sn(t*2.3+f)),cej=(-.3,1.3)); vida(w,t,f,1); grita(w,t,f); punos(w,t,f)
        if hasattr(s,'B'): s.B.an(t,pr=3)
    def timon(s,g,t,cab=(2,0,-4)): pon(g,-1.80,.10,-.040,90,cab=cab); g.mano(-1,(-.37,.24,.275),(-1,.3,.2)); g.mano(1,(.42,-.16,.28+.02*sn(t*4)),(1,.2,-.4)); vida(g,t,.4); cola_(g,t,1.6,.02,.16)
@toma('R01')
def _(d):
    C=Carrera([(-.05,-22,210,8,1.),(1.55,-60,230,12,.8)]); K=Cam()
    def an(t):
        C.an(t); g=C.g; v=hb('R01',t); C.timon(g,t,(3+2*sn(t*3),0,-4+3*sn(t*1.6))); g.mira(.25,-.15); g.cejas(.1,.7); g.boc(.35-.2*v,v,.066); K.va(t/d,((1.74,-5.45,2.05),(-.46,3.0,1.48),28.5),((1.48,-4.6,1.85),(-.40,3.0,1.42),30),(0,.6,1.),7,t=t,mano=.02); return .15
    return an
@toma('R02')
def _(d):
    C=Carrera([(.75,-34,210,9,1.)],n=7,casas=False,fondo=8); K=Cam(); llave((0,1.8,1.),60,'#ffd9b0',(-1.2,-1.6,.7),.8)
    def an(t):
        C.an(t,cerca=.7*t/d); g=C.g; u=ss(.05,.55,t)*(1-ss(d*.52,d*.72,t)); C.timon(g,t,(2,0,-4-46*u)); g.mira(-.9*u+.3,0); g.cejas(.3,.5); g.boc(.9*(1-u)+.1,.15*(1-u),.075); K.va(t/d,((.95,-1.35,1.50),(-.42,4.2,1.30),27),((.80,-1.15,1.42),(-.38,4.2,1.30),28),(0,1.8,1.2),5,t=t,mano=.015); return .15
    return an
# ------------------------------------------------ la regla
def dique(): return pasarela((-1.5,-3.6),(2.6,-3.6),1.5,sem=9,baranda=False)
@toma('R03')
def _(d):
    ag=Lago(0,0,480); pueblo_lago(True,True,True); B=[Lancha(ag,x,y,rz,i,sem=i) for i,(x,y,rz) in enumerate(((-.35,9.3,84),(.55,14.4,-82),(.1,20.4,94)))]; ci=Cielo([(.10,-16,190,5,1.),(.95,34,240,12,.9)],0,18,1.05); K=Cam()
    def an(t): ci.an(t); ag.an(t); [b.an(t) for b in B]; K.va(t/d,((.35,-5.2,1.5),(.1,14,4.3),25),((.25,-3.4,1.7),(.1,14,4.6),26),(0,12,3),8,t=t,mano=.01); return .1
    return an
@toma('R04')
def _(d):
    ag=Lago(0,-2,360); palafito(.9,4.4,0,4.6,3.2,CASAS[0],sem=5); palafito(-5.2,8,18,4.,3.2,CASAS[2],sem=7); palafito(6.6,9,-16,4.,3.2,CASAS[5],sem=8); pasarela((-3.2,.45),(4.4,.45),1.7,sem=4,baranda=False); ci=Cielo([(.55,-40,230,9,1.)],-10,22,1.05); K=Cam(); V_=[(papa(),-.76,.45,8,0),(luz(),.42,.20,-6,1),(vecino_p(1,0,0,0),1.46,.55,-14,2)]; llave((0,.4,2.4),190,'#ffd2a0',(-1.,-3.2,.3),1.5)
    def an(t):
        e=ci.an(t); ag.an(t); u=ss(.45,.75,t)
        for g,x,y,rz,f in V_: pon(g,x,y,sup(0),rz,cab=(4-24*u,0,8*sn(f)),oj=(.2,.2+.6*u),cej=(.2+.8*u,-.6*u),bo=(.2-.4*u,.75*u,.06)); animo(g,t,f*1.3); baja(g)
        K.va(t/d,((.12,-4.7,2.25),(.20,.5,2.42),32),((.12,-4.45,2.15),(.20,.5,2.50),32),(.2,.4,2.3),6,t=t,mano=.006); return .15+.2*e
    return an
@toma('R05')
def _(d):   # el vecino en la orilla: en el relámpago ya está en el agua
    ag=Lago(0,-2,460); palafito(.7,4.6,0,4.6,3.2,CASAS[1],sem=6); palafito(-5.4,8,18,4.,3.2,CASAS[3],sem=9); palafito(6.8,9,-16,4.,3.2,CASAS[4],sem=8); pasarela((-3.6,.5),(4.4,.5),1.7,sem=4,baranda=False); T0=d*.42; ci=Cielo([(T0,30,220,12,1.1)],8,20,1.05); K=Cam(); v=vecino_p(2,0,0,0); llave((0,.4,2.4),170,'#ffd2a0',(-1.,-3.2,.3),1.5)
    def futuro():
        w=vecino_p(2,0,0,0); w.root.location=(.30,-1.55,-.78); w.root.rotation_euler[2]=R(-8); w.cab.rotation_euler=(R(-12),0,R(10)); w.cejas(1.,-.8); w.boc(-.4,.9,.07); [w.mano(s,(s*.46,-.12,.66),(s,.2,-.2)) for s in(-1,1)]; r=random.Random(3); go=mat('GotR','#dfe6ff',.1,em=.3)
        for i in range(70): a=r.uniform(0,tau); q=r.uniform(.45,.95); esfera('Go',(.30+q*cs(a),-1.55+q*sn(a),r.uniform(.0,.75)*(1.3-q)),r.uniform(.007,.021),go,nu=8,nv=6)
        es=mat('EspR','#dfe8ff',.6,bump=.5,bumpe=20)
        for i in range(110): a=r.uniform(0,tau); k=r.gauss(.60,.055); esfera('Go',(.30+k*cs(a),-1.55+k*sn(a),.012),(r.uniform(.02,.065),r.uniform(.02,.065),r.uniform(.008,.024)),es,nu=10,nv=6)
        return w
    _,F=nuevo(futuro); _,N_=None,[o for o in v.root.children_recursive]
    def an(t):
        e=ci.an(t); ag.an(t); fu=T0+.02<=t<T0+.62; ver(F,fu); v.root.location=(0,0,0)
        q=t-T0-.62
        if fu: v.root.location=(0,0,-60)
        elif q<0: a=t*2.2; pon(v,.30,.02,sup(0),0,cab=(0,0,14*sn(a)),oj=(.4*sn(a),.2),cej=(.3,0),bo=(.8,0)); v.mano(-1,(-.40,-.08,.05)); v.mano(1,(.40,-.08,.05)); vida(v,t)
        else: u=ss(0,.55,q); pon(v,.30,.02+.62*u,sup(0)+.10*sn(math.pi*min(1,q/.3))*(q<.3),0,cab=(20*(1-ss(.5,.9,q)),0,0),oj=(0,-.8),cej=(1.,-.9),bo=(-.3,.7,.06)); v.mano(-1,(-.44,-.14,.30+.2*u)); v.mano(1,(.44,-.14,.30+.2*u))
        K.va(t/d,((.35,-5.3,1.85),(.32,.4,1.42),30),((.35,-5.0,1.75),(.32,.4,1.38),30.5),(.3,-.4,1.5),6,t=t,mano=.006); return .12+.15*e
    return an
def corr(x,y,rz,lx,ly=-2.30): c,s=cs(R(rz)),sn(R(rz)); return x+lx*c-ly*s,y+lx*s+ly*c
@toma('R06')
def _(d):   # el pueblo vivo; con el relámpago, vacío
    T0=max(.4,voz('R06')[1][0]-.10); ag=Lago(0,2,520,1.1); (_,A_)=nuevo(pueblo_lago,True,True,True); B=[]
    def lan(): B.extend(Lancha(ag,x,y,rz,i,sem=i) for i,(x,y,rz) in enumerate(((-.35,9.3,84),(.55,14.4,-82),(.1,20.4,94),(.0,26.6,88))))
    A_+=nuevo(lan)[1]; V_=[]
    def gen(): V_.extend((vecino_p(i,x,y,PISO+.01,rz),i) for i,x,y,rz in((1,*corr(-4.7,6.2,70,-1.2),50),(3,*corr(4.9,8.4,-74,.9),-55),(5,*corr(-5.0,12.6,80,-1.2),60)))
    A_+=nuevo(gen)[1]; (_,N_)=nuevo(pueblo_lago,False,False,False,False,False); dique(); r=random.Random(4); SI=[]
    def si(): SI.extend((silla(['#c8553f','#2f7f7a','#d99a2f','#3c6ea5','#8a5a9a'][i%5],None,(x,y,.02),(R(a),R(b),R(c)),1.2,i),i) for i,(x,y,a,b,c) in enumerate(SILLAS))
    N_+=nuevo(si)[1]; ci=Cielo([(T0,-8,190,5,1.12),(.05,64,330,3,.45)],-2,20,1.05); ci.r[1][2].location=(0,0,0); K=Cam(); g=luz(); llave((.6,-3.4,2.3),50,'#d8ceff',(-1.5,-3.,1.4))
    def an(t):
        e=ci.an(t); fu=t>=T0; ci.fijo=None
        if fu: ci.fijo=max(.62,ci.f(t)); e=ci.an(t)
        else: ci.fijo=None
        ver(A_,not fu); ver(N_,fu); ag.an(t); [b.an(t) for b in B]; [b.o.location.__setitem__(0,400) for b in B if fu]; [o.rotation_euler.__setitem__(0,R(SILLAS[i][2]+4*sn(t*1.6+i))) for o,i in SI]
        if not fu: [vida(v,t,i) for v,i in V_]; [v.parp(0) for v,i in V_ if False]
        u=ss(T0,T0+.35,t); pon(g,.62,-3.45,sup(0),172,cab=(-4-6*u,0,6-10*u)); vida(g,t); [g.mano(s,(s*(.40+.07*u),-.12+.07*u,.05+.57*u),(s,.2,-.1)) for s in(-1,1)]; cola_(g,t,1)
        K.va(t/d,((-.25,-8.9,3.15),(.10,14,2.75),28.5),((-.22,-8.1,3.10),(.10,14,2.75),29.5),(.6,-3.4,2.2),9,t=t,mano=.006); return .1
    return an
SILLAS=((-1.0,.6,70,10,40),(.0,2.4,88,-16,150),(-1.5,2.9,78,8,30),(1.5,4.6,96,-20,120),(-.35,7.6,70,30,200),(1.05,11.4,100,10,310),(-1.2,15.,84,-14,70),(-.75,4.6,60,40,260),(.35,9.4,104,-12,20),(-1.7,11.6,80,20,170))
# ------------------------------------------------ para qué sirven
@toma('R07')
def _(d):
    ag=Lago(0,14,520,lejos=9000); pueblo_lago(True,True,True,False,False); B=[Lancha(ag,x,y,rz,i,sem=i) for i,(x,y,rz) in enumerate(((-.35,9.3,84),(.55,14.4,-82),(.1,20.4,94),(.0,26.6,88)))]; w=Vaca(cencerro=False); ci=Cielo([(.35,-52,240,6,.9),(1.55,40,210,12,1.),(2.7,-8,260,8,.9)],4,14,1.1,claro=.08); K=Cam()
    def an(t):
        ci.an(t); ag.an(t); [b.an(t) for b in B]; x=-1.2+1.5*t/d; w.root.location=(x,2.7,-.80+ag.z(x,2.2)); w.root.rotation_euler[2]=R(80); w.cab.rotation_euler=(R(4*sn(t*4)),0,R(-30)); K.va(t/d,((2.3,-10.5,7.4),(-.1,16,1.6),25),((1.1,-9.3,6.3),(.0,16,1.9),26),(0,12,2),9,t=t); return .12
    return an
@toma('R08')
def _(d):   # Luz aburrida: relámpago tras relámpago
    ag=Lago(0,2,460); pueblo_lago(True,True,False,False,False); dique(); R_=[(.08+.31*i,(-44,30,-6,52,-26,14,-60)[i],220,(5,12,8,3,9,6,12)[i],.85) for i in range(7)]; ci=Cielo(R_,0,18,1.05); K=Cam(); g=luz(); llave((.1,-3.6,2.2),110,'#ffdcb8',(-1.2,-3.,.8),1.4)
    def an(t):
        ci.an(t); ag.an(t); u=ss(.7,1.3,t)*(1-ss(1.75,2.05,t)); pon(g,.12,-3.75,sup(0),2,cab=(-6*u,8,4),oj=(-.3+.6*sn(t*2.),.0),cej=(-.4,.1),bo=(-.1,1.3*u,.066)); vida(g,t); g.parp(.42+.58*u); cola_(g,t); g.mano(-1,(-.40,-.08,.05)); a=ss(.65,1.0,t)*(1-ss(1.8,2.1,t)); g.mano(1,V((.40,-.08,.05)).lerp(V((.22,-.43,.60)),a),(1,-.1,-.4))
        K.va(t/d,((.0,-7.9,2.45),(.12,6,3.05),36),((.05,-7.4,2.40),(.12,6,3.05),36),(.1,-3.7,2.2),6,t=t,mano=.005); return .15
    return an
def cana(p):
    g=vac('Cana',(0,0,0),p); tubo('CaV',[(0,.25,-.25),(0,-.6,.35),(0,-1.4,.95),(0,-1.95,1.15)],[.022,.018,.011,.005],madera('MadC','#a97a42'),g,nu=8); return g
@toma('R09')
def _(d):
    T0=d*.30; ag=Lago(0,-1,480); ci=Cielo([(T0,34,220,12,1.1)],10,18,1.05); [palafito(x,y,0,4.,3.,CASAS[i],sem=i+20,cosas=False) for i,(x,y) in enumerate(((-9,34),(-3.5,38),(3.,36),(9.5,33)))]; B=Lancha(ag,-.75,.2,-28,3,bancas=(-1.2,),sem=2); v=Muneco('Vec2','#6f4329','#15100f',pinta('CamPe','#4d7fa8',.9,.1,4,.4),None,'#5b4636',1.25,1.05,bigote,None,None,lambda q:sombrero(q,.92)); v.root.parent=B.o; ca=cana(v.tor); K=Cam(); llave((-.6,.0,1.2),150,'#ffd9b0',(-1.2,-3.,1.),1.4)
    def fut():
        O=[]
        for i,(x,y,z,a) in enumerate(((1.15,-1.2,.62,30),(1.75,-.5,.95,70),(1.45,.4,.55,10),(2.1,.9,.80,120),(.95,.9,1.05,60))): O.append((pez_(None,(x,y,z),(0,R(-35+20*i),R(a)),1.15,'#9fc3cf'),x,y,z,i))
        go=mat('GotR','#dfe6ff',.1,em=.3); r=random.Random(3); [esfera('Go',(x+r.gauss(0,.14),y+r.gauss(0,.14),r.uniform(0,z)),r.uniform(.010,.026),go,nu=8,nv=6) for x,y,z in((1.15,-1.2,.62),(1.75,-.5,.95),(1.45,.4,.55),(2.1,.9,.8),(.95,.9,1.05)) for _ in range(16)]; return O
    O,F=nuevo(fut)
    def an(t):
        e=ci.an(t); ag.an(t); B.an(t); fu=T0+.02<=t<T0+.70; ver(F,fu); q=t-T0-.35; u=ss(0,.45,q)
        for o,x,y,z,i in O: o.location[2]=z+.22*sn(math.pi*min(1,max(0,(t-T0)/.7)))
        pon(v,.15,0,-.040,mezcla((20,),(62,),u)[0],cab=(4,0,10*u),oj=(.5*u,-.3),cej=(.3+.7*u,-.3),bo=(.4+.6*u,.6*u,.07)); vida(v,t); H=V((.36,-.24,.30)); ca.location=H; ca.rotation_euler=(R(-14*sn(math.pi*ss(.55,1.15,q))),0,0); v.mano(1,H+V((.045,-.01,0))+V((0,.02,.0)),(1,.3,-.4)); v.mano(-1,(-.42,-.10,.06+.0*u)); K.va(t/d,((.45,-6.1,1.75),(.30,1.5,1.55),29),((.50,-5.7,1.65),(.40,1.5,1.45),29.5),(0,0,1.2),6,t=t,mano=.008); return .15+.1*e
    return an
def novia():
    g=Muneco('Vec1','#c98a5e','#3a221a',pinta('Vest','#f8f3ea',.8,.05,4,.3),None,'#e8dcd0',1.18,1.0,mono,pinta('Vest','#f8f3ea')); ve=mat('Velo','#ffffff',.7,alfa=.72); K,J=28,10; v=[]
    for j in range(J):
        for i in range(K): a=R(8+164*i/(K-1)); u=j/(J-1); r=.255+.150*min(1,u/.24)**.55+.05*u; v.append((r*cs(a),.045+r*.98*sn(a)+.02*sn(i*1.5)*u,.70-1.0*u))
    malla('Velo',v,rejilla(K,J,False),ve,g.cab); toro('Coro',(0,.03,.665),.27,.022,pinta('Vest','#f8f3ea'),g.cab,nu=36,nv=8); C=['#f0a7b5','#fff3dc','#e8647a']
    for i in range(9): a=R(180+22.5*i); esfera('Flo',(.275*cs(a),.03+.275*sn(a),.69),.045,pinta('FloN%d'%(i%3),C[i%3],.7),g.cab,nu=12,nv=8)
    q=vac('Ramo',(0,-.44,.16),g.tor); r=random.Random(2)
    for i in range(16): d=V((r.gauss(0,1),r.gauss(0,1),abs(r.gauss(0,1))+.2)).normalized(); esfera('Flo',d*.105+V((0,0,.08)),.052,pinta('FloN%d'%(i%3),C[i%3],.7),q,nu=12,nv=8)
    loft('Tal',[(-.16,.03,.03,0),(.06,.05,.05,0)],pinta('TalN','#5f8a4a',.7),q,14); return g
def novio():
    g=Muneco('Vec4','#b97a52','#2b1c18',pinta('Traj','#23283a',.8,.1,4,.3),None,'#17171c',1.25,1.0,pelo_corto); poly('Pech',[(-.085,.0),(.085,.0),(.06,.24),(-.06,.24)],.012,pinta('Cam_','#f8f3ea',.8),g.tor,(0,-.212,.15),(R(11),0,0),.003); [esfera('Pj',(s*.045,-.178,.405),(.045,.02,.030),pinta('Pajr','#c8402f',.6),g.tor,nu=14,nv=8) for s in(-1,1)]; return g
@toma('R10')
def _(d):
    T0=d*.36; ag=Lago(0,0,480); palafito(4.2,9.6,-40,4.2,3.2,CASAS[4],sem=6); palafito(-4.8,10.5,34,4.,3.2,CASAS[1],sem=7); [palafito(x,y,0,4.,3.,CASAS[i],sem=i+20,cosas=False) for i,(x,y) in enumerate(((-6,30),(2.,34),(8,31)))]; dique(); ci=Cielo([(T0,-20,210,9,1.1)],-6,18,1.05); g=novia(); K=Cam(); llave((-.4,-3.6,2.2),130,'#ffdcb8',(-1.2,-3.,.8),1.4)
    H={}
    def fut(): H['b']=Lancha(ag,1.25,3.4,80,1,bancas=(),sem=4); H['n']=novio(); H['n'].root.parent=H['b'].o
    _,F=nuevo(fut); llave((1.3,3.8,1.),150,'#d8ceff',(-.6,-3.,1.),1.2)
    def an(t):
        e=ci.an(t); ag.an(t); fu=T0+.02<=t<T0+.80; ver(F,fu); b,n=H['b'],H['n']; b.an(t,y=3.4+1.3*(t-T0),pr=4); b.o.location[0]+=0 if fu else 400; pon(n,.1,0,-.040,-70+0*t,cab=(4,0,14),oj=(-.3,-.2),cej=(1.,-.9),bo=(-.8,.5,.07)); n.mano(1,(.44,-.18,.55+.04*sn(t*14)),(1,.2,-.2)); n.mano(-1,(-.42,-.08,.06))
        q=t-T0-.80; u=ss(0,.3,q); pon(g,-.55,-3.55,sup(0),mezcla((14,),(-8,),u)[0],cab=(0,0,10-16*u),oj=(.3-.3*u,.1),cej=(.4-.9*u,-.3+1.7*u),bo=(1.-2.2*u,0,.07)); vida(g,t); [g.mano(s,(s*.10,-.40,.02),(s,.1,-.5)) for s in(-1,1)]; K.va(t/d,((.15,-8.0,3.05),(.12,1.5,1.72),33),((.10,-7.6,3.0),(.12,1.5,1.75),33.5),(-.4,-3.5,2.2),8,t=t,mano=.005); return .15+.1*e
    return an
def humo(p,c='#39353c',n=30):
    m=mat('Humo'+c,c,1.,bump=.6,bumpe=7); O=[(esfera('Hum',(0,0,-99),1,m,nu=16,nv=10),i/n) for i in range(n)]; r=random.Random(5); D_=[(r.gauss(0,.22),r.gauss(0,.12)) for _ in O]
    def an(t,on=True):
        for (o,f),(dx,dy) in zip(O,D_):
            u=(t*.8+f)%1; o.hide_render=not on; s=.06+.17*u; o.location=(p[0]+dx*u*1.4,p[1]+dy*u,p[2]+1.25*u); o.scale=(s,s,s*.9)
    return an
@toma('R11')
def _(d):
    T0=d*.52; ag=Lago(0,-2,360); palafito(.35,3.9,0,4.8,3.2,CASAS[5],sem=5,cosas=False); palafito(-5.6,7.6,18,4.,3.2,CASAS[3],sem=9); palafito(6.6,8,-16,4.,3.2,CASAS[2],sem=8); pasarela((-3.4,.05),(4.2,.05),1.7,sem=4,baranda=False); ci=Cielo([(T0,34,230,6,1.1)],10,22,1.05); K=Cam(); c=chela(); llave((0,.2,2.3),190,'#ffd2a0',(-1.,-3.2,.4),1.5); z=PISO
    x0,y0=.72,-.32; an_=tamb(None,(x0,y0,z),'#6b4a3a'); an_.scale=(1.05,1.05,.62); la=mat('Lata','#c9ced0',.35,metal=.8); olla=vac('Olla',(x0,y0,z+.535)); loft('Oll',suaviza([(0,.20,.20,0),(.02,.24,.24,0),(.16,.27,.27,0),(.27,.26,.26,0),(.30,.28,.28,0),(.29,.25,.25,0)],20),la,olla,36,tapa=False); cil('OlF',(0,0,.02),.21,.02,la,olla); arr=superel('Arroz',(0,0,.255),(.245,.245,.05),pinta('Arr','#f7f1df',.9,.05,14,.9),olla,2.2); [toro('OlA',(s*.30,0,.20),.05,.012,la,olla,(0,R(90),0),nu=18,nv=6) for s in(-1,1)]; punto((x0,y0-.05,z+.50),12,'#ff7a30',.05)
    h=humo((x0,y0,z+.85)); q=[]
    def fut(): superel('Arr2',(0,0,.262),(.247,.247,.062),mat('ArrQ','#1a1512',1.,bump=.8,bumpe=20),olla,2.2); r=random.Random(3); [esfera('Fue',(r.gauss(0,.13),r.gauss(0,.13),.30+r.uniform(0,.10)),(.04,.04,.09),mat('FueM','#ff8a2a',.5,em=9),olla,nu=10,nv=8) for _ in range(9)]
    _,F=nuevo(fut); cu=vac('Cuch',(0,0,0)); tubo('CuM',[(0,0,.0),(0,0,.40),(0,0,.74)],.014,madera('MadE','#c08548'),cu,nu=8); esfera('CuP',(0,0,-.03),(.045,.025,.055),madera('MadE','#c08548'),cu,nu=14,nv=8)
    def an(t):
        e=ci.an(t); ag.an(t); fu=T0+.02<=t<T0+.62; ver(F,fu); h(t,fu); arr.hide_render=fu; k=t-T0-.62; u=ss(0,.25,k); pon(c,-.42,.12,sup(0),24,cab=(12-8*u,0,16-10*u),oj=(.4-.3*u,-.7+.8*u),cej=(.2+.8*u,.0-.8*u),bo=(1.-1.4*u,1.0*u,.075)); vida(c,t)
        a=t*5; bpy.context.view_layer.update(); P0=V((x0-.02+.07*cs(a),y0+.05*sn(a),z+.535+.345)); W=c.tor.matrix_world@V((.40+.03*cs(a),-.44+.02*sn(a),.60)); cu.location=P0; cu.rotation_euler=(W-P0).to_track_quat('Z','Y').to_euler(); c.mano(1,c.tor.matrix_world.inverted()@W+V((0,.02,-.03)),(1,.2,-.3)); c.mano(-1,V((-.52,-.10,.06)).lerp(V((-.46,-.24,.56)),u),(-1,.2,-.2)); K.va(t/d,((.10,-4.95,2.25),(.12,.6,2.18),33),((.12,-4.6,2.20),(.14,.6,2.16),33.5),(-.2,0,2.2),6,t=t,mano=.005); return .15+.1*e
    return an
# ------------------------------------------------ nadie le cree
@toma('R12')
def _(d):
    ag=Lago(0,-2,360); palafito(1.05,5.9,0,4.4,3.2,CASAS[1],sem=5); palafito(-5.4,9.5,18,4.,3.2,CASAS[0],sem=7); pasarela((-5.2,1.85),(5.4,1.85),2.2,sem=4,baranda=False); ci=Cielo([(-.1,44,300,11,.5)],12,16,1.05); g=luz(); V_=[(vecino_p(1,0,0,0),.42,2.02),(vecino_p(5,0,0,0),1.35,2.08),(vecino_p(3,0,0,0),2.35,1.98)]; K=Cam(); llave((-.4,1.4,2.4),120,'#ffd2a0',(-1.,-2.8,.3),1.4)
    def an(t):
        ci.an(t); ag.an(t); u=ss(.1,.7,t); pon(g,-.42,1.25,sup(0),6,cab=(4+10*u,0,-4),oj=(0,.1-.6*u),cej=(.5,-1.),bo=(-1.*u,0,.06)); vida(g,t); cola_(g,t); baja(g)
        for i,(v,x,y) in enumerate(V_): anda(v,x,y,x+.85*(d+.6),y,t+i*.13,sup(0),d+.6,1.9); v.boc(-.4,0); v.cejas(-.3,.4)
        K.va(t/d,((-.10,-3.2,2.15),(.10,2.,2.22),33),((-.18,-2.7,2.12),(.0,2.,2.18),34),(-.4,1.2,2.2),5,t=t,mano=.005); return .15
    return an
def muelle_vaca(n=360):
    ag=Lago(0,-3,n,.8); palafito(1.05,5.9,0,4.4,3.2,CASAS[1],sem=5); palafito(-5.4,9.5,18,4.,3.2,CASAS[0],sem=7); palafito(7.2,10.5,-16,4.,3.2,CASAS[2],sem=8); pasarela((-3.2,1.85),(4.4,1.85),1.7,sem=4,baranda=False); return ag
def faroluz(g,t,al=1.):
    g.mano(-1,(-.46,-.24,.52+.02*sn(t*6)),(-1,.3,-.3))
@toma('R13')
def _(d):   # se ven solo unos cuernos contra la luz
    ag=muelle_vaca(); ci=Cielo([(.45,30,300,9,.9),(1.35,-20,300,11,1.)],14,15,1.05); v=Vaca(); g=luz(); fa=farol_(g.tor,(-.475,-.40,.40),60); K=Cam(); llave((-.2,1.4,2.5),70,'#ffd2a0',(-1.4,-2.6,.1),1.2); osc=mat('Silu','#05060c',.9)
    for o in v.root.children_recursive:
        if o.type=='MESH': o.data.materials[0]=osc
    def an(t):
        ci.an(t); ag.an(t); q=1-ss(0,1.6,t); v.root.location=(.42,-1.95+.0*t,-1.34+.30*ss(.1,1.4,t)+ag.z(.4,-2)); v.root.rotation_euler[2]=R(180); v.cab.rotation_euler=(R(3*sn(t*2)),0,R(5*sn(t*1.3))); u=ss(.25,.55,t)
        pon(g,-.25-.10*u,1.45+.12*u,sup(0),4,cab=(16+2*sn(t*20)*u,0,8),oj=(.35,-.9),cej=(.4+.7*u,-.9),bo=(-.2,(1.2+.2*sn(t*9))*u,.115)); bocota(g,(.80+.12*sn(t*9))*u+.02,.085); vida(g,t,0,0); cola_(g,t,1.6); fz=.52+.02*sn(t*6); g.mano(-1,(-.46,-.24,fz),(-1,.3,-.3)); fa.location=(-.475,-.40,fz-.12); g.mano(1,V((.40,-.10,.08)).lerp(V((.33,-.44,.30)),u),(1,.1,-.4))
        K.va(t/d,((.26,-4.9,.98),(.02,1.5,1.50),33),((.18,-4.5,.98),(-.02,1.5,1.52),35),(-.2,1.4,2.),4.5,t=t,mano=.012*u+.004); return .15
    return an
@toma('R14')
def _(d):
    ag=muelle_vaca(420); ci=Cielo([(-.05,52,300,11,.8)],14,15,1.1); v=Vaca(); g=luz(); fa=farol_(g.tor,(-.475,-.40,.40),60); p,c=papa(),chela(); K=Cam(); llave((.3,-2.6,.4),75,'#ffe2c4',(-.9,-2.4,1.2),1.); llave((.4,1.6,2.5),210,'#ffd2a0',(-.4,-3.4,.2),1.6)
    def an(t):
        ci.an(t); ag.an(t); z=ag.z(.3,-2.4); v.root.location=(.30,-2.35,-.80+z); v.root.rotation_euler[2]=R(-10); v.cab.rotation_euler=(R(-2+2*sn(t*2)),0,R(8)); v.mira(-.1,0)
        pon(g,-.98,1.55,sup(0),14,cab=(18,0,14),oj=(.35,-.9),cej=(1.1,-.9),bo=(-.2,1.0*(1-ss(.4,.9,t))+.25,.07)); vida(g,t,2); cola_(g,t); g.mano(1,(.42,-.36,.08)); g.mano(-1,(-.46,-.24,.52),(-1,.3,-.3)); fa.location=(-.475,-.40,.40)
        pon(p,.62,2.0,sup(0),-4,cab=(16,0,6-20*ss(.5,.9,t)),oj=(-.2,-.8),cej=(-.5,.5),bo=(-.6,0)); jarras(p); vida(p,t,1); pon(c,1.98,2.05,sup(0),-16,cab=(14,0,4),oj=(-.5,-.7),cej=(-.4,.2),bo=(-.7,0)); vida(c,t,3); baja(c)
        K.va(t/d,((-.10,-6.8,1.25),(.20,1.5,1.62),29),((-.08,-6.4,1.22),(.20,1.5,1.58),29.5),(.3,-1.2,1.),8,t=t); return .15
    return an
@toma('R15')
def _(d):
    ag=Lago(0,0,460,.9,estelas=[(-.2,0,180,4)]); [palafito(x,y,rz,4.,3.,CASAS[i],sem=i+20) for i,(x,y,rz) in enumerate(((-5.5,13,12),(-.4,14.5,0),(4.8,13,-12)))]; ci=Cielo([(.35,-30,260,8,.6)],-4,16,1.05); v=Vaca(); K=Cam(); llave((0,0,.4),110,'#ffe2c4',(-.9,-2.8,1.4),1.2)
    def an(t):
        ci.an(t); ag.an(t,(1.0,0)); v.root.location=(.35-.35*t,.55,-.80+.05*sn(t*5)); v.root.rotation_euler[2]=R(-78); v.cab.rotation_euler=(R(-4+4*sn(t*5+.6)),0,R(34)); v.mira(.0,.1); K.va(t/d,((.10,-4.6,1.05),(.0,1.2,.92),31),((-.05,-4.4,1.0),(-.1,1.2,.90),32),(-.1,-.1,.5),5,t=t,mano=.004); return .15
    return an
# ------------------------------------------------ lo que vio
def vacio(cz=(-3,20),luz_=True,ray=((-.0,-8,190,5,1.12),),dia=False):
    ag=Lago(0,2,520,1.2,**(dict(col=('#2a4d70','#7f94b4'),bru='#edc0bd',Lb=420) if dia else {})); pueblo_lago(False,False,False); dique(); SI=[(silla(['#c8553f','#2f7f7a','#d99a2f','#3c6ea5','#8a5a9a'][i%5],None,(x,y,.02),(R(a),R(b),R(c)),1.2,i),i) for i,(x,y,a,b,c) in enumerate(SILLAS)]; ci=None if dia else Cielo(ray,*cz,1.0,.15,k1=2.4)
    def an(t):
        ag.an(t)
        for o,i in SI: x,y,a,b,c=SILLAS[i]; o.location=(x,y,.02+ag.z(x,y)); o.rotation_euler=(R(a+4*sn(t*1.6+i)),R(b+4*sn(t*1.2+2*i)),R(c+3*t))
        if ci: ci.fijo=max(.70,ci.f(t)); return ci.an(t)
    return an
@toma('R16')
def _(d):
    m=vacio(); g=luz(); K=Cam(); llave((.6,-3.4,2.3),60,'#d8ceff',(-1.5,-3.,1.4))
    def an(t): m(t); pon(g,.34,-3.45,sup(0),176,cab=(-4,0,6+8*sn(t*1.2))); vida(g,t); [g.mano(s,(s*.47,-.05,.62),(s,.2,-.1)) for s in(-1,1)]; cola_(g,t,.8); K.va(t/d,((-.30,-7.8,3.05),(-.05,12,1.9),30),((-.35,-7.0,2.95),(-.05,12,1.85),30.5),(.3,-3.,2),9,t=t,mano=.008); return .1
    return an
@toma('R17')
def _(d):
    m=vacio(); K=Cam()
    def an(t): m(t); K.va(t/d,((.25,1.2,1.7),(.15,20,2.5),27),((.15,5.4,1.75),(.15,24,3.0),28),(.1,14,2),9,t=t,mano=.01); return .1
    return an
@toma('R18')
def _(d):
    ag=Lago(0,2,360); [palafito(x,y,0,4.,3.,CASAS[i],sem=i+20,luz=False) for i,(x,y) in enumerate(((-4.6,8),(.2,9),(5,8)))]; dique(); ci=Cielo([(.0,-20,200,9,1.1)],-6,20,1.05); g=luz(); K=Cam(); llave((.1,-3.6,2.3),150,'#e6dcff',(-.9,-3.,1.),1.4)
    def an(t): ci.an(t); ag.an(t); pon(g,.1,-3.7,sup(0),0,cab=(-8+2*sn(t*37),2*sn(t*31),0),oj=(0,.3),cej=(1.1,-1.),bo=(-.2,1.5,.150)); bocota(g,.94+.06*sn(t*31)); vida(g,t,0,0); cola_(g,t*2,1.4); [g.mano(s,(s*.47,-.05,.62),(s,.2,-.1)) for s in(-1,1)]; K.va(t/d,((.1,-6.6,2.35),(.1,0,2.40),42),((.1,-5.6,2.35),(.1,0,2.42),42),(.1,-3.7,2.2),5,t=t,mano=.03); return .2
    return an
@toma('R19')
def _(d):
    ag=Lago(0,-2,320); palafito(.0,4.62,0,4.8,3.2,CASAS[4],sem=2,abierta=True,cosas=True,baranda=False); pasarela((-3.4,.30),(4.2,.30),2.0,sem=4,baranda=False); ci=Cielo([(-.6,44,300,11,.4)],12,22,1.05); p,c,v=papa(),chela(),vecino_p(4,0,0,0); K=Cam(); llave((0,.3,2.4),190,'#ffd2a0',(-1.,-3.2,.4),1.5)
    def an(t):
        ci.an(t); ag.an(t); w=hb('R19',t); pon(p,-.30,.20,sup(0),4,cab=(6,0,4),oj=(.1,-.3),cej=(.2,-.2),bo=(-.3,w*1.15,.075)); vida(p,t); p.parp(.45); p.mano(-1,(-.42,-.10,.05)); a=8*sn(t*10); p.mano(1,(.455,-.10,.62+.02*sn(t*10)),(1,.3,-.2))
        pon(c,1.12,.62,sup(0),-10,cab=(6,0,8),oj=(-.2,-.4),cej=(-.3,.4),bo=(-.8,0)); vida(c,t,2); c.parp(.4); jarras(c); pon(v,-1.45,.72,sup(0),14,cab=(8,0,-6),oj=(.2,-.4),cej=(-.2,.2),bo=(-.5,0)); vida(v,t,4); v.parp(.5); baja(v); K.va(t/d,((.0,-4.5,2.30),(-.02,.8,2.42),33),((-.02,-4.3,2.30),(-.04,.8,2.42),34),(-.3,.2,2.4),6,t=t,mano=.004); return .15
    return an
@toma('R20')
def _(d):   # se apagan las casas, una por una
    ag=Lago(0,2,480); dique(); H=[]
    for i,(x,y,rz,w,c) in enumerate([(-4.7,6.2,70,3.9,1),(-5.0,12.6,80,4.2,3),(4.9,8.4,-74,4.1,2),(5.2,15.2,-82,3.9,5),(-4.6,19.2,72,3.8,0),(-3.6,35.6,22,3.8,2),(4.8,36.6,-24,4.,5),(1.2,43,0,4.2,1)]): _,O=nuevo(palafito,x,y,rz,w,3.2,CASAS[c],sem=i+2); H.append(([o for o in O if o.type=='LIGHT' or o.name.startswith('Foco')],[o for o in O if o.name.startswith('LzV')],(.35,.62,.50,.80,.95,1.05,1.12,1.2)[i]*min(1,d/2.0)))
    campanario(.2,33.5); ci=Cielo([(d*.80,30,260,6,.35)],10,14,.85); g=luz(); osc=mat('OscP','#0a0c18',.4); K=Cam(); llave((.4,-3.4,2.2),55,'#aab4ff',(-1.5,-3.,1.4))
    def an(t):
        ci.an(t); ag.an(t)
        for L_,W_,t0 in H:
            ver(L_,t<t0)
            for o in W_: o.data.materials[0]=mat('LuzP') if t<t0 else osc
        u=ss(1.0,1.5,t); pon(g,.45,-3.5,sup(0),mezcla((170,),(150,),u)[0],cab=(4+12*u,0,0)); vida(g,t); cola_(g,t,.6); baja(g); K.va(t/d,((-.2,-8.8,3.1),(.1,12,2.75),29),((-.2,-8.3,3.0),(.1,12,2.7),29.5),(.4,-3.4,2.2),9,t=t); return .1
    return an
@toma('R21')
def _(d):
    ag=Lago(0,2,460); [palafito(x,y,rz,w,3.2,CASAS[c],sem=i+2,luz=False) for i,(x,y,rz,w,c) in enumerate([(-4.7,6.2,70,3.9,1),(4.9,8.4,-74,4.1,2),(-5.6,14,60,3.9,3),(5.8,16,-70,3.9,5)])]; dique(); campanario(-.25,8.6); ci=Cielo([(d*.58,22,220,12,.9)],6,20,1.0); g=luz(); K=Cam(); llave((.5,-3.4,2.2),80,'#cfd0ff',(-1.5,-3.,1.4)); llave((-.25,8.4,4.6),160,'#ffcf8a',(-1.,-3.,.4),1.)
    def an(t): ci.an(t); ag.an(t); u=ss(.4,1.1,t); pon(g,.62,-3.6,sup(0),mezcla((20,),(158,),u)[0],cab=(4-14*u,0,-8*u),oj=(-.2,.2),cej=(.0,.7),bo=(-.2,0)); vida(g,t); cola_(g,t); baja(g); K.va(t/d,((-.10,-8.0,2.6),(.15,6,3.1),33),((-.0,-7.5,2.7),(.10,6,3.6),33),(-.2,8.4,4.5) if t>1.2 else (.8,-3.5,2.2),7,t=t); return .15
    return an
@toma('R22')
def _(d):   # arriba en la torre, con la campana
    ag=Lago(0,30,300); [palafito(x,y,rz,4.,3.2,CASAS[i%7],sem=i+2,luz=False) for i,(x,y,rz) in enumerate(((-6,14,30),(-1.5,18,0),(4,16,-20),(9,20,-30),(-11,22,30)))]; ci=Cielo([(d*.70,24,230,6,1.)],6,16,1.0); z=6.; L_=Lote(); [L_.caja((0,-1.6+.17*i,z-.03),(4.4,.155,.05)) for i in range(20)]; L_.sale('CnD',tablas_m('#8d7a66',1.),.006); L_=Lote(); [L_.barra((s*1.45,y,z-4),(s*1.45,y,z+2.6),.085,10) for s in(-1,1) for y in(-1.3,1.55)]; [L_.barra((-1.45,1.55,z+q),(1.45,1.55,z+q),.045,8) for q in(.45,.85)]; L_.barra((-1.6,.12,z+2.05),(1.6,.12,z+2.05),.085,10); L_.barra((-1.45,-1.3,z+2.05),(-1.45,1.55,z+2.05),.07,8); L_.barra((1.45,-1.3,z+2.05),(1.45,1.55,z+2.05),.07,8); L_.sale('CnP',palo_m(),0,True); bl('Fij',(0,.12,z-2),(.1,.1,.1),palo_m()); q=vac('Osc_',(-.30,.12,z+1.90)); campana(q,(0,0,-1.20),1.0); g=luz(); K=Cam(); llave((.2,.2,z+.9),190,'#ffd2a0',(-.9,-3.,.7),1.4); T0=d*.40
    def an(t):
        ci.an(t); ag.an(t); e=t-T0; a=ss(T0-.22,T0,t)*(1-ss(T0+.12,T0+.4,t)); q.rotation_euler[1]=R(-9*sn(e*5.2)*math.exp(-e*.7)) if e>0 else 0; pon(g,.86,.10,z+.008,-14,cab=(0,0,22-26*ss(T0+.35,T0+.7,t)),oj=(.3-.3*ss(T0+.35,T0+.7,t),.1),cej=(.3,.7),bo=(1.1,.2,.075)); vida(g,t); cola_(g,t); g.mano(1,(.42,-.10,.06)); g.mano(-1,V((-.42,-.14,.12)).lerp(V((-.47,-.24,.36)),a),(-1,.3,-.3)); K.va(t/d,((.25,-4.7,z+1.15),(.16,.6,z+1.02),34),((.25,-4.35,z+1.10),(.18,.6,z+1.02),34.5),(.4,.1,z+.9),6,t=t,mano=.005); return .15
    return an
