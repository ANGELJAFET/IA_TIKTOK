"""Base: mallas, materiales y personajes articulados (cara, ojos con párpados, boca, brazos con codo, manos con dedos)."""
import bpy, math, os, sys, json, random
import numpy as np
from mathutils import Vector, Matrix, Euler, Quaternion
from mathutils.bvhtree import BVHTree
R=math.radians; sn=math.sin; cs=math.cos; tau=math.tau; D=bpy.data
V=Vector
def limpiar():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    global S; S=bpy.context.scene; return S
def lin(h):
    if not isinstance(h,str): return tuple(h)+((1,) if len(h)==3 else ())
    h=h.lstrip('#'); h=''.join(q*2 for q in h) if len(h)==3 else h; c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
_M={}
GENTE=[]  # todos los muñecos de la toma
LIAS=[]   # personajes con trenzas, para que no les atraviesen los brazos
def mat(n,c='#ffffff',ro=.6,coat=0,metal=0,em=0,img=None,esc=(1,1),bump=0,bumpe=80,sss=0,alfa=1,ruido=0,caja=False):
    if n in _M: return _M[n]
    m=D.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; I=b.inputs
    I['Base Color'].default_value=lin(c); I['Roughness'].default_value=ro; I['Coat Weight'].default_value=coat; I['Metallic'].default_value=metal; I['Alpha'].default_value=alfa
    if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Scale'].default_value=.02; I['Subsurface Radius'].default_value=(1,.35,.2)
    if em: I['Emission Color'].default_value=lin(c); I['Emission Strength'].default_value=em
    tc=None
    if img:
        tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(esc[0],esc[1],esc[2] if len(esc)>2 else 1)
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=D.images.load(os.path.abspath(img),check_existing=True); t.interpolation='Cubic'
        if caja: t.projection='BOX'; t.projection_blend=.1
        nt.links.new(tc.outputs['Object' if caja else 'UV'],mp.inputs[0]); nt.links.new(mp.outputs[0],t.inputs[0]); nt.links.new(t.outputs[0],I['Base Color'])
        if em: nt.links.new(t.outputs[0],I['Emission Color'])
        if img.endswith('_a.png'): nt.links.new(t.outputs[1],I['Alpha'])
    if bump or ruido:
        tc=tc or nt.nodes.new('ShaderNodeTexCoord'); z=nt.nodes.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=bumpe; z.inputs['Detail'].default_value=3; nt.links.new(tc.outputs['Object'],z.inputs[0])
        if bump: q=nt.nodes.new('ShaderNodeBump'); q.inputs['Strength'].default_value=bump; q.inputs['Distance'].default_value=.01; nt.links.new(z.outputs[0],q.inputs['Height']); nt.links.new(q.outputs[0],I['Normal'])
        if ruido:
            mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[0].default_value=1; mx.blend_type='MULTIPLY'; rr=nt.nodes.new('ShaderNodeMapRange'); rr.inputs[1].default_value=.3; rr.inputs[2].default_value=.7; rr.inputs[3].default_value=1-ruido; rr.inputs[4].default_value=1
            nt.links.new(z.outputs[0],rr.inputs[0]); 
            src=I['Base Color'].links[0].from_socket if I['Base Color'].is_linked else None
            if src: nt.links.new(src,mx.inputs[6])
            else: mx.inputs[6].default_value=lin(c)
            nt.links.new(rr.outputs[0],mx.inputs[7]); nt.links.new(mx.outputs[2],I['Base Color'])
    _M[n]=m; return m
def rubor(n,c):  # mancha suave: se desvanece hacia la orilla
    if n in _M: return _M[n]
    m=mat(n,c,.6); t=m.node_tree; b=t.nodes['Principled BSDF']; o=t.nodes.new('ShaderNodeTexCoord'); x=t.nodes.new('ShaderNodeVectorMath'); x.operation='MULTIPLY'; x.inputs[1].default_value=(1,0,1); l=t.nodes.new('ShaderNodeVectorMath'); l.operation='LENGTH'; q=t.nodes.new('ShaderNodeMapRange'); q.interpolation_type='SMOOTHSTEP'
    for i,v in((1,.15),(2,.92),(3,.55),(4,0)): q.inputs[i].default_value=v
    t.links.new(o.outputs['Object'],x.inputs[0]); t.links.new(x.outputs[0],l.inputs[0]); t.links.new(l.outputs['Value'],q.inputs[0]); t.links.new(q.outputs[0],b.inputs['Alpha']); return m
