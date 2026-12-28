"""Cangrejos ermitaños de juguete y lo que usan de concha. Miran a -Y."""
from gallo import *
import lib
class Cangrejo:
    """root > cu (cuerpo) ; pinzas, patas y ojos se mueven con pinza(), pata(), mira(), parp()"""
    def __init__(g,e=1.,c='#e2683a',c2='#f7bd82',alto=.55,desnudo=False,rod=.10):
        g.e=e; g.rod=rod; m=pinta('Can'+c,c,.42,.16,4,.35); m2=pinta('Can2'+c2,c2,.5,.12,5,.3); g.m,g.m2=m,m2; ne=mat('OjoN','#1c1214',.12,coat=1); es=mat('Escl','#fffaf2',.25,coat=.8); br=mat('Brillo','#ffffff',.3,em=2.5)
        g.root=vac('Cang'); g.root.scale=(e,)*3; g.cu=vac('CanCu',(0,0,alto),g.root); g.alto=alto
        superel('Capa',(0,-.06,.02),(.40,.33,.25),m,g.cu,2.3,f=lambda q:np.array([q[0]*(1-.16*max(0,-q[1])),q[1],q[2]*(1+.10*max(0,-q[1]))]))
        superel('Panz',(0,-.09,-.10),(.33,.28,.17),m2,g.cu,2.2)
        r=random.Random(5)
        for i in range(16): a=r.uniform(0,tau); q=r.uniform(.25,.8); x,y=.36*q*cs(a),-.06+.28*q*sn(a); zz=.02+.25*(1-q**2.3)**(1/2.3); esfera('Pec',(x,y,zz-.004),(.022+.014*r.random(),)*2+(.010,),m2,g.cu,nu=12,nv=7)
        g.ojos=[]
        for s in(-1,1):
            o=vac('COj',(s*.165,-.30,.17),g.cu); tubo('Ped',[(0,.05,-.06),(s*.01,0,.08),(s*.02,-.03,.20)],[.050,.036,.034],m,o,nu=12); q=vac('COb',(s*.022,-.045,.275),o); esfera('Ob',(0,0,0),(.128,.104,.142),es,q,nu=28,nv=18); pu=vac('Pu',(0,-.058,0),q); esfera('On',(0,0,0),(.074,.056,.090),ne,pu,nu=22,nv=14); esfera('Br',(-.026,-.049,.036),(.023,.011,.028),br,pu,nu=10,nv=7); esfera('Br',(.022,-.051,-.028),(.011,.006,.014),br,pu,nu=8,nv=6)
            pa=esfera('CPar',(0,.004,0),(.141,.121,.156),m,q,nu=32,nv=20,mitad=1); pa.rotation_euler=(R(20),0,0); g.ojos.append((s,o,q,pu,pa))
        g.boca=Tubo('CBo',mat('BocaC','#6e2418',.5),g.cu,14,8); g.boc(.5)
        for s in(-1,1): g.__dict__.setdefault('ant',[]).append((s,Tubo('Ante_',m2,g.cu,16,7))); esfera('Mej',(s*.235,-.315,-.005),(.055,.022,.036),rubor('RubC','#ff8f6b'),g.cu,(0,0,s*R(34)),nu=20,nv=12)
        g.antena(0)
        g.pz=[]
        for s,k in((-1,1.62),(1,1.10)):
            br_=Tubo('CBr',m,g.cu,16,14); h=vac('CPi',(0,0,0),g.cu); h.rotation_mode='QUATERNION'; h.scale=(k,)*3
            loft('Palm',suaviza([(-.03,.045,.045,0),(.04,.095,.080,0),(.15,.135,.100,0),(.26,.120,.090,0),(.32,.085,.065,0)],20),m,h,26); fi=vac('CFi',(.045,0,.27),h); mo=vac('CMo',(-.055,0,.25),h)
            loft('Ded',suaviza([(-.03,.070,.066,0,.0),(.06,.066,.058,0,.020),(.16,.044,.040,0,.010),(.25,.008,.008,0,-.040)],18),m,fi,18); loft('Ded',suaviza([(-.03,.056,.054,0,.0),(.06,.050,.046,0,-.026),(.15,.034,.030,0,-.018),(.23,.007,.007,0,.030)],18),m2,mo,18)
            for q,x in((.05,-.045),(.11,-.034),(.165,-.032)): esfera('Dient',(x+.02,0,q),(.016,.018,.014),es,fi,nu=8,nv=6)
            g.pz.append((s,br_,h,mo)); esfera('Codo',(0,0,0),(.084,)*3,m,g.cu,nu=16,nv=10).name='Codo%d'%s
        g.codo={s:next(o for o in g.cu.children if o.name.startswith('Codo%d'%s)) for s in(-1,1)}
        g.pinza(-1,(-.50,-.56,-.10),(.10,-.75,.75),26); g.pinza(1,(.46,-.54,-.14),(-.10,-.8,.55),22)
        g.pt=[(s,i,Tubo('CPa',m,g.root,20,12)) for s in(-1,1) for i in(0,1)]
        for s in(-1,1):
            for i in(0,1): g.pata(s,i)
        if desnudo: g.cola()
    def antena(g,t):
        for s,T_ in g.ant: w=.06*sn(t*2.3+s); T_.pon([(s*.05,-.375,.09),(s*.07,-.49,.30+w),(s*.17,-.60,.52+w),(s*.36,-.70,.60+2*w)],[.016,.012,.009,.003])
    def boc(g,s=.7,an=.125):
        g.boca.pon([(x*an,-.385+.30*(x*an)**2*4,-.015+s*.045*(x*x-.4)*2) for x in np.linspace(-1,1,6)],[.006,.012,.015,.015,.012,.006])
    def pinza(g,s,p,d,abre=16,codo=None):
        """p: muñeca (en coordenadas del cuerpo); d: hacia dónde apunta; abre: grados"""
        _,T_,h,mo=[q for q in g.pz if q[0]==s][0]; a=V((s*.25,-.32,.03)); p=V(p); c=V(codo) if codo else V((s*.56,-.46,-.03)); T_.pon([a,(a+c)/2+V((0,0,.02)),c,(c+p)/2,p],[.080,.078,.078,.070,.064]); g.codo[s].location=c; h.location=p; z=V(d).normalized(); x=V((-s,0,.45)); x=(x-z*x.dot(z)).normalized(); y=z.cross(x); h.rotation_quaternion=Matrix((x,y,z)).transposed().to_quaternion(); mo.rotation_euler[1]=R(-abre)
    def pata(g,s,i,pie=None,rod=None):
        """pie en coordenadas de root (z=0 es el piso)"""
        A=V((s*.29,-.17+.135*i,g.alto-.09)); pie=V(pie) if pie else V((s*(.72+.06*i),-.42+.46*i,0)); k=(A+pie)/2; k=V((k.x+s*.20,(-.27 if i==0 else -.05),g.alto+ (g.rod if rod is None else rod))); T_=[q for q in g.pt if q[0]==s and q[1]==i][0][2]; T_.pon([A,A.lerp(k,.55)+V((0,0,.03)),k,k.lerp(pie,.45)+V((s*.015,0,0)),pie+V((0,0,.03))],[.070,.080,.074,.060,.030])
    def mira(g,x=0,z=0):
        for s,o,q,pu,pa in g.ojos: pu.location=(x*.040,-.058+.014*abs(x),z*.044)
    def parp(g,c,tri=0):
        """c 0 abierto, 1 cerrado; tri>0 párpado triste"""
        for s,o,q,pu,pa in g.ojos: pa.rotation_euler=(R(-16+80*c),R(s*22*tri),0)
    def cola(g):
        """panza blanda, enrollada"""
        p=pinta('Blanda','#f0b9a0',.45,.10,4,.25); P=[(0,.18,.0),(0,.42,.05),(.04,.66,.02),(.14,.84,-.10),(.26,.88,-.24),(.32,.78,-.33)]; g.col=tubo('Cola',P,[.22,.235,.20,.15,.10,.05],p,g.cu,nr=40,nu=20)
        for i in range(5): u=i/5; a=V(P[0]).lerp(V(P[3]),u); 
    def vida(g,t,s=0):
        g.antena(t+s); g.cu.location[2]=g.alto+.012*sn(t*2.2+s); c=max(pul((t+s*1.3)%5.2,x,x+.06,.06) for x in(1.1,3.7)); g.parp(c)
