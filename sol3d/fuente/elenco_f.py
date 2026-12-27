"""Marina, su abuelo Simón y su mamá. Miran a -Y."""
from gente import *
from render import *
from espejo import Muneco as _M, camina as camina_   # trae párpados y manos que no entran al cuerpo
def capa_(g,c,cap=True,largo=-.215,bot='#f3ead8'):
    """impermeable: cuerpo acampanado, cuello, botones y capucha caída en la espalda"""
    m=g.tm; w=g.w
    loft('Falda',suaviza([(largo-.03,.345*w,.315*w,0),(largo,.375*w,.342*w,0),(largo+.03,.372*w,.338*w,0),(-.05,.305*w,.262*w,0),(.10,.262*w,.222*w,0),(.30,.216*w,.182*w,0),(.42,.176*w,.152*w,0),(.455,.12,.12,0)],34),m,g.tor,44,uvk=(4,3),exp=.92)
    os_=pinta('Costu'+c,c,.6,.3,3,.2); tubo('Vira',[(0,-.352*w,largo+.02),(0,-.275*w,-.04),(0,-.232*w,.10),(0,-.192*w,.30),(0,-.158*w,.42)],[.014]*5,os_,g.tor,nr=24)
    bo=mat('Boton'+bot,bot,.35,coat=.5)
    for z,y in((-.10,-.300),(.04,-.254),(.18,-.226),(.31,-.196)): esfera('Btn',(.055,y*w-.006,z),(.026,.014,.026),bo,g.tor,(R(12),0,0),nu=18,nv=10)
    toro('Cuello',(0,.005,.458),.150,.036,m,g.tor,(R(-4),0,0),nu=40,nv=12)
    if cap: superel('Capu',(0,.225,.360),(.225,.115,.125),m,g.tor,2.3,(R(-20),0,0)); superel('CapuI',(0,.212,.455),(.155,.070,.050),mat('CapuD'+c,c,.9),g.tor,2.2,(R(-20),0,0))
    for s in(-1,1): bl('Bols',(s*.190*w,-.232*w,-.075),(.13,.030,.045),m,g.tor,.014,(R(16),0,s*R(36))); 
def pelo_marina(g):
    """melena corta y rizada a la altura de la quijada, con una conchita"""
    Pe=g.Pe; superel('Cas',(0,.050,.375),(.378,.322,.330),Pe,g.cab,2.5,f=lambda q:np.array([q[0],q[1] if q[1]>-.25 else -.25+(q[1]+.25)*.25*(1 if q[2]<.45 else 1),max(q[2],-.80)]))
    for x,z,r,a in((-.245,.505,.105,-18),(-.115,.562,.108,-8),(.025,.575,.108,4),(.155,.548,.104,12),(.265,.480,.092,22)): esfera('Fle',(x,-.245+.65*x*x,z),(r,.078,.078),Pe,g.cab,(R(-20),R(a+8),0),nu=22,nv=14)
    for x,y,z,r in((-.20,-.10,.605,.115),(-.07,-.13,.645,.115),(.07,-.13,.648,.115),(.20,-.10,.605,.115),(-.13,.03,.668,.12),(.13,.03,.668,.12),(0,.02,.69,.12),(-.30,-.10,.50,.095),(.30,-.10,.50,.095)): esfera('Fle',(x,y,z),(r,r*.95,r*.78),Pe,g.cab,nu=22,nv=14)
    r=random.Random(4)
    for k,(z,n,rr,R0) in enumerate([(.36,9,.098,1.02),(.245,9,.102,1.05),(.160,8,.086,1.0)]):   # rizos alrededor, dejan libre la cara
        for i in range(n):
            a=R(-20+220*(i+.5*(k%2))/(n-1 if k!=1 else n)); 
            if a>R(200): continue
            esfera('Riz',(.372*R0*cs(a),.045+.335*R0*sn(a),z+r.uniform(-.012,.012)),(rr,rr,rr*.86),Pe,g.cab,nu=20,nv=13)
def concha(p,loc,e,c='#f7b9a0',rot=(0,0,0)):
    g=vac('Concha',loc,p); g.rotation_euler=rot; g.scale=(e,)*3; m=mat('ConchaM'+c,c,.35,coat=.6); m2=mat('ConchaB','#fff3e6',.4,coat=.5)
    for i in range(7): a=R(-54+18*i); tubo('Cg',[(0,0,-.40),(sn(a)*.5,-.10,cs(a)*.5-.12),(sn(a)*.86,-.03,cs(a)*.86-.10)],[.05,.15,.115],m if i%2 else m2,g,nr=12,nu=12)
    esfera('Cb',(0,0,-.42),(.16,.10,.10),m2,g,nu=16,nv=10); return g
