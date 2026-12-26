"""Armazón de las tomas: registro, cámara que se mueve, escenas comunes."""
import sys,json
from sets import *
import render as RR
TI=json.load(open('tiempos.json')); DU={i:(b-a)/24 for i,a,b in TI['tomas']}; INI={i:a/24 for i,a,b in TI['tomas']}
def voz(id_): f=[q for q in TI['frases'] if q[4]==id_]; return [(q[1]-INI[id_],q[2]-INI[id_]) for q in f]   # frases en segundos de la toma
def palabra(id_,w): return next(p[0]-INI[id_] for p in TI['palabras'] if INI[id_]-.01<=p[0]<INI[id_]+DU[id_] and w in p[2].lower())
from wave import open as _w
_v=_w('voz.wav'); _x=np.frombuffer(_v.readframes(_v.getnframes()),'<i2').astype(float)/32768; _sr=_v.getframerate()
def habla(id_,t): i=int((INI[id_]+t)*_sr); s=_x[max(0,i-900):i+900]; return min(1,(float(np.sqrt((s**2).mean()+1e-9))/.13)**.8) if len(s) else 0
def tocs(id_,off=.22,dt=.42): e=voz(id_)[-1][1]+off; return [e,e+dt,e+2*dt]
REG={}
def toma(n): 
    def d(f): REG[n]=f; return f
    return d
class Cam:
    def __init__(s,lens=30): s.o=cam((0,-5,1),(0,0,1),lens); s.c=s.o.data; s.c.dof.use_dof=True
    def pon(s,loc,al,lens,foco=None,ap=3.2,roll=0):
        loc,al=V(loc),V(al); q=(al-loc).to_track_quat('-Z','Y'); s.o.location=loc; s.o.rotation_euler=(q.to_matrix()@Matrix.Rotation(R(roll),3,'Z')).to_euler(); s.c.lens=lens; f=al if foco is None else V(foco); s.c.dof.focus_distance=max(.2,(f-loc).length); s.c.dof.aperture_fstop=ap
    def va(s,u,a,b,foco=None,ap=3.2,roll=0,lin_=False,mano=.0,t=0):
        """a,b=(loc,al,lens)"""
        k=u if lin_ else u*u*(3-2*u)*.7+u*.3; m=lambda i:V(a[i]).lerp(V(b[i]),k); d=V((sn(t*1.7)+.5*sn(t*3.9),sn(t*1.3+1),sn(t*2.1+2)+.4*sn(t*4.7)))*mano; s.pon(m(0)+d,m(1)+d*.5,a[2]+(b[2]-a[2])*k,foco,ap,roll)
def golpes(t,ts,f=26,dec=9): return sum(sn((t-q)*f*3)*math.exp(-(t-q)*dec) for q in ts if t>=q)
def polvo(fin,n=40,ts=(0,),sem=5,c='#a8977c',r0=(.006,.017),esp=.25,cae=1.6):
    """granos que caen del punto fin; devuelve función(t, fin)"""
    r=random.Random(sem); m=mat('Polvo'+c,c,1); G=[]
    for i in range(n): o=esfera('Po',(0,0,-99),r.uniform(*r0),m,nu=7,nv=5); G.append((o,r.choice(ts)+r.uniform(0,.35),V((r.gauss(0,esp),r.gauss(0,esp),r.uniform(-.05,.02))),V((r.gauss(0,.25),r.gauss(0,.25),r.uniform(-.2,.35))),r.uniform(.7,1.3)))
    def an(t,f=None,bucle=None):
        for o,t0,p,v,k in G:
            q=t-t0
            if bucle and q>0: q%=bucle
            o.location=(V(f or fin)+p+v*q+V((0,0,-cae*k*q*q))) if q>0 else V((0,0,-99))
    return an
