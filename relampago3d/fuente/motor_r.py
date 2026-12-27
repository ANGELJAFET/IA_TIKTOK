"""Armazón de El relámpago de mañana: agua viva, relámpagos con tiempo, lanchas, gestos y dibujo de cuadros."""
from elenco_r import *
import base3 as B3
from base3 import toma,REG,DU,INI,voz,palabra,habla,TI,Cam
MUDA=float(np.abs(B3._x).max())<.001
def hb(id_,t):
    v=habla(id_,t); f=[q for q in TI['frases'] if q[4]==id_]
    if v>.02 or not MUDA: return v
    return max([(.55+.45*sn(t*23))*(a-INI[id_]<t<b-INI[id_]) for _,a,b,_,_ in f]+[0])
def nuevo(f,*a,**k):
    """objetos que crea f, para prenderlos y apagarlos juntos"""
    C=lib.S.collection.objects; an=set(C); r=f(*a,**k); return r,[o for o in C if o not in an]
def ver(O,si):
    for o in O: o.hide_render=not si
# ---------- agua
class Lago:
    def __init__(s,cx=0,cy=2,n=520,cal=1.,estelas=(),**k):
        FLOTA.clear(); s.o=lago(0,cal,cx,cy,n,estelas=estelas,**k); s.cal=cal; u=np.linspace(-1,1,n); g=np.sinh(u*6.6); g=g/g.max()*k.get('lejos',1400); s.X,s.Y=np.meshgrid(cx+g,cy+g); s.c=(cx,cy); s.fa=np.clip(1.2-np.hypot(s.X-cx,s.Y-cy)/260,.15,1); s.mov=s.o.data.materials[0].node_tree.nodes['MOV'].inputs[1]
        v=np.empty(n*n*3,np.float32); s.o.data.vertices.foreach_get('co',v); s.co=v.reshape(-1,3); s.ex=s.co[:,2]-(lago_z(s.X,s.Y,0,cal)*s.fa).ravel()
    def an(s,t,v=(0,0)):
        """v: velocidad de la corriente (para que las lanchas parezcan avanzar)"""
        s.t,s.v=t,v; s.co[:,2]=(lago_z(s.X-v[0]*t,s.Y-v[1]*t,t,s.cal)*s.fa).ravel()+s.ex; s.o.data.vertices.foreach_set('co',s.co.ravel()); s.o.data.update(); s.mov.default_value=(-v[0]*t+.05*t,-v[1]*t+.03*t,.35*t)
    def z(s,x,y): return float(lago_z(np.float64(x-s.v[0]*s.t),np.float64(y-s.v[1]*s.t),s.t,s.cal))*min(1,max(.15,1.2-math.hypot(x-s.c[0],y-s.c[1])/260))
    def hueco(s,B,L,W):
        """dentro del casco no hay agua"""
        m=s.o.data.materials[0]; g=Gm.__new__(Gm); g.t=m.node_tree; out=next(n for n in g.t.nodes if n.type=='OUTPUT_MATERIAL' and n.is_active_output); sh=out.inputs[0].links[0].from_socket; tc=g.nd('ShaderNodeTexCoord'); tc.object=B; o=tc.outputs['Object']; x,y,z=g.eje(o,0),g.ma('ABSOLUTE',g.eje(o,1)),g.eje(o,2); M=g.ma; u=M('DIVIDE',x,L); up=M('MAXIMUM',u,0.); um=M('MAXIMUM',M('MULTIPLY',u,-1.),0.)
        # el ancho del casco justo a la altura del agua (la misma forma de _sec), para no dejar huecos afuera
        w=M('SUBTRACT',M('MULTIPLY',M('MULTIPLY',W,M('SUBTRACT',1.,M('MULTIPLY',.98,M('POWER',up,2.4)))),M('SUBTRACT',1.,M('MULTIPLY',.14,M('POWER',um,3.)))),.032); al=M('ADD',M('ADD',.56,M('MULTIPLY',.34,M('POWER',up,2.2))),M('MULTIPLY',.03,M('POWER',um,2.))); b=M('MULTIPLY',.26,M('POWER',up,3.)); q=M('MINIMUM',M('MAXIMUM',M('DIVIDE',M('SUBTRACT',M('ADD',z,.30),b),M('SUBTRACT',al,b)),0.),1.); k=M('MULTIPLY',M('LESS_THAN',y,M('MULTIPLY',w,M('POWER',q,.55))),M('LESS_THAN',M('ABSOLUTE',x),L*.985)); mx=g.nd('ShaderNodeMixShader'); tr=g.nd('ShaderNodeBsdfTransparent'); C=g.t.links; C.new(k,mx.inputs[0]); C.new(sh,mx.inputs[1]); C.new(tr.outputs[0],mx.inputs[2]); C.new(mx.outputs[0],out.inputs[0])
