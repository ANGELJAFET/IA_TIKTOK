"""El pueblo de los muñecos: calle de montaña en otoño con neblina, casas de paja, parada, bodega, bus, escuela y corredor."""
from elenco3 import *
from gente import *
import real as RL, lib
from real import G,Lote,arbol_malla,clon
from scipy.spatial import cKDTree
NIE='#cfd6d6'                      # color de la neblina
def wm(n,f):
    if n not in lib._M: lib._M[n]=f()
    return lib._M[n]
def obj(g): return g.nd('ShaderNodeTexCoord').outputs['Object']
def isla_(g): return g.nd('ShaderNodeNewGeometry').outputs['Random Per Island']
def neb(g,L=190,c='#dfe0da',f=1.2): return g.bruma(L,c,f)
# ---------- materiales
def mad_m(c='#6b4a34',n=None,k=1.):
    def f():
        g=G('Mad'+c); r=isla_(g); o=g.nd('ShaderNodeVectorMath',{0:g.P,1:g.nd('ShaderNodeCombineXYZ',{0:g.ma('MULTIPLY',r,31.),1:g.ma('MULTIPLY',r,17.),2:g.ma('MULTIPLY',r,9.)}).outputs[0]},operation='ADD').outputs[0]
        a=g.ru(g.esc(o,(5,5,1.1)),1.5,8,.66,.6); h,l,s=__import__('colorsys').rgb_to_hls(*lin(c)[:3]); q=lambda k_:__import__('colorsys').hls_to_rgb(h,min(.95,l*k_),s)+(1,)
        co=g.mz(g.rg(a,.3,.7),q(.45),q(1.35)); co=g.mz(g.rg(r,0,1,0,.35),co,q(.6)); return neb(g.fin(co,.72,g.bu(a,.5*k,.012))).m
    return wm('Mad'+c,f)
def cal_m():
    def f(): g=G('Cal'); a=g.ru(g.P,1.2,7,.62); b=g.ru(g.P,16,5); c=g.mz(g.rg(a,.3,.7),'#d9cdb4','#f0e7d2'); c=g.mz(g.rg(g.ru(g.esc(g.P,(3,3,.4)),1.,6),.55,.75,0,.4),c,'#a9977a'); return neb(g.fin(c,.95,g.bu(b,.3,.01))).m
    return wm('Cal',f)
def papel_m(luz=0.):
    def f(): g=G('Shoji%.1f'%luz); a=g.ru(g.P,40,4); c=g.mz(g.rg(a,.3,.7),'#efe6d0','#fff8e6'); g.fin(c,.8,Emission_Color='#ffcf8a',Emission_Strength=luz); return neb(g).m
    return wm('Shoji%.1f'%luz,f)
def teja_m(c='#5a6672'):
    def f(): g=G('Kawara'); r=isla_(g); a=g.ru(g.P,2.2,6); co=g.mz(g.rg(r,0,1),'#4a545e','#76828c'); co=g.mz(g.rg(a,.5,.72,0,.6),co,'#6d7552'); return neb(g.fin(co,.5,g.bu(g.ru(g.P,30,4),.25,.006))).m
    return wm('Kawara',f)
def paja_m():
    def f():
        g=G('PajaT'); r=isla_(g); a=g.ru(g.P,.8,6); co=g.mz(g.rg(r,0,1),'#7a6241','#c9ab72'); co=g.mz(g.rg(a,.46,.66,0,.7),co,'#6f7a45'); return neb(g.fin(co,.95)).m
    return wm('PajaT',f)
def suelo_m():
    def f():
        g=G('SueM'); P=g.P; x=g.eje(P,0); a=g.ru(P,.7,7,.62); b=g.ru(P,9,7,.7); co=g.mz(g.rg(a,.32,.68),'#6e5a3f','#8f7a55'); co=g.mz(g.rg(g.ru(P,1.7,8,.7),.44,.60),co,'#66733a'); co=g.mz(g.rg(b,.45,.75,0,.5),co,'#4a3d2b')
        return neb(g.fin(co,.95,g.bu(g.ma('ADD',b,a),.7,.05))).m
    return wm('SueM',f)
