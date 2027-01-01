"""El suelo: calle de muebles, vecinos, Earl y el monstruo de cemento"""
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ)
from motor import *
import vol, pelo_s
LET=AQ+'/LilitaOne-Regular.ttf'
def texto(s,c,t,m,p=None,gr=.012,rot=(90,0,0)):
    cu=D.curves.new('T','FONT'); cu.body=s; cu.size=t; cu.align_x='CENTER'; cu.align_y='CENTER'; cu.extrude=gr; cu.font=D.fonts.load(LET,check_existing=True); cu.materials.append(m); o=D.objects.new('T',cu); G.S.collection.objects.link(o); o.parent=p; o.location=c; o.rotation_euler=[R(a) for a in rot]; return o
# ---------- muebles y calle (los mismos de las muestras)
_s=open(AQ+'/suelo.py').read(); _i=_s.index('def sofa('); _j=_s.index("if q=='A':"); exec(compile(_s[_i:_j],'suelo.py','exec'))
TONO=dict(
 dia=dict(ni=('#cfe6f5',.008,.9),ci=[(0,'#d9efff'),(.3,'#8ecbf5'),(1,'#3b8fe0')],am='#dcecff',fa=.80,nu=('#ffffff',.62),pi=('#b9b6ae','#a7a39b'),so=(3.4,'#fff0d2',(-.45,.75,-.95)),far=None),
 ocaso=dict(ni=('#f08a5a',.012,.75),ci=[(0,'#ffb765'),(.22,'#f2774f'),(.5,'#8d4a7c'),(1,'#2b2a5c')],am='#d3a5d0',fa=.62,nu=('#ffcf9a',.55),pi=('#a8988f','#948379'),so=(2.2,'#ffb070',(.55,-.35,-.45)),far='#ffd98a'),
 anoche=dict(ni=('#5a5f9c',.016,.6),ci=[(0,'#e58a6a'),(.16,'#9a5f8f'),(.45,'#3d3f7c'),(1,'#171a3e')],am='#98a2e6',fa=.58,nu=('#7a6fb0',.5),pi=('#8f8c95','#7b7883'),so=(.9,'#aebcff',(.5,.7,-.7)),far='#ffd98a'),
 noche=dict(ni=('#1d2750',.022,.7),ci=[(0,'#33457c'),(.3,'#1b2650'),(1,'#0a0e26')],am='#7f93e0',fa=.50,nu=('#3a4a86',.5),pi=('#6c7086','#5a5e75'),so=(.9,'#9db4ff',(.5,.7,-.7)),far='#ffd98a'),
 bruma=dict(ni=('#66728a',.050,.75),ci=[(0,'#7a86a0'),(.35,'#55617c'),(1,'#333d57')],am='#b4c0dc',fa=.60,nu=('#8f9bb5',.5),pi=('#9a9aa0','#87878f'),so=(1.2,'#dfe6f2',(-.45,.75,-.95)),far='#ffdf9a'),
 invierno=dict(ni=('#dfe8f2',.02,.9),ci=[(0,'#e6eef6'),(.4,'#bccbdc'),(1,'#90a4bd')],am='#e4ecf6',fa=.8,nu=('#ffffff',.6),pi=('#d5dbe2','#c3cad3'),so=(1.8,'#f2f6ff',(-.45,.75,-.95)),far=None),
)
def lugar(tono='dia',casas=True,far=True,arb=True,piso_=True):
    """calle con su hora del día; devuelve los focos de los faroles"""
    q=TONO[tono]; niebla(*q['ni']); cielo(q['ci'],q['am'],q['fa'],1.,q['nu'],2.3,(1,1,2.6)); piso_ and piso(*q['pi']); casas and calle(); sol(*q['so'],3); w={}
    if arb: [arbol(s*5.0,10.6+i*13.2) for i in range(3) for s in(-1,1)]
    w['fo']=[]
    if far:
        m=mat('#2e3446',ru=.4,amb=.1)
        for i in range(4):
            for s in(-1,1): x,y=s*4.1,7.3+i*9; tubo([(x,y,0),(x,y,4.2)],.07,m,None,.02,n=10); w['fo'].append(bola((x,y,4.38),.24,luzm(q['far'] or '#fff3cf',2.2 if q['far'] else .8),None,.02,n=18))
    return w
