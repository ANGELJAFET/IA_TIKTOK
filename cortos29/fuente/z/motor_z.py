"""El que camina en círculos: playa, mar que sube y baja, taller de zapatos y personajes."""
from zapatos import *
from zapatos import _MZ,_cx
import motor_k as MK
MK.BRAZ_K.clear(); MK.TREN_K.clear(); MK.BRAZ_K.update(MK._j('brazos_z.json')); hb=MK.hbk
# ---------------- arena y mar. El mar queda en +Y; la orilla base en y=OR_
OR_=3.2
def za(x,y):
    """altura de la arena"""
    b=.035*np.sin(x*.55+1)*np.cos(y*.47)+.018*np.sin(x*1.3+y*.8); k=np.clip((OR_+1.0-y)/3.0,.12,1); s=np.where(y>OR_-3.2,-(y-(OR_-3.2))**1.35*.030,(OR_-3.2-y)*.012); return b*k*np.clip(np.abs(y+2.2)/2.,0,1)+s
def zaf(x,y): 
    q=max(0,y-(OR_-3.2)); s=-(q**1.35)*.030 if y>OR_-3.2 else (OR_-3.2-y)*.012; k=min(1,max(.12,(OR_+1-y)/3)); return (.035*math.sin(x*.55+1)*math.cos(y*.47)+.018*math.sin(x*1.3+y*.8))*k*min(1,abs(y+2.2)/2)+s
