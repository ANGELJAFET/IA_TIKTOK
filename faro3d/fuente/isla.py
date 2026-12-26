"""La isla que es un pez: una sola escena para verla por arriba, desde el mar y por debajo.
+X: la boca (playa del sur). El agua está en z=0. La cámara de costado mira hacia +Y."""
from elenco_f import *
import real as RL, lib
import os
G=RL.G
def sm(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)      # unión suave
def smx(a,b,k): return -sm(-a,-b,k)
def ruidoN(X,Y,Z,s=0): return np.sin(X*.31+s)*np.cos(Y*.27+1.7*s)*np.sin(Z*.29+.6*s)+.5*np.sin(X*.73+2+s)*np.cos(Z*.66+s)*np.sin(Y*.61+1)
def superficie(n,f,lo,hi,paso,m,p=None):
    ar=f'mallas/{n}_{hi[2]}.npz'
    if os.path.exists(ar): z=np.load(ar); return malla(n,z['v'],z['t'],m,p)
    from skimage import measure
    q=[np.arange(a,b+paso,paso,np.float32) for a,b in zip(lo,hi)]; X,Y,Z=np.meshgrid(*q,indexing='ij'); d=f(X,Y,Z); v,t,_,_=measure.marching_cubes(d,0.,spacing=(paso,)*3); v=v+np.array(lo); os.makedirs('mallas',exist_ok=True); np.savez_compressed(ar,v=v.astype(np.float32),t=t[:,::-1].astype(np.int32)); return malla(n,v,t[:,::-1],m,p)
# ---------- terreno
BX,BY,BR=20.5,0.,8.2             # la bahía: el hueco de la boca
LOMA=(2.2,-6.6,3.1)              # la loma del ojo
def alto(x,y):
    """altura de la isla; negativa bajo el agua"""
    a=np.arctan2(y,x); d=np.hypot(x/16.5,y/10.8)*(1+.05*np.sin(3*a+1)+.035*np.sin(5*a)); h=2.35*(1-np.clip(d,0,1.6)**2.6)+.30*np.sin(x*.42+1)*np.cos(y*.5)*np.clip(1.1-d,0,1)
    h=h+1.15*np.exp(-(((x+7.5)/4.6)**2+((y-3.6)/3.6)**2)); r=np.hypot(x-BX,y-BY); h=sm(h,-.95+.30*np.maximum(0,r-BR+1.6)**1.12,.35)
    lx,ly,lr=LOMA; q=np.hypot(x-lx,y-ly)/lr; h=np.where(q<1.35,np.maximum(h,0)+ (1-np.clip(q/1.35,0,1)**2)**1.4*.0+h*0,h) if False else h
    return h
def Z(x,y): return float(alto(np.float64(x),np.float64(y)))
def terreno(noche=False,corte=-3.0):
    nx,ny=300,220; X,Y=np.meshgrid(np.linspace(-20.5,17,nx),np.linspace(-14.5,14.5,ny)); H=alto(X,Y)+.03*np.sin(X*2.1)*np.sin(Y*2.4+1); H=np.maximum(H,-3.2)
    g=G('Terr'); P=g.P; z=g.eje(P,2); nrm=g.eje(g.nd('ShaderNodeNewGeometry').outputs['Normal'],2); a=g.ru(P,.55,6,.6); f=g.ru(P,9,7,.7)
    pas=g.mz(g.rg(a,.35,.66),'#4f7a34','#86a544'); pas=g.mz(g.rg(f,.45,.75,0,.4),pas,'#37592a'); are=g.mz(g.rg(f,.35,.7),'#d8bd8c','#f1ddb2'); are=g.mz(g.rg(z,.34,.05),are,'#a98a60')
    zz=g.ma('ADD',z,g.ma('MULTIPLY',g.ma('SUBTRACT',a,.5),.55)); col=g.mz(g.rg(zz,.62,.86),are,pas)
    lp=g.rg(g.ma('ABSOLUTE',g.ma('SUBTRACT',g.eje(P,1),g.ma('ADD',-.6,g.ma('MULTIPLY',g.ma('SINE',g.ma('MULTIPLY',g.eje(P,0),.45)),.9)))),.62,.42); lp=g.ma('MULTIPLY',lp,g.ma('MULTIPLY',g.rg(g.eje(P,0),-7.8,-7.0),g.rg(g.eje(P,0),6.8,6.0))); col=g.mz(g.ma('MULTIPLY',lp,g.rg(f,.25,.6,.5,.95)),col,'#c9a87a')
    g.fin(col,.95,g.bu(g.ma('ADD',f,g.ma('MULTIPLY',g.ru(P,38,5,.7),.4)),.6,.05)); hh=H.ravel(); return malla('Terreno',np.stack([X,Y,H],2).reshape(-1,3),[q for q in rejilla(nx,ny,False) if max(hh[list(q)])>corte],g.m)
