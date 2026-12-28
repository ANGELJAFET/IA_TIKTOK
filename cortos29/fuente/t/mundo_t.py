"""El tren, la ladera, el barranco y el monte. z=0 es el piso del vagón y lo alto de la ladera; la vía va en z=-1.05"""
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),os.path.join(os.path.dirname(os.path.abspath(__file__)),'../com')]
from base_m import *
VZ=-1.05; YB=150.; YC=192.
def alt(x,y):
    """altura del terreno"""
    n=.35*fr((x*.10,y*.10,3)); 
    if x>1.72: h=VZ+(-.03-VZ)*sua(1.72,2.15,x)+n*.25*sua(4.2,9,x)+.16*max(0,x-5.5)+n*2.*sua(8,26,x)
    elif x<-1.72: h=VZ-.42*max(0,-x-2.6)+n*2.2*sua(3,12,-x)
    else: h=VZ
    return h
def terreno(m,y0,y1,ny,XX):
    YY=np.linspace(y0,y1,ny); vs=[(float(x),float(y),alt(float(x),float(y))+(.03*noise.noise(V((x*2.2,y*2.2,0))) if abs(x)>4.8 or x<-1.8 else 0)) for y in YY for x in XX]; nx=len(XX); return obj('Terreno',vs,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],m,True)
def mezcla_suelo(m):
    """franja de lodo junto a la vía, con orilla irregular"""
    N=m.node_tree.nodes; K=m.node_tree.links; t=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); K.new(t.outputs['Object'],sp.inputs[0]); z=N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=.9; z.inputs['Detail'].default_value=5; K.new(t.outputs['Object'],z.inputs['Vector']); a=N.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=3.0; K.new(z.outputs[0],a.inputs[0]); K.new(sp.outputs[0],a.inputs[2]); r=N.new('ShaderNodeValToRGB'); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=2.9; mr.inputs[2].default_value=6.35; K.new(a.outputs[0],mr.inputs[0]); E=r.color_ramp.elements; E[0].position=.0; E[0].color=(0,0,0,1); E[1].position=1.; E[1].color=(0,0,0,1)
    for p,v in((.10,1),(.90,1)): e=E.new(p); e.color=(v,v,v,1)
    K.new(mr.outputs[0],r.inputs[0]); z2=N.new('ShaderNodeTexNoise'); z2.inputs['Scale'].default_value=2.4; K.new(t.outputs['Object'],z2.inputs['Vector']); r2=N.new('ShaderNodeValToRGB'); r2.color_ramp.elements[0].position=.36; r2.color_ramp.elements[1].position=.64; r2.color_ramp.elements[0].color=(*lin('#3a2c22'),1); r2.color_ramp.elements[1].color=(*lin('#604a36'),1); K.new(z2.outputs[0],r2.inputs[0]); d=N['D']; e=N['E']; old=d.inputs[0].links[0].from_socket; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; K.new(r.outputs[0],mx.inputs[0]); K.new(old,mx.inputs[6]); K.new(r2.outputs[0],mx.inputs[7]); K.new(mx.outputs[2],d.inputs[0]); K.new(mx.outputs[2],e.inputs[0])
def pared_b(y0,sg,m,nx=150,nz=46):
    vs=[]; XX=np.linspace(-75,75,nx+1)
    for j in range(nz+1):
        for i in range(nx+1):
            x=float(XX[i]); top=alt(x,y0); z=-46*(j/nz)**1.3; k=1-math.exp(z/2.5); dy=(3.0*fr((x*.07,z*.05,sg*9.))+1.3*abs(fr((x*.25,z*.10,sg*5.),4)))*min(1,-z/2)+.4*k*math.sin(z*1.9); vs.append((x,y0+sg*(dy*(.25+.75*sua(2,8,abs(x)))-(-z)*.05),top+z))
    f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)]; return obj('Pared',vs,f if sg>0 else [q[::-1] for q in f],m)
