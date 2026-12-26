"""Nico, su papá, el alcalde y los niños."""
from gente import *
def mechones(g,n=26,sem=4,largo=1.,capa=.40):
    """pelo revuelto: casco y mechones gruesos"""
    Pe=g.Pe; superel('Cas',(0,.05,.385),(.368,.32,.318),Pe,g.cab,2.5,f=lambda q:np.array([q[0],q[1] if q[1]>-.42 else -.42,max(q[2],-.42-.42*ss(-.05,.45,q[1]))])); r=random.Random(sem)
    F=[(-.27,-.20,.50,-40),(-.16,-.25,.555,-22),(-.05,-.27,.575,-8),(.06,-.27,.575,12),(.17,-.25,.55,26),(.27,-.20,.50,42)]
    for x,y,z,a in F: a=R(a); L=.17*largo; tubo('Mec',[(x*.75,y+.12,z+.07),(x,y-.02,z+.045),(x+sn(a)*L*.45,y-.055,z-.02),(x+sn(a)*L*.9,y-.04,z-.075)],[.075,.080,.060,.012],Pe,g.cab,nu=12,nr=18)
    for i in range(n):
        a=r.uniform(-.2,math.pi+.2); h=r.uniform(.35,.68); k=(1-((h-.385)/.33)**2)**.5 if abs(h-.385)<.32 else .2; p=V((cs(a)*.35*k,.05+sn(a)*.31*k,h)); d=V((cs(a),sn(a)*.9,.55+.9*(h-.4))).normalized(); q=V((r.uniform(-.5,.5),r.uniform(-.3,.5),r.uniform(-.5,.2))); L=.12*largo*r.uniform(.8,1.3)
        tubo('Mec',[p-d*.05,p+d*L*.35,p+d*L*.8+q*.04,p+d*L*1.1+q*.09],[.075,.070,.045,.008],Pe,g.cab,nu=10,nr=14)
def piedra_n(e=.1,p=None,loc=(0,0,0),sem=1,m=None):
    r=random.Random(sem); m=m or pinta('PieN%d'%(sem%3),['#8f8a84','#a59a8c','#77757c'][sem%3],.85,.22,6,.7); s=V((r.random()*9,r.random()*9,sem))
    import real as RL
    v=[];nu,nv=22,14
    for j in range(nv):
        a=math.pi*j/(nv-1)
        for i in range(nu): b=tau*i/nu; d=V((sn(a)*cs(b),sn(a)*sn(b),cs(a))); k=1+.30*RL.MN.noise(d*1.3+s)+.10*RL.MN.noise(d*3.4+s); v.append((d.x*k*1.1,d.y*k*.92,d.z*k*.75))
    o=malla('Piedra',v,[q[::-1] for q in rejilla(nu,nv)],m,p,None,True,loc,(r.uniform(-.4,.4),r.uniform(-.4,.4),r.uniform(0,6)),e); return o
def bolsa_n(g,s,m,lleno=1.,x=.150,z=.115,e=1.,sem=3,asoma=True,tapa=True):
    """bolsa cosida a la chumpa; lleno 0..1 cuánto pesa (se abomba hacia abajo)"""
    y=-.190*g.w*(1-(x*g.w/(.262*g.w))**2*.45); q=vac('Bolsa',(s*x*g.w,y,z),g.tor); q.rotation_euler=(R(-3),0,s*R(27)); q.scale=(e,)*3; b=.022+.060*lleno; h=.092+.020*lleno
    superel('BoM',(0,-b*.30,-.018*lleno),(.092,b,h),m,q,3.4,f=lambda d:np.array([d[0]*(1+.14*lleno*max(0,-d[2])),d[1]*(1+.55*lleno*max(0,-d[2]))*(1-.25*max(0,d[2])),d[2]]))
    zt=h-.018*lleno-.004; superel('BoB',(0,-b*.34,zt),(.100,b*.86+.006,.017),pinta('CreN','#f0dcae',.9,.1,4,.4) if asoma else m,q,3.)
    if lleno>.3 and asoma: [piedra_n(k,q,(xx,-b*.42+yy,zt+.022+zz),sem+i) for i,(k,xx,yy,zz) in enumerate([(.046,-.042,0,.0),(.042,.040,.004,.0),(.034,.0,-.004,.030)])]
    return q
