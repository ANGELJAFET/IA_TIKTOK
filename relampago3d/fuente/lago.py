"""El pueblo de Luz: casas de tabla sobre el agua, lanchas, tormenta y relámpago. Agua en z=0. La cámara mira hacia +Y."""
from elenco_f import *
import real as RL, lib, calle as K
from antigua import wm
Gm=RL.G; Lote=RL.Lote
# ---------- cielo de tormenta y relámpago
def tormenta(az=8,el=16,k=1.,base=.55,claro=0.,tono='#b8a4ff',sem=0.):
    """nubes moradas que se encienden alrededor del relámpago (az: rumbo desde +Y; k: fuerza)"""
    w=D.worlds.new('Tor'); lib.S.world=w; w.use_nodes=True; g=Gm.__new__(Gm); g.t=w.node_tree; bg=next(x for x in g.t.nodes if x.type=='BACKGROUND'); d=g.nd('ShaderNodeTexCoord').outputs['Generated']; z=g.eje(d,2)
    p=g.nd('ShaderNodeVectorMath',{0:d,3:g.ma('DIVIDE',1.,g.ma('ADD',g.ma('MAXIMUM',z,0.),.22))},operation='SCALE').outputs[0]; p=g.nd('ShaderNodeVectorMath',{0:p,1:(sem,3.1,sem)},operation='ADD').outputs[0]
    n=g.ru(p,.95,9,.60,.7); n2=g.ru(g.nd('ShaderNodeVectorMath',{0:p,1:(sn(R(az))*.12,cs(R(az))*.12,0)},operation='ADD').outputs[0],.95,9,.60,.7); den=g.rg(n,.36,.66); rel=g.rg(g.ma('SUBTRACT',n,n2),-.09,.09)
    co=g.mz(g.rg(z,.0,.55),'#2c2a5e','#0b0f2a'); co=g.mz(den,co,g.mz(rel,'#0c0f26','#39366f'))
    s=V((sn(R(az))*cs(R(el)),cs(R(az))*cs(R(el)),sn(R(el)))); dt=g.ma('MAXIMUM',g.nd('ShaderNodeVectorMath',{0:d,1:tuple(s)},operation='DOT_PRODUCT').outputs['Value'],0.)
    q=g.ma('ADD',g.ma('MULTIPLY',g.ma('POWER',dt,60.),2.2),g.ma('ADD',g.ma('MULTIPLY',g.ma('POWER',dt,12.),.75),claro)); q=g.ma('MULTIPLY',q,g.ma('ADD',.25,g.ma('MULTIPLY',rel,g.ma('ADD',.55,g.ma('MULTIPLY',den,.75)))))
    lu=g.nd('ShaderNodeVectorMath',{0:lin(tono)[:3],3:g.ma('MULTIPLY',q,k)},operation='SCALE').outputs[0]; f=g.nd('ShaderNodeVectorMath',{0:co,1:lu},operation='ADD').outputs[0]
    g.t.links.new(f,bg.inputs[0]); bg.inputs[1].default_value=base; return s
def relampago(x,y,h=95,e=30,sem=1,r=.55,ram=9,pie=0.,abre=1.):
    """rayo quebrado con ramas, de la nube al agua"""
    q=random.Random(sem); m=mat('Rayo%g'%e,'#d9ccff',.5,em=e)
    def quiebra(a,b,am,n):
        P=[V(a),V(b)]
        for _ in range(n):
            N=[P[0]]
            for u,v in zip(P,P[1:]): l=(v-u).length; N+=[(u+v)/2+V((q.gauss(0,1),q.gauss(0,.4),q.gauss(0,.35)))*l*am,v]
            P=N
        return P
    L=Lote()
    def saca(P,r0,r1): 
        for i,(u,v) in enumerate(zip(P,P[1:])): k=i/(len(P)-1); k2=(i+1)/(len(P)-1); L.barra(u,v,r0+(r1-r0)*k,6,r0+(r1-r0)*k2)
    T=quiebra((x+q.uniform(-10,10)*abre,y,h),(x,y,pie),.15,6); saca(T,r*1.15,r*.75)
    for i in range(ram):
        a=T[q.randrange(6,int(len(T)*.80))]; s=1 if q.random()<.5 else -1; l=q.uniform(.16,.42)*h*abre; b=a+V((s*l*q.uniform(.5,.95),0,-l*q.uniform(.45,.9))); P=quiebra(a,b,.17,4); saca(P,r*.42,r*.10)
        for j in range(2): c=P[q.randrange(4,len(P)-3)]; e2=l*.35; saca(quiebra(c,c+V((s*e2*q.uniform(.2,1),0,-e2*q.uniform(.3,1))),.17,3),r*.20,r*.05)
    o=L.sale('Rayo',m); o.visible_shadow=False; o.visible_diffuse=False; return o