def calle_m(xc=0,w=2.9,mojado=0.):
    def f():
        g=G('Calle%.1f'%mojado); P=g.P; a=g.ru(P,.6,7,.6); b=g.ru(P,60,5,.7); d=g.ma('ABSOLUTE',g.ma('SUBTRACT',g.eje(P,0),xc)); co=g.mz(g.rg(a,.3,.7),'#a39b8a','#c4bba6'); co=g.mz(g.rg(b,.42,.75,0,.45),co,'#837c6c')
        hu=g.rg(g.ma('ABSOLUTE',g.ma('SUBTRACT',d,.62)),.34,.05,0,.35); co=g.mz(hu,co,'#7d776b'); mu=g.ma('MULTIPLY',g.rg(d,w/2-.55,w/2-.05),g.rg(g.ru(P,2.6,8,.7),.36,.56)); co=g.mz(mu,co,'#5f6c3a')
        v=g.nd('ShaderNodeVectorMath',{0:P,1:g.esc(g.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':1.6,'Detail':6}).outputs[1],(.7,.7,0))},operation='ADD').outputs[0]; gt=g.ma('MULTIPLY',g.rg(g.vo(g.esc(v,(1,1,0)),.55,'DISTANCE_TO_EDGE'),.006,.001),g.rg(g.ru(P,.4,2),.54,.62)); co=g.mz(g.ma('MULTIPLY',gt,.7),co,'#4a463c')
        if mojado: ch=g.rg(g.ru(P,.55,4),.44,.60); co=g.mz(g.ma('MULTIPLY',ch,.45),co,'#3d3c38'); ro=g.mz(ch,(.55,)*3+(1,),(.06,)*3+(1,))
        else: ro=.92
        return neb(g.fin(co,g.eje(ro,0) if mojado else ro,g.bu(g.ma('SUBTRACT',b,g.ma('MULTIPLY',gt,2.)),.45,.012))).m
    return wm('Calle%.1f'%mojado,f)
def piedra_m():
    def f(): g=G('Muro'); r=isla_(g); a=g.ru(g.P,3.,8,.66); co=g.mz(g.rg(r,0,1),'#6f7170','#a3a298'); co=g.mz(g.rg(a,.5,.7,0,.75),co,'#5f6f3e'); return neb(g.fin(co,.92,g.bu(a,.8,.03))).m
    return wm('Muro',f)
# ---------- cielo y cerros
def cielo_m(tarde=0.,noche=False,lluvia=False):
    w=D.worlds.new('WM'); lib.S.world=w; w.use_nodes=True; g=G.__new__(G); g.t=w.node_tree; bg=next(x for x in g.t.nodes if x.type=='BACKGROUND'); d=g.nd('ShaderNodeTexCoord').outputs['Generated']; z=g.eje(d,2)
    C=('#101a33','#26365a','#0a1024') if noche else ('#b9c0c2','#a4adb2','#8f9aa1') if lluvia else ('#f3dcb4','#e2ddd2','#a7bccb') if not tarde else ('#ffc27e','#f1c9a4','#8fa6c4')
    n=g.ru(g.esc(d,(2.2,2.2,6)),1.4,7,.58,.4); c=g.mz(g.rg(z,.0,.16),C[0],C[1]); c=g.mz(g.rg(z,.12,.7),c,C[2]); c=g.mz(g.ma('MULTIPLY',g.rg(n,.42,.68),.55 if not noche else .25),c,'#ffffff' if not noche else '#3a4a70')
    if noche: s=g.vo(d,90.); c=g.mz(g.ma('MULTIPLY',g.rg(s,.06,.015),g.rg(z,.05,.3)),c,'#ffffff')
    g.t.links.new(c,bg.inputs[0]); bg.inputs[1].default_value=.60 if noche else 1.05 if lluvia else 1.45
    if noche: sol((.5,.35,-.7),.5,'#9fb4ff',4)
    elif lluvia: sol((.2,.4,-.9),.5,'#dfe8ee',30)
    else: sol((.62,-.42+.0*tarde,-.52 if not tarde else -.26),5.2,'#ffd9a2' if not tarde else '#ffb36a',2.)
def cerro_m(k,noche=False):
    def f():
        g=G('CerM%d'%k); P=g.P; z=g.eje(P,2); a=g.ru(P,.045,6); b=g.ru(P,.35,7,.7); co=g.mz(g.rg(a,.35,.65),'#35583c','#5f8450'); co=g.mz(g.rg(g.ru(P,.10,5),.46,.60,0,.9),co,'#d0642a'); co=g.mz(g.rg(b,.4,.7,0,.6),co,'#1d2f26'); g.fin(co,1.,g.bu(b,1.,1.6))
        L=(170,270,460)[k]; c='#26355a' if noche else '#dfe0da'; g.bruma(L,c,.30 if noche else 1.25)
        # la neblina se junta abajo
        em=g.nd('ShaderNodeEmission',{0:c,1:.30 if noche else 1.40}); mx=g.nd('ShaderNodeMixShader',{0:g.ma('MULTIPLY',g.rg(g.ma('ADD',z,g.ma('MULTIPLY',g.ru(g.esc(P,(.02,.02,.05)),1.,5),(18,30,50)[k])),(26,46,82)[k],(6,14,30)[k]),.94)}); src=g.o.inputs[0].links[0].from_socket; g.t.links.new(src,mx.inputs[1]); g.t.links.new(em.outputs[0],mx.inputs[2]); g.t.links.new(mx.outputs[0],g.o.inputs[0]); return g.m
    return wm('CerM%d%d'%(k,noche),f)
def cerros_m(noche=False):
    from mathutils import noise as MN
    for k,(d0,fo,al,az) in enumerate(((62,70,46,(-75,75)),(150,120,88,(-70,70)),(330,240,170,(-60,60)))):
        nx,ny=240,46; v=[]
        for j in range(ny):
            q=j/(ny-1); r=d0+fo*q
            for i in range(nx):
                a=R(az[0]+(az[1]-az[0])*i/(nx-1)); x=r*sn(a); y=r*cs(a); p=V((x/(90*(1+k*1.2))+k*7.3,y/(90*(1+k*1.2)),k*3.1)); h=.62+.75*MN.fractal(p,1.,2.,5); val=ss(0,.30,abs(sn(a)+.10)) if k<2 else 1.; v.append((x,y,-3+al*max(0,h)*ss(0,.75,q)*(.35+.65*val)+(1.2+k)*MN.fractal(p*14,.9,2.,3)))
        malla('Cerro',v,rejilla(nx,ny,False),cerro_m(k,noche))
# ---------- árboles
def cedro_me():
    def f():
        r=np.random.default_rng(4); v=[];F=[];uv=[]; n=2600
        for i in range(n):
            u=r.random()**.8; z=.10+.90*u; R_=.165*(1-u)**.75+.012; a=r.uniform(0,tau); q=R_*r.uniform(.35,1.05); c=np.array([q*cs(a),q*sn(a),z-.03*q/R_]); d=np.array([cs(a),sn(a),-.55]); d/=np.linalg.norm(d); t=np.array([-sn(a),cs(a),0]); L=.050*r.uniform(.6,1.2); w=.019; b=len(v); v+=[c-t*w,c+t*w,c+d*L+t*w*.4,c+d*L-t*w*.4]; F.append((b,b+1,b+2,b+3)); s=r.random(); uv+=[(s,z)]*4
        g=G('Cedro'); u_=g.nd('ShaderNodeUVMap').outputs[0]; c=g.mz(g.rg(g.eje(u_,0),0,1),'#1f3a2b','#4d6f42'); ob=g.nd('ShaderNodeObjectInfo').outputs['Random']; c=g.mz(g.rg(ob,.0,1.,0,.45),c,'#6a6f35'); g.fin(c,.8); neb(g,150); o=malla('CedB',v,F,g.m,None,uv,False); me=o.data; D.objects.remove(o); return me
    return wm('_cedro',f)
def arce_me(k=0):
    def f():
        pal=(('#e0532a','#f39a35','#c2331f'),('#f0b13c','#f7d264','#d9822b'),('#c93b28','#ee6a34','#8f2620'))[k%3]; mh=RL.hojas('HojA%d'%k,*pal,L=170); mt=RL.simple('TroA%d'%k,'#4a3a2f','#6d5a48',3.,.9,170,.6,.02); o=arbol_malla('ArceB%d'%k,11+k*5,1.,mh,mt,hoja=.024,nh=5200,ancho=1.15); return o if isinstance(o,bpy.types.Mesh) else o.data
    return wm('_arce%d'%k,f)
def cedro(x,y,z=0,h=7.,rz=0): return clon(cedro_me(),(x,y,z-.3),h,rz)
def arce(x,y,z=0,h=4.,k=0,rz=0): return clon(arce_me(k),(x,y,z-.05),h,rz)
def hojitas(n=260,caja_=(-3,3,-3,7),z=.012,sem=2,z2=None):
    """hojas caídas en el suelo"""
    r=np.random.default_rng(sem); v=[];F=[]
    for i in range(n):
        x,y=r.uniform(*caja_[:2]),r.uniform(*caja_[2:]); a=r.uniform(0,tau); e=r.uniform(.022,.045); b=len(v); P=[(0,1.1),(.35,.45),(1,.35),(.5,-.1),(.6,-.8),(0,-.45),(-.6,-.8),(-.5,-.1),(-1,.35),(-.35,.45)]; ti=r.uniform(-.35,.35,2); v.append((x,y,z+.006))
        for px,py in P: q=(px*cs(a)-py*sn(a))*e; w=(px*sn(a)+py*cs(a))*e; v.append((x+q,y+w,z+.004+abs(q*ti[0]+w*ti[1])))
        F+=[(b,b+1+j,b+1+(j+1)%10) for j in range(10)]
    def f(): g=G('HojS'); r_=isla_(g); c=g.mz(g.rg(r_,0,.5),'#c93b28','#f0a23a'); c=g.mz(g.rg(r_,.6,1.),c,'#8f5a2a'); return g.fin(c,.6).m
    return malla('HojSue',v,F,wm('HojS',f),None,None,False)
def hojas_vuelan(n=16,caja_=((-2,2),(-1,4),(0,3.4)),sem=5,v=(.35,-.12,-.42)):
    r=random.Random(sem); C=['#d9482b','#f0a23a','#e2702e']; L=[]
    for i in range(n): o=poly('HojV',[(0,.045),(.016,.016),(.044,.014),(.02,-.006),(.026,-.036),(0,-.02),(-.026,-.036),(-.02,-.006),(-.044,.014),(-.016,.016)],.0025,mat('HojV%d'%(i%3),C[i%3],.6),b=0); L.append((o,[r.uniform(*q) for q in caja_],r.uniform(0,6),r.uniform(.8,1.3)))
    def an(t):
        for o,p,f,k in L: q=[p[i]+v[i]*k*t+(.12*sn(t*2*k+f) if i<2 else 0) for i in range(3)]; q=[caja_[i][0]+(q[i]-caja_[i][0])%(caja_[i][1]-caja_[i][0]) for i in range(3)]; o.location=q; o.rotation_euler=(t*2.1*k+f,t*1.3+f,t*1.7*k)
    return an
def pasto_m(n=26000,zona=lambda x,y:(abs(x)>1.55),caja_=(-7,7,-5,9),sem=1,zf=None,al=(.05,.17)):
    r=np.random.default_rng(sem); x=r.uniform(caja_[0],caja_[1],n); y=r.uniform(caja_[2],caja_[3],n); ok=np.array([zona(a,b) for a,b in zip(x,y)])&(np.sin(x*2.3+1)*np.sin(y*1.9)+r.uniform(-.6,.8,n)>-.05); x,y=x[ok],y[ok]; m=len(x); a=r.uniform(*al,m); an=r.uniform(0,tau,m); z=np.array([zf(p,q) for p,q in zip(x,y)]) if zf else 0*x; b=np.stack([x,y,z-.01],1); t=np.stack([np.cos(an),np.sin(an),0*an],1)*.008; tp=b+np.stack([r.uniform(-.4,.4,m)*a,r.uniform(-.4,.4,m)*a,a],1)
    def f(): g=G('PasM'); c=g.mz(isla_(g),'#5d6a2c','#b5a556'); return neb(g.fin(c,.8)).m
    malla('Pasto',np.stack([b-t,b+t,tp],1).reshape(-1,3),np.arange(3*m).reshape(-1,3),wm('PasM',f),None,None,False)
# ---------- casas
def paja_techo(p,w,d,h,sem=1,n=5200):
    """techo de paja a cuatro aguas, grueso: w x d en la base, alto h"""
    r=np.random.default_rng(sem); cu=w*.30; B=[(-w/2,-d/2,0),(w/2,-d/2,0),(w/2,d/2,0),(-w/2,d/2,0)]; T=[(-cu,0,h),(cu,0,h)]
    base=malla('TecB',[*B,*T,*[(x*.95,y*.95,-.26) for x,y,_ in B]],[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4),(7,6,0,1)[::-1],(8,7,1,2)[::-1],(9,8,2,3)[::-1],(6,9,3,0)[::-1],(6,7,8,9)],paja_m(),p,None,False)
    v=[];F=[]
    def cara(a,b,c,e,m):
        a,b,c,e=map(np.array,(a,b,c,e)); no=np.cross(b-a,e-a); no=no/np.linalg.norm(no)
        for _ in range(m):
            s=r.random(); u=r.random(); q=a+(b-a)*s; t=e+(c-e)*s; P=q+(t-q)*u; dn=(q-t); dn=dn/np.linalg.norm(dn); la=(b-a)/np.linalg.norm(b-a); L=r.uniform(.22,.42); W=r.uniform(.016,.034); k=len(v); o=no*r.uniform(.012,.055); v.extend([P+o*.3-la*W-dn*L*.2,P+o*.3+la*W-dn*L*.2,P+o+dn*L+la*W*.6,P+o+dn*L-la*W*.6]); F.append((k,k+1,k+2,k+3))
    B=[np.array(q) for q in B]; T=[np.array(q) for q in T]; cara(B[0],B[1],T[1],T[0],int(n*.36)); cara(B[2],B[3],T[0],T[1],int(n*.24)); cara(B[1],B[2],T[1],T[1],int(n*.2)); cara(B[3],B[0],T[0],T[0],int(n*.2)); malla('TecP',v,F,paja_m(),p,None,False)
    for s in np.linspace(-1,1,7): cil('TecC',(s*cu*1.02,0,h+.06),.075,.62,mad_m('#5b4632'),p,rot=(R(90),0,0),nu=10,bev=.01)
    cil('TecV',(0,0,h+.10),.085,cu*2.3,paja_m(),p,rot=(0,R(90),0),nu=12)
def shoji(p,x,y,z,w,h,luz=0.,nx=3,nz=4,rz=0,mar='#4a3324'):
    q=vac('Sho',(x,y,z),p); q.rotation_euler[2]=R(rz); caja('ShP',(0,.0,h/2),(w,.012,h),papel_m(luz),q,0); L=Lote(); 
    for i in range(nx+1): L.caja((-w/2+w*i/nx,-.012,h/2),(.05 if i in(0,nx) else .022,.034,h))
    for i in range(nz+1): L.caja((0,-.012,h*i/nz),(w,.030,.05 if i in(0,nz) else .022))
    o=L.sale('ShM',mad_m(mar)); o.parent=q; return q
def minka(x,y,rz=0,w=4.4,d=3.2,h=1.75,sem=1,luz=.9,tejas_=False,corredor=True):
    """casa de campo: postes oscuros, cal, papel, techo de paja o de teja gris. El frente mira a -Y"""
    g=vac('Minka',(x,y,0)); g.rotation_euler[2]=R(rz); z0=.42; mo='#4a3426'
    for a in(-1,0,1):
        for b in(-1,1): caja('Bas',(a*w*.46,b*d*.44,.16),(.34,.34,.34),piedra_m(),g,.05)
    caja('MkP',(0,0,z0-.04),(w,d,.10),mad_m('#6b4a34'),g,.01); caja('MkC',(0,.05,z0+h/2),(w-.10,d-.16,h),cal_m(),g,.01)
    L=Lote()
    for a in np.linspace(-1,1,5): L.caja((a*(w/2-.05),-d/2+.09,z0+h/2),(.11,.11,h)); L.caja((a*(w/2-.05),d/2-.05,z0+h/2),(.11,.11,h))
    for z_ in(z0+.05,z0+h*.72,z0+h-.04): L.caja((0,-d/2+.10,z_),(w,.09,.10)); [L.caja((s*(w/2-.02),0,z_),(.09,d,.10)) for s in(-1,1)]
    L.sale('MkV',mad_m(mo),.008).parent=g; an=(w-.1)/4
    for i in range(4):
        if i==(sem%4): 
            K=Lote(); [K.caja((-w/2+.05+an*(i+.5)+u*an*.45,-d/2+.075,z0+h*.38),(an*.2,.03,h*.64)) for u in np.linspace(-.85,.85,5)]; K.sale('MkT',mad_m('#7a5a40'),.004).parent=g
        else: shoji(g,-w/2+.05+an*(i+.5),-d/2+.055,z0+.10,an-.12,h*.60,luz if (i+sem)%3 else luz*.3)
    if corredor: caja('MkE',(0,-d/2-.36,z0-.03),(w*.96,.74,.07),mad_m('#8a6446'),g,.01); [cil('MkS',(a*w*.42,-d/2-.62,.19),.05,.40,mad_m(mo),g) for a in(-1,0,1)]
    if tejas_:
        q=vac('TejG',(0,0,z0+h),g); W=w+1.1; D_=d+1.5; H=.95; an_=math.atan2(H,D_/2); LL=math.hypot(H,D_/2)
        for s in(0,1): e=vac('TjA',(0,0,H),q); e.rotation_euler=(0,0,R(180*s)); tejas('Tj',W,LL,teja_m(),e,(0,0,.02),(an_,0,0),.21,.27,sem+s); caja('TjB',(0,-D_/4,-H/2-.05),(W-.06,LL,.07),mad_m(mo),e,0,(an_,0,0))
        cil('TjC',(0,0,H+.10),.13,W+.1,teja_m(),q,rot=(0,R(90),0),nu=14); 
        for s in(-1,1): poly('TjT',[(-D_/2+.5,0),(D_/2-.5,0),(0,H-.12)],.06,cal_m(),q,(s*(w/2-.1),0,0),(0,0,R(90)),0); esfera('TjF',(s*(W/2+.02),0,H+.14),(.07,.20,.20),teja_m(),q,nu=14,nv=10)
    else: q=vac('PajG',(0,0,z0+h+.14),g); paja_techo(q,w+1.5,d+1.6,h*1.22,sem)
    return g
def muro_piedra(x0,y0,x1,y1,h=.9,sem=1,gr=.34):
    r=random.Random(sem); v=V((x1-x0,y1-y0,0)); L_=v.length; u=v.normalized(); L=[]; z=0
    while z<h:
        a=r.uniform(-.2,0); e=r.uniform(.22,.32)
        while a<L_: b=r.uniform(.28,.52); p=V((x0,y0,0))+u*(a+b/2); superel('MuP',(p.x+r.uniform(-.03,.03),p.y+r.uniform(-.03,.03),z+e/2),(b/2*1.04,gr/2,e/2*1.08),piedra_m(),None,3.4,(r.uniform(-.08,.08),r.uniform(-.08,.08),math.atan2(u.y,u.x)+r.uniform(-.05,.05)),14,10); a+=b
        z+=e*.94
def poste(x,y,h=5.4,rz=0,al=None):
    g=vac('Poste',(x,y,0)); g.rotation_euler[2]=R(rz); cil('PoM',(0,0,h/2),.10,h,mad_m('#5e5348'),g,r2=.075,nu=14); 
    for z in(h-.35,h-.85): caja('PoT',(0,0,z),(1.25,.08,.09),mad_m('#5e5348'),g,.01); [cil('PoA',(s,0,z+.10),.035,.12,mat('Aisl','#e9ece8',.2,coat=1),g,nu=10) for s in(-.52,-.2,.2,.52)]
    return [V((x,y,0))+Matrix.Rotation(R(rz),3,'Z')@V((s,0,h-.35+.16)) for s in(-.52,.52)]
def cables(A,B,c=.5):
    for a,b in zip(A,B): tubo('Cab_',[a.lerp(b,u)-V((0,0,c*4*u*(1-u))) for u in np.linspace(0,1,9)],.010,mat('CabN','#1d1f22',.6),nu=5)
def parada(x=2.75,y=1.2,rz=-90):
    """parada de bus de tabla: techo de teja, banca y un letrero redondo. Abre hacia -Y local"""
    g=vac('Parada',(x,y,0)); g.rotation_euler[2]=R(rz); m=mad_m('#7a5c42'); L=Lote()
    for a in(-1,1):
        for b in(-.55,.76): L.caja((a*1.69,b,1.38),(.11,.11,2.76))
    [L.caja((0,.80,.12+.225*i),(3.38,.035,.215)) for i in range(11)]; [L.caja((s*1.73,.10,.12+.225*i),(.035,1.2,.215)) for i in range(5) for s in(-1,1)]; L.caja((0,.28,.52),(3.1,.46,.06)); [L.caja((a,.28,.26),(.07,.40,.48)) for a in(-1.4,-.45,.45,1.4)]; L.caja((0,-.55,2.70),(3.4,.09,.12)); L.sale('PrM',m,.006).parent=g
    e=vac('PrT',(0,.82,2.86),g); tejas('PrJ',3.8,1.65,teja_m(),e,(0,0,.05),(R(9),0,0),.21,.27,4); caja('PrB',(0,-.80,-.09),(3.7,1.62,.05),m,e,0,(R(9),0,0)); return g
def letrero(x,y,rz=0):
    g=vac('LetB',(x,y,0)); g.rotation_euler[2]=R(rz); cil('LbP',(0,0,1.0),.035,2.0,mat('TuboB','#dfe3e2',.35,metal=.3),g,nu=14); cil('LbB',(0,0,.06),.22,.12,mat('BaseC','#8c8c86',.9),g); q=cil('LbC',(0,-.04,2.05),.27,.035,mat('LbR','#c8372d',.4,coat=.5),g,rot=(R(90),0,0),nu=36); cil('LbD',(0,-.062,2.05),.215,.012,mat('LbW','#f6f1e4',.5),g,rot=(R(90),0,0),nu=36)
    caja('LbF',(0,-.075,2.05),(.21,.012,.14),mat('LbR','#c8372d',.4,coat=.5),g,.02); [cil('LbU',(s*.06,-.078,1.975),.026,.012,mat('LbN','#222',.6),g,rot=(R(90),0,0),nu=16) for s in(-1,1)]; [caja('LbV',(s*.055,-.083,2.075),(.075,.006,.05),mat('LbW','#f6f1e4',.5),g,.006) for s in(-1,1)]; caja('LbH',(0,-.045,1.52),(.36,.02,.42),mat('LbW','#f6f1e4',.5),g,.01); [caja('LbL',(0,-.058,1.64-.055*i),(.28,.004,.014),mat('LbN','#222',.6),g,0) for i in range(6)]; return g
def buzon(x,y,rz=0):
    """buzón rojo antiguo, redondo"""
    g=vac('Buz',(x,y,0)); g.rotation_euler[2]=R(rz); m=pinta('BuzR','#c9382c',.4,.12,3,.15); loft('BzC',suaviza([(0,.25,.25,0),(.10,.25,.25,0),(.12,.21,.21,0),(1.0,.21,.21,0),(1.02,.26,.26,0),(1.08,.26,.26,0),(1.20,.17,.17,0),(1.27,.03,.03,0)],40),m,g,30); caja('BzB',(0,-.205,.84),(.20,.03,.035),mat('LbN','#222',.6),g,.006); caja('BzP',(0,-.208,.60),(.18,.012,.16),mat('LbW','#f6f1e4',.5),g,.01); return g
def jizo(x,y,rz=0,e=1.):
    g=vac('Jizo',(x,y,0)); g.rotation_euler[2]=R(rz); g.scale=(e,)*3; m=piedra_m(); caja('JzB',(0,0,.09),(.40,.34,.18),m,g,.03); loft('JzC',suaviza([(.18,.15,.13,0),(.35,.155,.135,0),(.52,.10,.09,0),(.55,.05,.05,0)],16),m,g,24); esfera('JzH',(0,0,.66),(.125,.12,.135),m,g); [tubo('JzO',[(s*.05-.025,-.117,.67),(s*.05,-.123,.662),(s*.05+.025,-.117,.67)],.005,mat('JzL','#3d3f3c',.9),g,nu=6) for s in(-1,1)]; loft('JzR',[(.36,.170,.155,-.01),(.50,.128,.118,-.005),(.54,.10,.09,0)],pinta('Babero','#d0342c',.9),g,26); return g
# ---------- calle completa
def fondo_m(noche=False,cedros=230,sem=3,arces=True,vacio=()):
    """lo que siempre está: cerros, cedros en la ladera, casas lejanas"""
    cerros_m(noche); r=random.Random(sem); malla('Suelo',[(-160,-30,-.02),(160,-30,-.02),(160,66,-.02),(-160,66,-.02)],[(0,1,2,3)],suelo_m())
    for i in range(cedros):
        y=r.uniform(20,62); x=r.choice((-1,1))*r.uniform(3.5+.16*y,14+y*.75); cedro(x,y,0,r.uniform(5.5,10.5),r.uniform(0,6))
    if arces: [arce(x,y,0,h,k,q) for x,y,h,k,q in((-7.2,13.5,4.6,0,0),(6.9,16.,5.2,1,1),(-4.7,21,4.6,2,2),(9.5,9.6,4.6,0,3),(-11,8.5,5.0,1,4),(4.6,25,4.4,0,5),(-3.1,10.2,3.7,0,2.2),(3.5,12.6,3.6,2,1.2),(-3.2,17.2,3.4,1,3.3),(8.6,5.2,4.4,2,.4),(-8.6,3.2,4.6,1,1.9))]
def calle_m_(mojado=0.,casas=True,pasto=True,noche=False,hojas=420,xs=1.45):
    malla('Calle',[(-xs,-14,-.035),(-xs+.16,-14,0),(xs-.16,-14,0),(xs,-14,-.035),(-xs,60,-.035),(-xs+.16,60,0),(xs-.16,60,0),(xs,60,-.035)],[(0,1,5,4),(1,2,6,5),(2,3,7,6)],calle_m(0,2*xs,mojado)); hojitas(hojas,(-3.4,3.4,-3,9))
    if pasto: pasto_m()
    if casas:
        minka(-5.0,6.6,62,sem=1); minka(5.9,8.6,-58,sem=2,tejas_=True); minka(-6.6,15.6,40,sem=3,tejas_=True); minka(7.8,17.4,-46,sem=5); minka(-5.6,23.0,24,sem=6); minka(4.2,26,-16,4.2,3.0,sem=7,tejas_=True)
        A=poste(-1.95,4.2,5.4,4); B=poste(-2.0,13.2,5.4,-3); C=poste(-2.1,24,5.4,0); cables(A,B); cables(B,C); cables([a+V((0,-13,.3)) for a in A],A)
# ---------- carretilla
from types import SimpleNamespace as NS
def carretilla(p=None,loc=(0,0,0)):
    """va hacia -Y: rueda adelante, mangos atrás"""
    g=vac('Carre',loc,p); me=pinta('CarV','#3f7a6a',.5,.2,4,.25); fi=mat('FieC','#5b6166',.45,metal=.8); ru=vac('CaR',(0,-.66,.20),g)
    toro('CaL',(0,0,0),.155,.045,mat('Hule','#22211f',.8,bump=.4,bumpe=60),ru,(0,R(90),0),nu=34,nv=12); cil('CaD',(0,0,0),.12,.035,fi,ru,rot=(0,R(90),0),nu=26); [caja('CaY',(0,.055*cs(a),.055*sn(a)),(.05,.03,.11),me,ru,.006,(a+R(90),0,0)) for a in(0,R(90),R(180),R(270))]
    # cajón abierto
    a=[(-.34,-.44,.30),(.34,-.44,.30),(.34,.36,.30),(-.34,.36,.30)]; b=[(-.42,-.60,.58),(.42,-.60,.58),(.42,.45,.58),(-.42,.45,.58)]; o=malla('CaC',a+b,[(0,1,2,3),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],me,g,None,False); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.022; s.offset=0
    for i in range(4): tubo('CaB',[b[i],b[(i+1)%4]],.017,me,g,nr=4,nu=8)
    for s in(-1,1): tubo('CaM',[(s*.05,-.66,.20),(s*.20,-.36,.22),(s*.27,.34,.255),(s*.28,.58,.42),(s*.27,.82,.555),(s*.27,1.02,.58)],.020,mad_m('#8a6446'),g,nr=24,nu=10); tubo('CaG',[(s*.27,.88,.565),(s*.27,1.04,.582)],.028,mat('Hule','#22211f',.8,bump=.4,bumpe=60),g,nr=4,nu=12); tubo('CaP',[(s*.26,.22,.25),(s*.27,.30,.02)],.018,fi,g,nr=4,nu=8)
    return NS(o=g,ru=ru)
# ---------- bus
def bus(x=0,y=8,rz=0,luces=True):
    """bus viejito de montaña, frente a -Y; puerta del lado +X"""
    g=vac('Bus',(x,y,0)); g.rotation_euler[2]=R(rz); W,H,L=2.05,2.45,5.6; cr=pinta('BusC','#f2e6c8',.35,.06,2,.05); ro=pinta('BusR','#c5402f',.35,.08,2,.05); vi=mat('BusV','#33474f',.08,coat=1); ne=mat('BusN','#20211f',.6); me=mat('BusM','#c9ced0',.25,metal=.9)
    caja('BuA',(0,L/2,.86),(W,L,.95),ro,g,.13); caja('BuB',(0,L/2+.02,1.86),(W-.02,L-.04,1.15),cr,g,.22); caja('BuF',(0,L/2,1.335),(W+.012,L+.012,.05),me,g,.012); caja('BuT',(0,L/2,2.46),(W-.45,L-.8,.09),cr,g,.04)
    caja('BuP',(0,-.005,1.80),(W-.34,.05,.72),vi,g,.10); caja('BuM',(0,-.03,1.80),(.045,.03,.74),cr,g,.01); caja('BuL',(0,-.012,2.30),(1.0,.05,.20),ne,g,.03); [texto('BuX',t,(x_,-.043,2.30),.15,mat('BuTx','#ffd27a',.5,em=2.),g,.002,font='Poppins-ExtraBold.ttf') for t,x_ in(('6',-.02),)]
    for i in range(5): [caja('BuW',(s*(W/2-.005),.75+.98*i,1.82),(.04,.82,.60),vi,g,.07) for s in(-1,1) if not(s>0 and i==0)]
    pu=vac('BuPu',(W/2,.30,.42),g); caja('BuD',(.012,.36,.88),(.045,.72,1.74),cr,pu,.05); [caja('BuE',(.030,.36,z),(.025,.52,h),vi,pu,.05) for z,h in((1.25,.72),(.46,.50))]; caja('BuH',(W/2-.03,.66,1.30),(.05,.80,1.80),mat('BusO','#0d0f10',.9),g,.02); caja('BuS',(W/2+.02,.66,.36),(.20,.74,.05),me,g,.01)
    for s in(-1,1):
        cil('BuO',(s*.74,-.02,.92),.155,.05,me,g,rot=(R(90),0,0),nu=30); cil('BuQ',(s*.74,-.045,.92),.125,.03,mat('FaroB%d'%luces,'#fff1cf',.2,em=5 if luces else 0,coat=1),g,rot=(R(90),0,0),nu=30); cil('BuI',(s*.74,-.02,.62),.06,.04,mat('Direc','#f0a02c',.3,coat=1),g,rot=(R(90),0,0),nu=20); tubo('BuR',[(s*(W/2-.05),.05,1.70),(s*(W/2+.17),-.12,1.78),(s*(W/2+.17),-.12,1.62)],.013,ne,g,nu=6); caja('BuK',(s*(W/2+.17),-.12,1.55),(.12,.03,.26),ne,g,.02)
        for q in(1.15,4.45): cil('BuU',(s*(W/2-.13),q,.37),.37,.25,mat('Hule','#22211f',.8,bump=.4,bumpe=60),g,rot=(0,R(90),0),nu=34,bev=.05); cil('BuZ',(s*(W/2+.0),q,.37),.19,.03,me,g,rot=(0,R(90),0),nu=26)
    caja('BuG',(0,-.03,.46),(W+.04,.13,.16),me,g,.05); [caja('BuJ',(0,-.012,.80+.06*i),(.70,.03,.022),me,g,.006) for i in range(4)]; caja('BuY',(0,-.098,.47),(.36,.012,.13),mat('LbW','#f6f1e4',.5),g,.01)
    if luces: [spot((x+s*.74*cs(R(rz))+.2*sn(R(rz)),y-.25,.92),(x+s*.9,y-7,.1),160,'#ffe2ae',46,.08) for s in(-1,1)]
    return NS(o=g,puerta=pu)
# ---------- cosas
def sobre(p,loc,rot=(0,0,0),e=1.,nom=True,sem=0):
    """una carta: sobre crema con estampilla y 'Para Haru'"""
    g=vac('Carta',loc,p); g.rotation_euler=rot; g.scale=(e,)*3; m=pinta('SobM%d'%(sem%3),('#f4ead2','#fbf3e0','#ead9b8')[sem%3],.9,.05,6,.15); caja('SoB',(0,0,0),(.24,.155,.008),m,g,.003); L=mat('SoL','#cbb58c',.9); tubo('SoV',[(-.118,.075,.0045),(0,-.012,.0055),(.118,.075,.0045)],.0018,L,g,nr=12,nu=5); return g
def sobre_f(p,loc,rot=(0,0,0),e=1.,sem=0):
    """la carta por el lado del nombre"""
    g=vac('Carta',loc,p); g.rotation_euler=rot; g.scale=(e,)*3; m=pinta('SobM%d'%(sem%3),('#f4ead2','#fbf3e0','#ead9b8')[sem%3],.9,.05,6,.15); caja('SoB',(0,0,0),(.24,.155,.008),m,g,.003); texto('SoN','Para Haru',(-.012,-.008,.0045),.040,mat('Tinta','#23324f',.7),g,.0004,(0,0,0),font='PatrickHand-Regular.ttf'); caja('SoE',(.092,.050,.0048),(.036,.042,.002),mat('Estam%d'%(sem%3),('#c8443a','#3f7a9a','#d99a2f')[sem%3],.7),g,0); return g
def caqui(p,loc,e=1.): 
    q=vac('Caq',loc,p); q.scale=(e,)*3; superel('CaF',(0,0,0),(.062,.062,.050),pinta('CaqN','#ee7a26',.35,.12,6,.1),q,2.5,nu=22,nv=14); [esfera('CaH',(.026*cs(a),.026*sn(a),.049),(.024,.014,.005),pinta('CaqV','#6d7a3a',.8),q,(0,0,a),nu=8,nv=5) for a in(0,1.57,3.14,4.71)]; return q
def caquis_colgados(p,x,y,z,n=6,sem=1):
    r=random.Random(sem); L=.17*n+.1; tubo('Pit',[(x,y,z),(x,y,z-L)],.006,mat('Hilo','#c9a46a',.8),p,nu=5); [caqui(p,(x+r.uniform(-.01,.01),y,z-.16-.165*i),.95) for i in range(n)]
def canasta(p,loc,n=6,sem=2,lado=0):
    g=vac('Canas',loc,p); m=pinta('Mimb','#b98a4c',.85,.25,14,.8); o=loft('CnC',[(0,.15,.15,0),(.03,.17,.17,0),(.12,.20,.20,0),(.19,.215,.215,0),(.21,.205,.205,0),(.12,.185,.185,0),(.03,.155,.155,0)],m,g,30,tapa=False); cil('CnF',(0,0,.02),.15,.02,m,g); [toro('CnA',(0,0,z),r_,.010,m,g,nu=30,nv=6) for z,r_ in((.05,.18),(.10,.198),(.15,.21),(.20,.214))]; tubo('CnG',[(-.21,0,.19),(-.15,0,.37),(0,0,.44),(.15,0,.37),(.21,0,.19)],.012,m,g,nu=8); r=random.Random(sem); C=[caqui(g,(.085*cs(tau*i/n)*(i<n-1),.085*sn(tau*i/n)*(i<n-1),.13+.06*(i==n-1)),.95) for i in range(n)]; return NS(o=g,c=C)
# ---------- escuela
def aula(tarde=False):
    ma='#8a6446'; L=Lote(); r=random.Random(3)
    for i in range(26):
        x=-3.3+.26*i; y=-6.
        while y<4.2: l=r.uniform(1.2,2.2); L.caja((x,y+l/2,-.02),(.252,l-.008,.04)); y+=l
    L.sale('AuP',mad_m('#a9794e',k=.5),.004); W=3.25; caja('AuF',(0,4.05,1.6),(6.6,.1,3.3),cal_m(),None,0); caja('AuZ',(0,3.98,.42),(6.6,.05,.84),mad_m('#7a5338'),None,.01); caja('AuD',(W+.05,-1,1.6),(.1,10.4,3.3),cal_m(),None,0)
    caja('AuT',(0,-1,3.3),(6.7,10.4,.08),mad_m('#6b4a34'),None,0); [caja('AuV',(0,y,3.16),(6.6,.16,.2),mad_m('#54392a'),None,.01) for y in(-3,-1,1,3)]
    # pizarra
    caja('PzM',(0,3.96,1.78),(3.5,.06,1.42),mad_m('#6b4a34'),None,.015); caja('Pz',(0,3.922,1.78),(3.3,.03,1.24),mat('PizV','#3f6f5c',.85,bump=.2,bumpe=6,ruido=.25),None,.004); caja('PzR',(0,3.86,1.06),(3.3,.12,.035),mad_m('#6b4a34'),None,.006)
    ti=mat('Tiza','#f3efe2',.95,em=.12); f=lambda P,r_=.012: tubo('Ti',[(x,3.902,z) for x,z in P],r_,ti,nu=5,nr=max(8,len(P)*6)); C=lambda x,z,q,a0=0,a1=tau: f([(x+q*cs(a),z+q*sn(a)) for a in np.linspace(a0,a1,14)])
    texto('TiT','2 + 2 =',(-.95,3.902,2.03),.30,ti,None,.002,font='PatrickHand-Regular.ttf'); C(1.0,2.02,.17); f([(.94,2.05),(.945,2.055)],.02); f([(1.06,2.05),(1.065,2.055)],.02); C(1.0,2.02,.09,R(200),R(340)); f([(1.,1.85),(1.,1.52)]); f([(.84,1.72),(1.,1.77),(1.16,1.72)]); f([(.87,1.34),(1.,1.52),(1.13,1.34)]); f([(1.38,1.36),(1.38,1.72),(1.60,1.92),(1.82,1.72),(1.82,1.36),(1.38,1.36)] if False else [(-1.4,1.42),(-1.1,1.56),(-.8,1.42),(-.5,1.56),(-.2,1.42)])
    # ventanas a la izquierda
    X=-3.3; caja('AuI',(X,-1,.42),(.1,10.4,.86),mad_m('#7a5338'),None,.01); caja('AuJ',(X,-1,2.98),(.1,10.4,.62),cal_m(),None,0)
    for y in np.arange(-5.6,4.4,1.25): caja('AuK',(X,y,1.75),(.12,.12,1.9),mad_m('#54392a'),None,.01)
    K=Lote(); [K.caja((X,y+.62,1.75),(.035,.03,1.8)) for y in np.arange(-5.6,3,1.25)]; [K.caja((X,-1,z),(.035,10,.03)) for z in(1.35,1.75,2.2)]; K.sale('AuR',mad_m('#54392a'))
    cielo_m(1. if tarde else 0.); [arce(-6.2-r.uniform(0,2),y,-1.2,r.uniform(4.,5.),k%3,k) for k,y in enumerate((-4,-1,1.6,3.8))]; malla('Afu',[(-40,-30,-1.4),(-3.6,-30,-1.4),(-3.6,40,-1.4),(-40,40,-1.4)],[(0,1,2,3)],suelo_m()); a=area((-3.15,-.6,1.8),(0,-.6,.8),420,1.7,'#ffdfae',7.5); a.data.spread=R(150); area((0,-4.8,2.9),(0,1,.8),190,2.6,'#ffeacb')
def pupitre(x,y,rz=0,silla_=True):
    g=vac('Pupi',(x,y,0)); g.rotation_euler[2]=R(rz); m=mad_m('#b98a58',k=.5); fi=mat('FieV','#4d6a5c',.5,metal=.5); caja('PuT',(0,0,.62),(.86,.50,.035),m,g,.012); caja('PuC',(0,-.08,.555),(.74,.26,.08),m,g,.01); [tubo('PuP',[(a*.38,b*.19,.60),(a*.38,b*.19,.01)],.016,fi,g,nr=4,nu=8) for a in(-1,1) for b in(-1,1)]
    if silla_: caja('PuA',(0,.66,.36),(.44,.50,.03),m,g,.01); caja('PuR',(0,.94,.72),(.44,.03,.22),m,g,.012); [tubo('PuQ',[(a*.19,.46,.35),(a*.19,.46,.01)],.014,fi,g,nr=4,nu=8) for a in(-1,1)]; [tubo('PuQ',[(a*.20,.93,.80),(a*.20,.91,.35),(a*.20,.90,.01)],.014,fi,g,nr=8,nu=8) for a in(-1,1)]
    return g
# ---------- corredor de la casa de la abuela
def corredor(noche=False,luz=1.2,lluvia=False,caquis=True,patio=True):
    """tablas a z=.45, papel atrás (y=1.35), postes al frente (y=-.55); el patio queda hacia -Y"""
    L=Lote(); r=random.Random(5)
    for j in range(9):
        y=-.50+.215*j; x=-4.
        while x<4: l=r.uniform(1.4,2.6); L.caja((x+l/2,y,.42),(l-.006,.208,.055)); x+=l
    L.sale('CoP',mad_m('#9a6f48',k=.5),.005); caja('CoB',(0,-.54,.34),(8,.06,.14),mad_m('#54392a'),None,.01); [caja('CoQ',(x,-.62,.13),(.16,.16,.30),piedra_m(),None,.03) for x in(-2.9,-1,1,2.9)]
    for i,x in enumerate((-2.55,-.85,.85,2.55)): shoji(None,x,1.32,.46,1.62,1.86,luz*(1. if i in(1,2) else .6),4,5)
    caja('CoD',(0,1.36,2.42),(8,.12,.16),mad_m('#54392a'),None,.01); caja('CoE',(0,1.38,2.85),(8,.08,.8),cal_m(),None,0); [caja('CoV',(x,1.36,1.5),(.13,.13,2.1),mad_m('#54392a'),None,.01) for x in(-3.4,-1.7,0,1.7,3.4)]
    [caja('CoK',(x,-.52,1.5),(.14,.14,2.15),mad_m('#6b4a34'),None,.012) for x in(-2.35,2.35)]; caja('CoL',(0,-.52,2.60),(8,.14,.18),mad_m('#54392a'),None,.01); [caja('CoR',(x,.2,2.74),(.09,2.6,.11),mad_m('#6b4a34'),None,.008) for x in np.arange(-3.6,3.7,.6)]; caja('CoS',(0,.1,2.84),(8,2.9,.05),mad_m('#7a5c42'),None,0)
    if caquis: [caquis_colgados(None,x,-.40,2.52,n,i) for i,(x,n) in enumerate(((-1.95,6),(-1.62,5),(-1.30,6),(1.45,5),(1.78,6),(2.10,5)))]
    cielo_m(0,noche,lluvia); malla('Suelo',[(-60,-40,-.02),(60,-40,-.02),(60,3,-.02),(-60,3,-.02)],[(0,1,2,3)],suelo_m())
    if patio: pasto_m(9000,lambda x,y:True,(-5,5,-6,-.9),4); hojitas(160,(-4,4,-5,-.8),.0,7)