# ---------- lo que usan de concha (boca hacia -Y, centro en el cuerpo)
def _tubo_c(g,n,an,m,loc,inc=0,nu=48):
    q=vac(n,loc,g.cu); q.rotation_euler=(R(-90+inc),0,0); loft(n+'M',an,m,q,nu,tapa=False); return q
def latam():
    def f():
        g=G('LataM'); P=g.nd('ShaderNodeTexCoord').outputs['Object']; o=g.rg(g.ru(P,5,7,.68),.46,.60); c=g.mz(g.rg(g.ru(P,24,5),.4,.7),'#7e3b1c','#b4642c'); g.fin(g.mz(o,'#b9bfc2',c),g.ma('ADD',.32,g.ma('MULTIPLY',o,.58)),g.bu(g.ma('ADD',g.ru(P,40,5),g.ma('MULTIPLY',o,.8)),.35,.006),metal=g.ma('SUBTRACT',.9,g.ma('MULTIPLY',o,.8))); return g.m
    return wm('LataM',f)
def anillos(L,r,n=5,k=.012,esp=.02,fondo=True):
    """cilindro con costillas: por fuera de z=0 (boca) a z=L y por dentro de regreso"""
    a=[(0,r-esp,r-esp,0),(-.008,r,r,0),(.0,r+k,r+k,0),(.02,r+k,r+k,0),(.03,r,r,0)]
    for i in range(n): z=L*(i+1)/(n+1); a+=[(z-.03,r,r,0),(z-.012,r+k,r+k,0),(z+.012,r+k,r+k,0),(z+.03,r,r,0)]
    a+=[(L-.03,r,r,0),(L-.02,r+k,r+k,0),(L,r+k,r+k,0),(L,r-.01,r-.01,0),(L-.02,r-.02,r-.02,0),(L-.02,.002,.002,0)]
    return a
