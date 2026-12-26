"""Muñecos de juguete: Lía, Domingo y la gente del pueblo. Miran a -Y."""
from mundo import *
def superel(n,loc,r,m,p=None,e=2.7,rot=(0,0,0),nu=48,nv=30,f=None):
    v=[]
    for j in range(nv):
        a=math.pi*j/(nv-1)
        for i in range(nu):
            b=tau*i/nu; d=np.array([sn(a)*cs(b),sn(a)*sn(b),cs(a)]); k=(np.abs(d)**e).sum()**(-1/e); q=d*k; 
            if f: q=f(q)
            v.append(q)
    return malla(n,np.array(v),[q[::-1] for q in rejilla(nu,nv)],m,p,None,True,loc,rot,r)
def tela(n,img,esc=(1,1)): return mat(n,'#fff',.85,img=T+img,esc=esc,bump=.35,bumpe=40)
class Muneco:
    """huesos: root > cad > tor > cab ; brazos y piernas de tubo que siguen a la mano y al pie"""
    def __init__(g,n,piel='#c98a5e',pelo='#2f1d18',ropa='#3f5fa0',manga=None,bota='#7a3f2e',alto=1,ancho=1,peinado=None,falda=False,barba=None,sombrero=None,ojo=1):
        lib.GENTE.append(g); g.n=n; g.alto=alto; P=mat('Piel'+piel,piel,.5,sss=.12,bump=.06,bumpe=30); g.P=P; Pe=pinta('Pelo'+pelo,pelo,.6,.2,5,.5); g.Pe=Pe; R_=ropa if not isinstance(ropa,str) else pinta('Ropa'+ropa,ropa,.85,.12,3,.3); Mg=manga or R_; B=pinta('Bota'+bota,bota,.45,.12)
        g.root=vac(n); g.root.scale=(alto,)*3; g.cad=vac(n+'cad',(0,0,.40),g.root); g.tor=vac(n+'tor',(0,0,.0),g.cad); g.cab=vac(n+'cab',(0,0,.47),g.tor)
        w=ancho; g.w=w
        g.cuerpo=loft('Cuer',[(-.10,.235*w,.19*w,0),(-.04,.265*w,.215*w,0),(.1,.25*w,.205*w,0),(.3,.205*w,.17*w,0),(.42,.165*w,.14*w,0),(.47,.09,.09,0)],R_,g.tor,36,uvk=(4,3),exp=.85)
        if falda: loft('Falda',[(-.24,.36*w,.32*w,0),(-.22,.37*w,.33*w,0),(.0,.27*w,.23*w,0),(.1,.24*w,.2*w,0)],falda,g.tor,40,uvk=(6,3))
        g.cc=(0,0,.335); superel('Cab',g.cc,(.345,.305,.325),P,g.cab,2.5,f=lambda q:np.array([q[0]*(1-.07*max(0,q[2])+.05*math.exp(-((q[2]+.35)/.3)**2)),q[1],q[2]]))
        for s in(-1,1): esfera('Ore',(s*.345,.02,.30),(.04,.055,.07),P,g.cab)
        esfera('Nar',(0,-.315,.285),(.034,.03,.028),mat('Nar'+piel,piel,.45,sss=.1),g.cab,nu=16,nv=12)
        neg=mat('OjoN','#1c1214',.12,coat=1); bl_=mat('Brillo','#ffffff',.3,em=2.5); g.ojos=[]
        for s in(-1,1):
            o=vac('Ojo',(s*.125*1,-.285,.345),g.cab); o.rotation_euler[2]=s*R(14); esfera('Ob',(0,0,0),(.057*ojo,.026,.074*ojo),mat('Escl','#fffaf2',.25,coat=.8),o); pu=vac('Pu',(0,-.012,0),o); esfera('On',(0,-.0,-.004),(.046*ojo,.021,.063*ojo),neg,pu); esfera('Oi',(0,-.006,-.026*ojo),(.032*ojo,.017,.03*ojo),mat('Iri','#7a4524',.2,coat=1),pu)
            esfera('Br',(-.014,-.020,.026),(.014,.007,.018),bl_,pu,nu=12,nv=8); esfera('Br',(.014,-.021,-.022),(.007,.004,.009),bl_,pu,nu=10,nv=7); g.ojos.append((s,o,pu))
            esfera('Rub',(s*.215,-.232,.235),(.058,.02,.036),rubor('Rubor','#e8694f'),g.cab,(0,0,s*R(38)),nu=20,nv=12)
        g.cej=[]
        for s in(-1,1): q=vac('Cej',(s*.125,-.306,.465),g.cab); tubo('Cj',[(-.05,.006,-.004),(0,-.008,.01),(.05,.006,-.004)],[.008,.014,.008],Pe,q,nu=8); g.cej.append((s,q))
        g.boca=Tubo('Boca',mat('BocaL','#7a2c2a',.5),g.cab,16,8); g.bint=esfera('BInt',(0,-.292,.185),(.001,.001,.001),mat('BocaI','#5a1820',.6),g.cab); g.boc(.6,0)
        g.br=[];g.pi=[]
        for s in(-1,1):
            g.br.append((s,Tubo('Bra',Mg,g.tor,16,14,uvk=(2,3)),superel('Man',(0,0,0),(.062,.058,.07),P,g.tor,2.4,nu=20,nv=14),esfera('Pul',(0,0,0),(.022,.022,.04),P,g.tor,nu=12,nv=8)))
            g.pi.append((s,Tubo('Pier',pinta('Pant'+n,'#4a3b52' if falda else '#3f5fa0',.85) if falda else R_,g.root,12,14),superel('Bot',(0,0,0),(.085,.13,.075),B,g.root,2.6,nu=24,nv=16)))
        [g.mano(s,(s*(.30*w+.09),-.10,.13) if falda and lib.__dict__.get('FALDA') else (s*.33,-.05,.05)) for s in(-1,1)]; g.pie(-1,(-.12,0,0)); g.pie(1,(.12,0,0))
        if peinado: peinado(g)
        if barba: barba(g)
        if sombrero: sombrero(g)
    def boc(g,sonr=.5,abre=0,ancho=.075):
        """labio de arriba + interior que sigue la curva de la cara y no pasa de la barbilla"""
        ab=max(0,abre); h=.043*(1-math.exp(-1.3*ab)); o=min(1,ab/.35); s=sonr*(1-o)+(-.30+.25*sonr)*o; an=ancho*(1-.12*o)
        yc=lambda z:-.305*max(.02,1-abs((z-.335)/.325)**2.5)**.4
        P_=[]
        for x in np.linspace(-1,1,7):
            z=.185+s*.03*(x*x-.5)*2+.006*o; P_.append((x*an,yc(z)-.0135+.8*(x*an)**2,z))
        g.boca.pon(P_,[.004,.009,.011,.011,.011,.009,.004]); g.bint.scale=(an*.80,.013,max(.001,h)); zc=P_[3][2]-h*.80; z1,z0=zc+h*.6,zc-h*.6; g.bint.location=(0,yc(zc)-.004,zc); g.bint.rotation_euler=(math.atan2(yc(z0)-yc(z1),max(1e-4,z1-z0)) if h>.004 else 0,0,0)
    def mano(g,s,p,codo=None,rot=(0,0,0)):
        """p: posición de la mano en el tronco (coords de tor)"""
        g.__dict__.setdefault('ult',{})[s]=(tuple(p),tuple(codo) if codo else None,rot)
        a=V((s*.185*g.w,0,.355)); p=V(p); d=p-a; L=.44; k=L*L-d.length_squared; k=(.5*(k+(k*k+.0004)**.5))**.5*.5; c=codo or V((s*.6,.35,-.7)); n=V(c)-d*(V(c).dot(d)/max(1e-6,d.length_squared)); n=n.normalized() if n.length>1e-5 else V((0,0,-1)); m=(a+p)/2+n*k
        _,t,h,pu=[q for q in g.br if q[0]==s][0]; e=p-d.normalized()*.03; t.pon([a-V((s*.05,0,0)),a+(m-a)*.45+n*k*.12,m,p-(p-m)*.4+n*k*.1,e],[.085,.082,.072,.07,.078]); h.location=p+(p-m).normalized()*.035; h.rotation_euler=(p-m).to_track_quat('Z','Y').to_euler(); f=(p-m).normalized(); pu.location=p+f*.05+V((-s*.045,-.035,0)); pu.rotation_euler=h.rotation_euler
    def pie(g,s,p,rz=0,rx=0):
        a=V((s*.115*g.w,0,.36))+V(g.cad.location)-V((0,0,.40)); p=V(p); f=p+V((0,0,.13)); m=(a+f)/2+V((s*.01,-max(0,.27-(a-f).length)*.8,0)); _,t,b=[q for q in g.pi if q[0]==s][0]; t.pon([a+V((0,0,.05)),m,f],[.105*g.w,.095,.085]); b.location=p+V((0,-.035,.07)); b.rotation_euler=(rx,0,rz)
    def mira(g,x=0,z=0): 
        for s,o,pu in g.ojos: pu.location=(x*.018,-.012,z*.02)
    def cejas(g,alza=0,enojo=0):
        for s,q in g.cej: q.location[2]=.465+alza*.03; q.rotation_euler[1]=-s*enojo*.35
    def parp(g,c): 
        for s,o,pu in g.ojos: o.scale=(1+.15*c,1,max(.08,1-c))