class Lancha:
    def __init__(s,ag,x,y,rz=0,c=0,L=2.35,W=.80,**k):
        s.ag=ag; s.x,s.y,s.rz,s.L,s.W=x,y,rz,L,W; s.o=lancha_((x,y,.03),rz,*(COLL[c] if isinstance(c,int) else c),L=L,W=W,**k); s.f=(x*1.7+y*.9)%6.28; ag.hueco(s.o,L,W)
    def an(s,t,x=None,y=None,rz=None,pr=0.,k=1.):
        """pr: proa levantada en grados"""
        x=s.x if x is None else x; y=s.y if y is None else y; rz=s.rz if rz is None else rz; c,q=cs(R(rz)),sn(R(rz)); z=lambda a,b:s.ag.z(x+a*c-b*q,y+a*q+b*c); d=s.L*.55; zz=(z(d,0)+z(-d,0)+z(0,.4)+z(0,-.4))/4
        s.o.location=(x,y,zz+.05+.012*k*sn(t*7+s.f)*(pr>0)); s.o.rotation_euler=(R(1.6*k)*sn(t*1.9+s.f),-math.atan2(z(d,0)-z(-d,0),2*d)*.7-R(pr+(.8*sn(t*6.1+s.f) if pr else .9*sn(t*1.3+s.f))*k),R(rz+1.*k*sn(t*.8+s.f)))
# ---------- cielo que relampaguea
class Cielo:
    """rayos: (segundo, rumbo x, distancia y, semilla, fuerza). Entre rayos queda la noche con un resplandor lejano"""
    def __init__(s,rayos,az=6,el=17,base=.95,claro=.05,sem=0.,k0=.45,k1=2.3,luz0=.35,luz1=3.,fr0=.8,fr1=2.4,h=130,frd=(.25,.9,-.45)):
        tormenta(az,el,1.2345,base,claro=claro,sem=sem); nt=lib.S.world.node_tree; s.k=next(n.inputs[1] for n in nt.nodes if n.type=='MATH' and n.operation=='MULTIPLY' and not n.inputs[1].is_linked and abs(n.inputs[1].default_value-1.2345)<1e-5); s.r=[]
        for t0,x,y,se,f in rayos: s.r.append((t0,f,relampago(x,y,h*y/200,52,se,.85*y/200,10)))
        s.k0,s.k1=k0,k1; s.a=luz_rayo(az,34,1.); s.b=sol(frd,1.,'#c4bcff',7); s.l=(luz0,luz1,fr0,fr1); s.fijo=None
    def f(s,t): 
        e=0
        for t0,f,_ in s.r:
            q=t-t0
            if q>=0: e=max(e,f*(math.exp(-q*5.2)*(.82+.18*sn(q*70))+.75*math.exp(-abs(q-.17)*26)*(q>.1)+.14*math.exp(-q*1.4)))
        return min(1.15,e)
    def an(s,t):
        e=s.f(t) if s.fijo is None else s.fijo; s.e=e; s.k.default_value=s.k0+(s.k1-s.k0)*e; l=s.l; s.a.data.energy=l[0]+(l[1]-l[0])*e; s.b.data.energy=l[2]+(l[3]-l[2])*e
        for t0,f,o in s.r: q=t-t0; o.hide_render=not(0<=q<.34 and not(.085<q<.125)) if s.fijo is None else False
        return e
# ---------- gestos
def cola_(g,t,k=1.,vx=0.,vy=0.,ab=0.):
    """la cola de Luz se mece; vy>0 la lleva hacia atrás, ab la separa de la espalda"""
    s=.035*k*sn(t*3.1); q=.05*k*sn(t*2.3+1); y=vy*(1+.12*sn(t*9)); g.colaL.pon([(0,.20,.66),(0,.40,.76),(s*.5+vx*.3,.56+y*.4,.60+y*.15),(.02+s+vx*.7,.60+y*.9+ab*.5,.32+y*.30),(.05+s*1.8+vx,.55+y*1.35+q*.5+ab,.04+y*.55),(.03+s*2.2+vx*1.15,.52+y*1.6+q+ab,-.08+y*.70)],[.075,.105,.135,.130,.090,.012])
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
def animo(g,t,s=0.,k=1.):
    vida(g,t,s,k)
    if hasattr(g,'colaL'): cola_(g,t+s)