def luz_rayo(az=8,el=24,e=3.,c='#c3b2ff',ang=1.2): return sol((-sn(R(az))*cs(R(el)),-cs(R(az))*cs(R(el)),-sn(R(el))),e,c,ang)
# ---------- agua
def lago_z(x,y,t=0,cal=1.):
    z=0
    for L,A,az,k in((19,.055,15,1.),(9.5,.040,-28,1.7),(5.2,.026,48,2.1),(2.9,.015,-60,2.6),(1.7,.008,10,3.1)): q=tau/L; f=q*(x*cs(R(az+90))+y*sn(R(az+90)))-math.sqrt(9.8*q)*t*.5+k*5; z=z+A*cal*(np.sin(f)+.22*np.sin(2*f+.6))
    return z
FLOTA=[]
def lago(t=0,cal=1.,cx=0,cy=2,n=640,col=('#0a1636','#1d3d6a'),bru='#2a2858',Lb=900,lejos=1400,estelas=(),hueco=None):
    """estelas: (x,y,rumbo,largo) espuma detrás de cada lancha"""
    u=np.linspace(-1,1,n); gg=np.sinh(u*6.6); gg=gg/gg.max()*lejos; X,Y=np.meshgrid(cx+gg,cy+gg); DD=np.hypot(X-cx,Y-cy); Q=lago_z(X,Y,t,cal)*np.clip(1.2-DD/260,.15,1); E=np.zeros_like(X)
    for x,y,rz,l in estelas:
        d=V((cs(R(rz)),sn(R(rz)))); a=-((X-x)*d.x+(Y-y)*d.y); b=-(X-x)*d.y+(Y-y)*d.x; w=.30+.17*np.maximum(a,0); m=(a>-.4)&(a<l); fu=np.clip(1-a/l,0,1)**.8; E=np.maximum(E,np.where(m,fu*(np.exp(-((np.abs(b)-w)/(.16+.05*np.maximum(a,0)))**2)+.8*np.exp(-(b/(.22+.05*np.maximum(a,0)))**2)),0)); Q=Q+np.where(m,.10*fu*np.exp(-((np.abs(b)-w)/(.25+.06*np.maximum(a,0)))**2),0)
    for x,y,rz,L,W in FLOTA:   # el agua no entra a las lanchas
        a=(X-x)*cs(R(rz))+(Y-y)*sn(R(rz)); b=-(X-x)*sn(R(rz))+(Y-y)*cs(R(rz)); Q=np.where((np.abs(b)<W*(1-np.clip(a/L,0,1)**2.4)*np.where(a<-L*.4,.99,.84))&(a>-L*1.01)&(a<L*.35),np.minimum(Q,-.42),Q); E=np.where((np.abs(b)<W*.9)&(np.abs(a)<L*.95),0,E)
    g=Gm('Lago').mueve(); P=g.P; at=g.nd('ShaderNodeUVMap').outputs[0]; e=g.eje(at,0); cr=g.eje(at,1); es=g.ma('MULTIPLY',g.rg(e,.12,.85),g.rg(g.ru(P,3.2,9,.72),.40,.56)); co=g.mz(g.rg(cr,.35,1.),*col)
    h=g.ma('ADD',g.ru(g.esc(P,(1.,1.5,1)),1.15,8,.58,.6),g.ma('MULTIPLY',g.ru(P,.42,4),1.1)); g.fin(g.mz(es,co,'#d5dcf2'),g.rg(es,0,1,.06,.75),g.bu(h,.42,.11),Specular_IOR_Level=.62); g.bruma(Lb,bru,.55); C=np.clip(.5+3.2*Q,0,1.2)
    F=rejilla(n,n,False); o=malla('Lago',np.stack([X,Y,Q],2).reshape(-1,3),F,g.m,None,np.stack([E.ravel(),C.ravel()],1)); return o
# ---------- tablas, zinc y postes
def tablas_m(c,gas=.55):
    """tabla pintada y gastada por el agua; cada tabla con su tono"""
    def f():
        g=Gm('Tb'+c); P=g.P; r=g.nd('ShaderNodeNewGeometry').outputs['Random Per Island']; o=g.nd('ShaderNodeVectorMath',{0:P,1:g.nd('ShaderNodeCombineXYZ',{0:g.ma('MULTIPLY',r,37.),1:0.,2:g.ma('MULTIPLY',r,11.)}).outputs[0]},operation='ADD').outputs[0]
        a=g.ru(g.esc(o,(7,7,.7)),1.6,8,.68); vie=g.mz(g.rg(a,.3,.7),'#574539','#94806a'); h,l,s=__import__('colorsys').rgb_to_hls(*lin(c)[:3]); cl=lambda k:'#%02x%02x%02x'%tuple(int(255*min(1,max(0,(1.055*x**(1/2.4)-.055 if x>.0031 else 12.9*x)))) for x in __import__('colorsys').hls_to_rgb(h,min(.95,l*k),s))
        pi=g.mz(r,cl(.68),cl(1.25)); q=g.ma('ADD',g.ma('MULTIPLY',a,.8),g.ma('MULTIPLY',g.ru(P,2.2,6,.7),.6)); col=g.mz(g.rg(q,.80-.24*gas,.90-.24*gas),pi,vie); return g.fin(col,.82,g.bu(a,.55,.012)).bruma(700,'#2a2858',.55).m
    return wm('Tb'+c,f)
