"""La piedra que camina: la playa seca (Racetrack), sus surcos, las piedras con cara, el hielo y el cuervo."""
from elenco3 import *
import real as RL
from real import G,MN
from gente import *
from scipy.spatial import cKDTree
from mathutils import noise as MNo
FO=['Rubor']
# ---------------- suelo
def ruido(X,Y,e,sem=0.): return np.array([MNo.noise(V((x*e+sem,y*e,sem))) for x,y in zip(X.ravel(),Y.ravel())]).reshape(X.shape)
class Suelo:
    """rastros: lista de (puntos, ancho); el último punto es donde está la piedra (o None en 'fin' si no hay)"""
    def __init__(s,rastros=(),cen=(0,-1.),n=1000,fino=8.2,lej=900,cel=.17,sem=3,mojado=0.,monton=True,unif=None,claro=1.):
        n=int(n*float(os.environ.get('SUELO','1'))); r=np.random.default_rng(sem); s.T=[]
        for pts,w in rastros:
            P=np.array(pts,float); k=np.linspace(0,len(P)-1,max(400,len(P)*60)); q=suaviza([(a,b,0,0) for a,b in P],len(k)); Q=np.array([(a[0],a[1]) for a in q]); L=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]; m=np.linspace(0,L[-1],int(L[-1]/.02)+2); Q=np.stack([np.interp(m,L,Q[:,0]),np.interp(m,L,Q[:,1])],1); s.T.append((cKDTree(Q),w,Q))
        if unif: X,Y=np.meshgrid(np.linspace(cen[0]-unif[0],cen[0]+unif[0],n),np.linspace(cen[1]-unif[1],cen[1]+unif[1],int(n*unif[1]/unif[0])))
        else: u=np.linspace(-1,1,n); g=np.sinh(u*fino); g=g/g.max()*lej; X,Y=np.meshgrid(cen[0]+g,cen[1]+g)
        s.monton=monton; s.cel=cel; s.par=[]; H,sur=s.alto(X,Y,s.par); s.H0=None; R0=0
        gr=np.zeros_like(X); ce=np.full_like(X,.5); M=np.hypot(X-cen[0],Y-cen[1])<R0*1.1
        if R0:
            c=int(R0*1.4/cel); gx,gy=np.meshgrid(np.arange(-c,c+1)*cel,np.arange(-c,c+1)*cel*.9); gx=gx+(np.arange(gx.shape[0])%2)[:,None]*cel/2; C=np.stack([gx.ravel(),gy.ravel()],1)+r.normal(0,cel*.21,(gx.size,2))+np.array(cen); t=cKDTree(C); p=np.stack([X[M],Y[M]],1)
            p2=p+np.stack([ruido(p[:,0],p[:,1],7,1.),ruido(p[:,0],p[:,1],7,9.)],1)*.028; d,i=t.query(p2,k=4); a=C[i[:,0]]; e=np.full(len(p),9.)
            for k in(1,2,3): b=C[i[:,k]]; e=np.minimum(e,(d[:,k]**2-d[:,0]**2)/(2*np.hypot(*(a-b).T)))
            f=np.clip(1.15-np.hypot(X[M]-cen[0],Y[M]-cen[1])/R0,0,1); an=.0075+.004*ruido(p[:,0],p[:,1],2.2,5.); q=np.exp(-(e/an)**2)*f; q*=1-.72*sur[M]; gr[M]=q; ce[M]=r.random(len(C))[i[:,0]]
            H[M]+=-.017*q+.006*np.exp(-((e-.022)/.016)**2)*f*(1-.8*sur[M])*(1-mojado)
        s.X,s.Y,s.H=X,Y,H; n2,n1=X.shape; ii=np.arange((n2-1)*n1).reshape(n2-1,n1)[:,:-1].ravel(); F=np.stack([ii,ii+1,ii+1+n1,ii+n1],1)
        me=D.meshes.new('Playa'); me.vertices.add(X.size); me.vertices.foreach_set('co',np.stack([X,Y,H],2).astype(np.float32).ravel()); me.loops.add(len(F)*4); me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,len(F)*4,4,dtype=np.int32)); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.update(calc_edges=True)
        for nom,A in(('gri',gr),('sur',sur),('cel',ce)): a=me.attributes.new(nom,'FLOAT','POINT'); a.data.foreach_set('value',A.astype(np.float32).ravel())
        me.materials.append(s.material(mojado,claro)); s.o=D.objects.new('Playa',me); lib.S.collection.objects.link(s.o)
    def alto(s,X,Y,guarda=None):
        X=np.asarray(X,float); Y=np.asarray(Y,float); H=np.zeros(X.shape); su=np.zeros(X.shape); p=np.stack([X.ravel(),Y.ravel()],1)
        for t,w,Q in s.T:
            d,i=t.query(p,distance_upper_bound=w*2.2); d=d.reshape(X.shape); i=np.minimum(i,len(Q)-1).reshape(X.shape); h=w/2; ok=d<w*2.2; dd=np.where(ok,d,9.)
            z=np.clip((dd-h*.80)/(h*.28),0,1); z=z*z*(3-2*z); dH=np.where(ok,-.030*(1-z)+.026*np.exp(-((dd-h*1.17)/(h*.17))**2)*(1+.35*np.sin(i*.11)+.2*np.sin(i*.31)),0); dS=np.where(ok,1-z,0); H+=dH; su=np.maximum(su,dS)
            if guarda is not None: k=np.flatnonzero(ok.ravel()); guarda.append((k,dH.ravel()[k],dS.ravel()[k],i.ravel()[k]*.02,d.ravel()[k]))
        return H,su
    def largo(s,k): return (len(s.T[k][2])-1)*.02
    def en(s,k,q):
        """punto y rumbo (grados, 0 = hacia la cámara) a q metros del inicio del rastro k"""
        Q=s.T[k][2]; i=min(max(q/.02,0),len(Q)-1.001); a=int(i); p=Q[a]+(Q[a+1]-Q[a])*(i-a); d=Q[min(len(Q)-1,a+14)]-Q[max(0,a-14)]; return float(p[0]),float(p[1]),math.degrees(math.atan2(d[0],-d[1]))
    def avanza(s,qs):
        """qs: hasta dónde llega cada rastro (m). Lo que falta por recorrer está sin marcar"""
        n=s.X.size; H=np.zeros(n); S_=np.zeros(n)
        for (k,h,u,a,d),q,(t,w,Q) in zip(s.par,qs,s.T):
            m=np.clip((q-a)/.10+.5,0,1); m=m*m*(3-2*m); H[k]+=h*m; S_[k]=np.maximum(S_[k],u*m)
        co=np.stack([s.X.ravel(),s.Y.ravel(),H],1).astype(np.float32); me=s.o.data; me.vertices.foreach_set('co',co.ravel()); me.attributes['sur'].data.foreach_set('value',S_.astype(np.float32)); me.update()
    def z(s,x,y): return float(s.alto(np.array([[x]]),np.array([[y]]))[0][0,0])
    def material(s,mo,cl):
        g=G('PlayaM'); P=g.P; at=lambda n: g.nd('ShaderNodeAttribute',attribute_name=n).outputs['Fac']
        a=g.ru(P,.35,5); col=g.mz(g.rg(a,.32,.68),'#a98660','#cdaf88'); f=g.ru(P,38,6,.7); col=g.mz(g.rg(f,.42,.78,0,.40),col,'#8c6a49'); m=g.ru(P,.045,4); col=g.mz(g.rg(m,.40,.66,0,.45),col,'#b98d63')
        su=at('sur')
        q=g.nd('ShaderNodeVectorMath',{0:P,1:g.esc(g.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':6.,'Detail':3}).outputs[1],(.055,.055,0))},operation='ADD').outputs[0]; q=g.esc(q,(1,1,0)); ed=g.vo(q,1/s.cel,'DISTANCE_TO_EDGE'); ed=g.ma('MULTIPLY',ed,s.cel); vis=g.rg(g.nd('ShaderNodeCameraData').outputs['View Distance'],9.,34.,1.,.12); fu=g.ma('MULTIPLY',vis,g.ma('SUBTRACT',1.,g.ma('MULTIPLY',su,.8))); gr=g.ma('MULTIPLY',g.rg(ed,.0095,.0030),fu); cu=g.ma('MULTIPLY',g.rg(ed,.034,.010),fu)
        ce=g.eje(g.nd('ShaderNodeTexVoronoi',{'Vector':q,'Scale':1/s.cel}).outputs['Color'],0); col=g.mz(g.rg(ce,0,1,0,.40),col,'#dcc4a0'); col=g.mz(g.ma('MULTIPLY',cu,.30),col,'#e2cba6'); col=g.mz(g.ma('MULTIPLY',su,.80),col,'#74502f'); col=g.mz(g.ma('MULTIPLY',gr,.93),col,'#3b2617')
        if mo: col=g.mz(mo,col,'#5a4230')
        h=g.ma('ADD',g.ma('MULTIPLY',f,.6),g.ma('MULTIPLY',g.ru(P,140,4),.35)); g.fin(col,.95-.5*mo,g.bu(g.ma('ADD',g.ma('MULTIPLY',cu,.55),g.ma('MULTIPLY',gr,-2.2)),.9,.014,g.bu(h,.32,.005))); g.bruma(2600,'#c9c3c4',.75); return g.m
def lejos(c1='#5d463c',c2='#a98468',L=5200,bc='#b9b6c6',bf=.8,sem=2.3):
    """las dos sierras del valle y la isla de roca oscura"""
    def m(n,a,b,k):
        g=G(n); P=g.P; z=g.eje(P,2); q=g.nd('ShaderNodeVectorMath',{0:g.esc(P,(.004,.004,.030)),1:g.esc(g.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':.006,'Detail':6}).outputs[1],(1.3,1.3,1.3))},operation='ADD').outputs[0]; e=g.ru(q,2.2,5); col=g.mz(g.rg(e,.35,.66),a,b); r=g.ru(P,.035,9,.68); col=g.mz(g.rg(r,.42,.72,0,.6),col,k); g.fin(col,1.,g.bu(r,.9,9.)); return g.bruma(L,bc,bf)
    RL.cerros('Sierra1',1500,1500,430,sem,m('Si1',c1,c2,'#3d2c28'),(-75,75),420,70,-14); RL.cerros('Sierra2',2900,1800,900,sem+3.1,m('Si2','#6a5350','#a58b80','#4a3a3c'),(-70,70),380,60,-20)
def islote(x,y,e=60,sem=4,osc=1.):
    """la isla de roca oscura que hay en medio (de verdad existe)"""
    g=G('Isl'); h_=lambda c: tuple(q*osc for q in lin(c)[:3])+(1,); r=g.ru(g.P,.12,9,.65); g.fin(g.mz(g.rg(r,.35,.7),h_('#2f2826'),h_('#6a574c')),1.,g.bu(r,1.,2.)); g.bruma(2600,'#c9c3c4',.75*osc); o=roca('Islote',sem,(1,1,1),g.m,nu=120,nv=70,cor=26,rug=.16); o.location=(x,y,-e*.10); o.scale=(e*1.7,e,e*.62); return o
# ---------------- piedras
def roca_v(sem,nu=150,nv=90,cor=13,rug=.05,lo=.80,hi=.97):
    r=np.random.default_rng(sem); a=np.pi*np.arange(nv)/(nv-1); b=tau*np.arange(nu)/nu; A,B=np.meshgrid(a,b,indexing='ij'); p=np.stack([np.sin(A)*np.cos(B),np.sin(A)*np.sin(B),np.cos(A)],2).reshape(-1,3)
    N=r.normal(0,1,(cor,3)); N/=np.linalg.norm(N,axis=1)[:,None]
    for n,d in zip(N,r.uniform(lo,hi,cor)): q=p@n-d; k=.035; p=p-n*(k*np.log1p(np.exp(np.clip(q/k,-30,30))))[:,None]
    f=np.array([MNo.fractal(V(x)*2.1+V((sem,0,0)),1.,2.,4) for x in p]); p=p*(1+rug*f)[:,None]; return p
def roca(n,sem,r,m,p=None,base=None,nu=150,nv=90,cor=13,rug=.05):
    v=roca_v(sem,nu,nv,cor,rug)*np.array(r)
    if base is not None: zb=base*r[2]; k=.03*r[2]; v[:,2]=zb+k*np.logaddexp(0,(v[:,2]-zb)/k)-zb
    return malla(n,v,[q[::-1] for q in rejilla(nu,nv)],m,p)
def piel(n,a,b,c,veta=None,k=1.):
    g=G(n); t=g.esc(g.nd('ShaderNodeTexCoord').outputs['Object'],(k,k,k)); r=g.ru(t,5.5,6,.6); col=g.mz(g.rg(r,.32,.70),a,b); f=g.ru(t,46,5,.7); col=g.mz(g.rg(f,.50,.74,0,.62),col,c)
    if veta: q=g.nd('ShaderNodeVectorMath',{0:t,1:g.esc(g.nd('ShaderNodeTexNoise',{'Vector':t,'Scale':2.6,'Detail':4}).outputs[1],(.5,.5,.5))},operation='ADD').outputs[0]; w=g.ma('ABSOLUTE',g.ma('SUBTRACT',g.ma('FRACT',g.nd('ShaderNodeVectorMath',{0:q,1:(1.1,.5,2.5)},operation='DOT_PRODUCT').outputs['Value']),.5)); col=g.mz(g.rg(w,.045,.012,0,.75),col,veta)
    h=g.ma('ADD',g.ma('MULTIPLY',r,.8),g.ma('MULTIPLY',f,.45)); g.fin(col,.86,g.bu(h,.62,.016)); return g.m
class Piedra:
    """cara de piedra: ojos con párpados de piedra, cejas y boca. Mira a -Y; la base está en z=0"""
    def __init__(s,n,sem,r,cols,ceja,iris,oj=.27,ox=.29,oz=.30,cor=13,base=-.70,rot=0):
        s.n=n; s.r=r; s.root=vac(n); s.g=vac(n+'g',(0,0,0),s.root); s.m=piel('Pi'+n,*cols); s.o=roca('Roca'+n,sem,r,s.m,s.g,base,cor=cor); co=np.empty(len(s.o.data.vertices)*3); s.o.data.vertices.foreach_get('co',co); co=co.reshape(-1,3); s.top=co[:,2].max(); s.bv=BVHTree.FromPolygons(co.tolist(),[tuple(p.vertices) for p in s.o.data.polygons]); W,Hh=r[0],s.top; s.W,s.Hh=W,Hh
        e=s.e=oj*W; neg=mat('PupP','#0d0808',.1,coat=1); bri=mat('BriP','#ffffff',.3,em=3.); esc=mat('EscP','#fbf6ea',.16,coat=.8); ir=mat('Ir'+n,iris[0],.22,coat=1); ir2=mat('Irb'+n,iris[1],.3); s.par=piel('Par'+n,*cols[:3],k=e); s.ojos=[]; s.zo=Hh*(.5+oz*.5)
        for q in(-1,1):
            x=q*ox*W; y=s.sup(x,s.zo); c=vac('OjP',(x,y+e*.56,s.zo),s.g); gl=vac('GlP',(0,0,0),c); esfera('EsP',(0,0,0),e,esc,gl)
            def disco(nn,rad,off,m,rz=0):
                a1=math.asin(min(.99,rad/e)); v=[((e+off)*sn(a1*j/5)*cs(tau*i/30),-(e+off)*cs(a1*j/5),(e+off)*sn(a1*j/5)*sn(tau*i/30)) for j in range(6) for i in range(30)]; return malla(nn,v,rejilla(30,6),m,gl)
            disco('IbP',e*.68,e*.012,ir2); disco('IrP',e*.60,e*.020,ir); pu=disco('PuP',e*.38,e*.030,neg); B1=esfera('BrP',(-e*.26,-e*.92,e*.32),(e*.17,e*.07,e*.19),bri,c,nu=14,nv=9); B2=esfera('BrP',(e*.24,-e*.98,-e*.20),(e*.08,e*.04,e*.08),bri,c,nu=10,nv=7)
            L=[]
            for k in(1,-1): l=vac('LiP',(0,0,0),c); esfera('PaP',(0,0,0),e*1.10,s.par,l,(0 if k>0 else math.pi,0,0),nu=36,nv=14,mitad=1); toro('PeP',(0,0,0),e*1.10,e*(.055 if k>0 else .04),mat('Rim'+n,ceja,.8) if k>0 else s.par,l,(0,0,0),nu=36,nv=8); L.append(l)
            s.ojos.append((q,c,gl,L,(B1,B2)))
        s.cm=mat('Ce'+n,ceja,.9,bump=.6,bumpe=30); s.cej=[]
        for q,c,*_ in s.ojos: b=vac('CeP',(q*ox*W*.93,0,0),s.g); tubo('CjP',[(-e*.90,e*(.30 if q>0 else .85),-e*.10),(-e*.4,e*(0 if q>0 else .16),e*.10),(e*.4,e*(0 if q<0 else .16),e*.10),(e*.90,e*(.30 if q<0 else .85),-e*.10)],[e*.07,e*.145,e*.145,e*.07],s.cm,b,nr=18,nu=10); s.cej.append((q,b))
        s.boca=Tubo('BoP',mat('BoM'+n,'#2a1a18',.7),s.g,22,8); s.bi=malla('BiP',np.zeros((24*7,3)),rejilla(24,7,False),mat('BiM','#3a1014',.6),s.g); s.di=malla('DiP',np.zeros((24*3,3)),rejilla(24,3,False),mat('DiM','#f6efe0',.3,coat=.4),s.g); s.parp(.12,.05); s.mira(); s.cejas(); s.hab()
    def sup(s,x,z): h=s.bv.ray_cast(V((x,-9,z)),V((0,1,0)))[0]; return h.y if h else 0.
    def parp(s,a=.12,b=.05,a2=None):
        """0 abierto, 1 cerrado"""
        for q,c,gl,L,B in s.ojos: k=a2 if (a2 is not None and q>0) else a; B[0].hide_render=k>.42; B[1].hide_render=k>.62; L[0].rotation_euler[0]=R(-48+(78 if k<=.9 else 84)*k); L[1].rotation_euler[0]=R(50-38*b-(14 if k>.9 else 0))
    def mira(s,x=0,z=0):
        for q,c,gl,L,_ in s.ojos: gl.rotation_euler=(R(-z*30),0,R(x*34))
    def cejas(s,alza=0,enojo=0,dif=0):
        for q,b in s.cej: z=s.zo+s.e*max(1.42+.10*abs(enojo),1.42+.30*alza+(dif*q)*.3); x=q*abs(b.location[0]); b.location=(x,s.sup(x,z)-s.e*.10,z); b.rotation_euler=(0,-q*enojo*.40,0)
    def hab(s,son=.5,ab=0,an=.34,z=.24,x0=0,di=1):
        """son: sonrisa; ab: abertura; an: ancho; z: altura"""
        W,Hh=s.W,s.Hh; a=an*W; zc=Hh*z; xs=np.linspace(-1,1,24); cu=lambda x: zc+son*W*.11*(x*x-.4); alt=lambda x: ab*W*.34*max(0,1-x*x)**.55
        P=lambda x,zz,o: (x0+x*a,s.sup(x0+x*a,zz)-o,zz)
        if ab<.02: s.boca.pon([P(x,cu(x),.002) for x in np.linspace(-1,1,11)],[W*.012]+[W*.026]*9+[W*.012]); s.bi.hide_render=s.di.hide_render=True; return
        up=[P(x,cu(x),.003) for x in xs]; lo=[P(x,cu(x)-alt(x),.003) for x in xs]; pt=up[::2]+lo[::-2]+[up[0]]; s.boca.pon(up,[W*.010]*24); s.bi.hide_render=False; s.di.hide_render=not di
        v=[P(x,cu(x)-alt(x)*j/6,.0025) for j in range(7) for x in xs]; s.bi.data.vertices.foreach_set('co',np.array(v).ravel()); s.bi.data.update(); v=[P(x*.86,cu(x*.86)-alt(x*.86)*.30*j/2,.0045) for j in range(3) for x in xs]; s.di.data.vertices.foreach_set('co',np.array(v).ravel()); s.di.data.update()
    def pon(s,x,y,z=0,rz=0,rx=0,ry=0,e=1): s.root.location=(x,y,z); s.root.rotation_euler=(R(rx),R(ry),R(rz)); s.root.scale=(e,)*3; return s
    def arriba(s,x,y): h=s.bv.ray_cast(V((x,y,9)),V((0,0,-1)))[0]; return h.z if h else s.top
def tito(e=1):
    s=Piedra('Tito',11,(.36,.31,.37),('#6f7478','#a2a6a4','#4b4f55','#d9d6c8'),'#3b3d42',('#7a4a22','#2f190c'),oj=.285,ox=.315,oz=.22,cor=15); s.root.scale=(e,)*3
    pj=mat('PajaT','#b9a04e',.85,bump=.3,bumpe=50); r=random.Random(5); x,y=.05,.02; z=s.arriba(x,y); s.mata=vac('MataT',(x,y,z-.006),s.g)
    for i in range(9): a=tau*i/9+r.uniform(-.2,.2); l=r.uniform(.10,.19); d=V((cs(a),sn(a),0))*r.uniform(.03,.085); tubo('PajT',[(cs(a)*.006,sn(a)*.006,-.004),d*.35+V((0,0,l*.55)),d+V((0,0,l)),d*1.7+V((0,0,l*.93))],[.0055,.005,.0036,.0012],pj,s.mata,nr=14,nu=6)
    return s
def rosa(e=1):
    s=Piedra('Rosa',23,(.335,.29,.35),('#c9737a','#ecaaa3','#a0525e','#f6dcd2'),'#8f4a52',('#3f7f78','#143a38'),oj=.30,ox=.32,oz=.20,cor=15); s.root.scale=(e,)*3
    x,z=.215,s.Hh*.40   # la manchita blanca, pegada a la piedra
    mm=mat('Mancha','#fff5ea',.8,bump=.4,bumpe=40); v=[];N=26
    for j in range(7):
        for i in range(N): a=tau*i/N; q=.040*(1+.18*sn(3*a+1)+.10*sn(5*a))*j/6; X,Z=x+q*cs(a)*.9,z+q*sn(a); v.append((X,s.sup(X,Z)-.0022*(1 if j<6 else .2),Z))
    malla('ManchaR',v,rejilla(N,7),mm,s.g)
    fx,fy=-.13,-.02; f=vac('FlorR',(fx,fy,s.arriba(fx,fy)-.004),s.g); f.rotation_euler=(R(26),R(-16),0); s.flor=f; tubo('TaF',[(0,0,-.01),(.004,0,.05),(0,-.006,.10)],.0065,mat('TalloF','#6f8a45',.8),f,nu=7); am=mat('PetA','#ffc42e',.6,sss=.1)
    for i in range(11): a=tau*i/11; superel('PeF',(cs(a)*.042,-.012+0*a,.104+sn(a)*.042),(.027,.006,.0125),am,f,2.2,(0,-a,0),nu=14,nv=8)
    esfera('CoF',(0,-.020,.104),(.022,.013,.022),mat('CenF','#a8631c',.9,bump=.6,bumpe=60),f,nu=16,nv=10); return s
def piedrita(sem,x,y,e,S_=None,col=None):
    m=piel('PiX%d'%(sem%4),*[('#77706a','#a89f94','#544c46'),('#5f5a58','#8d8780','#3d3836'),('#8a7563','#b9a48d','#5e4c3e'),('#6d7276','#9da1a0','#4a4d51')][sem%4]); return roca('Pdr',sem,(e,e*.85,e*.8),m,None,-.55,70,44,10).__setattr__('location',(x,y,(S_.z(x,y) if S_ else 0)-.004))
class Cv: pass
def cuervo(p=None):
    """cuervo de juguete; mira a -Y, patas en z=0"""
    K=Cv(); g=vac('Cuervo'); g.parent=p; K.root=g; K.pu=[]; ne=mat('PluN','#17171d',.38,coat=.45,bump=.35,bumpe=26); pi_=mat('PicN','#2b2a2c',.35,coat=.3); cu=vac('Ccu',(0,0,.20),g); cu.rotation_euler=(R(-24),0,0); superel('CuC',(0,.03,.09),(.115,.185,.125),ne,cu,2.2); K.cu=cu
    for s in(-1,1): superel('AlC',(s*.118,.07,.10),(.022,.175,.085),mat('PluA','#202028',.4,coat=.4),cu,2.3,(R(8),0,s*R(5)))
    for i in range(4): superel('CoC',((i-1.5)*.030,.275,.045+.004*(i%2)),(.022,.115,.010),ne,cu,2.3,(R(12),0,-R((i-1.5)*7)))
    h=K.cab=vac('Cab',(0,-.115,.36),g); superel('CaC',(0,0,.05),(.092,.098,.092),ne,h,2.15); esfera('CuC2',(0,.045,-.045),(.075,.09,.10),ne,h,(R(-25),0,0)); superel('PiC',(0,-.145,.036),(.024,.088,.024),pi_,h,1.9,(R(7),0,0)); 
    for s in(-1,1): o=vac('Oj',(s*.062,-.062,.080),h); o.rotation_euler[2]=s*R(38); esfera('Ob',(0,0,0),(.031,.014,.033),mat('EsC','#f6efdc',.2,coat=.8),o); pu=vac('Pu',(0,-.010,0),o); esfera('On',(0,0,0),(.017,.009,.019),mat('OjN','#0c0a0a',.1,coat=1),pu); esfera('Br',(-.006,-.008,.008),(.005,.003,.006),mat('BriP','#fff',.3,em=3),pu); K.pu.append(pu)
    for s in(-1,1):
        tubo('PaC',[(s*.05,.04,.215),(s*.052,.035,.10),(s*.052,.02,.018)],.0095,pi_,g,nu=8)
        for a in(-28,0,28,180): d=V((sn(R(a)),-cs(R(a)),0)); tubo('DeC',[V((s*.052,.02,.014)),V((s*.052,.02,.016))+d*.035,V((s*.052,.02,.007))+d*.068],[.009,.008,.004],pi_,g,nr=8,nu=7)
    return K
# ---------------- hielo
def hielo(S_,cen,med,hueco,sem=2,cel=.95,z=.014,g=.006,junta=.014):
    """láminas de hielo recortadas: hueco: forma de shapely que deja libre la piedra y su estela"""
    from scipy.spatial import Voronoi; from shapely.geometry import Polygon; from shapely.geometry.polygon import orient
    r=np.random.default_rng(sem); n=int(max(med)*2.6/cel); C=np.stack(np.meshgrid(np.arange(-n,n+1),np.arange(-n,n+1)),2).reshape(-1,2)*cel+r.normal(0,cel*.30,((2*n+1)**2,2))+np.array(cen); vo=Voronoi(C)
    m=G('Hielo'); f=m.ru(m.P,5.5,7,.62); w=m.ru(m.esc(m.P,(22,7,1)),1,7,.72); m.fin(m.mz(m.rg(f,.35,.72),'#dcecf4','#ffffff'),m.rg(w,.3,.75,.03,.20),m.bu(w,.18,.004),Alpha=m.rg(m.ma('ADD',m.ma('MULTIPLY',f,.6),m.ma('MULTIPLY',w,.4)),.36,.66,.10,.50),IOR=1.31); lo=RL.Lote()
    for i,q in enumerate(vo.point_region):
        t=vo.regions[q]
        if not t or -1 in t: continue
        P=vo.vertices[t]; c=P.mean(0)
        if abs(c[0]-cen[0])>med[0] or abs(c[1]-cen[1])>med[1]: continue
        po=Polygon(P).buffer(-junta/2,join_style=2).difference(hueco); tl=r.normal(0,.0022,2)
        for u in getattr(po,'geoms',[po]):
            u=u.buffer(-.02).buffer(.02).simplify(.004)
            for u in getattr(u,'geoms',[u]):
                if u.is_empty or u.area<.02: continue
                P=np.array(orient(u).exterior.coords)[:-1]; k=len(P); b=len(lo.v); T_=[(p_[0],p_[1],z+float((p_-c)@tl)+g) for p_ in P]; lo.v+=[(x,y,q_-g) for x,y,q_ in T_]+T_; lo.f+=[tuple(range(b,b+k))[::-1],tuple(range(b+k,b+2*k))]+[(b+j,b+(j+1)%k,b+k+(j+1)%k,b+k+j) for j in range(k)]
    return lo.sale('Hielo',m.m)
def charco(z=.008,L=900,c='#4a3a2c'):
    """agua de unos centímetros: espejo que deja ver el lodo"""
    m=G('AguaP'); w=m.ru(m.esc(m.P,(3.,1.1,1)),2.2,4); m.fin(c,.03,m.bu(w,.10,.02),Alpha=.40,IOR=1.33); m.b.inputs['Specular IOR Level'].default_value=.9; return malla('AguaP',[(-L,-L,z),(L,-L,z),(L,L,z),(-L,L,z)],[(0,1,2,3)],m.m,None,None,False)

# ---------------- que nada atraviese nada
def choca():
    """pares de piezas que se cruzan: entre personajes, hielo, piedritas y el propio adorno contra cejas y ojos"""
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); IT=[]
    def raiz(o):
        while o.parent: o=o.parent
        return o.name
    for o in lib.S.collection.objects:
        n=o.name.split('.')[0]
        if o.type!='MESH' or o.hide_render or n in('Sierra1','Sierra2','Islote','AguaP','Luna'): continue
        e=o.evaluated_get(dg); me=e.to_mesh(); M=o.matrix_world; v=[M@q.co for q in me.vertices]
        if n=='Playa': continue
        a=np.array(v); IT.append((n,raiz(o),a.min(0),a.max(0),BVHTree.FromPolygons(v,[tuple(p.vertices) for p in me.polygons]))); e.to_mesh_clear()
    AD=('PajT','TaF','PeF','CoF'); CA=('CjP','PaP','PeP','EsP','BrP'); R_={}
    for i,(n,r,a,b,t) in enumerate(IT):
        for n2,r2,a2,b2,t2 in IT[i+1:]:
            if (a>b2).any() or (a2>b).any(): continue
            if r==r2 and not((n=='CjP' and n2 in('PaP','PeP','EsP')) or (n2=='CjP' and n in('PaP','PeP','EsP')) or (n in AD and n2 in CA) or (n2 in AD and n in CA)): continue
            k=len(t.overlap(t2))
            if k: R_[(r+'/'+n,r2+'/'+n2)]=R_.get((r+'/'+n,r2+'/'+n2),0)+k
    print('CHOQUES',R_ or 'ninguno',flush=True)
