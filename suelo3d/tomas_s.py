"""Las 59 tomas de El suelo. tomas_s.py 1,2,3 carpeta ancho alto muestras paso|fracciones(0.1,0.9)"""
from mundo_s import *
import json
from shapely.geometry import Point,LineString,Polygon
TI={int(k):v for k,v in json.load(open(AQ+'/tiempos_s.json')).items()}
du=lambda n:TI[n]['D']
pal=lambda n,i,d=.5:TI[n]['W'][i][0] if len(TI[n]['W'])>i else d
A_=.545                                   # alto del asiento del sofá
ABRE=(1,1)
EX['mast']=dict(EX['alivio'],mw=.050,mh=.024,mc=.25,jaw=.06,ls=.5)
CHU=lambda a,b:[x for j in range(12) if a+.26*j<b for x in((a+.26*j,'mast'),(a+.26*j+.13,'alivio'))]
def conb(m,t,e='calma',a='lados',b=(.42,-.34,.22),br_=True,rot=(-4,8,0),**k):
    """Mateo con el burrito en la mano derecha de la pantalla"""
    b=PM[b] if isinstance(b,str) else b; d=list(k.pop('dedos',(None,None))); pa=list(k.pop('palma',(None,None))); d[1]=(.10,.10,1); pa[1]=(0,1,0); m.pon(t,e,a,b,dedos=d,palma=pa,**k)
    b=m.mano[1]
    if br_: m.bu=burrito(m.T,(b[0]+.035,b[1]+.150,b[2]+.115),rot,1.25)
    return m
def sentado(z=0.): return dict(pies=((-.12,-.40,.20),(.12,-.38,.23)),rod=((-.12,-.42,.80),(.12,-.42,.80)))
ZS=.72                                     # cuánto baja el actor para quedar sentado
def paso(t,v=2.6,al=1.,la=.34):
    """piernas de quien corre: pies y rodillas"""
    P=[];Q=[]
    for i,k in enumerate((-1,1)): h=t*v*tau+(0 if i==0 else math.pi); u=max(0,math.sin(h)); P.append((k*.13,-.06-la*math.cos(h)*(1 if math.cos(h)>0 else .8),.40*al*u)); Q.append((k*.14,-.14-.28*al*u,.44+.30*al*u))
    return dict(pies=tuple(P),rod=tuple(Q)),.07*abs(math.cos(t*v*tau))
def manota(p,w=.03):
    """brazo gris que sale de la niebla y agarra hacia -Y"""
    q=vac(p); C1=mat('#8f9097','#74757e',1.6,ru=.95,amb=.12,bump=.9); C2=mat('#a6a7ad','#85868e',2.2,ru=.95,amb=.12,bump=.9); tubo([(.3,14,.9),(.2,5,.75),(.05,2,.62),(0,.50,.52)],[.50,.46,.40,.34],C1,q,w,n=22); bola((0,.25,.52),(.42,.36,.34),C2,q,w,n=24)
    for i in range(4): x=(i-1.5)*.20; tubo([(x,.05,.62),(x*1.05,-.26,.60),(x*1.05,-.40,.34),(x,-.33,.14)],[.13,.12,.11,.09],C2,q,w*.8,n=12)
    tubo([(-.38,.15,.45),(-.50,-.10,.30),(-.36,-.26,.16)],[.12,.11,.09],C2,q,w*.8,n=12); return q
def polvo(p,q,d=.5,g=2.4,a=0.):
    """nubecita que se abre y se encoge"""
    if not 0<q<d: p.scale=(0,0,0); return
    e=1+g*sal(0,d*.8,q); h=(1-sua(d*.2,d,q)); p.scale=(e,e,1+.4*q/d)
    for o in p.children:
        if 'e0' not in o: o['e0']=list(o.scale)
        o.scale=[x*h/k+1e-4 for x,k in zip(o['e0'],(e,e,1+.4*q/d))]
def gente(L,e=None,negro=False,**k):
    """vecinos quietos sobre muebles: L=[(i,x,y,z,giro,expresión,pose izq,pose der)]"""
    o=[]
    for i,x,y,z,g,ex,a,b in L: v=Actor(vecino(i,negro),None,(x,y,z),(0,0,g)); v.pon(1.,ex,a,b,**k); v.z=z; o.append(v)
    return o
def brinca(V_,t,h=.12,v=2.2):
    for i,q in enumerate(V_): q.v.location[2]=q.z+h*abs(math.sin(t*v*math.pi+i*1.3))
def cama_carro(p):
    q=vac(p); carro(vac(q),'#57b38c',rojo=False); b=vac(q,(0,.1,1.38)); M_=mat('#8a5a3c','#744a30',5,ru=.6,amb=.13); caja((0,0,.16),(1.35,2.3,.20),M_,b,.03,.018); caja((0,0,.34),(1.26,2.2,.22),mat('#f4f1ea',ru=.9,amb=.2),b,.08,.016); caja((0,1.16,.55),(1.42,.12,1.05),M_,b,.05,.018); caja((0,.86,.62),(.95,.24,.42),mat('#ffffff',ru=.9,amb=.25),b,.11,.016,rot=(-14,0,0))
    c=mat('#4b6fd6',ru=.9,amb=.15); caja((0,-.42,.55),(1.40,1.50,.34),c,b,.13,.018); b2=vac(b); caja((0,.27,.78),(1.34,.20,.58),c,b2,.09,.018); caja((0,.20,1.055),(1.30,.16,.09),mat('#e9eefc',ru=.9,amb=.22),b2,.04,.014); return q,b
def en_cama(m,t,e,dy=0.,**k):
    m.pon(t,e,(.26,-.36,.62),(.26,-.36,.62),pies=((-.10,-.95,.40),(.10,-.95,.40)),rod=((-.10,-.5,.62),(.10,-.5,.62)),dedos=((0,-.25,-1),(0,-.25,-1)),**k)
def rayos(p,n=14,r=2.2,c='#ffe27a'):
    q=vac(p); m=mat(c,em=1.15,nie=False)
    for i in range(n): a=tau*i/n; d=.10; lamina([(.12*math.cos(a),.12*math.sin(a)),(r*math.cos(a-d),r*math.sin(a-d)),(r*math.cos(a+d),r*math.sin(a+d))],m,q,.004,0)
    return q
def muro_hiedra(y=0.,w=.02,ancho=7.4,al=5.):
    caja((0,y+.35,al/2),(ancho,.5,al),mat('#3c6d2c','#2f5a24',2.4,ru=1,amb=.12,bump=1.),None,.05,w); g=np.random.default_rng(5); h=[mat(c,ru=.6,amb=.14) for c in('#4f9a3a','#67b34a','#3c7d31')]; V_=[[],[],[]];F_=[[],[],[]]
    for i in range(900):
        x,z=g.uniform(-ancho/2,ancho/2),g.uniform(0,al); r=g.uniform(.11,.19); M=Euler3(g); k=i%3; L=[(0,-r),(r*.75,-r*.15),(r*.9,r*.55),(r*.3,r*.45),(0,r),(-r*.3,r*.45),(-r*.9,r*.55),(-r*.75,-r*.15)]; b=len(V_[k]); V_[k]+=[tuple(M@V((a,0,c))+V((x,y+.06-.06*g.random(),z))) for a,c in L]; F_[k].append(tuple(range(b,b+8)))
    for k in range(3): obj(V_[k],F_[k],h[k],None,0,False)
def Euler3(g): return Matrix.Rotation(g.uniform(-.7,.7),3,'X')@Matrix.Rotation(g.uniform(-.9,.9),3,'Z')@Matrix.Rotation(g.uniform(-.8,.8),3,'Y')
def hojas(L,n,c1,c2,sem=3,r=(.09,.15)):
    """tapa de hojas sobre el letrero, dentro del rectángulo c1-c2 (x,z)"""
    g=np.random.default_rng(sem); h=[mat(c,ru=.6,amb=.14) for c in('#4f9a3a','#67b34a','#3c7d31')]; q=vac(L); caja(((c1[0]+c2[0])/2,-.062,(c1[1]+c2[1])/2),(c2[0]-c1[0]+.04,.012,c2[1]-c1[1]+.04),h[2],q,0) if n>20 else None
    for i in range(n): x,z=g.uniform(c1[0],c2[0]),g.uniform(c1[1],c2[1]); s=g.uniform(*r); lamina([(0,-s),(s*.75,-s*.15),(s*.9,s*.55),(s*.3,s*.45),(0,s),(-s*.3,s*.45),(-s*.9,s*.55),(-s*.75,-s*.15)],h[i%3],vac(q,(x,-.10-.05*g.random(),z),(g.uniform(-22,22),g.uniform(-60,60),g.uniform(-22,22))),.010,.008)
    return q
# ============================================================ 1 a 13: el mundo
@toma(1)
def _():
    lugar('dia'); lu((0,-1,0)); c=Cam(); muebles(8,4.2,3); s1=vac(None,(.10,2.6,0),(0,0,-6)); sofa(s1,'#3f8fc9',1.7); s2=vac(None,(0,-.55,0),(0,0,4)); sofa(s2,'#d9473c',1.6); m=Actor(persona); D_=du(1); g=gente([(0,-1.9,4.3,.5,10,'feliz','arriba','lados'),(2,1.9,6.4,.5,-12,'asombro','lados','lados')])
    def f(t):
        brinca(g,t); k=min(1,max(0,(t+.16)/.72)); T=.56; z=A_+1.15*4*k*(1-k); y=lp(2.5,-.66,k); b=reb(T,t,8,6); s2.scale=(1+.05*b,1,1-.14*b); ai=0<k<1
        m.en((lp(.10,0,k),y,z-.06*b),(0,0,-4*(1-k)),(1+.06*b,1,1-.10*b)); conb(m,t,[(0,'feliz'),(.62,'galan')],'flota' if ai else 'abierto',(.52,-.20,.52) if ai else (.44,-.32,.26),alza=.5*ai,abre=(1,0),cab=(-6*b,0,3),pies=((-.30,-.34,.24),(.28,.12,.12)) if ai else ((-.17,-.03,0),(.17,.0,0)),rod=((-.26,-.36,.58),(.20,-.18,.46)) if ai else None)
        c.pon(lp((.15,-3.45,.30),(.05,-3.0,.62),sua(.35,D_,t)),lp((0,0,1.75),(0,-.6,1.50),sua(0,.65,t)),27,-2,.05*(t>.56)*(t<.8),t)
    return f
LG=[(0,-1.0,1.2,A_,6,'feliz','arriba','lados'),(1,1.15,3.4,A_,-10,'sonrie','lados','saluda'),(2,-1.5,6.0,A_,12,'feliz','lados','arriba'),(3,1.45,8.6,A_,-8,'calma','cintura','cintura'),(4,-.9,11.4,A_,10,'feliz','arriba','arriba'),(5,1.2,14.2,A_,-10,'sonrie','lados','lados'),(1,-1.6,17.,A_,8,'feliz','arriba','lados'),(0,1.5,20.,A_,-6,'feliz','lados','arriba')]
def calle_llena(L=LG):
    for i,(k,x,y,z,g,*_) in enumerate(L): sofa(vac(None,(x,y+.10,0),(0,0,g)),CO[i%7],1.5); silla(vac(None,(-x*1.55,y+.9,0),(0,0,-g*2)),CO[(i+3)%7]) if i%2 else mesa(vac(None,(-x*1.5,y+1.,0),(0,0,-g)),'#8a5a3c',1.0)
@toma(2)
def _():
    lugar('dia'); lu((0,-.4,0),z=2); c=Cam(); calle_llena(); g=gente(LG); D_=du(2); tr=vac(None,(0,24,0)); trampolin(tr)
    def f(t): brinca(g,t,.16); k=sal(0,1.15,t); c.pon(lp((0,-2.6,1.0),(0,-4.6,6.9),k),lp((0,6,1.6),(0,7.5,.6),k),lp(27,25,k),-5*(1-k),0,t)
    return f
