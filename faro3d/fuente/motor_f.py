"""Armazón de El faro que se apaga: isla, mar y barcos que se mueven, luz, neblina, y gestos."""
import t_isla as TI_
from t_isla import *
import base3
from base3 import toma,REG,DU,INI,voz,palabra,habla,Cam,emi,TI
FPS=24
_ar2=TI_.area
def area(*a,**k): o=_ar2(*a,**k); o.visible_camera=False; return o
def nodo_k(m,v):   # la perilla de un material: el multiplicador que vale v
    return next(n.inputs[1] for n in m.node_tree.nodes if n.type=='MATH' and n.operation=='MULTIPLY' and not n.inputs[1].is_linked and abs(n.inputs[1].default_value-v)<1e-6)
# ---------- mar vivo
class Mar:
    def __init__(s,cx=6,cy=-12,n=400,noche=True,bru=None,cal=1.,**k):
        s.o=mar(0,cal,cx,cy,n,noche,bru or('#17324a' if noche else '#b7cbd8'),**k); lej=1500; u=np.linspace(-1,1,n); gg=np.sinh(u*5.2); gg=gg/gg.max()*lej; s.X,s.Y=np.meshgrid(cx+gg,cy+gg); D_=np.hypot(s.X-cx,s.Y-cy); s.H=alto(s.X,s.Y); s.fa=np.clip(1.2-D_/420,.3,1)*np.where(s.H>-3,np.clip((-s.H)/2.0,.12,1),1); s.rr=np.exp(-((np.hypot(s.X-BX,s.Y-BY))/5.2)**2); s.cal=cal
        s.S=np.clip(1-(-s.H)/1.9,0,1)*(s.H>-3.2); me=s.o.data; s.li=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',s.li); s.uv=me.uv_layers[0]; s.cen=(cx,cy); s.B=[]; s.co=np.stack([s.X,s.Y,s.X*0],2).reshape(-1,3).astype(np.float32); s.o.data.materials[0].use_backface_culling=False
    def an(s,t,rem=0.,seca=0.):
        """rem: remolino en la bahía; seca: el agua baja en la bahía"""
        ola=.10*np.sin(t*1.3)*s.S; Q=olas(s.X,s.Y,t,s.cal)*s.fa-(rem+seca)*s.rr+ola
        if rem: a=np.arctan2(s.Y-BY,s.X-BX); r=np.hypot(s.X-BX,s.Y-BY); Q=Q+.16*rem*np.sin(3*a+r*1.1+t*4.2)*np.exp(-(r/7)**2)
        s.co[:,2]=Q.ravel(); s.o.data.vertices.foreach_set('co',s.co.ravel()); C=np.clip(.5+.9*(Q+rem*s.rr)/.45+(.35*rem*s.rr if rem else 0),0,1.2); uv=np.stack([np.clip(s.S+ola*.8,0,1).ravel(),C.ravel()],1)[s.li]; s.uv.data.foreach_set('uv',uv.astype(np.float32).ravel()); s.o.data.update()
    def z(s,x,y,t,rem=0.): h=float(alto(np.float64(x),np.float64(y))); f=(min(1,max(.12,-h/2)) if h>-3 else 1)*min(1,max(.3,1.2-math.hypot(x-s.cen[0],y-s.cen[1])/420)); return float(olas(np.float64(x),np.float64(y),t,s.cal))*f-rem*math.exp(-(math.hypot(x-BX,y-BY)/5.2)**2)
    def hueco(s,B,e=1.):
        """dentro del casco no hay agua"""
        m=s.o.data.materials[0]; g=G.__new__(G); g.t=m.node_tree; N=g.t.nodes; out=next(n for n in N if n.type=='OUTPUT_MATERIAL' and n.is_active_output); sh=out.inputs[0].links[0].from_socket; tc=g.nd('ShaderNodeTexCoord'); tc.object=B; o=tc.outputs['Object']; x,y=g.eje(o,0),g.ma('ABSOLUTE',g.eje(o,1))
        w=g.ma('MULTIPLY',.505,g.ma('SUBTRACT',1.,g.ma('MULTIPLY',.98,g.ma('POWER',g.ma('MAXIMUM',g.ma('DIVIDE',x,1.9),0.),2.4)))); k=g.ma('MULTIPLY',g.ma('LESS_THAN',y,w),g.ma('LESS_THAN',g.ma('ABSOLUTE',x),1.82)); mx=g.nd('ShaderNodeMixShader'); tr=g.nd('ShaderNodeBsdfTransparent'); L=g.t.links; L.new(k,mx.inputs[0]); L.new(sh,mx.inputs[1]); L.new(tr.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],out.inputs[0]); return s
    def flota(s,B,x,y,t,rz,e=1.,rem=0.,al=.06):
        """el barco sube y baja con la ola"""
        d=1.2*e; c,q=cs(R(rz)),sn(R(rz)); z=lambda a,b: s.z(x+a*c-b*q,y+a*q+b*c,t,rem); zz=(z(d,0)+z(-d,0)+z(0,.5*e)+z(0,-.5*e))/4; B.location=(x,y,zz+al*e); B.rotation_euler=(math.atan2(z(0,.5*e)-z(0,-.5*e),e)*.6+R(1.5)*sn(t*1.1),-math.atan2(z(d,0)-z(-d,0),2*d)*.8+R(1.2)*sn(t*.9+1),R(rz+1.2*sn(t*.6)))