def pelo_lia(g):
    Pe=g.Pe; superel('Cas',(0,.035,.375),(.372,.325,.325),Pe,g.cab,2.5,f=lambda q:np.array([q[0],q[1] if q[1]>-.25 else -.25+(q[1]+.25)*.25*(1 if q[2]<.45 else 1),max(q[2],-.62)]))
    for i,(x,z,r) in enumerate([(-.25,.50,.10),(-.13,.55,.10),(0,.565,.10),(.13,.55,.10),(.25,.50,.10)]): esfera('Fle',(x,-.25+.6*x*x,z),(r,.075,.075),Pe,g.cab,(R(-20),R(x*100),0),nu=20,nv=12)
    # pañuelo mostaza con lunares
    pa=mat('Panuelo','#fff',.85,img=T+'puntos.png',esc=(1.4,1.4),bump=.3,bumpe=40); v=[];uv=[];K=48;J=14
    for j in range(J):
        for i in range(K): b=tau*i/K; a=.02+(1.40+.34*sn(b))*j/(J-1); d=np.array([sn(a)*cs(b),sn(a)*sn(b),cs(a)]); q=d*(np.abs(d)**2.5).sum()**(-1/2.5); w=.012*sn(9*b)*(j/J)**3; v.append((q[0]*(.40+w),q[1]*(.365+w),q[2]*.335)); uv.append((q[0]*.9+.5,q[1]*.9+.5))
    o=malla('Pan',v,[q[::-1] for q in rejilla(K,J)],pa,g.cab,uv,True,(0,.055,.395),(R(-21),0,0)); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.018
    esfera('Nudo',(0,.40,.30),(.06,.05,.05),pa,g.cab); g.colas=[]
    for s in(-1,1): poly('Cola',[(0,0),(.05,-.02),(.10,-.24),(0,-.19)],.02,pa,g.cab,(s*.03,.42,.30),(R(-18),R(-s*28),0),.008)
    g.trenzas=[]
    ro=pinta('Lazo','#e8564c',.6)
    for s in(-1,1):
        q=vac('Tre',(s*.31,.03,.19),g.cab); 
        for i in range(6): r=.088-.007*i; esfera('Tz',(s*(.045+.012*i)+(.02 if i%2 else -.02),-.015*i,-.075*i),(r,r*.9,.062),Pe,q,(0,R(24 if i%2 else -24),0),nu=18,nv=12)
        toro('Laz',(s*.105,-.09,-.445),.036,.018,ro,q,nu=20,nv=8); esfera('Tp',(s*.112,-.095,-.51),(.045,.04,.06),Pe,q,nu=16,nv=10)
        for k in(-1,1): esfera('Mo',(s*.105+k*.05,-.125,-.44),(.05,.022,.034),ro,q,(0,R(k*20),0),nu=16,nv=10)
        g.trenzas.append((s,q))
    lib.LIAS.append(g)
