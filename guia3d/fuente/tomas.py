"""tomas.py TOMA salida/ [--muestra n | --lista a,b | --parte k/n] [--res w,h,spp] [--rapido]"""
import sys,os,json,time
from lib import *; import lib
S=limpiar(); lib.S=S
import personajes,lugares,criatura,real; personajes.S=lugares.S=criatura.S=real.S=S
from criatura import *; from real import *; from puente_real import *; from lugares_real import *; import lugares as LG
arg=lambda n,d: sys.argv[sys.argv.index(n)+1] if n in sys.argv else d
RAP='--rapido' in sys.argv; FPS=24; TI=json.load(open('tiempos.json')); TOMA=sys.argv[1]; F0,F1=next((a,b) for i,a,b in TI['tomas'] if i==TOMA); FR=TI['frases']
def fr(tx): return next(f for f in FR if f[3].startswith(tx))
def pa(w,desde=0): return next(p for p in TI['palabras'] if p[2].lower().strip('¿?¡!.,…')==w and p[0]>=desde)
def bo(q,f,k=1,s=0,asim=0): a=TI['boca'][q]; o,r=a[min(f,len(a)-1)]; return (min(1,o*k),s,r,asim)
def abre(q,f): a=TI['boca'][q]; return a[min(f,len(a)-1)][0]
def parp(t,seed,cada=2.7):
    k=0
    for i in range(40):
        g=random.Random(seed*100+i); c=(i+g.random()*.7)*cada; k=max(k,1-abs(t-c)/.10) if abs(t-c)<.10 else k
    return min(1,k*1.4)
def vivo(t,s=0,a=1): return (a*1.0*sn(t*1.3+s),a*.9*sn(t*.93+s*2),a*1.2*sn(t*.77+s*3))
def mas(*T): return tuple(sum(q) for q in zip(*T))
cam=D.cameras.new('Cam'); cam.sensor_fit='VERTICAL'; cam.sensor_height=36; cam.clip_end=30000; CO=D.objects.new('Cam',cam); S.collection.objects.link(CO); S.camera=CO; cam.dof.use_dof=True
def camara(loc,al,lens,f=5.6,foco=None,t=0,mano=1,rol=0):
    l=V(loc)+V((.008*sn(t*.9),0,.006*sn(t*1.3+1)))*mano; a=V(al)+V((.007*sn(t*.7+2),0,.005*sn(t*1.05)))*mano; CO.location=l; CO.rotation_euler=((a-l).to_track_quat('-Z','Y')@Quaternion((0,0,1),R(rol))).to_euler(); cam.lens=lens; cam.dof.aperture_fstop=f; cam.dof.focus_distance=(V(foco or al)-l).length
lz=lambda a,b,k: tuple(np.array(a,float)+(np.array(b,float)-np.array(a,float))*k)
# ---- poses de brazos con claves: K(T,(t,pose),(t,pose,dur)...)
def K(T,*k):
    r=dict(k[0][1])
    for q in k[1:]:
        u=ss(q[0],q[0]+(q[2] if len(q)>2 else .3),T); p=q[1]
        if u<=0: continue
        r={c:(lz(r[c],p[c],u) if c!='forma' else (p[c] if u>.45 else r[c])) for c in('pos','dedos','palma','polo','forma')}
    return r
