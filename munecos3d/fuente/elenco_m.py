"""Haru (y su versión de tela), la abuela, el hombre, don Goro y los muñecos. Miran a -Y."""
from pueblo_m import *
import json
def brazo_largo(g): pass
def tela_m(c,n=None,esc=150.,ro=.95):
    """tela de costal: trama visible"""
    def f():
        g=G('Tela'+c); o=obj(g); a=g.ru(o,4.,5); w=lambda k: g.ma('ABSOLUTE',g.ma('SINE',g.ma('MULTIPLY',g.eje(o,k),esc))); t=g.ma('MULTIPLY',g.ma('ADD',w(0),w(1)),w(2)); import colorsys; h,l,s=colorsys.rgb_to_hls(*lin(c)[:3]); q=lambda k_:colorsys.hls_to_rgb(h,min(.95,l*k_),s)+(1,)
        co=g.mz(g.rg(a,.3,.7),q(.86),q(1.10)); co=g.mz(g.rg(t,.1,1.3,0,.5),q(.62),co) if False else g.mz(g.rg(t,.0,.9,.30,0),co,q(.52)); return g.fin(co,ro,g.bu(t,.35,.004)).m
    return wm('Tela'+c,f)
HIL=lambda c='#8c2f26': mat('Hilo_'+c,c,.8,bump=.4,bumpe=90)
def puntadas(P,n,r,p,c='#8c2f26',lar=.022,nor=None,mov=None):
    """puntadas cruzadas a lo largo de P (puntos); nor: hacia afuera"""
    P=[V(q) for q in P]; O=[]
    for i in range(n):
        u=(i+.5)/n*(len(P)-1); k=min(int(u),len(P)-2); q=P[k].lerp(P[k+1],u-k); d=(P[k+1]-P[k]).normalized(); no=(V(nor(q)) if callable(nor) else V(nor or (0,-1,0))).normalized(); l=d.cross(no).normalized()*lar+d*lar*.25; O.append(tubo('Punt',[q-l-no*r*.6,q+no*r*.9,q+l-no*r*.6],r,HIL(c),p,nr=6,nu=6))
    return O
def en_cara(g,x,z,off=.0):
    """punto de la cara en (x,z) de la cabeza"""
    if not hasattr(g,'_bv'):
        o=next(q for q in g.cab.children if q.name.split('.')[0]=='Cab'); M=o.matrix_basis; g._bv=BVHTree.FromPolygons([tuple(M@q.co) for q in o.data.vertices],[tuple(q.vertices) for q in o.data.polygons])
    h=g._bv.ray_cast(V((x,-2,z)),V((0,1,0))); return V((x,h[0].y-off,z)) if h[0] else V((x,-.28,z))
def boton(p,loc,r,c,rz=0,hc='#2a1a16'):
    q=vac('Bot_',loc,p); q.rotation_euler[2]=rz; m=mat('Boton'+c,c,.25,coat=.9); cil('BtC',(0,0,0),r,.022,m,q,rot=(R(90),0,0),nu=26,bev=.008); toro('BtA',(0,-.012,0),r*.82,r*.14,m,q,(R(90),0,0),nu=26,nv=8); [tubo('BtH',[(-a*r*.30,-.012,-r*.30),(0,-.022,0),(a*r*.30,-.012,r*.30)],r*.085,HIL(hc),q,nu=6) for a in(-1,1)]; return q
