"""El pueblo sin sol: nieve, casas de tabla, iglesia, abetos, montañas y el espejo de don Viktor. La cámara mira hacia +Y."""
from elenco_f import *
from espejo import _mano0
import real as RL, lib
from antigua import wm
from sets import rayo
Gm=RL.G; Lote=RL.Lote
AZ='#7f97c4'      # color del aire en la sombra
# ---------- ruido rápido
_T={}
def _vn(X,Y,s):
    if s not in _T: _T[s]=np.random.default_rng(int(s*97)+5).uniform(0,1,(256,256))
    t=_T[s]; i=np.floor(X).astype(int); j=np.floor(Y).astype(int); u=X-i; v=Y-j; u=u*u*u*(u*(u*6-15)+10); v=v*v*v*(v*(v*6-15)+10); f=lambda a,b:t[(i+a)&255,(j+b)&255]
    return (f(0,0)*(1-u)+f(1,0)*u)*(1-v)+(f(0,1)*(1-u)+f(1,1)*u)*v
def fbm(X,Y,e,s=0,o=5,r=.5,cr=False):
    z=0;a=1;n=0; X=np.asarray(X,float)*e+31.7; Y=np.asarray(Y,float)*e+17.3
    for k in range(o):
        q=_vn(X,Y,s+k); q=(1-np.abs(2*q-1))**2 if cr else q; z=z+a*q; n+=a; a*=r; X,Y=1.62*X+1.18*Y+5.2,-1.18*X+1.62*Y+9.1
    return z/n
