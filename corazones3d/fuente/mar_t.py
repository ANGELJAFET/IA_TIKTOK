"""mar abierto: olas largas y picadas, agua verde azul con espuma; altura(x,y,t) sirve para que floten las cosas"""
from real import *; import lib
OLAS=[(34.,.46,12,1.0),(21.,.26,-22,1.15),(11.5,.13,38,1.3),(6.2,.060,-50,1.5),(3.4,.030,20,1.7),(2.1,.016,75,1.9),(1.25,.0085,-15,2.0)]  # largo, alto, rumbo, fase
def altura(x,y,t,cal=1.,np_=np):
    z=0
    for L,A,az,k in OLAS: q=2*math.pi/L; w=math.sqrt(9.8*q); f=q*(x*math.cos(R(az))+y*math.sin(R(az)))-w*t*.55+k*5; z=z+A*cal*(np.sin(f)+.22*np.sin(2*f+.6))
    return z
def mar_abierto(cx,cy,cal=1.,n=1001,lejos=1400,fondo=('#0e3b44','#1f6a6c'),bru='#b7cbd8',dens=.05):
    u=np.linspace(-1,1,n); k=next(q/100 for q in range(200,1500) if lejos*(q/100)*(2/(n-1))/math.sinh(q/100)<=dens); g=np.sinh(u*k)/math.sinh(k)*lejos   # dens = tamaño real del cuadrito junto al personaje
    X,Y=np.meshgrid(cx+g,cy+g); D_=np.hypot(X-cx,Y-cy); fa=np.clip(1.25-D_/500,.35,1)
    import lugares_real as LR; or_=LR.orilla(Y); or_=np.where(Y>420,or_.min(),or_)
    m=G('MarAb').mueve(); P=m.P; at=m.nd('ShaderNodeUVMap').outputs[0]; cre=m.eje(at,0); cer=m.eje(at,1)
    col=m.mz(m.rg(cre,.35,1.),*fondo); lar=m.ru(m.esc(P,(.05,.05,1)),1,3); col=m.mz(m.rg(lar,.35,.7,0,.45),col,'#2c6f78')
    v=m.nd('ShaderNodeVectorMath',{0:P,1:m.esc(m.nd('ShaderNodeTexNoise',{'Vector':P,'Scale':1.1,'Detail':7}).outputs[1],(1.7,1.7,0))},operation='ADD').outputs[0]; red=m.rg(m.vo(v,1.7,'DISTANCE_TO_EDGE'),.065,.0); red=m.ma('MAXIMUM',red,m.rg(m.vo(v,6.5,'DISTANCE_TO_EDGE'),.07,.01,0,.7)); man=m.rg(m.ru(P,.75,8,.70),.50,.64); esp=m.ma('MULTIPLY',red,m.ma('MULTIPLY',man,m.rg(cre,.35,.95))); crs=m.ma('MULTIPLY',m.rg(cre,.90,1.05),m.rg(m.ru(P,2.6,8,.72),.48,.60)); esp=m.ma('MAXIMUM',m.ma('MULTIPLY',esp,.75),crs); esp=m.ma('MAXIMUM',esp,m.ma('MULTIPLY',cer,m.rg(m.ru(P,9,7,.7),.42,.58)))
    h=m.ma('ADD',m.ru(m.esc(P,(1.5,1.1,1)),1.6,9,.62,.5),m.ma('MULTIPLY',m.ru(P,.6,4),1.2)); m.fin(m.mz(esp,col,'#eef4f2'),m.rg(esp,0,1,.06,.75),m.bu(m.ma('ADD',h,m.ma('MULTIPLY',esp,.3)),.55,.16),Specular_IOR_Level=.55); m.bruma(2600,bru)
    def malla_(t,cosas=()):
        Z=altura(X,Y,t,cal)*fa*np.clip((or_-X)/28,.10,1); Z=np.where(X>or_+.25,-.55+0*Z,Z); s=sum(a for _,a,_,_ in OLAS)*cal; C=np.clip(.5+.62*Z/s*1.25,0,1.2); E=np.zeros_like(Z)
        for px,py,r_ in cosas: d=np.hypot(X-px,Y-py); E=np.maximum(E,np.exp(-((d-r_)/.10)**2)); 
        return np.stack([X,Y,Z],2).reshape(-1,3),np.stack([C.ravel(),E.ravel()],1)
    a,b=malla_(0); o=malla('MarAb',a,rejilla(n,n,False),m.m,None,b); vi=np.empty(len(o.data.loops),int); o.data.loops.foreach_get('vertex_index',vi)
    def mueve(t,cosas=()):
        a,b=malla_(t,cosas); o.data.vertices.foreach_set('co',a.ravel()); o.data.uv_layers[0].data.foreach_set('uv',b[vi].ravel()); o.data.update(); m.mov.inputs[1].default_value=(.05*t,.03*t,.4*t)
    return o,mueve