def pasto(n=90000,sem=1,lejos=False):
    r=np.random.default_rng(sem); x=r.uniform(-16.5,14.5,n*2); y=r.uniform(-11,11,n*2); h=alto(x,y); lx,ly,lr=LOMA; ce=-.6+.9*np.sin(x*.45)
    ok=(h>.72+r.uniform(-.1,.35,n*2))&(np.hypot(x-lx,y-ly)>lr+.05)&~((np.abs(y-ce)<.62)&(x>-7.9)&(x<6.9))&(np.hypot(x-TB[0],y-TB[1])>1.75)&~((np.abs(x-CA[0])<2.55)&(np.abs(y-CA[1])<2.1))&(np.hypot(x-PO[0],y-PO[1])>1.05)
    x,y,h=x[ok][:n],y[ok][:n],h[ok][:n]; k=len(x); a=r.uniform(0,tau,k); al=r.uniform(.10,.26,k); w=r.uniform(.010,.018,k)*(1.7 if lejos else 1); inc=r.uniform(-.5,.5,(k,2))*al[:,None]; b=np.stack([x,y,h-.01],1); t=np.stack([np.cos(a),np.sin(a),0*a],1)*w[:,None]; top=b+np.stack([inc[:,0],inc[:,1],al],1); V_=np.stack([b-t,b+t,top],1).reshape(-1,3)
    g=G('Pasto'); rn=g.nd('ShaderNodeNewGeometry').outputs['Random Per Island']; g.fin(g.mz(rn,'#4c7a30','#a5bd55'),.7); o=malla('Pasto',V_,np.arange(3*k).reshape(-1,3),g.m,None,None,False); return o
def flores(n=170,sem=3):
    r=random.Random(sem); C=[pinta('Fl%d'%i,c,.6) for i,c in enumerate(('#fff4e0','#f6c945','#ee7f8f'))]; P=[]
    while len(P)<n:
        x,y=r.uniform(-15,12),r.uniform(-9.5,9.5); h=Z(x,y); ce=-.6+.9*sn(x*.45)
        if math.hypot(x-10.9,y+4.2)<1.1 or h<1.0 or math.hypot(x-LOMA[0],y-LOMA[1])<LOMA[2]+.2 or abs(y-ce)<.8 or math.hypot(x-TB[0],y-TB[1])<2 or (abs(x-CA[0])<2.8 and abs(y-CA[1])<2.4) or math.hypot(x-PO[0],y-PO[1])<1.2: continue
        P.append((x,y)); q=h+r.uniform(.17,.24); c=r.randrange(3); e=r.uniform(.75,1.); tubo('FlTa',[(x,y,h-.02),(x+.01,y,q)],.007,pinta('FlVe','#5f8f3a',.7),nr=3,nu=5); esfera('Flor',(x,y,q+.012),(.018*e,.018*e,.014),pinta('FlCe','#f3b52e',.6),nu=9,nv=6); [esfera('Flor',(x+.026*e*cs(tau*k/6),y+.026*e*sn(tau*k/6),q+.004),(.022*e,.015*e,.007),C[c],None,(0,0,tau*k/6),nu=8,nv=5) for k in range(6)]
# ---------- la torre: la caña del pez, pintada como faro
TB=(7.6,.4); CA=(-7.9,2.3); PO=(-2.2,-3.9); TOP=V((12.6,.4,13.2)); RT=2.15
def eje_torre(n=60,desde=-3.):
    A=V((TB[0]-.6,TB[1],desde)); B=V((TB[0]+.2,TB[1],5.)); C=V((TOP.x-2.4,TOP.y,10.2)); E=TOP; P=[]
    E=TOP-V((.05,0,.47))
    for q in np.linspace(0,1,n): P.append(A*(1-q)**3+B*3*q*(1-q)**2+C*3*q*q*(1-q)+E*q**3)
    return P