def palo_m(): 
    def f(): g=Gm('Palo'); P=g.P; a=g.ru(g.esc(P,(8,8,.8)),1.4,8,.66); z=g.eje(P,2); c=g.mz(g.rg(a,.3,.7),'#3e3128','#7d6853'); c=g.mz(g.rg(z,.55,.10,0,.85),c,'#23301f'); return g.fin(c,g.rg(z,.0,.5,.25,.9),g.bu(a,.7,.014)).bruma(700,'#2a2858',.55).m
    return wm('Palo',f)
def zinc(k=0): return K.lamina('ZincP%d'%k,*(('#a3a8ac','#7d8288','#8a4a2a',.75),('#9c6a4c','#76503c','#5a2c18',1.),('#8b9aa3','#5f7480','#7a4a2a',.45))[k%3])
def lamina_(p,w,l,m,loc,rot,paso=.17):
    n=int(w/paso)*8; v=[(-w/2+w*i/n,y,.028*sn(tau*(w*i/n)/paso)) for y in np.linspace(-l/2,l/2,4) for i in range(n+1)]; o=malla('Zinc',v,rejilla(n+1,4,False),m,p,None,True,loc,rot); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.012; return o
def pega(o,p): o.parent=p; return o
PISO=1.35
def palafito(x,y,rz=0,w=3.9,d=3.2,col='#2f9a96',mar='#f0e2c0',sem=1,luz=True,h=2.15,fr=1.35,abierta=False,cosas=True,baranda=True,z=PISO):
    """casa de tabla sobre postes; el frente (corredor) mira a -Y local"""
    r=random.Random(sem); g=vac('Pala',(x,y,0)); g.rotation_euler[2]=R(rz); pm,tm=palo_m(),tablas_m(col); L=Lote()
    for i in range(4):
        for yy in(-fr+.12-d/2,-d/2+.1,0,d/2-.1): a=-w/2+.12+(w-.24)*i/3; L.barra((a+r.uniform(-.05,.05),yy+r.uniform(-.05,.05),-1.3),(a,yy,z-.10),.075+r.uniform(-.01,.015),9)
    for yy in(-fr+.12-d/2,-d/2+.1,0,d/2-.1): L.barra((-w/2-.12,yy,z-.13),(w/2+.12,yy,z-.13),.06,8)
    L.barra((-w/2+.1,-d/2-fr+.12,.25),(-w/2+.1+(w-.2)/3,-d/2-fr+.12,z-.2),.035,6); L.barra((w/2-.1,-d/2-fr+.12,.25),(w/2-.1-(w-.2)/3,-d/2-fr+.12,z-.2),.035,6); pega(L.sale('PaP',pm,0,True),g)
    L=Lote(); n=int((d+fr)/.17)
    for i in range(n): L.caja((r.uniform(-.05,.05),-d/2-fr+.085+i*.17,z-.03),(w+.25+r.uniform(-.08,.08),.155,.05),Matrix.Rotation(R(r.uniform(-.4,.4)),3,'Z'))
    pega(L.sale('PaD',tablas_m('#8d7a66',1.),.006),g)
    # paredes de tabla
    pu=(-w*.20,.86,1.80); ve=(w*.24,.92,.86,.82)   # puerta (centro, ancho, alto) y ventana (centro, ancho, alto, desde)
    L=Lote(); al=1.05
    def tab(x0,z0,z1,lado):
        if z1-z0<.05: return
        t=.135; c=r.uniform(-.006,.006)
        if lado=='f': L.caja((x0,-d/2+c,z+(z0+z1)/2),(t-.008,.035,z1-z0))
        elif lado=='t': L.caja((x0,d/2+c,z+(z0+z1)/2),(t-.008,.035,z1-z0))
        else: L.caja((lado*w/2+c,x0,z+(z0+z1)/2),(.035,t-.008,z1-z0))
    for i in range(int(w/.135)):
        a=-w/2+.0675+i*.135
        if abs(a-pu[0])<pu[1]/2: tab(a,pu[2],h,'f')
        elif abs(a-ve[0])<ve[1]/2: tab(a,0,ve[3],'f'); tab(a,ve[3]+ve[2],h,'f')
        else: tab(a,0,h,'f')
        tab(a,0,h,'t')
    for i in range(int(d/.135)): a=-d/2+.0675+i*.135; hh=h+al*(1-abs(a)/(d/2)); [tab(a,0,hh-.03,s) for s in(-1,1)]
    pega(L.sale('PaT',tm,.004),g); ma=tablas_m(mar,.35); L=Lote()
    for s in(-1,1): L.caja((pu[0]+s*(pu[1]/2+.03),-d/2-.03,z+pu[2]/2),(.09,.07,pu[2]+.06)); L.caja((ve[0]+s*(ve[1]/2+.03),-d/2-.03,z+ve[3]+ve[2]/2),(.08,.07,ve[2]+.12)); L.caja((s*(w/2),-d/2-.012,z+h/2),(.11,.08,h))
    L.caja((pu[0],-d/2-.03,z+pu[2]+.05),(pu[1]+.20,.07,.10)); [L.caja((ve[0],-d/2-.03,z+q),(ve[1]+.16,.08,.08)) for q in(ve[3]-.02,ve[3]+ve[2]+.02)]; L.caja((ve[0],-d/2,z+ve[3]+ve[2]/2),(.045,.04,ve[2])); L.caja((ve[0],-d/2,z+ve[3]+ve[2]/2),(ve[1],.04,.045)); L.caja((0,-d/2-.01,z+h),(w+.1,.09,.10)); pega(L.sale('PaM',ma,.006),g)
    lz=mat('LuzP','#ffb457',.5,em=5.5) if luz else mat('OscP','#07080f',.6); bl('Den',(0,.10,z+h/2),(w-.12,d-.32,h-.06),mat('DentP','#3a2a20',.9) if not luz else mat('DentL','#c98a4e',.9),g,0); bl('LzV',(ve[0],-d/2+.05,z+ve[3]+ve[2]/2),(ve[1],.02,ve[2]),lz,g,0)
    if abierta or not luz: bl('LzP',(pu[0],-d/2+.05,z+pu[2]/2),(pu[1],.02,pu[2]),lz,g,0); q=vac('Hoja',(pu[0]-pu[1]/2,-d/2-.05,z),g); q.rotation_euler[2]=R(-112); bl('PuH',(pu[1]/2,0,pu[2]/2),(pu[1]-.03,.04,pu[2]-.03),ma,q,.01)
    else: bl('PuH',(pu[0],-d/2+.0,z+pu[2]/2),(pu[1]-.02,.04,pu[2]-.02),ma,g,.01); esfera('Per',(pu[0]+.32,-d/2-.05,z+.9),.03,mat('Laton','#d9a441',.3,metal=.9),g,nu=10,nv=7)
    # techo de zinc a dos aguas, más el alero del corredor
    an=math.atan2(al,d/2); l=math.hypot(al,d/2)+.38; zk=zinc(sem)
    for s in(-1,1): lamina_(g,w+.7,l,zk,(0,s*(d/4+.12),z+h+al/2-.05),(-s*an,0,0))
    tubo('Cum',[(-w/2-.36,0,z+h+al+.06),(0,0,z+h+al+.05),(w/2+.36,0,z+h+al+.06)],.055,zk,g,nu=8); lamina_(g,w+.55,fr+.35,zinc(sem+1),(0,-d/2-fr/2-.10,z+h-.20),(R(11),0,0)); L=Lote()
    for a in(-w/2+.12,w*.04,w/2-.12): L.barra((a,-d/2-fr+.12,z),(a,-d/2-fr+.12,z+h-.42),.05,8)
    if baranda:
        for a0,a1 in((-w/2+.12,w*.04-.95+.0),(w*.04,w/2-.12)): 
            if a1-a0>.3: [L.barra((a0,-d/2-fr+.12,z+q),(a1,-d/2-fr+.12,z+q),.028,6) for q in(.42,.74)]
    pega(L.sale('PaB',pm,0,True),g)
    if luz: q=esfera('Foco',(w*.04,-d/2-fr*.5,z+h-.62),.055,mat('Foco','#ffd08a',.5,em=30),g,nu=14,nv=10); tubo('FoC',[(w*.04,-d/2-fr*.5,z+h-.25),(w*.04,-d/2-fr*.5,z+h-.57)],.008,mat('NegC','#15151a',.6),g,nu=5); punto((w*.04,-d/2-fr*.5,z+h-.80),46,'#ffae5a',.09,g)
    if cosas:
        T=r.sample(range(5),3)
        if 0 in T: tamb(g,(w/2-.42,-d/2-.42,z),r.choice(('#2c62a8','#2f7f5a','#b3472f')))
        if 1 in T: matas(g,(-w*.02,-d/2-.56,z),sem); matas(g,(w*.075,-d/2-.50,z),sem+3,.8)
        if 2 in T: red(g,(w/2+.05,-.1,z+1.5),d*.7,1.25,sem)
        if 3 in T: ropa_(g,(-w/2+.15,-d/2-fr+.12,z+h-.62),(w*.04,-d/2-fr+.12,z+h-.62),sem)
    escalera((pu[0]-.0,-d/2-fr-.22,-.6),(pu[0]-.0,-d/2-fr+.02,z-.02),.55,madera('MadEs','#7d6348'),g,8); return g
