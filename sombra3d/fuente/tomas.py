"""tomas.py TOMA salida/ [--parte k/n] [--res w,h,spp] | tomas.py --hoja salida/ T1,T2 [--muestra n] [--choques]"""
import sys,os,json,time
from lib import *; import lib
S=limpiar(); lib.S=S
from sitios import *; from teo import *; from bestia import *; import sitios,teo as TE,bestia
arg=lambda n,d: sys.argv[sys.argv.index(n)+1] if n in sys.argv else d
FPS=24; TI=json.load(open('tiempos.json')); XT={i:(a,b) for i,a,b in TI['tomas']}; RAP='--rapido' in sys.argv; REG={}; PJ=[]
def toma(*n):
    def d(f): [REG.__setitem__(q,f) for q in n]; return f
    return d
BOCA=TI['boca']
def bo(q,T,k=1.,s=0.,asim=0.): a=BOCA[q]; f=max(0,min(len(a)-1,round(T*FPS))); o,r=a[f]; return (min(1,o*k),s,r,asim)
def fr(id_): f=next(x for x in TI['frases'] if x[4]==id_); return f[1],f[2]
def pa(w,desde=0): return next(p[0] for p in TI['palabras'] if p[2].lower().strip('¿?¡!.,…')==w and p[0]>=desde-.01)
def parp(t,sem,cada=2.6):
    k=0
    for i in range(80): g=random.Random(sem*100+i); c=(i+g.random()*.7)*cada; k=max(k,1-abs(t-c)/.10) if abs(t-c)<.10 else k
    return min(1,k*1.4)
def vivo(t,s=0,a=1.): return (a*1.0*sn(t*1.3+s),a*.9*sn(t*.93+s*2),a*1.2*sn(t*.77+s*3))
mas=lambda *T: tuple(sum(q) for q in zip(*T)); lz=lambda a,b,k: tuple(np.array(a,float)+(np.array(b,float)-np.array(a,float))*k)
su=lambda k:k*k*(3-2*k)
def tem(t,a=1.,f=1.): return a*(sn(t*41*f)+.6*sn(t*67*f+1)+.4*sn(t*97*f+2))/2   # temblor
P_=lambda pos,de,pa_,fo,po=None: dict(pos=pos,dedos=de,palma=pa_,forma=fo,polo=po or ((1 if pos[0]>0 else -1)*.8,.3,-.7))
def K_(T,*k):
    """poses con claves (t,pose[,dur])"""
    r=dict(k[0][1])
    for q in k[1:]:
        u=ss(q[0],q[0]+(q[2] if len(q)>2 else .3),T); p=q[1]
        if u<=0: continue
        r={c:(lz(r[c],p[c],u) if c!='forma' else (p[c] if u>.45 else r[c])) for c in('pos','dedos','palma','polo','forma')}
    return r
CAE=lambda s,x=.24:P_((s*x,-.05,-.05),(s*.05,-.25,-1),(-s,0,0),'suelta')
ALTO=lambda s:P_((s*.30,-.26,.42),(s*.15,-.3,1),(-s*.3,-1,.1),'abierta')
ABRE=lambda s:P_((s*.45,-.10,.40),(s,-.2,.25),(0,-1,.2),'abierta',(s*.2,.6,-1))
PECHO=lambda s:P_((s*.05,-.21,.25),(-s*.9,-.25,.35),(0,1,.1),'abierta')
BURLA=lambda s:P_((s*.34,-.30,.28),(s*.4,-.7,.5),(-s*.2,.1,1),'abierta')
SENTADO={-1:((-.10,-.40,0),0),1:((.10,-.42,0),0)}; PIES={-1:((-.09,-.03,0),0),1:((.09,.04,0),0)}
def camina(t,f=1.7,l=.17,h=.07):
    p=t*f*math.pi; return {s:((s*.085,-l*cs(p+(0 if s>0 else math.pi)),max(0,h*sn(p+(0 if s>0 else math.pi)))),-14*max(0,sn(p+(0 if s>0 else math.pi)+.5))) for s in(-1,1)},.012*abs(cs(p)),3*sn(p),p
