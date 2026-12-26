"""El guía: pulpo que se transforma en guacamaya. Comparten ojos dorados, estrella en la frente y pañoleta azul de cinco estrellas."""
from personajes import *
import personajes
IRIS,IRIS2='#f0a81c','#8a4a08'
class Ojos:
    def __init__(g,p,pos,r,piel,orilla,alto=1.12,ik=.62):
        g.r=r; g.o=[]; esc=mat('EscG','#fbf7ee',.16,coat=.7); iris=mat('IrisG',IRIS,.25,coat=1); iris2=mat('IrisG2',IRIS2,.3); pup=mat('Pupila','#080506',.12,coat=1); bri=mat('Brillo','#ffffff',.3,em=2.2)
        for s,x,y,z in pos:
            ce=vac('OjoC',(x,y,z),p); ce.scale=(1,.92,alto); ce.rotation_euler=(0,0,R(s*10)); gl=vac('GloC',(0,0,0),ce); esfera('Escl',(0,0,0),r,esc,gl)
            def disco(rad,off,m):
                a1=math.asin(min(.99,rad/r)); v=[]; NU,NV=36,7
                for j in range(NV):
                    a=a1*j/(NV-1)
                    for i in range(NU): b=tau*i/NU; v.append(((r+off)*sn(a)*cs(b),-(r+off)*cs(a),(r+off)*sn(a)*sn(b)))
                malla('Di',v,rejilla(NU,NV),m,gl)
            disco(r*ik,.0008,iris2); disco(r*ik*.88,.0015,iris); disco(r*ik*.56,.0024,pup); esfera('Bri',(-r*.24,-r*.915,r*.30),(r*.17,r*.05,r*.19),bri,ce,nu=18,nv=10); esfera('Bri2',(r*.24,-r*.95,-r*.20),(r*.08,r*.03,r*.08),bri,ce,nu=12,nv=8); L=[]
            for q in(1,-1):
                l=vac('LidC',(0,0,0),ce); l.rotation_mode='QUATERNION'; esfera('ParC',(0,0,0),r*1.075,piel,l,(0 if q>0 else math.pi,0,0),nu=36,nv=12,mitad=1); tubo('PesC',[(r*1.085*cs(a),-r*1.085*sn(a),0) for a in np.linspace(R(4),R(176),9)],[r*.03]+[r*(.085 if q>0 else .04)]*7+[r*.03],orilla,l,nr=26,nu=8); L.append(l)
            g.o.append((s,gl,L))
    def pon(g,mira=(0,0),par=0,lid=(0,0,0)):
        for s,gl,(a,b) in g.o:
            gl.rotation_euler=(R(-mira[1]),0,R(mira[0])); up=60+lid[0]+mira[1]*.3; lo=-52+lid[1]+mira[1]*.12; pa=par[0 if s<0 else 1] if hasattr(par,'__len__') else par; c=lo+3; up=max(c,up+(c-up)*min(1,pa)); a.rotation_quaternion=Quaternion((0,1,0),R(lid[2]*s))@Quaternion((1,0,0),-R(up)); b.rotation_quaternion=Quaternion((1,0,0),-R(lo))
def estrella(r,m,p,loc,rot=(0,0,0),g_=.006,k=.45):
    P=[(0,-g_*1.2,0)]
    for i in range(10): q=r if i%2==0 else r*k; a=tau*i/10; P.append((q*sn(a),0,q*cs(a)))
    o=malla('Estr',P,[(0,1+(i+1)%10,1+i) for i in range(10)],m,p,None,False,loc,rot); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=g_; b=o.modifiers.new('b','BEVEL'); b.width=r*.05; b.segments=2; return o