@toma(3)
def _():
    lugar('dia',arb=False); lu((0,-.6,1.4),z=1.6,f=1.2); c=Cam(); r=vac(None,(0,.5,0)); ropero(r); Z=2.205; V_=[(0,-.82,'sonrie',1.),(4,.0,'feliz',.72),(1,.82,'calma',1.)]; A=[Actor(vecino(i),None,(x,.30,Z-ZS*s),(0,0,-8*x),s,se=i*.4) for i,x,e,s in V_]; to=vac(None); caja((0,0,0),(.17,.05,.17),mat('#d99a4e','#b97832',6,ru=.9,amb=.2),to,.02,.010); muebles(5,4.5,7); D_=du(3)
    def f(t):
        k=min(1,max(0,(t-.15)/.75)); to.location=lp((-.60,-.10,Z+.60),(.0,-.06,Z+.70),k)+V((0,-.05,.75*4*k*(1-k))); to.rotation_euler=(0,R(500*k),0)
        for j,(q,(i,x,e,s)) in enumerate(zip(A,V_)):
            w_=.12*math.sin(t*5+j); kw=sentado(); kw['pies']=((-.12,-.40+w_,.20),(.12,-.38-w_,.23)); kw['rod']=((-.12,-.42,.80),(.12,-.42,.80))
            if j==0: q.pon(t,[(0,'calma'),(.25,'sonrie')],'cintura',kf([(0,(.36,-.34,.30)),(.16,(.40,-.30,.52)),(.5,(.36,-.34,.20))],t),mira=(1.,.6 if t<.5 else 0),cab=(0,0,12),**kw)
            if j==1: q.pon(t,[(0,'feliz'),(.92,'aprieta')] if t<.95 else [(0,'feliz')],'arriba' if t<.9 else 'lados','arriba' if t<.9 else 'lados',abre=ABRE,mira=(0,1.) if t<.9 else (0,0),cab=(-16*(t<.9),0,0),**kw)
            if j==2: q.pon(t,'calma','cintura',lp((.33,-.36,.20),(.14,-.40,.42),sua(.4,.7,t)*(1-sua(1.1,1.3,t))),taza_='b',humo=False,cab=(-6*sua(.4,.7,t),0,0),**kw)
        if k>=1: to.location=(0,-.10,Z-.02+.575*.72+.20*.72); to.scale=(.7,)*3
        c.pon(lp((-1.3,-3.9,2.3),(.9,-3.7,2.75),sua(-.3,D_+.2,t)),lp((-.1,.2,2.55),(.05,.2,2.75),t/D_),27,2,0,t)
    return f
@toma(4)
def _():
    lugar('dia'); lu((0,-.3,0)); c=Cam(); muebles(6,4.,9); D_=du(4); X=[-3.0+.78*i for i in range(9)]; n_=mat('#fff6e2',amb=.25); k_=mat('#c62b22',amb=.25)
    for i,x in enumerate(X):
        s=vac(None,(x,0,0),(0,0,4*(-1)**i)); silla(s,CO[i%7]); caja((0,-.262,.33),(.26,.02,.22),n_,s,.01,.008); texto(str(i+1),(0,-.275,.33),.20,k_,s)
    m=Actor(vecino(2),se=.4); N=5; L_=.38
    def f(t):
        u=t/L_; i=min(N,int(u)); k=min(1,u-i) if i<N else 0; k=max(0,min(1,(k-.18)/.64)); x=lp(X[1+i],X[min(8,2+i)],k); z=.50+.42*4*k*(1-k); ai=0<k<1; m.en((x,-.02,z),(0,0,24)); m.pon(t,[(0,'decidido'),(1.,'feliz')],(.22,-.06,.98),(.22,-.06,.98),dedos=((0,-.3,1),(0,-.3,1)),pies=((-.14,-.20,.14),(.18,.10,.06)) if ai else ((-.10,0,0),(.10,-.02,0)),cab=(0,0,6)); s=vac(m.T,(0,-.02,1.52),(180,0,180)); silla(s,'#e78ab0')
        c.pon((x*.9-.35,-3.9,1.15+.15*t),(x*.95+.12,0,1.42),27,-2,.03,t)
    return f
@toma(5)
def _():
    lugar('dia'); lu((0,-.5,0),z=1.5); c=Cam(); tr=vac(None,(0,0,0)); trampolin(tr); m=Actor(papa); D_=du(5); muebles(6,4.,11); J=.30
    def f(t):
        if t<J: z=.53-.16*math.sin(math.pi*t/J); ai=0
        else: z=.53+7.*(1-math.exp(-(t-J)*1.7)); ai=1
        tr.scale=(1,1,1-.10*math.sin(math.pi*min(1,t/J))); s=.12*(1-ai)*math.sin(math.pi*min(1,t/J)); g=t*2
        m.en((0,0,z),(0,8*math.sin(t*3),-10+25*t),(1+s,1,1-s)); m.pon(t,[(0,'aprieta'),(J,'feliz')],'arriba' if ai else 'lados','arriba' if ai else 'lados',abre=ABRE,pies=((-.26,-.10,.30),(.26,-.10,.30)) if ai else ((-.14,0,0),(.14,0,0)),rod=((-.24,-.34,.52),(.24,-.34,.52)) if ai else ((-.22,-.22,.36),(.22,-.22,.36)),H=.80-.16*(1-ai)*math.sin(math.pi*min(1,t/J)),C=1.24-.16*(1-ai)*math.sin(math.pi*min(1,t/J)))
        c.pon((.35,-3.0,.22),(0,0,z+1.0+.2*ai*min(1,t-J)),lp(27,62,sua(J+.1,D_,t)),5,.03,t)
    return f
def ventana(n,tono='dia'):
    lugar(tono,casas=False,arb=False,far=False); lu((0,-1.6,2.),z=1.8); c=Cam(); casita(vac(None),'#8cc3dc','#4b6b93',al=3.9); casita(vac(None,(6.2,0,0)),'#f2d27a','#a4583f',al=3.5); casita(vac(None,(-6.2,0,0)),'#e58a7a','#7a4a52',al=3.6); m=Actor(papa); D_=du(n); f_=mat('#7a4a2c',amb=.15); [caja((x,-.28,1.78),(1.2,.34,.22),f_,None,.02,.015) for x in(-1.55,1.55)]; g=np.random.default_rng(3); [bola((x+g.uniform(-.5,.5),-.30+g.uniform(-.08,.08),1.97+g.uniform(0,.12)),g.uniform(.07,.11),mat(('#e0463c','#f6c832','#e78ab0','#5fa045')[i%4],amb=.2),None,.008,n=10) for x in(-1.55,1.55) for i in range(12)]
    def f(t):
        ap=D_*.50; z=2.15-15.5*(t-ap)**2; m.en((.15,-1.55,z),(0,6*math.sin(t*6),8-16*t/D_)); m.pon(t,[(0,'feliz'),(ap-.1,'sonrie')] if n==6 else [(0,'harto')],'lados' if n==6 else 'cintura',(.50+.10*math.sin(t*22),-.08,.76) if n==6 else 'cintura',abre=(0,1),pies=((-.24,-.14,.24),(.24,-.10,.20)),rod=((-.24,-.34,.50),(.24,-.34,.50)))
        c.pon((.25,-5.4,3.3),(.15,0,3.35),27,0,0,t)
    return f
TOMAS[6]=lambda:ventana(6); TOMAS[54]=lambda:ventana(54)
@toma(7)
def _():
    lugar('dia',far=False); lu((0,0,0),z=.7,f=.8); c=Cam(); a=vac(None); aspiradora(a,.012); p=vac(a,(0,0,.115)); pe=perro(p,.013,1.05); D_=du(7); co=mat('#d8362f',ru=.5,amb=.2); q=vac(pe,(0,-.165,.30)); lamina([(-.030,.03),(.030,.03),(.020,-.01),(-.020,-.01)],co,q,.03,.007); lamina([(-.020,-.012),(.020,-.012),(.042,-.17),(0,-.215),(-.042,-.17)],co,vac(q,(0,-.012,0),(6,0,0)),.02,.007)
    for i in range(9): (silla if i%3 else mesa)(vac(None,(-5+1.5*i,1.5+.5*(i%2),0),(0,0,i*31)),CO[i%7])
    [silla(vac(None,(x,-1.25,0),(0,0,20)),c_) for x,c_ in((-1.9,'#f0b13a'),(1.55,'#57b38c'))]; ol=polvareda(5,(0,0,0),.12,3,'#e8e4da',(.03,.06),a); ol.location=(0,.34,.03)
    def f(t): x=-1.5+2.9*t/D_; a.location=(x,0,.012*abs(math.sin(t*26))); a.rotation_euler=(0,R(2*math.sin(t*13)),R(38)); pe.rotation_euler=(R(-3+2*math.sin(t*9)),0,0); c.pon((x+.25,-2.0,.44),(x+.02,0,.52),27,0,.012,t)
    return f
@toma(8)
def _():
    lugar('dia'); lu((0,0,0)); c=Cam(); muebles(5,4.6,5); sofa(vac(None,(-.62,2.35,0),(0,0,8)),'#3f8fc9',1.3); sofa(vac(None,(.92,2.9,0),(0,0,-10)),'#f0b13a',1.3); g=gente([(3,-.55,2.2,A_,6,'grito','toca','toca'),(4,.85,2.75,A_,-8,'panico','cabeza','cabeza')],abre=ABRE); s=vac(None); sandwich(s,s=1.); D_=du(8)
    def f(t): k=t/D_; s.location=(0,0,1.95-1.35*k-.35*k*k); s.rotation_euler=(R(20+70*k),R(-15+60*k),R(40*k)); brinca(g,t,.05); c.pon(lp((.1,-2.0,1.15),(.05,-1.75,.75),k),(0,.3,lp(1.72,.80,k)),27,4,0,t)
    return f
@toma(9)
def _():
    lugar('anoche'); lu((0,-.5,0),'anoche',1.2,1.3); area((0,-3,5),(0,0,1),260,'#cdd3ff',3); c=Cam(); sofa(vac(None,(-1.20,.55,0),(0,0,16)),'#4a4560',1.5); sofa(vac(None,(1.20,.55,0),(0,0,-16)),'#4a4560',1.5); sofa(vac(None,(0,2.0,0)),'#5a4a5e',1.5); g=gente([(0,-1.50,.35,A_,26,'pena','pecho','pecho'),(2,-.84,.55,A_,20,'llora','pecho','cara'),(5,0,1.85,A_,0,'llora','pecho','pecho')],negro=True,cab=(16,0,0)); mesa(vac(None,(0,-.35,0)),'#3d2c28',.95); cj=vac(None,(0,-.38,.735)); caja((0,0,.06),(.66,.52,.10),mat('#f4f1ea',amb=.25),cj,.02,.012); sandwich(cj,(0,0,.15),.85,rot=(28,0,8)); [bola((.40*math.cos(a),.30*math.sin(a)-.0,.06),.055,mat(q,amb=.25),cj,.008,n=10) for a,q in zip(np.linspace(0,tau,11)[:-1],('#ffffff','#e78ab0')*5)]; m=Actor(vecino(1,True),None,(1.02,.42,A_),(0,0,-20),se=.3); D_=du(9); O=mat('#f0c24a',ru=.2,brillo=1.,amb=.2,cap=.5)
    def f(t):
        q=.05*math.sin(t*9); m.pon(t,'aprieta',(.10,-.50,.55+q),(.08,-.62,.57+q),cab=(-8+40*q,0,0)); v=vac(m.T,(0,-.30,.545),(-8+60*q,0,0)); tubo([(0,0,0),(0,-.60,0)],.022,O,v,.009,n=10); b=vac(v,(0,-.60,0),(90,0,0)); torre([(0,.024,.024),(.10,.05,.05),(.18,.125,.125),(.19,.13,.13)],O,b,.010,ex=2)
        for j,w_ in enumerate(g): w_.v.rotation_euler[1]=.05*math.sin(t*4+j)
        c.pon(lp((-.5,-3.7,4.5),(.2,-3.3,3.9),t/D_),(0,.45,1.25),28,-3+6*t/D_,0,t)
    return f
@toma(10)
def _():
    lugar('bruma'); lu((0,0,0),'bruma',.5,.8); c=Cam(); s=vac(None); sandwich(s,(0,0,.06),1.15); h=manota(None,.02); h.scale=(.85,)*3; D_=du(10); T0=.55; T1=.95; p=polvareda(16,(0,.1,0),.7,4,'#b9b6b0',(.05,.14)); muebles(5,3.4,6)
    def f(t):
        k=max(0,t-T1); y=k*2.5+10*k*k; z=kf([(0,1.9),(T0-.18,1.5),(T0,0)],t,ent); h.location=(0,y+.24,z+.10*reb(T0,t,7,7)); h.rotation_euler=(R(-14*(z/1.9)),0,R(1.5*math.sin(t*20)*(k>0))); s.location=(0,y,.05*max(0,reb(T0,t,8,6))); s.scale=(1.1,1.1,1-.25*sua(T0-.03,T0+.03,t)); q=max(0,t-T0); polvo(p,q,.7)
        yc=-2.3+max(0,y*.55-.1); c.pon((.12,yc,.62),(0,y+.3,.52),27,3*math.sin(t*3),.05*(t>T0),t)
    return f
def noche_cama(x=0.,y=0.,g=0.):
    w=lugar('noche'); c=Cam(); q=vac(None,(x,y,0),(0,0,g)); _,b=cama_carro(q); m=Actor(persona,b,(0,.60,-.22),se=.3); return w,c,q,b,m
