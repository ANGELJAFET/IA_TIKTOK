"""Los lugares: plaza (dos lados), cuarto de la abuela, cuesta de noche, cumbre con el espejo y el valle desde el aire."""
from motor_s import *
from espejo import cama
SL=(-.62,-.70,.42)      # de dónde le llega el sol a la ladera de enfrente
def halo(loc,r,c='#ffe2a0',fu=2.,mir=None,p=.0,n='Halo'):
    """resplandor redondo que mira a la cámara o a mir"""
    k=n+c
    if k not in lib._M:
        m=D.materials.new(k); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); g=Gm.__new__(Gm); g.t=nt; o=g.nd('ShaderNodeOutputMaterial'); tc=g.nd('ShaderNodeTexCoord').outputs['Object']; l=g.nd('ShaderNodeVectorMath',{0:tc},operation='LENGTH').outputs['Value']; q=g.ma('MAXIMUM',g.ma('SUBTRACT',1.,l),0.); q=g.ma('ADD',g.ma('MULTIPLY',g.ma('POWER',q,2.6),.55),g.ma('MULTIPLY',g.ma('POWER',q,12.),1.)); v=g.nd('ShaderNodeValue'); v.name='FU'; e=g.nd('ShaderNodeEmission',{0:c,1:g.ma('MULTIPLY',q,v.outputs[0])}); a=g.nd('ShaderNodeAddShader',{0:e.outputs[0],1:g.nd('ShaderNodeBsdfTransparent').outputs[0]}); nt.links.new(a.outputs[0],o.inputs[0]); lib._M[k]=m
    m=lib._M[k]; m.node_tree.nodes['FU'].outputs[0].default_value=fu; o=malla('Halo',[(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[(0,1,2,3)],m,None,None,False,loc,(0,0,0),r); d=(V(mir if mir else(0,-8,1.5))-V(loc)); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); o.visible_shadow=o.visible_diffuse=o.visible_glossy=False; return o,m.node_tree.nodes['FU'].outputs[0]
def guirnalda(a,b,n=11,cae=.7,e=5.):
    a,b=V(a),V(b); P=[a.lerp(b,u)-V((0,0,cae*4*u*(1-u))) for u in np.linspace(0,1,n+2)]; tubo('Cable',P,.012,mat('CabG','#20232e',.7),nr=30,nu=6); cs_=['#ffb640','#ff8a4a','#ffd97a']; [esfera('Foco',q-V((0,0,.075)),(.050,.050,.066),mat('FocG%d'%(i%3),cs_[i%3],.4,em=e),nu=14,nv=9) for i,q in enumerate(P[1:-1])]
def farola(x,y,e=30,z=0,luz=True):
    g=vac('Farola',(x,y,z)); n=mat('FarN','#1f2532',.45,metal=.6); cil('FaB',(0,0,.12),.13,.24,n,g); cil('FaP',(0,0,1.45),.045,2.6,n,g); loft('FaC',[(2.72,.10,.10,0),(2.80,.13,.13,0),(3.10,.19,.19,0),(3.14,.23,.23,0),(3.30,.05,.05,0)],n,g,6,tapa=True); loft('FaL',[(2.80,.115,.115,0),(3.09,.175,.175,0)],vela(7. if luz else .0) if luz else mat('VidF','#22304a',.12,coat=.6),g,6,tapa=False).scale=(1.02,1.02,1); esfera('FaN',(0,0,3.19),(.235,.235,.075),nieve_m(),g,nu=20,nv=9)
    if luz: punto((x,y,z+2.62),e,'#ffb45e',.10)
    return g
def cielo_dia(k=1.,rot=218,elev=13,fz=.072,tinte='#b4ccff'): RL.cielo(elev,rot,fz*k,-1.4,1.,2.,0.,'#ffffff',tinte=tinte)
CA=[('#a83226','#2f5a4a'),('#d49a34','#7a2f2a'),('#3f6d92','#f0e2c0'),('#e9e3d4','#a8443a'),('#5f7f55','#5a3524'),('#b5562e','#26456a')]
def plaza_n(som=True,z1=62.,luces=True,k=1.,det=True,soleado=0.,casas=True,abu=0.):
    """mirando a la ladera asoleada. z1: hasta dónde sube la sombra con esquinas. soleado: 0 sombra, 1 sol en todo"""
    O=type('P',(),{})(); cielo_dia(k); suelo_n(zp); O.hum=[]; lu=luces
    M=[(-5.3,5.2,20,4.2,3.6,2.5,0,1),(5.4,4.6,-20,4.4,3.6,2.4,1,2),(-6.4,-.9,62,3.8,3.4,2.3,2,3),(6.6,-1.4,-62,4.0,3.4,2.4,4,4),(-4.3,12.4,10,4.0,3.4,2.5,3,5),(4.6,11.6,-9,4.0,3.4,2.6,5,6),(9.6,10,-24,4,3.4,2.5,2,7),(-9.8,11,22,4,3.4,2.5,1,8)]
    for i,(x,y,rz,w,d,h,c,s) in enumerate(M): g=casan(x,y,rz,w,d,h,CA[c][0],pt=CA[c][1],sem=s,luz=lu,det=det and i<4,abre=abu if i==0 else 0); O.hum.append(humo(g,8,i)); O.__dict__.setdefault('ca',[]).append(g)
    O.ig=iglesia(-1.3,19,0,e=.92,luz=lu)
    for i,(x,y,h) in enumerate(((-8.4,7.5,6.5),(8.6,6.8,7.),(-2.9,17,5.),(3.6,17.5,6.6),(7.6,15.5,7.5),(-7.6,16.5,8.),(1.9,24,8.),(5.2,24,9.),(-5.4,25,9.),(-11,4,7),(11.5,3,7.5),(-3.4,30,9),(2.2,31,10),(9,27,10),(-10,27,10))): abeto(x,y,0,h,i,i*1.3)
    r=random.Random(8); [abeto(r.uniform(-46,46),r.uniform(36,74),0,r.uniform(7,12),i,i) for i in range(64)]
    guirnalda((-3.5,2.9,3.6),(3.6,2.5,3.5),13,.55); guirnalda((-3.4,8.6,4.2),(3.4,8.3,4.2),12,.6); farola(-3.05,1.7,24 if lu else 0,luz=lu); farola(3.25,6.8,24 if lu else 0,luz=lu)
    O.mo=Monte(lambda X,Y: pared(X,Y),luz=SL,som=(-46,58,z1) if som else None,e=3.1); return O
def panel_m(n='EspF',atras=False):
    def f():
        g=Gm(n); P=g.nd('ShaderNodeTexCoord').outputs['Object']; a=g.ru(g.esc(P,(1,1,.25)),.5,5); c=g.mz(g.rg(a,.3,.7),'#3a4f7e','#7d95c4'); return g.fin(c,g.rg(g.ru(P,3,6),.3,.7,.10,.30),None,.75).m
    return wm(n,f)
def espejo_lejos(x=0,y=150,z=53,w=46,h=54,abre=1.,e=.64):
    """el espejo en la muesca, visto desde el pueblo"""
    g=vac('EspL',(x,y,z)); g.scale=(e,)*3; o=mat('MarE','#5a4a3a',.7); bl('ElP',(0,0,h/2),(w,1.6,h),panel_m(),g,.2); [bl('ElM',(s*w/2,-.6,h/2),(2.4,3,h+2.4),o,g,.3) for s in(-1,1)]; [bl('ElM',(0,-.6,q),(w+2.4,3,2.4),o,g,.3) for q in(0,h)]; [bl('ElT',(s*w/6,-.9,h/2),(.7,1.2,h),o,g,.1) for s in(-1,1)]; [bl('ElT',(0,-.9,h*q),(w,1.2,.7),o,g,.1) for q in(1/3,2/3)]
    m=mat('HoyL','#fff0c4',.5,em=30); O=type('E',(),{})(); O.g=g; O.d=cil('ElH',(0,-1.8,h/2),4.6,.4,m,g,rot=(R(90),0,0),nu=40); toro('ElA',(0,-1.7,h/2),5.3,.8,mat('OroM','#eeb63c',.20,metal=1.),g,(R(90),0,0),nu=40,nv=8); O.c=V((x,y-2*e,z+h/2*e)); O.h1,O.f1=halo(O.c+V((0,-3,0)),24*e,'#ffe2a0',3.); O.r=rayo(O.c,(0,2,.0),4.6*e,2.3,'#ffdf9e',.20,'HazL',36); O.kr=[n for n in O.r.data.materials[0].node_tree.nodes if n.type=='MATH' and n.operation=='MULTIPLY'][0]
    def pon(k): O.d.scale=(max(.001,k),max(.001,k),1); O.f1.default_value=3.*k; O.kr.inputs[1].default_value=.20*k; O.r.hide_render=k<.01
    O.pon=pon; pon(abre); return O
def plaza_s(abre=1.,luces=True,k=1.,det=True,panel=True,casas=True):
    """mirando a la muesca con el espejo"""
    O=type('P',(),{})(); RL.cielo(10,4,.10*k,-1.4,1.,2.,0.,'#ffffff',tinte='#cfe0ff'); suelo_n(zp); O.hum=[]
    M=[(-5.6,4.8,22,4.2,3.6,2.5,4,2),(5.6,5.2,-20,4.2,3.6,2.5,0,1),(-6.6,-1.2,62,3.8,3.4,2.3,5,3),(6.7,-1.,-62,4.0,3.4,2.4,2,4),(-6.6,12.4,14,4.0,3.4,2.5,1,5),(6.4,12.6,-14,4.0,3.4,2.6,3,6),(-10,18,20,4,3.4,2.5,0,7),(10,19,-20,4,3.4,2.5,4,8)]
    for i,(x,y,rz,w,d,h,c,s) in enumerate(M if casas else M[4:]): O.hum.append(humo(casan(x,y,rz,w,d,h,CA[c][0],pt=CA[c][1],sem=s,luz=luces,det=det and i<4),8,i))
    for i,(x,y,h) in enumerate(((-8.8,8,6.5),(8.8,8.4,7.),(-4.6,19,6.),(4.7,20,6.6),(8,16,7.5),(-8.6,15.5,7.),(-3.2,27,8.),(3.4,28,9.),(-7,25,9.),(7,26,9))): abeto(x,y,0,h,i,i*1.3)
    r=random.Random(5); [abeto(r.choice((-1,1))*r.uniform(5,46),r.uniform(34,74),0,r.uniform(7,12),i,i) for i in range(60)]
    if luces: guirnalda((-3.7,2.6,3.5),(3.7,2.9,3.6),13,.55); farola(3.1,2.2,24); farola(-3.4,7.4,24)
    O.mo=Monte(lambda X,Y: pared(X,Y,60,210,5,(0,34,52),250),y0=48,y1=560,luz=(.1,.9,.32),e=.9,bc='#b5c6e4'); O.es=espejo_lejos(abre=abre) if panel else None; O.sol,O.fs=halo((0,520,150),330,'#ffe9bd',.55,n='HaloS'); return O
# ---------- cuarto
def cuarto_a(noche=True):
    X,Y0,Y1,H=1.75,-4.2,1.55,2.7; tm=tabla('#6f8fae',.1); L=Lote(); n=18; ma=pinta('MarcC','#f1ead9',.7,.05); g=vac('CuA'); mundo('#5a6ca6',.55)
    for i in range(n): L.caja((-X+(i+.5)*2*X/n,Y1+.03,H/2),(2*X/n-.008,.06,H))
    for i in range(30): [L.caja((s*(X+.03),Y0+(i+.5)*(Y1-Y0)/30,H/2),(.06,(Y1-Y0)/30-.008,H)) for s in(-1,1)]
    L.sale('TaC',tm,.004); bl('PiA',(0,(Y0+Y1)/2,-.05),(2*X+.3,Y1-Y0+.3,.1),AMAD('PisA','#6b4528','#9c6c42'),g,0); bl('TeA',(0,(Y0+Y1)/2,H+.05),(2*X+.3,Y1-Y0+.3,.1),AMAD('TecA','#5a3c26','#80583a'),g,0); [bl('RoA',(0,Y1-.03,.09),(2*X,.05,.18),ma,g,.01),bl('RoB',(0,Y1-.03,H-.08),(2*X,.07,.12),ma,g,.01)]
    v=vent(g,.98,Y1-.035,1.12,.86,.98,ma,False); hi=mat('Escar','#eaf3ff',.7); [esfera('Es',(.98+a*.40,Y1-.055,1.14+b*.90),(.17,.02,.13),hi,g,nu=16,nv=9) for a in(-1,1) for b in(0,1)]; bl('Alfo',(.95,-1.1,.012),(1.2,1.5,.022),mat('AlfT','#fff',.98,img=T+'aguayo.png',esc=(1.1,1.1),bump=.6,bumpe=50),g,.008)
    q=vac('Mesi',(1.22,.62,0),g); bl('MeT',(0,0,.62),(.56,.50,.05),madera('MadE','#c08548'),q,.015); [bl('MeP',(a*.22,b*.19,.30),(.05,.05,.60),madera('MadE','#c08548'),q,.01) for a in(-1,1) for b in(-1,1)]; loft('Lam',[(0,.075,.075,0),(.02,.08,.08,0),(.06,.05,.05,0),(.20,.035,.035,0)],mat('Laton','#d9a441',.3,metal=.9),q,24,loc=(0,0,.645)); loft('LamP',[(.0,.175,.175,0),(.20,.10,.10,0)],mat('LamPa','#ffcf86',.7,em=3.2),q,30,tapa=False,loc=(0,0,.86)); punto((1.22,.62,1.10),26,'#ffb566',.10); area((-.6,-3.2,2.4),(-.2,.6,.8),46,1.6,'#a9bdf2'); punto((-1.2,-2.6,2.1),22,'#ffc68a',.3); return g
def AMAD(n,a,b): 
    import antigua; return antigua.mad(n,a,b,.4)
COB=['#c8443a','#e0a73a','#2f8f86','#7a5a9a','#d9729a','#4f7fb5','#e8dcc0','#c96a35','#5f8f55','#a83a5f','#3f5f9a','#f0c65a']
def cobija(i,p,w=.98,d=1.05,h=.105):
    """cobija doblada, blanda"""
    c=COB[i%12]; g=vac('Cob%d'%i,(0,0,0),p); r=random.Random(i); m=mat('CoM'+c,c,.96,bump=.8,bumpe=46) if i%3 else tela('CoT%d'%(i%2),['rayas2.png','cuadros.png'][i%2],(1.6,1.6)); w*=r.uniform(.94,1.05); d*=r.uniform(.94,1.04)
    superel('CoS',(0,0,h/2),(w/2,d/2,h*.50),m,g,4.2,nu=56,nv=18,f=lambda q:np.array([q[0],q[1],q[2]+.10*sn(q[0]*5+i)*.5])); return g
# ---------- cumbre
HP,WP,HZ,RH=15.,17.,7.,1.55      # alto y ancho del espejo, altura y radio del hoyo
def suelo_c(X,Y):
    X=np.asarray(X,float); Y=np.asarray(Y,float); a=np.abs(X); m=np.clip((a-10.4)/16,0,1); z=.10*(fbm(X,Y,.5,2,4)-.5)*np.clip((np.hypot(X,Y)-2)/8,.15,1.6)+ (m**1.25)*(22+20*fbm(X,Y,.11,6,6,.58,True))+3.4*np.clip((a-10.2)/2.2,0,1)*fbm(X,Y,.55,4,5,.55,True); q=np.clip((np.abs(Y)-15)/40,0,1); return z-q*q*46*(1-.55*m)
def nieve_roca():
    def f():
        g=Gm('NieveC'); P=g.P; nz=g.eje(g.nd('ShaderNodeNewGeometry').outputs['Normal'],2); a=g.ru(P,.45,6,.6); c=g.mz(g.rg(a,.32,.68),'#dfe7f4','#fbfcff'); f_=g.ru(P,9,7,.68); r=g.ru(g.esc(P,(1,1,1.9)),.55,9,.7); r2=g.ru(P,3.2,8,.72); k=g.rg(g.ma('ADD',nz,g.ma('MULTIPLY',g.ma('SUBTRACT',r,.5),.9)),.74,.60); ro=g.mz(g.rg(r2,.3,.7),'#4a4744','#8d8780'); ro=g.mz(g.rg(r,.58,.72,0,.6),ro,'#6b5d50'); h=g.ma('ADD',g.ma('MULTIPLY',f_,.5),g.ma('MULTIPLY',g.ma('MULTIPLY',k,r2),7.)); g.fin(g.mz(k,c,ro),.88,g.bu(h,.7,.06),Specular_IOR_Level=.3); return g.bruma(1200,'#c9c6da',.75).m
    return wm('NieveC',f)
def nube_mar(y=1,sem=1,z=-26):
    """mar de nubes del otro lado"""
    X,Y=np.meshgrid(np.linspace(-900,900,300),np.linspace(60,1500,220)); Z=z+34*fbm(X,Y,.012,sem,5,.5,True)*np.clip((Y-60)/120,.2,1)-10; g=Gm('NubM'); g.fin('#f3e6dc',1.,g.bu(g.ru(g.P,.05,6),.6,5.)); g.b.inputs['Emission Color'].default_value=lin('#ffd9b0'); g.b.inputs['Emission Strength'].default_value=.16; g.bruma(900,'#ffd9ae',1.0); return malla('NubMar',np.stack([X,y*Y,Z],2).reshape(-1,3),rejilla(300,220,False) if y>0 else [q[::-1] for q in rejilla(300,220,False)],g.m)
def panel(tapa=0.,ang=90.):
    """el espejo de cerca. Cara al pueblo: -Y. Atrás: vigas, tapa con manivela y EL tornillo. ang: 90 parado, 0 acostado hacia el pueblo"""
    O=type('E',(),{})(); g=vac('Espejo',(0,0,.02)); O.g=g; th=.34; mf=panel_m(); t1=AMAD('TabE','#7a5a3c','#a8835a'); v1=AMAD('VigE','#5a3f2a','#86623f'); hi=mat('HieE','#3a3f48',.45,metal=.8); oro=mat('OroM','#eeb63c',.20,metal=1.)
    # tabla con hoyo de verdad: anillo a rectángulo
    K=96; pts=[]; 
    for i in range(K):
        a=tau*i/K; c,s=cs(a),sn(a); k=min(WP/2/max(1e-6,abs(c)),(HP-HZ if s>0 else HZ)/max(1e-6,abs(s))); pts.append((RH*c,RH*s,k*c,k*s))
    cor=[math.atan2(HP-HZ,WP/2),math.pi-math.atan2(HP-HZ,WP/2),math.pi+math.atan2(HZ,WP/2),tau-math.atan2(HZ,WP/2)]
    for a in cor: i=round(a/tau*K)%K; q=pts[i]; pts[i]=(q[0],q[1],WP/2*(1 if cs(a)>0 else -1),(HP-HZ) if sn(a)>0 else -HZ)
    def cara(y,m,n,inv): v=[(a,y,HZ+b) for a,b,_,_ in pts]+[(c,y,HZ+d) for _,_,c,d in pts]; f=[(i,(i+1)%K,(i+1)%K+K,i+K) for i in range(K)]; return malla(n,v,[q[::-1] for q in f] if inv else f,m,g,None,False)
    cara(-th/2,mf,'EsF',True); cara(th/2,t1,'EsA',False)
    v=[(a,y,HZ+b) for y in(-th/2,th/2) for a,b,_,_ in pts]; malla('EsH',v,[(i,(i+1)%K,(i+1)%K+K,i+K) for i in range(K)],t1,g,None,False); v=[(c,y,HZ+d) for y in(-th/2,th/2) for _,_,c,d in pts]; malla('EsB',v,[(i+K,(i+1)%K+K,(i+1)%K,i) for i in range(K)],v1,g,None,False)
    toro('AroH',(0,-th/2-.02,HZ),RH+.10,.11,oro,g,(R(90),0,0),nu=64,nv=10); toro('AroH',(0,th/2+.02,HZ),RH+.10,.11,hi,g,(R(90),0,0),nu=64,nv=10)
    for s in(-1,1): bl('MarP',(s*(WP/2-.12),-th/2-.06,HP/2),(.30,.14,HP),oro,g,.03); bl('MarP',(0,-th/2-.06,HP/2+s*(HP/2-.15)),(WP-.5,.13,.28),oro,g,.03)
    for q in(-.27,.27): bl('Lis',(q*WP,-th/2-.035,HP/2),(.10,.07,HP-.6),hi,g,.01)
    for q in(.24,.76): bl('Lis',(0,-th/2-.030,HP*q),(WP-.6,.06,.10),hi,g,.01)
    # atrás: tablas, marco de vigas y dos diagonales que llegan al tornillo
    L=Lote(); [L.caja((-WP/2+(i+.5)*WP/34,th/2+.012,HP/2),(.03,.02,HP-.1)) for i in range(1,34) if abs(-WP/2+(i+.5)*WP/34)>RH+.25 ]; o=L.sale('Jun',mat('Neg','#14161c',.6)); o.parent=g
    for s in(-1,1): bl('VgV',(s*(WP/2-.30),th/2+.16,HP/2),(.42,.30,HP),v1,g,.03); bl('VgH',(0,th/2+.15,.32 if s<0 else HP-.30),(WP-1.0,.28,.42),v1,g,.03)
    TZ=.98; O.tz=TZ
    for s in(-1,1):
        a=V((s*(WP/2-.6),th/2+.30,HP-.7)); b=V((s*.16,th/2+.30,TZ+.12)); d=b-a; m_=(a+b)/2; bl('VgD',m_,(.36,.26,d.length),v1,g,.03,(0,math.atan2(d.x,d.z),0))
    cil('Pla',(0,th/2+.47,TZ),.44,.09,hi,g,rot=(R(90),0,0),nu=40); [esfera('Rem',(.36*cs(R(a)),th/2+.53,TZ+.36*sn(R(a))),.036,mat('Acero','#aab4bd',.3,metal=.9),g,nu=12,nv=8) for a in range(20,380,45)]
    t=vac('Torn',(0,th/2+.50,TZ),g); O.t=t; O.ty=th/2+.50; r=.27; sl=.032
    for s in(-1,1): # cabeza en dos mitades: la ranura queda abierta
        n=30; A=[(math.pi*i/n) for i in range(n+1)]; P2=[(s*sl+ s*max(0,r*sn(a)-sl) if False else s*max(sl,r*sn(a)),r*cs(a)) for a in A]; poly('ToC',P2 if s>0 else P2[::-1],.13,oro,t,(0,.065,0),b=.012)
    cil('ToF',(0,.012,0),r*.985,.03,mat('OroO','#8a5c14',.4,metal=1.),t,rot=(R(90),0,0),nu=40)
    # tapa que corre en un riel, cuerda y manivela con letrero
    bl('Rie',(1.75,th/2+.42,HZ+RH+.42),(7.4,.10,.12),hi,g,.02); O.tp=vac('Tapa',(0,th/2+.28,HZ),g); cil('TpD',(0,0,0),RH+.20,.12,AMAD('TapE','#8c3a2c','#b5563c'),O.tp,rot=(R(90),0,0),nu=56); [bl('TpB',(0,.09,q),(2*(RH-.1),.06,.16),hi,O.tp,.01) for q in(-.7,.7)]; [cil('TpR',(s*.8,.14,RH+.40),.13,.08,mat('Acero','#aab4bd',.3,metal=.9),O.tp,rot=(R(90),0,0),nu=22) for s in(-1,1)]; [bl('TpC',(s*.8,.085,RH+.10),(.09,.04,.62),hi,O.tp,.008) for s in(-1,1)]
    mx=3.3; tubo('Cue',[(mx,th/2+.60,HZ+RH+.42),(mx,th/2+.60,1.55)],.022,mat('Soga','#c9a46a',.9),g,nr=6,nu=7); cil('PolC',(mx,th/2+.60,HZ+RH+.42),.16,.09,hi,g,rot=(R(90),0,0),nu=24); bl('CjM',(mx,th/2+.55,1.25),(.50,.42,.66),pinta('ParR','#c8352c',.35,.06,3,.1),g,.04); O.ma=vac('Mani',(mx,th/2+.80,1.25),g); cil('MnE',(0,-.02,0),.05,.12,hi,O.ma,rot=(R(90),0,0)); bl('MnB',(0,.05,.13),(.05,.04,.32),hi,O.ma,.01); cil('MnP',(0,.13,.27),.035,.16,mat('Neg','#14161c',.6),O.ma,rot=(R(90),0,0))
    q=vac('LetE',(mx+.55,th/2+.50,2.42),g); q.rotation_euler[2]=math.pi; O.le=cartel_n(q,(0,0,0),(('SOL',1.35),('de don Viktor',.80)),1.95,1.05,tam=.33)
    def pon(tapa=0.,ang=90.,giro=0.): g.rotation_euler[0]=R(90-ang); O.tp.location[0]=RH*2.35*tapa; t.rotation_euler[1]=R(giro); O.ma.rotation_euler[1]=R(-tapa*620)
    O.pon=pon; pon(tapa,ang); return O
def cumbre(lado='atras',alba=1.,k=1.,tapa=1.,es=4.6,el=13.,rot=-14,fz=.13,mar_=True,otro=True,tin='#ffe2c8',hal=.9):
    """lado: hacia dónde mira la cámara. 'atras': el sol está en +Y y pega en la espalda del espejo"""
    RL.cielo(el,rot,fz*k,-1.4,1.,2.,es,'#ffcf8e',halo=hal if lado!='frente' else .5,tinte=tin); O=type('C',(),{})(); m=nieve_roca(); u=np.linspace(-1,1,420); g=np.sinh(u*4.6); g=g/g.max()*130; X,Y=np.meshgrid(g,g); malla('Suelo',np.stack([X,Y,suelo_c(X,Y)],2).reshape(-1,3),rejilla(420,420,False),m)
    O.p=panel(tapa); 
    if mar_ and lado!='frente': nube_mar(1); Monte(lambda A,B: pared(A,B,900,330,7,None,700)-60,x0=-2600,x1=2600,y0=860,y1=2300,nx=420,ny=160,Lb=2600,bc='#ffd3a6',fb=.95)
    if lado=='atras' or otro: pass
    return O
def suelo_cz(x,y): return float(suelo_c(np.float64(x),np.float64(y)))

G=RL.G
def cielo_noche():
    w=D.worlds.new('WN'); lib.S.world=w; w.use_nodes=True; t=w.node_tree; g=G.__new__(G); g.t=t; bg=next(x for x in t.nodes if x.type=='BACKGROUND'); d=g.nd('ShaderNodeTexCoord').outputs['Generated']; z=g.eje(d,2); col=g.mz(g.rg(z,.0,.75),'#3b4f9a','#0a1033')
    v=g.nd('ShaderNodeVectorMath',{0:d,1:V((.62,-.10,.78)).normalized()},operation='DOT_PRODUCT').outputs['Value']; n=g.ru(d,3.4,8,.62); ban=g.rg(g.ma('ADD',g.ma('ABSOLUTE',v),g.ma('MULTIPLY',g.ma('SUBTRACT',n,.5),-.42)),.34,.0); col=g.mz(g.ma('MULTIPLY',ban,.55),col,'#8f8fd0'); col=g.mz(g.ma('MULTIPLY',g.ma('MULTIPLY',ban,g.rg(g.ru(d,7,8,.7),.50,.70)),.7),col,'#e9cfe0')
    for sc,th,k in((95,.045,1.),(210,.055,.55),(48,.026,1.6)):
        vv=g.nd('ShaderNodeTexVoronoi',{'Vector':d,'Scale':sc}); e=g.rg(vv.outputs['Distance'],th*1.6,th*.4,0,k); e=g.ma('MULTIPLY',e,g.rg(g.eje(vv.outputs['Color'],0),.45,.95,0,2.2)); a=g.nd('ShaderNodeVectorMath',{0:lin('#fff2dc')[:3],3:e},operation='SCALE').outputs[0]; col=g.nd('ShaderNodeVectorMath',{0:col,1:a},operation='ADD').outputs[0]
    t.links.new(col,bg.inputs[0]); bg.inputs[1].default_value=.75

# ---------- la cuesta de noche
def suelo_q(X,Y):
    X=np.asarray(X,float); Y=np.asarray(Y,float); q=np.clip((Y-4.5)/40,0,1); return .18*X+.16*(fbm(X,Y,.35,3,4)-.5)*np.clip(np.abs(Y)/1.2,.15,1)-q*q*90+np.clip(-Y-2,0,9)*.10
def cuesta():
    cielo_noche(); sol((-.45,.55,-.60),1.7,'#a9bdff',1.2); m=nieve_m('NieveQ',None,Lb=600,bc='#1d2a5c'); u=np.linspace(-1,1,340); g=np.sinh(u*4.6); g=g/g.max()*70; X,Y=np.meshgrid(g,g); malla('Suelo',np.stack([X,Y,suelo_q(X,Y)],2).reshape(-1,3),rejilla(340,340,False),m)
    r=random.Random(4); [abeto(x,y,float(suelo_q(np.float64(x),np.float64(y))),h,i,i) for i,(x,y,h) in enumerate(((-3.4,3.2,4.2),(3.9,3.4,5.),(6.4,1.9,4.4),(-6.5,2.8,5.),(1.2,6.2,4.5),(-1.6,7.5,5.),(9.5,4,6)))]
    Monte(lambda A,B: pared(A,B,240,300,8,None,420)-90,x0=-700,x1=700,y0=200,y1=900,nx=300,ny=140,luz=(-.5,-.6,.6),e=.35,Lb=900,bc='#24336e',fb=.8,cs_='#9fb4ff'); L=Lote(); q=random.Random(9)
    for i in range(46): L.caja((q.gauss(-16,26),q.uniform(105,165),-86+q.uniform(0,3)),(1.5,.6,1.7))
    L.sale('LuV',mat('LuVm','#ffb04a',.5,em=16)); [halo((-20+16*i,120,-82),24,'#ffb45e',.16,n='HaP') for i in range(2)]
# ---------- el valle desde el aire
def suelo_v(X,Y):
    X=np.asarray(X,float); Y=np.asarray(Y,float); a=np.abs(X); lo=40*np.exp(-((Y-150)/38)**2)*(1+.0*X); si=np.clip((a-62)/120,0,1); fo=np.clip((-Y-92)/160,0,1); n=fbm(X,Y,.018,5,6,.55,True); return np.maximum(lo,0)+si**1.2*(120+70*n)*1.1+fo**1.1*(140+80*n)+1.2*fbm(X,Y,.10,3,4)*np.clip(a/20-.4,0,1)
def valle(tapa=1.):
    RL.cielo(20,0,.085,-1.4,1.,2.,7.0,'#ffcf8c',tinte='#a9c4ff'); O=type('V',(),{})(); m=Monte(lambda A,B: suelo_v(A*1.,B-420),x0=-560,x1=560,y0=150,y1=700,nx=560,ny=560,Lb=2600,bosque=0.); b=next(n for n in m.g.t.nodes if n.type=='BSDF_PRINCIPLED'); m.o.data.transform(Matrix.Translation((0,-420,0)))
    O.p=panel(tapa); g=vac('EsV',(0,150,39.6)); O.p.g.parent=g; g.scale=(2.1,)*3; r=random.Random(12); LL={}; LN=Lote(); LV=Lote(); PT=[]; TT=[]
    for i in range(34):
        for _ in range(60):
            x,y=r.uniform(-14.5,14.5),r.uniform(-49,30)
            if math.hypot(x,y+8)>7.5 and all(math.hypot(x-a,y-b)>5.6 for a,b in PT) and abs(x)>1.4: break
        else: continue
        PT.append((x,y)); rz=Matrix.Rotation(R(r.choice((0,90))+r.uniform(-14,14)),3,'Z'); w,d,h=r.uniform(2.7,3.4),r.uniform(3.2,4.2),2.0; c=CA[i%6][0]; L=LL.setdefault(c,Lote()); L.caja((x,y,h/2),(w,d,h),rz); a=len(L.v); L.v+=[V((x,y,h))+rz@V(q) for q in((-w/2,-d/2,0),(w/2,-d/2,0),(0,-d/2,w*.62),(-w/2,d/2,0),(w/2,d/2,0),(0,d/2,w*.62))]; L.f+=[(a,a+1,a+2),(a+3,a+5,a+4)]; b=len(LN.v); e=.35
        LN.v+=[V((x,y,h+.06))+rz@V(q) for q in((-w/2-e,-d/2-e,-e*1.2),(0,-d/2-e,w*.62),(w/2+e,-d/2-e,-e*1.2),(-w/2-e,d/2+e,-e*1.2),(0,d/2+e,w*.62),(w/2+e,d/2+e,-e*1.2),(0,-d/2-e,w*.62+.5),(0,d/2+e,w*.62+.5),(-w/2-e-.1,-d/2-e,-e*1.2+.35),(-w/2-e-.1,d/2+e,-e*1.2+.35),(w/2+e+.1,-d/2-e,-e*1.2+.35),(w/2+e+.1,d/2+e,-e*1.2+.35))]; LN.f+=[tuple(b+k for k in q) for q in((8,6,7,9),(6,10,11,7),(0,8,9,3),(2,5,11,10),(0,1,6,8),(1,2,10,6),(3,9,7,4),(4,7,11,5))]
        for s in(-1,1): [LV.caja(V((x,y,1.05))+rz@V((q*w*.26,s*d/2,0)),(.62,.06,.72),rz) for q in(-1,1)]; [LV.caja(V((x,y,1.05))+rz@V((s*w/2,q*d*.24,0)),(.06,.62,.72),rz) for q in(-1,1)]
    [L.sale('CsV',mat('Cv'+c,c,.8)) for c,L in LL.items()]; LN.sale('TeV',nieve_m()); LV.sale('VeV',vela(6.)); ig=iglesia(5.2,-22,0,e=.95)
    for i in range(520):
        x=r.uniform(-92,92); y=r.uniform(-120,128); 
        if abs(x)<18+r.uniform(0,7) and -58<y<100: continue
        abeto(x,y,float(suelo_v(np.float64(x),np.float64(y))),r.uniform(4,8),i,i)
    return O