def panoleta(p,z,rx,ry,largo,sup,yc=0,ancho=1.0):
    """pañoleta azul con franja blanca y cinco estrellas; sup(x,z)->y de la superficie del pecho"""
    az=mat('Pano','#1a63c6',.75,bump=.15,bumpe=90); bl=mat('PanoB','#fbfaf4',.75); toro('PanR',(0,yc,z),1,.14,az,p,esc=(rx,ry,rx*1.0)); N=22; v=[];w=[]
    def ancho_(q): return ancho*(1-q)**.85
    for j in range(N):
        q=j/(N-1)
        for i in range(N): u=(i/(N-1)*2-1); x=u*ancho_(q)*rx*.80; Z=z-largo*q-.02*(1-abs(u))*(1-q); v.append((x,sup(x,Z)-.010-.006*sn(math.pi*q),Z))
    o=malla('PanT',v,rejilla(N,N,False),az,p); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.008; q.offset=0
    for s in(-1,1): P=[(s*ancho_(q)*rx*.80,0,z-largo*q) for q in np.linspace(.03,1,14)]; tubo('PanO',[(x,sup(x,Z)-.013-.006*sn(math.pi*(z-Z)/largo),Z) for x,_,Z in P],.0055*rx/.15,bl,p,nr=40,nu=8)
    e=largo/.15
    for x,Z in((0,.40),(-.27,.24),(.27,.24),(-.17,.56),(.17,.56)): X=x*rx*ancho*.80*1.05; ZZ=z-largo*Z*.95-.006; estrella(.0125*e,bl,p,(X,sup(X,ZZ)-.020,ZZ),(R(-6),0,0),.004)
    n=vac('PanN',(0,yc+ry*1.06,z),p); esfera('Nudo',(0,0,0),(rx*.20,rx*.16,rx*.18),az,n); [tubo('PanC',[(0,0,0),(s*rx*.28,rx*.22,-rx*.22),(s*rx*.42,rx*.30,-rx*.62)],[rx*.09,rx*.15,rx*.03],az,n,nr=14) for s in(-1,1)]
def hermite(P,rad,n):
    P=np.array([tuple(q) for q in P],float); r=np.array(rad,float); m=len(P); t=np.gradient(P,axis=0) if m>2 else np.repeat(P[1:]-P[:1],2,0); C=[];Q=[]
    for q in np.linspace(0,m-1,n): i=min(int(q),m-2); u=q-i; C.append((2*u**3-3*u**2+1)*P[i]+(u**3-2*u**2+u)*t[i]+(-2*u**3+3*u**2)*P[i+1]+(u**3-u**2)*t[i+1]); Q.append(r[i]+(r[i+1]-r[i])*u)
    return np.array(C),np.array(Q)
class Boca:   # boca dibujada sobre la piel (misma que las personas)
    def crea_boca(g,z,w,labio):
        g.zb,g.bw=z,w; NB=g.NB=22; g.c={'labio_g':.0052}; g.mb=malla('BocaInt',np.zeros((NB*7,3)),rejilla(NB,7,False),mat('BocaP','#4a0f2a',.7),g.h); g.md=malla('Dien',np.zeros((NB*4,3)),rejilla(NB,4,False),mat('Dientes','#fbf6ea',.25,coat=.5),g.h); g.ml=malla('Leng',np.zeros((NB*4,3)),rejilla(NB,4,False),mat('LenguaP','#ff8a8a',.4,coat=.3),g.h); g.lab=[Tubo('Lab',labio,g.h,26,8) for _ in(0,1)]
    _boca=Persona._boca
