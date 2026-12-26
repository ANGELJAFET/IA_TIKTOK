"""Sombras que despiertan: animales de sombra con la noche adentro. Una sola piel continua (remesh por cuadro), ojos de luz, humo en la crin."""
from lib import *; import lib
from real import G
import numpy as np
A_=np.array
def humo(n,rim='#5a63ff',est='#aab4ff',k=1.,alfa=True,mancha=False):
    """negro con orilla de luz, chispas de estrella adentro y borde que se deshace"""
    g=G(n); P=g.nd('ShaderNodeTexCoord').outputs['Object']; mv=g.nd('ShaderNodeVectorMath',{0:P,1:(0,0,0)},operation='ADD',name='MOV'); P=mv.outputs[0]
    f=g.nd('ShaderNodeLayerWeight',{0:.38}).outputs[1]; z=g.ru(P,3.2,5,.6,1.2); g.fin('#04050a',.62,g.bu(g.ru(P,9,4),.35,.03),0.,Specular_IOR_Level=.25)
    v=g.nd('ShaderNodeTexVoronoi',{'Vector':P,'Scale':15.}); s=g.rg(v.outputs['Distance'],.075,.02); s=g.ma('MULTIPLY',s,g.rg(g.eje(v.outputs['Color'],0),.55,.75)); s=g.ma('MULTIPLY',s,g.rg(g.ru(P,1.3,3),.42,.62))
    r=g.ma('MULTIPLY',g.rg(f,.52,1.),g.rg(z,.34,.66,.10,1.)); e1=g.nd('ShaderNodeEmission',{0:rim,1:g.ma('MULTIPLY',r,1.25*k)}); e2=g.nd('ShaderNodeEmission',{0:est,1:g.ma('MULTIPLY',s,3.2*k)})
    if mancha: q=g.vo(P,7.5); an=g.ma('MULTIPLY',g.rg(q,.20,.27),g.rg(q,.42,.35)); an=g.ma('MULTIPLY',an,g.rg(g.ru(P,9,3),.42,.55)); g.pon(e2.inputs[1],g.ma('ADD',g.ma('MULTIPLY',an,.42*k),g.ma('MULTIPLY',s,.6)))
    a=g.nd('ShaderNodeAddShader',{0:e1.outputs[0],1:e2.outputs[0]}); b=g.nd('ShaderNodeAddShader',{0:g.b.outputs[0],1:a.outputs[0]}); sal=b.outputs[0]
    if alfa: t=g.nd('ShaderNodeBsdfTransparent'); q=g.ma('MULTIPLY',g.rg(f,.70,.97),g.rg(z,.62,.42)); sal=g.nd('ShaderNodeMixShader',{0:q,1:sal,2:t.outputs[0]}).outputs[0]
    g.t.links.new(sal,g.o.inputs[0]); return g.m
def hebra(n,rim,k=1.):
    """crin de humo: se transparenta hacia la punta (uv.y)"""
    g=G(n); uv=g.nd('ShaderNodeUVMap').outputs[0]; y=g.eje(uv,1); f=g.nd('ShaderNodeLayerWeight',{0:.4}).outputs[1]; g.fin('#04050a',.7,None,0.,Specular_IOR_Level=.2); e=g.nd('ShaderNodeEmission',{0:rim,1:g.ma('MULTIPLY',g.rg(f,.35,1.),.9*k)}); b=g.nd('ShaderNodeAddShader',{0:g.b.outputs[0],1:e.outputs[0]}); t=g.nd('ShaderNodeBsdfTransparent'); q=g.ma('MAXIMUM',g.rg(y,.35,1.),g.rg(f,.75,1.)); m=g.nd('ShaderNodeMixShader',{0:q,1:b.outputs[0],2:t.outputs[0]}); g.t.links.new(m.outputs[0],g.o.inputs[0]); return g.m