CO=('#d9473c','#3f8fc9','#f0b13a','#57b38c','#8b62c9','#e78ab0','#e7a63a')
def muebles(n=9,y0=3.,sem=2,ancho=2.4):
    """muebles regados por la calle; devuelve [(x,y,alto,tipo,objeto)]"""
    g=np.random.default_rng(sem); o=[]
    for i in range(n):
        for s in(-1,1):
            x=s*(1.25+g.uniform(0,ancho-1.25)); y=y0+i*2.3+g.uniform(-.35,.35); k=int(g.integers(0,3)); v=vac(None,(x,y,0),(0,0,g.uniform(-25,25))); c=CO[int(g.integers(0,7))]
            (sofa(v,c,a=1.6) if k==0 else silla(v,c) if k==1 else mesa(v,'#8a5a3c')); o.append((x,y,(.55,.50,.735)[k],k,v))
    return o
# ---------- gente
def casco(K,r,c,F=None,al=1.16,w=.012,brillo=.35):
    m=mat(c,ru=.5,brillo=brillo,amb=.13); rx,ry,rz=r[0]*1.075,r[1]*1.09,r[2]*al; n=72; k=12; v=[];f=[]; F=F or [(-180,-.18),(-100,-.10),(-80,.02),(-60,.15),(-25,.205),(0,.215),(25,.205),(60,.15),(80,.02),(100,-.10),(180,-.18)]; fx,fz=zip(*F)
    for j in range(n):
        az=-180+360*j/n; t1=math.acos(max(-1,min(1,np.interp(az,fx,fz)/rz)))
        for i in range(k+1): t=t1*i/k; a=R(az); v.append((rx*math.sin(t)*math.sin(a),-ry*math.sin(t)*math.cos(a),rz*math.cos(t)))
    for j in range(n):
        for i in range(k): a=j*(k+1)+i; b=((j+1)%n)*(k+1)+i; f.append((a,b,b+1,a+1))
    return obj(v,f,m,K,w,n='Casco')
VE=[dict(piel=('#f0c096','#cf9468'),ropa='#f0b13a',ropa2='#b87a1c',pan='#4a5d8c',zap='#6b3c2a',pe='#7a4526',t='corto'),
    dict(piel=('#8a5a3c','#6a4028'),ropa='#57b38c',ropa2='#327a5c',pan='#3a3f52',zap='#d8d2c8',pe='#1b1412',t='mono'),
    dict(piel=('#ffd9b8','#e0aa84'),ropa='#8b62c9',ropa2='#5f3f96',pan='#e8e2d4',zap='#8b62c9',pe='#e8b84a',t='cola'),
    dict(piel=('#c98d5f','#a5683f'),ropa='#3f8fc9',ropa2='#28608c',pan='#5b4636',zap='#2c2430',pe='#2b1d18',t='corto'),
    dict(piel=('#f6cdb0','#d79c7c'),ropa='#e78ab0',ropa2='#b85c84',pan='#54688c',zap='#ffffff',pe='#c4512c',t='cola'),
    dict(piel=('#a8734c','#855534'),ropa='#e0e4ea',ropa2='#9aa4b4',pan='#8c3f38',zap='#2c2430',pe='#3a2a22',t='mono')]
def vecino(i,negro=False):
    q=dict(VE[i%6]); pe,t=q.pop('pe'),q.pop('t')
    if negro: q.update(ropa='#2a2733',ropa2='#17151d',pan='#1f1d27',zap='#17151d')
    def ex(K,T,r):
        casco(K,r,pe)
        if t=='mono': bola((0,.05,.40),(.13,.13,.12),mat(pe,ru=.5,amb=.13),K,.012,n=18)
        if t=='cola': [tubo([(s*.25,.06,.05),(s*.36,.07,-.02),(s*.36,.05,-.22)],[.07,.085,.03],mat(pe,ru=.5,amb=.13),K,.012,n=12) for s in(-1,1)]
    def f(p,e='calma',w=.014,**k): return persona(p,e,tipo='pay',pelo=pe,extra=ex,w=w,**q,**k)
    return f