def tamb(p,loc,c): q=vac('Tamb',loc,p); m=pinta('Tam'+c,c,.45,.2,3,.2); loft('Tb',[(0,.23,.23,0),(.02,.25,.25,0),(.27,.25,.25,0),(.29,.262,.262,0),(.31,.25,.25,0),(.56,.25,.25,0),(.58,.262,.262,0),(.60,.25,.25,0),(.84,.25,.25,0),(.86,.23,.23,0)],m,q,30); return q
def matas(p,loc,sem=1,e=1.):
    r=random.Random(sem); q=vac('Mata',loc,p); cil('Lat',(0,0,.13),.13,.26,pinta('LatR%d'%(sem%3),['#c8553f','#d8b13c','#4d7fa8'][sem%3],.5),q); m=pinta('HojP','#3f7a3a',.6,.2,6); q.scale=(e,)*3
    for i in range(13): a=i*2.4; l=r.uniform(.25,.46); b=V((cs(a),sn(a),0)); tubo('Ho',[(0,0,.24),b*l*.35+V((0,0,.30+l*.7)),b*l*.95+V((0,0,.28+l*.55))],[.012,.040,.004],m,q,nr=8,nu=6)
def red(p,loc,w,h,sem):
    r=random.Random(sem); L=Lote(); n,m=int(w/.16),int(h/.16); f=lambda i,j:V((.03+.05*sn(i*.7+sem)*(j/m),-w/2+w*i/n,-h*j/m-.16*(1-(2*i/n-1)**2)*(1-j/m*.3)))
    for i in range(n+1):
        for j in range(m+1):
            if i<n: L.barra(f(i,j),f(i+1,j),.006,3)
            if j<m: L.barra(f(i,j),f(i,j+1),.006,3)
    o=L.sale('Red',mat('RedM','#b9c7b4',.9)); o.parent=p; o.location=loc; [esfera('Boya',V(loc)+f(i,0)+V((.03,0,0)),(.045,.06,.045),pinta('BoyR','#e2603f',.5),p,nu=12,nv=8) for i in range(0,n+1,3)]
