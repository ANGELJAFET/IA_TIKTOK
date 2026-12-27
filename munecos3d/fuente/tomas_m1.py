"""M01 a M21"""
from motor_m import *
# ------------------------------------------------ la escuela
@toma('M01')
def _(d):
    calle(); a=abuela(); E=Empuje(a,y=1.0); K=Cam(); hv=hojas_vuelan(14); k=luz_calle((0,0,1),190)
    def an(t):
        E.anda(t,.95); y=E.o.location[1]; vida(a,t,.5); a.cab.rotation_euler=(R(-8),0,R(-6+3*sn(t*1.4))); a.boc(.9,.12*abs(sn(t*4))); tieso(E.h,t,.6*sn(t*16),.8*sn(t*8)); k.location=(-1.8,y-3.,3.1); hv(t); K.va(t/d,((1.25,-3.9,1.52),(.06,1.6,1.10),31),((1.05,-4.75,1.42),(.03,.4,1.05),31),(0,y,1.),4.5,t=t,mano=.008); return .1
    return an
def clase(tela=False,parche_=False,tarde=False,gente_=True):
    aula(tarde); caja('AuX',(0,0,-.12),(9,14,.05),mat('Negro','#1a120c',1.),None,0); P=[(x,y) for y in(-1.7,.25,2.2) for x in(-1.55,0,1.55)]; h=haru(tela); T=[4,None,7,3,0,5,2,1,6]
    for i,(x,y) in enumerate(P):
        pupi_(x,y)
        if i==1: en_pupitre(h,x,y); continue
        if gente_: alumno(munequito(T[i],'ClaMun'),x,y)
    return h
def en_pupitre(h,x,y): h.bu[0].pon([(.03,-.150,.452),(.045,-.230,.435),(.050,-.268,.410),(.052,-.285,.375)],[.036,.046,.050,.048]); sienta(h,.378,0.,.11,.30); h.root.location[:2]=(x,y+.53); manos_h(h,(-.14,-.36,.245),(.14,-.36,.245),ca=(-1,.1,-.3),cb=(1,.1,-.3))
def alumno(m,x,y):
    m.alto=.94; m.root.scale=(.94,)*3; sienta(m,.378,0.,.11,.30); m.root.location[:2]=(x,y+.55); [m.mano(s,(s*.15,-.37*max(1,m.w*.9),.225),(s,.1,-.3)) for s in(-1,1)]
def pupi_(x,y): return pupitre(x,y)
@toma('M02')
def _(d):
    h=clase(gente_=False); K=Cam(); llave((0,-1.2,1.1),60,'#fff0d8',(-1.6,-2.2,1.2),1.2); lapiz=tubo('Lap',[(.24,-1.86,.655),(.40,-1.80,.655)],.011,mat('LapA','#e8b52c',.5),nu=6); caja('Cua',(-.02,-1.80,.645),(.30,.22,.012),mat('LbW','#f6f1e4',.5),None,.002)
    def an(t): tieso(h,t); K.va(t/d,((.22,-3.75,1.38),(0,-1.2,1.08),36),((.12,-3.35,1.34),(0,-1.2,1.10),38),(0,-1.45,1.1),3.2,t=t,mano=.004); return .1
    return an
@toma('M03')
def _(d):
    h=clase(); m=munequito(1,'ProMun'); m.root.location=(-.74,3.42,.012); m.mano(1,(.46,-.10,.58),(1,.2,-.2)); m.mano(-1,(-.36,-.14,.05)); K=Cam(); llave((0,-1.,1.1),110,'#fff0d8',(-1.6,-2.6,1.4),1.6)
    def an(t): u=ss(0,.75*d,t); parpadea(h,t,[d-.42]); K.pon(V((.10,-3.55,1.42)).lerp(V((.55,-5.35,2.05)),u),V((0,-1.0,1.10)).lerp(V((.02,.7,1.02)),u),38-10*u,(0,-1.4,1.1),4.5); return .1
    return an
# ------------------------------------------------ la que cose
def aguja(): return tubo('Agu',[(0,0,-.05),(0,0,.05)],.0045,mat('AcA','#dfe6ea',.2,metal=1.),nu=6,nr=4)
def costurero(x,y,z=.45):
    g=vac('Costu',(x,y,z)); caja('CsT',(0,0,.07),(.34,.24,.14),mad_m('#7a4a30'),g,.012); C=['#c8322a','#3f6f9a','#e8b52c']; [(cil('CsH',(-.09+.09*i,-.02,.175),.030,.07,pinta('HiC%d'%i,C[i],.8,.1,20,.5),g,nu=14),cil('CsK',(-.09+.09*i,-.02,.215),.034,.012,mad_m('#c9a06a'),g,nu=14)) for i in range(3)]; return g