def pelo_haru(g):
    Pe=g.Pe; superel('Cas',(0,.045,.385),(.372,.320,.325),Pe,g.cab,2.5,f=lambda q:np.array([q[0],q[1] if q[1]>-.25 else -.25+(q[1]+.25)*.25*(1 if q[2]<.45 else 1),max(q[2],-.42-.50*min(1,max(0,q[1]-.12)/.28))]))
    for x,a,z in((-.27,.0,.545),(-.17,-.02,.56),(-.06,.03,.515),(.06,-.02,.49),(.17,.03,.51),(.27,-.02,.50)): tubo('Fle',[(x*.60,-.02,.705),(x*.90,-.205,.655),(x*1.02+a*.4,-.292+.45*x*x,.565),(x*1.04+a,-.312+.60*x*x,z)],[.05,.072,.066,.006],Pe,g.cab,nr=16,nu=12)
    tubo('Rem',[(.02,.02,.69),(.05,.0,.80),(.12,-.02,.85),(.19,-.02,.82)],[.05,.036,.022,.004],Pe,g.cab,nr=14,nu=10); tubo('Rem',[(-.01,.04,.69),(-.02,.05,.79),(.02,.06,.86)],[.045,.028,.004],Pe,g.cab,nr=10,nu=10)
def bufanda(g,c='#c8322a',colas=True):
    bu=pinta('Buf'+c,c,.95,.12,9,.6); toro('Buf',(0,0,.462),.132,.055,bu,g.tor,nu=34,nv=12); g.bu=[]
    if colas: g.bu.append(Tubo('BufC',bu,g.tor,14,12,aplasta=.42)); g.bu[0].pon([(.03,-.150,.452),(.045,-.230,.425),(.050,-.268,.375),(.052,-.285,.310)],[.036,.046,.050,.052])
def haori(g,c,c2,largo=-.17,ab=1.):
    """chaqueta acolchada de la abuela: abierta en V, cuello oscuro, bolsillos"""
    m=pinta('Han'+c,c,.9,.10,5,.45); w=g.w; loft('Hao',[(largo,.300*w,.245*w,0),(largo+.03,.312*w,.256*w,0),(.05,.285*w,.236*w,0),(.25,.238*w,.200*w,0),(.40,.186*w,.158*w,0),(.445,.135*w,.125*w,0)],m,g.tor,40,uvk=(4,3),exp=.85); k=pinta('Vivo'+c2,c2,.85)
    [tubo('HaV',[(s*.115,-.125*w,.435),(s*.080,-.175*w,.33),(s*.030,-.214*w,.20),(s*.012,-.243*w,.04),(s*.012,-.262*w,largo+.01)],[.022,.030,.032,.032,.030],k,g.tor,nr=18,nu=8) for s in(-1,1)]; return m
def haru(de_tela=False,n='Haru',bufa=True):
    """niño de 9 años. de_tela: como es de verdad (trama, costuras, ojos de botón cosidos)"""
    pi='#edc39a'; g=Muneco(n,pi,'#241a18',pinta('CamH','#f3ead6',.9),pinta('Han#e8a92e','#e8a92e',.9,.10,5,.45),'#5a4632',.92,1.,pelo_haru); mh=haori(g,'#e8a92e','#3a4a6b'); sh=pinta('Short','#3f5276',.9,.12,4,.4)
    loft('Pant',[(-.120,.262,.216,0),(-.09,.275,.226,0),(-.02,.272,.224,0),(.02,.262,.216,0)],sh,g.tor,36,exp=.85); [setattr(t.o.data,'dummy',0) if False else t.o.data.materials.__setitem__(0,sh) for s,t,b in g.pi]
    # mangas anchas que tapan las manos
    g.puno=[(s,Tubo('Puño',mh,g.tor,6,18)) for s in(-1,1)]
    if bufa: bufanda(g)
    T=[]
    if de_tela:
        te=tela_m('#e9c79c')
        for o in [*g.cab.children,*g.tor.children]:
            if o.type=='MESH' and o.data.materials and o.data.materials[0]==g.P or o.name.startswith('Nar'): o.data.materials[0]=te
        # costura al centro de la frente a la barbilla por el lado y en las muñecas
        Q=[en_cara(g,.262-.02*abs(k),z,.002) for k,z in((1,.50),(.3,.42),(0,.34),(.3,.26),(1,.18),(2,.10))]; tubo('Cost',Q,.0045,HIL('#7a5a3a'),g.cab,nr=20,nu=6); puntadas(Q,8,.0052,g.cab,'#8c2f26',.020,lambda q:(.75,-.66,0))
        for s,o,pu in g.ojos: [tubo('OjC',[(-a*.017,-.020,-.017),(0,-.030,0),(a*.017,-.020,.017)],.0042,HIL('#c9b79a'),pu,nu=6) for a in(-1,1)]
        g.boca.o.data.materials[0]=HIL('#8c2f26')
    # la cicatriz: tres puntadas sobre la ceja derecha de él (x<0)
    A=[en_cara(g,-.170,.520,.006),en_cara(g,-.128,.425,.006)]; z=g.cej[0][1]
    g.cic=[tubo('Cic',[A[0],(A[0]+A[1])/2+V((0,-.004,0)),A[1]],.0050,HIL('#b5503c'),g.cab,nr=8,nu=6)]+puntadas(A,3,.0046,g.cab,'#9c3a2c',.023)
    g.cejas(.1,-.2); g.boc(.35); manos_h(g); return g