def marina(peq=False):
    col=pinta('Imper','#f2b51d',.42,.10,2.2,.12); g=Muneco('Marina','#c78a60','#2a1a18',col,col,'#c9412f',1.0,1,pelo_marina); g.tm=col
    capa_(g,'#d99a12'); concha(g.cab,(.355,-.085,.500),.098,rot=(R(-6),R(24),R(62)))
    for q in(-1,1):   # pecas
        for x,z in((.165,.262),(.215,.275),(.190,.236)): esfera('Peca',(q*x,-.300+.42*max(0,x-.13),z),(.008,.004,.008),mat('Peca','#9a5a38',.7),g.cab,(0,0,q*R(30)),nu=10,nv=6)
    for s,t in((q[0],q[1]) for q in g.pi): t.o.data.materials[0]=pinta('PantM','#2f4668',.9)
    return g
def gorro_marino(g,c='#243a5a'):
    """gorro tejido con doblez"""
    m=mat('Tejido'+c,c,.95,bump=.9,bumpe=36); v=[];K=72;J=20
    for j in range(J):
        for i in range(K): a=tau*i/K; b=(.05+1.32*j/(J-1)); rr=1+.012*(1 if (i//2)%2 else -1); d=np.array([sn(b)*cs(a),sn(b)*sn(a),cs(b)]); q=d*(np.abs(d)**2.4).sum()**(-1/2.4); v.append((q[0]*.392*rr,q[1]*.352*rr,q[2]*.30))
    malla('Gor',v,[q[::-1] for q in rejilla(K,J)],m,g.cab,None,True,(0,.055,.425),(R(-8),0,0)); vv=[]
    for j in range(12):
        b=tau*j/11
        for i in range(K): a=tau*i/K; k=1+.014*(1 if (i//2)%2 else -1); d=np.array([cs(a),sn(a)]); q=d*(np.abs(d)**2.4).sum()**(-1/2.4); vv.append((q[0]*(.402+.022*cs(b))*k,q[1]*(.362+.022*cs(b))*k,.062*sn(b)))
    malla('Dob',vv,rejilla(K,12),m,g.cab,None,True,(0,.060,.505),(R(-8),0,0))
def barba_corta(g):
    m=pinta('BarbaS','#fffdf6',.95,.05,7,.7); r=random.Random(2); g.barS=m
    P=[]
    for k,(z,n,R0,rr) in enumerate([(.220,8,1.00,.078),(.140,9,.97,.086),(.072,7,.79,.084)]):
        for i in range(n):
            a=R(-180+180*i/(n-1)); 
            if k==0 and 40<math.degrees(-a)<140: continue
            P.append((.340*R0*cs(a),.310*R0*sn(a)-.012,z,rr))
    P+=[(-.10,-.275,.012,.080),(.10,-.275,.012,.080),(0,-.300,-.008,.090)]
    for x,y,z,rr in P: esfera('Bar',(x,y,z),(rr,rr*.86,rr),m,g.cab,nu=20,nv=13)
    for s in(-1,1): tubo('Big',[(s*.008,-.338,.232),(s*.085,-.345,.222),(s*.165,-.318,.196),(s*.205,-.290,.205)],[.030,.044,.034,.010],m,g.cab,nu=12)
    for s,q in g.cej: q.scale=(1.35,1.5,1.9); [setattr(c.data.materials,'__len__',None) if False else c.data.materials.__setitem__(0,m) for c in q.children]
    superel('Ca',(0,.090,.340),(.358,.288,.285),m,g.cab,2.5,f=lambda q:np.array([q[0],max(q[1],-.3),max(q[2],-.86)]))
def simon():
    su=mat('Sueter','#e9dcc0',.95,bump=1.0,bumpe=30); g=Muneco('Simon','#b9805a','#f1eee6',su,su,'#4a352a',1.22,1.10,barba_corta); g.tm=su; gorro_marino(g)
    toro('CueT',(0,.005,.455),.150,.050,su,g.tor,nu=40,nv=12); pa=pinta('PantS','#3b4a52',.9,.14,3)
    loft('Pant',[(-.115,.27,.22,0),(-.055,.300,.246,0),(.05,.292,.239,0),(.08,.27,.22,0)],pa,g.tor,36,exp=.85)
    for i,t in((q[0],q[1]) for q in g.pi): t.o.data.materials[0]=pa
    # trenzado del suéter
    for x in(-.10,0,.10):
        for q in(0,math.pi): tubo('Tren',[(x+.020*sn(z*30+q),-(.238-.128*max(0,z-.05)-.25*max(0,z-.30))*1.10+.006*cs(z*30+q)-.004+.35*x*x,z) for z in np.linspace(.09,.285,13)],[.013]*13,su,g.tor,nr=60,nu=8)
    return g
def pelo_mama(g):
    """recogido en un moño alto, con raya al lado, un mechón cano y dos mechones sueltos"""
    Pe=g.Pe; Ca=pinta('Cano','#b9b0ab',.6,.15,6,.5)
    superel('Cas',(0,.060,.375),(.366,.318,.322),Pe,g.cab,2.4,f=lambda q:np.array([q[0],q[1] if q[1]>-.30 else -.30+(q[1]+.30)*.20*(1 if q[2]<.55 else 1),max(q[2],-.70)]))
    for k,(x0,x1,y,z,r) in enumerate([(-.10,.27,-.225,.585,.070),(-.10,.33,-.15,.615,.075),(-.10,-.30,-.215,.575,.066),(-.10,-.33,-.14,.605,.072)]):   # peinado hacia los lados desde la raya
        tubo('Pn',[(x0,y+.03,z+.062),((x0*.55+x1*.45),y-.012,z+.030),(x1*.93,y+.03,z-.085),(x1*1.04,y+.12,z-.200)],[.030,r,r*.95,.030],Ca if k==0 else Pe,g.cab,nr=20,nu=14)
    esfera('Mono',(.02,.205,.735),(.150,.142,.128),Pe,g.cab,nu=28,nv=18); toro('MoL',(.02,.180,.655),.105,.026,pinta('LazoMa','#f2c14e',.6),g.cab,(R(-20),0,0),nu=30,nv=8)
    for a in range(5): b=R(72*a+10); tubo('Mv',[(.02+.10*cs(b),.205+.10*sn(b),.66),(.02+.165*cs(b+.5),.205+.155*sn(b+.5),.735),(.02+.09*cs(b+1.1),.205+.09*sn(b+1.1),.835)],[.022,.036,.018],Pe,g.cab,nu=10)
    for s in(-1,1): tubo('Suel',[(s*.345,-.085,.44),(s*.392,-.105,.31),(s*.405,-.090,.17),(s*.392,-.105,.07)],[.026,.034,.026,.008],Pe,g.cab,nu=10)
def mama():
    col=pinta('ImperT','#2c7f86',.42,.10,2.2,.12); g=Muneco('Mama','#c78a60','#2a1a18',col,col,'#5b3a2c',1.36,.94,pelo_mama,ojo=.90); g.tm=col; capa_(g,'#1f6268',cap=False,largo=-.235,bot='#f2c14e')
    g.cad.location[2]=.53; g.cab.scale=(.775,.80,.835); g.z0=.53   # piernas largas y cabeza de adulta
    [g.pie(s,(s*.115,0,0)) for s in(-1,1)]
    for q in g.cab.children:
        if q.name.startswith('Rub'): q.scale=(.040,.016,.022)
    au=mat('Arete','#f2c14e',.25,metal=.9)
    for s in(-1,1): esfera('Are',(s*.392,-.005,.205),(.020,.020,.028),au,g.cab,nu=14,nv=10)
    g.boca.o.data.materials[0]=mat('LabioM','#a8423f',.4,coat=.3)
    pe=mat('Pesta','#1c1214',.5)
    for s,o,pu in g.ojos:
        for k in(0,1): tubo('Pes',[(s*(.036+.004*k),-.012,.045-.030*k),(s*(.062+.004*k),-.022,.060-.030*k)],[.007,.002],pe,o,nr=5,nu=6)
    for s,t in((q[0],q[1]) for q in g.pi): t.o.data.materials[0]=pinta('PantMa','#4a3b52',.9)
    toro('Bufa',(0,.005,.472),.128,.050,pinta('BufaM','#e8705c',.95,.14,8,.6),g.tor,nu=36,nv=12); return g