class Vagon:
    """interior y exterior; largo 13 en +y, puerta lateral en +x, cabina al frente"""
    L=13.; VEN=[1.1+1.75*i for i in range(5)]; PY=(10.05,11.05)
    def __init__(s,p=None,cab=True):
        s.g=g=vac('Vagon',(0,0,0),p); L=s.L; mv=mat('Verde','#2f5c50','#3a6d5e',2.2,.15,amb=.24); cr=mat('Crema','#d8c6a0','#e4d5b2',1.5,.1,amb=.26); ma=mat('Caoba','#6b3a22','#8a5030',2.5,.3,(1,.25,5),amb=.24); la=mat('Laton','#c79a45','#e2bd6a',6,.1,amb=.2); s.ro=ro=mat('Rojo','#8f2424','#a63030',1.2,.1,amb=.10); pi=mat('Piso','#4a3526','#644a34',2,.3,(6,.4,1),amb=.22); as_=mat('Asiento','#9c2f36','#b53d44',5,.3,amb=.26); ne=mat('Negro','#17181c','#23252b',3,.2,amb=.08); X=1.36
        C=lambda c,d,m,b=0,rot=(0,0,0): caja(c,d,m,g,b,rot)
        C((0,L/2,-.06),(2.9,L,.12),pi); C((0,L/2,2.42),(2.9,L,.12),mat('Raso','#b79f78','#c8b28a',1.5,.1,amb=.34)); C((0,L/2,-.24),(2.7,L-.2,.24),ne)
        for sx in(-1,1):
            seg=[(0,L)] if sx<0 else [(0,s.PY[0]),(s.PY[1],L)]
            for a,b in seg: C((sx*X,(a+b)/2,.38),(.07,b-a,.76),mv); C((sx*(X+.05),(a+b)/2,.30),(.05,b-a,.98),ro); C((sx*(X-.045),(a+b)/2,.80),(.06,b-a,.07),ma,.012)
            C((sx*X,L/2,2.17),(.07,L,.40),cr); C((sx*(X+.05),L/2,2.17),(.05,L,.42),ro); C((sx*(X-.045),L/2,1.95),(.06,L,.05),ma,.012)
            z=[0]+[v for y in s.VEN for v in(y-.66,y+.66)]+[s.PY[0],L]
            if sx>0: P=[(z[2*i],z[2*i+1]) for i in range(len(s.VEN))]+[(s.VEN[-1]+.66,s.PY[0]),(s.PY[1],L)]
            else: P=[(z[2*i],z[2*i+1]) for i in range(len(s.VEN))]+[(s.VEN[-1]+.66,9.9),(11.2,L)]
            for a,b in P: C((sx*X,(a+b)/2,1.36),(.07,b-a,1.22),cr); C((sx*(X+.05),(a+b)/2,1.36),(.05,b-a,1.22),ro)
            for y in s.VEN+([10.55] if sx<0 else []):
                for q in(-1,1): C((sx*(X-.03),y+q*.67,1.38),(.09,.05,1.18),ma,.012)
                C((sx*X,y,1.36),(.02,1.32,.035),ma)
            if sx>0 or 1:
                a,b=.35,9.55; C((sx*1.06,(a+b)/2,.41),(.52,b-a,.13),as_,.05); C((sx*1.29,(a+b)/2,.62),(.10,b-a,.34),as_,.04); C((sx*1.04,(a+b)/2,.17),(.44,b-a,.34),ma)
                for y in(a,b): C((sx*1.04,y,.42),(.52,.05,.62),ma,.015)
        s.pl=[tubo3([(-.62,y,0),(-.62,y,2.36)],.017,la,g) for y in np.arange(.9,9.6,1.75)]; s.pr=[tubo3([(.62,y+.875,0),(.62,y+.875,2.36)],.017,la,g) for y in np.arange(.9,9.6,1.75)]
        for x in(-.62,.62): tubo3([(x,.3,2.1),(x,9.6,2.1)],.014,la,g)
        s.lam=[]; s.fo=mat('Foco','#ffe2a0',em=5.0); s.fo.node_tree.nodes['E']['fijo']=1
        for y in(1.5,4.2,6.9,9.6): cil((0,y,2.34),.10,.05,la,g); bola((0,y,2.25),.085,s.fo,g,2); s.lam.append(punto((0,y,2.0),75,'#ffd79a',.12,g))
        s.rl=mat('FocoR','#ff3a28',em=.2); s.rl.node_tree.nodes['E']['fijo']=1; s.roj=[]
        for y in(3.,8.2): bola((.62,y,2.29),.06,s.rl,g,2); s.roj.append(punto((.5,y,2.0),0,'#ff3020',.1,g))
        # fondo atrás
        C((0,.02,1.2),(2.8,.08,2.4),ma)
        # puerta lateral corrediza
        s.pu=vac('Puerta',(0,0,0),g); a,b=s.PY; q=b-a; caja((X-.075,(a+b)/2,.45),(.05,q,.92),mv,s.pu,.01); caja((X-.075,(a+b)/2,1.92),(.05,q,.16),mv,s.pu,.01); [caja((X-.075,(a+b)/2+k*(q/2-.07),1.38),(.05,.14,.96),mv,s.pu,.01) for k in(-1,1)]; caja((X-.11,b-.16,1.05),(.05,.035,.26),la,s.pu,.01); [C((X-.02,y+k*.03,1.0),(.12,.06,2.0),ma,.01) for y,k in((a,-1),(b,1))]
        s.vi=[caja((sx*(X-.0),y,1.36),(.008,1.3,1.16),vidrio(),g) for sx in(-1,1) for y in s.VEN]
        [setattr(o,'visible_shadow',False) for o in s.vi]
        # cabina
        Y=11.35; [C((sx*.95,Y,1.2),(.80,.07,2.4),ma) for sx in(-1,1)]; C((0,Y,2.24),(1.2,.07,.34),ma); tubo3([(-.55,Y-.04,2.07),(-.55,Y-.04,0)],.025,la,g); tubo3([(.55,Y-.04,2.07),(.55,Y-.04,0)],.025,la,g)
        C((0,L,.38),(2.8,.1,.80),ro); C((0,L,2.22),(2.8,.1,.42),ro); [C((x,L,1.4),(.10,.10,1.3),ro) for x in(-1.33,0,1.33)]; C((0,L-.30,.62),(2.5,.50,.12),ne,.02); C((0,L-.22,.30),(2.4,.36,.6),mv)
        for x,r in((-.85,.11),(-.55,.08),(.32,.10),(.62,.13),(.95,.08)): cil((x,L-.50,.80),r,.03,la,g,(R(65),0,0)); cil((x,L-.516,.807),r*.84,.03,mat('Caratula','#efe6cf',amb=.35),g,(R(65),0,0)); q=caja((x,L-.535,.815),(.008,.008,r*.7),mat('Aguja','#c0261f',amb=.5),g,0,(R(-25),0,0)); s.__dict__.setdefault('ag',[]).append(q)
        s.pal=vac('Palanca',(.12,L-.42,.68),g); tubo3([(0,0,0),(0,-.05,.42)],.022,la,s.pal); bola((0,-.05,.45),.055,mat('Perilla','#c0261f',amb=.25),s.pal,2)
        s.si=vac('Silla',(-.25,12.0,0),g); cil((0,0,.22),.05,.44,la,s.si); caja((0,0,.47),(.52,.48,.10),as_,s.si,.04); caja((0,-.24,.86),(.52,.09,.62),as_,s.si,.04)
        s.go=vac('Gorra',(0,-.24,1.185),s.si); az=mat('Azul','#24345c','#2e4070',6,.1,amb=.2); cil((0,0,.05),.135,.10,az,s.go,r2=.15); cil((0,0,.13),.17,.07,az,s.go,r2=.12); caja((0,.15,.015),(.20,.13,.02),ne,s.go,.008); cil((0,.142,.065),.035,.01,la,s.go,(R(90),0,0))
        # por fuera
        cil((0,L/2,2.44),1.46,L,mat('Techo','#3a3f49','#4a505c',1.2,.1,amb=.1),g,(R(90),0,0),40).scale=(1,.30,1); [cil((sx*1.0,y,-.72),.33,.12,ne,g,(0,R(90),0)) for sx in(-1,1) for y in(1.6,2.7,L-2.7,L-1.6)]
        s.cola=mat('Cola','#ff2a1c',em=7); s.cola.node_tree.nodes['E']['fijo']=1; [bola((x,-.06,.55),.11,s.cola,g,2) for x in(-1.0,1.0)]; C((0,0,.40),(2.8,.06,.96),ro); C((0,0,2.1),(2.8,.06,.6),ro); C((0,0,1.35),(2.8,.05,1.0),mat('Vidrio2','#ffd99a',em=.9))
        s.faro=bola((0,L+.10,.35),.17,mat('Faro','#fff0c0',em=9),g,2); s.fl=foco((0,L+.2,.35),(0,L+16,-1.6),0,'#ffe9b0',58,.15,g); G.mats['Faro'].node_tree.nodes['E']['fijo']=1
    def postes(s,iz=True,de=True): [setattr(o,'hide_render',not iz) for o in s.pl]; [setattr(o,'hide_render',not de) for o in s.pr]
    def abre(s,k):
        """k 0 cerrada, 1 abierta (corre hacia atrás)"""
        s.pu.location.y=-1.0*k
    def luces(s,k,rojo=0,ex=1.):
        for l in s.lam: l.data.energy=75*k
        for l in s.roj: l.data.energy=70*rojo
        s.fo.node_tree.nodes['E'].inputs[1].default_value=.05+5*k; s.rl.node_tree.nodes['E'].inputs[1].default_value=.15+7*rojo
