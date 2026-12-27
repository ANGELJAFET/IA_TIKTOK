"""Armazón de El pueblo de los muñecos: calle con vida, carretilla empujada, gestos y dibujo de cuadros."""
from elenco_m import *
import base3 as B3
from base3 import toma,REG,DU,INI,voz,palabra,habla,TI,Cam,bocanada,golpes,emi
MUDA=float(np.abs(B3._x).max())<.001
UP=lambda: bpy.context.view_layer.update()
def hb(id_,t,q=None):
    f=[x for x in TI['frases'] if x[4]==id_ and (q is None or x[0]==q)]; den=any(a-INI[id_]-.03<t<b-INI[id_]+.03 for _,a,b,_,_ in f)
    if not den: return 0.
    v=habla(id_,t); return v if not MUDA else (.55+.45*sn(t*23))
def ver(O,si):
    for o in O: o.hide_render=not si
def todo(o): return [o,*o.children_recursive] if hasattr(o,'children_recursive') else []
def muestra(o,si):
    """prende o apaga un grupo respetando lo que ya estaba escondido"""
    for q in todo(o):
        if '_oc' not in q: q['_oc']=int(q.hide_render)
        q.hide_render=bool(q['_oc']) or not si
def rebote(t,t0,d=.32):
    """escala al aparecer de golpe: 0 antes, se pasa y asienta"""
    q=(t-t0)/d
    return 0. if q<=0 else 1.+ .30*math.exp(-q*3.2)*sn(q*9.)*(q>.0) if q>.25 else q/.25*1.12
def aparece(o,t,t0,e=1.): k=rebote(t,t0); muestra(o,k>0); k=max(k,.01); o.scale=(e*(2-k if k<1.6 else .6)**.5*min(1,k*3),e*(2-k if k<1.6 else .6)**.5*min(1,k*3),e*k)
def a_mano(g,s,P,codo=None): g.mano(s,g.tor.matrix_world.inverted()@V(P),codo)
def mezc(a,b,u): u=ss(0,1,u); return tuple(x+(y-x)*u for x,y in zip(a,b))
# ---------- lugares
def calle(tarde=0.,parada_=True,cedros=170,sem=3,jiz=True,noche=False,lluvia=False,hojas=420,casas=True,xl=1.72):
    cielo_m(tarde,noche,lluvia); fondo_m(noche,cedros,sem); calle_m_(.0 if not lluvia else 1.,casas,hojas=hojas)
    if parada_: parada(); letrero(xl,-.45,-20)
    if jiz: jizo(-1.85,1.0,24,1.); muro_piedra(-1.95,1.9,-1.95,3.7,.7,1)
def fila(L,pose=baja_,n='Fil'):
    """muñecos: [(tipo,x,y,rz)] o con pose propia en el quinto lugar"""
    O=[]
    for q in L: k,x,y,rz=q[:4]; m=munequito(k,n+'Mun'); (q[4] if len(q)>4 else pose)(m); m.root.location[:2]=(x,y); m.root.rotation_euler[2]=R(rz); O.append(m)
    return O
def multitud(L,z=0.):
    """copias baratas: [(tipo,x,y,rz)]"""
    B={}
    for k,x,y,rz,*zz in L:
        if k not in B: B[k]=munequito(k,'BasMun'); baja_(B[k]); B[k].root.location=(300+k*3,300,0)
        copia(B[k],x,y,zz[0] if zz else z,rz)
class Empuje:
    """la carretilla con Haru y quien la empuja; todo cuelga de s.o, que se mueve por la calle"""
    def __init__(s,quien,tela=False,x=0,y=0,rz=0,h=True):
        s.o=vac('Emp',(x,y,0)); s.o.rotation_euler[2]=R(rz); s.c=carretilla(s.o); s.q=quien; s.x,s.y=x,y
        if quien: quien.root.parent=s.o; quien.root.location=(0,1.06+.24*quien.alto*quien.w,0)
        if h: s.h=haru(tela); s.h.root.parent=s.c.o; en_carre(s.h)
    def manos(s,al=.0,atras=0.):
        UP(); M=s.c.o.matrix_world; [a_mano(s.q,k,M@V((k*.27,.955,.605)),(k,.35,-.35)) for k in(-1,1)]
    def anda(s,t,v=.9,f=2.6,inc=8,sube=7.):
        """avanza hacia la cámara (-Y local)"""
        s.o.location=V((s.x,s.y,0))+s.o.rotation_euler.to_matrix()@V((0,-v*t,0)); s.c.ru.rotation_euler=(v*t/.2,0,0); g=s.q; camina(g,t,f,.17,.08,manos=False,inc=inc); b=.010*abs(sn(t*f*math.pi)); s.c.o.rotation_euler=(R(sube)+.012*sn(t*f*6.28),.012*sn(t*f*3.14),0); s.c.o.location=(0,0,.0+b); s.manos()