def manos_h(g,a=(-.185,-.30,.17),b=(.185,-.30,.17),fuera=False,ca=(-.7,.1,-.5),cb=(.7,.1,-.5)):
    """manos de Haru dentro de las mangas; fuera=True las enseña"""
    for (s,T),p,c in zip(g.puno,(a,b),(ca,cb)):
        g.mano(s,p,c); _,t,h,pu=[q for q in g.br if q[0]==s][0]; h.hide_render=pu.hide_render=not fuera; co=np.array([q.co for q in t.o.data.vertices]); w=15; C=co[:16*w].reshape(16,w,3)[:,:-1].mean(1); e=V(C[-1]); d=(V(C[-1])-V(C[-4])).normalized()
        k=.0 if fuera else .075; T.pon([V(C[-6]),V(C[-4]),e-d*.01,e+d*k,e+d*(k+.012)],[.074,.088,.100,.108,.085]) if not fuera else T.pon([V(C[-8]),V(C[-6]),V(C[-5]),V(C[-4])+d*.01,V(C[-4])+d*.02],[.074,.088,.100,.106,.088])
def recorta(g,k=.35,zc=-.03,ky=.86):
    """al sentarse, la ropa larga se recoge: sube el ruedo y no se mete en el asiento"""
    if getattr(g,'_rec',0): return
    g._rec=1
    for o in g.tor.children:
        if o.type=='MESH' and o.name.split('.')[0] in('Falda','DelA','AbF','Hao','HaV','Pant','Cuer','BtH'):
            for v in o.data.vertices:
                if v.co.z<zc: v.co.z=zc+(v.co.z-zc)*k; v.co.y*=1-(1-ky)*min(1,(zc-v.co.z)*12)
            o.data.update()
def sienta(g,zs,suelo=0.,ab=.12,ade=.36,cuelga=.17):
    """sentado de verdad: muslo sobre el asiento (altura zs) y pierna que baja; pies al suelo o colgando"""
    e=g.alto; recorta(g); g.root.location[2]=zs-.262*e; f=max((suelo+.006-g.root.location[2])/e,-cuelga); h=.36
    for s in(-1,1):
        _,t,b=[q for q in g.pi if q[0]==s][0]; x=s*max(ab,.10*g.w); t.pon([(s*.115*g.w,.02,h+.02),(x,-ade*.45,h),(x,-ade*.92,h-.012),(x,-ade-.03,h-.10),(x,-ade-.03,f+.13)],[.098,.096,.094,.090,.085]); b.location=(x,-ade-.065,f+.07); b.rotation_euler=(0,0,0)
def estira(g,zs,suelo,ab=.115,ade=.36):
    """sentado con las piernas estiradas (carretilla)"""
    recorta(g); e=g.alto; g.root.location[2]=zs-.262*e; f=(suelo-g.root.location[2])/e; [g.pie(s,(s*ab,-ade,f),0,0) for s in(-1,1)]
