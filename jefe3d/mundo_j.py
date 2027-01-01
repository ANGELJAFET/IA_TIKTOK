"""El jefe dormido: carro por dentro y por fuera, espejos, tablero, casa y bosque, con piezas que se mueven"""
import runpy
from jefe import *
EX.update(calla=E(ci=.040,ce=.0,ex=1.10,ey=1.22,pu=.60,mw=.030,mh=.0,mc=.1,mx=0),traga=E(ci=.055,ce=-.004,ex=1.14,ey=1.35,pu=.40,mw=.046,mh=.0,mc=-1.0,mof=-.012),
 reoj=E(ci=.045,ce=.0,cd=.03,ex=1.12,ey=1.22,pu=.50,mx=-1.5,mw=.046,mh=.0,mc=-.9),arriba=E(ci=.060,ce=.020,ex=1.14,ey=1.38,pu=.46,mx=-.5,my=1.25,mw=.040,mh=.0,mc=-.7),abajo=E(ci=.045,ce=-.004,ex=1.10,ey=1.22,pu=.55,mx=-.5,my=-1.1,mw=.046,mh=.016,mc=-.7),
 despierto=E(ci=-.050,ce=.022,ex=1.06,ey=1.10,ls=.16,la=.8,pu=.48,mw=.056,mh=.0,mc=-.8))
SEN=dict(EX['duerme'])
# ---------- gente en el carro
MP=dict(pies=((-.12,-.62,.0),(.12,-.62,.0)),rod=((-.13,-.42,.50),(.13,-.42,.50)))
class Mateo:
    """Mateo sentado al volante; der = mano derecha de la pantalla suelta (x,y,z)"""
    def __init__(s,x=.40,vol_=True,zv=.79): s.a=Actor(persona,None,(x,.02,0)); s.a.se=.2; s.v=volante(None,(x,-.44,zv)) if vol_ else None
    def pon(s,t,e,cab=(0,0,0),alza=.1,mira=None,der=None,izq=None,dz=0.,dedd=(.75,-.55,.15),pald=(-.3,-.6,-.75),**k):
        h=.44; br=(brazo(-1,izq or (.235,-.40,.275),h),brazo(1,der or (.235,-.40,.275),h,polo=(.4,.3,-.9) if der else None))
        s.a.v.location[2]=dz+.006*math.sin(t*9); s.a.pon(t,e,br=br,H=.56,C=1.0,cab=cab,alza=alza,mira=mira,dedos=((.35,-.45,.55),dedd if der else (-.35,-.45,.55)),palma=((.3,-.9,-.3),pald if der else (-.3,-.9,-.3)),**MP,**k); return s
class Jefe:
    def __init__(s,x=-.34,y=1.24,z=.03,g=-4): s.v=vac(None,(x,y,z),(0,g,0)); s.x0=(x,y,z); s.sc=0
    def pon(s,t,e='duerme',cab=(6,-7,0),habla=None,mece=1.,tel=False,ins=(0,0,0)):
        borra(s.v); e=boca(gesto(e,t),t,habla); r=.008*math.sin(t*2.6)
        c=(cab[0]+mece*2.2*math.sin(t*2.1),cab[1]+mece*3.2*math.sin(t*1.5+.6),cab[2]); B=vac(s.v,ins)
        T,K=hombre(B,e,H=.50,C=.94+r,cab=c,br=(((-.36,-.10,.14),(-.085,-.30,.02)),((.36,-.10,.14),(.085,-.33,.04))),pies=((-.15,-.55,0),(.15,-.55,0)),rod=((-.15,-.45,.42),(.15,-.45,.42))); anillo(T,(.06,-.395,.055)); s.T,s.K=T,K; return s
def corre_luces(t,L,v,a,b):
    """objetos que pasan de a hacia b en y, y vuelven a empezar"""
    for o,y0 in L: o.location[1]=a+((y0-a)+v*t)%(b-a)
def ciudad(y=4.,n=70,sem=4,lejos=16.,arr=0.):
    g=np.random.default_rng(sem); M=[luzm('#ffb54a',2.6),luzm('#5fd0e6',1.6),luzm('#ff5a48',1.6),luzm('#ffe6b0',2.2)]; L=[]
    for i in range(n): x=g.uniform(.6,7)*g.choice((-1,1)); q=vac(None,(0,0,0)); bola((x,0,g.uniform(.6,4.2)+arr),g.uniform(.04,.11),M[int(g.choice(4,p=(.5,.2,.1,.2)))],q,0,n=8); L.append((q,y+g.uniform(0,lejos)))
    return lambda t,v=7.: corre_luces(t,L,v,y,y+lejos)