def torre(luz=1.,tapa=0.,cuarto=True):
    """luz: fuerza; tapa: 0 arriba, 1 abajo"""
    P=eje_torre(); n=len(P); rad=[1.62-.80*(i/(n-1))**.85+.055*math.sin(i*2.1) for i in range(n)]
    g=G('Torre'); uv=g.nd('ShaderNodeUVMap').outputs[0]; k=g.eje(uv,1); f=g.ru(g.P,3,7,.65); q=g.ma('ADD',k,g.ma('MULTIPLY',g.ma('SUBTRACT',f,.5),.014)); fr=g.ma('FRACT',g.ma('MULTIPLY',q,5.)); ra=g.ma('MULTIPLY',g.rg(fr,.49,.51),g.rg(fr,.995,.98)); col=g.mz(ra,'#f4ecdb','#c93f30')
    pe=g.rg(g.ru(g.P,2.1,9,.72),.60,.64); piel=g.mz(g.rg(f,.3,.7),'#3d4a58','#6d6670'); col=g.mz(g.ma('MAXIMUM',g.ma('MULTIPLY',pe,.95),g.rg(q,.215,.20)),col,piel); g.fin(col,.62,g.bu(g.ma('ADD',f,g.ma('MULTIPLY',pe,-.4)),.6,.06))
    t=Tubo('Torre',g.m,None,150,48,(1,1)); t.fijo=True; t.pon(P,rad); 
    # escalones clavados en espiral
    ma=madera('MadEs','#9a6a42'); 
    for i in range(46):
        q=(i+9)/58; j=min(n-2,int(q*(n-1))); u=q*(n-1)-j; c=P[j].lerp(P[j+1],u); rr=rad[j]; a=1.9+i*.40; bl('Esca',c+V((cs(a)*(rr+.26),sn(a)*(rr+.26),0)),(.72,.26,.07),ma,None,.015,(0,0,a))
    return cuarto_luz(luz,tapa) if cuarto else None
def cuarto_luz(luz=1.,tapa=0.,loc=None):
    """piso, barandal, techo y la luz viva en su vidrio; la campana de cobre la tapa"""
    O={}; g=vac('Cuarto',loc if loc is not None else TOP); O['g']=g; hi=mat('HierroV','#24505a',.45,metal=.5,bump=.3,bumpe=20); ma=madera('MadPi','#a5764a'); co=mat('Cobre','#b9683c',.32,metal=.95,bump=.35,bumpe=9)
    cil('PisoL',(0,0,-.10),RT,.20,hi,g,nu=64,bev=.03); n=15
    for i in range(n): x=-RT+.14+(2*RT-.28)*i/(n-1); w=2*math.sqrt(max(.05,(RT-.10)**2-x*x)); bl('Tabl',(x,0,.015),((2*RT-.28)/(n-1)-.012,w,.03),ma,g,.006)
    cil('Mens',(0,0,-.42),.85,.46,hi,g,r2=RT*.92,nu=48)
    for z,r in((1.0,.035),(.55,.020)): toro('Bara',(0,0,z),RT-.09,r,hi,g,nu=72,nv=10)
    for i in range(24): a=tau*i/24; cil('Balu',((RT-.09)*cs(a),(RT-.09)*sn(a),.51),.017,.98,hi,g,nu=10)
    for i in range(6): a=tau*(i+.5)/6; cil('Post',((RT-.09)*cs(a),(RT-.09)*sn(a),1.75),.05,3.45,hi,g,nu=16)
    loft('Techo',suaviza([(3.42,RT+.34,RT+.34,0),(3.50,RT+.36,RT+.36,0),(3.62,RT+.20,RT+.20,0),(4.10,1.45,1.45,0),(4.55,.55,.55,0),(4.72,.18,.18,0),(4.95,.07,.07,0)],40),co,g,56,exp=1); esfera('Bolt',(0,0,5.05),.15,co,g); loft('TechI',[(3.40,RT+.30,RT+.30,0),(3.415,.02,.02,0)],mat('TechIn','#5d4030',.85),g,48)
    # pedestal y vidrio
    cil('Ped',(0,0,.34),.62,.66,mat('PiedraP','#6d7a80',.8,bump=.6,bumpe=8),g,r2=.52,nu=40,bev=.04); cil('Plat',(0,0,.70),.60,.07,co,g,nu=48)
    lm=G('LuzViva'); ob=lm.nd('ShaderNodeTexCoord').outputs['Object']; r_=lm.nd('ShaderNodeVectorMath',{0:ob},operation='LENGTH').outputs['Value']; no=lm.ru(ob,2.6,5,.6,1.2); lw=lm.nd('ShaderNodeLayerWeight',{0:.35}).outputs['Facing']
    em=lm.nd('ShaderNodeEmission',{0:lm.mz(lm.rg(no,.38,.62),'#19b8a8','#c8fff0'),1:lm.ma('MULTIPLY',lm.rg(lw,1.,.15,.35,1.),4.6*luz)}); lm.t.links.new(em.outputs[0],lm.o.inputs[0]); O['mat']=lm; O['em']=em.inputs[1]
    O['bola']=esfera('Viva',(0,0,1.30),(.40,.40,.45),lm.m,g,nu=48,nv=30); vd=mat('VidL','#eafffb',.03,coat=1); b=vd.node_tree.nodes['Principled BSDF'].inputs; b['Transmission Weight'].default_value=1; b['IOR'].default_value=1.06; o=esfera('VidL',(0,0,1.30),(.55,.55,.58),vd,g,nu=56,nv=36); o.visible_shadow=False
    r=random.Random(8); pm=mat('Punt','#d8fff4',.5,em=9*luz)
    for i in range(46): d=V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized()*r.uniform(.43,.51); esfera('Pun',(d.x,d.y,1.30+d.z),r.uniform(.006,.015),pm,g,nu=8,nv=6)
    O['p']=punto((0,0,1.30),420*luz,'#5fe8d4',.42,g)
    # campana (la tapa) y su cuerda
    c=vac('Campana',(0,0,0),g); zb=2.02-1.27*tapa; c.location[2]=zb; O['camp']=c; loft('Camp',suaviza([(0,.80,.80,0),(.02,.82,.82,0),(.10,.76,.76,0),(.55,.70,.70,0),(.95,.60,.60,0),(1.16,.32,.32,0),(1.22,.06,.06,0)],36),co,c,56,tapa=False); loft('CampI',suaviza([(.01,.79,.79,0),(.10,.735,.735,0),(.55,.675,.675,0),(.93,.575,.575,0),(1.12,.30,.30,0),(1.17,.03,.03,0)],30),mat('CampIn','#3a2219',.6,metal=.6),c,56,tapa=False); toro('CAs',(0,0,1.29),.07,.02,co,c,(R(90),0,0),nu=20,nv=8)
    cu=mat('Cuerda','#d9b98a',.95,bump=.9,bumpe=60); ti=3.30; O['cu']=[(0,0,zb+1.35),(0,0,ti)]; tubo('CuA',O['cu'],.018,cu,g,nr=4,nu=8); toro('Pol',(0,-.0,ti+.03),.075,.028,hi,g,(0,R(90),0) if False else (R(90),0,0),nu=24,nv=8); toro('Pol2',(-1.62,0,ti+.03),.075,.028,hi,g,(R(90),0,0),nu=24,nv=8); tubo('CuB',[(.0,0,ti+.10),(-1.62,0,ti+.10)],.018,cu,g,nr=4,nu=8); O['ti']=ti; O['cum']=cu
    return O
