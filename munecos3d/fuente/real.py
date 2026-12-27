# Entornos realistas: materiales por código (propios), vegetación con hojas, cielo físico y bruma.
from lib import *; import lib
from mathutils import noise as MN
S=lib.S if hasattr(lib,'S') else None
class G:  # armador de materiales
    def __init__(s,n): s.m=D.materials.new(n); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=s.t.nodes['Principled BSDF']; s.o=next(x for x in s.t.nodes if x.type=='OUTPUT_MATERIAL'); s.P=s.nd('ShaderNodeNewGeometry').outputs['Position']
    def nd(s,k,ent=(),**pr):
        n=s.t.nodes.new(k)
        for a,b in pr.items(): setattr(n,a,b)
        for a,b in dict(ent).items(): s.pon(n.inputs[a],b)
        return n
    def pon(s,i,v):
        if isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,i)
        elif isinstance(v,str): i.default_value=lin(v)
        else: i.default_value=v
    def mueve(s): s.mov=s.nd('ShaderNodeVectorMath',{0:s.P,1:(0,0,0)},operation='ADD',name='MOV'); s.P=s.mov.outputs[0]; return s
    def esc(s,v,e): return s.nd('ShaderNodeVectorMath',{0:v,1:e},operation='MULTIPLY').outputs[0]
    def ru(s,v,sc,det=5,rug=.55,dist=0): return s.nd('ShaderNodeTexNoise',{'Vector':v,'Scale':sc,'Detail':det,'Roughness':rug,'Distortion':dist}).outputs[0]
    def vo(s,v,sc,f='F1',sal='Distance'): return s.nd('ShaderNodeTexVoronoi',{'Vector':v,'Scale':sc},feature=f).outputs[sal]
    def rg(s,x,a,b,c=0.,d=1.): return s.nd('ShaderNodeMapRange',{0:x,1:a,2:b,3:c,4:d},interpolation_type='SMOOTHSTEP').outputs[0]
    def mz(s,f,a,b,modo='MIX'): return s.nd('ShaderNodeMix',{0:f,6:a,7:b},data_type='RGBA',blend_type=modo).outputs[2]
    def ma(s,op,a,b=0.): return s.nd('ShaderNodeMath',{0:a,1:b},operation=op).outputs[0]
    def eje(s,v,k): return s.nd('ShaderNodeSeparateXYZ',{0:v}).outputs[k]
    def bu(s,h,f,dist,nor=None):
        n=s.nd('ShaderNodeBump',{'Height':h,'Strength':f,'Distance':dist})
        if nor: s.pon(n.inputs['Normal'],nor)
        return n.outputs[0]
    def fin(s,col,ro,nor=None,metal=0.,**k):
        s.pon(s.b.inputs['Base Color'],col); s.pon(s.b.inputs['Roughness'],ro); s.pon(s.b.inputs['Metallic'],metal)
        if nor: s.pon(s.b.inputs['Normal'],nor)
        for a,b in k.items(): s.pon(s.b.inputs[a.replace('_',' ')],b)
        return s
    def bruma(s,L=1500,c='#b9cbdc',f=1.):
        d=s.nd('ShaderNodeCameraData').outputs['View Distance']; q=s.ma('SUBTRACT',1.,s.ma('POWER',2.71828,s.ma('DIVIDE',d,-float(L)))); e=s.nd('ShaderNodeEmission',{0:c,1:f}); x=s.nd('ShaderNodeMixShader',{0:q}); src=s.o.inputs[0].links[0].from_socket
        s.t.links.new(src,x.inputs[1]); s.t.links.new(e.outputs[0],x.inputs[2]); s.t.links.new(x.outputs[0],s.o.inputs[0]); return s