def bocanada(p,ts,n=9,c='#fbf4e6',e=.16,sem=2,vel=.8,sube=.3):
    r=random.Random(sem); m=mat('Boca'+c,c,1,bump=.5,bumpe=9); G=[]
    for t0 in ts:
        for i in range(n): G.append((esfera('Bo',(0,0,-99),1,m,nu=14,nv=10),t0,V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,.6))).normalized(),r.uniform(.6,1.2)))
    def an(t):
        for o,t0,d,k in G:
            q=(t-t0)/.75
            if 0<=q<1: o.location=V(p)+d*vel*k*(1-(1-q)**3)+V((0,0,sube*q)); s=e*k*min(1,q*6)*(1-q)**.8+1e-4; o.scale=(s,s,s)
            else: o.location=(0,0,-99); o.scale=(1e-4,)*3
    return an
def emi(m,v): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v
def escobazo(g,E,fin,d,h1=.98,m1=1.58,m2=1.28,codo=(-1,-.2,-.6)):
    """escoba con las cerdas en fin, palo en dirección d (hacia las cerdas); las manos la siguen"""
    d=V(d).normalized(); fin=V(fin); E.location=fin-d*h1; E.rotation_mode='QUATERNION'; E.rotation_quaternion=d.to_track_quat('Z','Y'); bpy.context.view_layer.update(); iv=g.tor.matrix_world.inverted(); g.mano(1,iv@(fin-d*m1)); g.mano(-1,iv@(fin-d*m2),V(codo))
def farolito(g,s=-1,p=(-.38,-.24,-.12),e=16):
    fa=vac('Farol',p,g.tor); la=mat('Laton','#d9a441',.3,metal=.9); cil('b',(0,0,-.13),.075,.04,la,fa); cil('t',(0,0,.05),.075,.04,la,fa,r2=.03); esfera('lz',(0,0,-.04),(.055,.055,.075),mat('Llama','#ffb445',.5,em=14),fa); toro('as',(0,0,.13),.06,.008,la,fa,(R(90),0,0)); punto((0,0,-.04),e,'#ffa040',.06,fa)
    for i in range(6): a=tau*i/6; cil('v',(.066*cs(a),.066*sn(a),-.04),.006,.16,la,fa,nu=6)
    return fa
# ---- ambientes ----
NUB=[(-3.3,1.4,.95,.75),(4.4,5.2,1.3,1.3),(.55,5.0,1.25,.9),(7.6,10,1.6,1.5),(2.6,13,1.4,1.4),(-1.7,13,1.5,1.3)]
def dia(nubes=NUB,globos=True):
    mundo('#cfe3f2',.62); c=pueblo(); sol((-.55,.62,-.62),3.6,'#ffe3b8',5); N=[nube((x,y,zc(x,y)-z),e,i+1) for i,(x,y,z,e) in enumerate(nubes)]
    if globos:
        for x,y,q in((-1.15,.9,'#e8564c'),(-2.9,4.4,'#f2b63c'),(4.9,1.6,'#4aa39a'),(3.0,7.5,'#f2b63c'),(1.9,4.2,'#7a6bb5')): globo(x,y,q)
    return c,N
EST=[(1.5,.6),(-3.4,3.6),(-.9,5.2),(3.5,1.6),(5.2,5.6),(2.2,8.5),(-6.2,8.5),(7.5,11),(-1.8,12)]
def noche(estr=EST,nubes=((-2.9,1.6,1.5,.95),(4.0,3.6,1.7,1.1),(-4.8,8,1.6,1.3)),luzp=14,k=1):
    mundo('#5a60a8',.55*k); c=pueblo(True); sol((.35,.6,-.75),.55*k,'#8f9be0',8); mn=mat('AlgN','#b9b6dc',1,bump=.6,bumpe=9)
    for i,(X,Y,q,e) in enumerate(nubes): nube((X,Y,zc(X,Y)-q),e,i+1,mn)
    S=[]
    for i,(X,Y) in enumerate(estr):
        m=mat('Est%d'%i,'#ffd98a',.5,em=9); o=estrella((X,Y,zc(X,Y)-.42),.17,m,None,(0,R(8*i),0)); tubo('Hi',[(X,Y,zc(X,Y)-.25),(X,Y,zc(X,Y))],.01,mat('Hilo','#c9a46a',.8),nu=5); S.append((m,punto((X,Y-.25,zc(X,Y)-.5),luzp,'#ffcf7a',.12),o))
    return c,S