# ---------- casa, pozo, muelle, loma
def casa_f(noche=False):
    x,y=CA; z=Z(x,y)-.12; g=vac('CasaF',(x,y,z)); g.rotation_euler[2]=R(8); mu=pinta('MuroF','#f1e6cf',.9,.1,1.2,.4); az=pinta('PostF','#2f7f8a',.6); mar=madera('MadF','#8a5a38'); w,d,h=4.0,3.0,2.25
    bl('CuF',(0,0,h/2),(w,d,h),mu,g,.06); bl('ZoF',(0,0,-.33),(w+.10,d+.10,1.4),mat('PiedraP','#6d7a80',.8,bump=.6,bumpe=8),g,.05); al=1.25; an=math.atan2(al,d/2+.40); L=math.hypot(al,d/2+.40)
    for s in(0,math.pi): q=vac('Ag',(0,0,h+al),g); q.rotation_euler[2]=s; tejas('TejF',w+.7,L,TEJA(),q,(0,0,.02),(an,0,0),seed=3)
    poly('HasF',[(-d/2,0),(d/2,0),(0,al-.12)],w*.98,mu,g,(0,0,h-.02),(0,0,R(90)),.02); tubo('CumF',[(-w/2-.36,0,h+al+.05),(w/2+.36,0,h+al+.05)],.12,TEJA(),g)
    bl('PueF',(-.55,-d/2-.02,.86),(.86,.10,1.72),az,g,.03); [bl('PueM',(-.55+s*.50,-d/2-.03,.90),(.12,.14,1.86),mar,g,.02) for s in(-1,1)]; bl('PueM',(-.55,-d/2-.03,1.84),(1.24,.16,.14),mar,g,.02); esfera('PerF',(-.26,-d/2-.10,.86),.04,mat('Laton','#d9a441',.3,metal=.9),g); bl('UmbF',(-.55,-d/2-.28,-.31),(1.15,.45,.80),mat('PiedraP','#6d7a80',.8,bump=.6,bumpe=8),g,.03)
    luz=mat('LuzN','#ffc46b',.5,em=6) if noche else mat('VidD','#5f7f92',.15,coat=.6); ventana(g,1.0,-d/2-.02,.95,.80,.80,mar,luz,az,flor=pinta('FlorF','#f06a7c')); q=vac('Lado',(w/2,0,0),g); q.rotation_euler[2]=R(90); ventana(q,0,-.02,.95,.80,.80,mar,luz,az); bl('ChiF',(1.1,.55,h+al+.05),(.42,.42,1.3),pinta('LadF','#b5694a',.9,.2,6,.5),g,.03); bl('ChiT',(1.1,.55,h+al+.74),(.56,.56,.10),mar,g,.02)
    if noche: punto((1.0,-d/2-.9,1.3),40,'#ffb45e',.3,g)
    return g
