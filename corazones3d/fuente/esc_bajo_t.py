import mar_t as MT
EXG=.05
AG=('#032838','#07647e','#4fd0de')
def tono(q,dz): return q.mz(q.rg(dz,.12,.95),q.mz(q.rg(dz,-.75,.18),AG[0],AG[1]),AG[2])
def fondo_agua():
    w=D.worlds.new('WB'); S.world=w; w.use_nodes=True; q=G.__new__(G); q.t=w.node_tree; bg=next(x for x in q.t.nodes if x.type=='BACKGROUND'); dz=q.eje(q.nd('ShaderNodeTexCoord').outputs['Generated'],2); q.t.links.new(tono(q,dz),bg.inputs[0]); bg.inputs[1].default_value=1.
def neblina(L=26.):
    """el agua va tapando lo lejano: se agrega a cada material"""
    for m in D.materials:
        if not m.use_nodes or m.name.startswith(('Rayo','Burb','Rejilla')): continue
        q=G.__new__(G); q.m=m; q.t=m.node_tree; o=next(x for x in q.t.nodes if x.type=='OUTPUT_MATERIAL')
        if not o.inputs[0].is_linked: continue
        d=q.nd('ShaderNodeCameraData').outputs['View Distance']; k=q.ma('SUBTRACT',1.,q.ma('POWER',2.71828,q.ma('DIVIDE',d,-L))); dz=q.ma('MULTIPLY',q.eje(q.nd('ShaderNodeNewGeometry').outputs['Incoming'],2),-1.); e=q.nd('ShaderNodeEmission',{0:tono(q,dz),1:1.}); x=q.nd('ShaderNodeMixShader',{0:k}); q.t.links.new(o.inputs[0].links[0].from_socket,x.inputs[1]); q.t.links.new(e.outputs[0],x.inputs[2]); q.t.links.new(x.outputs[0],o.inputs[0])