def vac(n,loc=(0,0,0),p=None):
    o=D.objects.new(n,None); S.collection.objects.link(o); o.location=loc; o.parent=p; return o
def malla(n,v,f,m,p=None,uv=None,suave=True,loc=(0,0,0),rot=(0,0,0),esc=(1,1,1)):
    me=D.meshes.new(n); me.from_pydata([tuple(x) for x in v],[],[tuple(int(i) for i in q) for q in f]); me.materials.append(m)
    if suave: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if uv is not None:
        l=me.uv_layers.new(name='UV'); a=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',a); l.data.foreach_set('uv',np.asarray(uv,float)[a].ravel())
    me.update(); o=D.objects.new(n,me); S.collection.objects.link(o); o.parent=p; o.location=loc; o.rotation_euler=rot; o.scale=esc if hasattr(esc,'__len__') else (esc,)*3; return o
def rejilla(nu,nv,cerr=True):  # caras de una rejilla nv filas x nu columnas (cerrada en u)
    F=[]
    for j in range(nv-1):
        for i in range(nu if cerr else nu-1): a=j*nu+i; b=j*nu+(i+1)%nu; F.append((a,b,b+nu,a+nu))
    return F
def esfera(n,loc,r,m,p=None,rot=(0,0,0),nu=32,nv=18,mitad=None):
    r=(r,)*3 if not hasattr(r,'__len__') else r; v=[]
    for j in range(nv):
        a=math.pi*j/(nv-1) if mitad is None else (math.pi/2)*j/(nv-1)
        for i in range(nu): b=tau*i/nu; v.append((sn(a)*cs(b),sn(a)*sn(b),cs(a)))
    return malla(n,np.array(v),[q[::-1] for q in rejilla(nu,nv)],m,p,None,True,loc,rot,r)
def loft(n,ani,m,p=None,nu=40,tapa=True,uvk=(1,1),exp=1,**k):
    """ani: [(z,rx,ry,yc[,xc])] de abajo hacia arriba"""
    v=[];uv=[]
    for q in ani:
        z,rx,ry,yc=q[:4]; xc=q[4] if len(q)>4 else 0
        for i in range(nu+1):
            b=tau*i/nu-math.pi/2; c_,s_=cs(b),sn(b)
            if exp!=1: c_=math.copysign(abs(c_)**exp,c_); s_=math.copysign(abs(s_)**exp,s_)
            v.append((xc+rx*c_,yc+ry*s_,z)); uv.append((i/nu*uvk[0],z*uvk[1]))
    w=nu+1; F=[]
    for j in range(len(ani)-1):
        for i in range(nu): a=j*w+i; F.append((a,a+1,a+1+w,a+w))
    if tapa:
        for j,s_ in((0,-1),(len(ani)-1,1)): 
            c0=len(v); q=ani[j]; v.append((q[4] if len(q)>4 else 0,q[3],q[0])); uv.append((.5,q[0]*uvk[1]))
            for i in range(nu): a=j*w+i; F.append((a,a+1,c0) if s_>0 else (a+1,a,c0))
    return malla(n,v,F,m,p,uv,**k)
def suaviza(ani,n):  # interpola los anillos con spline
    a=np.array([list(q)+[0]*(5-len(q)) for q in ani],float); x=np.arange(len(a)); X=np.linspace(0,len(a)-1,n); out=[]
    t=np.gradient(a,axis=0)
    for q in X:
        i=min(int(q),len(a)-2); u=q-i; h=[2*u**3-3*u**2+1,u**3-2*u**2+u,-2*u**3+3*u**2,u**3-u**2]; out.append(tuple(h[0]*a[i]+h[1]*t[i]+h[2]*a[i+1]+h[3]*t[i+1]))
    return out
def caja(n,loc,dim,m,p=None,bev=.01,rot=(0,0,0),uvk=1):
    x,y,z=[d/2 for d in dim]; v=[(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)]; f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    o=malla(n,v,f,m,p,None,False,loc,rot); l=o.data.uv_layers.new(name='UV')
    for pol in o.data.polygons:
        q=[abs(c) for c in pol.normal]; ax=q.index(max(q)); ij=((1,2),(0,2),(0,1))[ax]
        for li in pol.loop_indices: c=o.data.vertices[o.data.loops[li].vertex_index].co; l.data[li].uv=((c[ij[0]]+loc[ij[0]])*uvk,(c[ij[1]]+loc[ij[1]])*uvk)
    if bev: k=o.modifiers.new('b','BEVEL'); k.width=min(bev,min(dim)*.45); k.segments=3; o.data.polygons.foreach_set('use_smooth',[True]*6); 
    return o