def pinos(y=3.6,n=46,sem=5,lejos=16.,sep=1.7,ancho=6.,cl='#173a38'):
    g=np.random.default_rng(sem); m=mat('#1c2f35',amb=.05); h=mat(cl,ru=.9,amb=.05); L=[]
    for i in range(n):
        x=g.uniform(sep,ancho)*(1 if i%2 else -1); q=vac(None,(0,0,0)); e=g.uniform(.8,1.35); tubo([(x,0,-.4),(x,0,2.2*e)],[.15*e,.07],m,q,.02,n=8)
        for j in range(4): torre([(0,(.95-.17*j)*e,(.95-.17*j)*e),(.95*e,.03,.03)],h,vac(q,(x,0,(.55+.55*j)*e)),.02,n=14,ex=2)
        L.append((q,y+lejos*i/n+g.uniform(0,.3)))
    return lambda t,v=2.2: corre_luces(t,L,v,y,y+lejos)
class Barre:
    """luces de la calle que cruzan las caras, de adelante hacia atrás"""
    def __init__(s,f=1.,p=1.05): s.p=p; s.L=[area((k*2.3,-2.5,2.9),(k*.1,.5,1.2),0,c,.45) for k,c in((1,'#ffae52'),(-1,'#ffb765'))]; s.f=f
    def __call__(s,t,am=1.,des=0.):
        for i,l in enumerate(s.L):
            u=((t+des)/s.p+.5*i)%1; y=-2.6+5.4*u; l.location[1]=y; l.rotation_euler=(V((0,y*.55+.2,1.2))-V(l.location)).to_track_quat('-Z','Y').to_euler(); l.data.energy=330*s.f*am*math.sin(math.pi*u)**1.6
def frente(noche_=True,zv=.79,jx=-.34,esp='esp_duerme',bosq=False,cel=True):
    """vista desde el parabrisas. Devuelve lo que se mueve"""
    (noche if not bosq else (lambda:noche('#3c7088',.14)))(); carro_dentro(); caja((0,.55,.03),(2.3,3.3,.06),mat('#15181f',amb=.08),None,.01,0); o=type('O',(),{})(); o.m=Mateo(zv=zv); o.j=Jefe(jx); o.fo=pinos() if bosq else ciudad(); o.b=None if bosq else Barre()
    o.es=espejo_frente(esp if not bosq else 'esp_bosque',.9 if bosq else 1.); o.q=vac(None)
    if cel: o.cel=vac(None,(0,-.95,.97)); celular(o.cel,(0,0,0),(-14,0,168),.8); tubo([(.0,-.93,.95),(.0,-.86,.90),(.0,-.90,.78)],.022,mat('#15181f',amb=.08),None,.009,n=8)
    o.lc=area((.02,-.80,.86),(.38,0,1.15),0,'#9fdcff',.35)
    if bosq: o.l1=area((2.6,-1.6,2.4),(.4,.1,1.2),110,'#6ea6ff',1.); o.l2=area((-2.4,-.6,2.2),(-.3,1.2,1.2),100,'#6ea6ff',1.); o.l3=area((.4,-3.4,2.2),(.3,.3,1.2),75,'#b4cdff',2.)
    else: o.l1=area((-2.6,-1.4,2.4),(-.3,1.2,1.1),110,'#4fc3d8',1.2); o.l2=area((.9,2.6,2.0),(0,.6,1.2),40,'#5ad0e0',.8); o.l3=area((1.2,-3.0,2.4),(.3,.1,1.2),70,'#ffc27a',1.6)
    return o
RE=AQ+'/'
def imagen2(f,em): return imagen(RE+f+'.jpg',em)
def espejo_frente(f='esp_duerme',em=1.0):
    """retrovisor con el jefe reflejado"""
    q=vac(None,(-.02,-.50,1.76)); caja((0,.02,0),(.62,.06,.235),mat('#20242e',ru=.4,amb=.12),q,.05,.014); tubo([(0,.03,.10),(0,.08,.20)],.02,mat('#20242e',amb=.1),q,.01,n=8); s=vac(q)
    for n,e in(('esp_duerme',em),('esp_bosque',em)):
        if f==n and os.path.exists(RE+n+'.jpg'): plano_img(s,RE+n+'.jpg',.55,.18,-.0165,e)
    return q