class Pulpo(Boca):
    PER=[(.20,.150,.150,0),(.27,.158,.150,0),(.33,.176,.162,0),(.41,.206,.186,0),(.50,.230,.204,.002),(.60,.252,.228,.012),(.71,.276,.262,.034),(.82,.278,.274,.060),(.92,.246,.250,.086),(1.00,.180,.188,.108),(1.045,.10,.105,.120),(1.062,.02,.02,.124)]
    def __init__(g,e=1,piel=None):
        g.e=e; g.n='Pulpo'; g.root=vac('RPul'); g.root.scale=(e,)*3; g.cu=vac('PCu',(0,0,0),g.root); g.h=g.cu; pi=g.piel=piel or mat('PielP','#7a45c4',.36,coat=.35,bump=.10,bumpe=38,ruido=.12); g.osc=mat('PielPo','#55298f',.45,coat=.2); g.cla=mat('Vento','#f3b9d6',.4,coat=.4); do=g.do=mat('Lucero','#ffc21f',.3,coat=.6)
        T=suaviza(g.PER,60); g.T=T; g.z_=[q[0] for q in T]; g.cab=loft('PCab',T,pi,g.cu,72); we=g.cab.modifiers.new('w','WELD'); we.merge_threshold=.0004
        me=g.cab.data; g.bvh=BVHTree.FromPolygons([tuple(q.co) for q in me.vertices],[tuple(q.vertices) for q in me.polygons])
        g.oj=Ojos(g.cu,[(s,s*.100,g.sup(s*.100,.585)+.034,.585) for s in(-1,1)],.076,pi,g.osc)
        g.crea_boca(.435,.058,g.osc); g.cejas=[]
        for s in(-1,1): o=vac('CejP',(s*.105,g.sup(s*.105,.700)-.010,.700),g.cu); tubo('Cj',[(q*.058,.014*q*q,.012*(1-q*q)) for q in np.linspace(-1,1,7)],[.004,.011,.0145,.0155,.0145,.011,.004],g.osc,o,nr=24,nu=12); g.cejas.append((s,o,V(o.location)))
        for s in(-1,1): x,z=s*.178,.478; esfera('RubP',(x,g.sup(x,z)+.010,z),(.036,.014,.022),rubor('RubPu','#ff7fb0'),g.cu,(0,0,R(s*42)))
        y=g.sup(0,.80); estrella(.052,do,g.cu,(0,y-.007,.80),(R(8),0,0),.010)
        # pecas de estrella y manchas
        rg=random.Random(6); lun=mat('Luna','#a477e6',.4,coat=.3)
        for x,z,r in((-.13,.86,.030),(.12,.90,.034),(-.07,.945,.022),(.175,.80,.020),(-.185,.77,.022),(.05,.975,.018)):
            y=g.sup(x,z); h=g.bvh.ray_cast(V((x,-1,z)),V((0,1,0))); esfera('Man',h[0],(r,r,.004),lun,g.cu,h[1].to_track_quat('Z','Y').to_euler(),20,8)
        panoleta(g.cu,.325,.183,.170,.150,lambda x,z:min(g.sup(x,max(z,.215)),-.150)-.010-.25*max(0,.30-z),0,1.0); g.tent=[]
    def sup(g,x,z): h=g.bvh.ray_cast(V((x+2e-5,-1,z+1e-5)),V((0,1,0))); return h[0].y if h[0] else 0
    def tentaculo(g,P,rad,vent,n=46):
        C,Q=hermite(P,rad,n); o=tubo('Tent',C,list(Q),g.piel,g.cu,nr=n*2,nu=22); g.tent.append(o); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]); N=[]; k=np.array(vent,float)
        for t in T: k=k-t*np.dot(k,t); k/=np.linalg.norm(k)+1e-9; N.append(k.copy())
        d=.10; v=[];F=[]; fila=0
        while d<L[-1]*.985:
            c=np.array([np.interp(d,L,C[:,j]) for j in range(3)]); r=np.interp(d,L,Q); i=min(int(np.interp(d,L,range(n))),n-1); t,nn=T[i],N[i]; la=np.cross(t,nn); s=1 if fila%2 else -1; di=nn*cs(.42)+la*s*sn(.42); p=c+di*r*.97; a1=np.cross(di,t); a1/=np.linalg.norm(a1); a2=np.cross(a1,di); rs=r*.36
            b=len(v); M=14
            for rr,h in((1.0,-.10),(1.0,.22),(.78,.36),(.52,.22),(.30,.06),(.0,.02)):
                for q in range(M): an=tau*q/M; v.append(p+(a1*cs(an)+a2*sn(an))*rs*rr+di*rs*h)
            for j in range(5):
                for q in range(M): a=b+j*M+q; c_=b+j*M+(q+1)%M; F.append((a,c_,c_+M,a+M))
            d+=rs*1.08; fila+=1
        if v: g.tent.append(malla('Vent',v,F,g.cla,g.cu))
    def apoyo(g,az,largo=1.0,giro=0,rizo=1.0,alto=0):
        """tentáculo que descansa en el suelo y riza la punta; az en grados (0 = derecha de pantalla, 270 = al frente)"""
        a=R(az); d=V((cs(a),sn(a),0)); l=V((-sn(a),cs(a),0)); z0=.040-alto; q=largo; P=[d*.075+V((0,0,.30)),d*.135+V((0,0,.215)),d*.215*q+V((0,0,.105-alto*.4)),d*.325*q+V((0,0,z0+.004)),d*.420*q+l*.03*giro+V((0,0,z0-.006))]; rr=[.070,.066,.057,.046,.038]; c=d*(.470*q)+l*.06*giro+V((0,0,z0+.052*rizo-.008))
        for k in range(1,9): t=-math.pi/2+k*.78; r=.056*rizo*(1-k*.095); P.append(c+d*(r*cs(t))+l*(.012*k*giro)+V((0,0,r*sn(t)+.004*k))); rr.append(.034-.0033*k)
        if getattr(g,'plano',False):   # el cuerpo se inclina, pero los pies siguen planos en el piso
            iv=(Euler([R(q) for q in g.lean_]).to_matrix()).inverted(); P=[V(p).lerp(iv@(V(p)-V((0,0,g.sube_))),1-min(1,max(0,(V(p).z-.13)/.14))) for p in P]
        g.tentaculo(P,rr,(0,0,-1))
    def brazo(g,s,P,vent=(0,0,-1),r0=.056,r1=.012):
        P=[V((s*.115,-.045,.275))]+[V(q) for q in P]; g.tentaculo(P,list(np.linspace(1,0,len(P))**.8*(r0-r1)+r1),vent)
    def pon(g,root=(0,0,0,0),lean=(0,0,0),sube=0,mira=(0,0),par=0,lid=(0,0,0),ceja=(0,0),boca=(0,0,0,0),brazos=(),suelo=((8,1,.4,1),(52,1,-.6,1),(128,1,.6,1),(172,1,-.4,1),(318,.92,.8,1),(222,.92,-.8,1)),alto=0):
        g.root.location=root[:3]; g.root.rotation_euler=(0,0,R(root[3])); g.cu.location=(0,0,sube); g.cu.rotation_euler=[R(q) for q in lean]; g.oj.pon(mira,par,lid); g._boca(*boca)
        for s,o,l in g.cejas: o.location=l+V((0,0,ceja[0])); o.rotation_euler=(0,R(-ceja[1]*s),R(s*18))
        for o in g.tent: D.objects.remove(o,do_unlink=True)
        g.tent=[]
        g.lean_=lean; g.sube_=sube
        for q in suelo: g.apoyo(*q,alto=alto)
        for b in brazos: g.brazo(*b)
        g.M=Matrix.Translation(V(root[:3]))@Matrix.Rotation(R(root[3]),4,'Z')@Matrix.Scale(g.e,4)@Matrix.Translation(V((0,0,sube)))@Euler([R(q) for q in lean]).to_matrix().to_4x4()