# ---------- nieve
def nieve_m(n='Nieve',piso=None,sol_=False,Lb=900,bc=AZ):
    """piso: (x,y,radio) zona pisada"""
    def f():
        g=Gm(n); P=g.P; a=g.ru(P,.45,6,.6); c=g.mz(g.rg(a,.32,.68),'#dfe7f4','#fbfcff'); f_=g.ru(P,9,7,.68); h=g.ma('ADD',g.ma('MULTIPLY',f_,.8),g.ma('MULTIPLY',g.ru(P,55,5,.7),.22)); ro=.86
        if piso:
            d=g.nd('ShaderNodeVectorMath',{0:P,1:(piso[0],piso[1],0)},operation='DISTANCE').outputs['Value']; k=g.rg(g.ma('ADD',d,g.ma('MULTIPLY',g.ru(P,.7,6,.65),4.2)),piso[2]+3.6,piso[2]+.6); hu=g.nd('ShaderNodeTexVoronoi',{'Vector':g.nd('ShaderNodeVectorMath',{0:P,1:g.esc(g.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':3.,'Detail':3}).outputs[1],(.3,.3,.0))},operation='ADD').outputs[0],'Scale':3.3},feature='SMOOTH_F1').outputs['Distance']; hu=g.rg(hu,.10,.42); c=g.mz(g.ma('MULTIPLY',k,g.rg(g.ru(P,2.1,7,.7),.30,.72,.12,.62)),c,'#b3bccd'); h=g.ma('ADD',h,g.ma('MULTIPLY',g.ma('MULTIPLY',k,hu),2.6))
        g.fin(c,ro,g.bu(h,.62,.035),Specular_IOR_Level=.32); return g.bruma(Lb,bc,.75).m
    return wm(n,f)
def suelo_n(f,cen=(0,0),n=380,lej=420,fino=5.6,m=None):
    u=np.linspace(-1,1,n); g=np.sinh(u*fino); g=g/g.max()*lej; X,Y=np.meshgrid(cen[0]+g,cen[1]+g); Z=f(X,Y); return malla('Suelo',np.stack([X,Y,Z],2).reshape(-1,3),rejilla(n,n,False),m or nieve_m('NieveP',(0,-1.,6.2)))
def zp(X,Y):   # altura de la plaza: plana al centro, bordos a la orilla
    X=np.asarray(X,float); Y=np.asarray(Y,float); d=np.hypot(X,(Y+1)*.9); k=np.clip((d-6.0)/5,0,1); k=k*k*(3-2*k); cal=np.exp(-(X/2.2)**2)*np.clip((Y+2)/6,0,1); return k*(1-cal*.95)*(.10+.42*fbm(X,Y,.32,3,4))+.012*(fbm(X,Y,1.9,8,3)-.5)*(1-k)
# ---------- casas
def tabla(c,gas=.16): 
    def f():
        g=Gm('Tn'+c); P=g.P; r=g.nd('ShaderNodeNewGeometry').outputs['Random Per Island']; o=g.nd('ShaderNodeVectorMath',{0:P,1:g.nd('ShaderNodeCombineXYZ',{0:g.ma('MULTIPLY',r,37.),1:0.,2:g.ma('MULTIPLY',r,11.)}).outputs[0]},operation='ADD').outputs[0]; a=g.ru(g.esc(o,(7,7,.7)),1.6,7,.66)
        import colorsys; h,l,s=colorsys.rgb_to_hls(*lin(c)[:3]); q=lambda k:(*colorsys.hls_to_rgb(h,min(.95,l*k),s),1); col=g.mz(r,q(.80),q(1.16)); col=g.mz(g.rg(a,.72-.3*gas,.86-.3*gas,0,.7),col,'#8b7a68'); esq=g.rg(g.ru(P,3.4,7,.72),.56,.70,0,.0); col=g.mz(g.rg(g.eje(P,2),.75,.05,0,.55),col,'#dfe6f2'); return g.fin(g.mz(esq,col,'#e8eef8'),.72,g.bu(a,.4,.010)).bruma(900,AZ,.75).m
    return wm('Tn'+c,f)
def cojin(n,w,l,e,m,p,loc,rot,sem=1,sob=.0):
    """colchón de nieve redondo sobre un techo: x ancho, baja por -y"""
    nx,ny=34,22; v=[]
    for j in range(ny):
        for i in range(nx):
            a,b=i/(nx-1)*2-1,j/(ny-1); k=(1-abs(a)**7)*(1-abs(2*b-1)**9); on=.16*sn(i*.9+sem)+.10*sn(i*2.1+2*sem); y=-l*b*(1+(.035*on if b>.6 else 0)); v.append((a*w/2,y,e*max(0,k)**.42*(1+.18*sn(a*5+sem)*sn(b*4))))
    k=len(v); v+=[(x,y,-.004) for x,y,_ in v]; F=rejilla(nx,ny,False); F=[q[::-1] for q in F]+[tuple(i+k for i in q) for q in F]; b=[i for i in range(nx)]+[nx*j+nx-1 for j in range(1,ny)]+[nx*(ny-1)+i for i in range(nx-2,-1,-1)]+[nx*j for j in range(ny-2,0,-1)]; F+=[(b[i],b[(i+1)%len(b)],b[(i+1)%len(b)]+k,b[i]+k) for i in range(len(b))]
    return malla(n,v,F,m,p,None,True,loc,rot)
def vela(e=5.): return mat('LuzC%g'%e,'#ffb04a',.5,em=e)
def vent(p,x,y,z,w,h,mar,luz=True,flor=False,e=5.):
    g=vac('Vn',(x,y,z),p); bl('VnV',(0,.01,h/2),(w,.05,h),vela(e) if luz else mat('VidF','#22304a',.12,coat=.6),g,0)
    for s in(-1,1): bl('VnM',(s*(w/2+.045),-.03,h/2),(.10,.11,h+.20),mar,g,.012)
    for q in(0,h): bl('VnM',(0,-.034,q+(.05 if q else -.05)),(w+.26,.13,.10),mar,g,.012)
    bl('VnC',(0,-.028,h/2),(.045,.05,h),mar,g,.005); [bl('VnC',(0,-.029,h*q),(w,.045,.04),mar,g,.005) for q in((.36,.70) if h>.9 else (.52,))]
    esfera('VnN',(0,-.075,-.005),(w/2+.12,.075,.055),nieve_m(),g,nu=20,nv=10); return g
def puerta(p,x,y,c,mar,w=.95,h=1.95,abre=0.):
    g=vac('Pt',(x,y,0),p); q=vac('PtH',(-w/2,-.02,0),g); q.rotation_euler[2]=-R(abre); m=pinta('PtaC'+c,c,.5,.10,3,.25); bl('PtB',(w/2,0,h/2),(w,.07,h),m,q,.012); [bl('PtP',(w/2+s*w*.22,-.04,z),(w*.34,.03,hh),m,q,.012) for s in(-1,1) for z,hh in((h*.26,h*.36),(h*.70,h*.40))]; esfera('PtO',(w*.86,-.075,h*.47),.035,mat('Laton','#d9a441',.3,metal=.9),q,nu=14,nv=9)
    if abre: bl('PtI',(0,.10,h/2),(w,.04,h),vela(3.2),g,0)
    for s in(-1,1): bl('PtM',(s*(w/2+.07),-.03,h/2+.03),(.14,.14,h+.10),mar,g,.015)
    bl('PtM',(0,-.04,h+.09),(w+.34,.18,.16),mar,g,.02); esfera('PtN',(0,-.09,h+.185),(w/2+.18,.12,.075),nieve_m(),g,nu=24,nv=10); bl('PtG',(0,-.34,.07),(w+.5,.62,.14),mat('Losa','#8e97a8',.9,bump=.5,bumpe=9),g,.03); return g
def casan(x,y,rz=0,w=4.2,d=3.6,h=2.5,c='#a83a2c',mar='#f4efe4',pt='#2f5a4a',sem=1,pi=52,luz=True,abre=0.,z=0,hum=True,det=True,frente='aguilon'):
    """casa de tablas verticales, techo empinado con nieve gorda; el aguilón (frente) mira a -Y"""
    r=random.Random(sem); g=vac('Casn',(x,y,z)); g.rotation_euler[2]=R(rz); tm=tabla(c); mm=pinta('Marc'+mar,mar,.6,.05,3,.2); al=w/2*math.tan(R(pi)); L=Lote(); pa=.19; n=int(w/pa)
    bl('CuN',(0,0,h/2),(w-.06,d-.06,h),tm,g,0); bl('ZoN',(0,0,.16),(w+.10,d+.10,.34),mat('Losa','#8e97a8',.9,bump=.5,bumpe=9),g,.03)
    for i in range(n):
        X=-w/2+(i+.5)*w/n; H=h+max(.0,al*(1-abs(X)/(w/2)))-.03
        for s in(-1,1): L.caja((X,s*(d/2-.005),.30+(H-.30)/2),(w/n-.012,.035,H-.30)); L.caja((X+w/n/2,s*(d/2+.018),.30+(H-.36)/2),(.045,.025,H-.38)) if det and i<n-1 else None
    n=int(d/pa)
    for i in range(n):
        for s in(-1,1): L.caja((s*(w/2-.005),-d/2+(i+.5)*d/n,.30+(h-.30)/2),(.035,d/n-.012,h-.30))
    o=L.sale('TaN',tm,.004); o.parent=g; poly('AgN',[(-w/2+.03,0),(w/2-.03,0),(0,al-.02)],d-.07,tm,g,(0,0,h-.01),b=0)
    # techo
    sl=math.hypot(w/2,al); ex=.42; ma=mat('TecN','#3a332f',.8,bump=.5,bumpe=12)
    for s in(-1,1):
        q=vac('Aln',(0,0,h+al+.03),g); q.rotation_euler[2]=R(90)*s; bl('Tec',(0,-(sl+ex)/2,0),(d+.8,sl+ex,.10),ma,vac('A2',(0,0,0),q),.01); q.children[0].rotation_euler[0]=R(pi); cojin('NvT',d+.86,sl+ex+.03,.30,nieve_m(),q.children[0],(0,.10,.055),(0,0,0),sem+s*2)
        for yy in(-d/2-.36,d/2+.36): a,b=V((0,yy,h+al-.03)),V((s*(w/2+ex*cs(R(pi))),yy,h-ex*sn(R(pi))-.03)); m_=(a+b)/2; bl('Bar',m_,(.055,.20,(b-a).length),mm,g,.01,(0,math.atan2(b.x-a.x,b.z-a.z),0)).scale=(1,1,1)
    tubo('CmN',[(0,-d/2-.40,h+al+.17),(0,0,h+al+.20),(0,d/2+.40,h+al+.17)],.17,nieve_m(),g,nr=10,nu=14)
    for s in(-1,1):
        for t in(-1,1): bl('EsN',(s*(w/2+.0),t*(d/2+.0),h/2+.14),(.17,.17,h-.28),mm,g,.012)
    # frente
    y0=-d/2-.03; px=-w*.22 if sem%2 else w*.22
    puerta(g,px,y0,pt,mm,abre=abre); vent(g,-px,y0,1.0,.92,1.02,mm,luz); vent(g,0,y0,h+.32,.74,.86,mm,luz and sem%3!=0)
    for s in(-1,1): 
        for t in(-.25,.25): q=vent(g,s*(w/2+.03),t*d,1.0,.80,1.0,mm,luz and (sem+t>0)); q.rotation_euler[2]=s*R(90)
    # carámbanos
    ic=mat('Hielo','#dcecff',.08,coat=.8,alfa=.62)
    for s in(-1,1):
        X=s*(w/2+ex*cs(R(pi))+.02); Z=h-ex*sn(R(pi))-.02
        for i in range(int(d/.17)): 
            if r.random()<.72: l=r.uniform(.07,.30); loft('Ic',[(-l,.003,.003,0),(-l*.5,.013,.013,0),(0,.026,.026,0)],ic,g,7,loc=(X,-d/2-.3+i*.19+r.uniform(-.04,.04),Z))
    if hum:
        cx,cy=w*.18,d*.18; zc_=h+al*(1-abs(cx)/(w/2)); bl('Chi',(cx,cy,zc_+.35),(.50,.50,1.25),mat('Lad','#8d5b4c',.95,bump=.6,bumpe=8),g,.02); bl('Chi',(cx,cy,zc_+.98),(.62,.62,.10),mat('Losa','#8e97a8',.9,bump=.5,bumpe=9),g,.02); esfera('ChN',(cx,cy,zc_+1.04),(.31,.31,.10),nieve_m(),g,nu=20,nv=10); g['hu']=(cx,cy,zc_+1.1)
    return g
def humo(g,n=9,sem=1,k=1.):
    """humo de chimenea; devuelve f(t)"""
    r=random.Random(sem); m=wm('HumoN',lambda:_nube_m('HumoN','#cfd6e6',.30)); p=V(g['hu']); O=[(esfera('Hum',(0,0,-99),1,m,g,nu=16,nv=12),r.random(),r.uniform(.7,1.3)) for _ in range(n)]
    def an(t):
        for i,(o,f,e) in enumerate(O): u=(i/n+t*.085)%1; o.location=p+V((.55*u*u+.10*sn(u*9+f*6),.10*sn(u*7+f),2.7*u*k)); q=(.13+.46*u)*e; o.scale=(q,q,q*.9)
    for o,_,_ in O: o.visible_shadow=False
    an(0); return an
def _nube_m(n,c,a):
    g=Gm(n); lw=g.nd('ShaderNodeLayerWeight',{'Blend':.35}).outputs['Facing']; al=g.ma('MULTIPLY',g.ma('POWER',g.ma('SUBTRACT',1.,lw),2.2),a); g.fin(c,1.); g.pon(g.b.inputs['Alpha'],al); g.b.inputs['Emission Color'].default_value=lin(c); g.b.inputs['Emission Strength'].default_value=.10; return g.m
def iglesia(x,y,rz=0,c='#f3efe6',e=1.,luz=True,z=0):
    g=vac('Igle',(x,y,z)); g.rotation_euler[2]=R(rz); g.scale=(e,)*3; tm=tabla(c,.05); mm=pinta('MarcI','#d9d2c4',.6,.05); te=mat('PizN','#33404a',.7,bump=.6,bumpe=10); q=casan(0,3.6,0,5.0,7.2,3.4,c,'#d9d2c4','#5a3524',3,55,luz,hum=False,det=False); q.parent=g; L=Lote(); 
    for i in range(12):
        X=-1.1+2.2*(i+.5)/12
        for s in(-1,1): L.caja((X,-1.1*s*1.0-.0,3.6),(.17,.04,7.0)); L.caja((1.1*s,X,3.6),(.04,.17,7.0))
    o=L.sale('TaI',tm,.004); o.parent=g; bl('ToI',(0,0,3.6),(2.16,2.16,7.0),tm,g,0); [bl('EsI',(a*1.1,b*1.1,3.5),(.18,.18,7.2),mm,g,.015) for a in(-1,1) for b in(-1,1)]; bl('CoI',(0,0,7.15),(2.6,2.6,.22),mm,g,.03)
    puerta(g,0,-1.14,'#5a3524',mm,1.1,2.2); vent(g,0,-1.14,3.1,.7,1.2,mm,luz); poly('Lum',arco(.95,1.35),.06,mat('Hueco','#1a2236',.9),g,(0,-1.13,5.3),b=0); 
    poly('LumM',arco(1.12,1.46),.04,mm,g,(0,-1.115,5.25),b=.01); br=mat('Bronce','#b9803c',.35,metal=.85); loft('CamI',[(-.52,.34,.34,0),(-.46,.33,.33,0),(-.30,.24,.24,0),(-.08,.18,.18,0),(0,.04,.04,0)],br,g,24,loc=(0,-1.20,6.35))
    v=[(-1.35,-1.35,7.2),(1.35,-1.35,7.2),(1.35,1.35,7.2),(-1.35,1.35,7.2),(0,0,11.8)]; malla('Agu',v,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],te,g,None,False); v=[(a*1.42,b*1.42,z_) for z_,a,b in((7.18,-1,-1),(7.18,1,-1),(7.18,1,1),(7.18,-1,1))]; v2=[(a*.78,b*.78,9.35) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; k=malla('AgN2',v+v2,[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)],nieve_m(),g,None,False); s=k.modifiers.new('s','SOLIDIFY'); s.thickness=.16; s.offset=1
    bl('Crz',(0,0,12.2),(.08,.08,1.0),mat('Laton','#d9a441',.3,metal=.9),g,.01); bl('Crz',(0,0,12.35),(.5,.08,.08),mat('Laton','#d9a441',.3,metal=.9),g,.01); return g
# ---------- abetos
def abeto_me(k=0):
    n='AbeM%d'%k
    if n in D.meshes: return D.meshes[n]
    r=np.random.default_rng(k+3); V_=[];F=[];M=[]
    def quad(a,b,c,d,m): i=len(V_); V_.extend([a,b,c,d]); F.append((i,i+1,i+2,i+3)); M.append(m)
    H=1.; W=34
    for j in range(W):
        u=j/(W-1); z=.10+.86*u; R0=.33*(1-u)**.85+.012; nb=int(13-6*u)
        for i in range(nb):
            a=tau*(i+r.uniform(-.3,.3))/nb+j*2.4; R1=R0*r.uniform(.78,1.12); d=np.array([cs(a),sn(a),0]); s=np.array([-sn(a),cs(a),0]); up=np.array([0,0,1.]); P0=np.array([0,0,z]); K=3
            pts=[P0+d*R1*q+up*(-.20*R1*q-.34*R1*q*q) for q in np.linspace(0,1,K+1)]; w=[.012,.055*(1-u*.4),.045*(1-u*.4),.006]
            for q in range(K):
                A,B=pts[q],pts[q+1]; quad(A-s*w[q]-up*.018,A,B,B-s*w[q+1]-up*.018,0); quad(A,A+s*w[q]-up*.018,B+s*w[q+1]-up*.018,B,0)
                if r.random()<.88: h=up*.011; k2=.80; quad(A-s*w[q]*k2+h-up*.012,A+h*1.7,B+h*1.7,B-s*w[q+1]*k2+h-up*.012,1); quad(A+h*1.7,A+s*w[q]*k2+h-up*.012,B+s*w[q+1]*k2+h-up*.012,B+h*1.7,1)
            for q in range(5): t=r.uniform(.3,1); e=np.array(pts[0])*(1-t)+pts[-1]*t+s*r.normal(0,.03); quad(e,e+s*.006,e+s*.006-up*.04+d*.012,e-up*.04+d*.012,0)
    i=len(V_); 
    for z,ra in((0,.022),(.95,.004)): V_.extend([np.array([ra*cs(tau*q/7),ra*sn(tau*q/7),z]) for q in range(7)])
    for q in range(7): F.append((i+q,i+(q+1)%7,i+7+(q+1)%7,i+7+q)); M.append(2)
    me=D.meshes.new(n); me.from_pydata([tuple(q) for q in V_],[],F); me.materials.append(wm('Abe',lambda:RL.simple('Abe','#173026','#2c5140',3,.9).bruma(900,AZ,.75).m)); me.materials.append(nieve_m()); me.materials.append(mat('TroA','#4a3527',.95)); me.polygons.foreach_set('material_index',M); me.update(); return me
def abeto(x,y,z=0,H=5.,k=0,rz=0): o=D.objects.new('Abeto',abeto_me(k%3)); lib.S.collection.objects.link(o); o.location=(x,y,z-.05); o.scale=(H*1.05,H*1.05,H); o.rotation_euler[2]=rz; return o
# ---------- montañas
class Monte:
    """pared del valle. lit: máscara de sol en el material; Z1 = altura hasta donde llega la sombra (rectángulo x0..x1)"""
    def __init__(s,f,x0=-420,x1=420,y0=60,y1=620,nx=420,ny=260,luz=None,som=None,e=3.0,Lb=1500,bc='#a9bcdc',noche=False,cs_='#ffdba6',fb=.8,bosque=1.):
        # y con más detalle cerca
        v=np.linspace(0,1,ny)**1.5; X,Y=np.meshgrid(np.linspace(x0,x1,nx),y0+(y1-y0)*v); X=X*(.35+.65*(Y-y0)/(y1-y0)); Z=f(X,Y); s.f=f
        g=Gm('MonteM'); P=g.P; N=g.nd('ShaderNodeNewGeometry').outputs['Normal']; nz=g.eje(N,2); z=g.eje(P,2); r1=g.ru(g.esc(P,(1,1,2.2)),.030,9,.66); r2=g.ru(P,.16,7,.7)
        roc=g.rg(g.ma('ADD',nz,g.ma('MULTIPLY',g.ma('SUBTRACT',r1,.5),1.15)),.72,.56); ni=g.mz(g.rg(r2,.3,.7),'#dde6f4','#fbfdff'); ro=g.mz(g.rg(r2,.3,.7),'#3c4048','#7a7f88'); col=g.mz(roc,ni,ro)
        bos=g.ma('MULTIPLY',g.rg(g.ma('ADD',g.ma('ADD',z,500.*(1-bosque)),g.ma('MULTIPLY',r1,60.)),78.,48.),g.rg(g.ru(P,.055,8,.75),.42,.52)); ar=g.vo(g.esc(P,(1,1,.22)),.62); col=g.mz(g.ma('MULTIPLY',bos,g.rg(ar,.86,.50,.0,.93)),col,g.mz(g.rg(r2,.35,.65),'#13241c','#27413a'))
        g.fin(col,.95,g.bu(g.ma('ADD',r2,g.ma('MULTIPLY',r1,2.)),.8,2.2))
        if luz is not None:
            S_=V(luz).normalized(); nb=g.b.inputs['Normal'].links[0].from_socket; dt=g.ma('MAXIMUM',g.nd('ShaderNodeVectorMath',{0:nb,1:tuple(S_)},operation='DOT_PRODUCT').outputs['Value'],0.); k=1.
            if som:
                a,b,zt=som; x=g.eje(P,0); s.z1=g.nd('ShaderNodeValue'); s.z1.outputs[0].default_value=zt; den=g.ma('MULTIPLY',g.rg(x,a-1.2,a+1.2),g.rg(x,b+1.2,b-1.2)); den=g.ma('MULTIPLY',den,g.rg(g.ma('SUBTRACT',z,s.z1.outputs[0]),1.2,-1.2)); k=g.ma('SUBTRACT',1.,den)
            s.k=g.nd('ShaderNodeValue'); s.k.outputs[0].default_value=e; em=g.ma('MULTIPLY',g.ma('MULTIPLY',dt,k),s.k.outputs[0]); g.pon(g.b.inputs['Emission Color'],g.mz(1.,col,cs_,'MULTIPLY')); g.pon(g.b.inputs['Emission Strength'],em)
        g.bruma(Lb,bc,fb); s.g=g; s.o=malla('Monte',np.stack([X,Y,Z],2).reshape(-1,3),rejilla(nx,ny,False),g.m)
def pared(X,Y,y0=75,alt=190,sem=2,muesca=None,fondo=330):
    q=np.clip((Y-y0)/(fondo),0,1); s=q*q*(3-2*q); A=fbm(X,Y,.0062,sem,6,.52,True); B=fbm(X,Y,.022,sem+9,5,.55,True); C=fbm(X,Y,.0045,sem+4,3); h=alt*s*(.45+.55*A+.35*C)+30*q**.6*B*np.clip(q*4,0,1)
    if muesca:
        xm,w,z0=muesca; k=np.exp(-(np.abs(X-xm)/w)**2.6); h=h*(1-k)+np.minimum(h,z0+7*fbm(X,Y,.05,3))*k
    return h