@toma(11)
def _():
    w,c,q,b,m=noche_cama(); lu((0,-.4,1.4),'noche',1.,.7); D_=du(11)
    def f(t): en_cama(m,t,[(0,'susto'),(.45,'helado')],mira=(1.3*math.sin(t*7),.1),alza=.2+.3*t,cab=(4,0,3*math.sin(t*30)*.3)); k=sua(0,D_,t); c.pon(lp((.25,-4.0,2.5),(.05,-1.15,2.72),k),lp((0,.3,2.45),(0,.5,2.64),k),27,-3*k,.01,t)
    return f
def negro_(k=.74):
    n='neg%.2f'%k
    if n not in G.m:
        m=D.materials.new('Neg'); G.m[n]=m; m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); a=N.new('ShaderNodeBsdfTransparent'); b=N.new('ShaderNodeEmission'); b.inputs[0].default_value=(.004,.006,.02,1); x=N.new('ShaderNodeMixShader'); x.inputs[0].default_value=k; K.new(a.outputs[0],x.inputs[1]); K.new(b.outputs[0],x.inputs[2]); K.new(x.outputs[0],o.inputs[0])
    return G.m[n]
@toma(12)
def _():
    from shapely.ops import unary_union as un
    lugar('noche',casas=False,far=False,arb=False); c=Cam(); casita(vac(None,(0,2.2,0)),'#c9a9dc','#5f5384',al=5.2); [casita(vac(None,(s*6.2,2.6,0)),'#8cc3dc','#4b6b93',al=4.4) for s in(-1,1)]; q=vac(None,(-.1,-1.6,0),(0,0,14)); _,b=cama_carro(q); m=Actor(persona,b,(0,.60,-.22),se=.3); lu((-.1,-1.9,1.4),'noche',1.,.7); D_=du(12)
    P=un([Point(0,1.7).buffer(1.15),Point(0,.7).buffer(1.0),Point(-.1,3.05).buffer(.66),Polygon([(-.9,3.3),(.8,3.3),(.6,3.5),(.35,3.85),(-.45,3.85),(-.75,3.5)]),LineString([(.7,2.0),(1.6,2.9),(1.80,4.1)]).buffer(.30),Polygon([(.9,3.7),(3.0,4.1),(2.85,4.85),(.75,4.45)]),LineString([(-.5,.6),(-.6,-.6)]).buffer(.42),LineString([(.5,.6),(.6,-.6)]).buffer(.42)]).buffer(.05); P=max(P.geoms,key=lambda q:q.area) if hasattr(P,'geoms') else P; so=vac(None); o=lamina(P,negro_(),so,.004,0); o.visible_shadow=False
    def f(t): x=-5.2+9.6*t/D_; so.location=(x,2.02,.25+.06*abs(math.sin(t*7))); so.scale=(1.15,1,1.12); en_cama(m,t,[(0,'helado'),(.8,'panico')],mira=(max(-1.3,min(1.3,x/2)),.9),cab=(-4,0,max(-22,min(22,x*7)))); c.pon((.25,-7.6,2.1),(.0,0,2.75),27,0,.04*(abs(t-.1)<.12 or abs(t-.75)<.12),t)
    return f
def letrero_tapado(p,**k):
    L=vac(p,**k); letrero(L); h=hojas(L,150,(-.74,.66),(.74,1.42)); hiedra([(-.86,-.10,.05),(-.90,-.12,.8),(-.88,-.12,1.5),(-.90,-.12,1.9)],2,34,L,s=1.3); hiedra([(.92,-.06,.05),(.90,-.10,.7),(.90,-.10,1.5),(.90,-.10,1.9)],5,26,L,s=1.3); return L,h
@toma(13)
def _():
    lugar('noche'); lu((0,0,0),'noche',1.6,1.1); c=Cam(); letrero_tapado(None); D_=du(13); muebles(6,3.4,4)
    def f(t): k=sua(0,D_,t); c.pon(lp((-.9,-4.3,.9),(.0,-2.30,1.66),k),lp((0,0,1.45),(0,0,1.64),k),27,lp(7,0,k),.01,t)
    return f
# ============================================================ 14 a 30: el error
def trono():
    for j,(x,n,dy) in enumerate(((-1.02,1,.05),(-.51,3,0),(0,4,-.05),(.51,3,0),(1.02,2,.05))):
        for i in range(n): silla(vac(None,(x,dy-.035*i,.50*i),(0,0,0)),CO[(i*2+j)%7])
@toma(14)
def _():
    lugar('dia'); lu((0,-.4,1.),z=1.6,f=1.1); c=Cam(); trono(); m=Actor(pickett,None,(0,-.15,2.0),s_=.92,se=.2); D_=du(14); muebles(5,4.,8); pr=vac(None,(0,-.48,.98),(-8,0,0)); precio(pr,'$10')
    def f(t): m.pon(t,[(0,'serio'),(.55,'galan')],'cintura',kf([(0,(.33,-.36,.20)),(.4,(.33,-.36,.20)),(.6,(.44,-.34,.52))],t),cab=(-4,0,0),abre=(0,1),mira=(0,-.5),dedos=(None,(.1,-.1,1))); c.pon(lp((-.9,-3.9,.55),(.5,-3.6,.75),sua(-.2,D_+.2,t)),(0,-.1,2.05),27,lp(6,-3,t/D_),0,t)
    return f
@toma(15)
def _():
    lugar('dia'); lu((0,-.2,.3),z=1.5,f=.9); c=Cam(); mesa(vac(None,(-.48,.1,0)),'#9b6a48',.95); a=vac(None,(-.46,0,.735),(0,0,24)); pe=perro(a,.014,1.25); silla(vac(None,(.48,.1,0)),'#8b62c9'); m=Actor(pickett,None,(.46,.05,.50),(0,0,-14),s_=.78,se=.4); D_=du(15); muebles(5,3.6,12); b=vac(None); billete(b,(0,0,0),s=.8); T0=.45; q=vac(None,(-.55,.85,1.95),(0,0,4)); precio(q,'$10'); tubo([(-.55,.90,0),(-.55,.90,1.6)],.035,mat('#7a5236',amb=.12),None,.012,n=8)
    def f(t):
        k=sua(.30,.62,t); m.pon(t,[(0,'serio'),(.65,'sonrie')],lp((.30,-.42,.10),(.20,-.34,.28),sua(.62,.9,t)),'cintura',mira=(-.9,-.7),cab=(4,0,-10),abre=(1,0),dedos=((-.6,-.5,.1),None),palma=((0,-.2,1),None)); pe.rotation_euler=(R(8*math.sin(math.pi*k)),0,0)
        bpy.context.view_layer.update(); u_=sua(.62,.9,t); h=m.T.matrix_world@lp(V((-.34,-.48,.19)),V((-.24,-.40,.37)),u_); b.location=lp((-.38,-.34,1.24),h,k); b.rotation_euler=(R(-10),R(8+360*k),R(20)); c.pon(lp((-.05,-2.9,1.45),(.05,-2.35,1.5),sua(0,D_,t)),(.02,0,1.52),27,-3,0,t)
    return f
def cartera_(n,tono,otra=False):
    lugar(tono); sofa(vac(None,(0,.10,0),(0,0,3)),'#d9473c',1.6); lu((0,-.1,A_),tono,z=1.4); c=Cam(); m=Actor(persona,None,(0,0,A_),se=.2); po,al=polilla(None); D_=du(n); muebles(6,3.2,2)
    if otra: q=vac(None,(1.05,1.25,1.9),(0,0,-12)); precio(q,'$50'); tubo([(1.05,1.30,0),(1.05,1.30,1.55)],.035,mat('#7a5236',amb=.12),None,.012,n=8)
    def f(t):
        T0=.28; ab=sua(.08,T0,t); m.pon(t,[(0,'calma'),(T0+.1,'pena')] if not otra else [(0,'serio'),(.5,'cansado')],(.17,-.40,.10),(.17,-.40,.10),dedos=((.35,-.25,.8),(-.35,-.25,.8)),palma=((0,0,1),(0,0,1)),mira=(0,-.95) if t<T0+.15 else (.5*math.sin(t*9),.6),cab=(10 if t<T0+.15 else -4,0,0),alza=.0); v=vac(m.T,(0,-.47,.225)); w_=cartera(v); k=max(0,t-T0); po.location=(-.30*min(1,k*3)+.08*math.sin(t*8)*min(1,k*3),-.50-.12*k,A_+.80+.30+1.05*k); po.scale=(1.25,)*3 if k>0 else (0,0,0); po.rotation_euler=(R(-20),0,R(20*math.sin(t*6)))
        for s,h in zip((-1,1),al): h.rotation_euler=(0,R(s*55*math.sin(t*34)),0)
        c.pon(lp((.06,-2.15,A_+1.02),(0,-1.85,A_+1.14),sua(0,D_,t)),(0,0,A_+1.24),27,0,0,t)
    return f
TOMAS[16]=lambda:cartera_(16,'dia'); TOMAS[30]=lambda:cartera_(30,'bruma',True)
@toma(17)
def _():
    lugar('dia'); sofa(vac(None,(0,.10,0)),'#d9473c',1.6); lu((0,-.1,A_),z=1.6); c=Cam(); m=Actor(persona,None,(0,0,A_),se=.6); r=vac(None,(.30,.75,A_+1.86)); rayos(r,14,3.); D_=du(17); g=np.random.default_rng(2); ch=[bola((0,0,0),.018,luzm('#fff2b0',2.5),None,0,n=8) for _ in range(9)]; ph=g.uniform(0,tau,9); ra=g.uniform(.22,.42,9)
    def f(t):
        r.rotation_euler[1]=t*.9; k=sal(0,.35,t); conb(m,t,'asombro','lados',lp((.40,-.34,.30),(.29,-.24,.79),k),mira=(.7,1.1),cab=(-14,0,8),abre=(1,0)); z=A_+.80+.79+.18
        for i,o in enumerate(ch): a=ph[i]+t*2; o.location=(.30+ra[i]*math.cos(a),-.25,z+ra[i]*math.sin(a)); o.scale=(1+math.sin(t*18+i),)*3
        c.pon(lp((.10,-2.6,A_+1.1),(.20,-1.75,A_+1.35),sal(0,D_,t)),lp((.10,0,A_+1.45),(.20,0,A_+1.66),sal(0,D_,t)),27,lp(-4,3,t/D_),0,t)
    return f
@toma(18)
def _():
    lugar('dia'); sofa(vac(None,(0,.10,0),(0,0,-3)),'#d9473c',1.6); lu((0,-.1,A_),z=1.2); c=Cam(); m=Actor(persona,None,(0,0,A_),se=.1); b=vac(None); burrito(b,s=1.3); D_=du(18); muebles(6,3.2,2); T0=.18
    def f(t):
        k=min(1,max(0,(t-T0)/(D_-T0-.14))); z=lp(A_+1.80,.10,k**1.5); b.location=(.30-.08*k,-.62-.10*k,z+.10*abs(reb(D_-.14,t,9,6))); b.rotation_euler=(R(30*k),R(20+430*k),0); m.pon(t,[(0,'feliz'),(T0,'panico'),(.7,'grito')],lp((.40,-.20,.50),(.22,-.50,.42),sua(.2,.5,t)),lp((.26,-.30,.92),(.20,-.52,.34),sua(.18,.5,t)),abre=ABRE,mira=(.3,1.1-2.4*k),cab=(-10+26*k,0,4),alza=.8*(t>T0),inc=14*k)
        zc=lp(A_+1.45,.50,sua(.15,D_-.1,t)); c.pon((.35,-3.0,zc),(.10,0,lp(A_+1.35,.72,sua(.15,D_-.1,t))),27,lp(0,6,k),0,t)
    return f
@toma(19)
def _():
    lugar('dia'); sofa(vac(None,(0,1.5,0)),'#d9473c',1.6); lu((0,-.4,0),z=1.2); c=Cam(); m=Actor(persona,None,se=.1); b=vac(None,(.22,-1.75,.09),(0,90,30)); burrito(b,s=1.2); D_=du(19); muebles(5,4.2,2)
    def f(t): k=min(1,t/.62); k=k**1.25; y=lp(1.25,-.55,k); z=lp(A_,-.12,k)+.75*4*k*(1-k); m.en((0,y,z)); m.pon(t,'grito' if t<.1 else [(0,'panico')],(.30,-.52,.50),(.26,-.54,.46),abre=ABRE,dedos=((0,-.8,.3),(0,-.8,.3)),habla=True,inc=lp(4,42,k),cab=(-lp(4,38,k),0,0),alza=.9,pies=((-.18,.30,.24),(.18,.44,.34)),rod=((-.15,.0,.48),(.15,.08,.48))); c.pon((.0,-3.0,.30),(.02,0,lp(1.35,.80,k)),26,-5,.03*(k>=1),t)
    return f