def pozo():
    x,y=PO; z=Z(x,y)-.05; g=vac('Pozo',(x,y,z)); pi=mat('PiedraP','#6d7a80',.8,bump=.6,bumpe=8); r=random.Random(3); ma=madera('MadF','#8a5a38')
    for j in range(4):
        for i in range(11): a=tau*(i+.5*(j%2))/11; bl('Pie',(.66*cs(a),.66*sn(a),.12+.21*j),(.24,.37,.20),pinta('Pie%d'%((i+j)%3),('#7d878c','#929a9a','#6a757c')[(i+j)%3],.9,.2,4,.6),g,.05,(0,0,a))
    cil('AguaP',(0,0,.10),.54,.02,mat('NegroP','#05090b',.2),g); [bl('Hor',(s*.62,0,1.35),(.10,.10,1.1),ma,g,.02) for s in(-1,1)]; cil('Eje',(0,0,1.62),.05,1.45,ma,g,rot=(0,R(90),0))
    for s in(-1,1): bl('TecP',(0,s*.38,2.07),(1.75,.92,.05),ma,g,.015,(-s*R(32),0,0))
    return g
MU=(-9.4,-9.0)
def muelle(largo=8.5):
    x0,y0=MU; g=vac('Muelle',(x0,y0,0)); ma=madera('MadMu','#9c7a58'); r=random.Random(4); n=int(largo/.30)
    for i in range(n): bl('Tm',(r.uniform(-.03,.03),1.2-i*.30,.72),(1.75,.265,.07),ma,g,.012,(0,0,R(r.uniform(-1.2,1.2))))
    for i in range(5):
        for s in(-1,1): cil('Pm',(s*.80,.7-i*1.85,-.55),.10,2.75 if i%2==0 else 3.3-.9,ma,g,nu=14)
    [bl('Lm',(s*.62,1.2-largo/2,.62),(.10,largo,.13),ma,g,.01) for s in(-1,1)]; return g