@toma('M04')
def _(d):
    corredor(); a=abuela(); a.root.location=(-.52,-.44,0); sienta(a,.45,0); a.root.location[1]=-.44; m=munequito(3,'SilMun'); m.root.location=(.54,-.30,0); sienta(m,.45,0,.13,.38); m.root.location[1]=-.30; m.root.rotation_euler[2]=R(-14); regazo(m); costurero(-1.32,-.12); ag=aguja(); hi=Tubo('HilA',HIL('#c8322a'),None,18,6); K=Cam(); llave((0,-.4,1.4),210,'#ffe6c4',(-1.7,-2.8,1.2),1.5)
    ojo=[c for c in m.cab.children if c.name.startswith('Bot_')][1]; muestra(ojo,False)
    def an(t):
        vida(a,t); a.root.rotation_euler[2]=R(38); a.cab.rotation_euler=(R(8),0,R(10)); a.mira(.5,-.2); a.boc(.9); a.cejas(.2,-.6); UP(); C=m.tor.matrix_world@V((-.215,-.105,.30)); u=.5-.5*cs(t*4.4); P=C+V((-.05-.13*u,-.15-.09*u,.02+.16*u)); a_mano(a,1,P+V((-.03,.0,-.03)),(.2,-.2,-1.)); a.mano(-1,(-.20,-.38,.10),(-1,.1,-.5)); ag.location=P+V((.035,-.02,.02)); ag.rotation_euler=(C-P).to_track_quat('Z','Y').to_euler(); hi.pon([P+V((.03,-.02,.0)),P.lerp(C,.5)+V((0,-.03,-.05*(1-u))),C],[.0045]*3)
        K.va(t/d,((.16,-4.3,1.62),(-.02,-.2,1.24),34),((.20,-3.6,1.56),(.02,-.2,1.28),35),(.1,-.5,1.3),4.,t=t,mano=.004); return .1
    return an
@toma('M05')
def _(d):
    corredor(patio=False); m=munequito(0,'SilMun'); m.root.location=(.0,-.36,0); sienta(m,.45,0,.13,.38); m.root.location[1]=-.36; regazo(m); K=Cam(); llave((0,-.4,1.6),120,'#ffe6c4',(-1.2,-2.2,.9),1.1); ojo=[c for c in m.cab.children if c.name.startswith('Bot_')][1]; L=V(ojo.location); hi=Tubo('HilA',HIL('#c8322a'),None,14,6); T0=max(.15,palabra('M05','mu')-.02 if any('mu' in p[2].lower() for p in TI['palabras'] if INI['M05']-.01<=p[0]<INI['M05']+d) else d*.4)
    def an(t):
        q=min(1,max(0,(t-T0+.22)/.22)); muestra(ojo,t>T0-.22); ojo.location=L+V((.05*(1-q),-.42*(1-q)**1.5,-.10*(1-q))); b=.10*math.exp(-max(0,t-T0)*9)*sn(max(0,t-T0)*34)*(t>T0); m.cab.rotation_euler=(R(26*b*4),0,0); ojo.rotation_euler[1]=R(200)*(1-q); UP(); C=ojo.matrix_world.translation; w=ss(T0+.12,T0+.4,t)
        hi.o.hide_render=t<T0; hi.pon([C+V((0,-.03,0)),C+V((.10,-.12,.05+.05*w)),C+V((.30+.2*w,-.25,.22+.2*w))],[.0045]*3); K.va(t/d,((.12,-2.35,1.60),(.0,-.4,1.52),40),((.05,-1.95,1.60),(.0,-.4,1.54),41),(0,-.7,1.55),3.5,t=t); return .1
    return an
def con_carta(m): m.mano(1,(.30,-.34,.24),(1,.1,-.4)); m.mano(-1,(-.38,-.08,.05))
def bolsa(g):
    b=pinta('BolC','#7a4a2c',.6,.12,4,.3); loft('BoB',[(-.16,.13,.05,0),(-.14,.15,.06,0),(.06,.15,.06,0),(.08,.14,.05,0)],b,g.tor,24,loc=(-.385,-.02,-.02),rot=(0,0,R(82))); return b
@toma('M06')
def _(d):
    calle(parada_=False,hojas=260); buzon(.62,.55,-10); m=munequito(0,'CarMun'); m.root.location=(-.38,.45,0); m.root.rotation_euler[2]=R(8); con_carta(m); UP(); s=sobre(m.tor,(.30,-.405,.27),(R(74),0,R(-6)),.95); K=Cam(); luz_calle((0,.4,1.1),190); T0=palabra('M06','muñ')-.02; P=bocanada((-.38,.35,.35),[T0],10,'#e9dcc0',.13,3,.7,.2); hv=hojas_vuelan(8)
    def an(t): aparece(m.root,t,T0,m.alto); P(t); hv(t); z=ss(T0-.02,T0+.12,t); K.va(t/d,((.30,-3.5,1.32),(.08,.5,1.08),33),((.22,-3.3,1.32),(.05,.5,1.08),33),(0,.4,1.1),4.5,t=t,mano=.004); K.c.lens+=4*z; return .1
    return an