def nico(lleno=1.,n='Nico'):
    ro=pinta('ChumN','#c8402f',.82,.16,4,.45); g=Muneco(n,'#d09468','#3a2318',ro,None,'#5a4636',1.,.98,lambda q:mechones(q)); cr=pinta('CreN','#f0dcae',.9,.1,4,.4); az=pinta('PanN','#35506e',.9,.16,4,.5)
    loft('Pant',[(-.115,.245,.200,0),(-.06,.272,.222,0),(.015,.268,.220,0),(.03,.24,.20,0)],az,g.tor,36,exp=.85)
    for s,t,_ in g.pi: t.o.data.materials[0]=az
    loft('Bast',[(.022,.262,.216,0),(.030,.276,.228,0),(.075,.272,.224,0),(.085,.255,.21,0)],cr,g.tor,36,exp=.85)
    tubo('Zip',[(0,-.218,.09),(0,-.205,.20),(0,-.178,.31),(0,-.145,.40)],.010,mat('ZipN','#d9c08a',.35,metal=.85),g.tor,nu=8); toro('CueN',(0,.0,.455),.118,.044,cr,g.tor,nu=32,nv=12,esc=(1.05,1,1))
    g.bol=[bolsa_n(g,s,pinta('BolN','#a93325',.85,.16,4,.45),lleno,sem=5+s) for s in(-1,1)]
    pe=mat('Peca','#a8653f',.7)
    for s in(-1,1): [esfera('Pec',(s*(.155+dx),-.291+.035*dx*8*.5,.268+dz),(.0085,.004,.0085),pe,g.cab,nu=8,nv=5) for dx,dz in((0,0),(.035,.012),(.018,-.022))]
    g.cejas(.2,-.5); g.boc(-.1); return g
def barba_papa(g):
    m=pinta('BarbaP','#6e4c36',.95,.26,9,.9); m2=pinta('BarbaP2','#8d6c50',.95,.2,9,.9); g.barba=vac('Bar',(0,0,0),g.cab); r=random.Random(4)
    superel('BarB',(0,-.125,.165),(.335,.215,.140),m,g.barba,2.5,f=lambda q:np.array([q[0]*(1-.25*max(0,-q[2])),q[1],q[2]]))
    for fila,(z0,y0,n,L0) in enumerate([(.05,-.285,8,.40),(.09,-.325,8,.32),(.13,-.345,7,.21)]):
        for i in range(n):
            x=(-1+2*i/(n-1))*(.165-.01*fila)+r.uniform(-.01,.01); k=1-(x/.36)**2; L=L0*(.55+.5*k)*r.uniform(.9,1.1); on=.022*sn(i*2.3+fila); y=y0+.75*x*x
            tubo('Hb',[(x*.96,y+.05,z0+.07),(x,y-.015,z0-.02),(x*.76+on*.6,y-.03,z0-.02-L*.45),(x*.52-on*.6,y-.01,z0-.02-L*.85),(x*.42+on,y-.03,z0-.02-L*1.08)],[.050,.056,.048,.032,.006],m2 if (i*3+fila)%4==1 else m,g.barba,nu=10,nr=20)
    for s in(-1,1): tubo('Big',[(s*.01,-.335,.232),(s*.09,-.350,.220),(s*.17,-.325,.185),(s*.24,-.27,.200)],[.03,.045,.038,.008],m2,g.cab,nu=10); esfera('Pat',(s*.325,-.05,.20),(.05,.12,.17),m,g.cab)