def lia():
    ov=pinta('Overol','#2f6f86',.9,.16,4,.4); mg=mat('MangaR','#fff',.85,img=T+'rayas.png',esc=(1,1.2),bump=.3,bumpe=40); g=Muneco('Lia','#c8875a','#33201a',ov,mg,'#d9552f',1,1,pelo_lia)
    # camisa arriba del peto, tirantes, bolsa, parches, bufanda
    loft('Cami',[(.24,.226,.188,0),(.3,.212,.177,0),(.42,.172,.147,0),(.47,.1,.1,0)],mg,g.tor,36,uvk=(1,4),exp=.85); la=mat('Laton','#d9a441',.3,metal=.9)
    bl('Peto',(0,-.186,.235),(.24,.03,.19),ov,g.tor,.012,(R(12),0,0)); bl('Bols',(0,-.206,.235),(.14,.02,.1),pinta('Parche','#f0b64a',.85),g.tor,.01,(R(12),0,0)); esfera('Bot',(0,-.219,.24),.013,la,g.tor,nu=10,nv=8)
    for s in(-1,1): tubo('Tir',[(s*.1,-.18,.31),(s*.12,-.14,.40),(s*.115,0,.462),(s*.1,.15,.40),(s*.06,.19,.25)],.018,ov,g.tor); esfera('Bt',(s*.1,-.19,.315),.018,la,g.tor,nu=12,nv=8)
    bl('Pch',(-.13,-.2,.0),(.12,.02,.11),mat('ParcheF','#fff',.85,img=T+'flores.png',esc=(3,3)),g.tor,.008,(0,R(8),R(-32)))
    bu=pinta('Bufanda','#e8564c',.95,.14,8,.6); toro('Buf',(0,0,.462),.125,.052,bu,g.tor,nu=32,nv=12); g.buf=Tubo('BufC',bu,g.tor,12,12,aplasta=.45); g.buf.pon([(.08,.13,.45),(.12,.21,.38),(.14,.25,.24),(.17,.29,.1)],[.045,.055,.06,.062]); return g