class Playa:
    def __init__(s,noche=False,col=('#3fc1b4','#1b86a8'),lejos=1800,bru='#cfe0ea',x=(-26,26),fina=1.):
        n=int(340*fina); X=np.concatenate([np.linspace(-90,x[0],14,endpoint=False),np.linspace(*x,n),np.linspace(x[1],90,15)[1:]]); Y=np.concatenate([np.linspace(-34,-9,20,endpoint=False),np.linspace(-9,14,int(230*fina)),np.linspace(14,60,24)[1:]]); XX,YY=np.meshgrid(X,Y); q=np.maximum(0,YY-(OR_-3.2)); S_=np.where(YY>OR_-3.2,-(q**1.35)*.030,(OR_-3.2-YY)*.012); k=np.clip((OR_+1-YY)/3,.12,1); Z=(.035*np.sin(XX*.55+1)*np.cos(YY*.47)+.018*np.sin(XX*1.3+YY*.8))*k*np.minimum(1,np.abs(YY+2.2)/2)+S_
        g=G('ArenaZ'); P_=g.P; y=g.eje(P_,1); f=g.ru(P_,46,7,.7); on=g.ru(g.esc(P_,(1.,2.2,1)),1.6,6,.6,.8); c=g.mz(g.rg(g.ru(P_,.5,6),.35,.65),'#e2c48e','#f3dfb2') if not noche else g.mz(g.rg(g.ru(P_,.5,6),.35,.65),'#b79c78','#cdb48e'); c=g.mz(g.rg(f,.5,.72,0,.40),c,'#b08c5e'); hm=g.rg(g.ma('ADD',y,g.ma('MULTIPLY',g.ru(P_,.35,3),1.2)),OR_-1.2,OR_-.2); s.hum=hm.node; c=g.mz(hm,c,'#94734a' if not noche else '#6f5a48'); g.fin(c,g.rg(hm,0,1,.95,.28),g.bu(g.ma('ADD',g.ma('MULTIPLY',f,g.rg(hm,0,1,.35,.08)),g.ma('MULTIPLY',on,g.rg(hm,0,1,1.,.15))),.7,.05)); malla('ArenaP',np.stack([XX,YY,Z],2).reshape(-1,3),rejilla(len(X),len(Y),False),g.m)
        # agua: malla que se dobla con la distancia
        xs=np.sinh(np.linspace(-1,1,260)*4.6)/math.sinh(4.6)*lejos; ys=np.concatenate([np.linspace(-6,10,300),10+np.expm1(np.linspace(0,1,150)[1:]*6.2)/math.expm1(6.2)*lejos]); xs=np.sort(np.concatenate([np.linspace(-14,14,170),xs[np.abs(xs)>14]])); s.X,s.Y=np.meshgrid(xs,ys); q=np.maximum(0,s.Y-(OR_-3.2)); s.A=(.035*np.sin(s.X*.55+1)*np.cos(s.Y*.47)+.018*np.sin(s.X*1.3+s.Y*.8))*np.clip((OR_+1-s.Y)/3,.12,1)*np.minimum(1,np.abs(s.Y+2.2)/2)+np.where(s.Y>OR_-3.2,-(q**1.35)*.030,(OR_-3.2-s.Y)*.012)
        m=G('AguaZ').mueve(); P=m.P; at=m.nd('ShaderNodeUVMap').outputs[0]; pr=m.eje(at,0); cr=m.eje(at,1); y=m.eje(m.nd('ShaderNodeNewGeometry').outputs['Position'],1)
        a,b=col if not noche else ('#1c4a66','#0c2340'); c=m.mz(m.rg(y,OR_+3,OR_+70),a,b); c=m.mz(m.rg(pr,.0,.42),'#bfe3d2' if not noche else '#5d7f92',c); c=m.mz(m.rg(m.ru(m.esc(P,(.10,.35,1)),1,4),.40,.65,0,.35),c,b)
        n1=m.ru(P,2.6,8,.70); n2=m.ru(P,7.5,7,.7); red=m.rg(m.vo(m.nd('ShaderNodeVectorMath',{0:P,1:m.esc(m.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':1.3,'Detail':5}).outputs[1],(1.2,1.2,0))},operation='ADD').outputs[0],2.0,'DISTANCE_TO_EDGE'),.10,.015); fo=m.ma('MULTIPLY',m.rg(pr,.085,.012),m.rg(n2,.30,.52)); fo=m.ma('MAXIMUM',fo,m.ma('MULTIPLY',m.ma('MULTIPLY',red,m.rg(pr,.40,.06)),m.rg(n1,.40,.60,0,.8))); fo=m.ma('MAXIMUM',fo,m.ma('MULTIPLY',cr,m.rg(n2,.36,.54))); lejosb=m.ma('MULTIPLY',m.rg(m.ru(m.esc(P,(.22,.9,1)),1.2,6,.65),.62,.70),m.rg(y,OR_+8,OR_+30,0,.6)); fo=m.ma('MAXIMUM',fo,lejosb)
        h=m.ma('ADD',m.ru(m.esc(P,(.8,1.5,1)),1.8,8,.62,.4),m.ma('MULTIPLY',m.ru(m.esc(P,(.25,.6,1)),1,4),1.5)); m.fin(m.mz(fo,c,'#fbfdfa' if not noche else '#a9bccb'),m.rg(fo,0,1,.10,.8),m.bu(m.ma('ADD',h,m.ma('MULTIPLY',fo,.35)),.45,.09),0,Specular_IOR_Level=.5); al=m.rg(pr,.0,.035); m.pon(m.b.inputs['Alpha'],m.ma('MAXIMUM',al,m.ma('MULTIPLY',fo,.9))); m.bruma(2400,bru if not noche else '#1b2a50'); s.m=m
        a,b=s._m(0,0.,None); s.o=malla('MarF',a,rejilla(len(xs),len(ys),False),m.m,None,b); s.vi=np.empty(len(s.o.data.loops),int); s.o.data.loops.foreach_get('vertex_index',s.vi)
    def _m(s,t,sube,ola):
        """sube: cuánto trepa el agua en la arena (metros de alto); ola: (y, alto, ancho)"""
        X,Y=s.X,s.Y; le=np.clip((Y-OR_)/16,.0,1); Z=-.035+sube+.012*np.sin(X*.8+t*.7)*(1-le)+.016*np.sin(X*.37-t*.5)*(1-le); Z=Z+le*(.10*np.sin(Y*.42+t*1.15+.4*np.sin(X*.06))+.05*np.sin(Y*.81+X*.12+t*1.7)+.03*np.sin(X*.5-Y*.33+t*1.3)); C=np.zeros_like(Z)
        if ola:
            for yo,h,an in (ola if isinstance(ola,list) else [ola]):
                yc=yo+.35*np.sin(X*.33+1.)+.12*np.sin(X*1.1+t); d=(Y-yc)/an; b=np.where(d<0,np.exp(-(d*2.2)**2),np.exp(-(d*.9)**2)); Z=Z+h*b; C=np.maximum(C,np.exp(-((d+.15)*2.2)**2)*min(1,h/.12))
        pr=Z-s.A; Z=np.where(pr<-.02,s.A-.02-.03*np.clip(-pr,0,1),Z); return np.stack([X,Y,Z],2).reshape(-1,3),np.stack([np.clip(pr,0,2).ravel(),C.ravel()],1)
    def pon(s,t,sube=0.,ola=None):
        a,b=s._m(t,sube,ola); d=s.o.data; d.vertices.foreach_set('co',a.ravel()); d.uv_layers[0].data.foreach_set('uv',b[s.vi].ravel()); d.update(); s.m.mov.inputs[1].default_value=(.05*t,-.06*t,.18*t); s.sube=sube
    def alto(s,x,y,t):
        """nivel del agua para que algo flote"""
        le=min(1,max(0,(y-OR_)/16)); return -.035+s.sube+le*(.10*math.sin(y*.42+t*1.15+.4*math.sin(x*.06))+.05*math.sin(y*.81+x*.12+t*1.7)+.03*math.sin(x*.5-y*.33+t*1.3))
def vaiven(t,per=4.2,a=.05,f=0.): return a*(.5+.5*math.sin(tau*t/per+f))
def DIAZ(ex=.30,elev=38,rot=40,k=1.,nubes=.46,tinte=None,sol_c='#fff0d6'): EXA[0]=ex; RL.cielo(elev,rot,.16*k,nubes,1.05,3.,3.7*k,sol_c,col_nube=('#a9bccf','#ffffff')); lib.S.world.cycles.sampling_method='MANUAL'
def TARDEZ(ex=.34,elev=13,rot=62,k=1.): EXA[0]=ex; RL.cielo(elev,rot,.15*k,.50,1.05,2.,4.2*k,'#ffbd7a',col_nube=('#c98f96','#ffdcae'),tinte='#ffdcb8')
def NOCHEZ(ex=1.05,luna=(-.35,1,.42),k=1.15,r=60): EXA[0]=ex; cielo_noche(luna,k,r)
def palmas(L=((-7.5,-3.2,5.2),(7.8,-4.5,6.0),(-11,-6,6.6),(12.5,-2.6,5.4))):
    import sets
    for i,(x,y,h) in enumerate(L): palmera(x,y,h,i+1) if 0 else None
def isla(x=26,y=560,e=1.,luz=0.):
    g=G('IslaM'); c=g.mz(g.rg(g.ru(g.P,.05,6,.7),.4,.6),'#2f5a3c','#55804a'); g.fin(c,.95); g.bruma(1500,'#b9d0dd'); v=[];K=60;J=14
    for j in range(J):
        a=j/(J-1)
        for i in range(K): f=tau*i/K; r=(1-a)**.8; v.append((x+72*e*r*cs(f)*(1+.12*sn(3*f+1)),y+30*e*r*sn(f),-1+e*(22*a**1.1*(1+.25*sn(2*f+a*3))+5*sn(f*5)*a*(1-a)*2)))
    malla('IslaL',v,rejilla(K,J),g.m); s=esfera('LuzI',(x-14*e,y-31*e,3.6),(1,1,1),mat('LuzIs','#ffd98a',.5,em=30),None,nu=10,nv=8); s.scale=(max(.001,luz),)*3; return s
# ---------------- taller: frente en y=FR_, mira al mar (+Y)
FR_=-3.0; W_T=5.0; H_T=2.75; PI_=.16
def tablas(n,a,b,x0,x1,y,z0,z1,hue=(),dy=.10,sem=1,vert=True,an=.21,m=None):
    """pared de tablas parada en y, con huecos (x0,x1,z0,z1)"""
    r=random.Random(sem); L=Lote(); x=x0
    while x<x1-.02:
        w=min(an+r.uniform(-.02,.03),x1-x); zs=[(z0,z1)]
        for a0,a1,b0,b1 in hue:
            if x+w>a0+.01 and x<a1-.01: zs=[q for A in zs for q in((A[0],min(A[1],b0)),(max(A[0],b1),A[1])) if q[1]-q[0]>.02]
        for p,q in zs: L.caja((x+w/2,y+r.uniform(-.008,.008),(p+q)/2),(w-.012,dy,q-p-r.uniform(0,.02)))
        x+=w
    return L.sale('Tabla',m or AN_.mad(n,a,b,.45),.008)
def taller(luz=1.,noche=False,letrero=True,dentro=True,zs=True):
    """la casita de madera frente al mar"""
    y=FR_; x0,x1=-W_T/2,W_T/2; z=PI_; D_=3.6; pu=(-.52,.52,z-.02,z+2.08); ve=(1.0,2.05,z+.95,z+1.85); ve2=(-2.05,-1.0,z+.95,z+1.85)
    tablas('Tur','#3f9f9c','#63bdb4',x0,x1,y,z,z+H_T,(pu,ve,ve2)); [tablas('Tur','#3f9f9c','#63bdb4',x0,x1,y-D_,z,z+H_T,(),sem=2)]
    for s in(-1,1): o=tablas('Tur','#3f9f9c','#63bdb4',-D_/2,D_/2,0,z,z+H_T+.3,(),sem=3+s); o.rotation_euler[2]=R(90); o.location=(s*W_T/2,y-D_/2,0)
    pi=AN_.mad('Piso','#b98a58','#d8ac78',.4); L=Lote(); k=-W_T/2-.3
    while k<W_T/2+.3: L.caja((k+.09,y-D_/2+.55,z-.05),(.17,D_+1.1,.10)); k+=.18
    L.sale('PisoT',pi,.006); L=Lote(); [L.caja((q,y+1.02,z/2-.10),(.14,.14,.26)) for q in(-2.6,-1.3,0,1.3,2.6)]; L.sale('PilT',pi,.01); bl('Escal',(0,y+1.26,.045),(1.3,.30,.07),pi,None,.01)
    cr=AN_.mad('Crema','#f0dfb8','#fff3d6',.35); L=Lote()
    for a0,a1,b0,b1 in(ve,ve2): L.caja(((a0+a1)/2,y+.07,b0-.04),(a1-a0+.24,.16,.08)); L.caja(((a0+a1)/2,y+.06,b1+.04),(a1-a0+.20,.10,.09)); [L.caja((q,y+.06,(b0+b1)/2),(.09,.10,b1-b0)) for q in(a0-.04,a1+.04)]; L.caja(((a0+a1)/2,y,(b0+b1)/2),(.04,.05,b1-b0)); L.caja(((a0+a1)/2,y,(b0+b1)/2),(a1-a0,.05,.04))
    [L.caja((q,y+.06,z+1.05),(.10,.12,2.1)) for q in(-.58,.58)]; L.caja((0,y+.06,z+2.14),(1.30,.12,.11)); L.sale('MarcoT',cr,.012)
    for sx in(-1,1):  # contraventanas corales abiertas
        for k in(-1,1): bl('Contra',(sx*1.525+k*.80,y+.09,z+1.40),(.40,.05,.98),AN_.mad('Coral','#d9604a','#ef8268',.4),None,.01); [bl('ContL',(sx*1.525+k*.80,y+.122,z+1.05+.10*i),(.30,.02,.05),AN_.mad('Coral2','#b94a38','#d06a52',.4),None,.005) for i in range(8)]
    # techo de tejas al frente, con alero sobre la entrada
    tejas('Tejas',W_T+.9,2.75,AN_.tejaR(),None,(0,y-.55,z+H_T+.62),(R(20),0,R(180)),.22,.33,5); poly('TechoF',[(-2.2,0),(2.2,0),(0,.85)],W_T-.02,cr,None,(0,y-1.8,z+H_T-.02),(0,0,R(90)),0)
    [bl('Viga',(q,y+.55,z+1.36),(.11,.11,2.72),cr,None,.012) for q in(-2.55,2.55)]; [setattr(bpy.context.view_layer,'name',bpy.context.view_layer.name)]
    if letrero:
        bl('Letr',(0,y+.98,z+2.52),(2.3,.06,.46),AN_.mad('LetM','#7a4a2a','#9c6540',.2),None,.03); o=texto('LetT','ZAPATOS',(0,y+1.018,z+2.38),.36,pinta('LetC','#fff0c8',.6),None,.012,(R(90),0,R(180)),'LilitaOne-Regular.ttf'); [cil('Cad',(q,y+.98,z+2.80),.010,.20,mat('Acero','#aab4bd',.3,metal=.9),None,nu=8) for q in(-1.,1.)]
    if dentro:
        bl('FondoT',(0,y-D_+.12,z+1.4),(W_T-.2,.05,2.8),pinta('FonT','#e8c98f',.9),None,0); bl('MesaT',(1.5,y-1.1,z+.42),(1.3,.6,.84),madera('MadE','#c08548'),None,.02)
        if zs:
            for i in range(12): zap(i,IZQ,(-1.9+.33*i if i<6 else -1.9+.33*(i-6),y-D_+.32,z+(1.35 if i<6 else .85)),90,.30)
            [bl('RepT',(-1.05,y-D_+.28,z+q),(2.2,.30,.04),madera('MadE','#c08548'),None,.008) for q in(1.33,.83)]
    f=vac('Foco',(1.52,y-.42,z+1.95)); cil('CabF',(0,0,.42),.008,.80,mat('Neg','#1d1b1a',.6),f,nu=6); cil('SocF',(0,0,.06),.032,.08,mat('Neg','#1d1b1a',.6),f); b=esfera('BulF',(0,0,-.03),(.062,.062,.078),mat('BulbZ','#ffd98a',.3,em=1),f,nu=18,nv=12); lz=punto((1.52,y-.42,z+1.80),1,'#ffc46b',.10); lz2=area((1.52,y+.10,z+1.40),(1.52,y+3,0),1,.9,'#ffc46b'); 
    def pr(v,k=1.):
        """v 0..1: foco"""
        lz.data.energy=(90 if noche else 34)*v*k; lz2.data.energy=(60 if noche else 8)*v*k; D.materials['BulbZ'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.05+(26 if noche else 9)*v
    pr(luz); return pr
def fondo_tierra():
    """atrás del taller: monte y palmeras"""
    me=RL.arbol_malla('ArbZ',5,4.6,RL.hojas('HArb','#2f6a2a','#5c9a3c','#8fae4a',1500),RL.simple('TArb','#5b4a38','#7d6a52',5),.20,6000); r=random.Random(3)
    for i in range(26): x=-22+44*i/25+r.uniform(-.6,.6); RL.clon(me,(x,r.uniform(-15,-10) if abs(x)<4.5 else r.uniform(-13,-7.5),-.2),r.uniform(.75,1.25),r.uniform(0,6))
    for x,y,h in((-5.6,-4.9,5.4),(5.4,-6.0,6.2),(-9.5,-5.6,6.6),(10.2,-5.0,5.6)): palmera_(x,y,h)
def palmera_(x,y,h,inc=.5,sem=0):
    """palmera de costa: tronco curvo con anillos y hojas de muchas tiras"""
    r=random.Random(int(x*7+sem)); s=1 if x<0 else -1; P=[(x+s*inc*(q**1.7)*1.6,y+.3*q*q,h*q-.15) for q in np.linspace(0,1,9)]; tubo('PlT',P,[.20]+[.13]*6+[.11,.13],mat('TrPal','#8a6d52',.9,bump=.8,bumpe=16,ruido=.3),None,nr=50,nu=12); top=V(P[-1]); v=[];F=[]
    for i in range(15):
        a=tau*i/15+r.uniform(-.15,.15); L=r.uniform(1.8,2.3); el=r.uniform(.15,1.05); d=V((cs(a),sn(a),0)); la=V((-sn(a),cs(a),0)); pr=None; n=24
        for k in range(n+1):
            q=k/n; c=top+d*(L*q*cs(el*.6))+V((0,0,L*(q*sn(el)-.95*q*q)))
            if pr is not None:
                b=len(v); w=.028*(1-q)+.006; v+=[tuple(pr-la*w),tuple(pr+la*w),tuple(c+la*w),tuple(c-la*w)]; F.append((b,b+1,b+2,b+3)); l=.55*(sn(math.pi*min(1,.12+.86*q))**.7)
                for sg in(-1,1): m=(pr+c)/2; t=m+la*(sg*l*.80)+d*(l*.45)+V((0,0,-l*(.40+.25*r.random()))); md=(m*.5+t*.5)+V((0,0,l*.12)); an=d*.034; b=len(v); v+=[tuple(m-an),tuple(m+an),tuple(md+an*1.3),tuple(t),tuple(md-an*1.3)]; F.append((b,b+1,b+2,b+3,b+4) if sg>0 else (b+4,b+3,b+2,b+1,b))
            pr=c
    malla('PlH',v,F,mat('HojaPl%d'%(sem%2),['#5f8f3e','#4f8038'][sem%2],.55,ruido=.25,bumpe=3),None,None,False); [esfera('Coco',(top.x+.16*cs(i*1.7),top.y+.16*sn(i*1.7),top.z-.14),.11,mat('CocoV','#7d8f3a',.6),None,nu=14,nv=10) for i in range(5)]
# ---------------- personajes: jóvenes, más altos y con cabeza menor
def pies_zap(g,q,ld=DER,li=IZQ,L=.285):
    """cambia las botas redondas por zapatos de verdad; el pie -1 es el derecho"""
    for s,l in((-1,ld),(1,li)):
        b=next(p for p in g.pi if p[0]==s); b[2].hide_render=True; b[2].visible_camera=False; o=zap(q,l,p=g.root,L=L,n='ZapP'); b[2].scale=(1e-4,)*3; g.__dict__.setdefault('zz',{})[s]=o
    v=g.pie
    def pie(s,p,rz=0,rx=0):
        v(s,p,rz,rx); a=V((s*.115*g.w,0,.36))+V(g.cad.location)-V((0,0,.40)); f=V(p)+V((0,.034,.135)); m=(a+f)/2+V((s*.01,-max(0,.27-(a-f).length)*.8,0)); next(q for q in g.pi if q[0]==s)[1].pon([a+V((0,0,.05)),m,f],[.105*g.w,.088,.062]); o=g.zz[s]; q=V(p); o.location=q+V((0,-.045-.0,.002+.13*L*0+abs(math.sin(rx))*.10*(1 if rx<0 else .6))); o.rotation_euler=(rx,0,rz)
    g.pie=pie; [g.pie(s,(s*.115*g.w,0,0)) for s in(-1,1)]; return g
def joven(g,cab=.84): g.cab.scale=(cab,)*3; return g
def pelo_abril(g):
    """melena ondulada recogida atrás y pañuelo coral"""
    Pe=g.Pe; superel('Pc',(0,.045,.385),(.372,.325,.325),Pe,g.cab,2.5,f=lambda q:np.array([q[0],q[1] if q[1]>-.42 else -.42,max(q[2],-.62)]))
    for i,(x,z,rx,rz_) in enumerate(((-.26,.47,.11,.08),(-.15,.555,.12,.075),(0,.585,.12,.07),(.14,.555,.13,.08),(.26,.48,.11,.09))): esfera('Fle',(x,-.235+.55*x*x,z),(rx,.075,rz_),Pe,g.cab,(R(-18),R(x*120),0),nu=20,nv=12)
    for s in(-1,1): tubo('Mch',[(s*.335,-.12,.44),(s*.375,-.13,.30),(s*.355,-.11,.17),(s*.372,-.10,.07)],[.045,.042,.034,.012],Pe,g.cab,nu=10)
    co=pinta('PanA','#f2705a',.85,.10,4,.3); v=[]
    K=44
    for z_,r_ in((-.045,1.0),(-.04,1.045),(.04,1.045),(.045,1.0)):
        for i in range(K+1): a=math.pi*i/K; v.append((.385*r_*cs(a),.02+z_*1.1-.03*sn(a),.36+.352*r_*sn(a)))
    malla('PanAb',v,rejilla(K+1,4,False),co,g.cab)
    for s in(-1,1): esfera('Lzo',(s*.085,-.005,.752),(.085,.035,.045),co,g.cab,(0,R(-s*24),0),nu=18,nv=10)
    esfera('Lzn',(0,-.005,.735),(.036,.036,.036),co,g.cab,nu=14,nv=10)
    q=g.cola=vac('Tre',(0,.33,.42),g.cab)
    for i in range(6): r=(.135,.15,.145,.125,.095,.055)[i]; esfera('Tz',(.02*(-1)**i,.10+.05*sn(i*.6),.02-.105*i),(r,r*.85,r*.9),Pe,q,(0,R(20*(-1)**i),0),nu=20,nv=12)
    toro('Laz',(0,.045,.03),.075,.028,co,q,(R(70),0,0),nu=22,nv=8)
    for s in(-1,1): esfera('Aret',(s*.36,-.015,.185),(.022,.022,.03),mat('Laton','#d9a441',.3,metal=.9),g.cab,nu=12,nv=8)
def abril(q=('tenis','#f7f1e4','#f2705a'),ld=DER,li=IZQ):
    mg=wm('RayA',lambda:MK_ray('RayA','#fff6e6','#4f9fb0',9)); g=Muneco('Abril','#c68a5f','#4a2a1c','#2f5f8f',mg,'#f7f1e4',1.42,.84,pelo_abril)
    loft('Cami',[(.10,.262*.84,.215*.84,0),(.3,.222*.84,.187*.84,0),(.42,.180*.84,.155*.84,0),(.47,.092,.092,0)],mg,g.tor,36,uvk=(1,5),exp=.85)
    cu=wm('DelC',lambda:RL.simple('DelC','#8a5230','#a9683c',6,.75,None,.4,.004).m)
    v=[];K=22;pr=[(-.27,.262,.232,1.25),(-.18,.255,.226,1.22),(-.05,.245,.200,1.15),(.06,.236,.196,1.0),(.15,.215,.186,.72),(.28,.190,.168,.62),(.335,.178,.158,.58)]
    for z,rx,ry,an in pr:
        for i in range(K): a=-math.pi/2+an*(-1+2*i/(K-1)); v.append((rx*cs(a),ry*sn(a)*1.02-.004,z))
    o=malla('Delan',v,rejilla(K,len(pr),False),cu,g.tor); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.014; s.offset=0
    bl('BolD',(0,-.232,-.075),(.20,.030,.12),wm('DelC2',lambda:RL.simple('DelC2','#a9683c','#c08048',6,.75,None,.4,.004).m),g.tor,.010,(R(-6),0,0)); cil('MgT',(.055,-.245,.0),.013,.13,madera('MadE','#c08548'),g.tor,nu=10); bl('CbT',(.055,-.245,.07),(.07,.028,.030),mat('Acero','#aab4bd',.3,metal=.9),g.tor,.006)
    for s in(-1,1): tubo('TirD',[(s*.095,-.160,.325),(s*.090,-.125,.405),(s*.075,-.055,.455)],.014,cu,g.tor,nu=8)
    joven(g); pies_zap(g,q,ld,li); g._pelo=1; return g
def MK_ray(n,a,b,k):
    g=G(n); u=g.nd('ShaderNodeUVMap').outputs[0]; s=g.rg(g.ma('SINE',g.ma('MULTIPLY',g.eje(u,1),tau*k)),.15,.4); g.fin(g.mz(s,a,b),.9,g.bu(g.ru(g.nd('ShaderNodeTexCoord').outputs['Object'],60,4),.4,.006)); return g.m
def cola_(g,t,k=1.,vx=0.): g.cola.rotation_euler=(R(-6+4*sn(t*2.1)*k-vx*26+8*vx*sn(t*15)),R(5*sn(t*1.7)*k),R(3*sn(t*1.3)*k))
def pelo_el(g):
    """rizos despeinados"""
    Pe=g.Pe; superel('Pc',(0,.05,.40),(.362,.312,.30),Pe,g.cab,2.5,f=lambda q:np.array([q[0],q[1] if q[1]>-.50 else -.50,max(q[2],-.42)])); r=random.Random(7)
    for i in range(30):
        a=r.uniform(-.2,math.pi+.2) if i>9 else -math.pi/2+(i-4.5)*.26; el=r.uniform(.35,1.45) if i>9 else .72+.10*(i%2); x,y,z=.345*cs(a)*cs(el),.30*sn(a)*cs(el)+.03,.40+.315*sn(el); q=r.uniform(.075,.105); esfera('Riz',(x,y,z),(q,q*.9,q*.85),Pe,g.cab,(r.uniform(-1,1),r.uniform(-1,1),0),nu=16,nv=10)
def el(ld=DER,li=DER,q=('tenis','#3f8f4a','#f4ead6')):
    """el muchacho de la otra isla; por los nervios, dos derechos"""
    ca=pinta('CamE','#fbf3e2',.9,.08,5,.35); g=Muneco('El','#a86d47','#1f1512',ca,ca,'#3f8f4a',1.50,.92,pelo_el); az=pinta('PanE','#c7a06a',.9)
    for s,t_,b in g.pi: t_.o.data.materials.clear() if hasattr(t_,'o') else None; (t_.o.data.materials.append(az) if hasattr(t_,'o') else None)
    loft('Pant',[(-.108,.235*.92+.012,.19*.92+.012,0),(-.05,.262*.92+.012,.212*.92+.012,0),(.03,.262*.92+.010,.212*.92+.010,0),(.05,.255*.92,.207*.92,0)],az,g.tor,36,exp=.85)
    v=[(-.055,-.175,.455),(0,-.196,.330),(.055,-.175,.455)]; malla('Esc',[(-.050,-.133,.462),(0,-.1755,.335),(.050,-.133,.462)],[(0,1,2)],g.P,g.tor,None,False); [esfera('BoE',(0,-.186-.012*k,.27-.07*k),(.011,.007,.011),pinta('Btn','#b98a58',.5),g.tor,nu=10,nv=6) for k in range(3)]
    joven(g); pies_zap(g,q,ld,li,.30); return g
def tino():
    """don Tino: digno, abrigo vino, tricornio y pata de palo"""
    ab=pinta('Abr','#7a2432',.85,.14,4,.35); la=mat('Laton','#d9a441',.3,metal=.9); g=Muneco('Tino','#c98a5e','#cfc6b8',ab,ab,'#2b2320',1.40,1.10,None,None,barba_larga); g.barba.scale=(.95,.95,.52); [t_.o.data.materials.__setitem__(0,pinta('PanT','#3a4a5e',.9)) for s,t_,b in g.pi]; loft('Fald',[(-.17,.335,.285,.03),(-.15,.338,.288,.03),(0,.300,.248,0),(.12,.278,.226,0)],ab,g.tor,40,exp=.85,tapa=False)
    cr=pinta('Sol','#f3e6c6',.9); loft('Chl',[(-.02,.20,.02,-.232),(.2,.15,.02,-.212),(.40,.09,.02,-.175)],cr,g.tor,20,exp=.8); [esfera('BoT',(s*.12,-.235+.02*k,.02+.11*k),(.018,.012,.018),la,g.tor,nu=12,nv=8) for s in(-1,1) for k in range(3)]
    ne=pinta('Fie','#2b2626',.8,.1,5,.3); q=vac('Tric',(0,.03,.60),g.cab); q.rotation_euler[0]=R(-7); v=[];K=72
    for r_,dz in((.33,.0),(.42,.02),(.50,.07),(.535,.15),(.52,.155),(.485,.08),(.40,.035),(.32,.03)):
        for i in range(K): a=tau*i/K; k=.5+.5*cs(3*(a+math.pi/2)); rr=r_*(1+.16*k*(r_-.3)/.2); zz=dz*(1.35-.95*k); v.append((rr*cs(a),rr*sn(a)*.92,zz))
    malla('TriA',v,rejilla(K,8),ne,q); loft('TriC',[(.0,.335,.31,0),(.10,.325,.30,0),(.20,.28,.26,0),(.245,.18,.17,0),(.25,.02,.02,0)],ne,q,40); loft('TriB',[(.03,.345,.32,0),(.075,.342,.317,0)],la,q,40,tapa=False)
    tubo('Plu',[(.24,.10,.10),(.34,.18,.30),(.46,.30,.40),(.60,.40,.36)],[.02,.07,.075,.015],pinta('PluB','#f6efe2',.9),q,nu=10)
    # pata de palo en la pierna derecha (-1): solo compra izquierdos
    for s,t_,b in g.pi:
        if s==-1: b.hide_render=True; b.visible_camera=False; b.scale=(1e-4,)*3
    m=madera('MadP','#a8693a'); p=g.palo=vac('Palo',(0,0,0),g.root); loft('PalM',[(0,.040,.040,0),(.02,.046,.046,0),(.14,.036,.036,0),(.20,.045,.045,0),(.25,.085,.085,0),(.30,.095,.095,0),(.31,.02,.02,0)],m,p,24); toro('PalA',(0,0,.255),.088,.012,la,p,nu=24,nv=8)
    pies_zap(g,('escolar','#231d1b','#3a302c','#1f1a18'),DER,IZQ,.30); g.zz[-1].hide_render=True; g.zz[-1].visible_camera=False; v0=g.pie
    def pie(s,pp,rz=0,rx=0):
        v0(s,pp,rz,rx)
        if s==-1: p.location=V(pp); p.rotation_euler=(rx,0,rz); t_=next(q for q in g.pi if q[0]==-1)[1]; a=V((-.115*g.w,0,.36))+V(g.cad.location)-V((0,0,.40)); f=V(pp)+V((0,0,.27)); t_.pon([a+V((0,0,.05)),(a+f)/2+V((0,0,.01)),f],[.115,.105,.090])
    g.pie=pie; [g.pie(s,(s*.13*g.w,0,0)) for s in(-1,1)]; return g
def pasos(g,t,v,f=2.4,br=.9,inc=4,lev=.085):
    """camina en su lugar a v m/s (el que llama mueve la raíz); el pie en el suelo no patina"""
    e=g.root.scale[0]; p=t*f*math.pi; l=v/(2*f*e)*1.0
    for s in(-1,1):
        q=(p/tau+(0 if s>0 else .5))%1; y,z,rx=((-l+2*l*(q/.5)),0,0) if q<.5 else (l-2*l*ss(0,1,(q-.5)/.5),lev*math.sin(math.pi*(q-.5)/.5),R(-26*math.sin(math.pi*min(1,(q-.5)/.30)) if q<.8 else 0)); g.pie(s,(s*.115*g.w,y,z),0,rx); a=-cs(tau*q)*l*br*.9; g.mano(s,(s*(.30),-.05-a*.9,.05+.05*abs(a)/max(l,.01)))
    g.cad.location[2]=.40+.014*abs(cs(p)); g.tor.rotation_euler=(R(inc),R(2.5*sn(p)),R(4*cs(p)))
# ---------------- huellas
def huella_m(): return wm('Huella',lambda:RL.simple('Huella','#8f7146','#a5855a',9,.95,None,.5,.004).m)
def huella(lado,x,y,rz,L=.40,z=None):
    """hoyito con forma de zapato: orilla levantada y fondo oscuro"""
    k=('H',lado)
    if k not in _MZ or not _vivo(_MZ[k]):
        C=contorno(1.,.185,0.,34,lado); v=[];cen=(sum(q[0] for q in C)/34,sum(q[1] for q in C)/34)
        for e,z_ in((1.25,-.004),(1.10,.014),(1.0,.012),(.90,.003),(.5,.002)): v+=[(cen[0]+(a-cen[0])*e,cen[1]+(b-cen[1])*e,z_) for a,b in C]
        me=D.meshes.new('HueM'); f=[q[::-1] for q in rejilla(34,5)]; f=[q[::-1] for q in f]+[tuple(range(4*34,5*34))]; me.from_pydata(v,[],f); me.materials.append(D.materials['ArenaZ']); me.materials.append(huella_m()); me.polygons.foreach_set('material_index',[0]*(34*2)+[1]*(34*2)+[1]); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.update(); _MZ[k]=me
    o=D.objects.new('HueZ',_MZ[k]); lib.S.collection.objects.link(o); o.location=(x,y,zaf(x,y) if z is None else z); o.scale=(L,)*3; o.rotation_euler=(0,0,R(rz)); return o
def _vivo(m):
    try: m.name; return True
    except ReferenceError: return False

def orilla_y(sube):
    """hasta dónde llega el agua (y) con esa subida"""
    v=-.035+sube; return (-v/.030)**(1/1.35) if v<0 else -v/.012
def trae(t,t0,x,y1,dur=1.1,y0=5.0):
    """un zapato que llega con la ola a (x,y1): devuelve (loc, giro) para el tiempo t; t0 = momento en que queda en la arena"""
    u=ss(t0-dur,t0,t); y=y0+(y1-y0)*u; return y,u
def olita(t,t0,alto=.055,bajo=-.075,sube=.75,baja=1.3):
    """subida del agua: llega a lo más alto en t0"""
    return bajo+(alto-bajo)*(ss(t0-sube,t0,t)*(1-ss(t0+.05,t0+baja,t)))
def cresta(t,t0,y0=11.,y1=1.6,dur=1.5,h=.15):
    """la ola que viene: (y, alto, ancho)"""
    u=(t-(t0-dur-.15))/dur; 
    if u<0 or u>1.15: return (60,0,.6)
    return (y0+(y1-y0)*u,h*ss(0,.25,u)*(1-ss(.85,1.12,u)),.55)
def tor_mundo(g,p): bpy.context.view_layer.update(); return g.tor.matrix_world@V(p)
def rollo(p,loc,rot=(0,0,0),e=1.):
    """cartita enrollada con hilo"""
    g=vac('Rollo',loc,p); g.rotation_euler=rot; g.scale=(e,)*3; cil('RoP',(0,0,0),.030,.20,pinta('Papel','#f7ecd0',.9),g,nu=18); toro('RoH',(0,0,0),.032,.006,pinta('Hilo','#c8503a',.8),g,nu=18,nv=6); return g
def interior(noche=False,vela=False):
    """taller por dentro: pared de zapatos, todos izquierdos y todos hacia el mismo lado; se ve desde -Y"""
    mundo('#9fb4bd' if not noche else '#1c2742',.55 if not noche else .22); tablas('Cre','#e2bf86','#f0d6a4',-4.2,4.2,1.6,0,4.8,(),sem=5,an=.26); L=Lote(); k=-4.2
    while k<4.2: L.caja((k+.09,-1.7,-.05),(.17,6.8,.10)); k+=.18
    L.sale('PisoT',AN_.mad('Piso','#b98a58','#d8ac78',.4),.006); m=madera('MadE','#c08548'); r=random.Random(4); j=0
    for i in range(9):
        z=.62+.40*i; bl('RepT',(0,1.42,z-.02),(8.2,.30,.035),m,None,.008); x=-3.95
        while x<3.95: zap(j%len(TODOS),IZQ,(x,1.42,z),90,.27+.05*r.random()); j+=1 if r.random()<.8 else 2; x+=.385+.03*r.random()
    if noche: area((-2.4,-3.0,2.8),(0,.6,1.),60,1.4,'#7f9be0'); 
    else: area((-3.0,-2.6,3.2),(0,.8,1.2),300,1.3,'#fff0d8'); area((3.2,-3.4,2.4),(0,.6,1.),90,2.6,'#bfe0ea')
def mostrador(x=0,y=.35,w=1.7,h=.80,d=.62):
    m=madera('MadM','#b8804a'); bl('MeT',(x,y,h-.03),(w,d,.06),m,None,.015); [bl('MeP',(x+a*(w/2-.08),y+b*(d/2-.08),(h-.06)/2),(.08,.08,h-.06),m,None,.01) for a in(-1,1) for b in(-1,1)]; bl('MeF',(x,y+d/2-.06,h-.16),(w-.2,.03,.18),m,None,.008); return h
def caja_z(p,loc,rz=0,e=1.):
    """caja de zapatos y su tapa aparte"""
    g=vac('CajaZ',loc,p); g.rotation_euler[2]=R(rz); g.scale=(e,)*3; m=pinta('Carton','#cfa46c',.9,.12,5,.3); w,d,h=.46,.40,.20
    bl('CaF',(0,0,.008),(w,d,.016),m,g,0); [bl('CaL',(s*(w/2-.006),0,h/2),(.012,d,h),m,g,.002) for s in(-1,1)]; [bl('CaL',(0,s*(d/2-.006),h/2),(w,.012,h),m,g,.002) for s in(-1,1)]; pa=pinta('Seda','#fff6e6',.9,.05,9,.6); bl('Sed',(0,0,.022),(w-.04,d-.04,.012),pa,g,.004)
    t=vac('TapaZ',(0,0,h),g); g['h']=h; bl('TaF',(0,0,.012),(w+.03,d+.03,.014),pinta('CartT','#b9854c',.9,.12,5,.3),t,.002); [bl('TaL',(s*(w/2+.010),0,-.012),(.010,d+.03,.05),pinta('CartT','#b9854c',.9,.12,5,.3),t,.002) for s in(-1,1)]; [bl('TaL',(0,s*(d/2+.010),-.012),(w+.03,.010,.05),pinta('CartT','#b9854c',.9,.12,5,.3),t,.002) for s in(-1,1)]; return g,t
def bote_lleno(loc,rz=0,e=1.55,lado=DER,capas=5,c='#e8a83a'):
    """el bote con los zapatos acomodados por capas, sin encimarse"""
    b=bote(None,loc,e,c); b.rotation_euler[2]=R(rz); r=random.Random(9); n=0; L=.235; dx,dy,dz=.108,.262,.135; bajos=[k for k,q in enumerate(TODOS) if q[0] in('tenis','mocasin','bailarina','alpargata','taquetes','escolar','zueco','sandalia','chancleta','conejo')]; 
    for k in range(capas):
        z=-.12+dz*k
        for j in range(12):
            y=1.42-dy*j
            if y<-1.30 or (k>=2 and .62<y<1.6): continue
            u=-y/1.7; w=(.62*(1-max(0,u)**2.4*.98)-.05)*min(1,(max(.05,(z+.32)/.76))**.55)-.055
            m_=int(max(0,2*w)/dx); 
            for i in range(m_): x=(i-(m_-1)/2)*dx; zap(bajos[r.randrange(len(bajos))] if k<capas-1 else r.randrange(len(TODOS)),lado,(x+r.uniform(-.004,.004),y+r.uniform(-.012,.012)+.02*(i%2),z),r.uniform(-3,3)+(0 if k%2 else 180),L,b,n='ZapB'); n+=1
    return b