def ropa_(p,a,b,sem):
    r=random.Random(sem); a,b=V(a),V(b); f=lambda u:a.lerp(b,u)-V((0,0,.10*4*u*(1-u))); tubo('Sog',[f(q/8) for q in range(9)],.008,mat('SogM','#d9c9a4',.9),p,nr=20,nu=5); L=(b-a).length; n=int(L/.42)
    for i in range(n): u=(i+.5)/n; c=f(u); m=pinta('Rop%d'%((i+sem)%5),['#e8dcc0','#d9654f','#5a8fb5','#e2b04a','#7fae8c'][(i+sem)%5],.95); hh=r.uniform(.36,.6); ww=r.uniform(.24,.33); o=malla('Rop',[(c.x+ww*(q/6-.5),c.y+.018*sn(q*1.6+k),c.z-hh*k/4) for k in range(5) for q in range(7)],rejilla(7,5,False),m,p); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.012
def pasarela(a,b,w=1.,z=PISO,sem=1,baranda=True):
    r=random.Random(sem); a,b=V((*a,z)),V((*b,z)); d=(b-a); l=d.length; an=math.atan2(d.y,d.x); g=vac('Pasa',a); g.rotation_euler[2]=an; L=Lote(); n=int(l/.18)
    for i in range(n): L.caja((.09+i*.18,r.uniform(-.03,.03),-.03),(.162,w+r.uniform(-.08,.08),.05),Matrix.Rotation(R(r.uniform(-1.2,1.2)),3,'Z'))
    pega(L.sale('PsD',tablas_m('#8d7a66',1.),.006),g); L=Lote(); k=max(1,int(l/1.7))
    for i in range(k+1):
        for s in(-1,1): X=.1+(l-.2)*i/k; L.barra((X+r.uniform(-.06,.06),s*(w/2-.06),-z-1.3),(X,s*(w/2-.06),.78 if baranda and s>0 else -.06),.06,8)
    [L.barra((0,s*(w/2-.10),-.09),(l,s*(w/2-.10),-.09),.045,6) for s in(-1,1)]
    if baranda: [L.barra((.1,w/2-.06,q),(l-.1,w/2-.06,q),.026,6) for q in(.40,.74)]
    pega(L.sale('PsP',palo_m(),0,True),g); return g