def lunota(M=(-1.5,-.9),rz=60,letrero=False,rx=6):
    H=zc(*M); m=V((M[0],M[1],H-1.22)); g=luna(m,1.16,(R(rx),0,R(rz)),.33); q=None
    if letrero:
        q=vac('Let',(0,-.20,-1.12),g); mm=pinta('CarC','#f3e2bd',.8,.08,1); bl('L1',(0,0,-.42),(1.75,.05,.56),mm,q,.03); pn=pinta('PintN','#28345c',.8)
        texto('Lt','LA LUNA',(0,-.035,-.29),.23,pn,q,.004,font='LilitaOne-Regular.ttf'); texto('Lt','NO SE TOCA',(0,-.035,-.54),.23,pn,q,.004,font='LilitaOne-Regular.ttf')
        for s in(-1,1): tubo('Cad',[(s*.72,0,-.16),(s*.62,.05,.16)],.014,mat('Laton','#d9a441',.3,metal=.9),q,nu=6)
    return g,m,q
def torre(B,alto=None,sem=9):
    """torre de sillas; devuelve (x,y,z) de arriba y la lista de alturas"""
    r=random.Random(sem); C=['#c8553f','#2f7f7a','#d99a2f','#3c6ea5','#8a5a9a','#5f8a4f']; x,y=B; H=alto or zc(*B); Z=[]
    for i in range(4): mesa(C[i%6],None,(x+(-.62 if i%2 else .62)*(i<2),y+(0 if i<2 else .1),0 if i<2 else .73*(i-1)),(0,0,R(r.uniform(-9,9))),(1.25,.9,.73))
    z=2.19; k=0
    while z<H-2.55:
        Z.append((x,y,z))
        if k==2: marimba(None,(x-.05,y,z),(R(1),R(-3),R(24))); d=.74
        elif k==5: mesa('#e2c08a',None,(x,y,z),(R(1),R(-2),R(14)),(1.1,.8,.6)); d=.6
        else:
            dos=k in(0,3)
            for s in((-.33,.33) if dos else (0,)): silla(C[(k+(s>0))%6],None,(x+s,y,z),(R(r.uniform(-2,2)),R(r.uniform(-3,3)),R(r.uniform(-40,40)+(180 if k%3==1 else 0))),1.05,k)
            d=.49
        z+=d; x+=r.uniform(-.06,.06); y+=r.uniform(-.05,.05); k+=1
    return x,y,z,Z
def guarda(t,s,j):
    if not j: return os.replace(t,s+'.png')
    from PIL import Image; Image.open(t).convert('RGB').save(s+'.tmp','JPEG',quality=97,subsampling=0); os.replace(s+'.tmp',s+'.jpg'); os.remove(t)
def main():
    n,out=sys.argv[1:3]; A=sys.argv[3:]; g=lambda k,d: A[A.index(k)+1] if k in A else d
    w,h,sp=map(int,g('--res','360,640,8').split(',')); i,k=map(int,g('--parte','0/1').split('/')); os.makedirs(out,exist_ok=True); NF=round(DU[n]*24); fr=[int(float(q)*(NF-1)) for q in g('--en','').split(',') if q]; fr=fr or [f for f in range(NF) if f%k==i]; ra=g('--rango',''); fr=list(range(*map(int,ra.split(',')))) if ra else fr; jp='--jpg' in A
    fr=[f for f in fr if not os.path.exists(f'{out}/{f:04d}.png') and not os.path.exists(f'{out}/{f:04d}.jpg')]
    if not fr: return
    limpiar(); random.seed(1); an=REG[n](DU[n]); S=lib.S; S.render.use_persistent_data=True; ex=getattr(an,'ex',0)
    if S.world: S.world.cycles.sampling_method='MANUAL'; S.world.cycles.sample_map_resolution=256
    if os.environ.get('HILOS'): S.render.threads_mode='FIXED'; S.render.threads=int(os.environ['HILOS'])
    for f in fr:
        t=f/24; an(t); bpy.context.view_layer.update(); tmp=f'{out}/tmp{f:04d}.png'; listo(tmp,w,h,sp,ex); guarda(tmp,f'{out}/{f:04d}',jp); print('CUADRO',n,f,flush=True)