def plano_img(p,f,a,h,y,em=1.,r=.03):
    k=10; P=[]; 
    for cx,cz,a0 in((a/2-r,h/2-r,0),(-a/2+r,h/2-r,90),(-a/2+r,-h/2+r,180),(a/2-r,-h/2+r,270)): P+=[(cx+r*math.cos(R(a0+90*i/k)),cz+r*math.sin(R(a0+90*i/k))) for i in range(k+1)]
    me=D.meshes.new('P'); me.from_pydata([(x,y,z) for x,z in P],[],[tuple(range(len(P)))]); u=me.uv_layers.new(); [setattr(u.data[i],'uv',(P[l.vertex_index][0]/a+.5,P[l.vertex_index][1]/h+.5)) for i,l in enumerate(me.loops)]; me.materials.append(imagen(f,em)); o=D.objects.new('P',me); G.S.collection.objects.link(o); o.parent=p; return o
# ---------- espejos de cerca: marco con hueco y, atrás, lo que se ve
def marco(a,h,c,r=.16,g=.07,fondo='#0c2330',w=.022,lat=6.):
    """tapa con hueco de a por h en y=0; deja ver lo de atrás solo por el hueco"""
    out=box_(a,h,r); big=Polygon([(-lat,-lat),(lat,-lat),(lat,lat),(-lat,lat)]); lamina_h(big,out,mat(fondo,amb=.9,nie=False) if isinstance(fondo,str) else fondo,.01,0,.02); lamina_h(out.buffer(g),out,mat(c,ru=.35,amb=.14,brillo=.6),.07,w,-.02)
def box_(a,h,r):
    from shapely.geometry import box as bx
    return bx(-a/2+r,-h/2+r,a/2-r,h/2-r).buffer(r,12)
def lamina_h(ext,hue,m,gr,w,y):
    """lámina con hueco: triangula y da grueso"""
    import shapely
    P=ext.difference(hue); T=[t for t in shapely.constrained_delaunay_triangles(P).geoms]; v=[];f=[];ix={}
    def i_(p,yy):
        k=(round(p[0],5),yy,round(p[1],5)); 
        if k not in ix: ix[k]=len(v); v.append((p[0],yy,p[1]))
        return ix[k]
    for t in T:
        q=list(t.exterior.coords)[:3]; f.append([i_(p,y-gr/2) for p in q]); f.append([i_(p,y+gr/2) for p in q[::-1]])
    for an in [P.exterior]+list(P.interiors):
        c=list(an.coords)
        for a,b in zip(c,c[1:]): f.append([i_(a,y-gr/2),i_(b,y-gr/2),i_(b,y+gr/2),i_(a,y+gr/2)])
    return obj(v,f,m,None,w,False,'Marco')
def espejo_cerca(ojos=False,bosq=False):
    """el retrovisor llena el cuadro: el jefe se ve adentro; arriba el techo, abajo la noche"""
    noche('#3c7088' if bosq else '#3f6f86',.14 if bosq else .18); A,H_=1.30,.62; marco(A,H_,'#20242e',.17,.065,'#123040' if not bosq else '#0e2733')
    caja((0,-.05,1.36),(6,.25,1.5),mat('#2b2f3c',ru=.7,amb=.12),None,.06,.02); tubo([(0,-.03,.36),(0,-.08,.66)],.05,mat('#20242e',ru=.4,amb=.12),None,.018,n=12)
    o=type('O',(),{})(); g=np.random.default_rng(3); o.bo=[]
    if not bosq:
        M=[luzm('#ffb54a',2.6),luzm('#5fd0e6',1.6),luzm('#ff5a48',1.6)]
        for i in range(34): q=bola((0,-.03,0),.03,M[int(g.integers(3))],None,0,n=10); o.bo.append((q,g.uniform(-1.6,1.6),g.uniform(.25,1.),g.random()))
    else:
        h=mat('#0a1b22',amb=.5,nie=False)
        for i in range(16): x=-1.9+.25*i+g.uniform(-.06,.06); q=vac(None,(x,-.025,-1.32+g.uniform(-.1,.1))); lamina([(-.20,0),(.20,0),(.10,.22),(.16,.20),(.07,.42),(.11,.40),(0,.72),(-.11,.40),(-.07,.42),(-.16,.20),(-.10,.22)],h,q,.01,0); o.bo.append((q,x,1.,g.random()))
    o.j=Jefe(.14,1.02,-1.13,0); c=mat('#4a2b2f',ru=.5,amb=.10,brillo=.5); d=mat('#33201f',amb=.08); caja((0,1.62,-.50),(3.2,.24,1.1),c,None,.09,.016); [caja((x,1.49,-.50),(.02,.02,.9),d,None,0,0) for x in(-.9,-.5,-.1,.3,.7)]; caja((-.95,1.2,-.45),(.2,.5,1.4),mat('#2b2f3c',amb=.1),None,.05,.016)
    o.fo=(ciudad(4.5,46,9,10,-1.) if not bosq else None); o.pf=pinos(4.2,26,8,7,.2,4.) if bosq else None
    o.la=area((1.5,.4,1.0),(.16,1.3,0),0,'#ffae52',.5); o.lb=area((-1.7,.3,.9),(.16,1.3,0),46,'#4fc3d8' if not bosq else '#58b6dc',1.); o.lf=area((0,-3,1.5),(0,0,0),60,'#7fb8d0',2.); return o