def campana(p=None,loc=(0,0,0),e=1.,yugo=True):
    """la campana del pueblo: bronce viejo, con su yugo de madera; el borde queda en z=0"""
    g=vac('Campa',loc,p); g.scale=(e,)*3; q=Gm('Bronce'); ob=q.nd('ShaderNodeTexCoord').outputs['Object']; a=q.ru(ob,3.,8,.66); z=q.eje(ob,2); c=q.mz(q.rg(a,.32,.66),'#8a5a26','#d79a45'); v=q.rg(q.ma('ADD',a,q.ma('MULTIPLY',z,-.12)),.56,.68); c=q.mz(q.ma('MULTIPLY',v,.75),c,'#4f8a78'); q.fin(c,q.rg(v,0,1,.28,.75),q.bu(a,.3,.01),q.rg(v,0,1,.95,.25)); m=q.m
    loft('Camp',suaviza([(0,.455,.455,0),(.015,.475,.475,0),(.05,.470,.470,0),(.10,.425,.425,0),(.25,.350,.350,0),(.48,.300,.300,0),(.66,.265,.265,0),(.77,.200,.200,0),(.82,.10,.10,0),(.83,.03,.03,0)],54),m,g,64,tapa=False); loft('CampI',suaviza([(.01,.445,.445,0),(.10,.40,.40,0),(.48,.27,.27,0),(.72,.16,.16,0),(.76,.02,.02,0)],30),mat('CampIn','#2a1a10',.7,metal=.5),g,48,tapa=False)
    [toro('CaR',(0,0,zz),rr,.012,m,g,nu=64,nv=8) for zz,rr in((.115,.418),(.150,.402),(.60,.282),(.635,.274))]; esfera('Bad',(0,0,.03),.075,m,g); toro('CaA',(0,0,.88),.075,.026,m,g,(R(90),0,0),nu=24,nv=10)
    if yugo: bl('Yug',(0,0,1.03),(.86,.17,.20),madera('MadYu','#6b4428'),g,.03); [toro('Abr',(s*.10,0,1.0),.118,.016,mat('HierN','#23211f',.5,metal=.8),g,(R(90),0,R(90)),nu=24,nv=8) for s in(-1,1)]
    return g
def campanario(x,y,rz=0,con=True):
    """torrecita del pueblo donde cuelga la campana"""
    g=vac('Campn',(x,y,0)); g.rotation_euler[2]=R(rz); L=Lote(); z=PISO+.2; H=5.9
    for a in(-1,1):
        for b in(-1,1): L.barra((a*1.0,b*1.0,-1.3),(a*.72,b*.72,H),.10,10)
        for q in(2.4,3.6): L.barra((-.95,a*.92,q),(.95,a*.92,q),.05,6); L.barra((a*.92,-.95,q),(a*.92,.95,q),.05,6)
        L.barra((-.92,a*.92,2.4),(.86,a*.86,3.6),.04,6); L.barra((a*.92,.92,2.4),(a*.86,-.86,3.6),.04,6)
    L.barra((-.85,0,5.55),(.85,0,5.55),.09,10); pega(L.sale('CnP',palo_m(),0,True),g); L=Lote(); [L.caja((0,-1.2+.17*i,z),(2.5,.155,.05)) for i in range(15)]; [L.caja((0,-.85+.17*i,3.68),(1.85,.155,.05)) for i in range(11)]; pega(L.sale('CnD',tablas_m('#8d7a66',1.),.006),g)
    L=Lote(); [L.caja((-.75+.135*i,-.86,4.02),(.127,.04,.60)) for i in range(12)]; pega(L.sale('CnT',tablas_m('#e9e2d0',.5),.004),g); zk=zinc(1)
    for s in(-1,1): lamina_(g,2.3,1.45,zk,(0,s*.56,H+.42),(-s*R(40),0,0))
    ma=tablas_m('#e9e2d0',.5); bl('Cru',(0,0,H+1.35),(.09,.09,1.0),ma,g,.01); bl('Cru',(0,0,H+1.50),(.52,.085,.09),ma,g,.01)
    if con: campana(g,(0,0,4.33),1.0)
    return g
def poste_luz(x,y,z=PISO,luz=True,h=4.2):
    cil('PoL',(x,y,(h-1.3)/2),.075,h+1.3,palo_m(),nu=12)
    tubo('PoB',[(x,y,h-.1),(x-.35,y-.1,h+.05),(x-.62,y-.18,h-.02)],.025,mat('HierN','#23211f',.5,metal=.8),nu=8); cil('PoS',(x-.62,y-.18,h-.09),.17,.10,mat('HierN','#23211f',.5,metal=.8),r2=.05)
    if luz: esfera('PoF',(x-.62,y-.18,h-.17),.07,mat('Foco','#ffd08a',.5,em=30),nu=14,nv=10); punto((x-.62,y-.18,h-.34),70,'#ffb565',.1)
