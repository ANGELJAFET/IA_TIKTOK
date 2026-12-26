"""Plaza, techo y cuarto de Si mientes, flotas (sacado de esc.py)."""
from nubes import *; from elenco_n import *; from render import *
LEJOS=dict(x=6,y=128,h=52,ra=46,z=-17)
def baranda(x0,x1,y,z=0,s=1):
    """baranda de piedra con balaustres"""
    m=piedra('PiedB','#cbbfa8','#e8dec8'); n=int(abs(x1-x0)/.34); [loft('Bal',[(z+.10,.075,.075,0),(z+.16,.045,.045,0),(z+.30,.085,.085,0),(z+.46,.045,.045,0),(z+.58,.07,.07,0)],m,None,14,loc=(x0+(x1-x0)*(i+.5)/n,y,0)) for i in range(n)]
    L=Lote(); L.caja(((x0+x1)/2,y,z+.05),(abs(x1-x0),.30,.12)); L.caja(((x0+x1)/2,y,z+.64),(abs(x1-x0)+.1,.30,.12)); k=max(1,int(abs(x1-x0)/3.2)); [L.caja((x0+(x1-x0)*i/k,y,z+.40),(.36,.36,.84)) for i in range(k+1)]; L.sale('BarM',m,.02); [esfera('BarB',(x0+(x1-x0)*i/k,y,z+.94),.15,m) for i in range(k+1)]
def quemada(s,y0,y1):
    """la escuela quemada: paredes negras, sin techo, vigas caídas"""
    X=s*(A.AN+A.AC); m=_quem(); L=Lote(); ym=(y0+y1)/2; al=random.Random(2)
    pts=[(y0-ym,0),(y0-ym,3.1),(y0-ym+.7,3.3),(y0-ym+1.3,2.5),(y0-ym+2.1,2.9),(y0-ym+3.,1.9),(y1-ym-1.6,2.6),(y1-ym-.8,3.5),(y1-ym,3.2),(y1-ym,0)]
    poly('Quem',pts,.4,m,None,(X+s*.2,ym,0),(0,0,R(90)),.02)
    for y,w,z,h in((ym-1.6,.95,.8,1.3),(ym+1.7,.95,.8,1.3),(ym+.05,1.15,.13,2.0)): bl('Hu',(X-s*.02,y,z+h/2),(.08,w,h),mat('HuecoV','#0d0a09',.95),None,0); [L.caja((X-s*.09,y+q*(w/2+.06),z+h/2),(.08,.10,h+.1)) for q in(-1,1)]
    for i in range(5): L.barra((X+s*.4,y0+.5+i*(y1-y0-1)/4,3.0-.4*(i%2)),(X-s*(.35+.3*(i%2)),y0+.9+i*(y1-y0-1)/4,1.3+1.1*(i%3)),.075,6)
    L.sale('Vig',mad('Quem','#1a1512','#3a2c24',.1),.01); ta=mad('Tabla','#8a6a48','#a98a62',.3); [bl('Tab',(X-s*.11,ym+.05,.7+.5*i),(.05,1.6,.16),ta,None,.01,(R(12*(-1)**i),0,0)) for i in range(3)]
    ti=bl('Let',(X-s*.12,ym+.05,2.75),(.08,2.3,.46),ta,None,.02,(R(-7),0,0)); texto('EscT','ESCUELA',(X-s*.17,ym+.05,2.75),.36,mat('LetE','#2a211c',.8),None,.004,(R(90),R(0),R(90) if s<0 else R(-90)))
def _quem():
    def f(): g=G('Quem'); P=g.P; z=g.eje(P,2); c=g.mz(g.rg(g.ru(P,.9,7,.65),.3,.7),'#c9b892','#dccfae'); h=g.ma('ADD',g.ma('MULTIPLY',g.ru(P,1.1,7,.65),3.2),g.ma('MULTIPLY',z,-.55)); c=g.mz(g.rg(h,1.35,.55),c,g.mz(g.ru(P,8,5),'#141110','#3a322c')); return g.fin(c,.95,g.bu(g.ru(P,14,7,.7),.5,.015)).m
    return wm('QuemM',f)