def en_carre(h):
    """Haru sentado en el cajón, tieso"""
    h.root.location=(0,.10,0); estira(h,.40,.318,.115,.29); h.root.location[1]=.10; manos_h(h)
def tieso(h,t,rx=0,ry=0): h.cab.rotation_euler=(R(rx),R(ry),0)
def parpadea(h,t,ts): h.parp(max([pul(t,q,q+.07,.06) for q in ts]+[0]))
def luz_calle(p,e=170,c='#ffe0b6'): return llave(p,e,c,(-1.8,-3.,2.1),1.5)
def lluvia_(n=520,caja_=((-3.5,3.5),(-4.5,2.),(0,5)),sem=3,v=9.):
    r=random.Random(sem); L=Lote(); P=[]; m=mat('Gotas','#dfe9ef',.2,em=.55,alfa=.55); O=[]
    for k in range(4):
        L=Lote(); [L.barra((x,y,z),(x-.02,y,z+.16),.0035,3) for x,y,z in [(r.uniform(*caja_[0]),r.uniform(*caja_[1]),r.uniform(0,2.5)) for _ in range(n//4)]]; o=L.sale('Lluv',m); O.append((o,r.uniform(0,1)))
        q=o.copy(); lib.S.collection.objects.link(q); O.append((q,None))
    sp=[]; me=mat('Salpi','#eaf2f6',.2,em=.5)
    for i in range(46): sp.append((toro('Salp',(r.uniform(*caja_[0]),r.uniform(*caja_[1]),.015),.05,.005,me,None,nu=14,nv=5),r.uniform(0,.5)))
    def an(t):
        for i in range(0,len(O),2): z=-((t*v+O[i][1]*2.5)%2.5); O[i][0].location[2]=z; O[i+1][0].location[2]=z+2.5
        for o,f in sp: u=((t+f)%.5)/.5; e=.2+1.2*u; o.scale=(e,e,max(.05,1-u))
    return an
# ---------- dibujo
def brillo(a,b):
    from PIL import Image as I, ImageFilter as F
    x=I.open(a).convert('RGB'); v=np.asarray(x).astype(np.float32)/255; w=v.shape[1]; m=np.clip((v.max(2)-.84)/.16,0,1)**1.6; g=I.fromarray((v*m[...,None]*255).astype('uint8')); o=np.zeros_like(v)
    for r,k in((.006,.14),(.022,.12),(.07,.14)): o+=np.asarray(g.filter(F.GaussianBlur(w*r))).astype(np.float32)/255*k
    y=1-(1-v)*(1-np.clip(o,0,1)); I.fromarray((np.clip(y,0,1)*255).astype('uint8')).save(b,quality=96)
def dibuja(n,out,w,h,sp,fr):
    NF=round(DU[n]*24); fr=range(NF) if fr is None else fr; fr=[f for f in fr if f<NF and not os.path.exists(f'{out}/{f:04d}.jpg')]
    if not fr: return
    os.makedirs(out,exist_ok=True); limpiar(); lib._M.clear(); random.seed(1); an=REG[n](DU[n]); S=lib.S; S.render.use_persistent_data=True
    if S.world: S.world.cycles.sampling_method='MANUAL'; S.world.cycles.sample_map_resolution=256
    if os.environ.get('HILOS'): S.render.threads_mode='FIXED'; S.render.threads=int(os.environ['HILOS'])
    an(max(0,fr[0]-1)/24); UP()
    for f in fr:
        t=f/24; r=an(t); ex=r if isinstance(r,(int,float)) else .1; UP(); tmp=f'{out}/tmp{f:04d}.png'; listo(tmp,w,h,sp,ex,'AgX - Punchy'); brillo(tmp,f'{out}/{f:04d}.part.jpg'); os.replace(f'{out}/{f:04d}.part.jpg',f'{out}/{f:04d}.jpg'); os.remove(tmp); print('CUADRO',n,f,flush=True)
def main():
    """toma carpeta --res w,h,m --parte i/k --en .1,.5"""
    n,out=sys.argv[1:3]; A=sys.argv[3:]; g=lambda k,d: A[A.index(k)+1] if k in A else d; w,h,sp=map(int,g('--res','216,384,3').split(',')); i,k=map(int,g('--parte','0/1').split('/')); NF=round(DU[n]*24); en=g('--en',''); ra=g('--rango',''); dibuja(n,out,w,h,sp,[int(float(q)*(NF-1)) for q in en.split(',')] if en else list(range(*map(int,ra.split(',')))) if ra else [f for f in range(NF) if f%k==i])