def papa(zapatos=(True,False),n='Papa',barba=True):
    """seis años en el cielo: barba larga, chaleco remendado, un solo zapato"""
    ca=pinta('CamP','#7fa3b8',.92,.16,4,.5); g=Muneco(n,'#c98a5e','#3a2318',ca,None,'#6b3d28',1.42,1.0,lambda q:mechones(q,34 if barba else 22,9,1.5 if barba else 1.),None,barba_papa if barba else bigote,None,.95); ch=pinta('ChalP','#6b5a3a',.95,.2,4,.6); pa=pinta('PanP','#4a4a5a',.92,.18,4,.6)
    loft('Pant',[(-.115,.252,.206,0),(-.06,.280,.228,0),(.06,.268,.222,0),(.075,.24,.20,0)],pa,g.tor,36,exp=.85)
    for s,t,b in g.pi:
        t.o.data.materials[0]=pa
        if not zapatos[0 if s<0 else 1]: b.data.materials[0]=pinta('MediaP','#e8dcc0',.95,.1,5,.6); b.scale=(.082,.120,.066); me=pinta('MedR','#c8402f',.95); toro('MeB',(0,.02,.95),.88,.16,me,b,esc=(1,.75,1.3)); esfera('Ded',(.25,-.86,.10),(.30,.24,.40),g.P,b,nu=14,nv=10)
    N=40; v=[]                                        # chaleco abierto
    for z,rx,ry in((.05,.292,.246),(.14,.272,.232),(.27,.236,.202),(.38,.200,.172),(.43,.165,.140)):
        for i in range(N+1): a=R(-90+30)+R(300)*i/N; v.append((rx*cs(a),ry*sn(a),z))
    o=malla('Chal',v,rejilla(N+1,5,False),ch,g.tor); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.022
    bl('Rem',(.215,-.155,.14),(.10,.018,.10),tela('RemP','cuadros.png',(3,3)),g.tor,.008,(R(8),0,R(52))); bl('Rem',(-.05,-.262,-.03),(.11,.02,.09),tela('RemF','flores.png',(3,3)),g.tor,.008,(0,R(10),0))
    bu=pinta('BufP','#e2a83a',.95,.14,8,.6); toro('Buf',(0,.02,.47),.135,.050,bu,g.tor,nu=32,nv=12); g.buf=Tubo('BufC',bu,g.tor,20,12,aplasta=.42); g.buf.pon([(.08,.13,.46),(.13,.235,.42),(.16,.285,.28),(.17,.30,.10)],[.045,.058,.066,.070]); g.cejas(.6,-.7); g.boc(.8,.3); return g
def zapato_papa(p=None,e=1.):
    """el zapato que cae del cielo"""
    g=vac('ZapP',(0,0,0),p); g.scale=(e,)*3; c=pinta('Bota#6b3d28','#6b3d28',.5,.2,4,.5); sue=pinta('SueZ','#2e211b',.85); superel('Zp',(0,-.05,.085),(.105,.190,.085),c,g,2.7,f=lambda d:np.array([d[0]*(1-.12*max(0,d[1])),d[1],d[2]*(1-.22*max(0,-d[1])) if d[2]>0 else d[2]])); loft('Zc',[(.10,.090,.105,.05),(.18,.088,.100,.055),(.215,.098,.110,.06),(.225,.098,.110,.06),(.225,.075,.085,.06),(.14,.070,.08,.055)],c,g,32); superel('Zs',(0,-.05,.022),(.115,.202,.026),sue,g,3.4)
    for i in range(4): y=-.135+.040*i; z=(.139,.146,.150,.156)[i]; tubo('Cor',[(-.050,y+.006,z),(0,y-.004,z+.018),(.050,y+.006,z)],.008,mat('CorZ','#e6d3a4',.8),g,nu=6)
    for s in(-1,1): tubo('Laz',[(0,-.052,.182),(s*.045,-.066,.208),(s*.075,-.062,.178),(s*.02,-.056,.175)],.007,mat('CorZ'),g,nu=6)
    return g