def loma(abre=0.,mira=(0,0),luz=0.):
    """la loma verde: el párpado; al abrirse se ve el ojo"""
    lx,ly,lr=LOMA; z0=Z(lx,ly)-.45; g=vac('Loma',(lx,ly,z0)); g.rotation_euler=(R(-0),0,0); O={'g':g}; Rr=lr
    ej=vac('OjoG',(0,0,0),g); ej.rotation_euler=(R(-30),0,0)   # el ojo mira hacia la cámara de costado y arriba (-Y,+Z)
    gl=vac('Globo',(0,0,0),ej); gl.rotation_euler=(R(mira[1]),0,R(mira[0]))
    es=G('OjoE'); ob=es.nd('ShaderNodeTexCoord').outputs['Object']; pn=es.nd('ShaderNodeVectorMath',{0:ob},operation='NORMALIZE').outputs[0]; c=es.ma('MULTIPLY',es.eje(pn,1),-1.); an=es.ma('ARCTAN2',es.eje(pn,2),es.eje(pn,0)); an=an if True else an
    fi=es.ru(es.nd('ShaderNodeCombineXYZ',{0:es.ma('MULTIPLY',es.ma('COSINE',an),7.),1:es.ma('MULTIPLY',es.ma('SINE',an),7.),2:es.ma('MULTIPLY',c,2.)}).outputs[0],1.6,7,.7); ir=es.mz(es.rg(fi,.35,.65),'#0d5a58','#5fe0b8'); ir=es.mz(es.rg(c,.945,.880),es.mz(es.rg(c,.93,.97),ir,'#f0d060'),'#0a3338') 
    pu=es.rg(c,.9520,.9560); ve=es.rg(es.ru(ob,1.3,8,.7,1.5),.52,.60,0,.35); bl_=es.mz(ve,'#e9e2c8','#b98a72'); col=es.mz(es.rg(c,.862,.870),bl_,ir); col=es.mz(pu,col,'#030607'); es.fin(col,.10,None,Coat_Weight=1.,Emission_Color=col,Emission_Strength=.10+luz); O['globo']=esfera('OjoB',(0,0,0),Rr*.955,es.m,gl,nu=96,nv=64)
    # párpados: cáscaras de pasto sobre piel
    pa=G('ParpP'); P=pa.P; a=pa.ru(P,.7,6,.6); f=pa.ru(P,9,7,.7); pas=pa.mz(pa.rg(a,.35,.66),'#4f7a34','#86a544'); pa.fin(pa.mz(pa.rg(f,.45,.75,0,.4),pas,'#37592a'),.95,pa.bu(f,.6,.05)); pi=mat('PielB','#4a5560',.6,bump=.9,bumpe=5)
    O['lid']=[]
    for s,mx in((1,62),(-1,20)):
        l=vac('Lid',(0,0,0),ej); K,J=72,26; v=[]
        for j in range(J):
            th=math.pi/2*j/(J-1)
            for i in range(K): b=tau*i/K; v.append((Rr*sn(th)*cs(b),Rr*sn(th)*sn(b),s*Rr*cs(th)))
        f_=rejilla(K,J); f_=[q[::-1] for q in f_] if s>0 else f_; o=malla('Parpado',v,f_,pa.m,l); k=o.modifiers.new('s','SOLIDIFY'); k.thickness=.12; k.offset=1; toro('Borde',(0,0,0),Rr*1.02,.10,pi,l,nu=90,nv=12)
        r=np.random.default_rng(5+s); n=15000; b=r.uniform(0,tau,n); ct=r.uniform(.03,1,n); st=np.sqrt(1-ct**2); no=np.stack([st*np.cos(b),st*np.sin(b),s*ct],1); w=no*(Rr+.115); t=np.cross(no,r.normal(size=(n,3))); t/=np.linalg.norm(t,axis=1)[:,None]; al=r.uniform(.10,.24,n)[:,None]; tp=w+no*al+r.normal(size=(n,3))*al*.25; malla('PastoL',np.stack([w-t*.013,w+t*.013,tp],1).reshape(-1,3),np.arange(3*n).reshape(-1,3),D.materials['Pasto'],l,None,False)
        [setattr(c,'hide_render',abre<.02) for c in l.children if c.name.startswith('Borde')]; l.rotation_euler=(R(-mx*abre) if s>0 else R(mx*abre),0,0); O['lid'].append((s,mx,l))
    return O
# ---------- los dientes (mandíbula de abajo)
def dientes(sube=0.,noche=False,n=15,ancho=1.):
    """arco de dientes alrededor de la bahía; sube 0: parecen piedras; 1: boca abierta"""
    g=vac('Dientes',(BX,BY,0)); m=G('Diente'); P=m.P; ob=m.nd('ShaderNodeTexCoord').outputs['Object']; f=m.ru(P,3.5,8,.68); z=m.eje(ob,2); col=m.mz(m.rg(f,.3,.7),'#cfc6ae','#fbf6e6'); col=m.mz(m.rg(m.ma('ADD',z,m.ma('MULTIPLY',f,2.)),6.6,2.9,0,.9),col,'#4f6256'); m.fin(col,m.rg(f,.3,.7,.22,.5),m.bu(f,.45,.05),Coat_Weight=.5)
    r=random.Random(11); O=[]
    for i in range(n):
        a=R(-104+208*i/(n-1)); R0=BR+.35+r.uniform(-.25,.25); H=r.uniform(6.4,8.6)*(1.0 if i%2 else .74); w=r.uniform(.62,.80)*(1.1 if i%2 else .85); x,y=R0*cs(a),R0*sn(a); q=vac('Die',(x,y,0),g); q.rotation_euler=(0,0,a); inc=1.5
        loft('Dien',suaviza([(-3,w*1.2,w*1.2,0,0),(0,w*1.15,w*1.1,0,0),(H*.35,w*.86,w*.84,0,-.10),(H*.65,w*.52,w*.52,0,-.45),(H*.88,w*.27,w*.27,0,-1.0),(H*.97,w*.13,w*.13,0,-1.28),(H,.04,.04,0,-1.36)],30),m.m,q,22); O.append((q,H))
        q.location[2]=-H+r.uniform(.85,1.45)+(H*.74)*sube
    # encía / labio de la mandíbula
    v=[];K=90
    pr=[(BR-1.3,-.7),(BR-.9,.10),(BR-.2,.42),(BR+.7,.45),(BR+1.5,.05),(BR+1.9,-.8),(BR+1.5,-2.0),(BR-.2,-3.6),(BR-1.2,-4.6)]
    for rr,zz in pr:
        for i in range(K): a=R(-112+224*i/(K-1)); k=.16*sn(a*17)+.10*sn(a*31); v.append((( rr+k)*cs(a),(rr+k)*sn(a),zz+.12*sn(a*23)))
    e=malla('Encia',v,rejilla(K,len(pr),False),piel_pez(),g); e.location[2]=-2.6+2.6*sube; O.append(e); return g,O
