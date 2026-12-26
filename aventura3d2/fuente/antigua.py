"""El pueblo de La hora que nos falta: calle empedrada colonial con arco, casas de repello, rejas, tejas y volcán. Calle a lo largo de +Y."""
from gente import *
import real as RL, lib
G=RL.G; Lote=RL.Lote
AN=2.55; AC=.78; HA=.13      # media calle, acera, alto de acera
W_={}
def wm(n,f):
    if n not in W_: W_[n]=f()
    return W_[n]
def _mur(n,a,b,zoc=None,hz=.95,peso=1.,loc=False):
    def f():
        g=G(n); 
        P=g.P; z=g.eje(P,2); col=g.mz(g.rg(g.ru(P,.7,6,.6),.3,.7),a,b); col=g.mz(g.rg(g.ru(P,2.6,7,.66,.6),.52,.70,0,.45),col,'#f0e4cc')
        if zoc: zz=g.ma('ADD',z,g.ma('MULTIPLY',g.ru(P,7,3),.03)); col=g.mz(g.rg(zz,hz+.012,hz),col,g.mz(g.rg(g.ru(P,1.4,6),.3,.7),zoc,g.mz(.3,zoc,'#a89c88')))
        esc=g.ru(g.esc(P,(5,5,.34)),1,6,.62); col=g.mz(g.ma('MULTIPLY',g.rg(esc,.50,.76,0,.50*peso),g.rg(z,.6,3.4,.25,1.)),col,'#57503f')
        zo=g.rg(g.ru(P,.62,4),.50,.64); k=g.ma('MULTIPLY',g.rg(g.ru(P,5,9,.64,.5),.560,.578),zo); k=g.ma('MULTIPLY',k,g.rg(z,3.4,.2,.35,1.)); col=g.mz(k,col,g.mz(g.rg(g.ru(P,18,6),.35,.65),'#a98c68','#cdb691'))
        k2=g.ma('MULTIPLY',k,g.rg(g.ru(P,8,6,.6),.52,.55)); col=g.mz(k2,col,g.mz(g.ru(P,30,4),'#8a4a30','#a9674a'))
        tie=g.rg(g.ma('ADD',z,g.ma('MULTIPLY',g.ru(P,3.2,7,.65),.5)),.62,.14,0,.8*peso); col=g.mz(tie,col,'#6b5d48'); mus=g.ma('MULTIPLY',tie,g.rg(g.ru(P,4,6,.7),.50,.62)); col=g.mz(g.ma('MULTIPLY',mus,.7),col,'#59663a')
        v=g.nd('ShaderNodeVectorMath',{0:P,1:g.esc(g.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':1.6,'Detail':6}).outputs[1],(.7,.7,.7))},operation='ADD').outputs[0]; gt=g.ma('MULTIPLY',g.rg(g.vo(v,.42,'DISTANCE_TO_EDGE'),.007,.002),g.rg(g.ru(P,.4,2),.50,.58)); col=g.mz(gt,col,'#3a3128')
        h=g.ma('ADD',g.ma('MULTIPLY',g.ru(P,34,6,.65),.4),g.ma('ADD',g.ma('MULTIPLY',g.ru(P,2.2,5),2.4),g.ma('ADD',g.ma('MULTIPLY',k,-1.8),g.ma('MULTIPLY',gt,-1.5)))); return g.fin(col,.92,g.bu(h,.55,.014)).m
    return wm(n,f)
def piedra(n='PiedA',a='#8c8478',b='#b3a996',e=1.):
    def f():
        g=G(n); P=g.P; r=g.nd('ShaderNodeNewGeometry').outputs['Random Per Island']; c=g.mz(g.rg(r,0,1),a,b); c=g.mz(g.rg(g.ru(P,3*e,6,.65),.35,.70,0,.7),c,'#5f584e'); c=g.mz(g.rg(g.ru(P,1.1*e,6,.7),.54,.68,0,.55),c,'#5d6440'); return g.fin(c,g.rg(g.ru(P,6*e,4),.3,.7,.55,.9),g.bu(g.ru(P,26*e,7,.7),.5,.01)).m
    return wm(n,f)
def tierra(): return wm('TieC',lambda:RL.simple('TieC','#4e4436','#6b5f4c',5,.97,None,.6,.02).m)
def tejaR():
    def f(): g=G('TejaA'); P=g.P; r=g.nd('ShaderNodeNewGeometry').outputs['Random Per Island']; c=g.mz(r,'#9c4a2c','#c9774c'); c=g.mz(g.rg(g.ru(P,1.3,7,.66),.45,.68,0,.8),c,'#54483a'); c=g.mz(g.rg(g.ru(P,7,6,.7),.54,.70,0,.6),c,'#8b8a5a'); return g.fin(c,.92,g.bu(g.ru(P,26,6),.5,.012)).m
    return wm('TejaA',f)
def mad(n,a,b,gas=.6):
    """madera pintada o barnizada, gastada"""
    def f():
        g=G('Mad'+n); P=g.P; v=g.ru(g.esc(P,(26,26,1.1)),1,6,.65,.4); c=g.mz(g.rg(v,.32,.70),a,b); c=g.mz(g.ma('MULTIPLY',g.rg(g.ru(g.esc(P,(9,9,2.4)),1,8,.7),.56,.62),gas),c,'#7d6248'); c=g.mz(g.rg(g.eje(P,2),.7,.1,0,.5),c,'#4a3d2e'); return g.fin(c,.62,g.bu(v,.5,.006)).m
    return wm('Mad'+n,f)
def hierro(): return wm('HieA',lambda:RL.simple('HieA','#1d1b1a','#3a302a',14,.5,None,.3,.002).m)
def vid(noche=False): return mat('LuzN','#ffc46b',.5,em=5) if noche else wm('VidA',lambda:(lambda g:g.fin(g.mz(g.rg(g.ru(g.P,2.4,6,.65),.4,.75),'#0c1216','#3a4038'),.08,None,0,Specular_IOR_Level=.8,Coat_Weight=.6).m)(G('VidA')))
def empedrado(y0,y1,sem=4,x0=-AN,x1=AN,paso=.142):
    """piedras de río sueltas, cada una con su forma; franja central más pareja"""
    r=np.random.default_rng(sem); nx=int((x1-x0)/paso)+1; ny=int((y1-y0)/(paso*.93)); X,Y=np.meshgrid(np.arange(nx),np.arange(ny)); x=x0+(X+.5*(Y%2)).ravel()*paso+r.uniform(-.026,.026,nx*ny); y=y0+Y.ravel()*paso*.93+r.uniform(-.026,.026,nx*ny); q=(x<x1-.05)&(x>x0+.05); x,y=x[q],y[q]; n=len(x)
    K=9; pr=[(1.0,-.05),(1.0,.0),(.90,.014),(.62,.021),(.0,.024)]; a=np.arange(K)*tau/K; rx=paso*.485*r.uniform(.88,1.06,n); ry=paso*.47*r.uniform(.88,1.06,n); g=r.uniform(0,tau,n); on=1+.10*np.sin(2*a[None]+g[:,None])+.06*np.sin(3*a[None]+2*g[:,None]); al=r.uniform(.6,1.25,n); com=-.055*(np.abs(x)/AN<.1)+.035*np.cos(x/AN*1.4)+.02*np.sin(y*.7)
    v=[]; 
    for ra,z in pr[:-1]: c=np.stack([x[:,None]+np.sign(np.cos(a))*np.abs(np.cos(a))**.72*rx[:,None]*ra*on,y[:,None]+np.sign(np.sin(a))*np.abs(np.sin(a))**.72*ry[:,None]*ra*on,np.repeat((z*al+com)[:,None],K,1)],2); v.append(c)
    v.append(np.repeat(np.stack([x,y,.024*al+com],1)[:,None],1,1)); V_=np.concatenate(v,1).reshape(-1,3); m=4*K+1; F=[]
    b=[(j*K+i,j*K+(i+1)%K,(j+1)*K+(i+1)%K,(j+1)*K+i) for j in range(3) for i in range(K)]; t=[(3*K+i,3*K+(i+1)%K,4*K) for i in range(K)]
    F=[tuple(k*m+q for q in f) for k in range(n) for f in b+t]
    malla('Empedrado',V_,F,piedra('PiedE','#857a6b','#b9ab94'),None,None,True); malla('TierraC',[(x0-.2,y0,-.02),(x1+.2,y0,-.02),(x1+.2,y1,-.02),(x0-.2,y1,-.02)],[(0,1,2,3)],tierra(),None,None,False)
def lajas(s,y0,y1,sem=1):
    r=random.Random(sem+s*7); L=Lote(); y=y0
    while y<y1:
        d=r.uniform(.55,.95); L.caja((s*(AN+.10),y+d/2,HA/2-.02),(.20,d-.025,HA+.04+r.uniform(-.01,.01)))
        k=r.choice([2,2,3]); w=(AC-.22)/k
        for i in range(k): L.caja((s*(AN+.22+w*(i+.5)),y+d/2,HA-.05+r.uniform(-.004,.004)),(w-.02,d-.025,.10))
        y+=d
    L.sale('Lajas',piedra('PiedL','#8f8779','#b8ad99'),.014); malla('TierraC',[(s*AN,y0,.05),(s*(AN+AC+.1),y0,.05),(s*(AN+AC+.1),y1,.05),(s*AN,y1,.05)][::s],[(0,1,2,3)],tierra(),None,None,False)
def reja(L,s,x,y,z,w,h,sal=.30):
    """reja de hierro forjado que sale de la pared"""
    xo=x-s*sal; n=int(w/.115)
    for i in range(n+1): yy=y-w/2+w*i/n; L.barra((xo,yy,z),(xo,yy,z+h),.011,6); L.domo((xo,yy,z+h),(0,0,1),.02)
    for zz in(z+.04,z+h*.5,z+h-.06): L.barra((xo,y-w/2,zz),(xo,y+w/2,zz),.013,6); [L.barra((x,y+q*w/2,zz),(xo,y+q*w/2,zz),.013,6) for q in(-1,1)]
    for q in(-1,1): 
        for k in(.33,.66): L.barra((x-s*sal*k,y+q*w/2,z+.04),(x-s*sal*k,y+q*w/2,z+h-.06),.010,6)
MUR={'azul':('#4f86a8','#6d9fbd','#2f5876'),'rosa':('#cf7f86','#dc9a9a','#8d4650'),'ocre':('#d99a3a','#e6b358','#8a4a2c'),'rojo':('#a8442f','#bd5c42','#5e2a22'),'crema':('#e2d2ad','#eee2c6','#a5543a'),'verde':('#6f9a7a','#8bb092','#3e5e4a'),'mel':('#c97c4e','#d9966a','#6e3d2c')}
ATRAS=[False]
class Casa:
    """fachada de un piso pegada a la acera; s: lado (-1 izquierda, 1 derecha). cu guarda el muro para cambiarle el color"""
    def __init__(g,s,y0,y1,col,H=3.25,sem=1,noche=False,plan=None,flores=False):
        r=random.Random(sem); X=s*(AN+AC); L=y1-y0; ym=(y0+y1)/2; g.s,g.X,g.y0,g.y1,g.H=s,X,y0,y1,H; a,b,z=MUR[col]; m=_mur('Mu'+col,a,b,z)
        g.mu=bl('Muro',(X+s*2.0,ym,H/2),(4.0,L-.015,H),m,None,.035,seg=2); g.ex=[]
        cal=_mur('MuCal','#e9dfca','#f5eddc',None,peso=.7); co=Lote(); co.caja((X-s*.03,ym,H-.10),(.16,L,.12)); co.caja((X-s*.07,ym,H-.01),(.24,L,.07)); g.cor=co.sale('Cornisa',cal,.02)
        # techo de tejas hacia la calle
        t=tejas('Tejas',L+.02,2.5,tejaR(),None,(X-s*.32,ym,H+.10),(0,0,0),.22,.33,sem); t.rotation_euler=(Matrix.Rotation(-s*math.pi/2,3,'Z')@Matrix.Rotation(R(20),3,'X')).to_euler(); d=Matrix.Rotation(-s*math.pi/2,3,'Z')@V((0,-1,0)); t.location=V((X-s*.42,ym,H+.09))-d*2.5*cs(R(20))+V((0,0,2.5*sn(R(20)))); g.te=t; mt=(Matrix.Rotation(-s*math.pi/2,3,'Z')@Matrix.Rotation(R(20),3,'X')); bl('Tablero_',t.location+mt@V((0,-1.27,-.035)),(L+.01,2.46,.045),mad('Osc','#4a2f1e','#6d4830',.2),None,0,mt.to_euler())
        if ATRAS[0]:
            cr=t.location+V((0,0,0)); t2=tejas('Tejas',L+.02,2.35,tejaR(),None,cr,(0,0,0),.22,.33,sem+40); t2.rotation_euler=(Matrix.Rotation(s*math.pi/2,3,'Z')@Matrix.Rotation(R(20),3,'X')).to_euler(); tubo('CumbA',[(cr.x,y0,cr.z+.05),(cr.x,ym,cr.z+.04),(cr.x,y1,cr.z+.05)],.12,tejaR(),None,nr=8,nu=8)
            for yy in(y0+.06,y1-.06): xs=sorted([X-s*.05,X+s*3.98]); malla('Hastial',[(xs[0],yy,H-.02),(xs[1],yy,H-.02),(cr.x,yy,cr.z+.03)],[(0,1,2)],m,None,None,False)
            ba=X+s*4.0
            for q in range(max(1,int(L/2.2))): yq=y0+L*(q+.5)/max(1,int(L/2.2)); bl('VanoB',(ba,yq,1.55),(.06,.80,.95),mad('Marco','#5a3a26','#7d5638',.4),None,.02,seg=2); bl('VidB',(ba+s*.02,yq,1.55),(.06,.62,.78),vid(noche),None,0); bl('RepB',(ba+s*.08,yq,1.04),(.22,1.0,.09),cal,None,.01,seg=2)
        vi=Lote(); [vi.caja((X-s*.16,y0+.18+i*.42,H+.075),(.50,.07,.09)) for i in range(int(L/.42))]; vi.sale('Canecillo',mad('Osc','#4a2f1e','#6d4830',.2),.01)
        pl=plan or r.choice(['vpv','pv','vp','vvp','pvv']); n=len(pl); w=L/n; hi=Lote(); g.puertas=[]
        for i,k in enumerate(pl):
            y=y0+w*(i+.5)
            if k=='p': g.puerta(y,r.choice([('Verde','#2f5a4a','#3f7560'),('Barniz','#5c3420','#8a5632'),('Azul','#2c4a72','#40658f'),('Rojo','#6e2a22','#90402f')]),cal)
            else:
                zz=.78; h=1.45; W=min(1.05,w*.62); bl('VanoV',(X+s*.10,y,zz+h/2),(.30,W,h),mat('HuecoV','#15110f',.95),None,.0); bl('VidV',(X-s*.012,y,zz+h/2),(.03,W-.02,h-.02),vid(noche),None,.0); ma=mad('Marco','#5a3a26','#7d5638',.4)
                for q in(-1,1): bl('MarV',(X-s*.03,y+q*(W/2-.03),zz+h/2),(.06,.07,h),ma,None,.008,seg=2)
                bl('MarV',(X-s*.03,y,zz+h/2),(.055,.05,h),ma,None,.008,seg=2); [bl('MarV',(X-s*.03,y,zz+q),(.055,W,.05),ma,None,.008,seg=2) for q in(.03,h*.62,h-.03)]
                e=Lote(); e.caja((X-s*.05,y-W/2-.09,zz+h/2),(.12,.15,h+.24)); e.caja((X-s*.05,y+W/2+.09,zz+h/2),(.12,.15,h+.24)); e.caja((X-s*.06,y,zz+h+.12),(.15,W+.36,.16)); e.sale('Cerco',cal,.015); so=Lote(); so.caja((X-s*.20,y,zz-.07),(.44,W+.30,.13)); so.caja((X-s*.13,y,zz-.18),(.28,W+.18,.10)); so.sale('Repisa',piedra('PiedR','#968c7a','#b9ad94'),.02); reja(hi,s,X-s*.0,y,zz-.0,W+.10,h+.02,.34)
                if flores or r.random()<.35: maceta(X-s*.22,y+r.uniform(-.2,.2),zz,.8,r.randrange(9))
        if r.random()<.8: farolA(hi,X,s,y0+w*(1 if n>1 else .1),2.35,noche)
        hi.sale('Reja',hierro())
    def puerta(g,y,c,cal,w=1.12,h=2.05):
        X,s=g.X,g.s; m=mad(*c); bl('VanoP',(X+s*.10,y,h/2+HA),(.32,w,h),mat('HuecoV','#15110f',.95),None,0)
        for q in(-1,1):
            bl('Hoja',(X-s*.02,y+q*w/4,h/2+HA),(.07,w/2-.012,h),m,None,.01,seg=2)
            for zz,hh in((.46,.62),(1.22,.62),(1.78,.30)): bl('Tablero',(X-s*.06,y+q*w/4,zz+HA),(.03,w/2-.16,hh),m,None,.012,seg=2)
            la=mat('LatV','#a8813c',.4,metal=.85); [esfera('ClavoP',(X-s*.062,y+q*(.06+.13*i),HA+k),.016,la,None,nu=8,nv=6) for i in range(4) for k in(.10,.84,1.58,1.98)]
        toro('Aldaba',(X-s*.085,y+.09,HA+1.12),.05,.010,mat('LatV','#a8813c',.4,metal=.85),None,(R(90),0,R(90)),nu=20,nv=7)
        e=Lote(); e.caja((X-s*.05,y-w/2-.11,h/2+HA),(.14,.20,h)); e.caja((X-s*.05,y+w/2+.11,h/2+HA),(.14,.20,h)); e.caja((X-s*.06,y,h+HA+.10),(.17,w+.44,.20)); e.caja((X-s*.08,y,h+HA+.23),(.22,w+.56,.06)); e.sale('Cerco',cal,.015); bl('Umbral',(X-s*.14,y,HA+.02),(.32,w+.1,.07),piedra('PiedR','#968c7a','#b9ad94'),None,.015,seg=2)
def farolA(L,X,s,y,z,noche=False):
    L.barra((X,y,z+.25),(X-s*.30,y,z+.25),.014); L.barra((X,y,z+.02),(X-s*.24,y,z+.25),.010); x=X-s*.30; L.barra((x,y,z+.25),(x,y,z+.17),.010)
    for a,b in((-1,-1),(1,-1),(1,1),(-1,1)): L.barra((x+a*.055,y+b*.055,z-.12),(x+a*.085,y+b*.085,z+.10),.007,5)
    L.caja((x,y,z-.13),(.13,.13,.02)); L.barra((x,y,z+.10),(x,y,z+.18),.125,8,.02); esfera('FocoA',(x,y,z-.02),(.035,.035,.055),mat('LuzN','#ffc46b',.5,em=5) if noche else mat('FocoO','#d8cba8',.3),None,nu=10,nv=8)
def hoja_m(n='HojM',a='#33591f',b='#6a8f34'): return wm(n,lambda:RL.simple(n,a,b,9,.6).m)
def mata(c,ra,n,m,ta=.05,sem=1,ach=(1,1,1),cae=0):
    """hojas o pétalos sueltos alrededor de c"""
    r=np.random.default_rng(sem); u=r.normal(size=(n,3)); u/=np.linalg.norm(u,axis=1)[:,None]; p=u*(r.uniform(.2,1,n)**.5)[:,None]*ra*np.array(ach); p[:,2]-=cae*(p[:,0]**2+p[:,1]**2); no=u+r.normal(size=(n,3))*.7; no/=np.linalg.norm(no,axis=1)[:,None]; ax=np.cross(no,r.normal(size=(n,3))); ax/=np.linalg.norm(ax,axis=1)[:,None]; bx=np.cross(no,ax); s=ta*r.uniform(.6,1.3,n)[:,None]
    v=np.stack([p-ax*s,p+bx*s*.55+no*s*.15,p+ax*s,p-bx*s*.55+no*s*.15],1).reshape(-1,3)+np.array(c); return malla('Mata',v,np.arange(4*n).reshape(-1,4),m,None,None,False)
def maceta(x,y,z,e=1,k=0,col=None):
    b=wm('Barro',lambda:RL.simple('Barro','#9c5436','#bd7350',6,.9,None,.4,.004).m); loft('MacetaA',[(0,.08*e,.08*e,0),(.02*e,.085*e,.085*e,0),(.15*e,.115*e,.115*e,0),(.155*e,.135*e,.135*e,0),(.20*e,.135*e,.135*e,0),(.20*e,.11*e,.11*e,0),(.17*e,.10*e,.10*e,0)],b,None,22,loc=(x,y,z)); mata((x,y,z+.28*e),.17*e,150,hoja_m(),.040*e,k); mata((x,y,z+.33*e),.17*e,55,mat('PetA'+str(k%3),['#d6304a','#f0a52c','#e65a9a'][k%3],.7),.030*e,k+9)
def buganvilia(X,s,y,z,L=1.9,sem=3,c='#c42a7c'):
    r=random.Random(sem); hj=hoja_m(); p=mat('Bug'+c,c,.7)
    for i in range(16): u=r.random(); yy=y+(u-.5)*L; q=r.uniform(.22,.40); zz=z+.12-1.0*r.random()*abs(sn(u*7+sem)); mata((X-s*.36,yy,zz),q,90,hj,.05,sem*50+i,(.45,1,1)); mata((X-s*.42,yy,zz-.02),q*1.06,190,p,.042,sem*70+i,(.45,1,1))
def arcoA(y,noche=False,hora=2.93):
    """el arco amarillo con su reloj y su campana, cruza la calle; devuelve (reloj, campana)"""
    am=_mur('MuArco','#dca032','#ecbc56',None,peso=.8); cal=_mur('MuCal','#e9dfca','#f5eddc',None,peso=.7); w=AN+AC; A=2.05; H=5.5; g=vac('ArcoA',(0,y,0)); pts=[(-w-.6,0),(-w-.6,H),(w+.6,H),(w+.6,0),(A,0),(A,2.35)]+[(A*cs(a),2.35+A*.95*sn(a)) for a in np.linspace(0,math.pi,25)]+[(-A,2.35),(-A,0)]
    poly('ArcoM',pts,1.7,am,g,b=.03); poly('ArcoB',[((A+.24)*cs(a),2.35+(A*.95+.24)*sn(a)) for a in np.linspace(0,math.pi,29)]+[((A-.02)*cs(a),2.35+(A*.95-.02)*sn(a)) for a in np.linspace(math.pi,0,29)],1.80,cal,g,b=.012)
    for z,d,h in((H,.34,.12),(H-.14,.20,.10),(4.72,.16,.10),(2.30,.14,.12)):
        if z>3: bl('ArcoC',(0,0,z),(2*w+1.2+d*.5,1.7+d,h),cal,g,.02,seg=2)
        else: [bl('ArcoC',(q*(A+(w+.6-A)/2),0,z),(w+.6-A+.12,1.7+d,h),cal,g,.02,seg=2) for q in(-1,1)]
    for q in(-1,1): 
        bl('Pilas',(q*(A+.30),-.88,1.15),(.34,.10,2.3),cal,g,.02,seg=2)
        for x in(1.05,2.45): poly('Nicho',arco(.50,.62),.06,mat('HuecoV','#15110f',.95) if not noche else mat('LuzN','#ffc46b',.5,em=5),g,(q*x,-.855,4.90-.0),b=.004); poly('NichoM',arco(.66,.72),.04,cal,g,(q*x,-.852,4.86),b=.006)
    # torre del reloj
    T0=H+.06; bl('TorR',(0,0,T0+.85),(1.75,1.55,1.7),am,g,.03,seg=2); [bl('ArcoC',(0,0,T0+z),(1.75+d,1.55+d,h),cal,g,.02,seg=2) for z,d,h in((.05,.22,.12),(1.70,.26,.12),(1.60,.12,.08))]
    re=reloj(g,(0,-.80,T0+.86),.62,hora)
    # campanario abierto
    z1=T0+1.76
    for a in(-1,1):
        for b in(-1,1): bl('CamP',(a*.62,b*.52,z1+.55),(.24,.24,1.1),am,g,.02,seg=2)
    bl('ArcoC',(0,0,z1+1.12),(1.62,1.42,.12),cal,g,.02,seg=2); cu=loft('Cupu',[(z1+1.18+.70*sn(a),.68*cs(a),.60*cs(a),0) for a in np.linspace(0,1.45,12)],_mur('MuCup','#d8c8a4','#ece0c4',None,peso=1.),g,32); cil('Linterna',(0,0,z1+1.96),.12,.24,cal,g); br=mat('BronceA','#8f6a34',.38,metal=.9); esfera('Bola',(0,0,z1+2.14),.075,br,g)
    ca=vac('Campana',(0,0,z1+1.0),g); loft('CampanaM',[(-.66,.36,.36,0),(-.62,.36,.36,0),(-.50,.27,.27,0),(-.25,.20,.20,0),(-.08,.16,.16,0),(0,.05,.05,0)],br,ca,32); cil('Yugo',(0,0,.04),.05,1.1,mad('Osc','#4a2f1e','#6d4830',.2),ca,rot=(0,R(90),0)); esfera('Badajo',(0,0,-.66),.07,hierro(),ca)
    return re,ca
def volcanA(y=420,x=30,al=150,ra=260):
    m=wm('VolA',lambda:(lambda g:g.fin(g.mz(g.rg(g.ru(g.P,.02,8,.6),.35,.65),g.mz(g.rg(g.eje(g.P,2),30,125),'#3f5f42','#68756c'),'#557055'),1.).bruma(1100,'#a9c3dc',.9).m)(G('VolA'))); v=[];K=140;J=60; r=random.Random(3); f=[(r.uniform(0,tau),r.choice([9,13,17,23,31])) for _ in range(7)]
    for j in range(J):
        u=j/(J-1); rr=ra*(1-u)**1.45+ra*.012*(1-u)+1
        for i in range(K): a=tau*i/K; k=1+(.075*sum(sn(n*a+p+3*u)/n**.35 for p,n in f)/1.6)*(1-.4*u); v.append((x+rr*k*cs(a),y+rr*k*sn(a),-6+al*u))
    return malla('VolcA',v,rejilla(K,J),m)
def calle(y0=-9,y1=30,col=None,noche=False,arco_=13.5,hora=2.93,vol=True,atras=None):
    """arma la calle completa; devuelve dict con las casas, el reloj y la campana"""
    ATRAS[0]=(not vol) if atras is None else atras
    empedrado(y0,y1); [lajas(s,y0,y1) for s in(-1,1)]
    col=col or {}; C={}; pl=[(-1,-9,-3.6,'ocre',1,'vpv'),(-1,-3.6,.6,'crema',2,'vp'),(-1,.6,5.4,'azul',3,'vpv'),(-1,5.4,12.6,'rojo',4,'vvpv'),(1,-9,-4.2,'verde',5,'vpv'),(1,-4.2,1.6,'mel',6,'vpv'),(1,1.6,6.4,'crema',7,'vpv'),(1,6.4,12.6,'ocre',8,'vpvv'),(-1,14.5,22,'crema',9,'vpvv'),(1,14.5,22,'rosa',10,'vpvv'),(-1,22,30,'verde',11,'vpvv'),(1,22,30,'azul',12,'vpvv')]
    for i,(s,a,b,c,se,p) in enumerate(pl): C[i]=Casa(s,a,b,col.get(i,c),3.25+.35*sn(se*2.3),se,noche,p,flores=i in(2,5))
    re,ca=arcoA(arco_,noche,hora); buganvilia(-(AN+AC),-1,-2.0,3.2,2.6,3); buganvilia(AN+AC,1,4.9,3.35,2.2,5,'#e0642c')
    if vol: volcanA(); fondo()
    pistas(); return dict(C=C,re=re,ca=ca)
def fondo():
    """techos y árboles del resto del pueblo, detrás de las fachadas y al final de la calle"""
    r=random.Random(8); L=Lote()
    for k in range(70):
        x=r.uniform(-60,60); y=r.uniform(33,95)
        if abs(x)<3.6 and y<60: x+=9*(1 if x>0 else -1)
        w,d,h=r.uniform(5,9),r.uniform(5,8),r.uniform(2.8,3.6); a,b,z=MUR[r.choice(list(MUR))]; bl('CasaF',(x,y,h/2),(w,d,h),mat('F'+a,b,.95),None,0); poly('TechoF',[(-d/2-.4,0),(d/2+.4,0),(0,1.5)],w+.6,tejaR(),None,(x,y,h),(0,0,R(90)),0)
    me=RL.arbol_malla('ArbA',5,5.2,G('hA') and RL.hojas('HArb','#2f5a22','#5c8234','#7a8f3c',1500),RL.simple('TArb','#5b4a38','#7d6a52',5),.20,7000)
    for k in range(34): x=r.uniform(-55,55); y=r.uniform(31,100); RL.clon(me,(x+(6 if abs(x)<4 else 0),y,0),r.uniform(.8,1.5),r.uniform(0,6))
    for x,y,e in((-9.5,3,1.2),(10.5,9,1.3),(-10,17,1.4),(10,20,1.2),(9.8,-3,1.1)): RL.clon(me,(x,y,0),e,x)
    malla('SueloF',[(-300,24,-.06),(300,24,-.06),(300,420,-.06),(-300,420,-.06)],[(0,1,2,3)],RL.simple('PastoF','#5e6f3c','#83844e',.3,.95).m,None,None,False)
def boton(loc,ra,c='#b5372c',rot=(0,0,0),p=None):
    m=mat('Bot'+c,c,.28,coat=.7); g=vac('Boton',loc,p); g.rotation_euler=rot; loft('Bt',[(0,ra*.96,ra*.96,0),(.02,ra,ra,0),(.07,ra,ra,0),(.09,ra*.94,ra*.94,0),(.085,ra*.80,ra*.80,0),(.055,ra*.70,ra*.70,0),(.055,ra*.02,ra*.02,0)],m,g,48); [cil('BtH',(a*ra*.24,b*ra*.24,.058),ra*.105,.012,mat('BtHo','#1a0f0d',.9),g,nu=16) for a in(-1,1) for b in(-1,1)]; return g
def pistas():
    """cosas de una casa grande metidas en el pueblo: botón, dedal, fósforo, tapita"""
    boton((.75,-1.2,.03),.44); de=mat('Dedal','#c9c4b8',.3,metal=.95,bump=.8,bumpe=60); loft('DedalM',[(0,.23,.23,0),(.03,.24,.24,0),(.06,.22,.22,0),(.34,.185,.185,0),(.36,.20,.20,0),(.36,.17,.17,0),(.30,.165,.165,0)],de,None,36,loc=(AN+AC-.32,.35,HA)); mata((AN+AC-.32,.35,HA+.62),.30,420,hoja_m(),.055,31); mata((AN+AC-.32,.35,HA+.68),.31,120,mat('PetA1','#f0a52c',.7),.045,32)
def luz_dia(k=1,elev=40,rot=205,nubes=.42,sem=2.):
    RL.cielo(elev,rot,.15*k,nubes,1.,sem,5.2*k,'#ffe2b8')