def pickett(p,e='serio',w=.014,**k):
    def ex(K,T,r):
        m=mat('#c9c4d8',ru=.6,amb=.16); casco(K,r,'#c9c4d8',al=1.20); bola((0,.03,.44),(.17,.16,.15),m,K,.012,n=20); [bola((s*.262,.0,.12),.085,m,K,.012,n=14) for s in(-1,1)]
        N_=mat('#8c1f4a',ru=.3,amb=.15); [tubo([(s*.104+.100*math.cos(a),-.285,-.012+.100*math.sin(a)) for a in np.linspace(0,tau,21)],.011,N_,K,0,n=6,sua=False) for s in(-1,1)]; tubo([(-.01,-.288,0),(.01,-.288,0)],.010,N_,K,0,n=6)
        [bola((.235*math.cos(a),-.02+.20*math.sin(a),.435),.036,mat('#fff6e6',ru=.25,brillo=.8,amb=.2),T,.007,n=10) for a in np.linspace(R(180),R(360),9)]
        torre([(-.50,.33,.27),(-.25,.27,.22),(.02,.205,.155)],mat('#6b2f7a',ru=.7,amb=.13),T,.013)
    return persona(p,e,tipo='pay',piel=('#f3c8ae','#cf9478'),ropa='#8a3f9c',ropa2='#f0c24a',pan='#e9c6b0',zap='#8c1f4a',pelo='#8d88a0',extra=ex,w=w,**k)
def gary(p,e='feliz',w=.014,**k):
    def ex(K,T,r):
        casco(K,r,'#3a2418',al=1.22,brillo=.7); m=mat('#3a2418',ru=.5,amb=.13); [tubo([(s*.006,-.272,-.140),(s*.07,-.275,-.150),(s*.13,-.245,-.125),(s*.15,-.235,-.085)],[.030,.030,.020,.008],m,K,.009,n=12) for s in(-1,1)]
        [bola((.0,-.150,z),.016,mat('#3f8fc9',amb=.2),T,.005,n=8) for z in(.08,.18,.28)]
    return persona(p,e,tipo='pay',piel=('#f0c096','#cf9468'),ropa='#f4f6fa',ropa2='#3f8fc9',pan='#2e3446',zap='#17151d',pelo='#3a2418',extra=ex,w=w,**k)
def cliente(p,e='helado',w=.014,**k):
    """medio pelo cortado: la mitad izquierda larga, la otra al ras"""
    def ex(K,T,r):
        casco(K,r,'#caa06a',al=1.055); m=mat('#c46a2a',ru=.5,amb=.14); g=np.random.default_rng(4)
        for el in(8,32,56,80):
            for az in(-170,-140,-112,-90): e_=R(el); a=R(az); d=V((math.cos(e_)*math.sin(a),-math.cos(e_)*math.cos(a),math.sin(e_))); b=V((d.x*r[0],d.y*r[1],d.z*r[2])); tubo([b,b+d*.10,b+d*.13+V((-.05,0,-.10-.12*(el<40)))],[.095,.085,.03],m,K,.012,n=12)
        tubo([(-.20,-.20,.20),(-.10,-.265,.215),(-.02,-.272,.235)],[.06,.06,.04],m,K,.012,n=12); torre([(-.62,.40,.32),(-.2,.33,.27),(.20,.25,.19),(.40,.12,.11)],mat('#e8f1f8','#7fb0d8',9,ru=.7,amb=.16,est=(1,0,0)),T,.014)
    return persona(p,e,tipo='pay',piel=('#ffd9b8','#e0aa84'),ropa='#e8f1f8',ropa2='#b9cfe2',pan='#54688c',zap='#2c2430',pelo='#c46a2a',extra=ex,w=w,**k)
def earl(p,e='calma',w=.016,joven=False,lonch=False,**k):
    B='#f2f0ea' if not joven else '#5a3b26'
    def ex(K,T,r):
        m=mat(B,ru=.7,amb=.18); casco(K,r,B,F=[(-180,-.16),(-100,-.10),(-84,.0),(-70,.10),(70,.10),(84,.0),(100,-.10),(180,-.16)],al=1.03); [tubo([(s*.006,-.272,-.130),(s*.08,-.280,-.155),(s*.15,-.245,-.200)],[.045,.044,.012],m,K,.010,n=14) for s in(-1,1)]
        Y_=mat('#f2b632',ru=.35,amb=.14,cap=.4); torre([(.115,.37,.36,0,-.03),(.135,.37,.36,0,-.03),(.15,.31,.29),(.24,.29,.27),(.34,.17,.16),(.37,.02,.02)],Y_,K,.013,ex=2); tubo([(0,-.30,.16),(0,-.25,.30),(0,-.02,.385),(0,.22,.30)],.026,Y_,K,.009,n=10)
        O_=mat('#ff8a2a',em=.35); [tubo([(s*.13,-.150,-.04),(s*.13,-.152,.20),(s*.11,-.115,h_-.05)],.022,O_,T,.006,n=8) for s in(-1,1) for h_ in(.44,)]
    return persona(p,e,tipo='pay',piel=('#f3c4a2','#cf9170'),ropa='#5b7fa8',ropa2='#3d587a',pan='#6b5a44',zap='#6b4a2c',pelo=B,extra=ex,w=w,**k)
