from personajes import *
import personajes
def rel(n,img,alt,fuerza=1,esc=(1,1),ro=.92,dist=.05):
    """material con color y relieve a partir de dos imágenes"""
    m=mat(n,'#fff',ro,img=img,esc=esc); 
    if m.get('ok'): return m
    m['ok']=1; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t0=next(q for q in nt.nodes if q.type=='TEX_IMAGE'); t=nt.nodes.new('ShaderNodeTexImage'); t.image=D.images.load(os.path.abspath(alt),check_existing=True); t.image.colorspace_settings.name='Non-Color'; nt.links.new(t0.inputs[0].links[0].from_socket,t.inputs[0]); q=nt.nodes.new('ShaderNodeBump'); q.inputs['Strength'].default_value=fuerza; q.inputs['Distance'].default_value=dist; nt.links.new(t.outputs[0],q.inputs['Height']); nt.links.new(q.outputs[0],b.inputs['Normal']); return m
def fondo(img,y,w,h,z,em=1.0,x=0): 
    o=plano('Cielo',(x,y,z),w,h,mat('C'+img,'#000',1,img=f'tex/{img}.png',em=em)); o.visible_shadow=False; nt=D.materials['C'+img].node_tree; b=nt.nodes['Principled BSDF']; [nt.links.remove(l) for l in b.inputs['Base Color'].links]; b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Specular IOR Level'].default_value=0; return o
def arbol(x,y,z,e,c='#4d8a3f',sem=0,tronco=True):
    g=random.Random(sem or int(abs(x*31+y*17)*10)+1); m=mat('Fol'+c,c,.85,bump=1,bumpe=9,ruido=.45); nb=m.node_tree
    for q in nb.nodes:
        if q.type=='BUMP': q.inputs['Distance'].default_value=.12
    if tronco: tubo('Tr',[(x,y,z),(x+.05*e,y,z+.7*e),(x,y,z+1.3*e)],[.11*e,.08*e,.05*e],mat('TroncoA','#6b5240',.9,bump=.6,bumpe=20),nr=10)
    for i in range(7): a=i*2.4+g.random(); r=.42*e*(i>0); q=e*(.42+.22*g.random()); esfera('Fo',(x+r*cs(a),y+r*sn(a),z+(1.45+.38*g.random()*(1 if i else 1.6))*e),(q,q,q*.80),m,nu=20,nv=14)
def lomas(y,z0,amp,c,sem,w=120,seg=160,fondo_=6):
    g=np.random.default_rng(sem); X=np.linspace(-w/2,w/2,seg); f=g.random(6)*tau; Z=z0+amp*(.5+.30*np.sin(X*.10+f[0])+.18*np.sin(X*.23+f[1])+.08*np.sin(X*.51+f[2])+.04*np.sin(X*1.1+f[3])); v=[(x,y,-30) for x in X]+[(x,y,z) for x,z in zip(X,Z)]+[(x,y+fondo_,z-1.5) for x,z in zip(X,Z)]; n=seg; F=[(i,i+1,n+i+1,n+i) for i in range(n-1)]+[(n+i,n+i+1,2*n+i+1,2*n+i) for i in range(n-1)]; malla('Loma',v,F,mat('Lo'+c,c,1,ruido=.18,bumpe=.8)); return X,Z
