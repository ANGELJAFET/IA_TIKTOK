"""Armazón de El pueblo que pagaba por el sol: gestos, luces, papeles y dibujo de cuadros."""
from elenco_s import *
import base3 as B3
from base3 import toma,REG,DU,INI,voz,palabra,habla,TI,Cam
def nuevo(f,*a,**k):
    """objetos que crea f, para prenderlos y apagarlos juntos"""
    C=lib.S.collection.objects; an=set(C); r=f(*a,**k); return r,[o for o in C if o not in an]
def ver(O,si):
    for o in O: o.hide_render=not si
def bocota(g,k=1.,an=.098,h=.088):
    """grito: boca grande pegada a la curva de la cara, con lengua"""
    c=getattr(g,'_boc',None)
    if c is None:
        o=next(q for q in g.cab.children if q.name.split('.')[0]=='Cab'); m=np.array(o.matrix_basis.inverted())
        def f(z):
            from mathutils.bvhtree import BVHTree
            if not hasattr(g,'_bvh'): g._bvh=BVHTree.FromPolygons([tuple(o.matrix_basis@q.co) for q in o.data.vertices],[tuple(q.vertices) for q in o.data.polygons])
            r=g._bvh.ray_cast(V((0,-2,z)),V((0,1,0)))[0]; return r.y if r else -.29
        g._boc=c=f; g._len=esfera('BLen',(0,-.42,-.50),(.62,.62,.46),mat('Lengua','#e0707a',.45),g.bint,nu=24,nv=14)
    hh=max(.004,h*k); z0=.190; z1=z0-2*hh; y0,y1=c(z0),c(z1); g.bint.location=(0,c((z0+z1)/2)+.006,(z0+z1)/2); g.bint.scale=(an*(.75+.25*k),.030,hh); g.bint.rotation_euler=(math.atan2(y1-y0,z0-z1),0,0); g._len.hide_render=k<.3
    g.boca.pon([(x*an*1.12,y0-.006+.10*(x*an)**2*8,z0-.014-.012*x*x) for x in np.linspace(-1,1,7)],[.004,.009,.011,.011,.011,.009,.004])
def anda(g,x0,y0,x1,y1,t,z,d,f=2.7): u=min(1,max(0,t/d)); g.root.location=(x0+(x1-x0)*u,y0+(y1-y0)*u,z); g.root.rotation_euler[2]=math.atan2(x1-x0,-(y1-y0)); camina(g,t,f) if u<1 else None
def llave(p,e,c='#ffdcb8',de=(-1.6,-3.2,1.9),tam=1.4): p=V(p); o=area(p+V(de),p,e,tam,c); o.visible_glossy=False; return o
def mezcla(a,b,u): u=ss(0,1,u); return tuple(x+(y-x)*u for x,y in zip(a,b))
def brillo(a,b):
    from PIL import Image as I, ImageFilter as F
    x=I.open(a).convert('RGB'); v=np.asarray(x).astype(np.float32)/255; w=v.shape[1]; m=np.clip((v.max(2)-.80)/.20,0,1)**1.6; g=I.fromarray((v*m[...,None]*255).astype('uint8')); o=np.zeros_like(v)
    for r,k in((.006,.30),(.022,.26),(.07,.30)): q=g; rr=w*r; o+=np.asarray(q.filter(F.GaussianBlur(rr))).astype(np.float32)/255*k
    o*=np.array([.93,.90,1.06],np.float32); y=1-(1-v)*(1-np.clip(o,0,1)); I.fromarray((np.clip(y,0,1)*255).astype('uint8')).save(b,quality=96)
def dibuja(n,out,w,h,sp,fr):
    NF=round(DU[n]*24); fr=range(NF) if fr is None else fr; fr=[f for f in fr if f<NF and not os.path.exists(f'{out}/{f:04d}.jpg')]
    if not fr: return
    os.makedirs(out,exist_ok=True); limpiar(); lib._M.clear(); random.seed(1); an=REG[n](DU[n]); lib.S.render.use_persistent_data=True; W_=lib.S.world; W_ and (setattr(W_.cycles,'sampling_method','MANUAL'),setattr(W_.cycles,'sample_map_resolution',256))
    for f in fr:
        t=f/24; r=an(t); ex=r if isinstance(r,(int,float)) else getattr(an,'ex',0); bpy.context.view_layer.update(); tmp=f'{out}/tmp{f:04d}.png'; listo(tmp,w,h,sp,ex,'AgX - Punchy'); brillo(tmp,f'{out}/{f:04d}.part.jpg'); os.replace(f'{out}/{f:04d}.part.jpg',f'{out}/{f:04d}.jpg'); os.remove(tmp); print('CUADRO',n,f,flush=True)
def main():
    """toma carpeta --res w,h,m --parte i/k --en .1,.5"""
    n,out=sys.argv[1:3]; A=sys.argv[3:]; g=lambda k,d: A[A.index(k)+1] if k in A else d; w,h,sp=map(int,g('--res','216,384,3').split(',')); i,k=map(int,g('--parte','0/1').split('/')); NF=round(DU[n]*24); en=g('--en',''); ra=g('--rango',''); dibuja(n,out,w,h,sp,[int(float(q)*(NF-1)) for q in en.split(',')] if en else [f for f in range(*map(int,ra.split(','))) if f%int(g('--paso','1'))==0] if ra else [f for f in range(NF) if f%k==i])