# ---------- lanchas
def _sec(u,q,L,W,off=0):
    w=W*(1-max(0,u)**2.4*.98)*(1-.14*max(0,-u)**3)-off; al=.56+.34*max(0,u)**2.2+.03*max(0,-u)**2; return u*L*(1-off*.10)+.12*q*max(0,u),max(0,w*(q**.55)),-.30+al*q+.26*max(0,u)**3*(1-q)
def _piso(g,L,W,m,z=-.06):
    """tablas del piso cortadas a la forma del casco: no se salen"""
    U=np.linspace(-.975,.80,40); A=[]
    for u in U:
        Q=[_sec(u,q,L,W,.055) for q in np.linspace(0,1,60)]; y=next((p[1] for p,k in zip(Q,np.linspace(0,1,60)) if p[2]+.05*(1-k)>=z-.02),0); A.append((u*L*.9945,max(0,y-.012)))
    A=[a for a in A if a[1]>.10]; T=.17; v=[];f=[]
    for k in range(-4,5):
        a0,a1=k*T-T/2+.005,k*T+T/2-.005; fila=[(x,max(-y,min(y,a0)),max(-y,min(y,a1))) for x,y in A]; fila=[q for q in fila if q[2]-q[1]>.02]
        if len(fila)<2: continue
        b=len(v); v+=[p for x,y0,y1 in fila for p in((x,y0,z),(x,y1,z),(x,y1,z-.03),(x,y0,z-.03))]; n=len(fila); f+=[(b+4*i+j,b+4*i+4+j,b+4*i+4+(j+1)%4,b+4*i+(j+1)%4)[::-1] for i in range(n-1) for j in range(4)]+[(b,b+1,b+2,b+3),tuple(b+4*n-4+j for j in(3,2,1,0))]
    malla('PisoL',v,f,m,g,None,False)
def proa(L,W): p=_sec(.80,.93,L,W,.03); return (p[0],0,p[2]+.155)
def lancha_(loc,rz=0,c='#2a8f8c',c2='#f3e6c6',L=2.35,W=.80,motor=True,faro=True,nom=None,sem=0,bancas=(-1.1,.55),inc=(0,0),mrz=0,bz=.17):
    """lancha de madera; proa a +X local. Piso en z=-.06"""
    FLOTA.append((loc[0],loc[1],rz,L,W)); g=vac('Lan',loc); g.rotation_euler=(R(inc[0]),R(inc[1]),R(rz)); ca=pinta('LaC'+c,c,.42,.16,2.4,.3); fr=pinta('LaF'+c2,c2,.45,.12,3,.25); de=pinta('LaD','#b98f5e',.8,.2,4,.4); K_=41; J=12
    for nm,off,m,q0,q1 in(('Casco',0,ca,0,.70),('CascoF',0,fr,.70,1.),('CascoD',.055,de,0,1.)):
        v=[(lambda p:(p[0],s*p[1],p[2]+(.05*(1-q) if off else 0)))(_sec(-1+2*i/(K_-1),q,L,W,off)) for s in(-1,1) for q in np.linspace(q0,q1,J) for i in range(K_)]; F=[q for q in rejilla(K_,J,False)]; F2=[tuple(J*K_+i for i in q[::-1]) for q in F]; F,F2=(F,F2) if not off else ([q[::-1] for q in F],[q[::-1] for q in F2]); malla(nm,v,F+F2,m,g)
    ma=madera('MadLa','#8a5a38')
    for s in(-1,1): tubo('Borda',[(lambda p:(p[0],s*max(0,p[1]-.028),p[2]+.02))(_sec(u,1,L,W)) for u in 1-(1-np.linspace(0,1,34))**1.5*2],.045,ma,g,nu=12)
    _q=[_sec(-1,q,L,W,.01) for q in np.linspace(0,1,16)]; _p=[(y,z) for _,y,z in _q]+[(-y,z) for _,y,z in _q[::-1]]; _n=len(_p); malla('Popa',[(-L+.004+k*.06,y,z) for k in(0,1) for y,z in _p],[tuple(range(_n))[::-1],tuple(range(_n,2*_n))]+[(i,(i+1)%_n,_n+(i+1)%_n,_n+i) for i in range(_n)],ca,g,None,False); _piso(g,L,W,de)
    for b in bancas: bl('Banca',(b,0,bz),(.30,2*_sec(b/L,min(1,(bz+.30)/.56),L,W,.055)[1]-.03,.05),ma,g,.015)
    if motor:
        q=vac('Motor',(-L-.06,0,.36),g); q.rotation_euler[2]=R(mrz); ne=pinta('MotN','#22262e',.35,.1,3); bl('Mo1',(-.09,0,.22),(.36,.27,.34),pinta('MotC','#d9452f',.35,.1,3),q,.07); bl('Mo2',(-.09,0,.02),(.30,.22,.10),ne,q,.03); bl('Mo3',(-.09,0,-.40),(.13,.09,.80),ne,q,.03); bl('Mo4',(.05,0,-.08),(.10,.24,.30),ne,q,.02); tubo('Mo5',[(.05,0,.10),(.30,0,.17),(.62,0,.20)],[.022,.022,.022],ne,q,nu=10); tubo('Mo6',[(.62,0,.20),(.78,0,.215)],.034,mat('Goma','#111',.9),q,nu=12)
    U=np.linspace(.70,.965,14); A=[_sec(u,.93,L,W,.03) for u in U]; malla('Cubi',[(p[0],k*max(.004,p[1]-.015),p[2]) for p in A for k in(-1,0,1)],[q for q in rejilla(3,14,False)],de,g,None,False).modifiers.new('s','SOLIDIFY').thickness=.03   # tablita de la proa
    if faro: farol_(g,proa(L,W),faro if faro is not True else 26)
    return g
