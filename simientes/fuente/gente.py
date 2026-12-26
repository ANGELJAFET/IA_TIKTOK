from pueblo import *
def martillo(p=None,e=1):
    g=vac('Martillo',(0,0,0),p); g.scale=(e,)*3; cil('Mg',(0,0,.0),.022,.62,madera('MadE','#c08548'),g,nu=14); ac=mat('Acero','#aab4bd',.3,metal=.9); bl('Cb',(0,0,.31),(.24,.085,.09),ac,g,.02); cil('Cp',(-.13,0,.31),.055,.05,ac,g,rot=(0,R(90),0)); return g
def sombrero(g,e=1,z=.56,inc=-8):
    q=vac('Somb',(0,.02,z),g.cab); q.rotation_euler[0]=R(inc); q.scale=(e,)*3; m=pinta('Junco2','#e9cd8c',.9,.16,16,.6); loft('Ala',suaviza([(-.02,.60,.56,0),(-.005,.61,.57,0),(.0,.50,.46,0),(.0,.37,.34,0),(.03,.335,.31,0),(.17,.30,.27,0),(.25,.24,.2,0),(.265,.12,.1,0),(.25,.02,.02,0)],40),m,q,48); toro('Cin',(0,0,.045),1,.0001,m,q,nu=8,nv=3); loft('Cinta',[(.025,.345,.32,0),(.03,.35,.325,0),(.08,.335,.31,0),(.085,.33,.305,0)],pinta('CintaS','#a8443a',.8),q,40,tapa=False); return q
def pelo_corto(g): superel('Pc',(0,.05,.40),(.365,.315,.30),g.Pe,g.cab,2.5,f=lambda q:np.array([q[0],q[1] if q[1]>-.55 else -.55,max(q[2],-.35)]))
def mono(g): pelo_corto(g); esfera('Mono',(0,.18,.80),(.17,.17,.15),g.Pe,g.cab)
def cola(g): pelo_corto(g); esfera('Col',(0,.40,.45),(.12,.12,.2),g.Pe,g.cab)
def fleco(g):
    pelo_corto(g)
    for i,x in enumerate((-.2,-.07,.07,.2)): esfera('Fl',(x,-.24+.5*x*x,.55-.6*x*x),(.09,.07,.075),g.Pe,g.cab,(R(-15),R(x*90),0),nu=16,nv=10)
def barba_larga(g):
    m=pinta('Barba','#f4f1ea',.95,.08,7,.9); g.barba=vac('Bar',(0,0,0),g.cab); K=28; v=[]
    perf=suaviza([(.24,.30,.02,0),(.16,.32,.05,0),(.02,.30,.075,0),(-.25,.27,.08,0),(-.5,.21,.07,0),(-.72,.11,.05,0),(-.80,.02,.02,0)],26)
    for z,w,dd,_ ,_x in perf:
        for i in range(K): a=tau*i/K; r=1+.10*sn(5*a+z*7)+.05*sn(9*a-z*12); v.append((w*cs(a)*r,-.27+ .05*max(0,-z)+ (dd*sn(a)*r)+ .06*(cs(a)**2)*(1 if z>-.1 else .4),z))
    malla('BarM',v,[q[::-1] for q in rejilla(K,26)],m,g.barba)
    for s in(-1,1): tubo('Big',[(s*.01,-.335,.235),(s*.09,-.34,.225),(s*.17,-.31,.19),(s*.22,-.28,.20)],[.03,.045,.035,.01],m,g.cab,nu=10)
    for s in(-1,1): esfera('Pat',(s*.33,-.02,.22),(.05,.1,.16),m,g.cab)
    superel('Ca',(0,.09,.34),(.36,.29,.29),m,g.cab,2.5,f=lambda q:np.array([q[0],max(q[1],-.3),q[2]]))
    for s,q in g.cej: q.scale=(1.35,1.6,2.0)
def bigote(g):
    pelo_corto(g)
    for s in(-1,1): tubo('Big',[(s*.01,-.33,.235),(s*.08,-.335,.225),(s*.15,-.31,.20),(s*.19,-.28,.22)],[.022,.034,.026,.006],g.Pe,g.cab,nu=10)
def rulos(g):
    superel('Pr',(0,.05,.38),(.375,.325,.32),g.Pe,g.cab,2.5,f=lambda q:np.array([q[0],max(q[1],-.6),max(q[2],-.4)])); r_=pinta('Rulo','#f08aa0',.5); r2=pinta('Rulo2','#7cc5c0',.5)
    for j,(y,z,n) in enumerate([(-.20,.66,4),(-.02,.735,4),(.17,.70,3)]):
        for i in range(n): x=(i-(n-1)/2)*.17; cil('Ru',(x,y,z-.55*x*x),.075,.155,r_ if (i+j)%2 else r2,g.cab,rot=(0,R(90),0),nu=16,bev=.02); toro('Rp',(x,y,z-.55*x*x),.075,.016,g.Pe,g.cab,(0,R(90),0),nu=18,nv=6)
