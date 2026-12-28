"""Piezas nuevas de Mi gallo se tragó el sol."""
from antigua import *
import antigua as AN_, lib
AN_.pistas=lambda:None      # sin los botones y el dedal de la otra historia
def noche_calle(k=1.,luna=1.,ama=0.,**kw):
    """calle de noche; amanece(u) la lleva al amanecer"""
    w=D.worlds.new('WN'); lib.S.world=w; w.use_nodes=True; t=w.node_tree; g=G.__new__(G); g.t=t; bg=next(x for x in t.nodes if x.type=='BACKGROUND'); d=g.nd('ShaderNodeTexCoord').outputs['Generated']; z=g.eje(d,2); c=g.mz(g.rg(z,0,.6),'#33437e','#0c1230')
    e=g.rg(g.vo(d,170),.055,.02); e=g.ma('MULTIPLY',e,g.rg(g.ru(d,60,2),.52,.60)); c=g.mz(g.ma('MULTIPLY',e,g.rg(z,.08,.25)),c,(14,13.4,12,1))
    v=g.nd('ShaderNodeValue'); v.name='AMA'; v.outputs[0].default_value=ama; al=g.mz(g.rg(z,.0,.22),'#ffb070',g.mz(g.rg(z,.15,.7),'#e9b7a6','#5b82bd')); nu=g.rg(g.ru(g.esc(d,(1.2,1.2,5)),2.2,7,.6,.5),.50,.66,0,.7); al=g.mz(nu,al,'#ffd9b0'); al=g.nd('ShaderNodeVectorMath',{0:al,3:2.6},operation='SCALE').outputs[0]; c=g.mz(v.outputs[0],c,al)
    t.links.new(c,bg.inputs[0]); bg.inputs[1].default_value=.55*k
    sol((.45,.55,-.7),1.5*luna,'#7f97ea',3); L=[o for o in lib.S.collection.objects if o.type=='LIGHT'][-1]; C=calle(**kw); crater(); N=[]
    for m in D.materials:
        if m.use_nodes:
            for n in m.node_tree.nodes:
                if n.type=='EMISSION': N.append(n)
    ca,cb=V(lin('#7f97ea')[:3]),V(lin('#ffc48a')[:3]); ha,hb_=V(lin('#18234f')[:3]),V(lin('#c9a6a0')[:3])
    def amanece(u):
        v.outputs[0].default_value=u; L.data.energy=1.5*luna+(3.4-1.5*luna)*u; L.data.color=ca.lerp(cb,u)
        for n in N: n.inputs[0].default_value=tuple(ha.lerp(hb_,u))+(1,); n.inputs[1].default_value=.55+.35*u
    amanece(ama); C['amanece']=amanece; C['bg']=bg; C['luna']=L; return C
def crater(top=.90):
    for o in lib.S.collection.objects:
        if o.name.startswith('VolcA'):
            z1=max(v.co.z for v in o.data.vertices); cx=sum(v.co.x for v in o.data.vertices)/len(o.data.vertices)
            for v in o.data.vertices:
                a=math.atan2(v.co.y-420,v.co.x-30); l=z1*(top+.018*sn(3*a+1)+.012*sn(7*a))
                if v.co.z>l: v.co.z=l-(v.co.z-l)*.8
def solm(em=2.):
    """material del sol; m['em'] y m['frio'] se mueven con enciende()"""
    g=G('SolH'); P=g.nd('ShaderNodeTexCoord').outputs['Object']; a=g.ru(P,7,5,.6,.5); fa=g.nd('ShaderNodeLayerWeight',{0:.45}).outputs['Facing']; c=g.mz(g.rg(a,.35,.65),'#ffb000','#ffc800'); c=g.mz(g.rg(fa,.25,.95),c,'#ff7c00'); f=g.nd('ShaderNodeValue'); f.name='FRIO'; f.outputs[0].default_value=0; c=g.mz(f.outputs[0],c,g.mz(g.rg(a,.35,.65),'#7f97b8','#c9d6e2')); g.fin(g.mz(f.outputs[0],'#1a0a00','#8fa3b8'),.45); g.pon(g.b.inputs['Emission Color'],c); g.b.inputs['Emission Strength'].default_value=em; return g.m