def losas(y0,y1,x0,x1,l=.62,sem=2):
    """piso de losas de barro y piedra, a cuadros en diagonal"""
    r=random.Random(sem); La,Lb=Lote(),Lote(); M=Matrix.Rotation(R(45),3,'Z'); n=int((abs(x1-x0)+abs(y1-y0))/l)
    for i in range(-n,n):
        for j in range(-n,n):
            p=M@V(((i+.5)*l,(j+.5)*l,0)); x,y=p.x+(x0+x1)/2,p.y+(y0+y1)/2
            if not(x0+.1<x<x1-.1 and y0<y<y1): continue
            (La if (i+j)%2 else Lb).caja((x,y,-.03+r.uniform(-.006,.006)),(l-.022,l-.022,.10),Matrix.Rotation(R(45+r.uniform(-.5,.5)),3,'Z')@Matrix.Rotation(R(r.uniform(-.5,.5)),3,'X'))
    La.sale('LosaA',wm('LosaA',lambda:_losa('LosaA','#b5674a','#cf8a63')),.012); Lb.sale('LosaB',wm('LosaB',lambda:_losa('LosaB','#d9c6a0','#ecdfc2')),.012); malla('TierraL',[(x0,y0,-.01),(x1,y0,-.01),(x1,y1,-.01),(x0,y1,-.01)],[(0,1,2,3)],tierra(),None,None,False)
def _losa(n,a,b):
    g=G(n); P=g.P; r=g.nd('ShaderNodeNewGeometry').outputs['Random Per Island']; c=g.mz(g.rg(r,0,1),a,b); c=g.mz(g.rg(g.ru(P,1.4,7,.65),.42,.72,0,.55),c,'#8a7660'); c=g.mz(g.rg(g.ru(P,14,6,.7),.55,.7,0,.35),c,'#5f5244'); return g.fin(c,g.rg(g.ru(P,3,5),.3,.7,.55,.85),g.bu(g.ru(P,18,7,.7),.35,.006)).m
def plaza(fondo_=True,noche_=False,casas=True,escuela=True):
    A.AN=4.6; A.ATRAS[0]=True; losas(-9,7.6,-A.AN,A.AN); [lajas(s,-9,7.6) for s in(-1,1)]; baranda(-A.AN-A.AC,A.AN+A.AC,7.75)
    m=roca(); bl('Peña',(0,-1,-8.1),(2*(A.AN+4.8),19,16),m,None,.8)
    if casas:
        [Casa(s,a,b,c,3.25+.35*sn(se*2.3),se,noche_,p,flores=fl) for s,a,b,c,se,p,fl in((1,-9,-3.6,'azul',3,'vpv',0),(1,-3.6,1.6,'ocre',6,'vpv',1),(1,1.6,7.2,'rosa',7,'vpv',1),(-1,-9,-4.4,'verde',5,'vp',0))]
        if escuela: quemada(-1,-4.2,2.2); Casa(-1,2.4,7.2,'crema',3.4,9,noche_,'pv',flores=1)
        buganvilia(A.AN+A.AC,1,2.0,3.2,2.4,3)
    if fondo_: CER.update(LEJOS); mar(-7.2,16,1500,az=(-70,70),hueco=lambda x,y: math.hypot(x-CER['x'],y-CER['y'])<40,det=200); cerro(); P=ciudad(n=300,noche=noche_); [cumulo((x,y,z),e,i,24) for i,(x,y,z,e) in enumerate(((-15,27,-4.,5.),(17,36,-4.5,6.),(-34,62,-5,10),(52,80,-5,12),(4,23,-5.2,3.2)))]; arboles_cerro(40,P=P); torre_iglesia(CER['x'],CER['y'],alt(CER['x'],CER['y'])-1,.95); return P
def pon(g,x,y,rz=0,z=.045,cab=None,oj=None,cej=None,bo=None):
    g.root.location=(x,y,z); g.root.rotation_euler[2]=R(rz)
    if cab: g.cab.rotation_euler=tuple(R(q) for q in cab)
    if cab and hasattr(g,'barba'): g.barba.rotation_euler=(R(-.95*max(0,cab[0])),0,0)   # la barba cuelga y no se mete en el pecho
    if oj: g.mira(*oj)
    if cej: g.cejas(*cej)
    if bo: g.boc(*bo)
    return g