P_=lambda pos,de,pa,fo,po: dict(pos=pos,dedos=de,palma=pa,forma=fo,polo=po)
REP=lambda s:P_((s*.37,-.17,.045),(-s*.35,-.9,-.35),(-s*.3,.2,-1),'suelta',(s,.6,.1))      # descansa sobre el flotador
SALUDA=lambda s:P_((s*.36,-.24,.44),(s*.1,-.25,1),(-s*.5,-1,.1),'abierta',(s*.8,.3,-.8))
PIDE=lambda s:P_((s*.35,-.30,.20),(s*.55,-.75,.35),(-s*.1,.35,1),'abierta',(s,.5,-.6))
ALTO=lambda s:P_((s*.40,-.22,.40),(s*.45,-.35,.9),(-s*.3,-.8,.5),'abierta',(s*.9,.3,-.8))
PUNTA=lambda s,d:P_((s*.24,-.36,.30),d,(-s*.2,.1,-1),'punta',(s,.4,-.7))
CABEZA=lambda s:P_((s*.235,-.12,.80),(-s*.55,.35,.75),(-s*.6,.8,-.3),'suelta',(s,.1,-.2))
CADERA=lambda s:P_((s*.30,.02,.06),(-s*.8,-.3,-.5),(-s*.4,.3,-.9),'suelta',(s,.5,.2))
# ---- brazos de Juanchi: rutas de 12 puntos que se interpolan
def ruta(P,n=12): P=np.array(P,float); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); u=np.linspace(0,L[-1],n); return np.stack([np.interp(u,L,P[:,i]) for i in range(3)],1)
def B_ALTO(t,s=1,a=0): w=.05*sn(t*5.5)*a; return ruta([(s*.26,-.12,.25),(s*.36,-.16,.40),(s*.42+w*.5,-.17,.58)]+[tuple(q) for q in rizo((s*.36+w,-.17,.62),.062,0,s*1.0,(1,0,0),(0,0,1),8)])
def B_PUNTA(d,t=0): d=V(d).normalized(); a=V((.22,-.16,.27)); return ruta([a,a+d*.12+V((.02,-.03,-.02)),a+d*.26,a+d*.40+V((0,0,.03)),a+d*.50+V((0,0,.055))])
def B_MAPA(e=0): return ruta([(-.21,-.17,.17),(-.25,-.27,.24),(-.21,-.355,.30),(-.15,-.385,.265),(-.13,-.375,.215)],8)
def B_CARA(t): return ruta([(.24,-.16,.24),(.31,-.27,.33),(.24,-.33,.44),(.17,-.345,.47),(.12,-.35,.455)])
def KB(T,*k):
    r=k[0][1]
    for q in k[1:]: r=r+(q[1]-r)*ss(q[0],q[0]+(q[2] if len(q)>2 else .35),T)
    return r
def tent(t,lista,a=1): return tuple((az+2.2*a*sn(t*1.1+i),l,g+.22*a*sn(t*1.6+i*1.7),r_+.10*a*sn(t*1.9+i*2.1)) for i,(az,l,g,r_) in enumerate(lista))
SUE=((8,1,.4,1),(52,1,-.6,1),(128,1,.6,1),(172,1,-.4,1),(318,.92,.8,1),(222,.92,-.8,1)); SUM=((4,.80,.5,.9),(60,.62,-.6,.8),(120,.62,.6,.8),(176,.80,-.5,.9),(300,.62,.8,.85),(240,.62,-.8,.85))
def estira(g,k): g.cu.scale=(1-.5*k,1-.5*k,1+k)
def mapa_de(P): m=mapa(P.cu,.86); return m
def pon_mapa(m,rot=(-10,4,-4),loc=(.02,-.375,.20)): m.location=loc; m.rotation_euler=[R(x) for x in rot]
# ---- maleta de cuero
def maleta(loc,rz=0):
    p=vac('Maleta',loc); p.rotation_euler=(0,0,R(rz)); g=G('CueroR'); q=g.P; c=g.mz(g.rg(g.ru(q,5,6),.3,.7),'#6e3f22','#94602f'); c=g.mz(g.rg(g.ru(q,18,7,.7),.56,.72,0,.6),c,'#3a2115'); c=g.mz(g.rg(g.ru(q,3,8,.7),.60,.72,0,.5),c,'#c09768'); g.fin(c,g.rg(g.ru(q,9,5),.3,.7,.42,.68),g.bu(g.ma('ADD',g.ma('MULTIPLY',g.vo(q,170),.5),g.ru(q,14,5)),.4,.004)); o=simple('CueroO','#2f1c12','#4a2d1c',12,.55,None,.3,.003); la=simple('Laton','#a5803a','#c9a552',30,.32); la.b.inputs['Metallic'].default_value=.9
    W,Dp,H=.80,.36,.40; b=caja('Mal',(0,0,H/2+.012),(W,Dp,H),g.m,p,.045); caja('MalU',(0,0,H/2+.012),(W+.006,.012,H+.006),o.m,p,.004)
    for s in(-1,1):
        caja('Cor',(s*.23,0,H/2+.012),(.045,Dp+.014,H+.014),o.m,p,.012); caja('Heb',(s*.23,-Dp/2-.012,H*.62),(.060,.010,.048),la.m,p,.004)
        for z in(.045,H-.02):
            for y in(-1,1): esfera('Esq',(s*(W/2-.035),y*(Dp/2-.035),z),(.045,.045,.040),la.m,p,nu=16,nv=10)
    tubo('Asa',[(-.09,0,H+.01),(-.07,0,H+.055),(.07,0,H+.055),(.09,0,H+.01)],.012,o.m,p,nr=20,nu=10) if 0 else None
    for x,z,cc,rz_ in((-.05,.26,'#d8442e',8),(.06,.14,'#1f8f8a',-10)): e=caja('Calcom',(x,-Dp/2-.003,z),(.13,.004,.085),simple('Cal'+cc,cc,'#efe0c0',25,.7).m,p,0); e.rotation_euler=(0,R(rz_),0)
    return p