def farol_(p,loc,e=26,asta=.0):
    fa=vac('Farol',loc,p); la=mat('Laton','#d9a441',.3,metal=.9); cil('b',(0,0,-.11),.075,.04,la,fa); cil('t',(0,0,.07),.075,.04,la,fa,r2=.03); esfera('lz',(0,0,-.02),(.052,.052,.072),mat('Llama','#ffb445',.5,em=26),fa); toro('as',(0,0,.14),.055,.008,la,fa,(R(90),0,0)); punto((0,0,-.02),e,'#ffa040',.07,fa); [cil('v',(.066*cs(tau*i/6),.066*sn(tau*i/6),-.02),.006,.16,la,fa,nu=6) for i in range(6)]; return fa
COLL=[('#2a8f8c','#f3e6c6'),('#c9482f','#f4d06a'),('#2f5fa3','#f0e2c8'),('#e0a42f','#2f5a78'),('#5c8f4a','#f3e6c6'),('#8a4f86','#f4d06a')]
CASAS=['#2f9a96','#d9654f','#e2ac3e','#4f7fb8','#7fae5c','#c9709a','#e8dcc0']
# ---------- el pueblo entero: una calle de agua con casas a los lados
def pueblo_lago(luz=True,campana_=True,lanchas=True,sillas=False,fondo=True):
    r=random.Random(3); P=[(-4.7,6.2,70,3.9,1),(-5.0,12.6,80,4.2,3),(-4.6,19.2,72,3.8,0),(-5.2,26.0,82,4.3,4),(4.9,8.4,-74,4.1,2),(5.2,15.2,-82,3.9,5),(4.7,21.8,-70,4.2,6),(5.6,28.6,-84,4.,0)]
    for i,(x,y,rz,w,c) in enumerate(P): palafito(x,y,rz+20*(-1 if x>0 else 1)*0,w,3.2,CASAS[c],sem=i+2,luz=luz,h=2.15+.12*sn(i*2.1))
    campanario(.2,33.5,0,campana_); pasarela((-2.4,33.4),(-1.0,33.5),1.); [pasarela((s*3.3 if s<0 else 3.4,a),(s*3.4 if s<0 else 3.5,b),.9,sem=int(a)) for s,a,b in((-1,8.6,10.2),(-1,14.9,16.9),(1,10.8,12.9),(1,17.5,19.5))]
    palafito(-3.6,35.6,22,3.8,3.,CASAS[2],sem=12,luz=luz); palafito(4.8,36.6,-24,4.,3.,CASAS[5],sem=14,luz=luz); palafito(-8.,41,10,4.,3.,CASAS[3],sem=15,luz=luz); palafito(1.2,43,0,4.2,3.,CASAS[1],sem=17,luz=luz)
    for x,y in((-2.2,10.9),(2.5,18.6),(-2.4,23.2)): poste_luz(x,y,luz=luz)
    A=[V((-2.2,10.9,4.1)),V((2.5,18.6,4.1)),V((-2.4,23.2,4.1))]; [tubo('Cable',[a,(a+b)/2-V((0,0,.55)),b],.014,mat('NegC','#15151a',.6),nu=5) for a,b in zip(A,A[1:])]
    if fondo:   # costa oscura muy al fondo
        g=RL.simple('CosN','#0b1022','#141a35',.05,.95,900); RL.cerros('CosC',700,500,62,4,g,(-60,60),160,20,-2)
