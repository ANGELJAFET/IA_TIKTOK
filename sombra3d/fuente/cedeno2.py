"""Cedeño más real: comedores de bloque pintado, postes, focos, mesas plásticas, lanchas y palmeras; atardecer con color."""
from real import *; import lib, calle as K, lugares as LG, lugares_real as LR
def silla(m,loc,rz):
    p=vac('Silla',loc); p.rotation_euler=(0,0,R(rz)); L=Lote()
    for x in(-1,1):
        for y in(-1,1): L.barra((x*.21,y*.20,0),(x*.17,y*.16,.43),.018,7)
        L.barra((x*.17,.17,.43),(x*.18,.24,.84),.016,7); L.barra((x*.21,-.18,.43),(x*.22,-.17,.63),.014,6); L.barra((x*.22,-.17,.63),(x*.19,.20,.65),.018,6)
    L.caja((0,0,.435),(.40,.40,.022)); [L.caja((k*.066,.215+.02*(1-abs(k)/2),.66),(.045,.014,.34),Matrix.Rotation(R(-9),3,'X')) for k in(-2,-1,0,1,2)]; L.caja((0,.245,.84),(.38,.022,.05)); o=L.sale('SillaM',m,.006); o.parent=p; return p
def mesa(m,loc,mantel=None):
    p=vac('Mesa',loc); cil('MesT',(0,0,.72),.44,.03,m,p,nu=36); cil('MesP',(0,0,.36),.045,.70,m,p,nu=12); [tubo('MesQ',[(0,0,.10),(.30*cs(a),.30*sn(a),.02)],[.03,.018],m,p,nr=4) for a in np.linspace(0,tau,4,False)]
    if mantel:
        v=[]; N=72
        for r_,z in((0,.742),(.30,.742),(.445,.741),(.455,.70),(.47,.55),(.485,.42)):
            for i in range(N): a=tau*i/N; k=max(0,(.74-z)/.32); v.append((r_*(1+.06*k*sn(a*9))*cs(a),r_*(1+.06*k*sn(a*9))*sn(a),z))
        malla('Mantel',v,rejilla(N,6),mantel,p)
    return p
def focos(a,b,n=12,fl=.5,e=9.):
    a,b=V(a),V(b); q=[a+(b-a)*t+V((0,0,-fl*(1-(2*t-1)**2))) for t in np.linspace(0,1,n*2+1)]; ne=K.pinta('CableN','#161514',.6); L=Lote(); [L.barra(q[i],q[i+1],.007,5) for i in range(2*n)]; m=mat('Foco','#ffcf86',.3,em=e)
    for i in range(1,2*n,2): L.barra(q[i],q[i]-V((0,0,.05)),.012,6); esfera('Foc',q[i]-V((0,0,.085)),(.030,.030,.040),m,None,nu=12,nv=8)
    L.sale('CabF',ne)
def candela(p,loc):
    cil('Can',V(loc)+V((0,0,.06)),.028,.12,mat('Cera','#f6ecd4',.5,sss=.3),p,nu=16); f=esfera('Llama',V(loc)+V((0,0,.155)),(.012,.012,.030),mat('LlamaM','#ffb54a',.3,em=30),p,nu=12,nv=8); return f
def cedeno2(rap=False,manana=False):
    LR.cedeno_real(rap); S_=lib.S; r=random.Random(8); K.W_.clear()
    quita=[o for o in S_.collection.objects if o.parent is None and ((o.name.split('.')[0]=='Ram' and o.location.y<20) or (o.name.split('.')[0]=='Casa' and o.location.y<30))]
    for o in [c for p in quita for c in p.children_recursive]+quita: D.objects.remove(o,do_unlink=True)
    ant=(K.XI,K.XD,K.BI,K.BD); K.XD=6.0; K.BD=4.65; q=K.Cuadra(); A=lambda n,a,b,z=None,**k: K.muro('Mu'+n,a,b,z,z0=.15,**k)
    K.comercio(q,1,8.2,16.4,3.3,A('A_c','#38a7a4','#2b8a88','#f1e6c8',hz=1.0),3,1,1.5,('CorB','#7d8f86')); K.rotulo('r_comedor',1,12.3,3.72,5.4,.95,.12)
    K.comercio(q,1,17.2,25,6.0,A('B_c','#efd9a2','#d8bd80','#b5442f',hz=1.0),3,2,1.2,('CorE','#c9b89a')); K.rotulo('r_lico',1,21,3.75,4.6,.92,.14); K.comercio(q,1,26,33,3.2,A('C_c','#e98f6d','#cf7453','#6d2f24'),3,1,1.2)
    K.tinaco(1,23,6.8); K.tinaco(1,9.4,4.1); K.rotulo('m_baleada',1,8.75,1.95,.66,.66,.15,marco=False); K.rotulo('k0',1,16.0,1.75,.52,.37,.145,marco=False); q.sale(); K.postes((7.0,27,47),-1)
    # techo de zinc oxidado al frente del comedor, con palos y mesas
    zi=K.lamina('ZincC','#a9aba6','#8a8078','#7a4a2a',1.); pa=D.materials['PaloR']; nu=170; v=[(x,8.4+7.8*i/(nu-1),z+.020*sn(i*7.8/(nu-1)*tau/.13)) for x,z in((2.75,2.42),(4.6,2.85)) for i in range(nu)]; malla('ZincF',v,rejilla(nu,2,False),zi,None,None,False); L=Lote()
    for y in(8.6,11.2,13.8,16.0): L.barra((2.95,y,-.2),(2.95+r.uniform(-.04,.04),y,2.46),.055,9,.048); L.barra((2.8,y,2.42),(4.7,y,2.84),.035,7)
    L.barra((2.95,8.3,2.42),(2.95,16.3,2.42),.04,8); L.sale('PalosF',pa); ro=K.pinta('PlasR','#c8262b',.35); az=K.pinta('PlasA','#1f5fb0',.35); bl=K.pinta('PlasB','#eeece4',.35)
    for i,(x,y,m) in enumerate(((3.7,9.8,bl),(3.6,12.5,ro),(3.75,15.0,bl),(1.9,17.8,az))):
        z=.17; mesa(m,(x,y,z)); [silla(m,(x+.62*cs(R(a)),y+.62*sn(R(a)),z),a-90+r.uniform(-14,14)) for a in((180,0) if i%2 else (200,20,110))]
    focos((2.85,8.3,2.40),(2.85,16.2,2.40),14,.22); focos((4.92,7.0,4.4),(2.4,.9,3.6),12,.55); focos((2.4,.9,3.6),(2.85,8.3,2.44),12,.5); L=Lote(); L.barra((2.4,.9,-.3),(2.42,.9,3.7),.050,9,.040); L.sale('PaloFo',pa)
    LG.lancha(-1.0,14.8,.02,-10,1.05); LG.lancha(.3,20.5,.10,16,1.0); hi=K.pinta('Hielera','#d8453a',.35); caja('Hiel',(4.45,10.9,.42),(.42,.70,.42),hi,None,.03); caja('HielT',(4.45,10.9,.66),(.45,.73,.08),bl,None,.02)
    K.XI,K.XD,K.BI,K.BD=ant
def luz_tarde(): cielo(6.5,-19,.15,.85,1.0,3.7,4.4,'#ffb469',col_nube=('#8f6f8e','#ffc48e'),halo=1.4,est=(.6,1.4,0),tinte='#ffd9b8')