def pelo_abuela(g):
    superel('Pa',(0,.045,.375),(.368,.322,.325),g.Pe,g.cab,2.5,f=lambda q:np.array([q[0],q[1] if q[1]>-.45 else -.45,max(q[2],-.42)])); superel('Mo_',(0,.28,.68),(.165,.155,.140),g.Pe,g.cab,2.2); toro('MoL',(0,.225,.63),.095,.020,g.Pe,g.cab,(R(48),0,0)); tubo('Pal',[(-.24,.26,.73),(.24,.30,.71)],.012,mat('PalL','#a3352b',.3,coat=1),g.cab); esfera('PaE',(-.25,.26,.73),.026,mat('PalO','#d9a441',.3,metal=.8),g.cab,nu=14,nv=10)
    for s in(-1,1): tubo('PaF',[(s*.03,-.24,.655),(s*.17,-.262,.60),(s*.30,-.20,.48),(s*.345,-.09,.33)],[.030,.050,.050,.022],g.Pe,g.cab,nr=16,nu=12)
def abuela(n='Abuela'):
    g=Muneco(n,'#e3b48c','#c9c6c4',pinta('KimA','#6a5488',.9,.14,4,.4),None,'#6b5a4a',1.10,1.14,pelo_abuela,tela('FalA','flores.png',(1.4,1.2)))
    de=pinta('Delan','#f4efe2',.9,.05,4,.35); loft('DelA',[(-.215,.375,.335,-.012),(-.19,.392,.350,-.012),(.0,.322,.280,-.010),(.10,.300,.252,-.006),(.26,.246,.212,-.004),(.33,.232,.200,0)],de,g.tor,40,exp=.85)
    [tubo('DeT',[(s*.12,-.180,.33),(s*.145,-.12,.425),(s*.14,.03,.462),(s*.11,.17,.36)],.024,de,g.tor,nr=14,nu=8) for s in(-1,1)]; caja('DeB',(0,-.293,.03),(.21,.018,.13),pinta('DelanB','#e7dfcb',.9),g.tor,.010,(R(10),0,0)); toro('CuA',(0,0,.450),.135,.030,pinta('CuAm','#f1e9da',.9),g.tor,nu=30,nv=10)
    ar=mat('ArrA','#b98362',.7); [tubo('Arr',[en_cara(g,s*x0,z0,.001),en_cara(g,s*(x0+x1)/2,(z0+z1)/2-.006,.003),en_cara(g,s*x1,z1,.001)],.0040,ar,g.cab,nr=8,nu=6) for s in(-1,1) for x0,z0,x1,z1 in((.205,.375,.255,.400),(.208,.345,.262,.345),(.095,.215,.115,.150))]; [tubo('Arr',[en_cara(g,-.10,z,.001),en_cara(g,0,z+.010,.003),en_cara(g,.10,z,.001)],.0034,ar,g.cab,nr=8,nu=6) for z in(.545,)]
    g.cejas(.2,-.7); g.boc(.8); return g