def curva(P,nr):
    P=A_([tuple(q) for q in P],float); n=len(P); X=np.linspace(0,n-1,nr); t=np.gradient(P,axis=0) if n>2 else np.repeat((P[1:]-P[:1]),2,0); i=np.minimum(X.astype(int),n-2); u=(X-i)[:,None]
    return (2*u**3-3*u**2+1)*P[i]+(u**3-2*u**2+u)*t[i]+(-2*u**3+3*u**2)*P[i+1]+(u**3-u**2)*t[i+1],X
def tnp(P,r,nr=14,nu=12,ap=1.):
    """vértices de un tubo cerrado con tapas redondas"""
    C,X=curva(P,nr); r=np.interp(X,np.arange(len(r)),r); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; ref=A_([1.,0,0]) if abs(T[0][0])<.8 else A_([0,1.,0]); N=np.cross(T[0],ref); N/=np.linalg.norm(N); a=np.linspace(0,tau,nu,endpoint=False); vs=[]
    for c,tt,rr in zip(C,T,r): N=N-tt*np.dot(N,tt); N/=np.linalg.norm(N)+1e-9; B=np.cross(tt,N); vs.append(c+rr*(np.cos(a)[:,None]*N*ap+np.sin(a)[:,None]*B))
    return np.concatenate(vs+[C[:1]-T[:1]*r[0]*.6,C[-1:]+T[-1:]*r[-1]*.6])
def tcar(nr,nu):
    F=[]
    for j in range(nr-1):
        for i in range(nu): a=j*nu+i; b=j*nu+(i+1)%nu; F.append((a,b,b+nu,a+nu))
    for i in range(nu): b=(i+1)%nu; F.append((b,i,nr*nu)); F.append(((nr-1)*nu+i,(nr-1)*nu+b,nr*nu+1))
    return F
def enp(c,r,M=None,nu=16,nv=10):
    v=A_([(sn(math.pi*j/(nv-1))*cs(tau*i/nu)*r[0],sn(math.pi*j/(nv-1))*sn(tau*i/nu)*r[1],cs(math.pi*j/(nv-1))*r[2]) for j in range(nv) for i in range(nu)]); v=v@A_(M).T if M is not None else v; return v+A_(c)
ESP={ # tamaño, hocico (largo, grosor), oreja (largo, ancho, separación), cuello, cola, patas
 'cadejo':dict(hoc=(.40,.150),ore=(.46,.115,30),crin=1.,cola=(1.35,.13),pata=.125,cue=.27,pecho=.45,lomo=.31,rim='#5560ff',est='#b9c2ff',ojo='#ff9a0a',ojo_r=.110,cab=.290,hx=.150,cas=1,z=(1.26,1.42),cz=(-.74,.30)),
 'jaguar':dict(hoc=(.20,.145),ore=(.09,.095,48),crin=.0,cola=(1.45,.075),pata=.110,cue=.23,pecho=.30,lomo=.26,rim='#ff2a3c',est='#ff4a50',ojo='#ff3a20',ojo_r=.080,cab=.235,hx=.122,cas=0,z=(1.02,1.02),cz=(-.76,.20)),
 'venado':dict(hoc=(.30,.090),ore=(.26,.080,72),crin=.0,cola=(.25,.07),pata=.060,cue=.135,pecho=.27,lomo=.23,rim='#1fd9bd',est='#a8fff0',ojo='#4dffe4',ojo_r=.078,cab=.170,hx=.100,cas=1,cuerno=1,z=(1.32,1.42),cz=(-.52,.66)),
 'perro':dict(hoc=(.24,.10),ore=(.20,.10,50),crin=.0,cola=(.6,.05),pata=.080,cue=.16,pecho=.27,lomo=.23,rim='#ffb03a',est='#ffe0a0',ojo='#ffc21c',ojo_r=.085,cab=.215,hx=.110,cas=0,z=(1.0,1.05),cz=(-.55,.40)),
 'garza':dict(hoc=(.50,.045),ore=(.05,.03,60),crin=.0,cola=(.35,.10),pata=.035,cue=.075,pecho=.24,lomo=.19,rim='#c47bff',est='#e8caff',ojo='#d9a0ff',ojo_r=.060,cab=.125,hx=.075,cas=1,z=(1.22,1.26),cz=(-.36,.80))}