class Lote:  # muchas piezas en una sola malla
    def __init__(s): s.v=[]; s.f=[]
    def caja(s,c,d,M=None):
        a=len(s.v); c=V(c)
        for x,y,z in((-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)):
            p=V((x*d[0]/2,y*d[1]/2,z*d[2]/2)); s.v.append(c+(M@p if M else p))
        s.f+=[(a,a+3,a+2,a+1),(a+4,a+5,a+6,a+7),(a,a+1,a+5,a+4),(a+1,a+2,a+6,a+5),(a+2,a+3,a+7,a+6),(a+3,a,a+4,a+7)]
    def barra(s,p,q,r,n=8,r2=None):
        p,q=V(p),V(q); d=(q-p).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); a=len(s.v)
        for o,k in((p,r),(q,r if r2 is None else r2)): s.v+=[o+u*k*cs(2*math.pi*i/n)+w*k*sn(2*math.pi*i/n) for i in range(n)]
        s.f+=[(a+i,a+(i+1)%n,a+n+(i+1)%n,a+n+i) for i in range(n)]+[tuple(range(a,a+n))[::-1],tuple(range(a+n,a+2*n))]
    def domo(s,p,d,r,n=7):  # remache
        p=V(p); d=V(d).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); a=len(s.v)
        for h,k in((0,1),(.45,.85),(.75,.45)): s.v+=[p+d*h*r+(u*cs(2*math.pi*i/n)+w*sn(2*math.pi*i/n))*r*k for i in range(n)]
        for j in(0,1): s.f+=[(a+j*n+i,a+j*n+(i+1)%n,a+(j+1)*n+(i+1)%n,a+(j+1)*n+i) for i in range(n)]
        s.f.append(tuple(range(a+2*n,a+3*n)))
    def sale(s,n,m,bev=0,suave=False):
        o=malla(n,s.v,s.f,m,None,None,suave)
        if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2; b.limit_method='ANGLE'
        return o
# ---- materiales
def acero(n='AceroR',claro='#b7bbb8',osc='#8f9592',oxi=1.):
    g=G(n); P=g.P; a=g.ru(P,1.1,4); col=g.mz(g.rg(a,.35,.68),osc,claro)
    esc=g.ru(g.esc(P,(9,9,.55)),1,5,.6); col=g.mz(g.rg(esc,.50,.78,0,.55),col,'#5d5c56')           # escurridos de lluvia
    pol=g.ru(P,26,6,.65); col=g.mz(g.rg(pol,.45,.75,0,.28),col,'#77746c')                                  # mugre fina
    zona=g.rg(g.ru(P,1.1,3),.42,.60); des=g.ru(P,17,8,.62,.4); k=g.ma('MULTIPLY',g.rg(des,.585,.605),zona)          # pintura saltada
    k2=g.ma('MULTIPLY',g.rg(g.ru(g.esc(P,(30,30,1.6)),1,4),.54,.72,0,.85*oxi),zona)                                      # óxido que chorrea
    ox=g.mz(g.ru(P,60,5),'#3d1f12','#9a5a2e'); col=g.mz(k2,col,'#8a5a38'); col=g.mz(g.ma('MULTIPLY',k,oxi),col,ox)
    r=g.ma('ADD',g.rg(pol,.3,.8,.38,.62),g.ma('MULTIPLY',k,.35)); h=g.ma('ADD',g.ma('MULTIPLY',k,-.6),g.ma('MULTIPLY',g.ru(P,55,3),.35))
    return g.fin(col,r,g.bu(h,.35,.004),g.ma('SUBTRACT',.35,g.ma('MULTIPLY',k,.35)))