# ---------- cosas
def sandwich(p,c=(0,0,0),s=1.,w=.010,rot=(0,0,0)):
    q=vac(p,c,rot,s); P_=mat('#e9b978','#d99f58',6,ru=.8,amb=.16); M_=mat('#fff0d0',ru=.9,amb=.2)
    for z in(0,.13): caja((0,0,z),(.44,.44,.07),P_,q,.03,w); caja((0,0,z+(.037 if z==0 else -.037)),(.40,.40,.006),M_,q,0,0)
    caja((0,0,.052),(.47,.46,.020),mat('#ffc93a',amb=.2),q,.005,w*.7); torre([(.066,.25,.25),(.074,.26,.25)],mat('#63b244',amb=.2),q,w*.7,ex=3); caja((.01,0,.085),(.42,.43,.022),mat('#e5867c',amb=.2),q,.008,w*.7); return q
def cartera(p,w=.010):
    """billetera abierta como libro, vacía"""
    q=vac(p); A_=mat('#8a4e2a','#6d3a1d',7,ru=.6,amb=.16); Z_=mat('#e9c892',amb=.25)
    for s in(-1,1):
        v=vac(q,(0,0,0),(-12,0,s*-24)); caja((s*.135,0,0),(.27,.030,.23),A_,v,.014,w); [caja((s*.135,-.018,z),(.22,.006,.006),Z_,v,0) for z in(-.09,.09)]; caja((s*.240,-.018,0),(.006,.006,.18),Z_,v,0)
    return q
def polilla(p,w=.006):
    q=vac(p); m=mat('#e9dfc8',ru=.8,amb=.25); tubo([(0,0,-.045),(0,0,.045)],[.014,.018],mat('#8a7a66',amb=.15),q,w,n=8); a=[]
    for s in(-1,1): h=vac(q); lamina([(0,-.03),(s*.10,-.065),(s*.135,.02),(s*.09,.085),(0,.035)],m,h,.006,w); bola((s*.085,-.005,.02),(.018,.004,.018),mat('#a8603a',amb=.2),h,0,n=10); a.append(h)
    return q,a
def billete(p,c,rot=(0,0,0),s=1.): q=vac(p,c,rot,s); caja((0,0,0),(.30,.006,.13),mat('#8fc98a',ru=.8,amb=.25),q,0,.006); torre([(-.001,.035,.035),(.001,.035,.035)],mat('#3f8a4a',amb=.2),vac(q,(0,-.005,0),(90,0,0)),0,ex=2); return q
def precio(p,t,w=.016): q=vac(p); caja((0,0,0),(1.05,.05,.78),mat('#fff6e2',ru=.6,amb=.24),q,.04,w); texto(t,(0,-.04,.10),.40,mat('#c62b22',amb=.3),q); texto('A STEP',(0,-.04,-.22),.20,mat('#1a1720',amb=.05),q); return q
def patineta(p,w=.01): q=vac(p); caja((0,0,.10),(.24,.72,.03),mat('#e0463c',ru=.5,amb=.16),q,.012,w); [bola((x,y,.045),(.03,.045,.045),mat('#f0c24a',amb=.2),q,w*.7,n=12) for x in(-.09,.09) for y in(-.25,.25)]; return q
def buzon(p,w=.016): q=vac(p); m=mat('#3f6fd0',ru=.4,amb=.15,cap=.4); return q,m
def sillabarbero(p,w=.016):
    q=vac(p); R_=mat('#c5352c',ru=.5,amb=.15,cap=.3); M_=mat('#aab3c4',ru=.25,brillo=1.,amb=.14); tubo([(0,0,.08),(0,0,.46)],.06,M_,q,w*.7); caja((0,0,.50),(.62,.56,.14),R_,q,.05,w); caja((0,.30,.92),(.60,.14,.76),R_,q,.06,w); [tubo([(s*.34,-.22,.72),(s*.34,.22,.72)],.045,R_,q,w*.7,n=10) for s in(-1,1)]; [(tubo([(0,0,.10),(.30*math.cos(a),.30*math.sin(a),.07)],.028,M_,q,w*.6,n=8),bola((.31*math.cos(a),.31*math.sin(a),.045),.045,mat('#17131d',amb=.1),q,w*.6,n=10)) for a in np.linspace(0,tau,6)[:-1]]; return q
