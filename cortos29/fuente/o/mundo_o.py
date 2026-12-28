"""El pueblo, el malecón y la ola. El mar queda hacia +y y la calle sube hacia -y; z=0 es el malecón"""
import sys,os; AQ_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ_,AQ_+'/../com',AQ_+'/com']
from base_m import *
PEN=.085                                   # la calle sube
def zc(y): return max(0.,-(y+7))*PEN if y>-52 else 45*PEN
PR=[(0,0),(4.5,1.8),(8.2,7.5),(8.8,15),(6.4,22),(1.2,27),(-5,28.8),(-10,27.6),(-13.2,24.2),(-14.0,21.6),(-13.0,24.6),(-11.4,29.4),(-4.5,32.4),(5,31.5),(15,25),(26,13.5),(38,4),(52,-.6)]
def catm(P,n):
    P=np.array(P,float); o=[]; m=len(P)
    for i in range(m-1):
        a,b,c,d=P[max(0,i-1)],P[i],P[i+1],P[min(m-1,i+2)]
        for k in range(n): t=k/n; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[P[-1]])
class Ola:
    """ola gigante; ext 0..1 la estira por encima de la calle sin mover la base; baja = se inclina"""
    def __init__(s,nx=150):
        s.nx=nx; s.X=np.sign(np.linspace(-1,1,nx))*np.abs(np.linspace(-1,1,nx))**1.35*105; P=catm(PR,7); s.np=len(P); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; s.u=L/L[-1]; s.P=P
        V=np.zeros((nx*s.np,3)); f=[(i*s.np+j,i*s.np+j+1,(i+1)*s.np+j+1,(i+1)*s.np+j) for i in range(nx-1) for j in range(s.np-1)]; s.o=obj('Ola',V,f,s.mat(),True); uv=s.o.data.uv_layers.new(name='UVMap'); w=np.zeros((len(s.o.data.loops),2)); vi=np.zeros(len(s.o.data.loops),int); s.o.data.loops.foreach_get('vertex_index',vi); w[:,0]=s.X[vi//s.np]/30; w[:,1]=s.u[vi%s.np]; uv.data.foreach_set('uv',w.astype(np.float32).ravel())
        g=np.random.default_rng(2); s.sn=np.array([[fr((x*.035,k*3.1,2.),3) for x in s.X] for k in range(4)])
        # espuma del borde: bolas de varios tamaños
        es=mat('Espuma','#cfe6ee','#ffffff',1.2,.25,amb=.34); s.es=[]; base=bola((0,0,-500),1,es,None,2)
        for k in range(520): x=float(np.sign(g.uniform(-1,1))*abs(g.uniform(0,1))**1.3*92); q=copia(base,(0,0,-500)); q['x']=x; q['j']=int(g.integers(-7,5)); q['r']=float(g.uniform(.35,1.25)); q['a']=float(g.uniform(-.6,.6)); q['b']=float(g.uniform(-.7,.5)); s.es.append(q)
        s.k=None; s.pon()
    def mat(s):
        m=D.materials.new('OlaM'); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); uv=N.new('ShaderNodeUVMap'); sp=N.new('ShaderNodeSeparateXYZ'); K.new(uv.outputs[0],sp.inputs[0]); r=N.new('ShaderNodeValToRGB'); E=r.color_ramp.elements; E[0].position=0; E[0].color=(*lin('#0c3550'),1); E[1].position=.40; E[1].color=(*lin('#4fd0c4'),1)
        for p,c in((.10,'#0f5169'),(.24,'#1a8d97'),(.52,'#2c9aa6'),(.75,'#154f70')): e=E.new(p); e.color=(*lin(c),1)
        K.new(sp.outputs[1],r.inputs[0]); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(9,1.6,1); K.new(uv.outputs[0],mp.inputs[0]); z=N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=3.2; z.inputs['Detail'].default_value=7; z.inputs['Distortion'].default_value=.9; K.new(mp.outputs[0],z.inputs['Vector']); a=N.new('ShaderNodeMath'); a.operation='ABSOLUTE'; b=N.new('ShaderNodeMath'); b.operation='SUBTRACT'; b.inputs[1].default_value=.5; K.new(z.outputs[0],b.inputs[0]); K.new(b.outputs[0],a.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.030; mr.inputs[2].default_value=.004; K.new(a.outputs[0],mr.inputs[0])
        w=N.new('ShaderNodeValToRGB'); E=w.color_ramp.elements; E[0].position=0; E[0].color=(.35,.35,.35,1); E[1].position=.40; E[1].color=(1,1,1,1); e=E.new(.18); e.color=(.45,.45,.45,1); e=E.new(.60); e.color=(.25,.25,.25,1); K.new(sp.outputs[1],w.inputs[0]); mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; K.new(mr.outputs[0],mu.inputs[0]); K.new(w.outputs[0],mu.inputs[1]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; K.new(mu.outputs[0],mx.inputs[0]); K.new(r.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(*lin('#eafcff'),1)
        d=N.new('ShaderNodeBsdfDiffuse'); K.new(mx.outputs[2],d.inputs[0]); bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.6; bu.inputs['Distance'].default_value=.5; K.new(z.outputs[0],bu.inputs['Height']); K.new(bu.outputs[0],d.inputs['Normal']); e=N.new('ShaderNodeEmission'); K.new(mx.outputs[2],e.inputs[0]); e.inputs[1].default_value=.30; e.name='E'; ad=N.new('ShaderNodeAddShader'); K.new(d.outputs[0],ad.inputs[0]); K.new(e.outputs[0],ad.inputs[1]); g=N.new('ShaderNodeGroup'); g.node_tree=G.NIE; K.new(ad.outputs[0],g.inputs[0]); K.new(g.outputs[0],o.inputs[0]); G.mats['OlaM']=m; return m
    def perfil(s,ext,baja):
        P=s.P.copy(); y,z=P[:,0],P[:,1]; w=np.clip((z-14)/12,0,1)*np.clip((10-y)/14,0,1.7); y=y-ext*24*w**1.2; z=z-baja*w**2*np.clip((6-P[:,0])/20,0,1)*12; z=z+ext*1.5*w; return np.c_[y,z]
    def pon(s,y=20.,ext=0.,baja=0.,t=0.,tem=.0):
        k=(round(y,4),round(ext,4),round(baja,4),round(tem*t,4)); 
        if k==s.k: return
        s.k=k; P=s.perfil(ext,baja); nx=s.nx; X=s.X; h=1-.42*np.clip(np.abs(X)/105,0,1)**2; hh=(h+.10*s.sn[0])[:,None]; Y=y+P[None,:,0]*(.94+.12*s.sn[1])[:,None]+6*np.clip(np.abs(X)/105,0,1)[:,None]**2*2+1.8*s.sn[2][:,None]*np.clip(P[None,:,1]/20,0,1); Z=-1.6+P[None,:,1]*hh+(.10*np.sin(X[:,None]*1.7+P[None,:,1]*.8+t*3)*tem if tem else 0); V=np.stack([np.repeat(X[:,None],s.np,1),Y,Z],2); s.V=V; s.o.data.vertices.foreach_set('co',V.reshape(-1,3).astype(np.float32).ravel()); s.o.data.update()
        jl=int(np.argmin(P[:,0])); s.jl=jl
        for q in s.es:
            i=int(np.searchsorted(X,q['x'])); i=min(nx-2,max(0,i-1)); j=jl+q['j']; p=V[i,j]+(V[i+1,j]-V[i,j])*((q['x']-X[i])/(X[i+1]-X[i])); q.location=(q['x'],p[1]+q['b'],p[2]+q['a']); q.scale=(q['r'],q['r']*.9,q['r']*.85)
    def labio(s,x=0.):
        """punta del labio en x"""
        i=int(np.argmin(np.abs(s.X-x))); return V(s.V[i,s.jl])
def casa(x,y,w,p,h,col,sx,g,padre,m,ven=2):
    """casa con el frente mirando a la calle (hacia -sx); x = plano del frente"""
    z=min(zc(y-w/2),zc(y+w/2))-.3; c=vac('Casa',(x,y,z),padre); H=h+.3; caja((sx*p/2,0,H/2),(p,w,H),mat('Pared'+col,col,None if 0 else G_osc(col,1.12),1.2,.15,amb=.13),c)
    te=mat('Teja','#7a3b34','#a5574a',3,.6,(1,6,1),amb=.12); o=.35; v=[(-o,-w/2-o,H),(p+o,-w/2-o,H),(p+o,w/2+o,H),(-o,w/2+o,H),(p/2,-w/2-o,H+w*.26),(p/2,w/2+o,H+w*.26)]; q=obj('Techo',[(sx*a,b,z_) for a,b,z_ in v],[(0,1,4),(3,5,2),(0,4,5,3),(1,2,5,4),(0,3,2,1)],te,False,c); so=q.modifiers.new('S','SOLIDIFY'); so.thickness=.14
    ma=mat('Madera','#4c3226','#6b4a38',2,.3,(1,1,6),amb=.12); vi=mat('VidrioN','#1a2340','#2a3766',1,.0,amb=.12); bl=mat('Marco','#c9c2d8',amb=.16); lu=mat('VentanaL','#ffd48a',em=1.7)
    zb=zc(y)-z; caja((-sx*.03,-w*.22,zb+1.02),(.08,.98,2.04),bl,c); caja((-sx*.06,-w*.22,zb+1.0),(.08,.82,1.96),ma,c)
    for k in range(ven):
        yy=w*(.20 if ven==1 else (.10+.24*k)); caja((-sx*.03,yy,zb+1.55),(.08,.92,1.16),bl,c); caja((-sx*.06,yy,zb+1.55),(.08,.76,1.0),lu if g.random()<.10 else vi,c); [caja((-sx*.09,yy+q*.20,zb+1.55),(.05,.38,.98),ma,c) for q in(-1,1) if g.random()<.8]
    if h>4.4: [ (caja((-sx*.03,w*(-.24+.24*k),zb+4.0),(.08,.86,1.2),bl,c),caja((-sx*.06,w*(-.24+.24*k),zb+4.0),(.08,.70,1.04),lu if g.random()<.14 else vi,c)) for k in range(3)]
    return c
def G_osc(h,k): c=[min(255,int(int(h[i:i+2],16)*k)) for i in(1,3,5)]; return '#%02x%02x%02x'%tuple(c)
class Mundo:
    def __init__(w):
        limpiar(); niebla('#5b63ad',.0065,.55); w.mp=mat_plano(); w.mp2=mat_plano(False,'b'); g=np.random.default_rng(7)
        cielo('#1b1c4d','#7a63b5',.8,'#6a6ab8',.62,1.7,.30,.75); w.luna=sol(2.2,'#c4c8ff',(.35,-.75,-1.)); sol(.7,'#7f8cf0',(-.6,.5,-.7),8); w.cam=camara_nueva(); t=w.t=vac('Pueblo')
        pi=mat('Adoquin','#4a4a68','#6b6b8c',2.2,.7,amb=.10); ac=mat('Acera','#77759a','#8f8db4',1.5,.3,amb=.12); mu=mat('Muro','#8d86ac','#a9a2c6',1.,.3,amb=.13); ar=mat('Arena','#8d7f94','#a89aac',1.4,.4,amb=.12); mr=mat('MarM','#0c3550','#1a6d86',.25,.8,(1,2.2,1),amb=.16)
        YY=[8,0,-3.5,-7]+list(np.linspace(-9,-52,20))+[-90]; Z=lambda y:zc(y)
        obj('Calle',[(x,y,Z(y)) for y in YY[1:] for x in(-3.2,3.2)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(YY)-2)],pi,padre=t)
        for sx in(-1,1): obj('Acera',[(sx*x,y,Z(y)+dz) for y in YY[3:] for x,dz in((3.2,0),(3.2,.14),(4.6,.14))],[tuple(q if sx<0 else q[::-1]) for i in range(len(YY)-4) for q in((3*i,3*i+1,3*i+4,3*i+3),(3*i+1,3*i+2,3*i+5,3*i+4))],ac,padre=t); caja((sx*48,-3.5,-.10),(89.6,7,.2),ac,t)
        obj('Suelo',[(sx*x,y,Z(y)-.02) for sx in(-1,1) for y in YY[3:] for x in(4.5,120)],[tuple(2*n*0+k for k in q) for s_,n in((0,len(YY)-3),(1,len(YY)-3)) for i in range(n-1) for q in[(s_*2*n+2*i,s_*2*n+2*i+1,s_*2*n+2*i+3,s_*2*n+2*i+2)]],mat('Tierra','#4a4668','#5f5a7e',.8,.3,amb=.10),padre=t)
        caja((0,.25,-1.4),(200,.5,2.9),mu,t); [caja((x,.25,.32),(.45,.45,.62),mu,t,.03) for x in np.arange(-60,61,3.0) if abs(x)>2.5]; [caja((x,.25,.68),(3.3,.36,.14),mu,t,.03) for x in np.arange(-58.5,60,3.0) if abs(x)>3.5]
        obj('Playa',[(-120,.4,-1.2),(120,.4,-1.2),(120,9,-1.75),(-120,9,-1.75)],[(0,1,2,3)],ar,padre=t); obj('Mar',[(-300,8,-1.62),(300,8,-1.62),(300,320,-1.62),(-300,320,-1.62)],[(0,1,2,3)],mr,padre=t)
        CO=['#8f6fb0','#4f8fa8','#b0708a','#6f7fc0','#a8884f','#5fa08a']; k=0
        for sx in(-1,1):
            y=-11.
            while y>-60: a=g.uniform(5.2,6.8); casa(sx*4.7,y-a/2,a-.15,g.uniform(6,8),(3.3 if g.random()<.55 else 5.6),CO[k%6],sx,g,t,None); y-=a; k+=1
            x=12.6
            while x<60: a=g.uniform(5.5,7.5); c=casa(0,0,a-.2,6.5,(3.3 if g.random()<.5 else 5.6),CO[(k*5+1)%6],1,g,t,None); c.location=(sx*(x+a/2),-8.6,-.3); c.rotation_euler=(0,0,-math.pi/2); x+=a; k+=1
        # campanario al fondo
        ig=mat('Iglesia','#c9c2dd','#e2dcf0',1.,.2,amb=.17); c=vac('Torre',(-11.5,-41,zc(-41)-.3),t); caja((0,0,6),(4.4,4.4,12),ig,c); caja((0,0,12.2),(5,5,.4),ig,c); [caja((a*1.6,b*1.6,14.0),(.7,.7,3.4),ig,c) for a in(-1,1) for b in(-1,1)]; caja((0,0,15.9),(5,5,.4),ig,c); cil((0,0,17.7),2.7,3.4,mat('Teja','#7a3b34'),c,(0,0,R(45)),4,.05,False); cil((0,0,14.3),.75,1.1,mat('Bronce','#c79a45','#e2bd6a',2,.1,amb=.2),c,r2=.45); caja((0,0,20.2),(.12,.12,1.6),ig,c); caja((0,0,20.4),(.8,.12,.12),ig,c)
        # faroles, palmeras
        ne=mat('Hierro','#23223a','#34324e',3,.1,amb=.10); lu=mat('Farol','#ffdc9a',em=6); lu.node_tree.nodes['E']['fijo']=1; w.fa=[]
        for sx,y in((-1,-9.5),(1,-19),(-1,-29),(1,-39),(1,-3.0)):
            z=zc(y); x=sx*(3.75 if y<-7 else 8.5); cil((x,y,z+1.9),.06,3.8,ne,t); bola((x,y,z+3.9),.20,lu,t,2); w.fa.append(punto((x,y,z+3.75),170,'#ffcf8a',.2,t))
        tr=mat('TroncoP','#6a5266','#86708a',3,.5,(1,1,5),amb=.12); ho=mat('Palma','#1f5a5a','#3a8a78',2,.3,amb=.12)
        for x,y,h in((-9,-5,6.5),(16,-4.6,7.5),(-24,-5,7),(30,-5,6.2)):
            P=[(x+.5*math.sin(q*1.4),y,h*q) for q in np.linspace(0,1,8)]; tubo3(P,.17,tr,t); a0=g.uniform(0,6)
            for k in range(9):
                a=a0+tau*k/9; vs=[]; 
                for q in np.linspace(0,1,9): r=2.9*q; zz=h+.75*q-2.3*q*q; wd=.34*math.sin(math.pi*min(1,q*1.02+.03))+.02; [vs.append((P[-1][0]+r*math.cos(a)-e*wd*math.sin(a),y+r*math.sin(a)+e*wd*math.cos(a),zz-abs(e)*.12)) for e in(-1,0,1)]
                obj('Hoja',vs,[(3*i+j,3*i+j+1,3*i+j+4,3*i+j+3) for i in range(8) for j in(0,1)],ho,padre=t)
        w.cosas(t); w.ola=Ola(); w.mu=[Plano3(w.mp),Plano3(w.mp2),Plano3(w.mp)]; w.som=[sombra_c('#0a0820'),sombra_c('#0a0820')]
        # gotas colgadas
        go=mat('GotaC','#8fe0ea','#d8fbff',1,.0,amb=.55); b=bola((0,0,-500),1,go,None,2); w.go=[copia(b,(0,0,-500)) for _ in range(150)]; w.gg=g.random((150,5))
    def cosas(w,t):
        ma=mat('Mimbre','#a9805a','#c79c70',4,.4,amb=.18); s=w.silla=vac('Silla',(-.0,-1.55,0),t); caja((0,0,.44),(.56,.54,.07),ma,s,.02); caja((0,-.27,.80),(.56,.06,.70),ma,s,.02,(R(8),0,0)); [cil((a*.24,b*.22,.22),.025,.44,ma,s) for a in(-1,1) for b in(-1,1)]
        te=vac('Termo',(.62,-1.35,0),t); cil((0,0,.17),.075,.34,mat('TermoR','#c23b46',amb=.2),te); cil((0,0,.375),.055,.08,mat('Tapa','#e8e4f0',amb=.25),te)
        # la moto
        m=w.moto=vac('Moto',(-1.55,-2.3,0),t); m.rotation_euler=(0,0,R(8)); ne=mat('Llanta','#1b1a26','#2a2838',4,.2,amb=.08); cr=mat('Cromo','#aab2d0','#dfe5fa',2,.0,amb=.30); az=mat('TanqueM','#d8902e','#f0ad48',1.,.0,amb=.22); cu=mat('Cuero','#2a2232','#3b3044',4,.2,amb=.10)
        for y in(-.62,.66):
            n=28; r,q=.30,.075; v=[((q*math.cos(b)),y+(r+q*math.sin(b))*math.cos(a),.375+(r+q*math.sin(b))*math.sin(a)) for a in np.linspace(0,tau,n,False) for b in np.linspace(0,tau,8,False)]; obj('Rueda',v,[(i*8+j,i*8+(j+1)%8,((i+1)%n)*8+(j+1)%8,((i+1)%n)*8+j) for i in range(n) for j in range(8)],ne,True,m); cil((0,y,.375),.06,.16,cr,m,(0,R(90),0)); [tubo3([(0,y,.375),(0,y+.29*math.cos(a),.375+.29*math.sin(a))],.010,cr,m) for a in np.arange(0,tau,tau/8)]
        bola((0,.10,.78),.20,az,m,3,(.75,1.35,.72)); caja((0,-.36,.76),(.24,.62,.10),cu,m,.045); caja((0,.0,.44),(.24,.40,.30),mat('MotorM','#6b6f8c','#8b90b0',5,.4,amb=.16),m,.03); [tubo3([(a*.09,.66,.375),(a*.09,.50,.86),(a*.09,.44,1.02)],.020,cr,m) for a in(-1,1)]; tubo3([(0,-.62,.40),(0,-.20,.55),(0,.30,.60),(0,.48,.86)],.028,az,m); tubo3([(-.36,.34,1.06),(-.16,.42,1.03),(.16,.42,1.03),(.36,.34,1.06)],.016,cr,m); [cil((a*.36,.30,1.055),.022,.12,cu,m,(R(80),0,R(-a*20))) for a in(-1,1)]; bola((0,.60,.90),.10,cr,m,2); cil((0,.69,.90),.085,.02,mat('Foco2','#fff2c8',amb=.6),m,(R(90),0,0)); tubo3([(.14,-.05,.34),(.17,-.40,.33),(.17,-.88,.40)],.035,cr,m)
        for a in(-.09,.09): tubo3([(a,-.62,.40),(a,-.42,.72)],.014,cr,m)
        caja((0,-.70,.62),(.12,.34,.03),az,m,.01,(R(14),0,0)); w.esp=[]
        for a in(-1,1):
            e=vac('Esp',(a*.25,.40,1.04),m); tubo3([(0,0,0),(a*.05,-.01,.14),(a*.10,-.02,.20)],.009,cr,e); cil((a*.11,-.03,.26),.092,.03,cr,e,(R(90),0,0)); q=cil((a*.11,-.048,.26),.080,.008,mat('Luna','#5cc9cf','#c9f6f2',3,.0,(1,1,3),amb=.7),e,(R(90),0,0)); w.esp.append(e)
    def gotas(w,a,b,t=0,cae=None,n=150,r=(.03,.10),evita=None):
        """gotas quietas en la caja a..b; evita=(centro,radio) las aparta"""
        for i,o in enumerate(w.go):
            if i>=n: o.location=(0,0,-500); continue
            q=w.gg[i]; p=V([a[j]+(b[j]-a[j])*q[j] for j in range(3)]); p.z+=.02*math.sin(t*2+i)
            if evita:
                d=p-V(evita[0]); d.z*=.6
                if d.length<evita[1]: p=V(evita[0])+V((d.x,d.y,d.z/.6))*(evita[1]/max(d.length,.01))
            o.location=p; s=r[0]+(r[1]-r[0])*q[3]**2; o.scale=(s,s,s*1.35)
    def sombra(w,i,p,rx,ry,rot=(0,0,0)): s=w.som[i]; s.hide_render=False; s.location=p; s.scale=(rx,ry,1); s.rotation_euler=rot