def yatai(x,y,rz=0):
    """puesto de fideos: mesa, techito y cortina roja"""
    g=vac('Yat',(x,y,0)); g.rotation_euler[2]=R(rz); m=mad_m('#8a5f3e'); L=Lote(); [L.caja((a*.95,b*.42,1.12),(.08,.08,2.24)) for a in(-1,1) for b in(-1,1)]; L.caja((0,-.1,.78),(2.05,.90,.06)); [L.caja((0,-.44+.02*0,.10+.17*i),(1.86,.03,.16)) for i in range(4)]; L.caja((0,-.42,2.20),(2.1,.07,.09)); L.sale('YaM',m,.006).parent=g; caja('YaT',(0,-.05,2.32),(2.5,1.5,.06),mad_m('#5b4030'),g,.01,(R(6),0,0)); r=pinta('Noren','#c8322a',.9,.10,4,.4)
    for i in range(5):
        v=[];K=8;J=6; [v.append((-.19+.38*q/(K-1),-.47+.012*sn(q*1.6+i),2.15-.42*j/(J-1))) for j in range(J) for q in range(K)]; o=malla('YaC',v,rejilla(K,J,False),r,g,None,True,(-.80+.40*i,0,0)); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.008; cil('YaD',(-.80+.40*i,-.492,1.96),.085,.004,mat('LbW','#f6f1e4',.5),g,rot=(R(90),0,0),nu=24)
    for x_ in(-.62,.62): cu=mat('Bowl','#2f5a8a',.25,coat=.8); loft('YaB',[(0,.06,.06,0),(.02,.07,.07,0),(.07,.125,.125,0),(.12,.15,.15,0),(.11,.14,.14,0),(.06,.11,.11,0)],cu,g,26,tapa=False,loc=(x_,-.30,.81)); superel('YaF',(x_,-.30,.885),(.125,.125,.030),pinta('Fideo','#f1dca0',.6,.12,20,1.),g,2.2)
    esfera('YaL',(1.12,-.45,1.72),(.14,.14,.19),mat('Farol_r','#e8452f',.7,em=.7),g); [cil('YaK',(1.12,-.45,z),.07,.03,mat('LbN','#222',.6),g,nu=16) for z in(1.53,1.91)]; return g
@toma('M07')
def _(d):
    calle(parada_=False,hojas=260); yatai(.05,.9,4); punto((.05,-.35,1.15),16,'#ffe6c4',.25); m=munequito(1,'FidMun'); m.root.location=(.08,1.56,0); m.root.rotation_euler[2]=R(4); m.mano(1,(.30,-.40,.46),(1,.1,-.4)); m.mano(-1,(-.30,-.40,.46),(-1,.1,-.4)); K=Cam(); luz_calle((0,.4,1.2),200); T0=palabra('M07','muñ')-.02; P=bocanada((.08,.9,.95),[T0],9,'#e9dcc0',.13,3,.7,.2); va=[bocanada((x,.60,.98),np.arange(-1,d,.42),2,'#f4f1ea',.07,5,.12,.42) for x in(-.60,.64)]
    def an(t): aparece(m.root,t,T0,m.alto*1.10); P(t); [q(t) for q in va]; z=ss(T0-.02,T0+.12,t); K.va(t/d,((-.34,-3.4,1.52),(.05,.8,1.28),33),((-.26,-3.2,1.52),(.05,.8,1.28),33),(0,.6,1.2),4.5,t=t,mano=.004); K.c.lens+=4*z; return .1
    return an
CASAS=((-5.0,6.6,62,4.4,3.2),(5.9,8.6,-58,4.4,3.2),(-6.6,15.6,40,4.4,3.2),(7.8,17.4,-46,4.4,3.2),(-5.6,23.0,24,4.4,3.2),(4.2,26,-16,4.2,3.0))
def en_casa(x,y,m=.95):
    for a,b,rz,w,d in CASAS:
        c,s=cs(R(rz)),sn(R(rz)); p,q=(x-a)*c+(y-b)*s,-(x-a)*s+(y-b)*c
        if abs(p)<w/2+m and abs(q)<d/2+m: return True
    return False
def gentio(sem=5,n=64,y0=1.6,x0=1.95,par=False):
    r=random.Random(sem); L=[]; y=y0
    while len(L)<n:
        for s in(-1,1):
            q=(r.choice((0,1,2,3,5,6)),s*r.uniform(x0,x0+.3),y+r.uniform(-.12,.12),-s*r.uniform(38,80))
            if en_casa(q[1],q[2]) or (par and s>0 and q[2]<3.6) or (s<0 and any(math.hypot(q[1]-a,q[2]-b)<.55 for a,b in((-1.95,4.2),(-2.,13.2),(-2.1,24)))): continue
            L.append(q)
        y+=r.uniform(1.45,1.75)
        if y>58: break
    return L
@toma('M08')
def _(d):
    calle(parada_=False,jiz=False,cedros=200); multitud(gentio(5,58,2.5,2.1)); fila([(2,-.90,.7,12),(3,.85,1.1,-12),(4,1.78,.0,-24),(7,-1.95,-.25,22)]); K=Cam(); luz_calle((0,.6,1.2),230); hv=hojas_vuelan(18,((-3,3),(-2,5),(0,4.5)))
    def an(t): hv(t); u=ss(0,1,t/d*.9+.05); K.pon(V((.15,-4.2,1.15)).lerp(V((.25,-6.0,4.6)),u),V((0,2.5,1.25)).lerp(V((0,8.5,1.35)),u),29,(0,2.+4*u,1.),7); return .1
    return an