def plano(n,loc,w,h,m,p=None,rot=(R(90),0,0)):  # mira hacia -Y
    v=[(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)]; return malla(n,v,[(0,1,2,3)],m,p,[(0,0),(1,0),(1,1),(0,1)],False,loc,rot)
def cil(n,loc,r,h,m,p=None,r2=None,rot=(0,0,0),nu=28,bev=.006,**k):
    r2=r if r2 is None else r2; b=min(bev,h*.3,r*.5); return loft(n,[(-h/2,r-b,r-b,0),(-h/2+b,r,r,0),(h/2-b,r2,r2,0),(h/2,r2-b,r2-b,0)],m,p,nu,loc=loc,rot=rot,**k)
def toro(n,loc,r1,r2,m,p=None,rot=(0,0,0),nu=40,nv=10,esc=(1,1,1)):
    v=[];F=[]
    for i in range(nu):
        for j in range(nv): a=tau*i/nu;b=tau*j/nv; v.append(((r1+r2*cs(b))*cs(a),(r1+r2*cs(b))*sn(a),r2*sn(b))); F.append((i*nv+j,((i+1)%nu)*nv+j,((i+1)%nu)*nv+(j+1)%nv,i*nv+(j+1)%nv))
    return malla(n,v,F,m,p,None,True,loc,rot,esc)
class Tubo:
    """Tubo que sigue una ruta de puntos con radio variable; se puede actualizar en cada cuadro."""
    def __init__(g,n,m,p=None,nr=14,nu=14,uvk=(1,4),aplasta=1):
        g.nr,g.nu,g.ap=nr,nu,aplasta; w=nu+1; v=np.zeros((nr*w+2,3)); F=[]
        for j in range(nr-1):
            for i in range(nu): a=j*w+i; F.append((a,a+1,a+1+w,a+w))
        for i in range(nu): F.append((i+1,i,nr*w)); a=(nr-1)*w+i; F.append((a,a+1,nr*w+1))
        uv=[(i/nu*uvk[0],j/(nr-1)*uvk[1]) for j in range(nr) for i in range(w)]+[(0,0),(0,uvk[1])]
        g.o=malla(n,v,F,m,p,uv)
    def pon(g,pts,rad):
        P=np.array([tuple(q) for q in pts],float); r=np.array(rad,float); n=len(P); X=np.linspace(0,n-1,g.nr); t=np.gradient(P,axis=0) if n>2 else np.repeat((P[1:]-P[:1]),2,0)
        C=[];Q=[]
        for q in X:
            i=min(int(q),n-2); u=q-i; C.append((2*u**3-3*u**2+1)*P[i]+(u**3-2*u**2+u)*t[i]+(-2*u**3+3*u**2)*P[i+1]+(u**3-u**2)*t[i+1]); Q.append(r[i]+(r[i+1]-r[i])*u)
        C=np.array(C); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
        ref=np.array([0,1.,0]) if abs(T[0][1])<.8 else np.array([1.,0,0]); N=np.cross(T[0],ref); N/=np.linalg.norm(N); a=np.linspace(0,tau,g.nu+1); vs=[]
        for c,tt,rr in zip(C,T,Q): N=N-tt*np.dot(N,tt); N/=np.linalg.norm(N)+1e-9; B=np.cross(tt,N); vs.append(c+rr*(np.cos(a)[:,None]*N*g.ap+np.sin(a)[:,None]*B))
        vs=np.concatenate(vs+[C[:1]-T[:1]*Q[0]*.35,C[-1:]+T[-1:]*Q[-1]*.35]); g.o.data.vertices.foreach_set('co',vs.ravel()); g.o.data.update(); return g
def tubo(n,pts,r,m,p=None,nr=None,nu=10):
    r=[r]*len(pts) if not hasattr(r,'__len__') else r; return Tubo(n,m,p,nr or max(6,len(pts)*5),nu).pon(pts,r).o
def texto(n,t,loc,size,m,p=None,ext=.004,rot=(R(90),0,0),font=None,ali='CENTER'):
    c=D.curves.new(n,'FONT'); c.body=t; c.font=D.fonts.load(os.path.abspath(font or FUENTE),check_existing=True); c.size=size; c.align_x=ali; c.align_y='CENTER'; c.extrude=ext; c.materials.append(m)
    o=D.objects.new(n,c); S.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.parent=p; return o