def lata(p=None,loc=(0,0,0),r=.52,L=1.05,rot=(0,0,0)):
    q=vac('Lata',loc,p); q.rotation_euler=rot; m=latam(); loft('LataE',anillos(L,r),m,q,56,tapa=False); loft('LataI',[(0,r-.02,r-.02,0),(L-.05,r-.02,r-.02,0),(L-.05,.002,.002,0)],mat('LataDen','#2a1c14',.8),q,48,tapa=False); a=[(cs(t)*(r+.02),sn(t)*(r+.02)+0,.16+0*t) for t in(0,)]
    e=pinta('EtqL','#d8483a',.6,.10,3,.2); loft('EtqE',[(L*.36,r+.006,r+.006,0),(L*.36,r+.009,r+.009,0),(L*.80,r+.009,r+.009,0),(L*.80,r+.006,r+.006,0)],e,q,56,tapa=False); return q
def con_lata(g): q=lata(g.cu,(0,.075,-.0)); q.rotation_euler=(R(-90+7),0,0); g.con=q; return g
def con_barril(g):
    q=vac('Barril',(0,.075,0),g.cu); q.rotation_euler=(R(-90+6),0,0); m=madera('MadBa','#8f5a34'); P=suaviza([(0,.47,.47,0),(.35,.56,.56,0),(.70,.58,.58,0),(1.05,.56,.56,0),(1.35,.47,.47,0)],24); loft('BarM',[(0,.44,.44,0)]+P+[(1.35,.40,.40,0),(1.32,.002,.002,0)],m,q,20,tapa=False); loft('BarI',[(0,.44,.44,0),(.7,.54,.54,0),(1.25,.42,.42,0),(1.25,.002,.002,0)],mat('LataDen','#2a1c14',.8),q,32,tapa=False); h=mat('HieBa','#5a5750',.5,metal=.8)
    for z,r in((.10,.505),(.36,.572),(1.0,.572),(1.27,.505)): loft('Aro',[(z-.035,r,r,0),(z-.035,r+.014,r+.014,0),(z+.035,r+.014,r+.014,0),(z+.035,r,r,0)],h,q,48,tapa=False)
    g.con=q; return g