class Huevo:
    def __init__(g,loc,r=.125,em=2.,luz=34,raj=False,p=None):
        g.q=vac('SolE',loc,p); g.m=solm(em); g.r=r; g.es=esfera('SolEs',(0,0,0),(r,r,r*1.18),g.m,g.q,nu=48,nv=30); g.e0=(r,r,r*1.18); g.em,g.luz=em,luz; g.pt=[punto_((x*r*2.1,y*r*2.1,r*.9),luz*(.7 if y>-.5 else 1),'#ffb545',r,g.q) for x,y in((0,-1),(.87,.5),(-.87,.5))]; g.raj=[]
        m=mat('Raj','#fff8dc',.5,em=18); P=[]
        for i in range(10): a=-1.0+.24*i; zz=.16+.05*i*.3+(.16,-.10,.05,-.17,.12,-.03,.17,-.08,.06,-.12)[i]; P.append(V((sn(a)*cs(zz)*r,-cs(a)*cs(zz)*r,sn(zz)*r*1.18))*1.004)
        g.raj.append(tubo('Raja',P,.0055,m,g.q,nr=60,nu=6))
        for u,l in((2,.10),(5,-.12),(7,.09)): g.raj.append(tubo('Raja',[P[u],(P[u]+V((0,0,l*.7))).normalized()*r*1.05],[.0045,.001],m,g.q,nu=6))
        for o in g.raj: o.hide_render=not raj
    def pon(g,x=1.,frio=0.):
        g.m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=g.em*x; g.m.node_tree.nodes['FRIO'].outputs[0].default_value=frio
        for l,k in zip(g.pt,(1,.7,.7)): l.data.energy=g.luz*k*x*(1-.55*frio); l.data.color=V(lin('#ffb545')[:3]).lerp(V(lin('#a9c4e8')[:3]),frio)
def huevo(loc,r=.125,em=2.,luz=34,raj=False,p=None): return Huevo(loc,r,em,luz,raj,p)
def punto_(loc,e,c,r,p):
    l=D.lights.new('Pt','POINT'); l.energy=e; l.color=lin(c)[:3]; l.shadow_soft_size=r; o=D.objects.new('Pt',l); lib.S.collection.objects.link(o); o.location=loc; o.parent=p; return o
def plumita(loc,rot,e=1,m=None):
    m=m or mat('Plumon','#fff8ea',.9,sss=.1); v=[];K=7;J=9
    for j in range(J):
        u=j/(J-1); an=.034*math.sin(math.pi*min(1,u*.93+.05))**.7*e
        for i in range(K): t=-1+2*i/(K-1); v.append((t*an,(u-.5)*.13*e,.018*e*(t*t)+.03*e*(u-.5)**2*4))
    o=malla('Plumi',v,rejilla(K,J,False),m,None,None,True,loc,rot); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.003; return o
def nido(loc,r=.20,sem=2,n=70,evita=()):
    lej=lambda X,Y: all(math.hypot(X-a,Y-b)>c for a,b,c in evita)
    g=random.Random(sem); x,y,z=loc
    for i in range(n): a=g.uniform(0,tau); q=r*g.uniform(.78,1.25); lej(x+q*cs(a),y+q*sn(a)) and plumita((x+q*cs(a),y+q*sn(a),z+.012+.055*g.random()*(1.3-abs(q/r-1)*3)),(R(g.uniform(-14,14)),R(g.uniform(-14,14)),a+R(g.uniform(-40,40))),g.uniform(.75,1.25))
    for i in range(14): a=g.uniform(0,tau); q=r*g.uniform(1.4,2.6); lej(x+q*cs(a),y+q*sn(a)) and plumita((x+q*cs(a),y+q*sn(a),z+.008),(0,0,g.uniform(0,6)),g.uniform(.7,1.1))