ALM=.418
def oculta(raiz,si):
    for o in raiz.children_recursive: o.hide_render=si
def muta(nom,off): 
    m=D.materials.get(nom)
    if m: m.node_tree.nodes['MOV'].inputs[1].default_value=off
def aves(n,cx,cy,cz,r,e,sem=1):
    m=simple('AveM','#1b1a1c').m; L=[]
    AL=((.06,.13,-.13,0),(.55,.21,-.03,.10),(1.10,.12,-.06,.08),(1.62,-.14,-.17,-.01)); CP=((.44,0),(.30,.07),(0,.10),(-.30,.05),(-.52,.13),(-.52,-.13),(-.30,-.05),(0,-.10),(.30,-.07))
    FA=[(0,1,3,2),(2,3,5,4),(4,5,7,6),(8,9,11,10),(10,11,13,12),(12,13,15,14),tuple(range(16,25))]
    for i in range(n): L.append(malla('Ave',np.zeros((25,3)),FA,m,None,None,False))
    def f(t):
        for i,o in enumerate(L):
            g=random.Random(sem*10+i); a=t*.22*(1 if i%2 else .8)+g.uniform(0,6.28); c=V((cx+g.uniform(-9,9)+r*cs(a),cy+r*sn(a),cz+g.uniform(-3,4)+.8*sn(t*.5+i))); d=V((-sn(a),cs(a),0)); l=V((cs(a),sn(a),.18)).normalized(); up=V((0,0,1)); al=.10+.42*sn(t*7+i*2)*max(0,sn(t*.9+i*1.7)); E=e*.62
            v=[c+(l*(s_*x)+d*y+up*(z+al*x*x*.45))*E for s_ in(1,-1) for x,y0,y1,z in AL for y in(y0,y1)]+[c+(d*y+l*x)*E for y,x in CP]
            o.data.vertices.foreach_set('co',np.array([tuple(q) for q in v]).ravel()); o.data.update()
    return f
antes=lambda t:None
exec(open('escenas_anim.py').read())
# ---------- render ----------
def principal():
    w,h,spp=[int(x) for x in arg('--res','810,1440,24').split(',')]; sal=sys.argv[2]; os.makedirs(sal,exist_ok=True)
    if '--lista' in sys.argv: L=[int(x) for x in arg('--lista','').split(',')]
    elif '--muestra' in sys.argv: n=int(arg('--muestra','3')); L=[round(F0+(F1-1-F0)*(i+.5)/n) for i in range(n)]
    else: k,n=map(int,arg('--parte','0/1').split('/')); L=list(range(F0,F1))[k::n]
    c=S.cycles; S.render.engine='CYCLES'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.diffuse_bounces=2; c.glossy_bounces=3; c.transparent_max_bounces=8; c.transmission_bounces=4; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4; c.seed=7
    r=S.render; r.use_persistent_data=True; r.resolution_x,r.resolution_y,r.resolution_percentage=w,h,100; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - High Contrast'; S.view_settings.exposure=EX; r.image_settings.file_format='PNG'; r.fps=24
    for f in L:
        p=os.path.abspath(f'{sal}/{f:04d}.png')
        if os.path.exists(p): continue
        S.frame_set(f); a=time.time(); pose(f); q=p[:-4]+'.tmp.png'; r.filepath=q; bpy.ops.render.render(write_still=True); os.replace(q,p); print('CUADRO',TOMA,f,round(time.time()-a,1),flush=True)
if __name__=='__main__': principal()