def con_tinaco(g):
    q=vac('Tinaco',(0,.075,.04),g.cu); q.rotation_euler=(R(-90+6),0,0); m=pinta('TinA','#2c6fa3',.45,.12,2,.25); a=[(0,.47,.47,0),(0,.50,.50,0),(.06,.51,.51,0),(.10,.58,.58,0)]
    for i in range(5): z=.18+.24*i; a+=[(z,.60,.60,0),(z+.05,.635,.635,0),(z+.12,.635,.635,0),(z+.17,.60,.60,0)]
    a+=[(1.40,.58,.58,0),(1.50,.46,.46,0),(1.55,.20,.20,0),(1.55,.002,.002,0)]; loft('TinM',a,m,q,56,tapa=False); loft('TinI',[(0,.47,.47,0),(.12,.55,.55,0),(1.36,.55,.55,0),(1.36,.002,.002,0)],mat('LataDen','#2a1c14',.8),q,40,tapa=False); g.con=q; return g
def con_olla(g): q=olla(g.cu,(0,.075,0),1.42); q.rotation_euler=(R(90+7),0,0); q.location=(0,.085+.44*1.42,.02); g.con=q; return g
def con_tubo(g):
    q=vac('TuboC',(0,.075,.02),g.cu); q.rotation_euler=(R(-90+5),0,0); m=wm('CemT',lambda:RL.simple('CemT','#8f8c84','#b9b4a6',3,.92,None,.5,.015).m); loft('TubC',[(0,.47,.47,0),(0,.60,.60,0),(.16,.60,.60,0),(.18,.57,.57,0),(1.62,.57,.57,0),(1.62,.47,.47,0)],m,q,56,tapa=False); loft('TubI',[(0,.472,.472,0),(1.6,.472,.472,0),(1.6,.002,.002,0)],mat('LataDen','#2a1c14',.8),q,48,tapa=False); g.con=q; return g
def caracol(p=None,loc=(0,0,0),e=1.,rot=(R(90),0,0),rota=False):
    """concha de caracol en espiral; la boca (radio .5) mira a -Y y la punta queda atrás y arriba"""
    g=vac('Caracol',loc,p); g.scale=(e,)*3; g.rotation_euler=rot
    q=G('Concha'); uv=q.nd('ShaderNodeUVMap').outputs[0]; u,v_=q.eje(uv,0),q.eje(uv,1); P=q.nd('ShaderNodeTexCoord').outputs['Object']; ray=q.rg(q.ma('ADD',q.ma('SINE',q.ma('MULTIPLY',v_,150.)),q.ma('MULTIPLY',q.ru(P,3,4),1.2)),.3,1.1); c=q.mz(q.rg(q.ru(P,2.2,5),.35,.7),'#f3dcb4','#fbf0d8'); c=q.mz(q.ma('MULTIPLY',ray,.8),c,'#c9743c'); q.fin(c,.42,q.bu(q.ma('SINE',q.ma('MULTIPLY',v_,420.)),.22,.02),Coat_Weight=.35)
    N,K=230,30; V_=[];UV=[]; T1=tau*3.1; b=.205
    for j in range(N):
        t=T1*(1-j/(N-1)); k=math.exp(-b*(T1-t)); r=.52*k; Rr=.56*k; a=-(T1-t); ce=V((Rr*sn(a)*0+.0,0,0)); ce=V((-.56+Rr*cs(a)+.0,.62*(1-k)*1.9,Rr*sn(a))); ta=V((-sn(a),-.0,cs(a)))
        n1=V((cs(a),0,sn(a))); n2=V((0,1,0))
        for i in range(K+1): f=tau*i/K; V_.append(ce+n1*r*cs(f)*1.0+n2*r*sn(f)*1.12); UV.append((i/K,j/(N-1)))
    F=[]
    for j in range(N-1):
        for i in range(K): a=j*(K+1)+i; F.append((a,a+1,a+K+2,a+K+1))
    o=malla('Conch',V_,F,q.m,g,UV); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.045; s.offset=-1
    if rota:
        def sup(j,f): t=T1*(1-(N-1-j)/(N-1)) if 0 else T1*(1-(N-1-j)/(N-1)); k=math.exp(-b*(T1-t)); r=.52*k*1.012; Rr=.56*k; a=-(T1-t); return V((-.56+Rr*cs(a),.62*(1-k)*1.9,Rr*sn(a)))+V((cs(a),0,sn(a)))*r*cs(f)+V((0,1,0))*r*sn(f)*1.12
        m=mat('Grieta','#2a180c',1)
        for f0,w in((1.15,1.),(2.0,.7)): tubo('Gri',[sup(N-1-int(6*i*w),f0+.16*(1 if i%2 else -1)*(1-i/9)) for i in range(9)],[.020,.022,.018,.020,.015,.016,.010,.008,.002],m,g,nr=60,nu=6)
    return g