def panza(d,k=6.,alza=.14,luz=46):
    """Domingo empollando: cuerpo levantado, falda de plumón hueca y luz adentro. d.brilla(x) y d.esponja(u)"""
    cu=next(c for c in d.cu.children if c.name.startswith('DCue')); g=G('PanzaL'); P=g.nd('ShaderNodeTexCoord').outputs['Object']; z=g.eje(P,2); a=g.rg(z,.20,-.16); b=g.ma('POWER',a,1.5); c=g.mz(a,'#ffb52a','#ffa300'); v=g.nd('ShaderNodeValue'); g.fin(g.mz(g.ma('MULTIPLY',a,g.ma('MINIMUM',v.outputs[0],1.)),'#f9eedb','#f0b860'),.8,g.bu(g.ru(P,40,4),.3,.004)); g.pon(g.b.inputs['Emission Color'],c); g.pon(g.b.inputs['Emission Strength'],g.ma('MULTIPLY',b,v.outputs[0])); cu.data.materials[0]=g.m
    f=G('FaldaL'); P=f.nd('ShaderNodeTexCoord').outputs['Object']; q=f.nd('ShaderNodeValue'); q.outputs[0].default_value=1; f.fin(f.mz(q.outputs[0],'#e9dcc4','#4a260a'),.85); zf=f.rg(f.eje(P,2),-.02,-.27); f.pon(f.b.inputs['Emission Color'],f.mz(zf,'#ff7a00','#ffb01c')); fe=f.nd('ShaderNodeValue'); f.pon(f.b.inputs['Emission Strength'],f.ma('MULTIPLY',fe.outputs[0],f.ma('ADD',.30,f.ma('MULTIPLY',zf,.75)))); d.fal=[]
    for j,(z,r_,n,l) in enumerate(((-.075,.198,22,.305),(-.02,.212,20,.27),(.03,.214,18,.20))):
        for i in range(n): a=tau*(i+.5*j)/n; d.fal.append(pluma(d.cu,(r_*cs(a),r_*sn(a)*1.12+.01,z),a,f.m,.043,l,17))
    e0=[tuple(o.scale) for o in d.fal]; d.lz=[(punto_(p,0,'#ffb545',.16,d.root),w) for p,w in(((0,-.54,.10),.85),((0,.56,.12),.6),((.50,0,.10),.5),((-.50,0,.10),.5))]
    def brilla(x):
        v.outputs[0].default_value=k*.42*x; fe.outputs[0].default_value=k*.19*x; q.outputs[0].default_value=min(1,x*1.5)
        for l,w in d.lz: l.data.energy=luz*w*x
    def esponja(u,al=None):
        for o in d.fal: o.scale=(.55+.45*u,1,max(.02,u)); o.hide_render=u<.12
        d.alz=alza*(u if al is None else al); d.cu.location=(0,0,.26+d.alz); [setattr(q,'location',(q.location[0],q.location[1],.10+d.alz*(1-u))) for _,q in d.pat]
    d.brilla,d.esponja=brilla,esponja; esponja(1); brilla(1); return d
def olla(p=None,loc=(0,0,0),e=1.):
    g=vac('Olla',loc,p); g.scale=(e,)*3; m=mat('Alu','#aeb4ba',.32,metal=.95,bump=.25,bumpe=14); loft('OllaM',[(0,.02,.02,0),(0,.30,.30,0),(.03,.335,.335,0),(.40,.35,.35,0),(.42,.375,.375,0),(.44,.375,.375,0),(.44,.335,.335,0),(.05,.31,.31,0),(.04,.02,.02,0)],m,g,56,tapa=False)
    for s in(-1,1): tubo('Asa',[(s*.345,-.09,.33),(s*.42,-.085,.345),(s*.45,0,.35),(s*.42,.085,.345),(s*.345,.09,.33)],.016,m,g,nu=9)
    return g
def girasol(loc,rz,h=1.0,e=1.,inc=8,sem=1):
    g=vac('Gira',loc); g.rotation_euler[2]=R(rz); ve=wm('TalloG',lambda:RL.simple('TalloG','#4c7a2c','#6f9a3c',9,.7).m); hj=wm('HojaG',lambda:RL.simple('HojaG','#3f6f2a','#6c9638',7,.6).m); pe=wm('PetG',lambda:RL.simple('PetG','#f3a712','#ffcf3a',12,.6).m); r=random.Random(sem)
    tubo('Tallo',[(0,.03,0),(.02,.05,h*.5),(0,.05,h*.88),(0,-.02,h)],[.02,.018,.015,.017],ve,g,nr=16)
    for i,(z,s) in enumerate(((.35,1),(.52,-1),(.68,1))):
        v=[];K=7;J=8
        for j in range(J):
            u=j/(J-1); w=.085*math.sin(math.pi*min(1,u*.95+.04))**.8
            for k in range(K): t=-1+2*k/(K-1); v.append((s*(.02+.26*u),.05+t*w,h*z+.07*sn(u*2.4)-.02*(1-t*t)))
        o=malla('HojaGi',v,rejilla(K,J,False),hj,g); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.004
    c=vac('GiC',(0,-.045,h+.01),g); c.rotation_euler[0]=R(-inc); c.scale=(e,)*3
    for k,(n,l,y,q) in enumerate(((19,.135,.012,.115),(19,.12,-.004,.108))):
        for i in range(n):
            a=tau*(i+.5*k)/n; v=[]
            for j in range(7):
                u=j/6; w=.027*math.sin(math.pi*min(1,u*.86+.12))**.8
                for t in(-1,0,1): v.append((t*w,-.020*u*u*(1 if k else .4)-.006*(1-t*t),q+l*u))
            o=malla('Pet',v,rejilla(3,7,False),pe,c,None,True,(0,y,0),(0,a,0)); z=o.modifiers.new('s','SOLIDIFY'); z.thickness=.003
    esfera('CenG',(0,-.012,0),(.118,.035,.118),mat('CenG','#5a3216',.9,bump=1,bumpe=60),c,nu=36,nv=18); esfera('CenG2',(0,-.03,0),(.062,.024,.062),mat('CenG2','#7c4a1c',.9,bump=1,bumpe=70),c,nu=30,nv=14); return g
