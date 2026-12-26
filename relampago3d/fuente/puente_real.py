# Puente Carías (Choluteca), versión realista, visto desde la acera
from real import *
def curva2d(n,splines,y,prof,m,loc):  # polígono con huecos, extruido en Y
    c=D.curves.new(n,'CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=prof/2; c.bevel_depth=.012; c.bevel_resolution=1
    for p in splines:
        s=c.splines.new('POLY'); s.points.add(len(p)-1); s.use_cyclic_u=True
        for q,(a,b) in zip(s.points,p): q.co=(a,b,0,1)
    c.materials.append(m); o=D.objects.new(n,c); lib.S.collection.objects.link(o); o.location=(loc,y,0); o.rotation_euler=(R(90),0,0); return o
def puente_real(rapido=False):
    nf=.35 if rapido else 1.
    ac=acero('AceroR','#d4d9d8','#a6adae',1.).m; ac2=acero('AceroR2','#c3c9c8','#969e9f',1.2).m; cb=acero('CableR','#7f8384','#55585a',.8).m; ba=acero('Baranda','#d6d4cb','#aaa79c',1.15).m
    XA,XB=-1.62,1.45; XI=-8.62; XC=(XA+XI)/2; T1,T2=24.,118.; H=14.2; Z0=-9.
    # acera, calzada, la otra acera
    caja('Acera',((XA+XB)/2,90,-.10),(XB-XA+.2,230,.20),concreto(XA,XB).m,None,.0); caja('Calz',(XC,90,-.34),(XA-XI,230,.24),asfalto(XC,XA-XI).m,None,0)
    caja('Bord',(XA-.02,90,-.10),(.34,230,.26),concreto(XA,XB).m if 0 else D.materials['ConcretoR'],None,.02); caja('AceraI',(XI-1.4,90,-.10),(2.6,230,.20),D.materials['ConcretoR'],None,0)
    # cerchas a los lados de la calzada
    zi,zs=.16,1.42; dy=1.55
    def cercha(x,y0,y1,det):
        A=Lote(); B=Lote(); n=int((y1-y0)/dy)
        A.caja((x,(y0+y1)/2,zs+.13),(.36,y1-y0,.026)); 
        for s in(-1,1): A.caja((x+s*.155,(y0+y1)/2,zs),(.024,y1-y0,.25)); A.caja((x+s*.155,(y0+y1)/2,zi),(.024,y1-y0,.24))
        for i in range(n+1):
            y=y0+i*dy; h=zs-zi; zm=(zs+zi)/2
            for s in(-1,1): A.caja((x+s*.115,y,zm),(.018,.17,h-.10))
            A.caja((x,y,zm),(.22,.016,h-.10))
            if i<n:
                p=V((x,y,zi if i%2 else zs)); q=V((x,y+dy,zs if i%2 else zi)); d=q-p; M=Matrix.Rotation(math.atan2(d.z,d.y),3,'X')
                for s in(-1,1): A.caja((p+q)/2+V((s*.125,0,0)),(.018,d.length-.20,.15),M)
                A.caja((p+q)/2,(.24,d.length-.20,.016),M)
            if y<det:
                for s in(-1,1):  # cartelas y tornillos
                    for z in(zs-.02,zi+.02): B.caja((x+s*.172,y,z),(.012,.46,.30))
                    for z,sg in((zs-.02,-1),(zi+.02,1)):
                        for a in(-.18,-.06,.06,.18):
                            for b in(-.09,.09): B.domo((x+s*.178,y+a,z+b),(s,0,0),.017)
                    for z in np.arange(zi+.24,zs-.2,.115):
                        for a in(-.055,.055): B.domo((x+s*.124,y+a,z),(s,0,0),.013)
                for a in np.arange(.31,dy-.25,.12):
                    for s in(-1,1): B.domo((x+s*.168,y+a,zs+.085),(s,0,0),.013)
                    B.domo((x+.12,y+a,zs+.143),(0,0,1),.013)
        A.sale('Cercha',ac,.006 if det>0 else 0); 
        if B.v: B.sale('Cartelas',ac2)
    cercha(XA,-6.2,64,16); cercha(XA,64.35,204,-9); cercha(XI,-6.2,64,-9); cercha(XI,64.35,140,-9)
    # torres con portal de arco y ranuras
    def torre(y):
        L=Lote(); hw=(XA-XI)/2-.02
        for x in(XA,XI):
            for z0,z1,a,b in((Z0,-.4,1.5,2.2),(-.4,5.,.92,1.5),(5.,H-.9,.80,1.25),(H-.9,H+.35,.92,1.4)): L.caja((x,y,(z0+z1)/2),(a,b,z1-z0))
            for z in(2.2,4.95,8.,11.,H-.9): L.caja((x,y,z),(1.0,1.6,.10))
            L.caja((x,y,H+.55),(.66,1.0,.42)); L.caja((x,y,H+.85),(.40,.7,.24))
            for z in np.arange(.4,H-1,.5):
                for a in(-1,1): L.caja((x+a*.36,y-.70,z),(.05,.05,.5))
        L.sale('Patas',ac,.02)
        rr=hw-.62; zc=6.0; ext=[(-hw,H-.05),(-hw,zc-1.0),(-rr-.02,zc-1.0)]+[(-rr*cs(a),zc+rr*.86*sn(a)) for a in np.linspace(0,math.pi,40)]+[(rr+.02,zc-1.0),(hw,zc-1.0),(hw,H-.05)]
        top=[]; k=9
        for i in range(k): u=hw-2*hw*i/k; w=hw-2*hw*(i+1)/k; z=H+(.0 if i%2 else .26); top+=[(u,z),(w,z)]
        ext+=top; sp=[ext]; ns=6; ps=2*(hw-.62)/ns; an=ps-.30
        for i in range(ns):
            c=-hw+.62+ps*(i+.5); f=lambda x: zc+rr*.86*math.sqrt(max(0,1-(x/(rr+.001))**2))+.52; zt=H-2.15
            l=[(c+an/2*cs(a),zt+an/2*sn(a)) for a in np.linspace(0,math.pi,12)]+[(x,max(f(x),zc+1.0)) for x in np.linspace(c-an/2,c+an/2,7)]; sp.append(l)
        for i in range(ns+1): c=-hw+.62+ps*i; sp.append([(c-.13,H-1.25),(c+.13,H-1.25),(c+.13,H-.72),(c-.13,H-.72)][::-1])
        for q in(-.34,.34): curva2d('Portal',sp,y+q,.05,ac,XC)
        for i in range(ns):  # alma de cada barra, para dar grosor
            pass
        Q=Lote()
        for i in range(ns+1): c=XC-hw+.62+ps*i; Q.caja((c,y,(H-2.+zc+1.)/2+1.2),(.20,.66,3.9)) if abs(c-XC)<rr-.1 else None
        for z in(H-1.75,H-.45,H-.08): Q.caja((XC,y,z),(2*hw,.70,.05))
        Q.sale('Alma',ac2,.01)
        v=[];N=40
        for r_ in(0,.05):
            for a in np.linspace(0,math.pi,N+1): 
                for q in(-.42,.42): v.append((XC-(rr-r_)*cs(a),y+q,zc+(rr-r_)*.86*sn(a)))
        F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(N)]; malla('ArcoB',v,F,ac2)
        E=Lote()
        for a in np.linspace(.04,3.10,64):
            for dr in(.14,.38): E.domo((XC-(rr+dr)*cs(a),y-.375,zc+(rr+dr)*.86*sn(a)),(0,-1,0),.030,5)
        for z in(H-.32,H-.60,H-1.42):
            for x in np.arange(XC-hw+.6,XC+hw-.5,.22): E.domo((x,y-.375,z),(0,-1,0),.028,5)
        for x in(XA,XI):
            for z in np.arange(.2,H-1,.24):
                for a in(-.30,.30): E.domo((x+a,y-(.755 if z<5 else .63),z),(0,-1,0),.026,5)
        E.sale('Remaches',ac)
    torre(T1); torre(T2)
    # cables de doce cordones y péndolas
    def zc(y):
        if y>T2: return H+.4-(y-T2)*.30
        a,b=(-T1*1.75,T1) if y<=T1 else (T1,T2); m=(a+b)/2; q=(y-m)/((b-a)/2); return 2.35+(H-1.95)*q*q
    C=Lote(); K=Lote()
    for x in(XA,XI):
        ys=list(np.linspace(-6,T1,26))+list(np.linspace(T1,T2,44))[1:]+[T2+22]
        for i in range(3):
            for j in range(4):
                if ys: tubo('Cordon',[(x+(i-1)*.082,y,zc(y)+(j-1.5)*.082) for y in ys],.031,cb,nr=130,nu=7)
        for n_,y in enumerate(np.arange(-6.2+dy*2,T2,dy*2)):
            if abs(y-T1)<1.2 or zc(y)<zs+.5: continue
            z=zc(y); s=(zc(y+.1)-zc(y-.1))/.2; M=Matrix.Rotation(math.atan(s),3,'X'); K.caja((x,y,z),(.30,.20,.38),M); K.caja((x,y,z-.30),(.16,.14,.22))
            for a in(-.085,.085): C.barra((x+a,y,zs+.12),(x+a,y,z-.25),.019,8); K.barra((x+a,y,zs+.12),(x+a,y,zs+.40),.045,10,.030); K.barra((x+a,y,zs+.40),(x+a,y,zs+.50),.034,6)
    C.sale('Pendolas',cb); K.sale('Abraz',ac2,.012)
    # baranda blanca de malla
    B=Lote(); zt=1.0
    B.barra((XB,-6,zt),(XB,205,zt),.050,14); B.caja((XB,100,.14),(.05,212,.07)); B.caja((XB,100,zt-.13),(.03,212,.05))
    for y in np.arange(-5.7,205,2.0): B.caja((XB,y,.52),(.075,.075,1.04)); B.barra((XB,y-.06,zt),(XB,y+.06,zt),.060,14); B.caja((XB,y,.01),(.17,.17,.02))
    st=.095; y1=40 if not rapido else 22
    for i in range(int((y1+6)/st)):
        y=-5.9+i*st
        for d in(-1,1):
            a=V((XB+d*.005,y,.17)); b=V((XB+d*.005,y+d*.68,.17+.68)); m=(a+b)/2; B.caja(m,(.006,.965,.020),Matrix.Rotation(math.atan2(.68,d*.68),3,'X'))
    B.sale('Baranda',ba,0)
    # postes de luz y alambres
    pp=simple('PosteR','#8c8f8e','#6d706f',3.,.55); PO=Lote()
    for y in(16.,41.,66.,91.): PO.barra((XB+.28,y,-1),(XB+.28,y,8.2),.075,10,.050); PO.barra((XB+.28,y,8.1),(XB-1.5,y,8.75),.032,8); PO.caja((XB-1.75,y,8.74),(.62,.24,.12))
    for y in(16.,41.,66.): 
        for z,dx in((7.6,0),(7.35,.03),(7.0,.0)):
            q=[V((XB+.28+dx,y+25*t,z-1.1*(1-(2*t-1)**2)*.55)) for t in np.linspace(0,1,14)]; [PO.barra(q[i],q[i+1],.011,5) for i in range(13)]
    q=[V((XB+.28,-10+26*t,7.6-.6*(1-(2*t-1)**2))) for t in np.linspace(0,1,14)]; [PO.barra(q[i],q[i+1],.011,5) for i in range(13)]
    PO.sale('Postes',pp.m)
    # hojas secas y piedritas en el piso
    g=random.Random(8); hs=[simple('Seca%d'%i,a,b,30,.8).m for i,(a,b) in enumerate((('#7b5327','#a3763a'),('#5e4a26','#83703a'),('#6d7a34','#8c9a45')))]
    for i in range(46):
        x=g.choice((g.uniform(XA+.25,XA+.6),g.uniform(XB-.55,XB-.1),g.uniform(XA+.3,XB-.1))); y=g.uniform(-2.6,9); r=g.uniform(.022,.045); n=9; v=[(0,0,.004)]+[(r*1.0*cs(a),r*.42*sn(a)*(1-.35*cs(a)),.004+.012*abs(sn(a))+.008*g.random()) for a in np.linspace(0,2*math.pi,n,False)]
        malla('Hoja',v,[(0,1+j,1+(j+1)%n) for j in range(n)],g.choice(hs),None,None,True,(x,y,0),(g.uniform(-.2,.2),g.uniform(-.2,.2),g.uniform(0,6.28)))
    PI=Lote(); [PI.domo((g.choice((g.uniform(XA+.2,XA+.45),g.uniform(XB-.3,XB-.05),g.uniform(XA+.2,XB))),g.uniform(-3,8),0),(g.uniform(-.3,.3),g.uniform(-.3,.3),1),g.uniform(.004,.013),6) for i in range(420)]; PI.sale('Piedritas',simple('PiedR','#6f665a','#9a9080',40).m,0,True)
    # río, orillas, árboles, casas y cerros
    ag=agua(); malla('Rio',[(-900,-60,Z0),(900,-90,Z0),(900,190,Z0),(-900,190,Z0)],[(0,1,2,3)],ag.m)
    ti=simple('TierraR','#5d5a35','#83764e',.08,1.,1800); are=simple('Playon','#8b7657','#6a5a40',.25,1.,1800,.4,.2)
    OY=150
    def suelo(x,y):
        o=OY+9*MN.noise(V((x*.012,3,0)))+4*MN.noise(V((x*.05,7,0))); return Z0-1.2+7.4*ss(o,o+16,y)+1.1*MN.noise(V((x*.03,y*.03,1)))
    nx,ny=170,46; xs=np.linspace(-1,1,nx); xs=np.sign(xs)*np.abs(xs)**1.6*900; ys=OY-14+np.linspace(0,1,ny)**2.2*1500; malla('Orilla',[(x,y,suelo(x,y)) for y in ys for x in xs],rejilla(nx,ny,False),ti.m)
    # playón con árboles cerca del puente, a la derecha
    def isla(x,y): return Z0-.9+2.4*ss(1,0,math.hypot((x-9)/8,(y-70)/15))+.5*MN.noise(V((x*.2,y*.2,0)))
    malla('Isla',[(x,y,isla(x,y)) for y in np.linspace(26,80,40) for x in np.linspace(-2,42,34)],rejilla(34,40,False),are.m)
    tr=simple('TroncoR','#5a4a3a','#7d6c58',6.,.95,1500); h1=hojas('HojaA','#2f4f16','#54792a','#6d8a35'); h2=hojas('HojaB','#26451a','#436a27','#577a2c'); h3=hojas('HojaC','#4d6a1f','#7a9233','#8d9a3c')
    T=[arbol_malla('Ta',1,9,h1,tr,.15,int(26000*nf)),arbol_malla('Tb',2,10,h2,tr,.16,int(26000*nf),1.15),arbol_malla('Tc',3,8,h3,tr,.13,int(24000*nf),1.0),arbol_malla('Td',5,11,h2,tr,.17,int(26000*nf),.85,.36)]; g=random.Random(5)
    Lj=[arbol_malla('La',11,9,h1,tr,.34,int(3600*nf)),arbol_malla('Lb',12,10,h2,tr,.36,int(3600*nf),1.15),arbol_malla('Lc',13,9,h3,tr,.32,int(3200*nf))]
    n=0
    while n<6:
        x,y=g.uniform(4,16),g.uniform(58,84)
        if isla(x,y)<Z0+.15 or x<4.5: continue
        clon(T[g.randrange(4)],(x,y,isla(x,y)-.2),g.uniform(.50,.82),g.uniform(0,6.28)); n+=1
    for i in range(15): clon(T[g.randrange(4)],(XI-g.uniform(6,30),g.uniform(22,80),Z0),g.uniform(.8,1.1),g.uniform(0,6.28))
    for i in range(60 if not rapido else 40): x,y=g.uniform(3,17),g.uniform(56,84); clon(T[2],(x,y,isla(x,y)-.9),g.uniform(.16,.30),g.uniform(0,6.28)) if isla(x,y)>Z0+.1 else None
    for i in range(420): x=g.uniform(-110,150); y=OY+6+abs(g.gauss(0,16)); clon(Lj[g.randrange(3)],(x,y,suelo(x,y)-.4),g.uniform(.75,1.35),g.uniform(0,6.28))
    for i in range(520): x=g.uniform(-110,160); y=OY+3+g.uniform(0,16); clon(Lj[g.randrange(3)],(x,y,suelo(x,y)-1.3),g.uniform(.24,.46),g.uniform(0,6.28))
    for i in range(1500): y=OY+20+1100*g.random()**1.8; x=g.uniform(-.62,.72)*(y+40); clon(Lj[g.randrange(3)],(x,y,suelo(x,y)-.5),g.uniform(.7,1.3),g.uniform(0,6.28))
    pa=[simple('Pared%d'%i,c,c,.5,.85,1500).m for i,c in enumerate(('#e6e0d2','#d9c7a4','#c9d3d3','#d7a98a'))]; te=[simple('Techo%d'%i,a,b,.7,.6,1500).m for i,(a,b) in enumerate((('#9a4a30','#7a3a28'),('#a9aeae','#8a8580')))]
    for i in range(44):
        y=OY+34+420*g.random()**1.4; x=g.uniform(-.55,.66)*(y+40); w,d,h=g.uniform(8,17),g.uniform(7,11),g.uniform(3.4,7); z=suelo(x,y); rz=g.uniform(-.5,.5); o=caja('Casa',(0,0,h/2),(w,d,h),g.choice(pa),None,0); o.location=(x,y,z+h/2+1.6); o.rotation_euler=(0,0,rz); t=malla('Techo',[(-w/2-.5,-d/2-.6,0),(w/2+.5,-d/2-.6,0),(w/2+.5,0,1.7),(-w/2-.5,0,1.7),(w/2+.5,d/2+.6,0),(-w/2-.5,d/2+.6,0)],[(0,1,2,3),(3,2,4,5)],g.choice(te),None,None,False,(x,y,z+h+1.6),(0,0,rz))
    ce=simple('CerroR','#3f5128','#6b6f42',.012,1.,9500,1.,14.); cerros('Cerros1',1700,1500,150,3.3,ce,nx=420,ny=70); cerros('Cerros2',3600,3000,400,8.1,ce,nx=420,ny=70)