def bote(p=None,loc=(0,0,0),e=1.,c='#2f8f8a'):
    """lancha de pescador; quilla hacia abajo, proa en -Y"""
    g=vac('Bote',loc,p); g.scale=(e,)*3; K,J=36,9
    def sec(u,q,o=0): w=.62*(1-max(0,u)**2.4*.98)*(1-.18*max(0,-u)**3)-o; al=.44+.22*max(0,u)**2.2; return V((max(0,w*(q**.55)),-(u*1.7*(1-o*.12)+.10*q*max(0,u)),-.32+(al+.32)*q+.22*max(0,u)**3*(1-q)))
    for nm,o,m in(('BotE',0,pinta('Bote'+c,c,.55,.2,2,.3)),('BotI',.05,pinta('BotI','#e9d9b4',.7,.15,3))):
        v=[];F=[]
        for s in(1,-1):
            a=len(v)
            for j in range(J):
                for i in range(K): p_=sec(-1+2*i/(K-1),j/(J-1),o); v.append((s*p_.x,p_.y,p_.z+(.045 if o else 0)))
            for q in rejilla(K,J,False): q=tuple(a+k for k in q); F.append(q if (s>0)==bool(o) else q[::-1])
        malla(nm,v,F,m,g)
    ma=madera('MadBo','#8a5a38')
    for s in(-1,1): tubo('BorB',[V((s*max(0,q.x-.025),q.y,q.z+.03)) for q in(sec(u,1) for u in 1-(1-np.linspace(0,1,30))**1.5*2)],.05,ma,g,nu=12)
    q=sec(-1,1); bl('PopB',(0,1.68,.08),(q.x*1.75,.07,.74),pinta('Bote'+c,c,.55,.2,2,.3),g,.02); return g
def con_bote(g):
    """la lancha volteada encima, como sombrero"""
    q=bote(g.cu,(0,.30,.52),1.05); q.rotation_euler=(R(-9),R(180),0); g.con=q; return g