def alcalde(lleno=1.,n='Alcalde'):
    li=pinta('LinoA','#e9dfc6',.85,.1,4,.4); g=Muneco(n,'#d9a27a','#8a7f78',li,None,'#5a2f22',1.30,1.42,None,None,None,None,.9); az=pinta('ChaA','#7a5a9a',.7,.14,5,.3)
    superel('PelA',(0,.10,.34),(.366,.27,.20),g.Pe,g.cab,2.5,f=lambda q:np.array([q[0],max(q[1],-.62),q[2]]))
    def _s(x,y): return .335+.325*max(0,1-abs(x/.345)**2.5-abs(y/.305)**2.5)**.4+.006
    for i in range(6): y=-.10+.055*i; tubo('Pei',[(x,y+.03*sn(x*6+i),_s(x,y)) for x in(-.27,-.18,-.08,.02,.12,.21,.28)],[.010,.017,.020,.020,.019,.015,.005],g.Pe,g.cab,nu=8)
    for s in(-1,1): tubo('BigA',[(s*.008,-.335,.232),(s*.08,-.35,.218),(s*.16,-.325,.200),(s*.215,-.285,.225),(s*.225,-.275,.262)],[.026,.036,.028,.015,.004],g.Pe,g.cab,nu=10)
    poly('ChalA',[(-.10,.0),(.10,.0),(.055,.33),(0,.36),(-.055,.33)],.02,az,g.tor,(0,-.292,.03),(R(-11),0,0),.006)
    la=mat('Laton','#d9a441',.3,metal=.9); T=[]
    for a in np.linspace(R(-160),R(-20),15): T.append((.235*cs(a),-.02+.29*sn(a),.415+.10*sn(a)))
    for i in range(14): toro('Cad',(V(T[i])+V(T[i+1]))/2,.020,.007,la,g.tor,(R(90*(i%2)),R(20),0),nu=14,nv=6)
    loft('Med',[(-.012,.066,.066,0),(-.008,.074,.074,0),(.008,.074,.074,0),(.012,.066,.066,0)],la,g.tor,28,loc=(0,-.335,.285),rot=(R(80),0,0)); estrella((0,-.352,.288),.045,pinta('EstA','#c8402f',.5),g.tor,(R(-10),0,0))
    g.bol=[bolsa_n(g,s,li,lleno,.150,.045,1.18,8+s,asoma=False) for s in(-1,1)]; g.cejas(.2,.6); g.boc(.3); return g
def nino(i,globo_=False):
    a=[('#8a5636','#1d1412','#4aa39a'),('#e0ab82','#8a4a22','#f2b63c'),('#a86d47','#241815','#7a6bb5'),('#c98a5e','#2f1d18','#5f8a4f')][i%4]; g=Muneco('Nino%d'%i,a[0],a[1],a[2],None,['#3b5a7a','#7a3f2e','#5b4636','#8a4f3a'][i%4],[.98,.94,1.02,.9][i%4],[1.,.95,1.08,1.][i%4],[lambda q:mechones(q,18,3+i,.8),cola,fleco,mono][i%4],tela('FaR','rayas2.png') if i%4 in(1,3) else None); g.cejas(.5,.3); g.boc(1.,.5); return g
def globo_n(p,loc,c='#e8564c',e=.24):
    m=mat('Glo'+c,c,.18,coat=.8,sss=.1); g=vac('Globo',loc,p); loft('Gl',suaviza([(-1.05,.05,.05,0),(-.98,.03,.03,0),(-.85,.30,.30,0),(-.35,.82,.82,0),(.15,1,1,0),(.65,.80,.80,0),(.95,.32,.32,0),(1.0,.02,.02,0)],34),m,g,36); g.scale=(e,)*3; return g