class Act:
    """envuelve a un personaje: respira, parpadea y conserva mancha de contacto"""
    n=0
    def __init__(g,p,nom,suelo=None,contac=True): g.p=p; g.nom=nom; Act.n+=1; g.s=Act.n*3; p.root['de']=nom; marca(p,nom); g.c=contacto([p],suelo) if contac else (lambda:None)
    def __call__(g,T,root,**k):
        a=k.pop('vida',.7); k['cab']=mas(vivo(T,g.s,a),k.get('cab',(0,0,0))); k['par']=max(parp(T,g.s),k.get('par',0)) if k.get('parpadea',1) else k.get('par',0); k.pop('parpadea',0); k.setdefault('pies',PIES); k.setdefault('R_',CAE(-1)); k.setdefault('L_',CAE(1)); ax=getattr(g.p,'aparta',0)
        for q in('R_','L_'):
            p=k[q]
            if ax and p['pos'][2]<.02 and p['forma']=='suelta' and .15<abs(p['pos'][0])<ax: k[q]=dict(p,pos=((1 if p['pos'][0]>0 else -1)*ax,)+tuple(p['pos'][1:]))   # manos fuera de la falda o el abrigo
        g.p.pon(T,root,**k); g.c()
    def mano(g,s): return g.p.mw[s]
def marca(p,nom):
    L=[p.root,p.pe]+[d['m'] for d in p.br.values()]+[z for _,z in p.pier.values()]; O=[o for r in L for o in r.children_recursive]+L+[d[k].o for d in p.br.values() for k in('manga','ante','puno') if d[k]]+[T.o for T,_ in p.pier.values()]
    for o in O: o['de']=nom
def T_(suelo=None,som=False,**k): g=teo(**k); sin_sombra(g,not som); return Act(g,'teo',suelo)
def B_(tipo,e=1.,**k):
    b=Bestia(tipo,e,**k); b.root['de']=tipo
    for o in b.root.children_recursive: o['de']=tipo
    return b
def en_mano(o,g,s=-1,a=.085,b=.05,rot=None,dz=0):
    T,de,pal=g.p.mw[s]; e=g.p.root.scale[0]; o.location=T+de*a*e+pal*b*e+V((0,0,dz))
    if rot is not None: o.rotation_euler=[R(x) for x in rot]
cam=D.cameras.new('Cam'); cam.sensor_fit='VERTICAL'; cam.sensor_height=36; cam.clip_end=30000; cam.clip_start=.03; CO=D.objects.new('Cam',cam); S.collection.objects.link(CO); S.camera=CO; cam.dof.use_dof=True; EX=[0.]
def C(t,D_,a,b=None,foco=None,ap=4.,rol=0,mano=.006,suave=.35,golpe=0):
    """cámara de a=(pos,mira,lente) a b en la toma; mano: pulso"""
    b=b or a; u=min(1,t/max(.01,D_)); k=u*(1-suave)+su(u)*suave; d=V((sn(t*1.9)+.5*sn(t*4.3),sn(t*1.4+1),sn(t*2.3+2)+.5*sn(t*4.9)))*mano+V((tem(t,1),0,tem(t+3,1)))*golpe; l=V(lz(a[0],b[0],k))+d; m=V(lz(a[1],b[1],k))+d*.6; CO.location=l; CO.rotation_euler=((m-l).to_track_quat('-Z','Y')@Quaternion((0,0,1),R(rol))).to_euler(); cam.lens=a[2]+(b[2]-a[2])*k; cam.dof.aperture_fstop=ap; cam.dof.focus_distance=max(.15,(V(foco or tuple(m))-l).length)
def esc(o,si=True):
    for q in [o]+list(o.children_recursive): q.hide_render=si
def pan(p=None,e=1.):
    """pan dulce (semita)"""
    o=vac('Pan',(0,0,0),p); o.scale=(e,)*3; esfera('PanM',(0,0,0),(.085,.075,.045),mat('PanM','#c98a4a',.75,bump=.5,bumpe=40,ruido=.3),o); 
    for q in(-1,0,1): tubo('PanA',[(-.06,.02*q*2-.0,.030),(0,.04*q,.050),(.06,.02*q*2,.030)],.007,mat('PanA','#f3e3c4',.9),o,nr=12,nu=6)
    return o