def pelo_hombre(g): pelo_haru(g); [esfera('Pat',(s*.335,-.02,.25),(.045,.085,.10),g.Pe,g.cab,nu=16,nv=10) for s in(-1,1)]
def hombre(n='Hombre'):
    g=Muneco(n,'#e0ae84','#241a18',pinta('Abri','#36485e',.9,.12,4,.4),None,'#33261f',1.44,1.02,pelo_hombre,None,None,None,.95); m=pinta('Abri','#36485e'); loft('AbF',[(-.27,.300,.250,0),(-.25,.312,.260,0),(-.05,.278,.232,0),(.08,.262,.215,0)],m,g.tor,40,exp=.85); pa=pinta('PanH','#4a4440',.9,.1,4,.4)
    [t.o.data.materials.__setitem__(0,pa) for s,t,b in g.pi]; k=pinta('AbriC','#2a394b',.9); [tubo('Sol_',[(s*.10,-.10,.45),(s*.115,-.165,.36),(s*.055,-.205,.22),(s*.02,-.222,.12)],[.030,.042,.036,.012],k,g.tor,nr=14,nu=8) for s in(-1,1)]; [esfera('BtH',(.035,-.226-.012*i,.08-.10*i),(.017,.008,.017),mat('BotN','#1f1a18',.4),g.tor,nu=12,nv=8) for i in range(3)]; loft('CamI',[(.28,.09,.126,-.06),(.36,.085,.110,-.055),(.44,.08,.090,-.045)],pinta('CamB','#efe9dc',.9),g.tor,20)
    A=[en_cara(g,-.170,.520,.004),en_cara(g,-.128,.425,.004)]; tubo('Cic',[A[0],(A[0]+A[1])/2+V((0,-.003,0)),A[1]],[.004,.0095,.004],mat('CicH','#c46a58',.5,sss=.1),g.cab,nr=10,nu=6); [tubo('Cic',[(A[0].lerp(A[1],u))+V((-.014,.002,.004)),(A[0].lerp(A[1],u))+V((0,-.004,0)),(A[0].lerp(A[1],u))+V((.014,.002,-.004))],.0045,mat('CicH','#c46a58',.5,sss=.1),g.cab,nr=5,nu=6) for u in(.22,.5,.78)]
    g.cejas(.1,-.3); g.boc(.1); return g
def maleta(p=None,loc=(0,0,0),e=1.):
    g=vac('Male',loc,p); g.scale=(e,)*3; c=pinta('MalC','#8a5a36',.5,.15,4,.3); caja('MaC',(0,0,.0),(.20,.62,.44),c,g,.035); [caja('MaE',(s*.0,b*.25,a*.17),(.215,.10,.09),pinta('MalO','#5f3b24',.5),g,.02) for s in(1,) for a in(-1,1) for b in(-1,1)]; tubo('MaG',[(0,-.10,.22),(0,-.09,.285),(0,.09,.285),(0,.10,.22)],.018,pinta('MalO','#5f3b24',.5),g,nr=14,nu=8); [caja('MaH',(s*.105,b*.16,.10),(.012,.05,.06),mat('Laton','#d9a441',.3,metal=.9),g,.004) for s in(-1,1) for b in(-1,1)]; return g
def goro_pelo(g):
    pelo_corto(g); m=g.Pe
    for s in(-1,1): tubo('Big',[(s*.01,-.335,.232),(s*.08,-.345,.232),(s*.16,-.32,.205),(s*.205,-.285,.225)],[.024,.040,.030,.006],m,g.cab,nr=16,nu=10)
    v=pinta('GorV','#3f6a4c',.8,.1,5,.3); q=vac('Gorr',(0,.03,.50),g.cab); q.rotation_euler=(R(-5),0,0); loft('GoC',suaviza([(.0,.392,.350,0),(.06,.398,.355,0),(.16,.40,.36,0),(.24,.36,.32,0),(.27,.15,.13,0),(.272,.02,.02,0)],22),v,q,44); superel('GoV',(0,-.36,.015),(.27,.20,.022),pinta('GorO','#26402f',.5),q,2.4,(R(10),0,0)); loft('GoB',[(.005,.402,.360,0),(.055,.405,.362,0)],pinta('GorA','#e6c24a',.6),q,44,tapa=False)