def superficie(n=260,l=60.):
    u=np.linspace(-1,1,n); k=u*np.abs(u)**1.2*l; XX,YY=np.meshgrid(k,k); m=G('SupB').mueve(); P=m.P
    h=m.ma('ADD',m.ru(m.esc(P,(1.0,.8,1)),1.0,3,.40,.3),m.ma('MULTIPLY',m.ru(P,3.0,2,.45),.16)); nb=m.bu(h,.9,.42); I=m.nd('ShaderNodeNewGeometry').outputs['Incoming']; c=m.ma('ABSOLUTE',m.nd('ShaderNodeVectorMath',{0:I,1:nb},operation='DOT_PRODUCT').outputs['Value']); ven=m.rg(c,.52,.80); sold=V((-.42,-.20,-1)).normalized(); sl=m.rg(m.nd('ShaderNodeVectorMath',{0:I,1:tuple(sold)},operation='DOT_PRODUCT').outputs['Value'],.80,.995)
    v=m.nd('ShaderNodeVectorMath',{0:P,1:m.esc(m.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':1.2,'Detail':4}).outputs[1],(.8,.8,0))},operation='ADD').outputs[0]; ca=m.rg(m.vo(v,1.3,'DISTANCE_TO_EDGE'),.13,.0); col=m.mz(ven,'#075a72','#58d8ea'); col=m.mz(m.ma('MULTIPLY',ca,m.rg(c,.2,.9,.10,.75)),col,'#b9f8ff'); col=m.mz(sl,col,'#e6ffff'); e=m.nd('ShaderNodeEmission',{0:col,1:m.ma('ADD',m.ma('ADD',.75,m.ma('MULTIPLY',ven,.45)),m.ma('MULTIPLY',sl,1.6))}); m.t.links.new(e.outputs[0],m.o.inputs[0])
    Z=.0+.10*np.sin(XX*1.1+.4)*np.cos(YY*.8)+.05*np.sin(XX*2.3+YY*1.7); o=malla('SupB',np.stack([XX,YY,Z*np.clip(1.2-np.hypot(XX,YY)/30,0,1)],2).reshape(-1,3),rejilla(n,n,False),m.m); o.visible_shadow=False; o.visible_diffuse=False; o.visible_glossy=False; return m
def causticas():
    m=G('Rejilla').mueve(); P=m.P; v=m.nd('ShaderNodeVectorMath',{0:P,1:m.esc(m.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':1.6,'Detail':3}).outputs[1],(.5,.5,0))},operation='ADD').outputs[0]; k=m.rg(m.vo(v,3.1,'DISTANCE_TO_EDGE'),.20,.0,.42,1.); t=m.nd('ShaderNodeBsdfTransparent',{0:m.nd('ShaderNodeCombineColor',{0:k,1:k,2:k}).outputs[0]}); m.t.links.new(t.outputs[0],m.o.inputs[0]); o=plano('Rejilla',(0,0,2.2),26,26,m.m,None,(0,0,0)); o.visible_camera=False; o.visible_diffuse=False; o.visible_glossy=False; return m
def rayos(n=11,sem=2):
    r=random.Random(sem); q=G('Rayo'); uv=q.nd('ShaderNodeUVMap').outputs[0]; u=q.eje(uv,0); v=q.eje(uv,1); ob=q.nd('ShaderNodeObjectInfo').outputs['Random']; b=q.ma('MULTIPLY',q.rg(u,0,.5),q.rg(u,1,.5)); b=q.ma('MULTIPLY',b,q.ma('MULTIPLY',q.rg(v,.0,.9),q.rg(q.ru(q.nd('ShaderNodeCombineXYZ',{0:q.ma('ADD',q.ma('MULTIPLY',u,5.),q.ma('MULTIPLY',ob,40.))}).outputs[0],1.,3),.35,.7,.25,1))); e=q.nd('ShaderNodeEmission',{0:'#bdf3f4',1:q.ma('MULTIPLY',q.ma('MULTIPLY',b,q.rg(v,1.,.70)),.30)}); t=q.nd('ShaderNodeBsdfTransparent'); a=q.nd('ShaderNodeAddShader'); q.t.links.new(e.outputs[0],a.inputs[0]); q.t.links.new(t.outputs[0],a.inputs[1]); q.t.links.new(a.outputs[0],q.o.inputs[0])
    for i in range(n):
        x=-7+14*i/(n-1)+r.uniform(-.5,.5); y=r.uniform(1.6,7); w=r.uniform(.35,1.3); H=r.uniform(6,9); dx=H*.40; o=malla('Rayo',[(x-dx-w*.9,y,-H),(x-dx+w*.9,y,-H),(x+w*.5,y,.2),(x-w*.5,y,.2)],[(0,1,2,3)],q.m,None,[(0,0),(1,0),(1,1),(0,1)],False); o.visible_shadow=False; o.visible_diffuse=False; o.visible_glossy=False
fondo_agua(); superficie(); causticas(); rayos(); area((.4,-2.2,-1.6),(.42,.35,-.4),60,1.5,'#eafcff'); sol((.42,.20,-1),3.0,'#e8fbf6',1.5)
SF=D.materials.new('x'); ar=simple('ArenaB','#4f6f66','#7d9486',.6,.95); malla('PisoB',[(x,y,-7.5+.25*sn(x*.5)*cs(y*.4)) for y in np.linspace(-30,60,60) for x in np.linspace(-50,50,60)],rejilla(60,60,False),ar.m)
def burbujas(c,n,sem,ancho=.25,alto=1.2,rm=.022):
    r=random.Random(sem); m=mat('Burb','#dffcff',.05,alfa=.38,coat=1,em=.25)
    for i in range(n): k=r.random(); esfera('Burb',(c[0]+r.gauss(0,ancho*(.3+k)),c[1]+r.gauss(0,ancho*.5),c[2]+alto*k),rm*r.uniform(.25,1),m,None,nu=14,nv=9)
RE2=lambda s:P_((s*.33,-.13,.17),(-s*.35,-.9,-.10),(-s*.2,.1,-1),'suelta',(s,.6,.3))
@toma('I4')
def _():
    A,P=ANGEL(),PULPO(); con_pato(A,True); AX,AY=.42,.35; JX,JY,JZ=-.50,-.12,-1.90
    burbujas((JX-.34,JY+.42,JZ-.25),60,3,.16,1.1); burbujas((AX+.30,AY+.30,-.72),14,5,.08,.5,.012); neblina()
    def g(T,t,f):
        A.pon(T,(AX,AY,-.715,-25),lean=(2,3,0),cab=(20,0,0),R_=RE2(-1),L_=RE2(1),pies={-1:((-.13,-.20,.20),14),1:((.11,.13,.10),24)})
        P.pon((JX,JY,JZ,0),lean=(-14,40,0),mira=(10,16),lid=(4,0,-6),ceja=(.012,-14),boca=(.10,-.55,.1,0),suelo=(),brazos=((-1,ruta([(-.28,-.10,.26),(-.42,-.12,.46),(-.45,-.14,.82),(-.36,-.15,1.12),(-.22,-.15,1.32)])),(1,ruta([(.28,-.10,.26),(.42,-.12,.46),(.46,-.14,.82),(.40,-.15,1.15),(.30,-.15,1.42)])))); pulpo_nada(P,1.2,.42,1.15); corazones(P,-.9,1.3,1.3)
        luces((JX+.3,JY-.1,JZ+.45),-30,75,col='#f0fdff',d=2.0,rel=.55,con=.15); CK(t,(0,1,(-.12,-3.2,-2.05),(-.05,.4,-1.18),31,8,(JX,JY,JZ+.4)))
    return g

# ================= TOMAS DEL VIDEO =================
S.frame_set(0); NB=[]
def brazada(q,s,ab=0.):
    """brazo largo que se estira adelante y empuja hacia atrás; q fase"""
    k=.5+.5*sn(q); a=ruta([(s*.28,-.10,.26),(s*.42,-.12,.46),(s*.46,-.14,.82),(s*.38,-.15,1.14),(s*.26,-.15,1.38)]); b=ruta([(s*.28,-.10,.26),(s*.46,-.14,.30),(s*.66,-.18,.40),(s*.84,-.20,.36),(s*.98,-.20,.24)]); return a+(b-a)*(k*(1-ab))
def nada(T,t,p,rot,q,fuerza=1.,cabeza={},cor=(-.9,1.2,1.2),abre_=None):
    P=PULPO(); k=.5+.5*sn(q); d=dict(lean=rot,mira=(8,14),lid=(4,0,-6),ceja=(.012,-14),boca=(.12+.10*k,-.55,.1,0)); d.update(cabeza); P.pon((*p,0),suelo=(),brazos=((-1,brazada(q,-1,1-fuerza)),(1,brazada(q+.35,1,1-fuerza))),**d); pulpo_nada(P,q,abre_ if abre_ is not None else (.15+.75*k*fuerza),1.15-.12*k*fuerza); corazones(P,*cor); return P
def burb_mueve(t,v=.55):
    for o,(x,y,z) in NB: h=(z+v*t+1.2)%1.9-1.2; o.location=(x+.02*sn(t*5+x*40),y,h+z*0)
NEB=[0]
def prepara():
    if NEB[0]: return
    NEB[0]=1; burbujas((0,.9,0),70,11,.9,.01,.020); L=[o for o in S.collection.objects if o.name.split('.')[0]=='Burb'][-70:]; r=random.Random(3); [NB.append((o,(o.location.x,o.location.y,r.uniform(-1.2,.7)))) for o in L]; ANGEL(); PULPO(); neblina()
def burb_en(t,cx,cy,cz):
    for i,(o,(x,y,z)) in enumerate(NB): o.location=(cx+x,cy+y*.5+.45,cz+(z+.6*t+1.2)%1.9-1.2)
RE3=lambda s:(lambda q:dict(q,pos=(q['pos'][0],q['pos'][1],q['pos'][2]+.16)))(RE2(s))
@toma('T16')
def _():
    prepara(); A=ANGEL(); con_pato(A,True); [setattr(o,'hide_render',True) for q in A.pz if q.name.startswith('PatoH') for o in q.children_recursive]; AX,AY=.46,.35   # la cabeza del pato va fuera del agua
    def g(T,t,f):
        q=t*tau*1.35-.6; u=t/1.3; p=(-.72+.30*u,-.12,-2.35+.62*u+.05*sn(q)); w=T*5; A.pon(T,(AX,AY,-.80,-25),lean=(2,3,0),cab=(20,0,0),R_=RE3(-1),L_=RE3(1),pies={-1:((-.13,-.12+.14*sn(w),.17),10+10*sn(w)),1:((.11,.0-.14*sn(w),.15),14-10*sn(w))}); nada(T,t,p,(-14,38+4*sn(q),0),q,1,cor=(1.1*lat(t,.6),1,1)); burb_en(t,p[0]-.15,.25,p[2]-.1)
        luces((p[0]+.3,p[1]-.1,p[2]+.45),-30,75,col='#f0fdff',d=2.0,rel=.55,con=.15); CK(t,(0,1,(-.16,-3.35,-2.35),(-.05,.4,-1.30),31,8,(p[0],p[1],p[2]+.4)),(0,1.4,(-.10,-3.1,-2.15),(-.04,.4,-1.22),31,8,(p[0],p[1],p[2]+.4)))
    return g
@toma('T17')
def _():
    prepara()
    def g(T,t,f):
        c=fr('Despacio'); w=pa('más',c[1])[0]-t0; q=2.2*tau*(1-math.exp(-t*.55)); fu=1-.75*ss(0,w+.6,t); p=(-.10+.02*t,0,-2.0+.10*ss(0,2,t)-.05*ss(2,3,t)); fl=(.75+.6*sn(t*13)*sn(t*4.1))*(1-ss(w+.2,w+1.0,t)); nada(T,t,p,(-10,20+6*sn(q)*fu,0),q,fu,dict(mira=tuple(kf(t,(0,(4,16)),(w,(4,2),.6))),par=.15+.42*ss(.3,w+.8,t),lid=(-4,0,-9),ceja=(.008,-20),boca=(.14+.10*sn(q),-.75,.2,0)),(max(.0,fl) if fl>.04 else -.9*ss(w+.9,w+1.2,t),.75*lat(t,1.4),.75*lat(t,1.4,.1))); burb_en(t*.6,-.1,.3,-1.7); luces((.05,-.1,-1.45),-30,58,col='#f0fdff',d=1.8,rel=.5,con=.15)
        CK(t,(0,1,(.16,-2.15,-1.42),(.03,0,-1.60),36,6,(0,-.1,-1.45)),(0,3.2,(.14,-1.38,-1.28),(.09,0,-1.44),36,6,(.05,-.1,-1.4)))
    return g
@toma('T22')
def _():
    prepara()
    def g(T,t,f):
        c=fr('Cuando un'); w=pa('detiene.',c[1])[0]-t0 if 0 else [x for x in TI['palabras'] if x[2].startswith('detiene')][0][0]-t0; q=t*tau*(1.15-.18*t); k=1-ss(w-.1,w+.35,t); p=(.0,.0,-2.0+.04*sn(q)); nada(T,t,p,(16,8+5*sn(q)*k,0),q,.35+.65*k,dict(mira=(0,10),par=.10+.5*(1-k),ceja=(.010,-16),boca=(.10,-.5,.1,0)),(1.25*lat(t,.9) if t<w else (1.2*(1-ss(w,w+.25,t)) if t<w+.25 else -.95*ss(w+.25,w+.45,t)),.7*lat(t,.9,.12),.7*lat(t,.9,-.1))); burb_en(t,0,.35,-1.6); luces((0,-.15,-1.45),-30,46,col='#f0fdff',d=1.7,rel=.5,con=.12)
        CK(t,(0,1,(.30,-2.35,-1.05),(.04,0,-1.62),36,6,(0,-.15,-1.45)),(.5,3.0,(.10,-1.30,-.92),(.04,-.12,-1.42),40,5,(0,-.2,-1.35)))
    return g