CG=[(0,-1.55,3.0,A_,14,'helado','lados','lados'),(4,1.55,3.5,A_,-14,'helado','cabeza','cabeza'),(3,-1.5,6.2,A_,10,'helado','lados','lados'),(2,1.5,6.9,A_,-10,'helado','cara','cara'),(5,-1.4,9.6,A_,8,'helado','lados','lados')]
def testigos(L=CG):
    for i,(k,x,y,z,g,*_) in enumerate(L): sofa(vac(None,(x,y+.10,0),(0,0,g)),CO[(i*2+1)%7],1.5)
    return gente(L,abre=ABRE)
@toma(20)
def _():
    lugar('dia'); testigos(); lu((0,0,0),z=.5,f=.9); c=Cam(); m=Actor(persona,se=.1); D_=du(20); T0=.20; p=polvareda(14,(0,-.05,0),.35,4,'#cfcac0',(.03,.08))
    def f(t): z=.75*(1-ent(0,T0,t)); b=reb(T0,t,8,7); m.en((0,0,z),None,(1+.04*b,1,1-.06*b)); m.pon(t,'helado','lados','lados',abre=ABRE); q=max(0,t-T0); polvo(p,q,.6,3.); k=sua(T0,D_,t); c.pon(lp((.30,-1.10,.24),(.20,-.90,.18),k),lp((0,.1,.27),(0,.1,.25),k),25,-3,.05*(t>T0)*(t<T0+.2),t)
    return f
@toma(21)
def _():
    lugar('dia'); testigos(); lu((0,0,0),z=1.2); c=Cam(); m=Actor(persona,se=.1); D_=du(21); sofa(vac(None,(.0,2.1,0),(0,0,4)),'#f0b13a',1.5)
    def f(t): s=sua(.58,.72,t); m.pon(t,[(0,'reojo'),(.55,'duda')],lp((.36,-.05,0),(.50,-.28,.34),s),lp((.36,-.05,0),(.50,-.28,.34),s),abre=ABRE,mira=(-1.2 if t<.28 else 1.2 if t<.55 else 0,0),cab=(0,0,-22 if t<.28 else 22 if t<.55 else 0),dedos=((-.8,-.3,.3),(.8,-.3,.3)) if s>.5 else None,palma=((0,-.3,1),(0,-.3,1)) if s>.5 else None,C=1.24+.03*s); c.pon(lp((.5,-5.6,1.9),(.3,-5.0,1.7),t/D_),(0,0,1.2),27,0,0,t)
    return f