def berta():
    g=Muneco('Berta','#c98b62','#8d8390','#8a4f8f',None,'#e6a63e',1.28,1.5,rulos,tela('Delan','flores.png',(1.2,1.2))); la=mat('Laton','#d9a441',.3,metal=.9)
    toro('Lla',(.30,-.30,.02),.075,.011,la,g.tor,(R(80),0,0)); 
    for i in range(4): a=-.5+.33*i; tubo('Lk',[(.30+.05*sn(a),-.31,-.05),(.30+.13*sn(a),-.33,-.19)],[.011,.011],la,g.tor,nu=7); bl('Lt',(.30+.13*sn(a)+.016,-.33,-.18),(.035,.012,.03),la,g.tor,.003)
    for s in(-1,1): toro('Len',(s*.125,-.33,.345),.093,.010,la,g.cab,(R(90),0,s*R(10)),nu=28,nv=8)
    for s in(-1,1): esfera('Aret',(s*.36,-.03,.21),.03,la,g.cab,nu=12,nv=8)
    for s,q in g.cej: q.scale=(1.5,1.5,1.9); q.location[1]-=.03
    for o in [c for s,q in g.cej for c in q.children]: o.data.materials[0]=pinta('CejB','#4d4552',.8)
    g.cejas(-.2,1.2); g.boc(-1.2,.1); return g
def abuelo(joven=False):
    g=Muneco('AbueloJ' if joven else 'Abuelo','#b97a52','#2b1c18' if joven else '#f4f1ea',pinta('Camisa','#f3ead8',.9),None,'#6b4630',1.18,1.12,bigote if joven else None,None,None if joven else barba_larga,None,.92 if not joven else 1)
    sombrero(g,.92,.60,-6); loft('Pant',[(-.11,.27,.22,0),(-.05,.302,.247,0),(.05,.294,.240,0),(.09,.27,.22,0)],pinta('PantA','#7a5a3e',.9),g.tor,36,exp=.85)
    for s in(-1,1): tubo('TirA',[(s*.12,-.215,.06),(s*.13,-.19,.25),(s*.12,-.12,.41),(s*.11,.04,.465),(s*.10,.165,.36),(s*.08,.215,.20),(s*.07,.25,.06)],.02,pinta('TirA','#a8443a',.8),g.tor)
    return g
PAL=[('#8a5636','#1d1412','#d98a3a'),('#c98a5e','#3a221a','#4aa39a'),('#6f4329','#15100f','#e8564c'),('#d9a27a','#5a3620','#5f8a4f'),('#a86d47','#241815','#f2b63c'),('#b97a52','#2b1c18','#7a6bb5')]
def vecino(i,x,y,z=0,rz=0,alto=None,som=False,falda=None):
    a,b,c=PAL[i%6]; f=[fleco,mono,pelo_corto,cola][i%4]; g=Muneco('Vec%d'%i,a,b,c,None,['#7a3f2e','#3b5a7a','#5b4636'][i%3],alto or [1.15,1.2,1.05][i%3],[1,1.15,1.08][(i//2)%3],f,falda or ([None,tela('FaR','rayas2.png'),None,tela('FaC','cuadros.png')][i%4]),None,(lambda q:sombrero(q,.9)) if som else None); g.root.location=(x,y,z); g.root.rotation_euler[2]=R(rz); return g
# ---- movimiento ----
def vida(g,t,s=0,k=1):
    b=[.7,2.9,3.1,5.6,8.0]; c=max([pul((t+s*1.37)%8.6,x,x+.07,.06) for x in b]); g.parp(c*k); g.tor.scale=(1+.008*sn(t*2.6+s),)*2+(1+.012*sn(t*2.6+s),)
    for q,tr in getattr(g,'trenzas',[]): tr.rotation_euler=(R(5*sn(t*2.1+s+q)),R(4*sn(t*1.7+q)-q*4),0)
def camina(g,t,f=2.6,l=.20,h=.10,br=1,inc=6,manos=True):
    """f: pasos por segundo (ciclo f/2)"""
    p=t*f*math.pi
    for s in(-1,1):
        q=p+(0 if s>0 else math.pi); g.pie(s,(s*.115*g.w,-l*cs(q),max(0,h*sn(q))),0,R(-22*max(0,sn(q+.6))))
        if manos: g.mano(s,(s*(.372*g.w if not getattr(g,'fal',0) else .43),-.06+l*.9*br*cs(q),.08+.05*abs(cs(q))))
    g.cad.location[2]=.40+.022*abs(cs(p)); g.tor.rotation_euler=(R(inc),R(3*sn(p)),R(5*cs(p)))
    for q,tr in getattr(g,'trenzas',[]): tr.rotation_euler=(R(-10+12*sn(2*p+.5)),R(-q*(6+6*abs(sn(p)))),0)
    if hasattr(g,'buf'): w=t*9; g.buf.pon([(.08,.13,.45),(.14,.25,.42+.02*sn(w)),(.17,.40,.38+.04*sn(w-1)),(.20,.56,.35+.06*sn(w-2))],[.045,.055,.06,.062])
def gvida(d,t,s=0):
    c=max(pul((t+s)%4.3,x,x+.05,.05) for x in(.9,2.6,2.85))
    for q,o,pu in d.ojos: o.scale=(1,1,max(.08,1-c))
    d.cola.rotation_euler=(R(3*sn(t*2.4+s)),R(4*sn(t*1.6+s)),0); d.cu.scale=(1+.01*sn(t*3+s),)*3
def gcamina(d,t,f=5,h=.05):
    p=t*f*math.pi; d.cu.location=(0,0,.26+.03*abs(sn(p))); d.cu.rotation_euler=(R(4),R(5*cs(p)),0); d.cab.rotation_euler=(R(-6*abs(cs(p))),0,0); d.cab.location=(0,-.075-.05*sn(2*p),.27)
    for q,o in d.pat: a=p+(0 if q>0 else math.pi); o.rotation_euler=(R(30*cs(a)),0,0); o.location[2]=.10+h*max(0,sn(a))
def palas(d,a):  # alas abiertas en grados
    for s,q in d.alas: q.rotation_euler=(0,R(-s*a),0)
def pico(d,a): d.pico.rotation_euler=(R(-a*.4),0,0); d.pic2.rotation_euler=(R(90+a),0,0)