FUENTE=os.path.abspath('letra.ttf')
def area(loc,al,e,size,c,sy=None):
    l=D.lights.new('A','AREA'); l.energy=e; l.size=size; l.color=lin(c)[:3]
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=D.objects.new('A',l); S.collection.objects.link(o); o.location=loc; o.rotation_euler=(V(al)-V(loc)).to_track_quat('-Z','Y').to_euler(); return o
def sol(dirv,e,c,ang=2):
    l=D.lights.new('Sol','SUN'); l.energy=e; l.color=lin(c)[:3]; l.angle=R(ang); o=D.objects.new('Sol',l); S.collection.objects.link(o); o.rotation_euler=V(dirv).to_track_quat('-Z','Y').to_euler(); return o
def mundo(c,e):
    w=D.worlds.new('W'); S.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=lin(c); b.inputs[1].default_value=e
# --- tiempo ---
def ss(a,b,x): x=max(0,min(1,(x-a)/(b-a))) if b!=a else float(x>=a); return x*x*(3-2*x)
def kf(t,*k):
    """valor por claves (t,v[,dur]): pasa al nuevo valor en dur segundos; sirve con números o tuplas"""
    v=k[0][1]; tup=hasattr(v,'__len__'); v=np.array(v,float) if tup else v
    for q in k[1:]: v=v+((np.array(q[1],float) if tup else q[1])-v)*ss(q[0],q[0]+(q[2] if len(q)>2 else .3),t)
    return v
def pul(t,a,b,d=.2,e=None): return ss(a,a+d,t)*(1-ss(b,b+(e or d),t))
def rot3(x=0,y=0,z=0): return Euler((R(x),R(y),R(z)),'XYZ').to_matrix()

# ================= PERSONAJES =================
def cabeza_pts(c,nu=72,nv=46):
    """cráneo + pómulos + quijada; c: ancho,fondo,alto,quijada,menton,cachete"""
    v=[]
    for j in range(nv):
        a=math.pi*j/(nv-1)
        for i in range(nu):
            b=tau*i/nu; x,y,z=sn(a)*cs(b),sn(a)*sn(b),cs(a); q=max(0,-z); fr=max(0,-y)
            kx=1-c['quijada']*q**1.6+c['cachete']*math.exp(-((z+.28)/.26)**2)*(.35+.65*fr); ky=1-c['quijada']*.55*q**1.8
            v.append((x*kx*c['ancho'],y*ky*c['fondo']-c['menton']*q**2.2*fr,z*c['alto']-.012*q*q))
    return np.array(v),[q[::-1] for q in rejilla(nu,nv)]