def mastica(n):
    w=lugar('dia' if n==22 else 'bruma'); (testigos() if n==22 else muebles(5,4.,3)); lu((0,0,0),'dia' if n==22 else 'bruma',z=1.5); c=Cam(); m=Actor(persona,se=.1); D_=du(n)
    if n==23: of=mat('#3a3f4c',ru=.4,amb=.05); oo=[bola(o.location,.24,of,None,.02,n=18) for o in w['fo']]; [setattr(o,'scale',(1.3,)*3) for o in w['fo']]; P0=[tuple(o.location) for o in w['fo']]
    def f(t):
        if n==22: k=sua(.10,.34,t)*(1-sua(.50,.70,t)); q=t>.42; e=[(0,'feliz'),(.40,'aprieta')]+CHU(.60,2)
        else: k=0; q=True; e=[(0,'alivio')]+CHU(.02,2)
        j=.5+.5*math.sin(t*19); conb(m,t,e,'lados' if n==22 else 'cintura',lp((.38,-.34,.26),(.07,-.50,.22),k),cab=(6*k+(3*j if q and k<.2 else 0),0,0),H=.80,rot=lp((-4,8,0),(-30,-20,0),k)); G.S.camera=G.S.camera
        if n==23:
            i=int(max(0,(t-.06))/(D_/4.6)); 
            for a,(o,z) in enumerate(zip(w['fo'],oo)): on=(3-a//2)>=i+0 and not (3-a//2)<i; on=(3-a//2)<4-i; o.location=P0[a] if on else (0,0,-50); z.location=P0[a] if not on else (0,0,-50)
            c.pon(lp((.10,-3.1,1.55),(.05,-2.7,1.6),t/D_),(0,0,1.78),27,0,0,t)
        else: c.pon(lp((-.10,-2.25,1.38),(.02,-1.8,1.46),sua(0,D_,t)),(0,0,1.45),27,-2,0,t)
    return f
TOMAS[22]=lambda:mastica(22); TOMAS[23]=lambda:mastica(23)
BRM=(((-2.0,-.8,2.6),(-1.85,-2.0,2.9)),((2.05,-.3,3.6),(1.35,-.9,5.0)))       # llana en alto
BRQ=(((-2.0,-.3,2.1),(-1.9,-.7,1.35)),((1.98,-.3,3.2),(1.42,-.8,4.85)))        # quieto, con duda
def monst(p=(0,0,0),e='furia',s=1.15,g=0.,br=None,ll=(-10,-20,0)): v=vac(None,p,(0,0,g),s); monstruo(v,br or (BRM if e=='furia' else BRQ),e,ll=ll); return v
def anda(v,y,t,x=0.,f=1.9,a=1.): q=t*f*math.pi; v.location=(x+.18*a*math.sin(q),y,.20*a*abs(math.sin(q))); v.rotation_euler=(R(4*a),R(5*a*math.sin(q)),R(4*a*math.cos(q)))
@toma(24)
def _():
    lugar('bruma'); lu((-.5,-.6,0),'bruma',1.5); area((0,1.,6.),(0,6,3),500,'#e8eefc',3); c=Cam(); M=monst(e='furia'); m=Actor(persona,None,(-.62,-.4,0),(0,0,10),se=.1); D_=du(24); p=polvareda(26,(0,0,0),2.2,8,'#a9a7a4',(.12,.34)); muebles(4,3.2,3,2.9)
    def f(t): y=lp(19,6.3,sal(0,D_,t)**.9); anda(M,y,t,.55,1.5); p.location=(.55,y-1.3,0); p.scale=(1,1,.6+.5*abs(math.sin(t*9))); conb(m,t,[(0,'alivio'),(.45,'reojo'),(1.0,'helado')],'lados',(.38,-.34,.24),mira=(0,0) if t<.45 else (1.3,.3),cab=(0,0,0 if t<.5 else 16),alza=max(0,min(1,(t-.9)*2))); k=sua(0,D_,t); c.pon(lp((0,-2.6,1.45),(.15,-4.4,1.0),k),lp((-.05,0,1.75),(.12,0,1.98),k),27,lp(0,-5,k),.06*(t%.53<.14)*(t>.3),t)
    return f
@toma(25)
def _():
    lugar('bruma'); lu((.3,-.2,0),'bruma',1.2); c=Cam(); sofa(vac(None,(1.15,.25,0),(0,0,-6)),'#3f8fc9',1.7); ll=vac(None); llana(vac(ll,(0,0,.40),(0,0,-90)),1.9,.03); m=Actor(persona,se=.1); su=vac(None); caja((0,0,0),(.27,.15,.035),mat('#2c1c14',amb=.12),su,.012,.01); D_=du(25); T0=.52; muebles(5,3.2,5,2.9); p=polvareda(16,(-1.3,0,0),.5,4,'#b9b6b0',(.05,.14)); es=escombro(9,(-1.3,0,0),.35,5,(.04,.09))
    E0=[V(o.location) for o in es]; g=np.random.default_rng(3); VE_=[V((g.uniform(-2.,1.5),g.uniform(-1.5,.5),g.uniform(2.,4.))) for _ in es]
    def f(t):
        k=min(1,t/.66); x=lp(-1.35,1.12,k); z=.95*4*k*(1-k)+A_*k; ai=k<1; b=reb(.66,t,8,6); m.en((x,.10 if k<1 else .12,z-.05*b),(0,-18*math.sin(math.pi*k),16*(1-k)),(1+.05*b,1,1-.08*b)); conb(m,t,[(0,'panico'),(.3,'grito'),(.72,'panico'),(.95,'asombro')],'flota',(.50,-.20,.46),alza=.9,abre=(1,0),pies=((-.52,.02,.34),(-.26,-.12,.20)) if ai else ((-.16,0,0),(.16,-.02,0)),rod=((-.34,-.10,.56),(-.05,-.22,.50)) if ai else None,mira=(-1.,-.8))
        zl=kf([(0,3.4),(T0,.20)],t,ent)+.10*abs(reb(T0,t,9,7)); ll.location=(-1.36,.10,zl); ll.rotation_euler=(0,R(-4),0); q=max(0,t-T0); su.location=(-.95+.9*q,-.35-.9*q,.35+2.6*q-4.9*q*q*.7) if q>0 else (0,0,-9); su.rotation_euler=(R(400*q),R(260*q),0); polvo(p,q,.8,2.)
        for o,a,v in zip(es,E0,VE_): o.location=a+v*q-V((0,0,5.5*q*q)) if q>0 else (0,0,-9); o.location[2]=max(.03,o.location[2]) if q>0 else -9
        c.pon(lp((-.45,-4.5,.85),(.25,-3.9,1.0),sua(0,D_,t)),lp((-.45,0,1.35),(.30,0,1.45),sua(.2,1.0,t)),27,-5,.13*(T0<t<T0+.25),t)
    return f
@toma(26)
def _():
    lugar('bruma'); lu((0,0,0),'bruma',1.2); c=Cam(); v=vac(None); sillabarbero(v); m=Actor(gary,v,(0,-.10,.57-ZS),se=.2); h=vac(None,s=1.45); manota(h,.03); D_=du(26); muebles(6,3.,5,2.9); p=polvareda(12,(0,0,0),.6,4,'#b9b6b0',(.06,.16))
    def f(t): k=max(0,t-.16); y=1.6*k+11.5*k*k; v.location=(0,y,.02*abs(math.sin(t*40))); v.rotation_euler=(0,R(3*math.sin(t*23)),R(4*math.sin(t*17))); h.location=(0,y+1.02,.55); h.rotation_euler=(0,0,R(2*math.sin(t*20))); p.location=(0,y+1.5,0); kw=sentado(); m.pon(t,[(0,'feliz'),(.5,'sonrie')],'lados',(.50+.12*math.sin(t*20),-.08,.76),abre=(0,1),cab=(0,0,6*math.sin(t*6)),**kw); c.pon((.1,-3.3+.22*y,1.25),(0,y*.8,1.18),27,2,.05,t)
    return f
@toma(27)
def _():
    lugar('bruma'); lu((0,0,0),'bruma',1.2); c=Cam(); silla(vac(None,(0,.1,0)),'#f0b13a'); m=Actor(cliente,None,(0,-.03,.50-ZS),se=.2); D_=du(27); me=vac(None); tubo([(0,0,-.05),(.02,0,0),(-.01,0,.06)],[.02,.03,.008],mat('#c46a2a',amb=.14),me,.008,n=10); muebles(5,3.,7)
    def f(t): k=max(0,t-.15); m.pon(t,'helado','lados','lados',mira=(-1.1 if .35<t<.62 else 1.1 if .62<=t<.9 else 0,-.1),br=(((-.30,-.12,.10),(-.20,-.34,.02)),((.30,-.12,.10),(.20,-.34,.02))),**sentado()); me.location=(-.22+.05*math.sin(t*9),-.55,1.9-1.5*k); me.rotation_euler=(0,R(200*k),0); c.pon((0,-2.9,1.28),(0,0,1.18),27,0,0,t)
    return f
def pick2(n):
    lugar('bruma'); lu((0,-.3,1.2),'bruma',z=1.7,f=1.2); c=Cam(); trono(); m=Actor(pickett,None,(0,-.17,2.0),(0,0,0),se=.2) if n==28 else Actor(pickett,None,(.34,.35,1.30),(0,0,-6),se=.2); D_=du(n); muebles(4,4.,8)
    if n==29:
        pr=vac(None,(-.20,-.95,2.02)); s=vac(pr); precio(s,'$10'); s2=vac(pr,(0,0,0),(180,0,0)); precio(vac(s2),'$50'); tubo([(-.20,-.92,0),(-.20,-.92,1.60)],.03,mat('#7a5236',amb=.12),None,.012,n=8)
    def f(t):
        if n==28:
            p=pal(28,4,1.2); m.pon(t,[(0,'furia' if 'furia' in EX else 'decidido'),(p,'serio')] if 0 else [(0,'decidido'),(p,'galan')],'cintura',kf([(0,(.36,-.30,.40)),(.14,(.34,-.52,.20)),(p-.12,(.34,-.52,.20)),(p+.1,(.50,-.30,.52))],t),habla=True,inc=8,cab=(6,0,4*math.sin(t*9)),mira=(0,-.5),dedos=(None,(0,-1,-.3) if t<p else (.2,-.1,1)),pies=((-.12,-.03,0),(.12,-.03,0))); c.pon(lp((-.55,-3.0,1.35),(-.30,-2.35,1.9),sua(0,D_,t)),(.02,-.1,3.1),27,lp(-9,-5,t/D_),.02,t)
        else:
            T0=.10; k=sal(T0,T0+.34,t); b=reb(T0+.34,t,8,5); pr.rotation_euler=(R(-180*k-9*b),0,0); pr.scale=(1+.10*max(0,b),)*3; m.pon(t,[(0,'decidido'),(.5,'sonrie')],'lados','cintura',habla=True,mira=(-.3,-.3),cab=(0,0,-6)); c.pon(lp((.02,-3.4,2.25),(.02,-2.85,2.3),sal(0,.7,t)),(.05,0,2.34),27,4,.05*(T0+.3<t<T0+.5),t)
    return f
TOMAS[28]=lambda:pick2(28); TOMAS[29]=lambda:pick2(29)
# ============================================================ 31 a 46: le quitan todo y corre
def cuerda(a,b,c=.10): a,b=V(a),V(b); m=(a+b)/2-V((0,0,c)); v=vac(None); tubo([a,m,b],.022,mat('#d9b878',amb=.15),v,.008,n=7); return v
def islita(): q=vac(None); silla(q,'#d9473c'); return q
@toma(31)
def _():
    lugar('bruma'); lu((0,-.2,.3),'bruma',1.4); c=Cam(); islita(); m=Actor(persona,None,(0,-.02,.50),se=.1); D_=du(31); J=[]; 
    for i,(a,r,cc) in enumerate(((200,1.25,'#3f8fc9'),(-20,1.3,'#f0b13a'),(75,1.5,'#57b38c'),(135,1.6,'#8b62c9'))): u=V((math.cos(R(a)),math.sin(R(a)),0)); v=vac(None,u*r,(0,0,a*.3)); (silla(v,cc) if i%2 else mesa(v,'#8a5a3c',.9)); J.append((v,u,r))
    ge=gente([(0,-3.0,1.1,.50,40,'esfuerzo','jala','jala'),(3,3.0,.9,.50,-40,'esfuerzo','jala','jala'),(1,1.1,5.,.50,-8,'esfuerzo','jala','jala'),(5,-2.3,4.4,.50,14,'esfuerzo','jala','jala')],inc=-6); [silla(vac(None,(x,y+.05,0),(0,0,g)),CO[i+2]) for i,(x,y,g) in enumerate(((-3.0,1.1,40),(3.0,.9,-40),(1.1,5.,-8),(-2.3,4.4,14)))]; AN=[(-3.0,1.1),(3.0,.9),(1.1,5.),(-2.3,4.4)]; cu=[]
    def f(t):
        [borra(o) for o in cu]; cu.clear()
        for i,(v,u,r) in enumerate(J):
            k=max(0,t-.15-.12*i); d=r+(1.15+.25*(i>1))*min(1,k*1.25)**.8+.05*math.sin(t*22)*(k>0); p=u*d; v.location=p; v.rotation_euler[2]+=0; x,y=AN[i]; cu.append(cuerda((p.x*1.05,p.y,.62 if i%2 else .55),(x*.90,y-.30*(1 if i<2 else 1),1.95),.12*(k<=0)))
        for j,q in enumerate(ge): q.v.rotation_euler[0]=R(-4-5*abs(math.sin(t*6+j)))
        m.pon(t,[(0,'asombro'),(.6,'panico')],'flota','flota',abre=ABRE,cab=(0,0,40*math.sin(t*6)*.5),mira=(1.2*math.sin(t*6),-.3),alza=.5); a=R(lp(-112,-68,sua(-.1,D_+.1,t))); c.pon((3.9*math.cos(a),3.9*math.sin(a),1.75),(0,0,1.35),27,-3,.02,t)
    return f
@toma(32)
def _():
    lugar('bruma'); lu((0,-.2,.3),'bruma',1.4); c=Cam(); banquito(None,3); m=Actor(persona,None,(0,0,.69),se=.1); D_=du(32); s=[vac(None),vac(None),vac(None)]; sofa(s[0],'#3f8fc9',1.3); silla(s[1],'#f0b13a'); mesa(s[2],'#9b6a48',1.); P0=[(-1.25,.5,0),(.95,.3,0),(0,1.7,0)]; di=(-1,1,1); tw=[pal(32,i,(.03,.45,.9)[i]) for i in range(3)]; muebles(4,7.,8,3.0)
    def f(t):
        for i in range(3): k=max(0,t-tw[i]-.02); s[i].location=V(P0[i])+V((di[i]*(9*k+14*k*k),-.2*(i==2)*k,.25*min(1,k*6)*max(0,1-k*3))); s[i].rotation_euler=(0,R(di[i]*min(30,90*k)),R((12,-20,0)[i]))
        i=sum(t>=x for x in tw)-1; i=max(0,i); d=(3.3,4.6,6.6)[i]; u=t-tw[i]; m.pon(t,[(0,'susto'),(tw[1],'panico'),(tw[2],'pena')],('pecho','cabeza','lados')[i],('pecho','cabeza','lados')[i],abre=ABRE,mira=((-1.2,0),(1.2,0),(0,-.2))[i],cab=(0,0,(-20,20,0)[i]),pies=((-.09,0,0),(.09,-.02,0))); c.pon((.1,-d-.35*u,1.3+.25*i),(0,0,1.55-.08*i),27,(3,-3,0)[i],.10*(u<.12),t)
    return f
@toma(33)
def _():
    lugar('ocaso'); lu((0,0,.5),'ocaso',1.4,1.3); c=Cam(); banquito(None,3); m=Actor(persona,None,(0,0,.69),se=.1); D_=du(33); so=bola((-16,160,26),15,luzm('#ffdf9a',2.6),None,0,n=40)
    for i in range(7):
        for s in(-1,1): v=vac(None,(s*3.05,.5+i*2.5,0),(0,0,-90*s)); (sofa(v,CO[(i+(s>0)*3)%7],1.5) if (i+s)%2 else mesa(v,'#8a5a3c',1.2))
    g=gente([(0,-2.95,.5+2.5,A_+.19,50,'reojo','cintura','cintura'),(4,2.95,.5,A_+.19,-50,'reojo','cintura','cintura'),(3,-2.95,8.,A_+.19,50,'serio','lados','lados')])
    def f(t): k=sua(-.1,D_,t); m.pon(t,'susto','lados','lados',pies=((-.09,0,0),(.09,-.02,0)),cab=(-14,0,0),mira=(.5*math.sin(t*6),.2)); c.pon(lp((.9,-5.6,6.9),(-.3,-5.0,5.6),k),lp((0,1.2,.9),(0,.7,1.1),k),27,lp(4,0,k),0,t)
    return f
def banco(n):
    lugar('ocaso'); lu((0,0,0),'ocaso',.7,.9); c=Cam(); q=vac(None); b,P=banquito(q,3); m=Actor(persona,None,se=.1); D_=du(n); M_=P[0]
    if n==35: pt=vac(None); pt2=vac(None); M_.parent=pt; M_.location=(0,0,0)
    def f(t):
        if n==34: q.rotation_euler=(R(1.2*math.sin(t*41)),R(1.6*math.sin(t*37)),0); m.en((0,0,.69),(0,1.5*math.sin(t*37),0)); m.pon(t,'susto','abierto','abierto',abre=ABRE,pies=((-.09,0,0),(.09,-.02,0))); c.pon(lp((.55,-1.75,.42),(.30,-1.45,.36),sua(0,D_,t)),(0,0,.52),26,lp(5,-2,t/D_),0,t)
        else:
            T0=.14; k=max(0,t-T0); pt.location=(0,-1.1*k,.0+1.2*k-1.6*k*k); pt.rotation_euler=(R(-160*k),R(60*k),0); q.rotation_euler=(R(-44*min(1,k*1.7)),R(5*k),0); z=.69+.10*sua(T0,T0+.15,t)-.10*max(0,k-.25); m.en((0,0,z),(0,3*math.sin(t*12),0)); m.pon(t,[(0,'helado'),(T0+.08,'panico')],'flota','flota',abre=ABRE,alza=1.,mira=(0,-.9 if t<.5 else 0),pies=((-.20,-.10,.08),(.20,.10,.14)) if k>.05 else ((-.09,0,0),(.09,-.02,0)),rod=((-.18,-.28,.44),(.18,-.16,.46)) if k>.05 else None); c.pon(lp((.3,-3.7,.85),(.1,-3.2,.95),sua(0,D_,t)),(0,0,1.32),27,-4,0,t)
    return f
TOMAS[34]=lambda:banco(34); TOMAS[35]=lambda:banco(35)
def corredor(tono='ocaso',mon=True,y0=40,**k):
    lugar(tono); c=Cam(); m=Actor(persona,se=.1); l=lu((0,0,0),tono,1.3,1.1); M=monst(**k) if mon else None; p=polvareda(22,(0,0,-9),1.9,8,'#cdb6aa',(.10,.28)); 
    for i in range(14):
        for s in(-1,1): v=vac(None,(s*3.0,-8+i*3.4,0),(0,0,-90*s)); (sofa(v,CO[(i+(s>0)*3)%7],1.5) if (i+s)%2 else mesa(v,'#8a5a3c',1.2))
    return c,m,l,M,p
def corre_(m,t,y,x=0.,e='panico',v=2.9,al=1.,a='lados',b=(.30,-.34,.24),se=0.,**k):
    kw,h=paso(t+se,v,al); q=math.sin((t+se)*v*tau); m.en((x,y,h),(0,3*q,4*q)); kw.update(k); aa=lp((.34,-.34,.30),(.36,.22,.16),.5+.5*q) if a=='lados' else a; conb(m,t,e,aa,b,inc=kw.pop('inc',12),cab=kw.pop('cab',(-4,0,-3*q)),alza=kw.pop('alza',1.),**kw); return m
@toma(36)
def _():
    c,m,l,M,p=corredor(); D_=du(36)
    def f(t):
        k=max(0,t-.16); y=0-5.2*k-1.2*k*k; l.location=(0,y,0); anda(M,8.5-3.6*k-1.5*k*k,t,.85,2.6); p.location=(.5,M.location[1]-1.2,0)
        if k<=0: conb(m.en((0,0,-.0)),t,'helado','lados',(.30,-.34,.24),H=.72,C=1.16,rod=((-.16,-.24,.36),(.16,-.24,.36)),alza=.6)
        else: corre_(m,k,y)
        c.pon((.05,y-lp(3.0,3.9,sua(.1,.7,t)),.62),(.12,y,1.75),27,-4,.06,t)
    return f
@toma(37)
def _():
    c,m,l,M,p=corredor(); D_=du(37)
    def f(t): y=12-7.0*t; l.location=(0,y,0); corre_(m,t,y,-.12,[(0,'panico'),(.8,'esfuerzo')],al=1.45,a=(.12,-.33,.26),b=(.20,-.33,.20),inc=-4,cab=(6,0,6*math.sin(t*18)),v=2.6); anda(M,y+5.6-.9*t,t,.65,2.3); p.location=(.65,M.location[1]-1.2,0); c.pon((.10,y-3.3,.42),(.12,y,1.60),26,4,.06,t)
    return f
@toma(38)
def _():
    lugar('ocaso'); c=Cam(); m=Actor(persona,se=.1); l=lu((0,0,0),'ocaso',1.2,1.2); D_=du(38); v=vac(None); patineta(vac(v,(0,0,0),(0,0,90))); n_=Actor(vecino(4),v,(0,0,.115),(0,0,26),.66,se=.5); [(sofa if i%2 else silla)(vac(None,(-9+2.1*i,2.2,0),(0,0,7*i%30-15)),CO[i%7]) for i in range(11)]
    def f(t): x=-3+4.2*t; l.location=(x,0,0); corre_(m,t,.25,x-.30,[(0,'esfuerzo'),(.85,'cansado')],al=1.2,v=2.5,a=(.36,-.30,.42+.14*math.sin(t*19)),inc=-6); m.v.rotation_euler[2]=R(44+6*math.sin(t*15)); v.location=(x-2.3+3.1*sua(.0,D_,t)+.25*t,-.75,0); n_.pon(t,[(0,'feliz'),(.6,'sonrie')],'cintura','saluda' if t>.45 else 'cintura',abre=(0,1),mira=(-.9 if t>.5 else .4,.4)); c.pon((x+.15,-4.0,.95),(x+.05,0,1.12),27,-3,.03,t)
    return f
def trozo(n):
    """39 buzón, 40 farol, 41 pelo"""
    c,m,l,M,p=corredor(mon=n!=41); D_=du(n); T0={39:.30,40:.26,41:.26}[n]; ch=astillas(30,0,0,mat('#ffd27a',em=1.4),4,(.012,.045),lambda g:V((g.normal()*.35,g.normal()*.25,g.normal()*.35))); cv=vac(None); ch.parent=cv; ll=vac(None); llana(ll,2.3,.03)
    if n==39:
        q=vac(None,(.72,1.0,0)); B=mat('#3f6fd0',ru=.35,amb=.15,cap=.4); tubo([(0,0,0),(0,0,.95)],.07,mat('#7a5236',amb=.12),q,.016,n=10); caja((0,0,1.06),(.44,.62,.20),B,q,.02,.016); ar=vac(q,(0,0,1.17)); caja((0,0,.06),(.44,.62,.12),B,ar,.02,.016); o=tubo([(0,-.31,.10),(0,.31,.10)],.22,B,ar,.016,n=24); texto('MAIL',(0,-.545,.10),.15,mat('#ffffff',amb=.3),ar); ca=[carta(None,(0,0,0),(0,0,0),1.5) for _ in range(9)]; g=np.random.default_rng(4); VC=[V((g.uniform(-1.6,1.2),g.uniform(-2.2,-.4),g.uniform(2.,4.2))) for _ in ca]
    if n==40: o,mm,hh=farol(.95,1.1,1.25); r=vac(None,(.95,1.1,1.27)); tubo([(0,0,0),(0,0,hh)],.07,mm,r,.02,n=10); bola((0,0,hh+.18),.26,luzm('#ffe7ae',2.2),r,.02,n=18)
    def f(t):
        k=max(0,t-T0); y=(1.6 if n!=41 else 0)-3.4*t*(n!=41); l.location=(0,y,0)
        if n!=41: corre_(m,t,y-.9,-.42,'panico',al=1.15); anda(M,y+6.2-.6*t,t,.8,2.4); p.location=(.8,M.location[1]-1.2,0)
        if n==39: ll.location=lp((3.6,1.05,1.55),(-3.0,1.10,1.16),sua(T0-.16,T0+.16,t)); ll.rotation_euler=(R(-90),0,R(0)); ar.location=(.9*k,-.5*k,1.17+3.4*k-4.*k*k); ar.rotation_euler=(R(140*k),R(210*k),0); [(setattr(a,'location',V((.72,.9,1.3))+v*k-V((0,0,2.6*k*k)) if k>0 else (0,0,-9)),setattr(a,'rotation_euler',(R(300*k+i*40),R(220*k),R(i*50)))) for i,(a,v) in enumerate(zip(ca,VC))]; cv.location=(.72,.9,1.17); cv.scale=(1+6*k,)*3 if 0<k<.22 else (0,0,0)
        if n==40: ll.location=lp((-3.0,1.1,1.75),(4.2,1.15,1.26),sua(T0-.16,T0+.16,t)); ll.rotation_euler=(R(-90),0,R(0)); r.rotation_euler=(R(4*min(1,k*3)),R(-70*ent(0,.46,k)),0); cv.location=(.95,1.0,1.27); cv.scale=(1+6*k,)*3 if 0<k<.26 else (0,0,0)
        if n==41:
            cv.scale=(0,0,0); kw,h=paso(t,2.9,1.); m.en((0,0,h*.5)); vol.pelo_mateo=pelo_s.pelo_serenata if k<=0 else plano_; m.pon(t,[(0,'panico'),(T0,'aprieta'),(T0+.22,'helado')],(.30,-.36,.34),(.30,-.36,.34) if t<T0+.3 else (.26,-.18,.84),abre=(1,0),mira=(0,0) if t<T0+.25 else (.3,1.2),alza=1.,inc=8,cab=(6*(k>0)*(k<.2),0,0),**kw); ll.location=lp((3.0,-.05,1.915),(-3.2,-.05,1.905),sua(T0-.13,T0+.13,t)); ll.rotation_euler=(R(-90),0,R(-3)); pe_.location=(-1.5*k,-.3*k,1.92+2.4*k-3.*k*k) if k>0 else (0,0,-9); pe_.rotation_euler=(R(80*k),R(-160*k),0); c.pon(lp((0,-2.35,1.40),(0,-1.95,1.45),sua(0,D_,t)),(0,0,1.52),27,-3,.08*(0<k<.2),t); return
        c.pon(({39:(.18,-3.4,.85),40:(.25,-3.9,.55)}[n]),({39:(.15,0,1.32),40:(.22,0,1.7)}[n]),27,{39:-5,40:5}[n],.12*(0<k<.25)+.03,t)
    if n==41:
        pe_=vac(None); PE=mat('#15111f',ru=.5,brillo=.28,amb=.12); torre([(0,.20,.18),(.05,.17,.15),(.10,.09,.08)],PE,pe_,.012); [tubo([(x,0,.03),(x*1.25,0,.15)],[.055,.006],PE,pe_,.01,n=10) for x in(-.13,0,.13)]
    return f
def plano_(p,r,c='#15111f',alza=0.,w=.012):
    """el mismo pelo, cortado parejo por arriba como mesa"""
    n0=len(p.children); pelo_s.pelo_serenata(p,r,c,0.,w); zt=r[2]*1.02
    for o in list(p.children)[n0:]:
        b=V((0,0,0)); 
        for q in o.data.vertices:
            z=q.co.z+o.location.z
            if z>zt: q.co.z=zt-o.location.z+.0
    m=mat('#15111f',ru=.5,brillo=.28,amb=.12); torre([(zt-.03,.215,.20),(zt-.005,.225,.21),(zt+.012,.22,.205),(zt+.014,.18,.17)],m,p,w,ex=2.2)
for _n in(39,40,41): TOMAS[_n]=(lambda n:lambda:trozo(n))(_n)
def atajo(tono='anoche'):
    """callejón sin salida: muro de hiedra con el letrero tapado"""
    lugar(tono); lu((0,-.4,0),tono,1.4,1.2); c=Cam(); muro_hiedra(4.2)
    return c
@toma(42)
def _():
    lugar('anoche'); lu((0,-.5,0),'anoche',1.3,1.2); c=Cam(); muro_hiedra(1.35); m=Actor(persona,se=.1); D_=du(42); p=polvareda(14,(0,-.5,0),.4,4,'#b5a9b8',(.05,.12)); L,h=letrero_tapado(None,l=(1.05,.75,0),r=(0,0,-6))
    def f(t): k=sal(0,.42,t); y=lp(-3.6,-.35,k); m.en((-.45,y,.06*reb(.3,t,6,5)),(0,0,200-205*sua(.42,.60,t) if 0 else 0)); q=t<.34; m.pon(t,[(0,'esfuerzo'),(.36,'panico'),(.62,'helado')],'flota','flota',abre=ABRE,inc=-16*(1-sua(.3,.5,t)),pies=((-.18,-.30,.02),(.18,-.22,.0)) if q else ((-.13,-.03,0),(.13,0,0)),cab=(0,0,-24 if .5<t<.7 else 24 if t>=.7 else 0),mira=(-1.1 if .5<t<.7 else 1.1 if t>=.7 else 0,.2),alza=.8); p.location=(-.45,y-.62,0); polvo(p,t-.2,.7,1.8); c.pon(lp((.1,-4.9,1.0),(.20,-3.9,1.15),sua(0,D_,t)),(.17,0,1.45),27,lp(-6,0,sua(.2,.5,t)),.10*(.25<t<.45),t)
    return f
@toma(43)
def _():
    lugar('anoche'); lu((0,-.4,0),'anoche',1.3,1.3); c=Cam(); muro_hiedra(1.35); L=vac(None,(.55,.55,0),(0,0,-4)); letrero(L); h=vac(L); hj=hojas(h,150,(-.74,.66),(.74,1.42)); hiedra([(-.86,-.10,.05),(-.90,-.12,.8),(-.88,-.12,1.5),(-.90,-.12,1.9)],2,34,h,s=1.3); m=Actor(persona,se=.1); D_=du(43); T0=pal(43,4,1.0); cu=[]
    def f(t):
        [borra(o) for o in cu]; cu.clear(); k=sua(.05,.30,t); s=max(0,t-T0); j=sua(.35,T0,t); x=-.62-.16*j-.25*min(1,s*3); m.en((x,-.15,0),(0,lp(0,-14,j)-10*min(1,s*3),14)); m.pon(t,[(0,'decidido'),(.35,'esfuerzo'),(T0+.05,'asombro')],(.30,-.38,.34) if s<=0 else 'flota',(.46,-.20,.52) if s<=0 else (.42,-.34,.44),abre=(0,0),alza=.3,mira=(.9,.2),cab=(0,0,10),pies=((-.18,.05,0),(.20,-.16,.0)) if s<=0 else ((-.20,.0,.0),(.24,-.30,.20)))
        h.location=(-.10*j-.9*min(s,.36),-.06*j-.35*min(1,s*4),max(-.60,-3.9*s*s)); h.rotation_euler=(R(10*min(1,s*3)),R(-3*j-30*min(s,.36)),0); bpy.context.view_layer.update(); a=m.T.matrix_world@V((.46,-.24,.52) if s<=0 else (.42,-.38,.44)); b=h.matrix_world@V((-.86,-.14,1.45)); v=vac(None); cu.append(v); hiedra([tuple(a),tuple((a+b)/2-V((0,0,.05+.25*s))),tuple(b)],4,12,v,s=1.); hiedra([tuple(a),tuple(a-V((.02,0,.2))),tuple(a-V((.05,0,.42)))],6,8,v,s=.9)
        c.pon(lp((-.55,-3.4,1.3),(.05,-3.5,1.35),sua(.3,D_,t)),lp((-.25,0,1.35),(.05,0,1.42),sua(.3,D_,t)),27,lp(4,-2,t/D_),.03*(.35<t<T0),t)
    return f
@toma(44)
def _():
    lugar('anoche'); lu((0,0,0),'anoche',1.5,1.2); c=Cam(); L=vac(None); letrero(L); hiedra([(-.72,-.10,.10),(-.86,-.12,.9),(-.80,-.12,1.6),(-.55,-.10,1.96)],2,20,L); hiedra([(.86,-.06,.05),(.86,-.10,.5),(.88,-.10,1.2),(.86,-.10,1.8)],5,20,L); D_=du(44); T0=pal(44,3,1.15); muro_hiedra(1.5); g=vac(None); hojas(g,7,(-.7,0),(.7,1.6),8,(.07,.11)); H=list(g.children[0].children) if g.children else []
    Z0=[V(o.location) for o in H]
    def f(t):
        for i,o in enumerate(H): o.location=Z0[i]+V((.12*math.sin(t*3+i),-.20,.35-.75*t)); o.rotation_euler[1]=t*2+i
        k=sua(T0-.35,T0+.45,t); c.pon(lp((.0,-2.0,1.95),(.03,-2.35,1.45),k)+V((0,.10*t,0)),lp((0,0,1.86),(0,0,1.38),k),27,0,0,t)
    return f
def duda(n):
    lugar('anoche'); lu((-.5,-.5,0),'anoche',1.4,1.2); area((1,-.5,6.5),(1,4,3.2),360,'#b8c0ff',3.); c=Cam(); M=monst((1.0,4.6,0),'duda',1.15,-5,ll=(-8,12,0)); m=Actor(persona,None,(-.28,-.4,0),(0,0,4),se=.1); D_=du(45); muebles(3,8,3,2.9)
    def f(t): w_=pal(45,1,.5); conb(m,t,[(0,'duda'),(w_-.06,'asombro')],lp((.24,-.38,.30),(.46,-.34,.34),sua(w_-.05,w_+.10,t)),(.42,-.34,.24),habla=True,abre=(1,0),alza=.2+.6*(t>w_),cab=(2,0,-3),mira=(0,0)); M.rotation_euler=(0,R(.6*math.sin(t*5)),R(-5)); c.pon(lp((-.15,-2.9,1.35),(-.18,-2.3,1.42),sua(0,D_,t)),(.02,0,1.72),27,lp(-3,0,t/D_),0,t)
    return f
TOMAS[45]=lambda:duda(45)
@toma(46)
def _():
    lugar('anoche'); lu((0,0,2.6),'anoche',1.8,1.5); area((.5,-4,5.5),(0,0,3.6),300,'#d9dcff',2.5); c=Cam(); M=monst((0,0,0),'duda',1.,0,br=(BRQ[0],((2.1,-.3,3.5),(2.55,-.7,5.0))),ll=(-8,16,0)); D_=du(46); cy=lambda q:(q[0],-.38-.745*math.sqrt(max(.05,1-(q[0]/.81)**2-((q[2]-3.72)/.67)**2)),q[2]) if q[2]>3.2 else q; N_=mat('#15131a',amb=0); G_=[]; g=np.random.default_rng(6)
    for (P) in ([(-.05,-.76,4.10),(.10,-.80,3.86),(-.06,-.82,3.66),(.14,-.82,3.46),(.02,-.80,3.24)],[(.10,-.80,3.86),(.34,-.76,3.78),(.48,-.68,3.90)],[(-.06,-.82,3.66),(-.30,-.78,3.58),(-.50,-.66,3.66)],[(.02,-1.04,2.95),(.18,-1.10,2.60),(-.05,-1.14,2.25),(.16,-1.10,1.85)],[(.18,-1.10,2.60),(.60,-1.02,2.45),(.85,-.90,2.60)],[(-.05,-1.14,2.25),(-.45,-1.08,2.10),(-.80,-.95,2.25)]): G_.append([tubo([a,b],.030,N_,None,0,n=8,sua=False) for a,b in zip([cy(q) for q in P],[cy(q) for q in P[1:]])])
    es=escombro(14,(0,-1.1,3.2),.5,6,(.04,.10)); E0=[V(o.location) for o in es]; ve=[V((g.uniform(-.8,.8),g.uniform(-1.2,-.3),g.uniform(.2,1.))) for _ in es]
    def f(t):
        for i,s in enumerate(G_):
            for j,o in enumerate(s): o.hide_render=t<.18+.10*i*.7+.06*j
        for o,a,v,i in zip(es,E0,ve,range(99)): k=max(0,t-.25-.03*i); o.location=a+v*k-V((0,0,4.9*k*k)) if k>0 else (0,0,-9)
        M.rotation_euler=(0,0,R(1.2*math.sin(t*45)*(t>.2))); c.pon(lp((.2,-5.0,3.1),(.05,-4.0,3.2),sua(0,D_,t)),(0,0,3.25),27,3,.06*(t>.18),t)
    return f
# ============================================================ 47 a 59: Earl
@toma(47)
def _():
    lugar('anoche'); lu((0,-.3,0),'anoche',1.0,1.2); c=Cam(); m=Actor(earl,None,(0,.25,.0),s_=.78,se=.2); D_=du(47); T0=.34; C1=mat('#8f9097','#74757e',1.6,ru=.95,amb=.12,bump=.9); es=escombro(26,(0,.45,0),1.35,4,(.14,.38)); [setattr(o,'location',(o.location.x,max(.62,o.location.y+.35) if abs(o.location.x)<.62 else o.location.y,o.location.z)) for o in es]
    H=[]; 
    for s in(-1,1): v=vac(None,(s*.10,.30,0)); torre([(.0,.62,.60,s*.55,0),(.8,.74,.66,s*.62,0),(1.7,.62,.56,s*.52,0),(2.2,.20,.22,s*.2,0)],C1,v,.035,ex=2.2); H.append(v)
    p=polvareda(22,(0,-.50,0),1.3,8,'#b7aebb',(.10,.28)); muebles(4,5.5,3,2.9)
    def f(t):
        k=sal(.14,T0+.24,t); [setattr(v,'rotation_euler',(R(10*k),R(s*88*k),0)) for s,v in zip((-1,1),H)]; [setattr(v,'location',(s*(.10+.72*k),.45+.35*k,-.30*k)) for s,v in zip((-1,1),H)]; polvo(p,t-.12,.9,1.); w_=pal(47,0,T0); m.pon(t,[(0,'duda'),(w_+.3,'susto'),(w_+.9,'duda')],'lados',(.40,-.34,.44) if t>w_ else 'lados',habla=True,abre=(0,1),mira=(0,.7),cab=(-8,0,7*math.sin(t*4)),dedos=(None,(.3,-.3,.9))); c.pon(lp((.25,-3.9,3.2),(.05,-2.55,1.05),sal(0,.42,t)),lp((0,0,2.5),(0,.1,1.02),sal(0,.38,t)),27,lp(8,-2,sal(0,.5,t)),.05*(t<.4),t)
    return f
@toma(48)
def _():
    lugar('dia',far=False); lu((-.3,0,0),z=1.2); c=Cam(); m=Actor(lambda p,e='feliz',**k:earl(p,e,joven=True,**k),None,(-.38,.1,0),(0,0,12),se=.2); D_=du(48); L=vac(None,(.85,.75,0),(0,0,-8)); letrero(L); cm=mat('#9aa0a8','#868d96',3,ru=.5,amb=.14,brillo=.6); caja((-.15,-1.1,.02),(3.0,1.5,.05),cm,None,.02,.015); ba=vac(None,(-1.25,.25,0)); balde(ba); ll=vac(None); llana(ll,.42,.014); 
    def f(t):
        x=.34*math.sin(t*7.5); m.pon(t,[(0,'feliz'),(.8,'galan')],'cintura',(.40+.5*x*.5,-.52,-.16),inc=26,cab=(-14,0,6*math.sin(t*7)),mira=(.3,-.4),H=.66,C=1.10,rod=((-.20,-.30,.34),(.20,-.34,.34)),pies=((-.17,0,0),(.17,-.05,0)),dedos=(None,(0,-.6,-.7))); bpy.context.view_layer.update(); h=m.T.matrix_world@V((.40+.25*x,-.56,-.20)); ll.location=(h.x,h.y-.04,max(.10,h.z-.10)); ll.rotation_euler=(R(90),0,R(10)); q=kf([(0,1.6),(.22,0)],t,ent); L.location=(.85,.75,q); L.rotation_euler=(R(3*reb(.22,t,9,5)),0,R(-8)); c.pon(lp((.15,-4.2,1.0),(.05,-3.7,1.25),sua(0,D_,t)),(.05,0,1.22),27,2,.05*(.2<t<.36),t)
    return f
@toma(49)
def _():
    lugar('dia',far=False,arb=False); lu((0,0,0),z=1.3); c=Cam(); D_=du(49); L=vac(None,(.90,1.0,0),(0,0,-8)); letrero(L); m=Actor(earl,None,(-.25,0,0),se=.2); F=[vac(None) for _ in range(4)]; C2=mat('#a6a7ad','#85868e',2.2,ru=.95,amb=.14,bump=.9); W=D.worlds
    g=np.random.default_rng(4); nv=mat('#ffffff',amb=.45); fl=vac(None); [bola((g.uniform(-2.4,2.4),g.uniform(-1.8,2.5),g.uniform(0,4)),.035,nv,fl,0,n=8) for _ in range(90)]; cn=vac(None); caja((0,20,.03),(7.2,60,.06),mat('#cfd9e6',ru=1,amb=.10),cn,.02,0); oj=vac(None); [lamina([(0,-.09),(.07,0),(0,.09),(-.07,0)],mat(('#e07a2a','#d9473c','#f0b13a')[i%3],amb=.25),vac(oj,(g.uniform(-2.2,2.2),g.uniform(-1.5,2.2),g.uniform(0,3.6)),(0,g.uniform(0,180),g.uniform(-40,40))),.01,.006) for i in range(46)]
    cos=[bola((0,0,0),(.05,.05,.05),C2,None,.005,n=14) for _ in range(58)]; AN=[(g.uniform(-1,1),(z_:=.06+1.16*(i/57)),g.uniform(.11,.17),min(1,.55*z_/1.4+g.uniform(0,.45))) for i in range(58)]; AN=[(a*(1.35 if .78<z<1.25 else 1.),z,r_,q) for a,z,r_,q in AN]; ar=[vac(None,(s*2.9,4.2,0)) for s in(-1,1)]; co=[('#8fcf6a','#77bd55'),('#e0893a','#c9702a'),('#f2f6fb','#dfe8f2')]; ho=[]
    for k,(a,b) in enumerate(co):
        q=vac(None); ho.append(q); ma=mat(a,b,2,ru=.9,amb=.16)
        for s in(-1,1): tubo([(s*2.5,3.4,0),(s*2.5,3.4,1.7)],[.16,.12],mat('#6b4a34',amb=.1),q,.03,n=10); [bola((s*2.5+dx,3.4+dy,1.7+dz),r,ma,q,.03,n=18) for dx,dy,dz,r in((0,0,.9,.95),(.6,.1,.5,.65),(-.55,-.1,.55,.7))]
    def f(t):
        k=t/D_; e=min(2,int(k*3)); u=k*3-e; [setattr(q,'location',(0,0,0 if i==e else -50)) for i,q in enumerate(ho)]; oj.location=(.5*u,0,-1.2*u if e==1 else -50); fl.location=(.3*u,0,-1.5*u if e==2 else -50); cn.location=(0,0,0 if e==2 else -5)
        m.pon(t,[(0,'decidido'),(D_*.34,'serio'),(D_*.67,'cansado')],'cintura','cintura',cab=(0,0,10*math.sin(t*6)),mira=(math.sin(t*6),0)); bpy.context.view_layer.update()
        for o,(a,z,r,q) in zip(cos,AN):
            s=sua(q*.72,q*.72+.22,k); w_=.30 if z<.75 else .33; o.location=(-.25+w_*a,-.13-.13*(1-min(1,abs(a)))-(.10 if z>1.25 else 0),z); o.scale=(s*r/.05,s*r*.6/.05,s*r*.9/.05)
        b=reb(.0,u*D_/3,9,8); m.v.scale=(1+.04*b,1,1-.05*b); c.pon((.15,-4.0+.25*k,1.15),(.12,0,1.28),27,0,0,t)
    return f
@toma(50)
def _():
    lugar('anoche'); lu((0,0,0),'anoche',.9,1.5); area((0,-3,4.5),(0,0,.6),200,'#ffe2c0',3); c=Cam(); D_=du(50); A=[]; X=[-1.75,-.78,.20,1.18,2.15]
    for i,x in enumerate(X): balde(vac(None,(x,.35-.0*i,0)),('#8f9097','#3f6fd0','#d9473c','#8f9097','#f0b13a')[i])
    fs=[gary,vecino(1),None,vecino(3),vecino(2)]; A=[Actor(q,None,(x,.22,.45-ZS),(0,0,-6*x),se=i*.5) if q else None for i,(q,x) in enumerate(zip(fs,X))]; sandwich(None,(X[2],.35,.56),.95,rot=(64,0,10)); mesa(vac(None,(.2,-.95,-.42)),'#8a5a3c',1.1); K_=mat('#fffaf0',amb=.3); R_=mat('#c62b22',amb=.25); [caja((.2+.17*(i-2),-.95+.05*(i%2),.322),(.12,.17,.008),K_ if i%2 else R_,None,0,.005,rot=(0,0,20*i)) for i in range(5)]; muebles(5,3.2,6,2.9)
    def f(t):
        for i,q in enumerate(A):
            if not q: continue
            n_=(.05*math.sin(t*9+i)); q.pon(t,[(0,('sonrie','duda','','serio','feliz')[i])],(.16,-.38,.28),(.16,-.38,.30+n_),mira=(.9*math.sin(t*3+i),-.5),cab=(6,0,6*math.sin(t*4+i)),pies=((-.14,-.44,.28),(.14,-.42,.28)),rod=((-.14,-.44,.80),(.14,-.44,.80)),dedos=((.2,-.2,1),(-.2,-.2,1))); [caja((.04*(j-1),-.47,.44+n_*.5),(.11,.006,.16),K_ if j%2 else R_,q.T,0,.005,rot=(0,(j-1)*16,0)) for j in range(3)]
        c.pon(lp((-1.5,-3.5,1.5),(1.7,-3.4,1.6),sua(-.15,D_+.15,t)),lp((-1.1,0,.92),(1.35,0,.95),sua(-.15,D_+.15,t)),27,-2,0,t)
    return f
@toma(51)
def _():
    lugar('anoche'); lu((0,0,0),'anoche',1.2,1.2); c=Cam(); m=Actor(persona,se=.1); D_=du(51); muebles(5,3.4,6,2.9); T=(.14,.36)
    def f(t):
        h=max(0,(.20*math.sin(math.pi*min(1,t/T[0]))) if t<T[0] else (.20*math.sin(math.pi*min(1,(t-T[0])/(T[1]-T[0])))) if t<T[1] else 0); k=sua(.42,.62,t); conb(m,t,[(0,'serio'),(.7,'duda')],'cintura' if t<.9 else 'ofrece',(.42,-.34,.24),pies=((-.11,0,0),(.14,-.18,h)),rod=((-.11,-.05,.44),(.15,-.20,.46+h*.5)),habla=t>.4,abre=(1,0),mira=(.1,-.5),cab=(5,0,0)); c.pon(lp((.50,-1.12,.22),(.05,-2.5,1.35),k),lp((.10,-.1,.17),(0,0,1.46),k),27,lp(-4,0,k),.04*(abs(t-T[0])<.05 or abs(t-T[1])<.05),t)
    return f
@toma(52)
def _():
    lugar('ocaso'); lu((0,-.3,0),'ocaso',1.1,1.2); c=Cam(); m=Actor(earl,None,s_=.78,se=.2); D_=du(52); escombro(20,(0,1.6,0),1.9,9,(.10,.30)); w0=pal(52,1,.5); muebles(5,5.,6,2.9)
    def f(t):
        k=sua(w0+.25,D_+.5,t); q=max(0,t-w0-.35); kw,h=paso(q,1.5,.35,.16) if q>0 else ({},0); x=-.15+.95*q*.75; y=-.1-.55*q; m.en((x,y,h*.4),(0,0,30*sua(w0+.2,w0+.5,t))); m.pon(t,[(0,'asombro'),(w0-.1,'calma'),(w0+.4,'alivio')],(.35,-.04,-.06),'lados' if t<w0+.3 else ((.60+.05*math.sin(t*16)),-.12,.62),habla=True,abre=(0,1),cab=(0,0,-8*(t<w0)),**kw); lonchera(vac(m.T,(-.37,-.06,-.28)),.01); c.pon(lp((.0,-2.5,1.15),(.35,-3.6,1.25),sua(w0,D_,t)),(.10,0,1.10),27,0,0,t)
    return f
@toma(53)
def _():
    lugar('dia'); lu((0,-.5,0),z=1.3); c=Cam(); D_=du(53); Q=[(0,-.72,.0,8),(2,.05,2.4,0),(1,.80,-.1,-8),(4,-1.5,3.0,4),(3,1.6,3.2,-4)]; A=[Actor(vecino(i),None,(x,y,0),(0,0,g),se=i*.37) for i,x,y,g in Q]; muebles(6,6.5,4,3.1)
    def f(t):
        for j,(q,(i,x,y,g)) in enumerate(zip(A,Q)): h=t*2.1*tau+j*1.7; s=math.sin(h); q.en((x+.05*s,y-.55*t,0),(0,7*s,g+6*s)); q.pon(t,('susto','feliz','esfuerzo','asombro','decidido')[j],'flota' if j%2 else 'abierto','abierto' if j%2 else 'flota',abre=ABRE,H=.70,C=1.14,pies=((-.24,-.12*s,.24*max(0,s)),(.24,.12*s,.24*max(0,-s))),rod=((-.07,-.26,.40+.2*max(0,s)),(.07,-.26,.40+.2*max(0,-s))),cab=(0,-8*s,0),mira=(0,-.9 if j%2 else 0))
        c.pon(lp((.3,-4.6,2.0),(.0,-4.2,1.5),sua(0,D_,t)),(.05,0,1.15),27,lp(-4,3,t/D_),0,t)
    return f
@toma(55)
def _():
    lugar('dia'); c=Cam(); D_=du(55); mesa(vac(None,(0,0,0)),'#8b62c9',1.5); m=Actor(pickett,None,(0,.62,0),se=.2); lu((0,-.3,0),z=1.3); a=vac(None,(-.0,-1.15,0),(0,0,0))
    for i in range(3): billete(None,(-.45+.16*i,-.05,.76+.012*i),(90,0,10*i),.8)
    s=vac(None,(0,-.40,.55)); caja((0,0,0),(1.2,.03,.30),mat('#fff6e2',amb=.24),s,.02,.014); texto('REFUNDS',(0,-.03,0),.24,mat('#c62b22',amb=.3),s)
    L=[]; g=np.random.default_rng(2); pe=vac(None,(.95,-.55,0),(0,0,-28)); perro(pe,.014,1.2)
    for i in range(18): u=i/17; x=1.35+.35*math.sin(u*5); y=.5+u*17; x=lp(1.35,-1.2,sua(.35,.75,u)) ; L.append((i%6,x,y,0,-14 if u<.5 else 6,('serio','harto' if 'harto' in EX else 'serio','duda','calma','serio','reojo')[i%6],'cintura' if i%2 else 'lados','cintura' if i%3 else 'lados'))
    ge=gente(L)
    def f(t):
        m.pon(t,[(0,'pena'),(.8,'aprieta')],(.22,-.44,.22+.06*math.sin(t*16)),(.22,-.44,.22-.06*math.sin(t*16)),cab=(8,0,5*math.sin(t*8)),mira=(.4,-.6)); brinca(ge,t,.03,1.6); k=sua(.25,D_-.1,t); c.pon(lp((.15,-3.5,1.25),(-.6,-4.6,6.2),k),lp((.15,0,1.15),(.2,6.2,.3),k),27,lp(-3,3,k),0,t)
    return f
def acera(n):
    """acera nueva y clarita a media calle"""
    N1=mat('#aeb9c6','#a2adba',2,ru=.8,amb=.10); caja((0,20,.03),(2.1,60,.07),N1,None,.02,.014); [caja((0,-9+1.6*i,.068),(2.1,.03,.006),mat('#a9afb5',amb=.1),None,0) for i in range(30)]
@toma(56)
def _():
    lugar('dia'); l=lu((0,0,0),z=1.3); c=Cam(); acera(56); m=Actor(persona,se=.1); D_=du(56); e=Actor(earl,None,(1.75,5.2,0),(0,0,-16),.78); e.pon(1.,'feliz','cintura','saluda',abre=(0,1)); [(sofa if i%2 else mesa)(vac(None,(s*2.75,2+i*3.2,0),(0,0,-90*s)),CO[(i+(s>0)*2)%7]) for i in range(6) for s in(-1,1) if not(i==1 and s>0)]
    def f(t):
        y=1.9-1.75*t; kw,h=paso(t,1.55,.45,.24); q=math.sin(t*1.55*tau); l.location=(0,y,0); m.en((.02*q,y,.065+h*.5),(0,2*q,3*q)); k=sua(.55,.8,t)*(1-sua(1.15,1.35,t)); conb(m,t,[(0,'feliz'),(.75,'aprieta'),(1.1,'alivio')],lp((.36,-.26,.10),(.36,.16,.06),.5+.5*q),lp((.40,-.34,.28),(.07,-.50,.22),k),rot=lp((-4,8,0),(-30,-20,0),k),**kw); c.pon((.15,y-3.3+.25*t,1.05),(.06,y,1.32),27,lp(3,-1,t/D_),.012,t)
    return f
@toma(57)
def _():
    lugar('dia',far=False); lu((0,0,0),z=.4,f=.8); c=Cam(); m=Actor(persona,se=.1); D_=du(57); F_=mat('#8e959d','#7c838c',3,ru=.25,amb=.14,brillo=.9,bump=.25); N1=mat('#aeb9c6','#a2adba',2,ru=.8,amb=.10); caja((0,21.1,.03),(2.1,40,.07),N1,None,.02,.014); caja((0,-1.15,.012),(2.1,2.3,.07),F_,None,.015,.014); T0=.20; an=vac(None,(.13,-.50,.05)); B_=[bola((.135*math.cos(a),.19*math.sin(a)-.04,0),(.055,.055,.035),F_,an,.004,n=14) for a in np.linspace(0,tau,15)[:-1]]; g=np.random.default_rng(3); go=[bola((0,0,0),g.uniform(.014,.032),F_,None,.006,n=10) for _ in range(16)]; ve=[V(((1 if i%2 else -1)*g.uniform(1.0,2.0),g.uniform(-1.6,-.5),g.uniform(1.3,2.6))) for i in range(16)]; P0=[V((.13+.16*(1 if i%2 else -1),-.68,.06)) for i in range(16)]
    def f(t):
        k=ent(0,T0,t); h=.34*(1-k); b=max(0,t-T0); m.en((0,0,.065)); m.pon(t,'helado','lados','lados',pies=((-.12,.06,0),(.13,-.46,lp(.34,-.085,k))),rod=((-.12,-.02,.44),(.14,-.36,.50))); an.scale=(1.1*sal(0,.1,b),)*2+(sal(0,.1,b),) if b>0 else (0,0,0)
        for o,v,p0 in zip(go,ve,P0): p=p0+v*b-V((0,0,4.9*b*b)); o.location=p if b>0 and p.z>.02 else (0,0,-9)
        c.pon(lp((.55,-1.60,.46),(.42,-1.32,.40),sua(0,D_,t)),(.08,-.34,.12),27,-4,.04*(0<b<.15),t)
    return f
@toma(58)
def _():
    lugar('dia'); lu((0,-.3,0),z=1.5); c=Cam(); acera(58); m=Actor(persona,None,(0,-.3,.03),se=.1); D_=du(58); S_=[(0,-1.75,2.6),(4,1.75,3.0),(3,-1.6,5.6),(2,1.65,6.2)]; [sofa(vac(None,(x,y+.1,0),(0,0,-6*x)),CO[i+1],1.5) for i,(k,x,y) in enumerate(S_)]; A=[Actor(vecino(k),None,(x,y,0),(0,0,-6*x),se=i*.3) for i,(k,x,y) in enumerate(S_)]
    def f(t):
        w0=pal(58,0,.25)
        for i,(q,(k_,x,y)) in enumerate(zip(A,S_)): t0=w0+.30+.07*i; k=min(1,max(0,(t-t0)/.26)); xs=x*.35; q.en((lp(xs,x,k),y,A_*k+1.15*4*k*(1-k)),(0,0,-6*x)); q.pon(t,[(0,'calma'),(w0+.15,'panico')],'lados' if k<=0 else 'flota','lados' if k<=0 else 'flota',abre=ABRE,pies=((-.22,-.15,.20),(.22,-.05,.14)) if 0<k<1 else None)
        conb(m,t,[(0,'helado')],'lados',(.38,-.34,.24),habla=True,mira=(-1.1 if t<w0 else 0,0),alza=.6); c.pon((.05,-2.95,1.5),(.02,0,1.58),27,0,0,t)
    return f
@toma(59)
def _():
    lugar('bruma'); lu((0,0,1.),'bruma',2.5,.7); area((0,-1,7),(0,5,4),420,'#e8eefc',3); c=Cam(); M=monst((0,9,0),'furia',1.2); D_=du(59); muebles(4,3.,6,2.9); p=polvareda(24,(0,0,0),2.2,8,'#a9a7a4',(.12,.34))
    def f(t): y=lp(11,6.3,sal(0,D_,t)); anda(M,y,t,0,1.3,.7); p.location=(0,y-1.2,0); c.pon(lp((.1,-4.0,.9),(.0,-3.5,1.0),sua(0,D_,t)),(0,0,2.25),27,lp(-3,2,t/D_),.05*(t%.6<.14),t)
    return f
# ============================================================ dibujo
def corre(k,sal_,W,H,n,F):
    """dibuja los cuadros F (seguidos o salteados); antes repasa los 6 anteriores para que el movimiento empate"""
    no=lambda i:f'{sal_}/{k:02d}_{i:03d}.jpg'; F=[i for i in F if not os.path.exists(no(i))]
    if not F: return
    t0=time.time(); nueva(); vol.pelo_mateo=pelo_s.pelo_serenata; G.r=1.; G.PAL=TI[k]['W']; f=TOMAS[k](); ajusta(W,H,n); G.S.render.threads=int(os.environ.get('HILOS','1')); t1=time.time(); u=-1
    for i in F:
        for j in range(max(0,i-6) if u<0 else u+1,i) if (u<0 or i-u<9) else range(i-6,i): f(j/FPS)
        f(i/FPS); u=i; G.S.render.filepath=no(i)+'.tmp.jpg'; bpy.ops.render.render(write_still=True); os.replace(no(i)+'.tmp.jpg',no(i))
    print(k,F[0],len(F),'armar %.1f por cuadro %.2f'%(t1-t0,(time.time()-t1)/len(F)),flush=True)
NF=lambda k:round(du(k)*FPS)
def lotes(noms,tam=12): return [(k,a,min(NF(k),a+tam)) for k in noms for a in range(0,NF(k),tam)]
if __name__=='__main__':
    # tomas carpeta ancho alto muestras paso|fracciones|lote:i/n
    import traceback
    a=sys.argv; noms=sum([list(range(int(q.split('-')[0]),int(q.split('-')[-1])+1)) for q in a[1].split(',')],[]); os.makedirs(a[2],exist_ok=True); W,H,n=map(int,a[3:6]); z=a[6] if len(a)>6 else '1'
    if z.startswith('lote:'): i,m=map(int,z[5:].split('/')); L=[(k,range(x,y)) for k,x,y in lotes(noms)[i::m]]
    else: L=[(k,[int(NF(k)*float(x)) for x in z.split(',')] if '.' in z else range(0,NF(k),int(z))) for k in noms]
    for k,F in L:
        try: corre(k,a[2],W,H,n,F)
        except Exception: print('FALLA',k); traceback.print_exc(limit=-3)