_PP=[None]
def piel_pez():
    if _PP[0] and _PP[0].name in D.materials: return _PP[0]
    g=G('PielPez'); P=g.P; f=g.ru(P,.55,9,.62); v=g.vo(P,.42); h=g.ru(P,3,8,.68); col=g.mz(g.rg(f,.35,.66),'#28323f','#5a4f60'); col=g.mz(g.rg(h,.5,.78,0,.5),col,'#7f6f70'); col=g.mz(g.rg(v,.26,.10,0,.6),col,'#8b7a78'); z=g.eje(P,2); col=g.mz(g.rg(z,-12,-34,0,.6),col,'#8f8f94'); ver=g.rg(g.ma('ADD',z,g.ma('MULTIPLY',f,5.)),-2.5,3.0,0,.75); col=g.mz(ver,col,'#4c6a44')
    al=g.ma('ADD',g.ma('MULTIPLY',f,1.2),g.ma('ADD',g.ma('MULTIPLY',g.rg(v,.30,.0),.7),g.ma('MULTIPLY',h,.35))); g.fin(col,g.rg(h,.3,.7,.38,.7),g.bu(al,.9,.55)); _PP[0]=g.m; return g.m
# ---------- agua
def olas(x,y,t=0,cal=1.):
    z=0
    for L,A,az,k in((26,.20,18,1.),(14,.12,-25,1.7),(7.4,.065,42,2.1),(4.1,.036,-58,2.6),(2.3,.020,12,3.1),(1.4,.012,80,3.7)): q=tau/L; f=q*(x*cs(R(az))+y*sn(R(az)))-math.sqrt(9.8*q)*t*.5+k*5; z=z+A*cal*(np.sin(f)+.25*np.sin(2*f+.6))
    return z
def mar(t=0,cal=1.,cx=6,cy=-12,n=440,noche=False,bru='#b7cbd8',lejos=1500,remolino=0.,col=None):
    u=np.linspace(-1,1,n); k=5.2; gg=np.sinh(u*k); gg=gg/gg.max()*lejos; X,Y=np.meshgrid(cx+gg,cy+gg); DD=np.hypot(X-cx,Y-cy); H=alto(X,Y); fa=np.clip(1.2-DD/420,.3,1)*np.where(H>-3,np.clip((-H)/2.0,.12,1),1); Q=olas(X,Y,t,cal)*fa
    if remolino: rr=np.hypot(X-BX,Y-BY); Q=Q-remolino*np.exp(-(rr/5.2)**2)
    g=G('Mar'); P=g.P; at=g.nd('ShaderNodeUVMap').outputs[0]; so=g.eje(at,0); c1,c2,c3=col or (('#041a24','#0b3a44','#0f5a5c') if noche else ('#0d4a5c','#1f7f88','#5fc4b4')); cr=g.eje(at,1); cc=g.mz(g.rg(cr,.45,1.),c1,c2); cc=g.mz(so,cc,c3)
    es=g.ma('MULTIPLY',g.rg(so,.80,1.),g.rg(g.ru(P,1.8,8,.7),.42,.58)); es=g.ma('MAXIMUM',es,g.ma('MULTIPLY',g.rg(cr,.90,1.1),g.rg(g.ru(P,1.6,8,.72),.52,.62)))
    h=g.ma('ADD',g.ru(g.esc(P,(1.4,1.,1)),1.3,9,.60,.5),g.ma('MULTIPLY',g.ru(P,.45,4),1.2)); g.fin(g.mz(es,cc,'#eef6f3' if not noche else '#7f9aa3'),g.rg(es,0,1,.07,.7),g.bu(h,.5,.14),Specular_IOR_Level=.6); g.bruma(1900,bru)
    S_=np.clip(1-(-H)/1.9,0,1)*(H>-3.2); C=np.clip(.5+.9*Q/.45,0,1.2); ok=np.ones_like(X,bool); return malla('Mar',np.stack([X,Y,Q],2).reshape(-1,3),rejilla(n,n,False),g.m,None,np.stack([S_.ravel(),C.ravel()],1))