# ---------- tablero con reloj y celular
def tablero(img=None):
    noche(); T_=mat('#232733',ru=.6,amb=.10); caja((0,.55,-.35),(5,1.6,.9),T_,None,.16,.022); caja((-.52,-.24,.04),(.80,.10,.34),mat('#0d1117',ru=.25,amb=.06,brillo=.7),None,.05,.016); [caja((-.52+.19*i,-.27,-.22),(.13,.06,.07),mat('#3a4050',amb=.12),None,.02,.010) for i in(-1,0,1)]
    o=type('O',(),{})(); o.fo=ciudad(3.,80,6,14,-.6); vd=luzm('#7dffb0',2.2); o.h=[texto(s,(-.52,-.30,.04),.26,vd) for s in('1:59','2:00')]; o.c=vac(None,(.42,-.42,.20)); q=vac(o.c,(0,0,0),(-8,0,-6)); caja((0,.03,0),(.50,.06,.94),mat('#14161d',ru=.3,amb=.1),q,.06,.014); o.pa=[plano_img(vac(q),RE+f+'.jpg',.45,.89,-.0035-.0005*i,1.15,.05) for i,f in enumerate(('pan_negro','pan_hora','pan_boss'))]; tubo([(.42,-.30,.10),(.42,-.10,-.02)],.04,mat('#15181f',amb=.08),None,.012,n=10)
    o.lc=area((.42,-.75,.25),(-.3,-.1,0),0,'#7fe8ff',.5); o.l=area((-2,-2.4,1.8),(0,0,0),46,'#4fc3d8',1.5); o.b=area((2.2,-1.5,1.6),(0,0,0),0,'#ffae52',.4); return o
def ver(L,i): [setattr(q,'hide_render',k!=i) for k,q in enumerate(L)]
# ---------- afuera
def auto(p,c='#12161c',w=.022,prend=True):
    """carro negro visto de frente, mira hacia -Y; devuelve faros"""
    q=vac(p); M_=mat(c,ru=.22,amb=.10,cap=.7,brillo=.7); V_=mat('#16384a',ru=.1,amb=.30,brillo=.9); torre([(.30,.92,2.25),(.42,1.0,2.35),(.72,1.0,2.35),(.92,.94,2.20),(1.0,.86,2.05)],M_,q,w,ex=5); torre([(.96,.84,1.35,0,.25),(1.15,.80,1.20,0,.28),(1.48,.66,.92,0,.32),(1.56,.55,.75,0,.32)],M_,q,w,ex=4)
    obj([(-.70,-.97,1.06),(.70,-.97,1.06),(.58,-.66,1.46),(-.58,-.66,1.46)],[(0,1,2,3)],V_,q,.010,False)
    for x,cc in((-.30,'#0c1620'),(.28,'#0c1620')): bola((x,-.80,1.16),(.13,.05,.15),mat(cc,amb=.02),q,0,n=14)
    for k in(-1,1):
        for y in(-1.35,1.35): tubo([(k*.80,y,.34),(k*.98,y,.34)],.34,mat('#0d0d12',amb=.05),q,w*.8,n=24); bola((k*1.0,y,.34),(.03,.17,.17),mat('#9aa4b4',ru=.25,amb=.14,brillo=.9),q,.008,n=14)
    caja((0,-2.33,.60),(1.0,.06,.20),mat('#0a0c10',amb=.04),q,.02,.010); [caja((-.4+.1*i,-2.36,.60),(.02,.03,.17),mat('#aab3c4',ru=.2,amb=.14),q,0,0) for i in range(9)]; caja((0,-2.35,.40),(1.7,.08,.06),mat('#aab3c4',ru=.2,amb=.14),q,.02,.008)
    f=[bola((k*.70,-2.30,.66),(.17,.07,.12),luzm('#f4fbff',6.) if prend else mat('#8fa6b4',amb=.1),q,.012,n=18) for k in(-1,1)]; return q,f