def grita(g,t,s=0.,k=1.): g.boc(-.6,(.55+.45*abs(sn(t*8.3+s)))*k,.078)
def punos(g,t,s=0.,lados=(-1,1),k=1.):
    """puños arriba, sacudiéndolos"""
    for q in lados: a=sn(t*11+s+q*1.1); g.mano(q,(q*(.445*max(1,g.w*.98)),-.17-.03*a,.57+.055*a*k),(q,.2,-.2))
def baja(g,lados=(-1,1),y=-.08): [g.mano(q,(q*(.40*g.w if g.w<1.3 else .56),y,.05)) for q in lados]
def jarras(g): [g.mano(q,(q*.36*g.w**.5,-.10,.04),(q,.4,-.1)) for q in(-1,1)]
def anda(g,x0,y0,x1,y1,t,z,d,f=2.7): u=min(1,max(0,t/d)); g.root.location=(x0+(x1-x0)*u,y0+(y1-y0)*u,z); g.root.rotation_euler[2]=math.atan2(x1-x0,-(y1-y0)); camina(g,t,f) if u<1 else None
def llave(p,e,c='#ffdcb8',de=(-1.6,-3.2,1.9),tam=1.4): p=V(p); o=area(p+V(de),p,e,tam,c); o.visible_glossy=False; return o
def mezcla(a,b,u): u=ss(0,1,u); return tuple(x+(y-x)*u for x,y in zip(a,b))
# ---------- dibujo
def brillo(a,b):
    from PIL import Image as I, ImageFilter as F
    x=I.open(a).convert('RGB'); v=np.asarray(x).astype(np.float32)/255; w=v.shape[1]; m=np.clip((v.max(2)-.80)/.20,0,1)**1.6; g=I.fromarray((v*m[...,None]*255).astype('uint8')); o=np.zeros_like(v)
    for r,k in((.006,.30),(.022,.26),(.07,.30)): q=g; rr=w*r; o+=np.asarray(q.filter(F.GaussianBlur(rr))).astype(np.float32)/255*k
    o*=np.array([.93,.90,1.06],np.float32); y=1-(1-v)*(1-np.clip(o,0,1)); I.fromarray((np.clip(y,0,1)*255).astype('uint8')).save(b,quality=96)
def dibuja(n,out,w,h,sp,fr):
    NF=round(DU[n]*24); fr=range(NF) if fr is None else fr; fr=[f for f in fr if f<NF and not os.path.exists(f'{out}/{f:04d}.jpg')]
    if not fr: return
    os.makedirs(out,exist_ok=True); limpiar(); lib._M.clear(); random.seed(1); an=REG[n](DU[n]); lib.S.render.use_persistent_data=True
    for f in fr:
        t=f/24; r=an(t); ex=r if isinstance(r,(int,float)) else getattr(an,'ex',0); bpy.context.view_layer.update(); tmp=f'{out}/tmp{f:04d}.png'; listo(tmp,w,h,sp,ex,'AgX - Punchy'); brillo(tmp,f'{out}/{f:04d}.part.jpg'); os.replace(f'{out}/{f:04d}.part.jpg',f'{out}/{f:04d}.jpg'); os.remove(tmp); print('CUADRO',n,f,flush=True)
def main():
    """toma carpeta --res w,h,m --parte i/k --en .1,.5"""
    n,out=sys.argv[1:3]; A=sys.argv[3:]; g=lambda k,d: A[A.index(k)+1] if k in A else d; w,h,sp=map(int,g('--res','216,384,3').split(',')); i,k=map(int,g('--parte','0/1').split('/')); NF=round(DU[n]*24); en=g('--en',''); ra=g('--rango',''); dibuja(n,out,w,h,sp,[int(float(q)*(NF-1)) for q in en.split(',')] if en else list(range(*map(int,ra.split(',')))) if ra else [f for f in range(NF) if f%k==i])