class Mundo:
    def __init__(w):
        limpiar(); niebla('#2f4a72',.011,.42); w.mp=mat_plano(True); w.mp2=mat_plano(True,'b'); w.gr={}
        S=G.S; w.N=cielo('#121b33','#4a6794'); w.luna=sol(2.0,'#a9c8ff',(-.55,.35,-1)); sol(.6,'#7fa2d8',(-.75,-.3,-.6),6); w.cam=camara_nueva()
        lodo=mat('Lodo','#3a2c22','#5a4633',1.1,.7,amb=.10); tierra=mat('Tierra','#26352c','#46543a',1.0,.6,amb=.08); roca=mat('Roca','#43526e','#7286a8',.55,.9,(1,1,2.6),det=6,amb=.16); hoja=mat('Hoja','#17332f','#275046',3,.3,amb=.06); tr=mat('Tronco','#3b2a22','#57402f',4,.4)
        mezcla_suelo(tierra); w.t=t=vac('Afuera'); XX=np.r_[np.linspace(-70,-10,16),np.linspace(-8,-1.75,14),np.linspace(-1.7,1.7,3),np.linspace(1.75,6,26),np.linspace(6.6,60,34)]
        A=terreno(tierra,-60,YB,260,XX); B=terreno(tierra,YC,YC+70,50,XX); A.parent=B.parent=t
        for y,sg in((YB,-1),(YC,1)): pared_b(y,sg,roca).parent=t
        obj('Fondo',[(-80,YB-6,-45),(80,YB-6,-45),(80,YC+6,-45),(-80,YC+6,-45)],[(0,1,2,3)],mat('Neblina','#2b4468',em=.45),padre=t)
        # charcos
        ch=mat('Charco','#3f5880','#6883ad',2,.0,amb=.30); g=np.random.default_rng(8)
        for k in range(70):
            y=g.uniform(-40,YB-2); x=g.uniform(2.3,4.4); n=18; r=g.uniform(.12,.42); vs=[(x+r*.6*(1+.2*math.sin(3*a+k))*math.cos(a),y+r*1.7*(1+.15*math.sin(2*a+k))*math.sin(a),alt(x,y)+.010) for a in np.linspace(0,tau,n,False)]; obj('Charco',vs,[tuple(range(n))],ch,padre=t)
        ar=[arbol(k,hoja,tr) for k in range(4)]
        for k in range(620):
            y=g.uniform(-58,YB-1) if k<430 else g.uniform(YC+1,YC+60); sx=1 if g.random()<.62 else -1; x=(7.2+34*g.random()**1.6) if sx>0 else -(4.6+36*g.random()**1.3); h=g.uniform(5,11); copia(ar[k%4],(x,y,alt(x,y)-.2),(0,0,g.uniform(0,6)),(h*.95,h*.95,h),t)
        # vía
        fe=mat('Riel','#8d98a8','#b9c4d2',5,.1,amb=.16); du=mat('Durmiente','#3a2a20','#54402f',3,.5,amb=.08); gr=mat('Balasto','#4b4f58','#6b707a',6,1.,amb=.08)
        for a,b in((-60,YB+1.3),(YC-1.5,YC+70)):
            [caja((x,(a+b)/2,VZ+.13),(.07,b-a,.10),fe,t) for x in(-.62,.62)]; caja((0,(a+b)/2,VZ+.0),(2.4,b-a,.10),gr,t)
            y=a; dm=None
            while y<b: dm=copia(dm,(0,y,VZ+.06),(0,0,.03*math.sin(y*9)),1,t) if dm else caja((0,y,VZ+.06),(1.9,.24,.10),du,t); y+=.62
        # puntas rotas del puente
        for y,sg in((YB,1),(YC,-1)):
            for x in(-.62,.62): tubo3([(x,y+sg*1.0,VZ+.13),(x*1.05,y+sg*1.9,VZ-.05),(x*1.2,y+sg*2.5,VZ-.55)],.045,fe,t); tubo3([(x*1.4,y+sg*.4,VZ-.1),(x*1.4,y+sg*2.2,VZ-4.)],.12,du,t)
        w.v=Vagon(); w.v2=None; w.gr={'afuera':[t]+list(t.children_recursive)}
        w.mu=[Plano3(w.mp),Plano3(w.mp2)]; w.som=[sombra_c(),sombra_c()]; w.ll=Lluvia3()
    def monte(w):
        """el monte con la vía que le da la vuelta, para una sola toma"""
        g=w.mo=vac('Monte',(600,0,0)); tierra=mat('TierraM','#2b3d33','#4d6145',.35,.6,amb=.12); nie=mat('Nieve','#7f95ba','#cfdcf2',.5,.4,amb=.16); ro=mat('RocaM','#39465e','#66769a',.45,.8,amb=.12); fe=G.mats['Riel']
        rr=lambda a:20.5+1.5*math.sin(2*a+.6); vz=lambda a:5.6+1.0*math.sin(a+.8); w.via=lambda a:(rr(a)*math.cos(a),rr(a)*math.sin(a),vz(a))
        def H(r,a):
            x,y=r*math.cos(a),r*math.sin(a); b=max(0,1-r/30); h=31*b**1.22; ri=1-abs(fr((x*.10,y*.10,1.7),4)); h*=.62+.46*ri; h+=1.6*fr((x*.22,y*.22,9),4)*sua(28,14,r); h+=.7*fr((x*.09,y*.09,4)); q=abs(r-rr(a)); s_=1-sua(1.1,3.6,q); return h*(1-s_)+(vz(a)-.42)*s_
        n=168; RR=np.r_[np.linspace(.05,16,44),np.linspace(16.6,26,34),np.linspace(27,60,14)]; vs=[(float(r)*math.cos(tau*i/n),float(r)*math.sin(tau*i/n),H(float(r),tau*i/n)) for r in RR for i in range(n)]; m=len(RR); o=obj('MonteM',vs,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m-1) for i in range(n)],tierra,True,g); o.data.materials.append(nie); o.data.materials.append(ro); o.data.flip_normals() if o.data.polygons[n*40].normal.z<0 else 0
        for f in o.data.polygons: c=f.center; q=c.z+2.2*fr((c.x*.35,c.y*.35,1),3); f.material_index=1 if q>14.5 else 2 if q>10.5 or f.normal.z<.5 else 0
        r=np.random.default_rng(5); ar=[o for o in D.objects if o.name.startswith('Arbol') and o.location.z<-800]
        for q in(-.32,.32): tubo3([(V(w.via(a))+V((q*math.cos(a),q*math.sin(a),.12)))[:] for a in np.linspace(0,tau,200)],.07,fe,g)
        du=None
        for a in np.arange(0,tau,.030): du=copia(du,V(w.via(a))+V((0,0,.02)),(0,0,a),1,g) if du else caja(V(w.via(a))+V((0,0,.02)),(1.3,.24,.12),G.mats['Durmiente'],g)
        for k in range(1500):
            a=r.uniform(0,tau); q=r.uniform(11,46)
            if abs(q-rr(a))<2.0 or H(q,a)>12.5: continue
            h=r.uniform(1.5,3.0)*(1 if q<30 else 1.2); copia(ar[k%4],(q*math.cos(a),q*math.sin(a),H(q,a)-.15),(0,0,r.uniform(0,6)),h,g)
        obj('Llano',[(-300,-300,-.6),(300,-300,-.6),(300,300,-.6),(-300,300,-.6)],[(0,1,2,3)],tierra,padre=g)
        w.tr=[]
        for i in range(4):
            c=vac('Tm',(0,0,0),g); c.scale=(1.35,)*3; caja((0,0,.72),(1.15,2.5,1.05),w.v.ro if i else G.mats['Negro'],c,.08); caja((0,0,1.32),(1.22,2.6,.14),G.mats['Techo'],c,.05); [caja((x*.59,y,.86),(.03,.44,.42),mat('VentM','#ffd98a',em=3.2),c) for x in(-1,1) for y in(-.85,-.28,.29,.86)]; w.tr.append(c)
        w.trf=foco((0,1.4,.6),(0,9,-.6),900,'#ffe9b0',50,.1,w.tr[0]); bola((0,1.3,.6),.20,G.mats['Faro'],w.tr[0],2)
    def pontren(w,a):
        for i,c in enumerate(w.tr): b=a-i*.182; p=V(w.via(b)); q=V(w.via(b+.02)); c.location=p+V((0,0,.05)); d=(q-p); c.rotation_euler=(math.asin(max(-1,min(1,d.z/d.length))),0,math.atan2(-d.x,d.y))
    def ver(w,*gs):
        T=[w.t]+list(w.t.children_recursive); a='afuera' in gs
        if getattr(w,'_v',None)!=gs:
            [setattr(o,'hide_render',not a) for o in T]; [setattr(o,'hide_render','vagon' not in gs) for o in [w.v.g]+list(w.v.g.children_recursive)]
            if 'monte' in gs and not hasattr(w,'mo'): w.monte()
            if hasattr(w,'mo'): [setattr(o,'hide_render','monte' not in gs) for o in [w.mo]+list(w.mo.children_recursive)]
            w._v=gs
    def sombra(w,i,p,rx,ry,rot=(0,0,0)): s=w.som[i]; s.hide_render=False; s.location=p; s.scale=(rx,ry,1); s.rotation_euler=rot