def goro(n='Goro'):
    g=Muneco(n,'#d9a075','#5e5a58',pinta('UniG','#5f7f5c',.9,.10,4,.35),None,'#3a2f28',1.22,1.42,goro_pelo); w=1.42; pa=pinta('PanG','#7a6a4c',.9,.1,4,.35); loft('Pant',[(-.120,.262*w*.98,.222*w*.96,0),(-.07,.275*w,.232*w,0),(.03,.262*w,.216*w,0),(.05,.25*w,.205*w,0)],pa,g.tor,36,exp=.85); [t.o.data.materials.__setitem__(0,pa) for s,t,b in g.pi]
    loft('CinG',[(.035,.264*w,.218*w,0),(.045,.270*w,.224*w,0),(.085,.266*w,.220*w,0),(.095,.256*w,.21*w,0)],pinta('Cinto','#3a2a20',.5),g.tor,40,exp=.85); caja('HebG',(0,-.318,.065),(.09,.02,.06),mat('Laton','#d9a441',.3,metal=.9),g.tor,.008); [esfera('BtG',(0,-.303+.12*(z-.1)*1.2,z),(.017,.010,.017),mat('Laton','#d9a441',.3,metal=.9),g.tor,nu=12,nv=8) for z in(.15,.25,.34)]; toro('CuG',(0,0,.452),.165,.035,pinta('UniG2','#4c6849',.9),g.tor,nu=32,nv=10)
    for s,q in g.cej: q.scale=(1.4,1.5,2.0)
    g.cejas(-.2,.9); g.boc(-.6); return g
def libreta(p=None):
    g=vac('Libre',(0,0,0),p); caja('LiT',(0,0,0),(.27,.012,.36),mad_m('#a9794e',k=.4),g,.008); caja('LiP',(0,-.009,-.01),(.23,.006,.30),mat('LbW','#f6f1e4',.5),g,.002); [caja('LiL',(0,-.013,.10-.032*i),(.18,.002,.006),mat('LiR','#8a8f98',.8),g,0) for i in range(7)]; caja('LiC',(0,-.012,.165),(.11,.018,.035),mat('Laton','#d9a441',.3,metal=.9),g,.006); return g
# ---------- los muñecos del pueblo
PELM={'corto':pelo_corto,'mono':mono,'cola':cola,'fleco':fleco}
def pelo_lana(tipo,c):
    def f(g):
        g.Pe=mat('Lana'+c,c,.98,bump=1.,bumpe=42,ruido=.35); PELM[tipo](g); r=random.Random(len(c)+ord(c[2])); [tubo('Lan_',[(x*.8,-.10,.69),(x,-.27+.3*x*x,.60),(x*1.05,-.325+.6*x*x,.50+r.uniform(-.02,.02))],.022,g.Pe,g.cab,nr=8,nu=7) for x in np.linspace(-.24,.24,9)]
    return f
def sombre_paja(g): sombrero(g,.98,.56,-6)
def gorra(g,c='#3d4f78',c2='#26335a'): q=vac('Gorr',(0,.03,.50),g.cab); q.rotation_euler=(R(-5),0,0); loft('GoC',suaviza([(.0,.392,.350,0),(.10,.40,.357,0),(.19,.37,.33,0),(.235,.20,.18,0),(.24,.02,.02,0)],20),pinta('Gr'+c,c,.85,.08,5,.4),q,40); superel('GoV',(0,-.35,.012),(.25,.18,.020),pinta('Gr'+c2,c2,.7),q,2.4,(R(12),0,0))
def panuelo(g,c='#c8553f'):
    m=tela('PanM','puntos.png',(1.4,1.4)) if c=='p' else pinta('PanM'+c,c,.9,.1,5,.4); superel('PanC',(0,.05,.385),(.392,.350,.335),m,g.cab,2.5,f=lambda q:np.array([q[0],q[1] if q[1]>-.42 else -.42,max(q[2],-.55)])); [poly('PanN',[(0,0),(.05,-.02),(.09,-.15),(0,-.12)],.02,m,g.cab,(s*.02,-.30,.02),(0,R(-s*24),0),.006) for s in(-1,1)]