def parpado(r,m,p,k):
    """media cáscara; por atrás sigue de largo para que no asome el ojo"""
    nu,nv=32,14; v=[]
    for j in range(nv):
        for i in range(nu): b=tau*i/nu; at=max(0,sn(b))**.6; a=(math.pi/2+at*R(80))*j/(nv-1); v.append((r*1.13*sn(a)*cs(b),r*1.13*sn(a)*sn(b),r*1.13*cs(a)*k))
    return malla('Pb',v,[q[::-1] if k>0 else q for q in rejilla(nu,nv)],m,p)
class Bestia:
    """mira a -Y. e: escala. Alto del lomo sin escala: 1.45"""
    def __init__(g,tipo='cadejo',e=1.,vox=.030,n=None,k=1.,corte=False):
        g.c=c=ESP[tipo]; g.tipo=tipo; g.e=e; g.n=n or tipo; g.k=k; g.root=vac('Be'+g.n); g.root.scale=(e,)*3; g.m=humo('Hum'+g.n,c['rim'],c['est'],k,mancha=tipo=='jaguar'); g.mh=hebra('Heb'+g.n,c['rim'],k); g.corte=corte
        g.pat={(s,q):None for s in(-1,1) for q in(0,1)}; g.V=None; g.pon(0,_ini=True); v,F=g._malla(); g.o=malla('Piel'+g.n,v,F,g.m,g.root); r=g.o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; r.use_smooth_shade=True; r.use_remove_disconnected=True; r.threshold=.08; s=g.o.modifiers.new('s','SMOOTH'); s.factor=.5; s.iterations=5
        tx=D.textures.new('Tx'+g.n,'CLOUDS'); tx.noise_scale=.16; d=g.o.modifiers.new('d','DISPLACE'); d.texture=tx; d.strength=.035*(c['crin']>.5)+(.012 if not c.get('cuerno') else .003); d.mid_level=.5; g.dc=vac('DC'+g.n,(0,0,0),g.root); d.texture_coords='OBJECT'; d.texture_coords_object=g.dc
        # ojos
        g.h=vac('Hb'+g.n,(0,0,0),g.root); g.h.rotation_mode='QUATERNION'; g.oj=[]; oc=c['ojo']; mo=mat('OjoB'+g.n,oc,.3,em=2.6*k); mp=mat('PupB','#050206',.2,coat=1); mbr=mat('BrilloB','#ffffff',.3,em=5); ml=mat('ParB'+g.n,'#04050a',.7); r=c['ojo_r']
        for s in(-1,1):
            q=vac('Oj',(s*c['hx'],-.62*c['cab'],.30*c['cab']),g.h); q.rotation_euler=(R(-8),0,R(s*24)); qe=vac('Qe',(0,0,0),q); qe.scale=(1,.58,1); b=esfera('Ob',(0,0,0),r,mo,qe,nu=28,nv=18); pu=vac('Pu',(0,-r*.44,0),q); esfera('Op',(0,0,0),(r*.42,r*.22,r*.58),mp,pu,nu=20,nv=12); esfera('Obr',(-r*.18,-r*.20,r*.24),(r*.14,r*.06,r*.15),mbr,pu,nu=10,nv=8)
            L=[]
            for k_ in(1,-1): l=vac('Lb',(0,0,0),qe); l.rotation_mode='QUATERNION'; parpado(r,ml,l,k_); L.append(l)
            g.oj.append((s,q,pu,L,b))
        g.moj=mo; g.luz=[]
        # dientes
        md=mat('DieB','#efe2c4',.35,coat=.3); g.dA=vac('DA',(0,0,0),g.h); g.dB=vac('DB',(0,0,0),g.h); hl,hg=c['hoc']
        if tipo in('cadejo','jaguar'):
            for s in(-1,1):
                for i in range(5):
                    y=-(.55*c['cab']+hl*(.95-.20*i)); x=s*hg*(.62+.09*i) if i else s*hg*.40; l=.085 if i==1 else .045
                    for p,sg in((g.dA,-1),(g.dB,1)): tubo('Di',[(x,y,0),(x,y-.006,sg*l*.6),(x*.96,y-.004,sg*l)],[.018,.013,.002],md,p,nr=6,nu=8)
        # crin de humo
        g.cr=[]; rg=random.Random(4); N=int(150*c['crin']) if c['crin']>.05 else 0
        for i in range(N): q=rg.random(); g.cr.append((q,rg.uniform(-1,1),rg.uniform(.5,1.3)*.46,rg.uniform(0,6),rg.uniform(.045,.085)))
        g.ncr,g.nuc=9,7; f=tcar(g.ncr,g.nuc); w=g.ncr*g.nuc+2; g.oc=None
        if N: F=[tuple(a+w*i for a in q) for i in range(N) for q in f]; uv=[(0,j/(g.ncr-1)) for j in range(g.ncr) for _ in range(g.nuc)]+[(0,0),(0,1)]; g.oc=malla('Crin'+g.n,np.zeros((w*N,3)),F,g.mh,g.root,uv*N)
        g.pon(0)
    def _malla(g):
        v=[];F=[];o=0
        for vv,f in g.V: v.append(vv); F+=[tuple(a+o for a in q) for q in f]; o+=len(vv)
        return np.concatenate(v),F
    def pon(g,t,root=(0,0,0,0),cab=(0,0,0),cuello=(0,0,0),baja=0.,pies=None,cola=(0,0),boca=0.,ojo=1.,tri=0.,mira=(0,0),par=0.,oreja=0.,lomo=0.,sale=1.,enoj=0.,ech=0.,viento=(0,.25,.5),agita=1.,_ini=False,luz=1.):
        """cab: cabeceo,ladeo,giro en grados. cuello: desplazamiento de la cabeza. baja: agacha el cuerpo. ech: 0..1 echado. pies: {(lado,0 del/1 tras):(x,y,z)}. sale 0..1: brota del suelo. tri: tristeza de párpados; enoj: enojo"""
        c=g.c; g.root.location=root[:3]; g.root.rotation_euler=(0,0,R(root[3])); br=.012*sn(t*2.2); b=baja+ech*.98
        hc=V((0,.62,c['z'][0]-b+br*.5)); pc=V((0,-.52,c['z'][1]-b+br)); md=(hc+pc)/2+V((0,0,-.05+lomo)); cu=pc+V((0,c['cz'][0]*.38,c['cz'][1]*.45+.05)); cz=pc+V((0,c['cz'][0],c['cz'][1]))+V(cuello)
        Mh=Euler((R(cab[0]),R(cab[1]),R(cab[2])),'XYZ').to_matrix(); g.Mh=Mh; X=lambda p:cz+Mh@V(p)
        P,L,nv=c['pecho'],c['lomo'],c['cab']; hl,hg=c['hoc']; U=[]; T=lambda pts,r,nr=14,nu=12,ap=1.:U.append((tnp(pts,r,nr,nu,ap),tcar(nr,nu)))
        T([hc+V((0,.24,-.05)),hc,md,pc,pc+V((0,-.22,-.03))],[L*.55,L,L*.92,P,P*.62],18,18)
        T([pc+V((0,.02,.02)),cu,(cu+cz)/2+V((0,.05,.05)),cz+Mh@V((0,.10,-.02))],[P*.92,c['cue']*1.30,c['cue'],c['cue']*.86],14,16)
        U.append((enp(cz,(nv*.98,nv*1.05,nv*.95),Mh),[q[::-1] for q in rejilla(16,10)]))
        T([X((0,-nv*.35,-.02)),X((0,-nv*.9,-.02)),X((0,-nv*.55-hl*.65,-.045)),X((0,-nv*.55-hl,-.05))],[nv*.80,hg*1.25,hg,hg*.72],10,14)         # hocico
        a=R(26*boca); jy=-nv*.30; J=lambda y,z:X((0,jy+(y-jy)*cs(a)+(z+.10)*sn(a)*0-0,-.10+(y-jy)*sn(a)+z+.0)); T([J(-nv*.2,-.02),J(-nv*.55-hl*.45,-.035),J(-nv*.55-hl*.90,-.02)],[nv*.52,hg*.72,hg*.48],8,12)     # quijada
        ol,ow,os_=c['ore']
        for s in(-1,1):
            an=R(os_+oreja*38*1+2.5*sn(t*3+s)); d=Mh@V((s*sn(an),.32+.55*oreja,cs(an))).normalized(); p=X((s*nv*.58,.05,nv*.66)); T([p-d*.06,p+d*ol*.35,p+d*ol*.75,p+d*ol],[ow*.95,ow,ow*.60,.016],9,10,.62)
            if c.get('cuerno'):
                p=X((s*nv*.36,.03,nv*.85)); dd=lambda x,y,z:Mh@V((s*x,y,z)); Q=[p,p+dd(.14,.10,.22),p+dd(.32,.10,.44),p+dd(.34,-.02,.70),p+dd(.22,-.10,.88)]; T(Q,[.046,.044,.040,.036,.024],14,8); T([Q[1],Q[1]+dd(.02,-.14,.14),Q[1]+dd(.0,-.20,.26)],[.036,.032,.022],7,8); T([Q[2],Q[2]+dd(.14,-.02,.10),Q[2]+dd(.20,-.06,.26)],[.035,.030,.022],7,8); T([Q[3],Q[3]+dd(.12,.04,.10),Q[3]+dd(.16,.02,.22)],[.032,.028,.020],7,8)
        pr=c['pata']; g.fo={}
        for s in(-1,1):
            for q in(0,1):
                ho=(pc if q==0 else hc)+V((s*(P if q==0 else L)*.62,.0 if q==0 else .05,-.10)); f0=V((s*.24,-.50 if q==0 else .74,0)); f=V((pies or {}).get((s,q),f0)); f=f+(V((s*.10,-.42 if q==0 else -.10,0)))*ech if (s,q) not in (pies or {}) else f; to=f+V((0,.02,.09)); g.fo[(s,q)]=f
                l=.52*c['z'][1]; k=ik(ho,to,l,l,V((0,1 if q==0 else -1,.1))); 
                if q==1: j=to+V((0,.13,.26)); k=ik(ho,j,.42*c['z'][0]+.06,.42*c['z'][0]+.02,V((0,-1,.1))); T([ho,(ho+k)/2,k,j,to],[pr*1.9,pr*1.65,pr*1.05,pr*.78,pr*.80],14,12)
                else: T([ho,(ho+k)/2,k,(k+to)/2,to],[pr*1.75,pr*1.45,pr*.95,pr*.80,pr*.80],14,12)
                T([f+V((0,.05,.055)),f+V((0,-.03,.055)),f+V((0,-.13 if not c['cas'] else -.08,.045))],[pr*.85,pr*1.02,pr*.75 if not c['cas'] else pr*.85],7,12)
        tl,tr=c['cola']; w=lambda k:.22*sn(t*2.1-k*1.1)*agita; e=hc+V((0,.34,-.04)); T([e-V((0,.16,0)),e+V((w(0)*.3+cola[0]*.2,tl*.30,.02+cola[1]*.3)),e+V((w(1)*.7+cola[0]*.6,tl*.66,-.18+cola[1]*.9)),e+V((w(2)+cola[0],tl*.95,-.30+cola[1]*1.6))],[tr*1.0,tr*1.0,tr*1.25,.012],14,10)
        g.V=U; g.cz=cz; g.pc=pc; g.hc=hc
        if _ini: return
        v,_=g._malla()
        if sale<1: v[:,2]=np.where(v[:,2]>0,v[:,2],0); z=1.95*sale+.03; k=np.clip(v[:,2]/2.1,0,1); v[:,2]=v[:,2]*sale; v[:,:2]*=(1+.35*(1-sale)*(1-k))[:,None]
        g.o.data.vertices.foreach_set('co',v.ravel()); g.o.data.update(); g.dc.location=(0,.1*t,-.35*t); n=g.m.node_tree.nodes.get('MOV'); n.inputs[1].default_value=(0,0,-.10*t)
        g.h.location=cz if sale>=1 else V((cz.x,cz.y,cz.z*sale)); g.h.rotation_quaternion=Mh.to_quaternion(); g.h.scale=(1,1,max(.05,sale)); r=c['ojo_r']
        for s,q,pu,(l1,l2),b in g.oj:
            q.scale=(ojo,1,ojo); pu.location=(mira[0]*r*.012,-r*.44+abs(mira[0])*r*.004,mira[1]*r*.012); up=52-30*enoj*.6-22*tri*.5; lo=-46+10*enoj; cc=lo+4; up=up+(cc-up)*max(0,min(1,par)); l1.rotation_quaternion=Quaternion((0,1,0),R((18*tri-26*enoj)*s))@Quaternion((1,0,0),-R(up)); l2.rotation_quaternion=Quaternion((1,0,0),-R(lo))
            for z_ in pu.children: z_.hide_render=par>.72
        g.dA.location=(0,0,-.055); g.dB.location=(0,jy-jy*cs(a),-.105+jy*0-.0); g.dB.rotation_euler=(-a*-1,0,0) if False else (a,0,0); g.dB.location=(0,jy-jy*cs(a),-.10-jy*sn(a)*1.0); g.dA.hide_render=g.dB.hide_render=False
        for p in(g.dA,g.dB):
            for o in p.children: o.hide_render=boca<.28
        g.moj.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.6*g.k*luz
        if g.oc:
            vs=[]; vi=V(viento)
            for q,lat,l,fa,rr in g.cr:
                if q<.5: u=q/.5; ba=cz.lerp(pc,u)+V((lat*c['cue']*.9,.16,(1-u)*.12+c['cue']*.8)); dr=V((lat*.9,1.0,.42))
                else: u=(q-.5)/.5; ba=pc.lerp(hc,u)+V((lat*P*.6,0,P*.62*(1-.25*u)+.06)); dr=V((lat*.8,1.0,.25)); l*=.85
                dr=(dr.normalized()+vi*.5+V((.25*sn(t*2.3+fa),.12*sn(t*1.7+fa*2),.18*sn(t*2.9+fa)))*agita).normalized(); p1=ba+dr*l*.45+V((.05*sn(t*3+fa),0,.05)); p2=p1+(dr+V((.8*sn(t*2.6+fa+1),.0,.75+.4*sn(fa*3)))).normalized()*l*.55; x=tnp([ba-dr*.10,ba,p1,p2],[rr,rr,rr*.62,.004],g.ncr,g.nuc)
                if sale<1: x[:,2]*=sale
                vs.append(x)
            g.oc.data.vertices.foreach_set('co',np.concatenate(vs).ravel()); g.oc.data.update()