@toma('M09')
def _(d):
    calle(jiz=False); P=parada_sent([(6,-.86),(5,.82)]); h=haru(); en_banca(h,0.); K=Cam(); llave((2.2,1.2,1.1),190,'#ffe2bc',(-3.,-1.6,1.4),1.6)
    def an(t): tieso(h,t); parpadea(h,t,[d-.45]); K.va(t/d,((-2.4,.72,1.30),(3.,1.22,1.24),31),((-2.0,.80,1.26),(3.,1.22,1.24),33),(2.4,1.2,1.1),4.,t=t,mano=.004); return .1
    return an
def en_banca(g,yy,k=0):
    """sentado en la banca de la parada (abre hacia -X)"""
    g.root.rotation_euler[2]=R(-90); sienta(g,.55,0.,.12,.36,.40); g.root.location[:2]=(2.93,1.2+yy)
def parada_sent(L):
    O=[]
    for k,yy in L: m=munequito(k,'BanMun'); en_banca(m,yy); regazo(m); O.append(m)
    return O
# ------------------------------------------------ cómo lo cuida
def peine(p=None):
    g=vac('Peine',(0,0,0),p); m=mad_m('#c08548'); caja('PeA',(0,0,.03),(.17,.016,.045),m,g,.006); [caja('PeD',(-.075+.0125*i,0,-.012),(.006,.010,.055),m,g,0) for i in range(13)]; return g
@toma('M10')
def _(d):
    corredor(); h=haru(); h.root.location=(0,-.36,0); sienta(h,.45,0.,.12,.38); h.root.location[1]=-.34; manos_h(h); a=abuela(); pe=peine(); K=Cam(); llave((-.1,-.4,1.5),210,'#ffe6c4',(-1.7,-2.8,1.2),1.5); T1=palabra('M10','amarra')-.08
    def an(t):
        u=ss(T1-.12,T1+.16,t); pon(a,-.62-.16*u,.30-.08*u,.45,36+10*u,(12+4*u,0,6+5*sn(t*2)*(1-u)),(.4,-.6),(.3,-.7),(1.,.0)); vida(a,t); a.tor.rotation_euler=(R(5+3*u),R(3),0); UP(); z=h.root.location[2]+.92*.87; w=.5-.5*cs(t*9.5); Pc=V((-.17+.05*w,-.20-.20*w,z+.865-.045*w)); pe.location=Pc+V((-.3*u,.1*u,.1*u)); pe.rotation_euler=(R(5+38*w),0,R(-24)); muestra(pe,u<.5); s_=.02*sn(t*22)*u
        a_mano(a,1,(Pc+V((-.035,.055,.105))).lerp(V((-.36+s_,-.14,z+.04)),u)+V((-.32,.26,.10))*sn(math.pi*u),(-.6,.6,.9-.9*u)); a_mano(a,-1,V((-.66,-.34,z+.02)).lerp(V((-.16-s_,-.80,z-.03)),u),(-.8,-1.,-.6)); tieso(h,t,1.2*sn(t*9.5)*(1-u),1.5*sn(t*22)*u*(t<d-.2)); K.va(t/d,((.34,-3.9,1.84),(-.26,-.1,1.58),35),((.26,-3.4,1.76),(-.26,-.1,1.55),35),(0,-.5,1.5),4.,t=t,mano=.004); return .1
    return an
def tendedero(x0,x1,y,z=1.95,mojada=1.):
    [cil('TeP',(x,y,z/2+.05),.035,z+.1,mad_m('#7a5a40'),None,nu=12) for x in(x0,x1)]; tubo('TeC',[(x0,y,z),((x0+x1)/2,y,z-.10),(x1,y,z)],.008,mat('Hilo','#c9a46a',.8),nu=6); ms=[pinta('T_b','#fbf3e2',.9),tela('T_f','flores.png',(2,2)),tela('T_r','rayas2.png',(1,2)),pinta('T_a','#7fa3b8',.9)]; O=[]
    for i,m in enumerate(ms):
        x=x0+(x1-x0)*(i+.7)/(len(ms)+.4); v=[];K=10;J=9; [v.append((-.24+.48*q/(K-1),.03*sn(q*.9+i)*(j/J),-.70*j/(J-1))) for j in range(J) for q in range(K)]; o=malla('TeT',v,rejilla(K,J,False),m,None,[(q[0]*2+.5,q[2]*2) for q in v],True,(x,y,z-.09)); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.012; O.append(o)
    return O