# ---------- 1. Puente de Choluteca ----------
def puente():
    pl=mat('Acero','#c3ccd0',.42,metal=.35,ruido=.10,bumpe=5); os_=mat('Acero2','#98a5ac',.5,metal=.35); cab=mat('Cable','#aab4ba',.4,metal=.5); X=3.35; H=11.5
    def torre(y):
        for s in(-1,1):
            malla('Pata',[(s*X+a*(.42 if k==0 else .30),y+b*(.55 if k==0 else .40),[-1,H][k]) for k in(0,1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],pl,None,None,False).modifiers.new('b','BEVEL').width=.03
            for z in np.arange(.3,H-.4,.42):
                for a in(-1,1): esfera('Rem',(s*X+a*(.34-.10*z/H),y-(.55-.15*z/H)-.005,z),.028,pl,nu=8,nv=6)
            caja('Zap',(s*X,y,.35),(1.05,1.35,.9),os_,None,.04); caja('Cap',(s*X,y,H+.10),(.80,1.0,.24),pl,None,.03); caja('Sil',(s*X,y,H+.32),(.40,.8,.24),os_,None,.05)
        # arco del portal y panel de ranuras
        N=30; zc=4.7; ra=X-.38; v=[];F=[]
        for i in range(N+1): a=math.pi*i/N; x=-ra*cs(a); z=zc+1.75*sn(a); v+=[(x,y-.28,z),(x,y-.28,7.0),(x,y+.28,z),(x,y+.28,7.0)]
        for i in range(N): a=4*i; F+=[(a,a+4,a+5,a+1),(a+2,a+3,a+7,a+6),(a,a+2,a+6,a+4)]
        malla('Arc',v,F,pl,None,None,False); tubo('ArcB',[(-ra*cs(a),y-.32,zc+1.75*sn(a)) for a in np.linspace(0,math.pi,24)],.07,os_,nr=70)
        for z,h in((7.1,.34),(10.95,.60)): caja('Vig',(0,y,z),(2*X-.4,.62,h),pl,None,.03)
        for i in range(8): x=-X+.55+(2*X-1.1)*i/7; caja('Bar',(x,y,9.0),(.26,.44,3.6),pl,None,.03)
        for i in range(7): x=-X+.55+(2*X-1.1)*(i+.5)/7; tubo('Aq',[(x-.33*cs(a),y-.02,10.35+.30*sn(a)) for a in np.linspace(0,math.pi,8)],.07,pl,nr=16)
    Y1,Y2=9,66
    for y in(Y1,Y2): torre(y)
    for s in(-1,1):
        def zc(y): 
            if y<Y1: q=(Y1-y)/22; return H+.35-(H-1.0)*q*(1.25-.25*q)
            q=(y-(Y1+Y2)/2)/((Y2-Y1)/2); return 2.0+(H-1.65)*q*q
        ys=np.concatenate([np.linspace(-9,Y1,14),np.linspace(Y1,Y2,40)[1:]]); tubo('Cab',[(s*X,y,zc(y)) for y in ys],.085,cab,nr=220,nu=12)
        for y in np.arange(-8,Y2,1.5):
            if abs(y-Y1)>.8 and zc(y)>1.4: tubo('Pen',[(s*X,y,1.1),(s*X,y,zc(y))],.020,cab,nr=2,nu=8); toro('Abr',(s*X,y,zc(y)),.088,.018,os_,None,(R(90),0,0),nu=16,nv=8)
        # baranda en celosía
        for z,g in((1.22,.12),(.16,.14)): caja('Cor',(s*X,28,z),(.14,76,g),pl,None,.01)
        for i,y in enumerate(np.arange(-9,50,1.5)): caja('Mon',(s*X,y,.68),(.10,.12,1.0),pl,None,.01); tubo('Dia',[(s*X,y,.2 if i%2 else 1.16),(s*X,y+1.5,1.16 if i%2 else .2)],.034,pl,nr=2,nu=6)
        caja('Acera',(s*(X-.55),28,.08),(.75,76,.16),mat('Cem1','#c4beb2',.9,ruido=.2,bumpe=3),None,.02)
    caja('Calz',(0,28,-.12),(6.0,76,.24),mat('Asf','#8d8a86',.92,ruido=.22,bumpe=5,bump=.25),None,0)
    for y in np.arange(-6,60,3.2): caja('Ray',(0,y,.004),(.12,1.5,.006),mat('Ray','#e9c23f',.8),None,0)
    malla('Rio',[(-150,-20,-9),(150,-20,-9),(150,70,-9),(-150,70,-9)],[(0,1,2,3)],mat('RioM','#6f9a94',.15,bump=.3,bumpe=1.2)); malla('Oril',[(-150,58,-8),(150,58,-8),(150,260,2),(-150,260,2)],[(0,1,2,3)],mat('OrilM','#8fa65c',1,ruido=.3,bumpe=.6))
    g=random.Random(4)
    for i in range(46):
        x=g.uniform(-34,34); y=g.uniform(60,96)
        if abs(x)>4.5: arbol(x,y,-7+g.uniform(0,2),g.uniform(3.4,5.2),g.choice(['#4d8a3f','#5b9a46','#3f7a3c']),i+1,False)
    for s in(-1,1):
        for i in range(7): arbol(s*(8+3.2*i+g.random()),24+4.5*i+g.random()*3,-9,4.6+g.random(),g.choice(['#4d8a3f','#5b9a46','#3f7a3c']),i+60+s,False)
    lomas(150,3,13,'#86a88e',3,300); lomas(210,8,22,'#a3bfc0',7,400); fondo('cielo_dia',300,420,280,110,1.0)
# ---------- 2. Bus entre montañas ----------
def bus():
    vi=mat('Vinil','#1f5fa8',.45,coat=.25,bump=.12,bumpe=60); vb=mat('VinilB','#f3ead6',.5,coat=.2); me=mat('Tubo','#cfd4d8',.25,metal=.9); la=mat('LamB','#f0e2b8',.55); lr=mat('LamR','#d8442e',.5,coat=.2); W=1.62
    def asiento(x,y,w=1.30):
        caja('As',(x,y+.02,.40),(w,.50,.14),vi,None,.05); 
        o=caja('Re',(x,y+.36,.86),(w,.13,.92),vi,None,.055); o.rotation_euler=(R(-7),0,0); o=caja('ReB',(x,y+.415,1.27),(w*.99,.137,.13),vb,None,.05); o.rotation_euler=(R(-7),0,0)
        for i in range(1,5): c=caja('Cos',(x-w/2+w*i/5,y+.292,.84),(.012,.02,.74),mat('VinC','#174a86',.6),None,.004); c.rotation_euler=(R(-7),0,0)
        tubo('Asi',[(x-w/2+.06,y+.43,1.28),(x-w/2+.06,y+.45,1.43),(x+w/2-.06,y+.45,1.43),(x+w/2-.06,y+.43,1.28)],.020,me,nr=40)
        for s in(-1,1): caja('Pa',(x+s*(w/2-.1),y+.05,.17),(.05,.35,.34),me,None,.01)
    for k in range(5):
        for s in(-1,1): asiento(s*.0-.42 if s<0 else 1.20,.0+k*1.0,1.62 if s<0 else .80)
    # piso, techo
    caja('PisoB',(0,2,-.03),(3.6,9,.06),mat('PisoB','#54585c',.7,ruido=.2,bumpe=12),None,0); v=[];N=20
    for y in(-3,6):
        for i in range(N+1): a=math.pi*i/N; v.append((-W*1.0*math.copysign(abs(cs(a))**.55,cs(a)),y,1.95+.42*sn(a)**.8))
    malla('Tech',v,[(i,i+1,N+2+i,N+1+i)[::-1] for i in range(N)],la)
    for y in np.arange(-1.5,6,.95): tubo('Cost',[(-W*.985*math.copysign(abs(cs(a))**.55,cs(a)),y,1.945+.41*sn(a)**.8) for a in np.linspace(.02,math.pi-.02,16)],.022,mat('LamB2','#dcc893',.5),nr=50)
    # paredes con ventanas
    for s in(-1,1):
        caja('PaB',(s*(W+.03),2,.42),(.06,9,.90),la,None,0); caja('PaF',(s*(W+.0),2,.80),(.05,9,.07),lr,None,.01); caja('PaT',(s*(W+.03),2,1.88),(.06,9,.20),la,None,0)
        for y in np.arange(-1.52,6.2,.95): caja('Mon',(s*(W+.02),y,1.33),(.07,.09,.98),la,None,.015)
        for y in np.arange(-1.52,6.2,.95): caja('Riel',(s*(W+.02),y+.475,1.36),(.035,.88,.035),me,None,.005)
        # cortina con flecos
        c=mat('Cort','#c22a3a',.8,bump=.2,bumpe=50); v=[];n=260
        for z in(1.80,1.60):
            for i in range(n+1): y=-2.4+8.4*i/n; v.append((s*(W-.035-.014*sn(i*.9)),y,z-(.03*abs(sn(i*.121)) if z<1.7 else 0)))
        malla('Cort',v,[(i,i+1,n+2+i,n+1+i) for i in range(n)],c)
        for i in range(0,n,2): y=-2.4+8.4*i/n; z=1.60-.03*abs(sn(i*.121)); esfera('Bor',(s*(W-.035-.014*sn(i*.9)),y,z-.018),(.013,.013,.026),mat('Borla','#f6c33a',.7),nu=8,nv=6)
    # fondo del bus con ventana trasera
    for a,b,c_ in(((0,6.1,.5),(3.3,.06,1.0),la),((0,6.1,2.1),(3.3,.06,.5),la),((-1.45,6.1,1.4),(.4,.06,1.0),la),((1.45,6.1,1.4),(.4,.06,1.0),la)): caja('Tras',a,b,c_,None,.01)
    # montañas afuera
    for s in(-1,1):
        o=[]
        for d_,z0,am,c,se in((16,-6.0,4.5,'#6f9f55',2),(34,-5.5,6.5,'#7fae7c',5),(70,-5,14,'#8fb3bd',8)):
            X,Z=lomas(0,z0,am,c,se+(s>0),160); L=D.objects[-1] if False else S_obj('Loma'); L.rotation_euler=(0,0,R(90)*(-s)); L.location=(s*d_,0,0)
        g=random.Random(3+s)
        for i in range(34): y=g.uniform(-14,34); x=s*g.uniform(7,14); pino(x,y,-5.6+.22*(abs(x)-7),g.uniform(2.6,4.4),i)
        f=fondo('cielo_monte',0,260,170,40,1.05); f.rotation_euler=(R(90),0,R(-90*s)); f.location=(s*95,0,45)
    f=fondo('cielo_monte',120,260,170,45,1.05)
    X,Z=lomas(40,-4,6,'#7ba67a',21,120); lomas(70,-3,11,'#8fb3bd',22,200)
def S_obj(p): return [o for o in bpy.context.scene.collection.objects if o.name.startswith(p)][-1]
def pino(x,y,z,e,sem=0):
    g=random.Random(sem); m=mat('Pino%d'%(sem%3),['#3f7346','#4c8450','#356540'][sem%3],.9,bump=1,bumpe=12,ruido=.4)
    tubo('TrP',[(x,y,z),(x,y,z+e*.9)],[.05*e,.03*e],mat('TroncoP','#7a5a40',.9),nr=4)
    for k in range(4): r=e*(.30-.062*k); zz=z+e*(.34+.20*k); loft('Pin',[(0,r*.96,r*.96,0),(.05*e,r,r,0),(.33*e,r*.10,r*.10,0)],m,None,14,loc=(x,y,zz),rot=(R(g.uniform(-3,3)),R(g.uniform(-3,3)),g.random()*6))
# ---------- 3. Copán ----------
def desgasta(o,f=.02,tam=.12):
    t=D.textures.new('Des','CLOUDS'); t.noise_scale=tam; t.noise_depth=3; q=o.modifiers.new('d','DISPLACE'); q.texture=t; q.strength=f; q.mid_level=.5; q.texture_coords='GLOBAL'; return o
def estela(x,y,z,e=1,rz=0,sem=0):
    """rey de pie con tocado, inspirada en la Estela M frente a la escalinata"""
    p=vac('Est',(x,y,z)); p.scale=(e,)*3; p.rotation_euler=(0,0,R(rz)); m=mat('PieE','#cdb58a',.95,bump=.9,bumpe=26,ruido=.45); L=[caja('a',(0,.08,1.55),(.62,.44,3.1),m,p,0)]
    f=lambda a,r,rot=(0,0,0): L.append(esfera('b',a,r,m,p,rot,24,16)); t=lambda P,r: L.append(tubo('c',P,r,m,p,nr=20,nu=10)); 
    f((0,-.20,1.98),(.165,.17,.21)); f((0,-.365,1.97),(.035,.05,.055)); f((0,-.34,1.86),(.070,.035,.022))
    for s in(-1,1): 
        f((s*.070,-.335,2.03),(.036,.022,.020)); L.append(toro('d',(s*.245,-.17,1.94),.062,.032,m,p,(R(90),0,0),24,10)); f((s*.10,-.23,.62),(.10,.13,.34)); f((s*.10,-.30,.24),(.10,.16,.10))
        t([(s*.27,-.14,1.62),(s*.30,-.26,1.40),(s*.14,-.36,1.42),(s*.05,-.37,1.50)],[.085,.080,.065,.055])
        for k,zz in enumerate((.45,.85,1.25,1.65,2.25,2.65,2.95)): L.append(toro('e',(s*(.33+.02*(k%2)),-.05,zz),.105,.050,m,p,(R(90),0,R(s*18)),24,10)); f((s*(.36+.02*(k%2)),-.07,zz),(.045,.05,.045))
    f((0,-.24,1.50),(.13,.13,.13)); L.append(caja('g',(0,-.20,1.12),(.56,.26,.13),m,p,0))
    for i in range(5): f((-.20+.10*i,-.33,1.12),(.042,.03,.05))
    L.append(caja('h',(0,-.24,.84),(.17,.16,.46),m,p,0)); f((0,-.33,.92),(.065,.04,.075))
    for zz,w,h in((2.27,.52,.12),(2.46,.40,.16),(2.68,.56,.13),(2.90,.44,.16)): L.append(caja('i',(0,-.15,zz),(w,.34,h),m,p,0))
    f((0,-.32,2.47),(.12,.10,.11)); f((0,-.41,2.45),(.04,.05,.05)); f((0,-.30,2.90),(.10,.09,.09))
    for s in(-1,1): f((s*.05,-.405,2.50),(.024,.02,.024)); f((s*.17,-.28,2.68),(.06,.06,.06))
    o=une(L,'Estela',m,p,.016,2); desgasta(o,.035,.10); caja('BaseE',(0,0,.0),(1.15,.95,.26),mat('PieB','#b7a27c',.95,bump=.8,bumpe=14,ruido=.3),p,.05); return p
def copan():
    gl=rel('Glifos','tex/glifos.png','tex/glifos_h.png',1,(1,1),.95,.05); mu=rel('Muro','tex/muro.png','tex/muro_h.png',.9,(1,1),.95,.06); gb=rel('GlifosB','tex/glifosb.png','tex/glifosb_h.png',1,(1,1),.95,.08); pt=mat('PieT','#c2ab80',.95,bump=.8,bumpe=9,ruido=.35); g=random.Random(2)
    Y0=8.6; N=34; h,d=.30,.235; W=7.2; x0=.5
    for i in range(N):
        y=Y0+i*d; z=i*h; f=i%4; off=g.random(); v=[(x0-W/2,y,z),(x0+W/2,y,z),(x0+W/2,y,z+h),(x0-W/2,y,z+h),(x0+W/2,y+d,z+h),(x0-W/2,y+d,z+h)]; malla('Con',v[:4],[(0,1,2,3)],gl,None,[(off,f/4+.004),(off+1.0,f/4+.004),(off+1.0,f/4+.246),(off,f/4+.246)],False); malla('Hue',[v[3],v[2],v[4],v[5]],[(0,1,2,3)],pt,None,None,False)
    s_=math.atan2(h,d); Lg=N*math.hypot(h,d)
    for s in(-1,1):   # alfardas con relieve
        cx=x0+s*(W/2+.55); o=caja('Alf',(cx,Y0+N*d/2-.05,N*h/2+.22),(1.05,Lg,.50),pt,None,.03,(s_,0,0)); v=[(cx-.525,Y0-.33,.20),(cx+.525,Y0-.33,.20),(cx+.525,Y0-.33+N*d,.20+N*h),(cx-.525,Y0-.33+N*d,.20+N*h)]; n_=V((0,-sn(s_),cs(s_)))*.20; malla('AlfG',[tuple(V(q)+n_) for q in v],[(0,1,2,3)],gb,None,[(0,0),(1,0),(1,2.4),(0,2.4)],False)
        for k in range(8):
            q=(k+.7)/8; zz=.36+N*h*q; yy=Y0-.36+N*d*q; p=vac('Orn',(cx,yy,zz)); p.rotation_euler=(s_-R(90)+R(90),0,0); r=random.Random(k*7+s); L=[caja('o',(0,0,0),(.62,.62,.34),pt,p,0),esfera('o2',(0,-.10,.22),(.20,.26,.16),pt,p),caja('o3',(r.choice((-1,1))*.22,.16,.20),(.20,.34,.20),pt,p,0),tubo('o4',[(-.26,-.30,.12),(-.10,-.42,.20),(.10,-.42,.20),(.26,-.30,.12)],.07,pt,p)]; desgasta(une(L,'OrnM',pt,p,.022,2),.06,.16)
        caja('AlfB',(cx+s*.05,Y0-.55,.45),(1.4,1.2,.95),mu,None,.06,uvk=.5)
        # terrazas a los lados
        for k in range(8): zz=k*1.35; yy=Y0+.6+k*1.02; xa=x0+s*(W/2+1.1); caja('Ter',(xa+s*9,yy+4,zz+.62),(18,8,1.36),mu,None,.04,uvk=.36); [arbusto(xa+s*g.uniform(.4,9),yy+.35,zz+1.32,g.uniform(.14,.34),g) for _ in range(7)]
    for q,ex in((7,1.0),(15,.9),(23,.9)):   # figuras sentadas en el eje
        y=Y0+q*d-.25; z=q*h; p=vac('Fig',(x0,y,z)); m=pt; L=[esfera('a',(0,0,.45),(.36,.30,.42),m,p),esfera('b',(0,-.10,1.0),(.23,.22,.27),m,p),caja('c',(0,-.02,1.36),(.62,.36,.26),m,p,0),caja('c2',(0,-.0,1.60),(.44,.32,.22),m,p,0),esfera('n',(0,-.31,.98),(.05,.06,.08),m,p),tubo('br',[(-.40,-.05,.75),(-.36,-.30,.45),(0,-.36,.50),(.36,-.30,.45),(.40,-.05,.75)],.11,m,p),esfera('p1',(-.26,-.28,.12),(.24,.26,.16),m,p),esfera('p2',(.26,-.28,.12),(.24,.26,.16),m,p),toro('t1',(-.33,-.05,1.02),.10,.05,m,p,(R(90),0,0),20,8),toro('t2',(.33,-.05,1.02),.10,.05,m,p,(R(90),0,0),20,8)]; p.scale=(ex,)*3; desgasta(une(L,'FigM',m,p,.022,2),.05,.14)
    estela(2.15,5.2,.12,1.12,-10); caja('Altar',(-1.5,7.2,.38),(1.7,.9,.75),mu,None,.08,uvk=.5)
    malla('Plaza',[(-60,-12,0),(60,-12,0),(60,60,0),(-60,60,0)],[(0,1,2,3)],mat('Zac','#8fa65a',1,ruido=.35,bumpe=2.2,bump=.6)); malla('Tierr',[(-3.6,-12,.004),(4.6,-12,.004),(4.9,8.4,.004),(-3.6,8.4,.004)],[(0,1,2,3)],mat('TieC','#c8ab7c',1,ruido=.30,bumpe=1.6,bump=.5))
    for i in range(150): a=(-1)**i; x=(-3.6 if a<0 else 4.7)+a*g.uniform(-.25,.5); y=g.uniform(-2,8.4); arbusto(x,y,0,g.uniform(.05,.14),g)
    # lona protectora
    v=[];nu,nv=30,16
    for j in range(nv):
        for i in range(nu): u,q=i/(nu-1),j/(nv-1); v.append((x0-7.5+15*u,4.6+11*q,6.9+6.6*q-.70*sn(math.pi*u)*(1-q*.5)-.25*sn(u*math.pi*5)*(1-q)))
    lo=malla('Lona',v,rejilla(nu,nv,False),mat('Lona','#d9c7a0',.9,ruido=.12,bumpe=2)); lo.visible_shadow=False; lo.modifiers.new('s','SOLIDIFY').thickness=.03
    for s in(-1,1): tubo('Pos',[(x0+s*7.2,5.0,0),(x0+s*7.2,5.0,7.0)],.07,mat('PosL','#8a8f8a',.5,metal=.5),nr=2)
    for i in range(30): x=g.uniform(-34,34); x=x+math.copysign(9,x); arbol(x,g.uniform(16,34),g.uniform(0,3),g.uniform(4.5,8),g.choice(['#3f7a3c','#4d8a3f','#2f6a38','#64963f']),i+200)
    lomas(70,4,16,'#6f9a72',31,260); fondo('cielo_monte',200,320,210,70,1.05)
def arbusto(x,y,z,e,g):
    m=mat('Mata%d'%g.randrange(3),g.choice(['#6f9a45','#5c8a3c','#83a850']),.9)
    for k in range(5): a=g.random()*tau; tubo('Mt',[(x,y,z-.02),(x+.35*e*cs(a),y+.35*e*sn(a),z+.7*e),(x+.9*e*cs(a),y+.9*e*sn(a),z+.95*e)],[.05*e,.13*e,.01*e],m,nr=6,nu=5)
# ---------- 4. Cedeño ----------
def palma(x,y,z,h,inc=(0,0),sem=0,e=1):
    g=random.Random(sem); cx,cy=x+inc[0],y+inc[1]; P=[(x+(cx-x)*q**1.6,y+(cy-y)*q**1.6,z+h*q) for q in np.linspace(0,1,8)]; tubo('Pal',P,[.17*e]+[.12*e]*5+[.10*e,.12*e],mat('TrPal','#8a6d52',.9,bump=.8,bumpe=16,ruido=.3),nr=60,nu=14)
    v=[];F=[]; top=V(P[-1])
    for i in range(17):
        a=i*2.4+g.random()*.4; el=R(g.uniform(-15,62)); L=(2.0+.5*g.random())*e; n=30; d=V((cs(a),sn(a),0)); lado=V((-sn(a),cs(a),0)); pr=None
        for k in range(n):
            q=k/(n-1); c=top+d*(L*q*cs(el)*(1-.10*q))+V((0,0,L*(q*sn(el)-.95*q*q))); w=.030*e*(1-q)+.006; l=.62*e*(sn(math.pi*min(1,.12+.86*q))**.7)
            if k:
                b=len(v); v+=[tuple(pr-lado*w),tuple(pr+lado*w),tuple(c+lado*w),tuple(c-lado*w)]; F.append((b,b+1,b+2,b+3))
                for s in(-1,1): b=len(v); m=(pr+c)/2; t=m+lado*(s*l*.80)+d*(l*.45)+V((0,0,-l*(.45+.25*g.random()))); md=(m*.5+t*.5)+V((0,0,l*.12)); an=d*.030*e; v+=[tuple(m-an),tuple(m+an),tuple(md+an*1.3),tuple(t),tuple(md-an*1.3)]; F.append((b,b+1,b+2,b+3,b+4) if s>0 else (b+4,b+3,b+2,b+1,b))
            pr=c
    malla('Frond',v,F,mat('Fro%d'%(sem%2),['#5f8f3a','#4f8038'][sem%2],.55,ruido=.25,bumpe=3),None,None,False)
    for i in range(5): a=i*1.3; esfera('Coco',(top.x+.16*e*cs(a),top.y+.16*e*sn(a),top.z-.14*e),.115*e,mat('CocoV','#7d8f3a',.6),nu=16,nv=12)
def champa(x,y,w=3.4,l=3.0,rz=0):
    p=vac('Champa',(x,y,0)); p.rotation_euler=(0,0,R(rz)); ma=mat('MadC','#8a6243',.85,bump=.5,bumpe=18,ruido=.25); g=random.Random(5)
    for s in(-1,1):
        for q in(-1,1): tubo('Po',[(s*w/2,q*l/2,-.1),(s*w/2+.03,q*l/2,1.2),(s*w/2,q*l/2,2.35)],[.075,.065,.06],ma,p,nr=12)
        caja('Vg',(s*w/2,0,2.36),(.10,l+.5,.10),ma,p,.02)
    for q in(-1,1): caja('Vh',(0,q*l/2,2.30),(w+.5,.10,.10),ma,p,.02)
    v=[];F=[];col=mat('Palm1','#b8935a',.95,ruido=.35,bumpe=4); A,B_,Zc,Zb=w/2+.55,l/2+.55,3.75,2.20
    def punto(lado,u,t):   # techo a cuatro aguas; t 0 cumbrera 1 orilla
        r=.9; 
        if lado<2: s=1 if lado else -1; return V(((-r+2*r*u)*(1-t)+(-A+2*A*u)*t,s*B_*t,Zc+(Zb-Zc)*t))
        s=1 if lado==3 else -1; return V((s*(r*(1-t)+A*t),(-B_+2*B_*u)*t,Zc+(Zb-Zc)*t))
    for lado in range(4):
        for f in range(7):
            t0=f/7; n=int(26+46*t0)
            for i in range(n):
                u=min(1,max(0,(i+g.random())/n)); a=punto(lado,u,t0); b=punto(lado,min(1,max(0,u+g.uniform(-.02,.02))),t0+.30+.06*g.random()); an=(punto(lado,min(1,u+.01),t0+.1)-punto(lado,max(0,u-.01),t0+.1)); an=an.normalized()*.045 if an.length>1e-6 else V((.045,0,0)); up=V((0,0,.05+.03*g.random())); k=len(v); v+=[tuple(a-an+up),tuple(a+an+up),tuple(b+an*.5+up*.8),tuple(b-an*.5+up*.8)]; F.append((k,k+1,k+2,k+3))
    malla('Techo',v,F,col,p,None,False); [malla('Bajo',[tuple(punto(k,0,0)),tuple(punto(k,1,0)),tuple(punto(k,1,1)),tuple(punto(k,0,1))],[(0,1,2,3)],mat('Palm2','#8f6d40',1),p,None,False) for k in range(4)]
    # hamaca
    v=[];nu,nv=40,12
    for j in range(nv):
        for i in range(nu): q=i/(nu-1); t=(j/(nv-1)*2-1); an=.36*sn(math.pi*q)**.6; v.append((-w/2+.10+(w-.2)*q,-l/2+.15+t*an,1.65-.95*(1-(2*q-1)**2)+.10*t*t*sn(math.pi*q)))
    malla('Ham',v,rejilla(nu,nv,False),mat('Hama','#fff',.9,img='tex/hamaca.png'),p,[(i/(nu-1),j/(nv-1)) for j in range(nv) for i in range(nu)]); return p
def lancha(x,y,z,rz=0,e=1,c=('#1f8f8a','#f6c33a','#d8442e'),nom='LA SUREÑA'):
    p=vac('Lan',(x,y,z)); p.rotation_euler=(R(3),R(-3),R(rz)); p.scale=(e,)*3; N=30; q=np.linspace(0,1,N)
    def sec(t): w=.72*(1-max(0,(t-.45)/.55)**2.2)*(.86+.14*min(1,t/.3)); h=.62+.42*max(0,t-.4)**1.6*1.6; k=.16*max(0,t-.5)**1.5*2; return w,h,k
    def tira(a0,a1,m,off=0):
        v=[]
        for t in q:
            w,h,k=sec(t); 
            for u in np.linspace(a0,a1,8): r=abs(u); z_=k+(h-k)*(r**1.7); X=math.copysign(w*(1-(1-r)**2.2),u) if r else 0; v.append((X*(1+off),-2.4+4.8*t,z_-off*.3))
        return malla('Cas',v,rejilla(8,N,False),m,p)
    for s in(-1,1):
        for (a,b),cc in zip(((0,.62),(.62,.82),(.82,1.0)),c): o=tira(s*a,s*b,mat('Lan'+cc,cc,.5,coat=.3,ruido=.12)); o.modifiers.new('s','SOLIDIFY').thickness=.035
        tubo('Reg',[(s*sec(t)[0]*1.02,-2.4+4.8*t,sec(t)[1]) for t in q],.035,mat('RegL','#fff3d6',.5),p,nr=60,nu=8)
    w,h,k=sec(0); caja('Pop',(0,-2.38,h*.52),(w*1.80,.05,h*.92),mat('Lan'+c[0],c[0]),p,.01)
    for y_ in(-1.4,-.2,.9): caja('Ban',(0,y_,.46),(1.34 if y_<.5 else 1.2,.24,.04),mat('MadL','#c99a63',.7),p,.01)
    return p
def cedeno():
    ar=mat('Arena','#8b7767',.95,ruido=.28,bumpe=2.4,bump=.6); mo=mat('ArenaM','#54484a',.14,ruido=.15,bumpe=2); n=mat('Mar','#4d6f80',.10,bump=.55,bumpe=1.4)
    # la playa baja hacia el mar (y crece = mar adentro)
    v=[];nu,nv=90,60; g=np.random.default_rng(1)
    for j in range(nv):
        for i in range(nu): x=-22+44*i/(nu-1); y=-10+19*j/(nv-1); z=.0-.055*max(0,y-2.2)+.022*sn(x*2.1+sn(y*1.7))*cs(y*2.6)*(y<3.4); v.append((x,y,z))
    malla('Ar',v,rejilla(nu,nv,False),ar)
    ol=lambda x: 4.55+.40*sn(x*.45+1)+.16*sn(x*1.3)
    v=[]; 
    for j in range(14):
        for i in range(160): x=-24+48*i/159; q=j/13; y=ol(x)-1.0+6*q; v.append((x,y,-.055*max(0,y-2.2)+.006))
    malla('Moj',v,rejilla(160,14,False),mo); v=[]
    for j in range(90):
        for i in range(160): x=-24+48*i/159; q=j/89; y=ol(x)+q*q*60; z=-.055*(ol(x)-2.2)+.012+.05*sn(y*1.6+.6*sn(x*.5))*min(1,q*6)+.03*sn(x*1.1+y*.7)*min(1,q*6); v.append((x*(1+q*3),y,z))
    malla('Agua',v,rejilla(160,90,False),n); malla('Agua2',[(-400,60,-.14),(400,60,-.14),(400,300,-.14),(-400,300,-.14)],[(0,1,2,3)],n)
    es=mat('Espuma','#fff4ea',.7,bump=.8,bumpe=22)
    for dy,r in((0,.030),(1.5,.022),(3.6,.045)):
        tubo('Esp',[(x,ol(x)+dy+.12*sn(x*2.3+dy),-.055*(ol(x)-2.2)+.02+.035*(dy>1)) for x in np.linspace(-20,20,120)],[r*(1+.6*sn(i*1.7)*sn(i*.31)) for i in range(120)],es,nr=600,nu=8)
    # islas y volcanes del golfo en el horizonte
    def volcan(x,w,h,c,y=200):
        X=np.linspace(-1,1,80); v=[(x+w*q,y,-.2) for q in X]+[(x+w*q,y,h*(max(0,1-abs(q))**1.55)*(1+.03*sn(q*40))-.2-(h*.05 if abs(q)<.04 else 0)) for q in X]; malla('Vol',v,[(i,i+1,81+i,80+i) for i in range(79)],mat('Vo'+c,c,1,em=.35))
    volcan(-42,40,22,'#7a5a86',210); volcan(40,30,12,'#8b6490',205); volcan(60,30,9,'#7a5a86',200); volcan(-14,14,3,'#6b4f7a',190)
    fondo('cielo_tarde',290,420,280,112,1.0,58)
    champa(2.9,2.4,2.8,2.6,-8); lancha(-2.35,3.3,.02,-32,.90); palma(-4.3,-.4,0,5.4,(1.3,.4),1,1.1); palma(5.6,3.0,0,6.0,(-1.0,.5),2,1.1); palma(-7.5,3.4,-.05,6.4,(1.0,0),3,1.1); palma(8.5,.2,0,6.2,(-.8,0),4,1.1)
    g=random.Random(8)
    for i in range(26): x,y=g.uniform(-3,3),g.uniform(-3.4,3.6); esfera('Conc',(x,y,.012),(.018+.014*g.random(),.014,.010),mat('Con%d'%(i%3),['#f3e2d0','#d9b7a0','#b89a90'][i%3],.5),nu=10,nv=8)
def coco(p=None):
    c=vac('CocoH',(0,0,0),p); loft('Cc',suaviza([(-.085,.030,.030,0),(-.07,.060,.060,0),(-.01,.088,.088,0),(.045,.078,.078,0),(.062,.062,.062,0)],20),mat('CocoVe','#78a03c',.5,ruido=.2,bumpe=18),c,30); cil('Cb',(0,0,.064),.058,.008,mat('CocoB','#fdf8ea',.5),c,bev=.002); cil('Ca',(0,0,.0675),.036,.006,mat('CocoA','#e9f2ec',.05,coat=1),c,bev=.001); tubo('Paj',[(.01,0,.05),(.030,-.01,.15),(.055,-.03,.185)],.0065,mat('Paji','#ef5a3a',.4),c,nr=14)
    v=vac('Som',(-.030,.02,.06),c); v.rotation_euler=(R(-8),R(-22),0); tubo('Pl',[(0,0,0),(0,0,.17)],.003,mat('MadS','#d9b98a',.6),v,nr=2); loft('Sm',[(.13,.075,.075,0),(.165,.004,.004,0)],mat('SomS','#f6c33a',.6),v,16,tapa=False); return c