# ---------- luz de la torre
class Haz:
    def __init__(s,a,b,r1,r2,fu=.16,c='#7ff5e2'): s.a,s.b=V(a),V(b); s.fu=fu; s.o=haz(a,b,r1,r2,c,fu); s.k=nodo_k(s.o.data.materials[0],fu)
    def an(s,k=1.,az=0.): s.k.default_value=s.fu*k; s.o.hide_render=k<.01; d=Matrix.Rotation(R(az),3,'Z')@(s.b-s.a); s.o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
class Halo:
    """resplandor de la luz vista de lejos"""
    def __init__(s,p,r=4.,f=1.6,c='#5fe8d4'): g=G('Halo'); lw=g.nd('ShaderNodeLayerWeight',{0:.5}).outputs['Facing']; q=g.nd('ShaderNodeMath',{0:g.ma('POWER',g.ma('SUBTRACT',1.,lw),7.),1:f},operation='MULTIPLY'); e=g.nd('ShaderNodeEmission',{0:c,1:q.outputs[0]}); tr=g.nd('ShaderNodeBsdfTransparent'); ad=g.nd('ShaderNodeAddShader',{0:e.outputs[0],1:tr.outputs[0]}); g.t.links.new(ad.outputs[0],g.o.inputs[0]); s.k=q.inputs[1]; s.f=f; s.o=esfera('Halo',p,(r,r,r),g.m,nu=40,nv=24); s.o.visible_shadow=False; s.o.visible_diffuse=False
    def an(s,k): s.k.default_value=s.f*k; s.o.hide_render=bool(k<.01)
class Luz:
    """la tapa, su cuerda y la luz; u=0 destapada, 1 tapada"""
    def __init__(s,L,luz=1.,rope=True,x=-1.66,y=.50,dos=False):
        s.L=L; s.luz=luz; g=L['g']; cu=L['cum']; s.ti=L['ti']; [setattr(c,'hide_render',True) for c in g.children if c.name.split('.')[0] in(('CuA','CuB','Pol2') if rope else ('CuA',))]; s.y=y; s.a=Tubo('CuAm',cu,g,4,8); s.c=[]; s.xs=[x]+([-x] if dos else []) if rope else []
        for q in s.xs: s.c.append((q,Tubo('CuCm',cu,g,10,8),esfera('CuNm',(q,y,0),(.045,.045,.06),cu,g,nu=16,nv=10)))
        [(toro('Polm',(q,y,s.ti+.03),.075,.028,D.materials['HierroV'],g,(R(90),0,math.atan2(y,q)),nu=24,nv=8),tubo('CuBm',[(0,0,s.ti+.10),(q,y,s.ti+.10)],.018,cu,g,nr=4,nu=8)) for q in s.xs]
        s.pu=[c for c in g.children if c.name.split('.')[0]=='Pun']; s.p0=[V(c.location) for c in s.pu]
    def an(s,u,t=0,baja=(0,0),k=1.,suelta=0.,comb=(0,0)):
        """baja: cuánto cuelga de más cada cuerda; suelta: vaivén de la cuerda libre"""
        zb=2.02-1.27*u; s.L['camp'].location[2]=zb; s.a.pon([(0,0,zb+1.35),(0,0,s.ti)],[.018]*2); ki=k*(1+.05*sn(t*5.1)+.03*sn(t*8.7)); s.L['p'].data.energy=420*s.luz*ki; s.L['em'].default_value=4.6*s.luz*ki if not s.L['em'].is_linked else 0
        for n in s.L['mat'].t.nodes:
            if n.type=='EMISSION' and n.inputs[1].is_linked:
                m=n.inputs[1].links[0].from_node
                if m.type=='MATH' and not m.inputs[1].is_linked: m.inputs[1].default_value=4.6*s.luz*ki
        for i,(x,tu,no) in enumerate(s.c):
            z0=.60-.42*u-baja[i]; w=suelta*sn(t*3.1)*math.exp(-t*.5); f=comb[i]; y=s.y; tu.pon([(x,y,s.ti+.03),(x+f*.4,y,s.ti-.9),(x+f+w*.4,y,1.2),(x+w,y,z0)],[.018]*4); no.location=(x+w,y,z0)
        for i,(c,p) in enumerate(zip(s.pu,s.p0)): c.location=Matrix.Rotation(t*(.35+.02*(i%7))*(1 if i%2 else -1),3,'Z')@(p-V((0,0,1.30)))+V((0,0,1.30+.03*sn(t*1.7+i)))