def barquito(loc,rz=0,luz=True,e=1.):
    g=vac('Barco',loc); g.rotation_euler[2]=R(rz); g.scale=(e,)*3; ca=pinta('CascoB','#b8432f',.5,.2,2,.3); bo=pinta('CascoI','#e9d9b4',.7,.15,3); ma=madera('MadF','#8a5a38'); L=1.9; v=[];K=33;J=9
    def sec(u,q,off=0):    # u -1..1 (popa..proa en +X), q 0..1 (quilla..borda)
        w=.72*(1-max(0,u)**2.4*.98)*(1-.18*max(0,-u)**3)-off; al=.52+.26*max(0,u)**2.2+.05*max(0,-u)**2; y=w*(q**.55); z=-.34+(al+.34)*q+.24*max(0,u)**3*(1-q); return u*L*(1-off*.12)+.10*q*max(0,u),max(0,y),z
    for nm,off,m in(('Casco',0,ca),('CascoD',.06,bo)):
        v=[]
        for j in range(J):
            for i in range(K):
                u=-1+2*i/(K-1); x,y,z=sec(u,j/(J-1),off); v.append((x,-y,z+(.05 if off else 0)))
        for j in range(J):
            for i in range(K): x,y,z=v[j*K+i]; v.append((x,-y,z))
        F=[q for q in rejilla(K,J,False)]; F2=[tuple(J*K+i for i in q[::-1]) for q in F]; F=F if not off else [q[::-1] for q in F]; F2=F2 if not off else [q[::-1] for q in F2]; malla(nm,v,F+F2,m,g)
    for s in(-1,1): tubo('Borda',[(lambda p:(p[0],s*max(0,p[1]-.035),p[2]+.045))(sec(u,1)) for u in 1-(1-np.linspace(0,1,30))**1.5*2],.065,ma,g,nu=14)
    y=sec(-1,1)[1]; bl('Popa',(-L+.02,0,.12),(.07,y*1.75,.86),ca,g,.02); bl('PisoB',(-.15,0,-.10),(2.6,.92,.05),ma,g,.01); bl('Banca',(-.95,0,.24),(.34,1.18,.06),ma,g,.015); return g

def barco_grande(loc,rz=0,e=3.2):
    """barco de noche, con caseta y luces encendidas"""
    g=barquito(loc,rz,e=e); bl_=pinta('CabB','#efe6d2',.6,.1,3); lz=mat('LuzB','#ffd27a',.5,em=14); ma=madera('MadF','#8a5a38')
    bl('Cab',(-.55,0,.62),(.95,.80,.95),bl_,g,.03); bl('CabT',(-.55,0,1.12),(1.12,.96,.07),pinta('CabTe','#2f5f78',.6),g,.02); bl('Cab2',(-.45,0,1.38),(.55,.56,.46),bl_,g,.03); bl('Cab2T',(-.45,0,1.63),(.68,.68,.05),pinta('CabTe','#2f5f78',.6),g,.02)
    for s in(-1,1):
        for x in(-.82,-.55,-.28): bl('Ven',(x,s*.41,.74),(.17,.02,.20),lz,g,.0)
        bl('Ven',(-.45,s*.29,1.42),(.34,.02,.18),lz,g,.0)
    [bl('Ven',(-.065,y,.76),(.02,.20,.20),lz,g,.0) for y in(-.2,.2)]; bl('Ven',(-.165,0,1.42),(.02,.34,.18),lz,g,.0)
    cil('Mas',(.55,0,1.15),.025,2.1,ma,g,nu=10); esfera('LuzM',(.55,0,2.24),.06,lz,g); tubo('Cab_',[(-.45,0,1.66),(.05,0,1.86),(.55,0,2.18),(1.2,0,1.35),(1.80,0,.80)],.008,ma,g,nu=5)
    for i,(x,z) in enumerate(((-.2,1.72),(.05,1.80),(.30,1.94),(.80,1.80),(1.10,1.42),(1.45,1.04))): esfera('LuzG',(x,0,z),.035,lz,g,nu=10,nv=7)
    punto((-.1,0,1.1),260,'#ffc46b',.3,g); punto((.55,0,2.4),160,'#ffd27a',.2,g); return g