class Persona:
    def __init__(g,n,c):
        g.n=n; g.c=c; e=c.get('e',1); g.piel=mat('Piel'+n,c['piel'],.48,sss=.0,bump=.05,bumpe=60); g.piel2=mat('Piel2'+n,c['piel2'],.55); g.pelo=mat('Pelo'+n,c['pelo'],c.get('pelo_ro',.5),coat=c.get('pelo_coat',.1),bump=.25,bumpe=30)
        g.root=vac('R'+n); g.root.scale=(e,)*3; g.pe=vac('P'+n,(0,0,.80),g.root); g.ca=vac('C'+n,(0,0,.52),g.pe); g.vis=[]
        # cabeza
        v,f=cabeza_pts(c); g.hv=v; g.cz=c['alto']*.94; g.h=vac('H'+n,(0,-.015,g.cz),g.ca); malla('Cab',v,f,g.piel,g.h); g.bvh=BVHTree.FromPolygons([tuple(q) for q in v],[tuple(q) for q in f])
        tubo('Cuello',[(0,.02,-.06),(0,.012,.05),(0,.0,.16)],[c.get('cuello',.075)*1.12,c.get('cuello',.075),c.get('cuello',.075)*1.05],g.piel,g.ca,nu=20)
        W,A=c['ancho'],c['alto']
        for s in(-1,1):
            o=esfera('Oreja',(s*W*.99,.02,-.02),(.026,.045,.062),g.piel,g.h,(0,R(s*12),R(s*18))); esfera('OrejaD',(s*(W*.99+.014),.005,-.02),(.016,.028,.042),g.piel2,g.h,(0,R(s*12),R(s*18)))
        nz=c.get('nariz',(.034,.036,.034)); zn=-.055*A/.28; y=g.sup(0,zn); g.nz=esfera('Nariz',(0,y-nz[1]*.45,zn),nz,mat('Nariz'+n,c.get('nariz_c',c['piel']),.45),g.h); tubo('Tabique',[(0,g.sup(0,.03)+.012,.03),(0,y-.004,zn+.012)],[.014,.020],g.piel,g.h)
        for s in(-1,1): esfera('Ala',(s*nz[0]*.78,y-nz[1]*.12,zn-.006),(nz[0]*.5,nz[1]*.62,nz[2]*.6),g.nz.data.materials[0],g.h)
        for s in(-1,1): x,z=s*W*.56,-.075*A/.28; q=esfera('Rubor',(x,g.sup(x,z)+.0125,z),(.045,.016,.03),rubor('Rub'+n,c.get('rubor','#d9775f')),g.h,(0,0,R(s*28)))
        # ojos
        r=c.get('ojo_r',.052); g.r=r; g.ojos=[]; ex,ez=c.get('ojo_x',.082),c.get('ojo_z',.022); esc=mat('Esclera','#f7f3ec',.18,coat=.6); iris=mat('Iris'+n,c['iris'],.25,coat=1); iris2=mat('Iris2'+n,c.get('iris2','#2a160c'),.3); pup=mat('Pupila','#080506',.12,coat=1); bri=mat('Brillo','#ffffff',.3,em=2.2)
        pes=mat('Pest'+n,c.get('pest',c['piel2']),.6)
        for s in(-1,1):
            y=g.sup(s*ex,ez); ce=vac('Ojo',(s*ex,y+r*.42,ez),g.h); ce.scale=(1,.92,c.get('ojo_alto',1.12)); gl=vac('Glo',(0,0,0),ce); esfera('Escl',(0,0,0),r,esc,gl)
            def disco(n_,rad,off,m):  # casquete pegado al globo
                a1=math.asin(min(.99,rad/r)); v_=[]; NU,NV=28,6
                for j in range(NV):
                    a=a1*j/(NV-1)
                    for i in range(NU): b=tau*i/NU; v_.append(((r+off)*sn(a)*cs(b),-(r+off)*cs(a),(r+off)*sn(a)*sn(b)))
                return malla(n_,v_,rejilla(NU,NV),m,gl)
            k=c.get('iris_k',.56); disco('Ir2',r*k,.0008,iris2); disco('Ir',r*k*.86,.0014,iris); g_p=disco('Pu',r*k*.50,.0022,pup)
            esfera('Bri',(-r*.24,-r*.905,r*.30),(r*.15,r*.05,r*.17),bri,ce,nu=16,nv=10); esfera('Bri2',(r*.22,-r*.945,-r*.18),(r*.07,r*.03,r*.07),bri,ce,nu=12,nv=8)
            lids=[]
            for q in(1,-1):
                l=vac('Lid',(0,0,0),ce); l.rotation_mode='QUATERNION'; o=esfera('Parp',(0,0,0),r*1.075,g.piel,l,(0 if q>0 else math.pi,0,0),nu=32,nv=12,mitad=1)
                w=tubo('Pesta',[(r*1.085*cs(a),-r*1.085*sn(a),0) for a in np.linspace(R(4),R(176),9)],[.0012,.003,.0042,.0046,.0046,.0046,.0042,.003,.0012] if q>0 else [.0008]+[.0018]*7+[.0008],pes if q>0 else g.piel2,l,nr=24,nu=8)
                if q>0 and c.get('pestanas'):
                    for a in(R(18),R(32),R(46)): a_=a if s>0 else math.pi-a; d=V((cs(a_),-sn(a_),0)); tubo('Pe',[d*r*1.08,d*r*1.32+V((0,0,.010)),d*r*1.46+V((0,0,.024))],[.004,.003,.0006],pes,l,nr=8,nu=6)
                lids.append(l)
            g.ojos.append((s,ce,gl,lids))
        # cejas
        g.cejas=[]; cz=c.get('ceja_z',ez+r*1.62); cw,cg=c.get('ceja_w',.05),c.get('ceja_g',.011)
        for s in(-1,1):
            x0=s*ex; o=vac('Ceja',(x0,g.sup(x0,cz)-.006,cz),g.h); pts=[(q*cw,g.sup(x0+q*cw,cz+.010*(1-q*q))-g.sup(x0,cz),.012*(1-q*q)-.004*(q*s)) for q in np.linspace(-1,1,6)]; rr=[cg*(.55 if (q*s)>0.5 else 1)*(1-.55*abs(q)**3) for q in np.linspace(-1,1,6)]
            tubo('CejaT',pts,rr,mat('Ceja'+n,c.get('ceja_c',c['pelo']),.7,bump=.4,bumpe=40),o,nr=20,nu=10); g.cejas.append((s,o,V(o.location)))
        # boca (se rehace en cada cuadro)
        g.zb=c.get('boca_z',-.135*A/.28); g.bw=c.get('boca_w',.056); NB=22; g.NB=NB; F=rejilla(NB,7,False)
        g.mb=malla('BocaInt',np.zeros((NB*7,3)),F,mat('BocaInt','#3a0a12',.7),g.h); g.md=malla('Dientes',np.zeros((NB*4,3)),rejilla(NB,4,False),mat('Dientes','#fbf6ea',.25,coat=.5),g.h); g.ml=malla('Lengua',np.zeros((NB*4,3)),rejilla(NB,4,False),mat('Lengua','#d9606a',.4,coat=.3),g.h)
        g.lab=[Tubo('Labio',mat('Labio'+n,c.get('labio',c['piel2']),.45,coat=c.get('labio_coat',.05)),g.h,26,8) for _ in(0,1)]
        g.arru=[]
        # cuerpo
        t=c['torso']; g.ropa=c['ropa'](); loft('Torso',suaviza(t,26),g.ropa,g.pe,uvk=c.get('uvk',(4,5)),exp=.92)
        g.hom=c.get('hombro',(.185,.0,.415)); g.L=c.get('brazo',(.255,.245)); g.rb=c.get('brazo_r',(.062,.052,.040)); g.br={}
        for s in(-1,1):
            d={}; largo=c.get('manga','corta')=='larga'; d['manga']=Tubo('Manga',c.get('ropa_m',c['ropa'])(),None,34 if largo else 22,26,(1.6,4.5) if largo else (1.6,2)); d['ante']=None if largo else Tubo('Ante',g.piel,None,34,22); d['puno']=Tubo('Puno',c['puno']() if 'puno' in c else c['ropa'](),None,4,26,(1,.3))
            d['m']=vac('Mano'); d['m'].rotation_mode='QUATERNION'; d['m'].scale=(c.get('mano_e',1),)*3; d['f']={k:g.mano(d['m'],s,k) for k in c.get('manos',('suelta','puno','punta','toma','plana'))}; g.br[s]=d
        g.pier={}
        if c.get('piernas',True):
            for s in(-1,1): g.pier[s]=(Tubo('Pierna',c['pantalon'](),None,26,22,(1.5,5)),g.zapato(s))
    def sup(g,x,z,off=0):
        h=g.bvh.ray_cast(V((x,-1,z)),V((0,1,0)))
        return (h[0].y if h[0] else 0)+off
    def zapato(g,s):
        m=g.c['zapato'](); o=vac('Zap'); loft('Z',[(0,.052,.115,-.045),(.02,.058,.125,-.05),(.05,.055,.11,-.04),(.085,.046,.066,.0),(.13,.046,.052,.012)],m,o,28); loft('Zs',[(-.012,.056,.122,-.048),(.008,.060,.128,-.05)],mat('Suela','#2b2320',.8),o,28); return o
    def mano(g,p,s,k):
        """dedos hacia +X local, palma hacia -Z local; s: lado"""
        o=vac('F_'+k,(0,0,0),p); r=.0135; curl={'suelta':(18,24),'puno':(82,95),'punta':(82,95),'toma':(48,58),'plana':(10,14)}[k]; L=[]
        L.append(esfera('Palma',(.045,0,0),(.052,.044,.021),g.piel,o,nu=22,nv=14))
        for i,q in enumerate((-1.5,-.5,.5,1.5)):
            y=q*.0205*s*-1; cu=(0,4) if (k=='punta' and i==0) else curl; l=(.040,.046,.044,.036)[i]; a=R(cu[0]); b=R(cu[0]+cu[1]); P0=V((.080,y*1.0,.002)); P1=P0+V((cs(a)*l,y*.12,-sn(a)*l)); P2=P1+V((cs(b)*l*.8,y*.05,-sn(b)*l*.8)); L.append(tubo('Dedo',[P0,P1,P2],[r*1.05,r,r*.82],g.piel,o,nr=12,nu=10))
        y=-.036*s; c_={'suelta':(.030,.024,-.012),'puno':(.040,-.006,-.030),'punta':(.040,-.006,-.030),'toma':(.030,.004,-.040),'plana':(.030,.030,-.004)}[k]
        P0=V((.018,y*.8,-.004)); P1=P0+V((.026,y*.45,-.010)); P2=P1+V((c_[0],-c_[1]*s*(1 if c_[1]>0 else 1)*.6,c_[2]*.8)); L.append(tubo('Pulgar',[P0,P1,P2],[r*1.25,r*1.1,r*.9],g.piel,o,nr=12,nu=10)); return L
    def arruga(g,pts,r=.0022,ap=.0):
        P=[(x,g.sup(x,z)-ap,z) for x,z in pts]; g.arru.append(tubo('Arr',P,[r*.2]+[r]*(len(P)-2)+[r*.2],g.piel2,g.h,nr=16,nu=6))
    def casco(g,n,f,m,gros,mul=(1,1,1),p=None):
        """cáscara sobre la cabeza: f(x,y,z)->0..1 donde hay pelo (sin borde dentado)"""
        v=g.hv; nr=v/np.linalg.norm(v,axis=1)[:,None]; k=np.array([f(*q) for q in v]); w=v+nr*(k*(gros+.012)-.012)[:,None]; w=w*np.array(mul); _,F=cabeza_pts(g.c); return malla(n,w,F,m,p or g.h)
    # ---------- pose ----------
    def pon(g,t,root=(0,0,0,0),lean=(0,0,0),sube=0,cab=(0,0,0),mira=(0,0),par=0,lid=(0,0,0),ceja=(0,0),boca=(0,0,0,0),R_=None,L_=None,pies=None,resp=1,ceja2=0):
        """lean/cab en grados. mira: (derecha de pantalla, arriba) en grados. lid: (sup, inf, inclinación). ceja: (alto, enojo>0 / tristeza<0)"""
        g.root.location=root[:3]; g.root.rotation_euler=(0,0,R(root[3])); br=resp*.004*sn(tau*t/3.1+len(g.n))
        g.pe.location=(0,0,.80+sube); g.pe.rotation_euler=(R(lean[0]),R(lean[1]),R(lean[2])); g.pe.scale=(1+br,1+br*1.5,1+br*.6)
        g.ca.rotation_euler=(R(cab[0]),R(cab[1]),R(cab[2])); e=g.root.scale[0]
        for s,ce,gl,(a,b) in g.ojos:
            gl.rotation_euler=(R(-mira[1]),0,R(mira[0])); up=40+lid[0]+mira[1]*.35; lo=-44+lid[1]+mira[1]*.15; c_=lo+3; up=up+(c_-up)*max(0,min(1,par)); up=max(up,c_)
            a.rotation_quaternion=Quaternion((0,1,0),R(lid[2]*s))@Quaternion((1,0,0),-R(up)); b.rotation_quaternion=Quaternion((1,0,0),-R(lo))
        for s,o,l in g.cejas:
            o.location=l+V((0,0,ceja[0]+(ceja2 if s>0 else 0))); o.rotation_euler=(0,R(-ceja[1]*s),0)
        g._boca(*boca)
        M=Matrix.Translation(V(root[:3]))@Matrix.Rotation(R(root[3]),4,'Z')@Matrix.Scale(e,4)@Matrix.Translation(V((0,0,.80+sube)))@Euler([R(q) for q in lean]).to_matrix().to_4x4(); g.M=M; g.MR=Matrix.Translation(V(root[:3]))@Matrix.Rotation(R(root[3]),4,'Z')@Matrix.Scale(e,4)
        for s,h in((-1,R_),(1,L_)): g._brazo(s,h or {},M,e,t)
        if g.pier:
            for s in(-1,1): g._pierna(s,(pies or {}).get(s,((s*.085,0,0),0)),M,e)
    def _pierna(g,s,q,M,e):
        T,z=g.pier[s]; (pie,pitch)=q; f=g.MR@V(pie); hip=M@V((s*.085,0,-.02)); to=f+(g.MR.to_3x3()@V((0,.012,.10))); fr=(g.MR.to_3x3()@V((0,-1,0))).normalized()
        k=ik(hip,to,.37*e,.36*e,fr); T.pon([hip,(hip+k)/2,k,(k+to)/2,to],[.088*e,.080*e,.066*e,.060*e,.062*e]); z.location=f; z.scale=(e,)*3; z.rotation_euler=(R(pitch),0,g.root.rotation_euler.z)
    def _brazo(g,s,h,M,e,t):
        """h: pos (local al pecho, o mundo si 'w'), dedos (dir), palma (normal), forma, polo"""
        d=g.br[s]; M3=M.to_3x3().normalized(); S0=M@V((g.hom[0]*s,g.hom[1],g.hom[2])); w=h.get('w'); pos=h.get('pos',(s*.255,-.03,-.06)); T=V(pos) if w else M@V(pos)
        de=V(h.get('dedos',(s*.05,-.25,-1))); pa=V(h.get('palma',(-s,0,0))); de=(de if w else M3@de).normalized(); pa=(pa if w else M3@pa); pa=(pa-de*pa.dot(de)).normalized()
        po=V(h.get('polo',(s*.7,.7,-.5))); po=M3@po; L1,L2=g.L[0]*e,g.L[1]*e; k=ik(S0,T,L1,L2,po); T=k+(T-k).normalized()*L2 if (T-k).length>L2*1.001 else T
        r=[q*e for q in g.rb]; a=(S0+k)/2; b=(k+T)/2; dirf=(T-k).normalized(); inn=S0+(M3@V((-s*.05*e,0,-.005)))
        if d['ante'] is None: d['manga'].pon([inn,S0+(k-S0)*.12,a,k,b,T-dirf*.008*e],[r[0]*.95,r[0]*1.18,r[0]*1.06,r[1]*1.12,r[1]*1.02,r[2]*1.18]); d['puno'].pon([T-dirf*.030*e,T-dirf*.002*e],[r[2]*1.30,r[2]*1.33])
        else:
            q=S0+(k-S0)*.80; d['manga'].pon([inn,S0+(k-S0)*.12,S0+(k-S0)*.45,q],[r[0]*.95,r[0]*1.18,r[0]*1.16,r[0]*1.18]); d['puno'].pon([S0+(k-S0)*.74,q+(k-S0)*.03],[r[0]*1.23,r[0]*1.25]); d['ante'].pon([S0+(k-S0)*.5,S0+(k-S0)*.8,k,b,T+dirf*.012*e],[r[0]*.86,r[1]*.98,r[1],r[1]*.88,r[2]*.80])
        y=de.cross(-pa) if False else pa.cross(de)*-1; m=Matrix((de,(-pa).cross(de),-pa)).transposed(); d['m'].location=T; d['m'].rotation_quaternion=m.to_quaternion(); d['m'].scale=(e*g.c.get('mano_e',1),)*3; g.__dict__.setdefault('mw',{})[s]=(T,de,pa)
        fo=h.get('forma','suelta')
        for n_,l in d['f'].items():
            for o in l: o.hide_render=n_!=fo
    def _boca(g,o=0,s=0,r=0,asim=0,dien=1):
        """o abre 0..1, s sonrisa -1..1, r redondea 0..1, asim ladea"""
        w=g.bw*(1+.16*max(0,s)-.42*r+.05*o); N=g.NB; X=np.linspace(-1,1,N); mid=s*.020*(X**2-.35)+asim*.012*X; cu=(1-np.abs(X)**(2.2-.4*r))**(.75); up=mid+(.006+.016*r)*o*cu+.0012*cu; lo=mid-(.052+.004*r)*o*cu-.0012*cu; zb=g.zb+.004*r*o
        def P(xs,zs,off): return np.array([(x,g.sup(x,z)-off,z) for x,z in zip(xs,zs)])
        x=X*w; g.mb.data.vertices.foreach_set('co',np.concatenate([P(x,zb+lo+(up-lo)*q,.0022) for q in np.linspace(0,1,7)]).ravel()); g.mb.data.update()
        hay=o>.10; 
        dt=np.minimum(.016*dien,(up-lo)*.45); g.md.hide_render=not hay; g.ml.hide_render=o<.3
        if hay: g.md.data.vertices.foreach_set('co',np.concatenate([P(x*.93,zb+up-dt+dt*q,.0045) for q in np.linspace(0,1,4)]).ravel()); g.md.data.update()
        if o>=.3: le=np.minimum(.022,(up-lo)*.42)*np.clip(1-np.abs(X)**3,0,1); g.ml.data.vertices.foreach_set('co',np.concatenate([P(x*.72,zb+lo*1.0+le*q,.0040+.004*sn(math.pi*q*.5)) for q in np.linspace(0,1,4)]).ravel()); g.ml.data.update()
        gl=g.c.get('labio_g',.0042)
        for T,l,k,q in((g.lab[0],up,1,.9),(g.lab[1],lo,-1,1.15)):
            i=np.linspace(0,N-1,9).astype(int); T.pon(P(x[i],zb+l[i]+k*gl*.35,.002),[gl*.35]+[gl*q]*7+[gl*.35])
        g.o_=o
def ik(a,b,l1,l2,polo):
    d=b-a; n=min(d.length,(l1+l2)*.9995); u=d.normalized(); x=(l1*l1-l2*l2+n*n)/(2*n); h=math.sqrt(max(0,l1*l1-x*x)); p=polo-u*polo.dot(u)
    p=p.normalized() if p.length>1e-5 else V((0,0,1)); return a+u*x+p*h