def flotando(g,k=1): g.pie(-1,(-.13,.05*k,-.05*k),0,R(35*k)); g.pie(1,(.13,-.02*k,-.02*k),0,R(28*k))
def m_nube_n(): return m_nube('#5c6ca8','#8d9bd0',.05,900,'#26305c',.55,'NubeN')
def mundo_n(): mundo('#1b2650',.42)
def _mur_(n): return A._mur(n,'#b98a6a','#d0a486',None)
def lamp(g,p=(.40,-.16,.66)):
    fa=farolS((0,0,0),g.tor); [D.objects.remove(o) for o in list(fa.children) if o.name.startswith('as')]; asa=Tubo('Asa',mat('Laton','#d9a441',.3,metal=.9),g.tor,18,6); g.fa,g.asa=fa,asa; lleva(g,p); return fa
def lleva(g,p,bal=0):
    """la mano sostiene el asa; el farol cuelga por fuera del antebrazo"""
    p=V(p); g.mano(1,p,(.1,.7,-.6)); q=p+V((.135,-.075,-.17)); g.fa.location=q; g.fa.rotation_euler=(R(bal),0,0); g.asa.pon([q+V((-.055,0,.075)),q+V((-.07,.02,.13)),p+V((.045,-.03,.03)),q+V((.05,0,.15)),q+V((.055,0,.075))],[.008]*5)
exec(open('noche.py',encoding='utf-8').read())
exec(open('luna.py',encoding='utf-8').read())
def luna_n(): luna((-70,420,215),17,e=3.2)
CAE=('#c86a50','#8f3f30')
def telef(v,lx=.445,ly=-.10,lz=.27):
    """teléfono pegado a la oreja derecha, en coordenadas de la cabeza, y la mano por fuera"""
    bl('Cel',(lx,ly,lz),(.032,.14,.28),mat('CelN','#1b1d24',.25,coat=.5),v.cab,.014,(R(-38),R(4),R(-10)))
    bpy.context.view_layer.update(); q=v.tor.matrix_world.inverted()@v.cab.matrix_world@V((lx+.045,ly-.115,lz-.175)); v.mano(1,q,(1,.1,-.1))
def sudor(al):
    su=mat('Sudor','#8fcdf0',.05,coat=1)
    for x,y,z in((.215,-.318,.375),(-.265,-.300,.300)): esfera('Su',(x,y,z),(.017,.010,.024),su,al.cab,nu=16,nv=12)

def farolS(loc,p=None,e=26):
    fa=vac('Farol',loc,p); la=mat('Laton','#d9a441',.3,metal=.9); cil('b',(0,0,-.13),.075,.04,la,fa); cil('t',(0,0,.05),.075,.04,la,fa,r2=.03); esfera('lz',(0,0,-.04),(.055,.055,.075),mat('Llama','#ffb445',.5,em=16),fa); toro('as',(0,0,.13),.06,.008,la,fa,(R(90),0,0)); punto((0,-.12,-.04),e,'#ffa040',.08,fa); [cil('v',(.066*cs(tau*i/6),.066*sn(tau*i/6),-.04),.006,.16,la,fa,nu=6) for i in range(6)]; return fa
ZT=lambda y: 1.05+(y-3.4)*math.tan(R(16))
def techo(farol=False):
    """techo de tejas de noche, con la ciudad encendida al fondo"""
    noche('#1d3170','#060a20',1.,1.4,0.,None,'#3b5aa8'); CER.update(LEJOS); wm('NubeM',lambda:m_nube_n()); m=m_nube_n(); mar(-7.2,16,1500,az=(-60,60),m=m,hueco=lambda x,y: math.hypot(x-CER['x'],y-CER['y'])<40,det=160); cerro(); P=ciudad(n=300,noche=True); luces_ciudad(P,12); torre_iglesia(CER['x'],CER['y'],alt(CER['x'],CER['y'])-1,.95)
    tejas('Techo',9,7,tejaR(),None,(0,3.4,1.05),(R(16),0,0),.27,.36,4); tejas('Techo',9,7,tejaR(),None,(0,3.5,1.05),(R(16),0,R(180)),.27,.36,5); bl('Tb',(0,.0,-.15),(9,7,.1),mad('Osc','#4a2f1e','#6d4830',.2),None,0,(R(16),0,0)); tubo('Cum',[(-4.6,3.45,1.12),(0,3.45,1.08),(4.6,3.45,1.12)],.15,tejaR(),None,nr=20,nu=12)
    ch=_mur_('Chi'); bl('Chim',(2.0,2.2,1.1),(.7,.7,2.2),ch,None,.03); bl('ChimT',(2.0,2.2,2.25),(.9,.9,.14),ch,None,.03); bl('ParT',(0,3.4,-4.2),(8.4,11.6,6.6),ch,None,.03)
    sol((.45,.55,-.6),1.7,'#a9bcff',2); luna_n()