@toma('M11')
def _(d):
    corredor(lluvia=True,caquis=True); To=tendedero(-2.1,2.1,-1.35); h=haru(); a=abuela(); K=Cam(); ll=lluvia_(620,((-3.2,3.2),(-5.5,-.9),(0,5))); llave((0,-2.6,1.2),170,'#eaf2f6',(-1.2,-3.,2.),1.8); [charco_(x,y,e) for x,y,e in((-.8,-2.9,.5),(1.2,-2.4,.4),(.2,-3.7,.6))]
    def an(t):
        x=1.35-.80*t; ll(t); a.root.location=(x,-2.55,0); a.root.rotation_euler[2]=R(-90); camina(a,t,4.6,.24,.15,manos=False,inc=16); a.cab.rotation_euler=(R(-14),0,R(38)); a.cejas(.9,-.7); a.boc(-.2,.7,.07); a.parp(0); UP(); T=a.tor.matrix_world
        # Haru bajo el brazo, acostado y tieso, mirando a la cámara
        M=T@Matrix.Translation(V((.66,.44,.24)))@Euler((R(82),0,R(-6)),'XYZ').to_matrix().to_4x4()@Matrix.Rotation(R(72),4,'Z'); h.root.matrix_world=M; h.root.scale=(.92*1.0,)*3
        q=T.inverted()@(h.root.matrix_world@V((0,0,.55))); a.mano(1,(.52,-.34,-.04),(1,.1,.5)); a.mano(-1,(-.46,-.12+.03*sn(t*14),.66),(-1,.2,.2)); manos_h(h)
        for i,o in enumerate(To): o.rotation_euler=(R(10*sn(t*5+i)),0,R(4*sn(t*3+i)))
        K.va(t/d,((1.05,-6.4,1.35),(1.15,-2.3,1.08),31),((-1.05,-6.2,1.30),(-1.15,-2.3,1.08),32),(x,-2.6,1.),6,t=t,mano=.012); return .1
    return an
def charco_(x,y,e): 
    r=random.Random(int(x*50+y*9)); K=26; v=[(x,y,.004)]+[(x+e*(1+.18*sn(3*q+x*4)+.10*sn(5*q))*cs(q)*1.3,y+e*(1+.18*sn(2*q+y))*sn(q)*.55,.004) for q in np.linspace(0,tau,K,endpoint=False)]; malla('Charc',v,[(0,1+i,1+(i+1)%K) for i in range(K)],mat('Agua_','#5d625c',.04,coat=1),None,None,False)
def abrazo_banca(h,a,t,u=1.):
    """la abuela, sentada a su lado, lo aprieta contra ella"""
@toma('M12')
def _(d):
    corredor(); h=haru(); a=abuela(); K=Cam(); llave((0,-.4,1.5),210,'#ffe6c4',(-1.7,-2.8,1.2),1.5); f=voz('M12')[-1][1]; T0=palabra('M12','cruje')
    def an(t):
        b=.6*pul(t,T0,T0+.35,.10)+1.*pul(t,f+.05,f+.40,.08); sienta(h,.45,0.,.12,.38); h.root.location[:2]=(.36,-.34); h.root.rotation_euler=(0,R(-.8*b),R(-4)); manos_h(h); sienta(a,.45,0.,.13,.38); a.root.location[:2]=(-.53,-.32); a.root.rotation_euler=(0,0,R(14)); vida(a,t); a.tor.rotation_euler=(0,R(1.5+1.*b),0); a.cab.rotation_euler=(R(4),R(3),R(4)); a.parp(1); a.boc(1.1,0,.085); a.cejas(.3,-.8); UP(); M=h.tor.matrix_world
        a_mano(a,1,M@V((.0,.33,.18)),(.2,1.,-.2)); a_mano(a,-1,M@V((-.03,-.505+.015*b,.33)),(-.5,-1.,.4)); K.va(t/d,((.02,-3.1,1.50),(-.10,-.2,1.32),36),((.06,-2.75,1.48),(-.09,-.2,1.34),36.5),(.2,-.6,1.35),3.6,t=t,mano=.003); return .1
    return an
@toma('M13')
def _(d):
    corredor(patio=False); h=haru(); h.root.location=(0,-.36,0); sienta(h,.45,0.,.12,.38); h.root.location[1]=-.34; manos_h(h); h.boc(.12); K=Cam(); llave((0,-.4,1.5),130,'#ffe6c4',(-1.2,-2.2,.9),1.1)
    def an(t): parpadea(h,t,[d-.40]); K.va(t/d,((.03,-1.95,1.42),(0,-.4,1.36),43),((.02,-1.72,1.41),(0,-.4,1.37),44),(0,-.65,1.4),3.2,t=t); return .1
    return an
# ------------------------------------------------ don Goro
def lapiz(): return tubo('Lap',[(0,0,-.07),(0,0,.06),(0,0,.085)],[.011,.011,.002],mat('LapA','#e8b52c',.5),nu=7)
def con_libreta(g,li,la,t,raya=0.):
    """libreta en la izquierda de él, lápiz en la derecha"""
    UP(); T=g.tor.matrix_world; P=T@V((-.20,-.53,.20)); g.mano(-1,(-.36,-.44,.10),(-1,.0,-.4)); li.matrix_world=T@Matrix.Translation(V((-.17,-.56,.20)))@Euler((R(-38),0,R(-16))).to_matrix().to_4x4(); w=raya; q=(.02+.05*sn(t*17)*w,-.60-.01*w,.31+.012*sn(t*31)*w); g.mano(1,(q[0]+.10,q[1]+.075,q[2]-.01),(1,.0,-.4)); la.matrix_world=T@Matrix.Translation(V((q[0]+.045,q[1]-.01,q[2]+.035)))@Euler((R(35),R(145),0)).to_matrix().to_4x4()