def rizo(c,r,a0,giros,ux,uz,n=8,achica=.75,lat=(0,0,0)):
    """puntos en espiral alrededor de c en el plano ux,uz"""
    ux,uz,la=V(ux).normalized(),V(uz).normalized(),V(lat); return [V(c)+ux*(r*(1-achica*k/n)*cs(R(a0)+tau*giros*k/n))+uz*(r*(1-achica*k/n)*sn(R(a0)+tau*giros*k/n))+la*k/n for k in range(n+1)]
def pluma(b,d,nr,L,w,m,p,curva=.10,punta=.55):
    """pluma plana que nace en b hacia d; nr: hacia donde mira la cara"""
    d=V(d).normalized(); nr=V(nr); nr=(nr-d*nr.dot(d)).normalized(); l=d.cross(nr); NA,NB=16,7; v=[]
    for j in range(NA):
        q=j/(NA-1); an=w*min(1,(q*6+.35))*(1 if q<punta else math.sqrt(max(0,1-((q-punta)/(1-punta))**2.2)))
        for k in range(NB): u=k/(NB-1)*2-1; v.append(V(b)+d*(L*q)+l*(an*u)+nr*(-curva*L*q*q-.18*w*u*u))
    o=malla('Pluma',v,rejilla(NB,NA,False),m,p); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=min(.007,w*.22); s.offset=0; return o