def agarra(a,L,x,z,s=-1,codo=(-.12,.5,-.8),y=.50):
    """la mano rodea la cuerda a la altura z del cuarto"""
    bpy.context.view_layer.update(); iv=a.tor.matrix_world.inverted(); p=iv@(L['g'].matrix_world@V((x,y,z))); a.mano(s,p+V((-s*.074,.012,-.02)),codo)
def camina(g,t,f=5.,l=.16,h=.045,br=1,inc=4,manos=False):
    """pasos cortos: la bota no toca el abrigo"""
    p=t*f*math.pi
    for s in(-1,1): q=p+(0 if s>0 else math.pi); g.pie(s,(s*.115*g.w,-min(l,.15)*cs(q),min(h,.030)*max(0,sn(q))),0,R(-4*max(0,sn(q+.6))))
    g.cad.location[2]=getattr(g,'z0',.40)+(.040+.014*abs(cs(p)))*min(1,l/.10); g.tor.rotation_euler=(R(inc),R(2.5*sn(p)),R(4*cs(p)))
# ---------- neblina del pozo
class Neblina:
    def __init__(s,p,n=16,e=1.,c='#dfeef2',alfa=.5,r0=.16,r1=.75,alt=3.2,sem=3,vid=3.2,esp=.25,em=.9,sale=0.):
        s.sale=sale
        lib.S.cycles.transparent_max_bounces=40; g=G('Neb'); lw=g.nd('ShaderNodeLayerWeight',{0:.5}).outputs['Facing']; oi=g.nd('ShaderNodeObjectInfo'); al=oi.outputs['Alpha']; no=g.rg(g.ru(g.nd('ShaderNodeTexCoord').outputs['Object'],1.6,5,.65,.6),.30,.70,.25,1.); a=g.ma('MULTIPLY',g.ma('MULTIPLY',g.ma('POWER',g.ma('SUBTRACT',1.,lw),2.4),al),no); ad=g.nd('ShaderNodeEmission',{0:c,1:em}); tr=g.nd('ShaderNodeBsdfTransparent'); mx=g.nd('ShaderNodeMixShader',{0:a,1:tr.outputs[0],2:ad.outputs[0]}); g.t.links.new(mx.outputs[0],g.o.inputs[0])
        r=random.Random(sem); s.p=V(p); s.v=vid; s.q=[]
        for i in range(n): o=esfera('Neb',(0,0,-99),1,g.m,nu=28,nv=18); o.visible_shadow=False; s.q.append((o,i/n*vid,V((r.gauss(0,esp),r.gauss(0,esp),0)),r.uniform(.8,1.2),r.uniform(0,6)))
        s.r0,s.r1,s.al,s.a=r0*e,r1*e,alt*e,alfa
    def an(s,t,son=lambda t:1.,viento=(.25,.05)):
        """son(t0): cuánto echaba el pozo cuando nació la bocanada"""
        for o,t0,d,k,f in s.q:
            q=(t-t0)%s.v; u=q/s.v; a=son(t-q)*s.a*min(1,u*6)*(1-u)**1.2*.85
            if a<.004: o.location=(0,0,-99); continue
            if s.sale: L=s.sale*(ss(.12,1.,u)*1.0+.25*u); z=.42*ss(0,.35,u)+s.al*k*max(0,u-.45)**1.3; r=s.r0+(s.r1-s.r0)*u**1.3*k; o.location=s.p+d*(.3+.9*u)+V((.35*L*k+.06*sn(t+f)*u,-L,z))
            else: z=s.al*k*(1-(1-u)**1.6); r=s.r0+(s.r1-s.r0)*u**.7*k; o.location=s.p+d*(.3+1.4*u)+V((viento[0]*z+.1*sn(t+f)*u,viento[1]*z,z))
            o.scale=(r,r,r*.85); o.rotation_euler=(f,f*2,t*.3+f); o.color=(1,1,1,a)