@toma('M14')
def _(d):
    calle(parada_=False,jiz=False); fila([(1,.66,1.00,-8),(2,1.70,1.30,-12),(3,2.80,1.80,-16),(7,3.80,2.4,-20)]); multitud(gentio(8,24,3.9)); g=goro(); li,la=libreta(),lapiz(); K=Cam(); luz_calle((-.2,.2,1.2),220); hv=hojas_vuelan(10)
    def an(t):
        hv(t); u=.5-.5*cs(t*3.4); pon(g,-.62,.35,0,20,(6-8*u,0,-14+30*u),(.4-.5*u,-.5+.4*u),(-.3,1.),(-.8,0)); vida(g,t,.4); con_libreta(g,li,la,t,1-u); K.va(t/d,((-.25,-4.7,1.55),(.14,.8,1.24),32),((-.05,-4.35,1.52),(.20,.8,1.24),32),(-.3,.4,1.4),5,t=t,mano=.005); return .1
    return an
def bodega(abre=1.):
    """pared de tabla con una puerta corrediza; adentro, muñecos amontonados"""
    m='#6f523b'; L=Lote(); [L.caja((x,1.6,1.5),(.235,.06,3.0)) for x in np.arange(-3.6,3.7,.245) if abs(x)>1.0]; [L.caja((x,1.6,2.62),(.235,.06,.8)) for x in np.arange(-.98,1.,.245)]; L.caja((-1.03,1.55,1.12),(.12,.14,2.24)); L.caja((1.03,1.55,1.12),(.12,.14,2.24)); L.caja((.6,1.52,2.27),(4.4,.10,.13)); L.sale('BdP',mad_m(m),.004); caja('BdI',(0,3.7,1.4),(3,.05,3),mad_m('#3a2a20'),None,0); [caja('BdI',(s*1.45,2.65,1.4),(.05,2.1,3),mad_m('#3a2a20'),None,0) for s in(-1,1)]; caja('BdI',(0,2.65,.0),(3,2.1,.05),mad_m('#4a3628'),None,0); caja('BdI',(0,2.65,2.9),(3,2.1,.05),mad_m('#3a2a20'),None,0)
    q=vac('BdT',(0,1.60,3.05)); tejas('BdJ',7.4,1.3,teja_m(),q,(0,-.05,.05),(R(26),0,0),.21,.27,3); pu=vac('BdD',(0,0,0)); K=Lote(); [K.caja((-.98+.245*i+.12,1.46,1.10),(.235,.045,2.16)) for i in range(8)]; [K.caja((0,1.425,z),(1.98,.03,.12)) for z in(.35,1.85)]; o=K.sale('BdH',mad_m('#8a6446'),.004); o.parent=pu; tubo('BdA',[(.78,1.42,1.0),(.78,1.36,1.03),(.78,1.36,1.22),(.78,1.42,1.25)],.014,mat('FieC','#5b6166',.45,metal=.8),pu,nu=8); return pu
@toma('M15')
def _(d):
    cielo_m(); fondo_m(cedros=60); calle_m_(casas=False,pasto=False,hojas=200); pu=bodega(); g=goro(); f=voz('M15')[-1][1]; T0=f-.05
    A=[(6,-.80,2.20,8,.03),(1,.02,2.28,-3,.03),(3,.83,2.16,-10,.03),(4,-.44,3.05,3,.65),(7,.46,3.08,-6,.65)]; [caja('Caj_',(x*1.4,3.12,.33),(.58,.46,.60),mad_m('#6b4a34'),None,.01) for x in(-.32,.34)]
    for k,x,y,rz,z in A: m=munequito(k,'BodMun'); regazo(m,-.31,.05); m.root.location=(x,y,z); m.root.rotation_euler[2]=R(rz); m.alto=.84; m.root.scale=(.84,)*3
    K=Cam(); llave((0,1.,1.2),240,'#ffe2bc',(-1.4,-3.4,1.4),1.6); punto((0,1.9,2.4),26,'#ffdca8',.2); P=bocanada((-.95,1.35,.1),[T0+.17],9,'#cbb892',.12,3,.5,.3)
    def an(t):
        u=ss(T0-.05,T0+.17,t)**1.0; pu.location[0]=2.02*(1-u); v=hb('M15',t,'goro'); k=.02*math.exp(-max(0,t-T0-.17)*8)*sn((t-T0-.17)*50)*(t>T0+.17); x=1.42-.62*u if False else 1.30; pon(g,1.52-.80*u,.62,0,10,(-4+3*sn(t*9)*v,0,14-22*u),(.0,.1),(-.4,1.3),(-.5,.2+1.0*v,.085)); vida(g,t,.4); UP(); g.mano(-1,(-.55,-.10,.06),(-1,.2,-.3)); a_mano(g,1,(pu.location[0]+.84 if False else g.root.location[0]+.62,.98,1.10),(1,.3,-.4)); g.mano(-1,(-.50,-.36,.62) if v>0 or t<f else (-.52,-.10,.06),(-1,.0,-.2)); P(t); K.va(t/d,((.42,-4.5,1.50),(.46,1.3,1.30),31),((.10,-3.7,1.50),(.18,1.3,1.30),31),(.3,1.,1.3),6,t=t,mano=.004); K.o.location[2]+=k; return .1
    return an