class Guacamaya:
    A,B,C_=.150,.142,.140
    def __init__(g,e=1):
        g.e=e; g.n='Guaca'; g.root=vac('RGua'); g.root.scale=(e,)*3; g.cu=vac('GuCu',(0,0,.085),g.root); g.ro=mat('GRojo','#dc2a1c',.55,bump=.22,bumpe=55,ruido=.12); g.am=mat('GAma','#ffbe1a',.5,bump=.15,bumpe=60); g.az=mat('GAzul','#1d62cc',.45,bump=.15,bumpe=60); g.vio=mat('GVio','#7a45c4',.45,coat=.2); g.osc=mat('GRojoO','#8f1410',.55); bl=mat('GBla','#fff6ea',.6); g.pi=mat('GPico','#f4e6cb',.28,coat=.6); g.ne=mat('GNeg','#262228',.3,coat=.5); g.pa=mat('GPata','#5a5358',.65,bump=.4,bumpe=60)
        T=suaviza([(-.03,.050,.050,.045),(.02,.098,.100,.022),(.09,.132,.130,.004),(.17,.136,.130,-.002),(.25,.116,.110,0),(.31,.100,.095,0),(.36,.10,.095,0)],36); g.T=T; une([loft('Gt',T,g.ro,g.cu,44)],'GuT',g.ro,g.cu,.006,4)
        g.ca=vac('GuCa',(0,-.005,.315),g.cu); g.h=vac('GuH',(0,0,.115),g.ca); esfera('GuCb',(0,0,0),(g.A,g.B,g.C_),g.ro,g.h,nu=56,nv=36)
        for s in(-1,1):   # cara blanca con rayitas
            co=[(.066*cs(a),.080*sn(a)) for a in np.linspace(0,tau,48,endpoint=False)]; g.parche('CaraB',co,(s*.070,-.012),.0035,bl)
            for k in range(3): z=-.062-.012*k; tubo('Ray',[(s*x,g.sf(s*x,z-.004*abs(x-.08)/.03)-.0045,z-.004*abs(x-.08)/.03) for x in np.linspace(.056,.104-.008*k,6)],.0020,g.ro,g.h,nr=16,nu=6)
        g.oj=Ojos(g.h,[(s,s*.066,g.sf(s*.066,.020)+.020,.020) for s in(-1,1)],.052,g.ro,g.osc)
        g.cejas=[]
        for s in(-1,1): o=vac('CejG',(s*.070,g.sf(s*.070,.092)-.006,.092),g.h); tubo('Cj',[(q*.038,.010*q*q,.008*(1-q*q)) for q in np.linspace(-1,1,7)],[.003,.008,.0105,.0112,.0105,.008,.003],g.osc,o,nr=24,nu=10); g.cejas.append((s,o,V(o.location)))
        # pico: arriba fijo, abajo se abre
        une([tubo('PA',[(0,-.105,.010),(0,-.165,.010),(0,-.205,-.022),(0,-.212,-.066),(0,-.196,-.094)],[.044,.043,.034,.019,.005],g.pi,g.h,nr=40,nu=22)],'PicoA',g.pi,g.h,.0035,3); g.pb=vac('PicoV',(0,-.100,-.040),g.h); esfera('PBo',(0,-.036,-.008),(.036,.052,.020),g.ne,g.pb,(R(14),0,0)); esfera('Len',(0,-.040,.006),(.018,.034,.008),mat('LenguaP','#ff8a8a',.4,coat=.3),g.pb,(R(14),0,0)); [esfera('Nar',(s*.016,-.150,.045),(.006,.004,.005),g.ne,g.h) for s in(-1,1)]
        estrella(.026,mat('Lucero','#ffc21f',.3,coat=.6),g.h,(0,g.sf(0,.100)-.002,.100),(R(28),0,0),.007)
        for i,(an,L,at) in enumerate(((-30,.085,-10),(-10,.115,-4),(12,.110,-6),(32,.080,-12),(0,.090,-34))): f=vac('Cop',(.010*an/20,.012,.130),g.h); f.rotation_euler=(R(at-6),R(an),0); pluma((0,0,0),(0,0,1),(0,-1,0),L,.019,g.vio,f,-.25,.45)
        def sup(x,z): z=max(z,.02); rx=np.interp(z,[q[0] for q in T],[q[1] for q in T]); ry=np.interp(z,[q[0] for q in T],[q[2] for q in T]); return -ry*math.sqrt(max(0,1-min(1,(x/rx))**2))-.004
        panoleta(g.cu,.295,.108,.104,.125,sup,0,1.05); g.v=[]
        for s in(-1,1):   # muslos y patas
            esfera('Mus',(s*.052,-.010,.012),(.042,.046,.055),g.ro,g.cu)
        g.patas=[]
    def sf(g,x,z): return -g.B*math.sqrt(max(0,1-(x/g.A)**2-(z/g.C_)**2))
    parche=Robot.parche
    def ala(g,s,E,H,atras,cara,abre=70,larg=1.0,n=6):
        """hombro->codo E->mano H (local al cuerpo). atras: hacia donde cuelgan las plumas; cara: hacia donde mira el ala"""
        S0=V((s*.112,.0,.255)); E,H=V(E),V(H); u=(H-E).normalized(); at=V(atras); at=(at-u*at.dot(u)).normalized(); ca=V(cara); ca=(ca-u*ca.dot(u)-at*ca.dot(at)).normalized(); A=g.v.append; W=g.cu
        for k in range(n): a=R(abre*k/(n-1)-6); A(pluma(H-u*.010-ca*(.004*k),u*cs(a)+at*sn(a),ca,(.205-.014*k)*larg,.0215,g.az,W))
        for k in range(6): q=k/5; b=E+(H-E)*(1-q)-ca*.006; A(pluma(b,at+u*(.55-.55*q),ca,(.150-.012*k)*larg,.0215,g.az,W))
        for k in range(8): q=k/7; b=E+(H-E)*(1.08-1.05*q)+ca*(.011+.0008*k); A(pluma(b,at+u*(.95-.95*q),ca,(.108-.004*k)*larg,.0200,g.am,W))
        for k in range(8): q=k/7; b=S0+(E-S0)*(1-(q-.6)/.4) if q>.6 else E+(H-E)*(1.10-q/.6*1.05); A(pluma(b+ca*(.021+.0008*k),at+u*(.9-.8*q),ca,.066*larg,.0205,g.ro,W))
        A(tubo('Hue',[S0-V((s*.03,0,0)),S0+(E-S0)*.4,E,E+(H-E)*.6,H+u*.018],[.046,.040,.034,.029,.018],g.ro,W,nr=30,nu=16))
    def pon(g,root=(0,0,0,0),lean=(0,0,0),cab=(0,0,0),mira=(0,0),par=0,lid=(0,0,0),ceja=(0,0),pico=0,R_=None,L_=None,cola=(0,60),patas=True,sube=0):
        for o in g.v: D.objects.remove(o,do_unlink=True)
        g.v=[]; g.root.location=root[:3]; g.root.rotation_euler=(0,0,R(root[3])); g.cu.location=(0,0,.085+sube); g.cu.rotation_euler=[R(q) for q in lean]; g.ca.rotation_euler=[R(q) for q in cab]; g.oj.pon(mira,par,lid); g.pb.rotation_euler=(R(4+26*pico),0,0)
        for s,o,l in g.cejas: o.location=l+V((0,0,ceja[0])); o.rotation_euler=(0,R(-(ceja[1]-14)*s),R(s*22))
        cerr=lambda s:dict(E=(s*.165,.025,.165),H=(s*.170,.035,.065),atras=(-s*.05,1,-.35),cara=(s,-.25,0),abre=40,larg=.92)
        for s,h in((-1,R_),(1,L_)): g.ala(s,**(h or cerr(s)))
        yaw,baja=cola   # baja: grados hacia abajo desde atrás
        d=V((sn(R(yaw))*cs(R(baja)),cs(R(yaw))*cs(R(baja)),-sn(R(baja)))); l=V((cs(R(yaw)),-sn(R(yaw)),0)); n=l.cross(d); n=n if n.z>0 or baja>80 else -n
        for i,(x,L,m) in enumerate(((-.030,.24,g.az),(.030,.24,g.az),(-.018,.36,g.ro),(.018,.36,g.ro),(0,.44,g.ro))): g.v.append(pluma(V((x,.055,.0))+n*(.004*i),d+l*(x*3.2),n,L,.022,m,g.cu,.06))
        if patas:
            for s in(-1,1):
                P=[(s*.050,-.012,.075+sube),(s*.052,-.014,.040),(s*.052,-.012,.014)]; g.v.append(tubo('Pat',P,[.017,.014,.015],g.pa,g.root,nr=12,nu=12))
                for a,l in((-22,.062),(16,.066),(168,.045),(200,.045)): d=V((sn(R(a))*1.0,-cs(R(a)),0)); b=V((s*.052,-.012,.013)); g.v.append(tubo('Ded',[b,b+d*l*.55+V((0,0,.004)),b+d*l+V((0,0,-.002)),b+d*(l+.016)+V((0,0,-.010))],[.011,.0115,.009,.002],g.pa,g.root,nr=14,nu=10))