def charco(n='Charco',rim='#5560ff',k=1.):
    """sombra plana en el suelo: mancha negra con orilla de humo. Se escala y se mueve como un objeto; mide 1 de radio"""
    g=G(n); P=g.nd('ShaderNodeTexCoord').outputs['Object']; mv=g.nd('ShaderNodeVectorMath',{0:P,1:(0,0,0)},operation='ADD',name='MOV'); d=g.nd('ShaderNodeVectorMath',{0:P},operation='LENGTH').outputs['Value']; z=g.ru(mv.outputs[0],2.4,5,.6,.8); q=g.ma('ADD',d,g.ma('MULTIPLY',g.ma('SUBTRACT',z,.5),.7)); g.fin('#020308',.8); e=g.nd('ShaderNodeEmission',{0:rim,1:g.ma('MULTIPLY',g.rg(q,.62,.86),.8*k)}); b=g.nd('ShaderNodeAddShader',{0:g.b.outputs[0],1:e.outputs[0]}); t=g.nd('ShaderNodeBsdfTransparent'); m=g.nd('ShaderNodeMixShader',{0:g.rg(q,.80,.92),1:b.outputs[0],2:t.outputs[0]}); g.t.links.new(m.outputs[0],g.o.inputs[0])
    o=malla(n,[(-1.3,-1.3,0),(1.3,-1.3,0),(1.3,1.3,0),(-1.3,1.3,0)],[(0,1,2,3)],g.m,None,None,False); return o