def de_dia(col='#b9cfe0'):
    """quita los tonos de atardecer del lugar: bruma celeste y agua verde azul"""
    ca={'#6b5747':'#5f7466','#3f5a62':'#2f6e73','#2f5266':'#1f6380','#f4e8dc':'#f3f6f4'}; ca={tuple(np.round(lin(a)[:3],4)):lin(b) for a,b in ca.items()}
    for m in D.materials:
        if not m.use_nodes: continue
        for n in m.node_tree.nodes:
            if n.type=='EMISSION' and m.name not in('MarAb',): n.inputs[0].default_value=lin(col)
            if m.name=='ArenaR' and n.type=='MAP_RANGE' and abs(n.inputs[3].default_value-.10)<.001 and abs(n.inputs[4].default_value-.95)<.001: n.inputs[3].default_value=.36
            if m.name=='ArenaR' and n.type=='MAP_RANGE' and abs(n.inputs[1].default_value-.12)<.001 and abs(n.inputs[2].default_value-.80)<.001: n.inputs[3].default_value=.30
            if m.name=='MarR' and n.type=='MIX':
                for i in(6,7):
                    k=tuple(np.round(tuple(n.inputs[i].default_value)[:3],4))
                    if k in ca: n.inputs[i].default_value=ca[k]

def costa(rap=False,sem=5):
    """la costa vista desde el mar: más arena, casitas de colores con techo de zinc, palmeras, árboles y cerros verdes"""
    import lugares_real as LR, lugares as LG, calle as K
    r=random.Random(sem); ys=np.linspace(-420,-4.25,150); xs=np.linspace(-8,70,60); v=[];uv=[]
    for y in ys:
        for x in xs: dq=x-LR.orilla(y); v.append((x,y,-.02+min(max(dq,-3),0)*.1+min(max(dq,0),3)*.055+min(max(dq-3,0),60)*.02)); uv.append((min(1,max(0,(dq-.25)/1.05)),0))
    malla('ArenaS',v,rejilla(60,150,False),D.materials['ArenaR'],None,np.array(uv))
    ve=simple('LlanoV','#4d5f2c','#7c7a45',.06,.95,3200); malla('Llano',[(x,y,1.2+.004*max(0,x-20)) for y in np.linspace(-1500,1700,40) for x in np.linspace(26,2600,40)],rejilla(40,40,False),ve.m)
    mo=G('CerroV'); a=mo.ru(mo.P,.028,9,.72); b=mo.ru(mo.P,.0035,4); col=mo.mz(mo.rg(a,.40,.62),'#21391d','#5f7440'); col=mo.mz(mo.rg(b,.50,.68,0,.55),col,'#8a8450'); mo.fin(col,.95,mo.bu(a,.9,16.)); mo.bruma(7500,'#a9c0d2'); cerros('CerrosM',1500,2600,430,7,mo,(38,150),300,40,-20); cerros('CerrosN',4200,4500,900,11,mo,(30,155),300,40,-40)
    co=['#e7c46a','#5fb0b5','#d9785c','#efe6d0','#8fb56b','#c7d9df','#d98fa0','#3f86a8']; zi=[K.lamina('ZincL%d'%i,a,b,'#7a4a2a',1.) for i,(a,b) in enumerate((('#a9aba6','#8a8078'),('#9c5a3c','#7a4632')))]; pi=[K.pinta('CasaL%d'%i,c,.8) for i,c in enumerate(co)]; ne=K.pinta('HuecoL','#1d2226',.6); CA=[Lote() for _ in co]; TE=[Lote(),Lote()]; HU=Lote()
    for y in np.concatenate([np.arange(-330,4,9.5),np.arange(62,300,10.5)]):
        o=LR.orilla(y); x=o+r.uniform(12,17); w,l,h=r.uniform(5,8),r.uniform(5.5,8.5),r.choice((2.7,2.9,5.4)); z=.06*3+.02*12; CA[r.randrange(8)].caja((x+w/2,y,z+h/2),(w,l,h)); T=TE[r.random()<.35]; q=r.uniform(6,11)
        T.caja((x+w/2,y,z+h+.22),(w+1.2,l+.9,.10),Matrix.Rotation(R(q),3,'Y'))
        for k in range(int(h/2.6)):
            for yy,ww,hh,zz in((-l*.28,1.0,1.0,1.55),(l*.05,.95,2.05,1.05),(l*.33,1.0,1.0,1.55)): HU.caja((x-.02,y+yy,z+zz+k*2.65),(.10,ww,hh))
    [c.sale('CasaLe',m) for c,m in zip(CA,pi)]; [c.sale('TechoL',m) for c,m in zip(TE,zi)]; HU.sale('HuecoL',ne)
    P=[o for o in lib.S.collection.objects if o.name.split('.')[0]=='Frond']; 
    T=[D.meshes['Pa'],D.meshes['Pb']]
    for i in range(420 if not rap else 260): y=r.uniform(-420,420); clon(T[r.randrange(2)],(LR.orilla(min(max(y,-400),300))+r.uniform(24,95),y,.8),r.uniform(.9,1.7),r.uniform(0,6.28))
    for i in range(1300 if not rap else 800): x=110+1500*r.random()**1.5; y=r.uniform(-1.15,1.15)*(x+260); clon(T[r.randrange(2)],(x,y,1.0+.004*x),r.uniform(1.6,2.8)*(1+x/1100),r.uniform(0,6.28))
    for i in range(30): y=r.uniform(-300,-3) if i<19 else r.uniform(60,260); LG.palma(LR.orilla(y)+r.uniform(8,20),y,.4,r.uniform(7,11),(r.uniform(-1.5,.8),.3),i%6,r.uniform(1.2,1.6))