def concreto(x0,x1,junta=1.45):
    g=G('ConcretoR'); P=g.P; a=g.ru(P,.8,6,.6); col=g.mz(g.rg(a,.32,.70),'#6f675c','#a69d8f'); b=g.ru(P,5,8,.7); col=g.mz(g.rg(b,.40,.72,0,.55),col,'#57504a')
    gr=g.vo(P,210); col=g.mz(g.rg(gr,.15,.55,.45,0),col,'#cbc3b4'); fi=g.ru(P,150,4,.7); col=g.mz(g.rg(fi,.5,.8,0,.5),col,'#4b463f')
    x=g.eje(P,0); y=g.eje(P,1); orl=g.ma('MAXIMUM',g.rg(x,x0+.35,x0,0,1),g.rg(x,x1-.40,x1,0,1)); orl=g.ma('MULTIPLY',orl,g.rg(g.ru(P,3,6,.65),.30,.62)); col=g.mz(g.ma('MULTIPLY',orl,.8),col,'#3e362c')  # tierra en las orillas
    man=g.rg(g.ru(P,1.7,5,.6,1.2),.60,.70,0,.5); col=g.mz(man,col,'#4a4239')
    v=g.nd('ShaderNodeVectorMath',{0:g.esc(P,(1,1,0)),1:g.esc(g.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':2.2,'Detail':6}).outputs[1],(.55,.55,0))},operation='ADD').outputs[0]
    gt=g.ma('MULTIPLY',g.rg(g.vo(v,.75,'DISTANCE_TO_EDGE'),.0045,.001),g.rg(g.ru(P,.45,2),.545,.60))                 # grietas
    ju=g.ma('ABSOLUTE',g.ma('SUBTRACT',g.ma('FRACT',g.ma('DIVIDE',g.ma('ADD',y,100.),junta)),.5)); ju=g.rg(ju,.493,.4965)          # juntas
    os_=g.ma('MAXIMUM',gt,ju); col=g.mz(os_,col,'#1f1b17')
    h=g.ma('ADD',g.ma('MULTIPLY',b,.5),g.ma('ADD',g.ma('MULTIPLY',fi,.25),g.ma('MULTIPLY',os_,-1.6))); return g.fin(col,g.rg(b,.3,.7,.95,.72),g.bu(h,.55,.010))
def asfalto(xc,an):
    g=G('AsfaltoR'); P=g.P; c=g.nd('ShaderNodeTexVoronoi',{'Vector':P,'Scale':120}); gr=g.eje(c.outputs['Color'],0); col=g.mz(g.rg(gr,.2,.95),'#3a3937','#7c7a76'); a=g.ru(P,.5,6,.6); col=g.mz(g.rg(a,.35,.7,0,.6),col,'#8b867d')
    x=g.ma('ABSOLUTE',g.ma('SUBTRACT',g.ma('ABSOLUTE',g.ma('SUBTRACT',g.eje(P,0),xc)),an/4)); hu=g.rg(g.ma('ABSOLUTE',g.ma('SUBTRACT',x,.75)),.45,.05,0,.35); col=g.mz(hu,col,'#9a958b')
    bd=g.rg(g.ma('ABSOLUTE',g.ma('SUBTRACT',g.eje(P,0),xc)),an/2-.5,an/2,0,.8); col=g.mz(bd,col,'#8d7c64')
    v=g.nd('ShaderNodeVectorMath',{0:P,1:g.esc(g.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':1.5,'Detail':6}).outputs[1],(.8,.8,0))},operation='ADD').outputs[0]; gt=g.ma('MULTIPLY',g.rg(g.vo(v,.5,'DISTANCE_TO_EDGE'),.012,.002),g.rg(g.ru(P,.35,2),.5,.56)); col=g.mz(gt,col,'#151413')
    l=g.rg(g.ma('ABSOLUTE',g.ma('SUBTRACT',g.eje(P,0),xc)),.065,.055); l=g.ma('MULTIPLY',l,g.rg(g.ru(P,12,7,.7),.40,.50,.1,.9)); col=g.mz(l,col,'#c79a2e')
    return g.fin(col,.9,g.bu(g.ma('SUBTRACT',c.outputs['Distance'],gt),.5,.006))
def agua(c='#6d4c35',c2='#8d6a4c'):
    g=G('AguaR').mueve(); P=g.P; a=g.ru(g.esc(P,(.02,.06,1)),1,6,.6,.8); col=g.mz(g.rg(a,.35,.7),c,c2); h=g.ma('ADD',g.ru(g.esc(P,(.5,1.1,1)),1,6,.62,.6),g.ma('MULTIPLY',g.ru(g.esc(P,(.07,.18,1)),1,3),2.))
    return g.fin(col,.10,g.bu(h,.55,.22),Specular_IOR_Level=.5).bruma(2200)
def hojas(n,a,b,c,L=1500):  # a, b, c: tonos de hoja
    g=G(n); uv=g.nd('ShaderNodeUVMap').outputs[0]; r=g.eje(uv,0); z=g.eje(uv,1); ob=g.nd('ShaderNodeObjectInfo').outputs['Random']; col=g.mz(g.rg(r,0,1),a,b); col=g.mz(g.rg(ob,0,1,0,.55),col,c); col=g.mz(g.rg(z,.0,.55,.55,0),col,'#10180a')
    g.fin(col,.48); tr=g.nd('ShaderNodeBsdfTranslucent',{0:g.mz(.5,col,'#9fb32a')}); m=g.nd('ShaderNodeMixShader',{0:.30,1:g.b.outputs[0],2:tr.outputs[0]}); g.t.links.new(m.outputs[0],g.o.inputs[0]); return g.bruma(L)
def simple(n,c,c2=None,sc=2.,ro=.9,L=None,bump=0,bd=.02,mov=False):
    g=G(n); g=g.mueve() if mov else g; a=g.ru(g.P,sc,6,.62); g.fin(g.mz(g.rg(a,.32,.68),c,c2 or c),ro,g.bu(a,bump,bd) if bump else None); return g.bruma(L) if L else g
# ---- vegetación
def arbol_malla(n,sem,H,mh,mt,hoja=.17,nh=13000,ancho=1.,palo=.32):
    g=random.Random(sem); r=np.random.default_rng(sem); L=Lote(); C=[]
    def rama(p,d,l,ra,niv):
        k=3; 
        for i in range(k):
            d=(d+V((g.uniform(-1,1),g.uniform(-1,1),g.uniform(-.3,.7)))*.22).normalized(); q=p+d*l/k; L.barra(p,q,ra*(1-.25*i/k),5,ra*(1-.25*(i+1)/k)); p=q
            if niv==0 or (niv==1 and i>0): C.append((p.copy(),l*(.42 if niv else .55)))
        if niv:
            for j in range(g.randint(3,4)):
                a=g.uniform(0,6.28); e=V((cs(a)*ancho,sn(a)*ancho,g.uniform(-.1,.9))).normalized(); rama(p,(d*.55+e*.8).normalized(),l*g.uniform(.58,.78),ra*.55,niv-1)
    t=V((0,0,0)); d=V((g.uniform(-.1,.1),g.uniform(-.1,.1),1)); q=t+d*H*palo; L.barra(t,q,H*.030,7,H*.022)
    for j in range(5): a=6.28*j/5+g.uniform(-.5,.5); rama(q-V((0,0,H*.03*j)),V((cs(a)*ancho,sn(a)*ancho,g.uniform(.5,1.3))).normalized(),H*g.uniform(.24,.33),H*.014,2)
    c=np.array([tuple(p) for p,_ in C]); rr=np.array([k for _,k in C]); i=r.integers(0,len(C),nh); u=r.normal(size=(nh,3)); u/=np.linalg.norm(u,axis=1)[:,None]; pos=c[i]+u*(rr[i]*r.uniform(.25,1,nh)**.6)[:,None]*np.array([1,1,.75])
    no=u*.7+np.array([0,0,.55])+r.normal(size=(nh,3))*.45; no/=np.linalg.norm(no,axis=1)[:,None]; ax=np.cross(no,r.normal(size=(nh,3))); ax/=np.linalg.norm(ax,axis=1)[:,None]; bx=np.cross(no,ax); s_=hoja*r.uniform(.6,1.25,nh)[:,None]
    v=np.stack([pos-ax*s_,pos+bx*s_*.42-no*s_*.10,pos+ax*s_-no*s_*.25,pos-bx*s_*.42-no*s_*.10],1).reshape(-1,3); f=np.arange(nh*4).reshape(-1,4); zz=(pos[:,2]-pos[:,2].min())/np.ptp(pos[:,2]); q_=np.linalg.norm(pos-pos.mean(0),axis=1); q_/=q_.max(); uv=np.stack([r.uniform(0,1,nh),np.clip(.25+.35*zz+.6*q_,0,1)],1).repeat(4,0)
    a=len(L.v); o=malla(n,list(L.v)+list(v),[tuple(x) for x in L.f]+[tuple(x+a) for x in f],mt.m,None,np.concatenate([np.full((a,2),.5),uv]),False); o.data.materials.append(mh.m); mi=np.zeros(len(o.data.polygons),int); mi[len(L.f):]=1; o.data.polygons.foreach_set('material_index',mi); o.hide_render=True; return o.data
def clon(me,loc,e=1,rz=0,ez=None): o=D.objects.new('i',me); lib.S.collection.objects.link(o); o.location=loc; o.scale=(e,e,ez or e); o.rotation_euler=(0,0,rz); return o
def cerros(n,dist,fondo_,alt,sem,m,az=(-40,60),nx=260,ny=50,base=-9):
    v=[]
    for j in range(ny):
        q=j/(ny-1); R_=dist+fondo_*q
        for i in range(nx):
            a=R(az[0]+(az[1]-az[0])*i/(nx-1)); x=R_*sn(a); y=R_*cs(a); p=V((x/900+sem,y/900,sem)); h=.62+.62*MN.fractal(p*.9,1.,2.,3)+.16*MN.ridged_multi_fractal(p*2.2,.9,2.1,7,1.,2.)+.10*MN.fractal(p*9,.8,2.,5); v.append((x,y,base+max(0,alt*(ss(0,.55,q)*(1-.5*ss(.6,1,q)))*(.35+.75*h))))
    return malla(n,v,rejilla(nx,ny,False),m.m)
# ---- cielo físico con nubes
def cielo(elev,rot,fz=.12,nubes=.5,expn=1.,sem=0.,sol_e=3.6,sol_c='#ffe9cf',borde='#ffffff',col_nube=('#8fa0ba','#fffaf2'),halo=0,est=(1,1,0),tinte=None):
    w=D.worlds.new('W'); lib.S.world=w; w.use_nodes=True; t=w.node_tree; N=t.nodes; g=G.__new__(G); g.t=t; bg=next(x for x in N if x.type=='BACKGROUND'); sk=g.nd('ShaderNodeTexSky',sky_type='MULTIPLE_SCATTERING'); sk.sun_disc=False; sk.sun_elevation=R(elev); sk.sun_rotation=R(rot); sk.altitude=50; sk.aerosol_density=.55
    d=g.nd('ShaderNodeTexCoord').outputs['Generated']; z=g.eje(d,2); zz=g.ma('ADD',g.ma('MAXIMUM',z,0.),.14); p=g.nd('ShaderNodeVectorMath',{0:g.esc(d,est),3:g.ma('DIVIDE',1.,zz)},operation='SCALE').outputs[0]
    p=g.nd('ShaderNodeVectorMath',{0:p,1:(sem,sem*.7,sem)},operation='ADD').outputs[0]; sd=V((sn(R(rot)),cs(R(rot)),0))*.10; p2=g.nd('ShaderNodeVectorMath',{0:p,1:tuple(sd)},operation='ADD').outputs[0]
    q=lambda v: g.ma('ADD',g.ru(v,.85,9,.58,.25),g.ma('MULTIPLY',g.ru(v,.33,2),.45)); a,b=q(p),q(p2); u=.86-.22*nubes; den=g.ma('MULTIPLY',g.rg(a,u,u+.12),g.rg(z,.0,.06)); luz=g.rg(g.ma('SUBTRACT',a,b),-.10,.10)
    gru=g.rg(a,u+.05,u+.36,1.,.80); nu=g.mz(luz,*col_nube); nu=g.mz(1.,nu,g.nd('ShaderNodeCombineColor',{0:gru,1:gru,2:gru}).outputs[0],'MULTIPLY'); e=g.nd('ShaderNodeVectorMath',{0:nu,3:expn/fz},operation='SCALE').outputs[0]
    sv=V((sn(R(rot))*cs(R(elev)),cs(R(rot))*cs(R(elev)),sn(R(elev)))); fc=g.mz(g.ma('MULTIPLY',den,.93),g.mz(g.rg(z,.75,.0,.15,.85),sk.outputs[0],tinte,'MULTIPLY') if tinte else sk.outputs[0],e)
    if halo:
        c_=g.ma('MAXIMUM',g.nd('ShaderNodeVectorMath',{0:d,1:tuple(sv)},operation='DOT_PRODUCT').outputs['Value'],0.); k_=g.ma('ADD',g.ma('MULTIPLY',g.ma('POWER',c_,9000.),14.),g.ma('ADD',g.ma('MULTIPLY',g.ma('POWER',c_,700.),1.1),g.ma('MULTIPLY',g.ma('POWER',c_,28.),.42))); k_=g.ma('MULTIPLY',k_,g.ma('SUBTRACT',1.,g.ma('MULTIPLY',den,.62))); ad=g.nd('ShaderNodeVectorMath',{0:lin('#ffb066')[:3],3:g.ma('MULTIPLY',k_,halo/fz)},operation='SCALE').outputs[0]; fc=g.nd('ShaderNodeVectorMath',{0:fc,1:ad},operation='ADD').outputs[0]
    g.t.links.new(fc,bg.inputs[0]); bg.inputs[1].default_value=fz
    v=V((sn(R(rot))*cs(R(elev)),cs(R(rot))*cs(R(elev)),sn(R(elev)))); sol(tuple(-v),sol_e,sol_c,.55)