def puente():
    niebla('#16323f',.012,.8); cielo([(0,'#2a6074'),(.22,'#15394c'),(1,'#081420')],'#3f6f86',.22,1.,('#2a5a6a',.35),2.2,(1,1,3)); obj([(-3.4,-20,0),(3.4,-20,0),(3.4,120,0),(-3.4,120,0)],[(0,1,2,3)],mat('#2c343d','#252c34',1.2,ru=.35,amb=.07,brillo=.6),liso=False); obj([(-90,-20,-6),(90,-20,-6),(90,160,-6),(-90,160,-6)],[(0,1,2,3)],mat('#0d2c3a',ru=.15,amb=.10,brillo=.8),liso=False)
    M_=mat('#b5432f',ru=.5,amb=.16); ra=vac(None); ba=mat('#e9e2c8',amb=.3); [caja((0,-10+i*5,.006),(.14,2.0,.01),ba,None,0,0) for i in range(24)]
    for s in(-1,1):
        caja((s*3.3,40,.45),(.10,120,.10),M_,None,.02,.02); [caja((s*3.3,-8+i*2.2,.22),(.08,.08,.46),M_,None,0,.014) for i in range(40)]
        for y in(14,46): tubo([(s*3.5,y,-5),(s*3.5,y,11)],.32,M_,None,.05,n=12)
        for y0,y1 in((-18,14),(14,46),(46,78)): P=[(s*3.5,y0+(y1-y0)*u,.9+10*(2*u-1)**2) for u in np.linspace(0,1,13)]; tubo(P,.08,M_,None,.025,n=8); [tubo([(x,y,z),(x,y,.4)],.025,M_,None,.010,n=6,sua=False) for x,y,z in P[1:-1]]
    for y in(14,46): [caja((0,y,z),(7.2,.4,.5),M_,None,.04,.04) for z in(6.2,10.2)]
    g=np.random.default_rng(8); M=[luzm('#ffb54a',2.4),luzm('#5fd0e6',1.5),luzm('#ffe6b0',2.)]; [(caja((x,95+g.uniform(0,10),h/2-4),(5.,4,h),mat('#123240',amb=.25),None,0,0)) for x in range(-44,46,6) for h in(g.uniform(8,24),)]; [bola((g.uniform(-44,44),92,g.uniform(-2,15)),g.uniform(.15,.30),M[int(g.integers(3))],None,0,n=8) for _ in range(110)]
def persona_lejos(p,c='#060a0e',linterna=True,s=1.):
    """silueta con linterna"""
    q=vac(p,s=s); m=mat(c,ru=1,amb=.0,brillo=0); bola((0,0,1.56),(.15,.14,.19),m,q,0,n=18); torre([(.35,.25,.16),(.8,.22,.15),(1.2,.25,.15),(1.33,.14,.11),(1.42,.07,.07)],m,q,0); [tubo([(k*.10,0,.5),(k*.11,0,.02)],[.09,.07],m,q,0,n=10) for k in(-1,1)]; tubo([(-.22,0,1.22),(-.30,-.03,.95),(-.28,-.02,.65)],[.075,.06,.05],m,q,0,n=10); tubo([(.22,0,1.22),(.34,-.12,1.02),(.22,-.34,1.10)],[.075,.06,.05],m,q,0,n=10); tubo([(.22,-.30,1.10),(.22,-.50,1.12)],[.035,.055],mat('#20262e',amb=.05),q,0,n=10); return q

def reflejos():
    """fotos chicas del jefe para el retrovisor visto de frente"""
    import sys
    for n,e in(('esp_duerme','duerme'),('esp_bosque','duerme')):
        bq=n=='esp_bosque'; nueva(); noche(*(('#3c7088',.14) if bq else ())); o=Jefe(.0,0,0,0); c=mat('#4a2b2f',ru=.5,amb=.10,brillo=.5); caja((0,.62,.62),(3.2,.24,1.1),c,None,.09,.016); (pinos(3.5,30,8,7,.2,4.)(0,0) if bq else ciudad(3.5,46,9,10)(.3)); area((1.5,-1.4,2.0),(0,0,1.1),22 if bq else 60,'#6ea6ff' if bq else '#ffae52',.5); area((-1.7,-1.4,2.),(0,0,1.1),40 if bq else 60,'#6ea6ff' if bq else '#4fc3d8',1.); o.pon(.3,e,cab=(0,0,0)); k=Cam(); k.pon((-.25,-2.2,1.22),(-.25,0,1.20),104); ajusta(1100,360,24); G.S.camera.data.sensor_fit='VERTICAL'; G.S.render.filepath=RE+n+'.jpg'; bpy.ops.render.render(write_still=True)
if __name__=='__main__': reflejos()