def balde(p,c='#8f9097',w=.014): q=vac(p); m=mat(c,ru=.5,amb=.14); torre([(.0,.19,.19),(.02,.20,.20),(.40,.25,.25),(.42,.26,.26),(.44,.255,.255)],m,q,w,ex=2); return q
def ropero(p,w=.02): q=vac(p); m=mat('#9b6a48','#85573a',3,ru=.6,amb=.13,est=(6,6,1)); caja((0,0,1.10),(2.5,.95,2.05),m,q,.03,w); caja((0,0,2.16),(2.66,1.06,.09),m,q,.02,w); [(caja((s*.61,-.49,1.12),(1.14,.03,1.86),mat('#b07c56',ru=.6,amb=.15),q,.02,w*.6),bola((s*.11,-.53,1.1),.04,mat('#f0c24a',amb=.2),q,w*.5,n=10)) for s in(-1,1)]; return q
def banquito(p,pata=3,w=.014):
    q=vac(p); m=mat('#c58a4a','#a9713a',5,ru=.6,amb=.15); torre([(.60,.25,.25),(.62,.26,.26),(.67,.26,.26),(.69,.24,.24)],m,q,w,ex=2); P=[]
    for i in range(pata): a=tau*i/3+R(90); P.append(tubo([(.15*math.cos(a),.15*math.sin(a),.60),(.25*math.cos(a),.25*math.sin(a),.02)],.034,m,q,w*.8,n=10))
    return q,P
def lonchera(p,w=.01): q=vac(p); caja((0,0,0),(.30,.14,.20),mat('#d9473c',ru=.35,amb=.16,cap=.4),q,.03,w); tubo([(-.07,0,.10),(-.05,0,.15),(.05,0,.15),(.07,0,.10)],.014,mat('#aab3c4',amb=.14),q,w*.6,n=8); return q
def carta(p,c,rot,s=1.): q=vac(p,c,rot,s); caja((0,0,0),(.10,.006,.15),mat('#fffaf0',amb=.3),q,0,.005); return q
def escombro(n,c,r0,sem=3,t=(.10,.34),p=None):
    g=np.random.default_rng(sem); o=[]; m=[mat('#a6a7ad','#85868e',2.2,ru=.95,amb=.12,bump=.9),mat('#8f9097','#74757e',1.6,ru=.95,amb=.12,bump=.9)]
    for i in range(n): a=g.uniform(0,tau); r=r0*g.random()**.5; s=g.uniform(*t); b=caja((0,0,0),(s*1.6,s*1.2,s),m[i%2],p,s*.22,.014,seg=2); b.location=V(c)+V((r*math.cos(a),r*math.sin(a)*.6,s*.5)); b.rotation_euler=(g.uniform(-.4,.4),g.uniform(-.4,.4),g.uniform(0,3)); o.append(b)
    return o
def polvareda(n,c,r,sem=8,col='#cdb6aa',t=(.10,.30),p=None):
    g=np.random.default_rng(sem); m=mat(col,ru=1,amb=.30); q=vac(p,c); [bola((g.uniform(-r,r),g.uniform(-.4,.5),g.uniform(0,.16)),g.uniform(*t),m,q,0,n=12) for _ in range(n)]; return q
def lu(p,tono='dia',z=1.2,f=1.):
    """luces de estudio alrededor del personaje"""
    L=dict(dia=[((-2.5,-4,2.4),130,'#fff2e0',2.5)],ocaso=[((-2.6,-3.6,1.4),190,'#ffd9b0',2.),((3.2,1.5,2.),240,'#ff8a5a',1.6),((-3,1.6,1.4),190,'#a78bff',1.6)],anoche=[((-1.6,-3.6,1.4),170,'#ffe2c0',1.8),((-3,1.6,1.2),170,'#8f8bff',1.5),((3.,1.8,1.6),170,'#ff9a6a',1.5)],noche=[((1.4,-3.4,1.2),120,'#ffd9a8',1.6),((-3.,1.6,1.6),200,'#7fa0ff',1.6),((3.,1.8,1.4),130,'#9cb4ff',1.5)],bruma=[((-2.,-3.8,1.8),175,'#fff0dc',2.),((3,2,2),150,'#bcd2ff',2.),((-3,2,1.6),110,'#bcd2ff',2.)])[tono]
    v=vac(None,p)
    for q,e,c,t in L: o=area((q[0],q[1],q[2]+z-.2),(0,0,z),e*f,c,t); o.parent=v
    return v
def duo(i): return vecino(i)