def campanario(p=None,loc=(0,0,0),noche=False,W=4.4,H=7.4):
    """torre de iglesia hueca: abajo un portal en arco por donde se asoma el cangrejo; devuelve (torre, campana)"""
    g=vac('Campanario',loc,p); mu=_mur_('MuCamp','#efe3c8','#f8f0de'); cal=_mur_('MuAma','#dca032','#ecbc56'); w=W/2; A=1.45; hz=1.75
    pts=[(-w,0),(-w,H),(w,H),(w,0),(A,0),(A,hz)]+[(A*cs(a),hz+A*sn(a)) for a in np.linspace(0,math.pi,25)]+[(-A,hz),(-A,0)]
    poly('CaF',pts,.42,mu,g,(0,-w+.21,0),b=.03); bl('CaB',(0,w-.21,H/2),(W,.42,H),mu,g,.03,seg=2); [bl('CaS',(s*(w-.21),0,H/2),(.42,W-.84,H),mu,g,.0) for s in(-1,1)]; bl('CaT',(0,0,H-.1),(W-.8,W-.8,.2),mu,g,0)
    poly('CaA',[((A+.26)*cs(a),hz+(A+.26)*sn(a)) for a in np.linspace(0,math.pi,29)]+[((A-.01)*cs(a),hz+(A-.01)*sn(a)) for a in np.linspace(math.pi,0,29)],.10,cal,g,(0,-w-.03,0),b=.01); [bl('CaA',(s*(A+.125),-w-.03,hz/2),(.27,.10,hz),cal,g,.01,seg=2) for s in(-1,1)]
    for z,d,h in((H*.56,.22,.16),(H*.56+.18,.36,.10),(H,.30,.18),(H+.18,.46,.12)): bl('CaC',(0,0,z),(W+d,W+d,h),cal,g,.02,seg=2)
    for s in(-1,1):
        for t in(-1,1): bl('CaP',(s*(w-.10),t*(w-.10),H*.28),(.34,.34,H*.56),cal,g,.03,seg=2); bl('CaP',(s*(w-.10),t*(w-.10),H*.80),(.30,.30,H*.38),cal,g,.03,seg=2)
    poly('CaV',arco(.95,1.55),.10,mat('LuzN','#ffc46b',.5,em=5) if noche else mat('HuecoV','#15110f',.95),g,(0,-w-.01,H*.70),b=.004); poly('CaVm',arco(1.22,1.72),.06,cal,g,(0,-w-.0,H*.70-.06),b=.006)
    z0=H+.24; q=1.5; hh=2.3
    for s in(-1,1):
        for t in(-1,1): bl('CaQ',(s*q,t*q,z0+hh/2),(.62,.62,hh),mu,g,.03,seg=2)
    for a in range(4): poly('CaQa',[(-1.2,hh-.05),(-1.2,hh-1.15)]+[(-1.19*cs(b),hh-1.15+.95*sn(b)) for b in np.linspace(0,math.pi,17)][1:-1]+[(1.2,hh-1.15),(1.2,hh-.05)],.40,mu,g,(1.58*sn(a*math.pi/2),-1.58*cs(a*math.pi/2),z0),(0,0,a*math.pi/2),0)
    for z,d,h in((z0+hh,.30,.16),(z0+hh+.15,.50,.10)): bl('CaC',(0,0,z),(3.62+d,3.62+d,h),cal,g,.02,seg=2)
    z1=z0+hh+.2; loft('CaCu',[(z1+1.75*sn(a),1.72*cs(a),1.72*cs(a),0) for a in np.linspace(0,1.45,14)],_mur_('MuCupC','#b8553a','#cf7350'),g,40); cil('CaL',(0,0,z1+1.9),.22,.5,cal,g); esfera('CaBo',(0,0,z1+2.25),.14,mat('BronceA','#8f6a34',.38,metal=.9),g); la=mat('BronceA','#8f6a34',.38,metal=.9); tubo('CaCr',[(0,0,z1+2.3),(0,0,z1+2.95)],.035,la,g,nu=8); tubo('CaCr',[(-.2,0,z1+2.7),(.2,0,z1+2.7)],.035,la,g,nu=8)
    ca=vac('CampanaG',(0,0,z0+hh-.25),g); loft('CampG',suaviza([(-1.35,.78,.78,0),(-1.25,.76,.76,0),(-1.0,.56,.56,0),(-.5,.42,.42,0),(-.16,.34,.34,0),(-.02,.10,.10,0)],26),la,ca,40); cil('YugG',(0,0,.05),.08,2.5,madera('MadBo','#8a5a38'),ca,rot=(0,R(90),0)); esfera('BadG',(0,0,-1.36),.14,mat('Hierro','#57606e',.4,.1),ca); return g,ca
def _mur_(n,a,b): return AN_._mur(n,a,b,None,peso=.8)