#            nombre  pelo      color      ropa      falda alto ancho  gorro
TIPO=[('corto','#4a3a30','#54709a',None,1.30,1.05,gorra),('mono','#8a8078','#b0584a','flores.png',1.12,1.12,None),('corto','#6b5a4c','#7a8a5a',None,1.26,1.12,sombre_paja),('cola','#3a2c26','#d08a3c','cuadros.png',1.16,1.0,None),('fleco','#5b4636','#6a8f9a',None,.90,.98,None),('mono','#a39a92','#7a6a94','rayas2.png',1.08,1.16,lambda g:panuelo(g,'#d9b04a')),('corto','#77695e','#a89468',None,1.32,1.18,None),('cola','#54402f','#c8697a',None,.86,.96,None)]
def munequito(k=0,n=None,feliz=.6,lib_=True):
    """muñeco de tela: costal, ojos de botón, boca cosida, pelo de lana"""
    pe,cp,cr,fa,al,an,so=TIPO[k%8]; pi=('#ead2ab','#e2c49a','#f0dcb8')[k%3]; g=Muneco((n or 'Mun')+'%d'%k,pi,cp,mat('RopM'+cr,cr,.95,bump=.5,bumpe=60,ruido=.22),None,('#6b5a48','#54483c')[k%2],al,an,pelo_lana(pe,cp),tela('FaM'+fa,fa,(1.4,1.4)) if fa else None,None,so); te=tela_m(pi)
    for o in [*g.cab.children,*g.tor.children]:
        if o.type=='MESH' and o.data.materials and o.data.materials[0]==g.P or o.name.startswith('Nar'): o.data.materials[0]=te
        if o.name.split('.')[0]=='Rub': o.scale=(o.scale[0]*1.15,o.scale[1]*1.05,o.scale[2]*1.3)
    for s,o,pu in g.ojos: [setattr(c,'hide_render',True) for c in o.children_recursive]; q=en_cara(g,s*.125,.345,.010); boton(g.cab,q,.052,('#2b2422','#3a2b52','#23384a')[k%3],s*R(14),'#d9c9a6')
    [setattr(c,'hide_render',True) for s,q in g.cej for c in q.children]; g.boca.o.hide_render=True; g.bint.hide_render=True; P=[en_cara(g,x,.185+feliz*.03*((x/.085)**2-.5)*2,.002) for x in np.linspace(-.085,.085,7)]; tubo('BocM',P,.0055,HIL('#8c2f26'),g.cab,nr=18,nu=6); puntadas(P,5,.0042,g.cab,'#8c2f26',.013)
    for s in(-1,1): toro('Muñ',(0,0,0),.001,.0004,HIL(),g.tor,nu=6,nv=4)
    g.mun=k; return g
def baja_(g,y=-.08): [g.mano(s,(s*(.40*g.w if g.w<1.3 else .56),y,.05)) for s in(-1,1)]
def regazo(g,y=-.30,z=.135): [g.mano(s,(s*.10*g.w,y*max(1,g.w*.95),z),(s,.1,-.5)) for s in(-1,1)]
def pon(g,x,y,z=0,rz=0,cab=None,oj=None,cej=None,bo=None,tor=None):
    g.root.location=(x,y,z); g.root.rotation_euler=(0,0,R(rz))
    if cab: g.cab.rotation_euler=tuple(R(q) for q in cab)
    if tor: g.tor.rotation_euler=tuple(R(q) for q in tor)
    if oj: g.mira(*oj)
    if cej: g.cejas(*cej)
    if bo: g.boc(*bo)
    return g
def llave(p,e,c='#ffdcb8',de=(-1.6,-3.2,1.9),tam=1.4): p=V(p); o=area(p+V(de),p,e,tam,c); o.visible_glossy=False; return o
def copia(g,x,y,z=0,rz=0,e=1.):
    """copia barata (comparte mallas) de un muñeco ya puesto en pose"""
    bpy.context.view_layer.update(); B=g.root.matrix_world.inverted(); q=vac('Cop',(x,y,z)); q.rotation_euler[2]=R(rz); q.scale=(e,)*3
    for o in g.root.children_recursive:
        if o.type in('MESH','FONT') and not o.hide_render: c=o.copy(); lib.S.collection.objects.link(c); c.parent=q; c.matrix_parent_inverse=Matrix.Identity(4); c.matrix_basis=Matrix.Scale(g.alto,4)@B@o.matrix_world
    return q