# ------------------------------------------------ el bus
def abrazados(m,a,x,y,w=1.,rz=0):
    """abrazo de lado: el hombre a la izquierda mirando a +X y la abuela a la derecha mirando a -X"""
    c,s=cs(R(rz)),sn(R(rz)); f=lambda p,q:(x+p*c-q*s,y+p*s+q*c); m.root.location=(*f(-.60,.10),0); m.root.rotation_euler[2]=R(74+rz); a.root.location=(*f(.60,-.10),0); a.root.rotation_euler[2]=R(-74+rz); m.tor.rotation_euler=(R(8),0,0); m.cab.rotation_euler=(R(12),R(-6),R(-26)); a.tor.rotation_euler=(R(6),0,0); a.cab.rotation_euler=(R(-10),R(-6),R(26)); m.boc(.9); a.boc(1.2); m.cejas(.5,-.9); a.cejas(.5,-.9); UP(); X=m.tor.matrix_world; Y=a.tor.matrix_world
    a_mano(m,-1,Y@V((.42,-.10,.49)),(-1,-.6,.6)); a_mano(m,1,Y@V((-.42,-.06,.49)),(1,.4,.6)); a_mano(a,1,X@V((-.40,-.24,-.02)),(1,-.2,-1.)); a_mano(a,-1,X@V((.38,-.18,-.02)),(-1,.3,-1.))
def cuadro(tarde=0.,**k):
    """la calle del reencuentro"""
    calle(tarde,**k)
@toma('M16')
def _(d):
    cuadro(hojas=500); multitud(gentio(11,16,2.4,2.3,True)); B=bus(0,30); K=Cam(); luz_calle((0,2,1.),150); hv=hojas_vuelan(14,((-2,2),(-2,6),(0,3)))
    def an(t): y=17.-12.2*ss(-.15,1.20,t/d); B.o.location=(.04*sn(t*7),y,.012*sn(t*15)); B.o.rotation_euler=(0,R(.5*sn(t*6)),0); hv(t); K.va(t/d,((-.75,-3.2,.62),(.12,8,1.45),29),((-.70,-3.0,.66),(.10,6,1.42),29),(0,y,1.3),6,t=t,mano=.008); return .1
    return an
@toma('M17')
def _(d):
    cuadro(hojas=500,parada_=False); B=bus(0,.55); B.puerta.rotation_euler[2]=R(-88) if False else 0; muestra(B.puerta,False); m=hombre(); ma=maleta(); K=Cam(); llave((1.6,.8,.7),150,'#ffe2bc',(1.6,-3.2,1.6),1.4)
    def an(t):
        u=ss(.12,.62,t); w=ss(.55,1.05,t); x=1.52+.10*u+.42*w; z=.36*(1-u); m.root.location=(x,1.21,z); m.root.rotation_euler[2]=R(80-20*w); e=m.alto; m.tor.rotation_euler=(R(8*(1-w)),0,0); m.pie(-1,(-.13,-.05-.10*(1-w)*u,0)); m.pie(1,(.13,-.18*u*(1-w)+.12*(1-u)*0,.10*sn(math.pi*w))); vida(m,t); m.mano(-1,(-.38,-.04,-.05)); m.mano(1,(.40,.0,-.10)); UP(); H=m.tor.matrix_world@V((.40,.0,-.16)); ma.location=H-V((0,0,.33)); ma.rotation_euler[2]=m.root.rotation_euler[2]; K.va(t/d,((2.35,-2.95,.55),(1.30,1.1,.86),32),((2.40,-2.75,.70),(1.42,1.1,1.12),31),(1.4,1.1,.6),4.5,t=t,mano=.004); return .1
    return an
CEJ=(-.150,.465)
@toma('M18')
def _(d):
    cuadro(hojas=200,cedros=110); m=hombre(); m.root.location=(1.,3.,0); K=Cam(); llave((1.,2.6,1.9),70,'#ffe2bc',(-1.,-1.8,.7),.8)
    def an(t): vida(m,t+.4); m.mira(.2,0); UP(); P=m.cab.matrix_world@V((CEJ[0]+.03,-.31,CEJ[1]-.075)); m.cab.rotation_euler=(R(3),0,R(-6+4*t/d)); K.va(t/d,(P+V((-.02,-1.05,.02)),P,50),(P+V((-.02,-.80,.01)),P+V((0,0,.02)),52),P,3.5); return .1
    return an
@toma('M19')
def _(d):
    cuadro(hojas=200,cedros=110); E=Empuje(None,y=0); h=E.h; K=Cam(); llave((0,-.1,1.2),70,'#ffe2bc',(-1.,-1.8,.7),.8)
    def an(t): UP(); P=h.cab.matrix_world@V((CEJ[0]+.03,-.31,CEJ[1]-.075)); parpadea(h,t,[d-.42]); K.va(t/d,(P+V((-.02,-.72,.01)),P,50),(P+V((-.02,-.62,.0)),P+V((0,0,.01)),49),P,3.5); return .1
    return an