class Solecito:
    """el sol recién nacido: bolita con pico, alitas de llama y cresta de rayos"""
    def __init__(g,loc=(0,0,0),r=.13,em=2.0,luz=80,p=None):
        g.root=vac('Solc',loc,p); m=solm(em); m2=solm(em*.85); esfera('ScC',(0,0,r),(r,r*.96,r*.98),m,g.root,nu=48,nv=30); g.ojos=[]
        for s in(-1,1): o=vac('ScO',(s*r*.36,-r*.86,r*1.22),g.root); o.rotation_euler[2]=s*R(20); esfera('ScN',(0,0,0),(r*.15,r*.08,r*.19),mat('OjoS','#2a120a',.1,coat=1),o,nu=20,nv=14); esfera('ScB',(-r*.045,-r*.065,r*.07),(r*.05,r*.03,r*.06),mat('BriS','#ffffff',.3,em=6),o,nu=10,nv=8); g.ojos.append(o)
        loft('ScP',[(0,r*.17,r*.13,0),(r*.16,r*.10,r*.08,0),(r*.30,.002,.002,0)],mat('PicoS','#ff6a1a',.4,em=1.2),g.root,16,loc=(0,-r*.90,r*.98),rot=(R(97),0,0))
        for i in range(13):
            a=tau*i/13; 
            if abs(((a/tau+.5)%1)-.5)<.0: continue
            q=vac('ScR',(0,.02,r),g.root); q.rotation_euler=(0,a,0); g.__dict__.setdefault('ray',[]).append((a,q)); loft('Ray',[(r*1.10,r*.13,r*.10,0),(r*1.28,r*.12,r*.09,0),(r*1.62,.003,.003,0)],m2,q,12)
        g.cerr=[tubo('ScCe',[(s*r*.36+q*r*.17,-r*(.90-.10*abs(q)),r*(1.20-.10*(1-q*q))) for q in(-1,-.5,0,.5,1)],r*.028,mat('OjoS','#2a120a',.1,coat=1),g.root,nu=7) for s in(-1,1)]; g.duerme(0); g.r=r; g.m=m
        g.luz=punto_((0,-r*2.6,r*1.6),luz,'#ffb84a',r,g.root); g.luz2=punto_((0,r*2.6,r*1.6),luz*.7,'#ffb84a',r,g.root)
def _duerme(g,u):
    for o in g.ojos: o.scale=(1,1,max(.06,1-u)); [setattr(q,'hide_render',u>.9) for q in o.children]
    for o in g.cerr: o.hide_render=u<=.9
Solecito.duerme=_duerme
def panadero():
    from gigante import panadero as P_; return P_()

def choques():
    """qué piezas de un grupo se meten en las de otro (todo menos lo que está pegado a su propio dueño)"""
    dg=bpy.context.evaluated_depsgraph_get(); bpy.context.view_layer.update(); G_={}
    for o in lib.S.collection.objects:
        if o.type!='MESH' or o.hide_render: continue
        r=o
        while r.parent: r=r.parent
        if r is o and o.name.split('.')[0] not in('Plumi','Ropa','Soga'): continue
        e=o.evaluated_get(dg); me=e.to_mesh(); M=o.matrix_world; G_.setdefault(r.name if r is not o else o.name.split('.')[0],[]).append((o.name,BVHTree.FromPolygons([M@v.co for v in me.vertices],[tuple(p.vertices) for p in me.polygons]))); e.to_mesh_clear()
    K=list(G_); pass
    for i,a in enumerate(K):
        for b in K[i+1:]:
            h=[(n,m) for n,A in G_[a] for m,B in G_[b] if A.overlap(B)]
            if h: print('CHOCA',a,b,len(h),h[:5],flush=True)