def plaza_dia(h=26,az=215,c='#ffdcae',**k): RL.cielo(h,az,.15,.40,1.,2.,5.4,c); return plaza(**k)
def fuego(L,luz=260):
    """llamas (x,y,z,alto) con brasas; devuelve función(t)"""
    M=[mat('Llam%d'%i,c,.6,em=e) for i,(c,e) in enumerate((('#ff6400',.42),('#ff9000',.9),('#ffc800',2.0)))]; [setattr(q.node_tree.nodes['Principled BSDF'].inputs['Base Color'],'default_value',(.03,.006,0,1)) for q in M]; r=random.Random(5); G_=[]; B_=[]
    for x,y,z,h in L:
        for j in range(5):
            dy=(j-2)*.26*h**.5+r.uniform(-.06,.06); hh=h*(1-.22*abs(j-2))*r.uniform(.75,1.05); dx=r.uniform(-.10,.10)
            for k in range(3):
                e=(1,.70,.42)[k]; N_=9; pts=[(0,0,.12*i_/1.) for i_ in range(N_)]; o=Tubo('Llama_',M[k],None,16,10); G_.append((o,hh*e,r.uniform(0,6),r.uniform(5,8),V((x+dx+.09*k,y+dy,z)),k))
    P_=[punto((x+.9,y,z+.8),luz,'#ff8a35',.5) for x,y,z,h in L[::2]]
    for i in range(80): x,y,z,h=r.choice(L); rr=r.uniform(.010,.022); B_.append((esfera('Brasa',(0,0,-99),rr,M[1],nu=6,nv=4),V((x,y+r.uniform(-.5,.5),z)),r.uniform(0,2.4),V((r.uniform(-.2,.9),r.gauss(0,.4),r.uniform(1.2,2.4))),rr))
    def an(t):
        for o,h,f,w,p,k in G_:
            H=h*(.86+.16*sn(t*w+f)+.10*sn(t*w*2.3+f)); q=[]; rs=[]
            for i in range(7): u=i/6; q.append(p+V((.05*u*sn(t*w-u*4+f),.16*h*u*sn(t*w*1.1-u*5+f*2),H*u))); rs.append(max(.004,h**.6*(.26,.30,.27,.20,.13,.06,.004)[i]*(1-.10*k)*(1,.72,.45)[k]))
            o.pon(q,rs)
        for o,p,f,v,rr in B_: q=(t+f)%2.4; o.location=p+v*q+V((.15*sn(q*5+f),.1*sn(q*4+f),0)); s=1-q/2.4; o.scale=(max(1e-4,s*rr),)*3
        for i,l in enumerate(P_): l.data.energy=luz*(1+.22*sn(t*13+i*2)+.13*sn(t*29+i))
    return an
def plaza_noche(quema=True,luz=1.7,k=1.):
    noche('#22336c','#070b22',k,1.2,0.,None,'#3b5aa8'); wm('NubeM',lambda:m_nube_n()); P=plaza(noche_=True); luces_ciudad(P,12); sol((.45,.55,-.6),luz,'#a9bcff',2); luna_n(); X=-(A.AN+A.AC)
    return fuego([(X-.05,-3.55,1.0,1.1),(X-.25,-3.0,2.9,2.0),(X+.02,-.95,.25,1.5),(X-.25,-1.6,2.3,1.7),(X-.25,-.2,2.0,2.3),(X-.05,.7,1.0,1.1),(X-.25,1.4,2.9,1.8)]) if quema else (lambda t:None)