def escoba(p=None):
    g=vac('Escoba',(0,0,0),p); cil('Palo',(0,0,.0),.021,1.25,madera('MadE','#c08548'),g,nu=14); r=random.Random(2); pj=pinta('Paja','#e6bd62',.9,.3,14,.6); pj2=pinta('Paja2','#c99a45',.9,.3,14,.6)
    loft('Mazo',[(.5,.03,.03,0),(.6,.07,.045,0),(.72,.12,.05,0),(.92,.19,.06,0)],pj2,g,24)
    for i in range(70): x=r.uniform(-1,1); y=r.uniform(-1,1); tubo('P',[(x*.05,y*.025,.6),(x*.115,y*.05,.76),(x*.2+r.uniform(-.015,.015),y*.065,.98+r.uniform(-.03,.04))],[.009,.011,.006],pj if i%2 else pj2,g,nr=5,nu=5)
    for z,x in((.63,.085),(.7,.115)): toro('Ama',(0,0,z),x,.012,pinta('Lazo','#e8564c',.6),g,esc=(1,.5,1),nu=28,nv=8)
    return g
def pluma(p,loc,a,m,w=.043,l=.15,inc=11):
    v=[];K=9;J=7
    for j in range(J):
        u=j/(J-1); an=w*(1-(max(0,u-.55)/.45)**2)**.5*(.6+.4*min(1,u*3)) if u<1 else .004
        for i in range(K): t=-1+2*i/(K-1); v.append((t*an,-.016*(1-t*t)-.02*u*u,-u*l+.012*abs(t)*u))
    o=malla('Plu',v,rejilla(K,J,False),m,p,None,True,loc,(0,0,0)); o.rotation_euler=(Matrix.Rotation(a+math.pi/2,3,'Z')@Matrix.Rotation(R(-inc),3,'X')).to_euler(); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.008; return o