def marca_r(o): o['r0']=o.scale[0] if o.scale[0]<.9 else 1.; return o
def esc3(o,a,b,c): r=o['r0']; o.scale=(a*r,b*r,c*r)
def lagrima(n,c='#bfe4ff',em=.6): return [marca_r(esfera('Lag',(0,0,-99),.012,mat('Lagr'+c,c,.05,coat=1,em=em),nu=12,nv=8)) for _ in range(n)]
def chispas(n,c,r=(.004,.011),sem=1): g=random.Random(sem); m=mat('Chis'+c,c,.5,em=5); return [(marca_r(esfera('Chi',(0,0,-99),g.uniform(*r),m,nu=8,nv=6)),V((g.gauss(0,1),g.gauss(0,1),g.gauss(0,1))).normalized(),g.uniform(.4,1.)) for _ in range(n)]
def vuela(L,t,p,vel=1.2,cae=1.5,dur=.7):
    for o,d,k in L:
        q=t/dur/k
        o.location=V(p)+d*vel*k*(1-(1-min(1,q))**2)*dur-V((0,0,cae*t*t*.5)) if 0<=q<1 else V((0,0,-99)); s=max(.01,1-q) if 0<=q<1 else .01; esc3(o,s,s,s)
for m_ in('esc_calle','esc_interior','esc_noche'):
    if os.path.exists(m_+'.py'): exec(open(m_+'.py').read())
# ---------- render ----------
def ajusta(w,h,spp):
    c=S.cycles; S.render.engine='CYCLES'; c.device='CPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.05; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=3; c.diffuse_bounces=2; c.glossy_bounces=1; c.transparent_max_bounces=10; c.transmission_bounces=2; c.denoising_prefilter='ACCURATE'; c.denoising_quality='HIGH'; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4; c.seed=7
    r=S.render; r.use_persistent_data=True; r.resolution_x,r.resolution_y,r.resolution_percentage=w,h,100; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; r.image_settings.file_format='PNG'; r.fps=24
def una(tid):
    random.seed(1); np.random.seed(1); EX[0]=.5; return REG[tid](tid,(XT[tid][1]-XT[tid][0])/FPS)
LUZ_=dict(A=.30,B=0.,C=.20,D=.30,E=.45,F=.25,G=.42,H=.30,I=.35,J=.35)   # más luz para verse bien en el teléfono
def pinta_(p,tid,pose,f):
    a=time.time(); t=(f-XT[tid][0])/FPS; pose(t,f/FPS); bpy.context.view_layer.update(); S.view_settings.exposure=EX[0]+LUZ_[tid[0]]; q=p[:-4]+'.tmp.png'; S.render.filepath=q; bpy.ops.render.render(write_still=True); os.replace(q,p); print('CUADRO',tid,f,round(time.time()-a,1),flush=True)
def principal():
    ajusta(*[int(x) for x in arg('--res','720,1280,16').split(',')]); tid,sal=sys.argv[1:3]; os.makedirs(sal,exist_ok=True); F0,F1=XT[tid]
    if '--muestra' in sys.argv: n=int(arg('--muestra','3')); L=[round(F0+(F1-1-F0)*(i+.5)/n) for i in range(n)]
    elif '--en' in sys.argv: L=[round(F0+(F1-1-F0)*float(x)) for x in arg('--en','').split(',')]
    else: k,n=map(int,arg('--parte','0/1').split('/')); L=list(range(F0,F1))[k::n]
    if '--cada' in sys.argv: L=L[1::int(arg('--cada','3'))]
    L=[f for f in L if not os.path.exists(os.path.abspath(f'{sal}/{f:04d}.png'))]
    if not L: return
    pose=una(tid)
    if '--choques' in sys.argv: import choques; choques.revisa(tid,L,lambda f:pose((f-F0)/FPS,f/FPS),PJ,S,CO); return
    for f in L: pinta_(os.path.abspath(f'{sal}/{f:04d}.png'),tid,pose,f)
if __name__=='__main__': principal()