@toma('M20')
def _(d):
    cuadro(); a=abuela(); C=canasta(None,(0,0,0),7); K=Cam(); luz_calle((0,.3,1.2),190); f=voz('M20'); T0=palabra('M20','cayó')-.05; q0=f[1][0]; r=random.Random(4); V_=[(r.uniform(-.9,.9),r.uniform(-1.3,.1),r.uniform(.9,1.6)) for _ in C.c]; L0=[V(c.location) for c in C.c]
    def an(t):
        v=hb('M20',t,'abuela'); s=ss(T0-.10,T0+.12,t); k=ss(q0-.15,q0+.1,t); pon(a,0,.25,0,0,(2-6*k,0,3*sn(t*2)),(0,.15),(.4+.9*s,-.7-.3*k),(.3-.5*s,.35*s*(1-k)+(.5+.9*v)*k,.07)); vida(a,t); a.cejas(.4+.9*s,-.7-.3*k); UP(); H=a.tor.matrix_world@V((0,-.60,.10)); g=9.8*.62; q=max(0,t-T0); z0=H.z-.44; tc=(2*z0/g)**.5; z=max(0,z0-.5*g*q*q); bo=.10*abs(sn(max(0,q-tc)*11))*math.exp(-max(0,q-tc)*7)*(q>tc); C.o.location=(H.x,H.y,z+bo); w=ss(tc-.02,tc+.25,q); C.o.rotation_euler=(R(0),R(0),R(10*w))
        for c,vv,l in zip(C.c,V_,L0):
            p=max(0,q-tc-.02); 
            if p<=0: c.location=l; continue
            x=1-math.exp(-p*2.2); zz=max(-z-bo+.05,l.z+vv[2]*p-.5*g*p*p); c.location=(l.x+math.copysign(.25,l.x or 1)*min(1,p*5)+vv[0]*x*.8,l.y+vv[1]*x*.8-.28*min(1,p*5),zz); c.rotation_euler=(p*7*vv[1],p*7*vv[0],0)
        g1=V((.30,-.50,.22)); 
        for s_ in(-1,1): a.mano(s_,V((s_*.07,-.58,.12)).lerp(V((s_*.20,-.40,.40)),s).lerp(V((s_*.24,-.42,.52)),k),(s_,.0,-.5))
        K.va(t/d,((.10,-4.1,1.10),(0,.2,.88),32),((.05,-3.1,1.42),(0,.2,1.22),35),(0,.0,1.),4.5,t=t,mano=.004); return .1
    return an
@toma('M21')
def _(d):
    cuadro(); E=Empuje(None,x=-.34,y=-.9); h=E.h; m=hombre(); a=abuela(); bus(-.1,8.4,luces=True); K=Cam(); luz_calle((-.4,-.8,1.),120); luz_calle((.8,3.6,1.3),190); ma=maleta(None,(-.55,4.4,.225))
    def an(t):
        T=1.15; u=min(1,t/T); w=ss(T-.10,T+.22,t); abrazados(m,a,.72,3.7,1.,0); fin_=(V(a.root.location),a.root.rotation_euler[2]); A=V((.62,1.0,0)); B=V((1.20,3.10,0)); vida(m,t,1); vida(a,t); m.parp(w); a.parp(w)
        if t<T: p=A.lerp(B,u); a.root.location=p; a.root.rotation_euler=(0,0,math.atan2(B.x-A.x,-(B.y-A.y))); camina(a,t,4.4,.22,.12,inc=8); [a.mano(s,(s*.40,-.22,.34+.03*sn(t*12))) for s in(-1,1)]; m.tor.rotation_euler=(R(4),0,0); m.cab.rotation_euler=(R(10),0,R(-40)); m.root.rotation_euler[2]=R(40); m.boc(.8,.4); m.cejas(.8,-.8); [m.mano(s,(s*.42,-.24,.30)) for s in(-1,1)]
        else:
            [a.pie(s,(s*.12,0,0)) for s in(-1,1)]; a.cad.location[2]=.40
            if w<1: a.root.location=B.lerp(fin_[0],w); r0=math.atan2(B.x-A.x,-(B.y-A.y)); r1=fin_[1]; r1+=round((r0-r1)/tau)*tau; a.root.rotation_euler[2]=r0+(r1-r0)*w; m.root.rotation_euler[2]=R(40+34*w); m.tor.rotation_euler=(R(4+4*w),0,0); UP(); X=m.tor.matrix_world; Y=a.tor.matrix_world; k_=ss(.6,1,w); [g_.mano(s,(s*(.46-.0*k_),-.26,.32)) for g_ in(m,a) for s in(-1,1)]
        k=ss(1.0,1.55,t); foc=V((.8,3.4,1.3)).lerp(V((-.34,-1.05,1.05)),k); tieso(h,t); K.va(t/d,((.34,-3.9,1.42),(.20,2.,1.18),32),((.18,-3.6,1.36),(.12,2.,1.14),33),foc,1.7,t=t,mano=.004); return .1
    return an