class Domingo:
    def __init__(g):
        W=pinta('Pluma','#f9eedb',.8,.07,5,.25); W2=pinta('PlumaO','#e9a24e',.7,.12,5,.2); W3=pinta('PlumaR','#d9793a',.7,.12,5,.2); C=pinta('Cresta','#e2463e',.5); A=pinta('Pico','#f2a93b',.45); T1=pinta('ColaV','#1f7f7a',.5,.2,5); T2=pinta('ColaA','#2c4f8f',.5,.2,5); T3=pinta('ColaR','#c8503a',.5,.2,5)
        g.root=vac('Domingo'); g.cu=vac('DCu',(0,0,.26),g.root); loft('DCue',suaviza([(-.18,.02,.02,.0),(-.165,.09,.10,.005),(-.12,.155,.18,.01),(-.02,.20,.235,.02),(.1,.17,.2,-.0),(.2,.11,.125,-.05),(.28,.09,.09,-.075)],26),W,g.cu,40)
        r=random.Random(3)
        for k,(z,n,q) in enumerate([(.05,17,.198),(.12,15,.16),(.19,12,.118)]):
            for i in range(n): a=tau*(i+.5*(k%2))/n; pluma(g.cu,(q*cs(a)*.97,q*sn(a)*1.10-.01-.05*(k/2),z+.05),a,W2 if k<2 else W3)
        g.cab=vac('DCa',(0,-.075,.27),g.cu); superel('DCab',(0,-.01,.10),(.128,.125,.13),W,g.cab,2.2)
        for i,(y,z,q) in enumerate([(-.085,.245,.042),(-.03,.295,.058),(.04,.295,.056),(.10,.245,.044)]): esfera('Cr',(0,y,z),(.034,q,q*1.5),C,g.cab,nu=16,nv=12)
        g.pico=vac('DPi',(0,-.125,.095),g.cab); loft('Pk',[(0,.045,.032,0),(.05,.032,.024,0),(.1,.006,.006,-.008)],A,g.pico,16,rot=(R(100),0,0)); g.pic2=loft('Pk2',[(0,.036,.02,0),(.04,.024,.014,0),(.07,.005,.005,0)],A,g.pico,14,loc=(0,.0,-.02),rot=(R(90),0,0))
        for s in(-1,1): esfera('Bar',(s*.022,-.13,.015),(.022,.018,.044),C,g.cab,nu=14,nv=10)
        g.ojos=[]
        for s in(-1,1): o=vac('DOj',(s*.072,-.098,.135),g.cab); o.rotation_euler[2]=s*R(28); esfera('Ob',(0,0,0),(.045,.02,.05),mat('Escl','#fffaf2',.25,coat=.8),o,nu=22,nv=14); pu=vac('Pu',(0,-.014,0),o); esfera('On',(0,0,0),(.022,.010,.026),mat('OjoN','#1c1214',.12,coat=1),pu,nu=18,nv=12); esfera('Br',(-.006,-.009,.009),(.007,.004,.008),mat('Brillo','#ffffff',.3,em=2.5),pu,nu=8,nv=6); g.ojos.append((s,o,pu))
        g.alas=[]
        for s in(-1,1):
            q=vac('DAl',(s*.185,.0,.08),g.cu); 
            for i in range(4): esfera('Al',(s*.012,.03+.035*i,-.05-.02*i),(.026,.075-.006*i,.10),W2 if i%2 else W,q,(R(35),0,0),nu=16,nv=10)
            g.alas.append((s,q))
        g.cola=vac('DCo',(0,.22,.05),g.cu)
        for i,(x,c,k) in enumerate([(-.20,T1,1.0),(-.12,T3,1.12),(-.04,T2,1.22),(.05,T1,1.25),(.13,T3,1.12),(.21,T2,1.0),(-.08,T1,.8),(.09,T2,.8)]): tubo('Co',[(x*.25,-.04,0),(x*.7,.05*k,.20*k),(x*1.3,.17*k,.37*k),(x*1.9,.33*k,.39*k),(x*2.3,.43*k,.26*k),(x*2.4,.45*k,.13*k)],[.024,.038,.05,.05,.038,.008],c,g.cola,nu=10)
        g.pat=[]
        for s in(-1,1):
            q=vac('DPa',(s*.075,.0,.10),g.root); cil('Pt',(0,0,-.04),.016,.13,A,q,nu=10)
            for a in(-32,0,32,180): tubo('De',[(0,0,-.092),(sn(R(a))*.05,-cs(R(a))*.05*(1 if a<90 else .7),-.09)],[.014,.01],A,q,nr=4,nu=7)
            g.pat.append((s,q))
    def mira(g,x,z): 
        for s,o,pu in g.ojos: pu.location=(x*.016,-.014,z*.016)