# ---------- la isla entera, lista para moverse
class Isla:
    def __init__(s,noche=True,luz=2.4,flo=True,past=True,mar_=True,torre_=True,ojo=True,dien=True,rope=False,dos=False,cx=6,cy=-12,cal=1.,bru=None,abre0=0.,luzo=0.,haz_=None,n=400,muel=True,tapa=0.):
        s.t=terreno(); past and pasto(); s.L=torre(luz,tapa); casa_f(noche); pozo(); muel and muelle(); s.O=loma(abre0,(0,0),luzo) if ojo else None; s.D=dientes(0.) if dien else None; flo and flores(); s.z0=[q.location[2] if hasattr(q,'location') else 0 for q,_ in s.D[1][:-1]] if dien else []
        s.luz=Luz(s.L,luz,rope,dos=dos); s.mar=Mar(cx,cy,noche=noche,cal=cal,bru=bru,n=n) if mar_ else None; s.haz=Haz(TOP+V((.8,0,1.2)),haz_,.5,5.5,.16) if haz_ is not None else None
    def dien(s,sube,t=0,fase=0.):
        """sube 0..1; con fase, cada piedra va a su tiempo"""
        for i,((q,H),z) in enumerate(zip(s.D[1][:-1],s.z0)): k=sube(i) if callable(sube) else sube; q.location[2]=z+(H*.74)*k
        k=sube(7) if callable(sube) else sube; s.D[1][-1].location[2]=-2.6+2.6*k
    def ojo(s,abre,mira=(0,0),tr=0.):
        for sg,mx,l in s.O['lid']:
            l.rotation_euler=(R(-mx*abre) if sg>0 else R(mx*abre),0,0)
            for c in l.children:
                if c.name.startswith('Borde'): c.hide_render=abre<.015
        s.O['globo'].parent.rotation_euler=(R(mira[1]),0,R(mira[0]))
# ---------- gente
def dice(g,quien,id_,t,sonr=.3,an=.070):
    """la boca sigue la voz"""
    B=TI['boca'][quien]; f=min(len(B)-1,max(0,int(round((INI[id_]+t)*FPS)))); a,r=B[f]; g.boc(sonr*(1-.5*a),min(1,a*.95),an-.024*r)
def cara(g,cab=None,oj=None,cej=None,bo=None):
    if cab is not None: g.cab.rotation_euler=tuple(R(a) for a in cab)
    if oj is not None: g.mira(*oj)
    if cej is not None: g.cejas(*cej)
    if bo is not None: g.boc(*bo)
def quieto(g,l=.36,y=-.13,z=.02): [g.mano(s,(s*l*g.w**.5,y,z)) for s in(-1,1)]
def tararea(g,t,k=1.):
    g.parp(1.); g.boc(.35,.10+.05*sn(t*5),.036); g.cab.rotation_euler=(R(-3+2*sn(t*1.5)),R(4*sn(t*1.15)*k),R(3*sn(t*.8)*k)); g.tor.rotation_euler=(0,R(1.8*sn(t*1.15)*k),0); g.tor.scale=(1+.012*sn(t*2.2),)*2+(1+.016*sn(t*2.2),); g.cejas(.35,-.45)
def en_cuarto(g,L,x,y,rz): g.root.parent=L['g']; g.root.location=(x,y,.047); g.root.rotation_euler[2]=R(rz); return g
def sigue(g,x,y,rz,sue=True,z=None): g.root.location=(x,y,Z(x,y)+.03 if z is None else z); g.root.rotation_euler[2]=R(rz)
def tiembla(t,k=1.): return V((.035*sn(t*31)+.02*sn(t*47+1),.02*sn(t*37+2),.035*sn(t*41+.5)+.018*sn(t*53)))*k
lib_main=base3.main
