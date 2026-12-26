from types import SimpleNamespace as SN
EXG=-.08; puente_real(RAP); cielo(30,140,.13,.6,1.0,2.2,4.6,'#ffdcb0')
JP=(-1.62,-1.55,1.588); AP=(-.68,-1.78,0); SUV=((288,.78,.5,.8),(246,.72,-.5,.8),(68,.72,.5,.8),(106,.72,-.5,.8))
def cuelgas(P,T): pass
def chepe_fondo(T): C=CHEPE(); C.pon(T+5,(.70,5.2,0,-8),cab=(6,0,-4),mira=(-4,0),lid=(-8,5,0),ceja=(0,6),boca=(0,-.2,0,0),R_=ATRAS(-1),L_=ATRAS(1))
@toma('S15')
def _():
    A,P=ANGEL(),PULPO()
    def g(T,t,f):
        q=T*tau*2.35; y=4.2-3.3*t; A.pon(T,(.28,y,0,0),lean=(13,3*sn(q),6*sn(q)),sube=-.05+.045*abs(sn(q+.6)),cab=(-8,0,5*sn(q)),mira=tuple(kf(t,(0,(0,0)),(.55,(-20,0),.1),(.85,(0,0),.1))),ceja=(.016,-12),lid=(14,-6,0),boca=(max(.35,abre('angel',f)),-.5,.1,0),R_=braceo(q,-1,1.15),L_=braceo(q,1,1.15),pies=corre(q,.34,.25))
        h=abs(sn(q*.5)); k=ss(0,.5,h); P.pon((-.62,y+.15,.02+.34*h,6),lean=(-6+10*(1-h),4*sn(q*.5),0),mira=(8,3),ceja=(.018,-12),lid=(12,-6,0),boca=(.55,-.2,.2,0),brazos=((1,B_ALTO(T,1,1),(1,0,0),.056,.013),(-1,B_ALTO(T+.3,1,1)*np.array([-1,1,1]),(1,0,0),.056,.013)),suelo=tuple((a,1-.32*k,g_,1) for a,_,g_,_ in((8,1,.4,1),(52,1,-.6,1),(128,1,.6,1),(172,1,-.4,1),(318,.92,.8,1),(222,.92,-.8,1))),alto=-.10*k); estira(P,.16*h-.08*(1-h))
        luces((0,y,1.2),-35,36,d=2.4); CK(t,(0,1,(.10,y-3.0,.72),(-.10,y,1.02),35,5.6),(0,1.1,(.05,y-2.65,.80),(-.10,y,1.05),35,5.6),mano=3,sh=.4)
    return g
@toma('S16')
def _():
    def g(T,t,f):
        CK(t,(0,1,(.10,1.4-2.6*t,1.52),(-.9+1.2*t,9,1.35),30,8),(0,.6,(.06,1.4-2.6*t,1.50),(.35,9,1.55),30,8),mano=3,sh=1.2,rol=3*sn(t*9))
    return g
@toma('S17','S17b')
def _():
    A,C=ANGEL(),CHEPE(); b=TID=='S17b'
    def g(T,t,f):
        C.pon(T,(-.55,-.95,0,176),cab=(4,0,0),R_=P_((-.10,-.25,.10),(.9,-.3,.2),(0,1,0),'suelta',(-1,.5,-.2)),L_=P_((.10,-.25,.10),(-.9,-.3,.2),(0,1,0),'suelta',(1,.5,-.2)))
        if not b:
            u=ss(0,.34,t); q=T*tau*2.3; y=1.55-1.05*u; v=ss(.25,.45,t); A.pon(T,(.42,y,0,-20),lean=(12-24*ss(.16,.4,t)+6*v,0,4*sn(q)*(1-v)),sube=-.05,cab=(4,0,4),mira=(-6,2),ceja=(.026,-12),lid=(22,-8,0),boca=(.55*v+.1,-.5,.4,0),R_=K(t,(0,braceo(q,-1)),(.18,ALTO(-1),.18)),L_=K(t,(0,braceo(q,1)),(.18,ALTO(1),.18)),pies=corre(q,.30*(1-v)+.10*v,.18*(1-v)) if v<.99 else {-1:((-.10,-.12,0),0),1:((.10,.12,0),0)}); CK(t,(0,1,(-.45,-2.35,1.60),(-.06,.6,1.34),34,4,(.4,y-.15,1.45)),(.1,.5,(-.42,-2.18,1.60),(-.04,.6,1.37),36,4,(.4,y-.15,1.45)),sh=.5)
        else: k=.012*abs(sn(T*14)); A.pon(T,(.30,.50,0,-18),lean=mas(vivo(T,1,.8),(5,0,0)),sube=-.05+k,cab=mas(cab_h('angel',f,T,4),(-2,2,0)),mira=(-6,3),ceja=(.020,-16),lid=(12,-6,0),boca=hab('angel',f,1.05,-.5,0),R_=SUPL(-1),L_=SUPL(1),pies={-1:((-.10,-.12,0),0),1:((.10,.12,0),0)}); CK(t,(0,1,(-.35,-2.00,1.60),(-.07,.5,1.40),48,3.6,(.28,.33,1.45)),(0,1.1,(-.32,-1.85,1.60),(-.03,.5,1.42),51,3.6,(.28,.33,1.45)))
        luces((.2,.4,1.4),-36,26)
    return g
def par_(T,t,f,aA={},aP={},br=None,arr=0):
    A,P=ANGEL(),PULPO(); d=dict(lean=mas(vivo(T,0,.8),(0,0,0)),cab=mas(cab_h('angel',f,T),(-8,0,-14)),mira=(-14,12),par=parp(T,11),ceja=(.004,10),ceja2=.012,boca=hab('angel',f,.95,-.4),lid=(-8,4,2),R_=CADERA(-1),L_=CADERA(1)); d.update(aA); A.pon(T,(*AP,-34),**d)
    d=dict(lean=mas(vivo(T,3,.5),(1,1.5*sn(T*2.4),0)),mira=(12,-14),par=parp(T,2,2.4),boca=(max(abre('juanchi',f),abre('juanchi2',f)),.4,0,0),ceja=(.012,-8)); d.update(aP); P.pon((JP[0],JP[1],JP[2]+arr,16),brazos=br or ((1,B_ALTO(T,1,1),(1,0,0),.056,.013),(-1,B_ALTO(T,1,1)*np.array([-1,1,1]),(1,0,0),.056,.013)),suelo=SUV,**d); cuelgas(P,T)
BB=lambda T:ruta([(.24,-.16,.24),(.30,-.27,.30),(.22,-.33,.38),(.14,-.345,.40),(.06,-.345,.385)])
@toma('S18')
def _():
    c=fr('Juanchi… ')[1]-t0; q18=pa('cuál',fr('Juanchi… ')[1])[0]-t0-.04; e=pa('cuál' if 0 else 'mandaste',fr('Juanchi… ')[1])[0]-t0
    def g(T,t,f):
        chepe_fondo(T); par_(T,t,f,dict(cab=mas(cab_h('angel',f,T),(-8+6*(1-ss(.1,.5,t)),0,-14+34*(1-ss(.15,.5,t)))),mira=tuple(kf(t,(0,(20,0)),(.2,(-14,12),.18))),R_=K(t,(0,CADERA(-1)),(e-.1,PIDE(-1),.3))),dict(mira=tuple(kf(t,(0,(0,0)),(.35,(12,-14),.2),(1.7,(-12,4),.15),(2.3,(12,-14),.2))),boca=(0,.7-1.1*ss(1.0,1.6,t),0,0)))
        luces((-1.0,-1.8,1.6),-20,34,d=2.3); CK(t,(0,1,(.62,-4.55,1.62),(-1.00,-1.6,1.62),40,4,(-.85,-1.9,1.5)),(0,1.6,(.36,-4.40,1.64),(-1.10,-1.6,1.65),41,4,(-.95,-1.85,1.6)),(q18,.001,(-.42,-3.62,1.12),(-1.17,-1.7,1.70),40,4,(-.72,-1.93,1.5)),(q18+.01,1.8,(-.50,-3.38,1.14),(-1.17,-1.7,1.72),40,4,(-.72,-1.93,1.5)))
    return g
@toma('S19')
def _():
    w=fr('Uy… eso')[1]-t0
    def g(T,t,f):
        par_(T,t,f,{},dict(mira=tuple(kf(t,(0,(12,-14)),(w+.05,(-16,6),.15),(w+.85,(12,-12),.2),(w+1.6,(0,0),.15))),ceja=(.018,-14),boca=(abre('juanchi',f),-.1+.5*ss(w+1.7,w+2.0,t),0,0),lean=mas(vivo(T,3,.5),(0,-3*pul(t,w,w+.8,.2),0))),br=((1,KB(t,(0,B_ALTO(T,1,1)),(w-.05,BB(T),.25)),(1,0,0),.056,.013),(-1,KB(t,(0,B_ALTO(T,1,1)),(w+.8,ruta([(.24,-.16,.24),(.36,-.24,.30),(.46,-.28,.38),(.52,-.27,.46)]),.25))*np.array([-1,1,1]),(1,0,0),.056,.013)))
        luces((JP[0],JP[1],JP[2]+.42),-20,22,d=1.8); CK(t,(0,1,(-.98,-3.35,2.02),(-1.60,-1.6,1.98),44,3.6,(JP[0],-1.75,2.0)),(0,2.4,(-1.10,-3.02,2.03),(-1.60,-1.6,1.99),44,3.6,(JP[0],-1.75,2.0)))
    return g
@toma('S20')
def _():
    def g(T,t,f):
        par_(T,t,f,dict(lean=(4,0,-4),ceja=(.0,14),ceja2=.016,lid=(-12,6,3),R_=PIDE(-1),L_=PIDE(1),cab=mas(cab_h('angel',f,T,4),(-10,4*sn(T*7),-16)),mira=(-10,14)))
        luces((*AP[:2],1.45),-50,22); CK(t,(0,1,(-1.12,-3.22,1.38),(-.74,-1.81,1.44),46,3.2,(-.76,-1.94,1.5)),(0,1.1,(-1.00,-3.05,1.38),(-.74,-1.81,1.45),46,3.2,(-.76,-1.94,1.5)))
    return g
@toma('S21','S21b')
def _():
    b=TID=='S21b'; w=fr('Cuando')[1]-t0; fa=pa('falta',fr('Cuando')[1])[0]-t0 if not b else 0; ve=pa('veces',fr('Cuando')[1])[0]-t0 if not b else 0
    if b: g_=random.Random(3); CO_=[mat('Cf%d'%i,c,.4,em=1.2) for i,c in enumerate(('#ffd23c','#ff6f91','#5fd3ff','#8dffb0'))]; CF=[(cosa('cf%d'%i,lambda i=i:estrella(g_.uniform(.016,.034),CO_[i%4],None,(0,0,-9),(0,0,0),.006)),g_.random()*tau,g_.uniform(.5,1.2),g_.uniform(.3,1.1)) for i in range(34)]
    def g(T,t,f):
        chepe_fondo(T); A=ANGEL(); A.pon(T,((-.66,-1.30,0,-26) if b else (-.42,-1.0,0,-20)),cab=mas(vivo(T,0,.7),(-6,4,-20)),mira=(-12,10),ceja=(.0,12),ceja2=.012,lid=(-10+22*(b and t>.12),4,0),boca=(.25*b,-.6,.2,.3),R_=CAE(-1),L_=CAE(1),par=parp(T,3))
        P=PULPO(); op=max(abre('juanchi2',f),0)
        if not b:
            inc=ss(0,3.2,t); ar=((1,KB(t,(0,BB(T)),(fa-.1,B_ALTO(T,1,1.2),.3),(ve-.1,BB(T),.35)),(1,0,0),.056,.013),(-1,KB(t,(0,B_ALTO(T,1,.8)),(fa,ruta([(.24,-.16,.24),(.36,-.24,.30),(.46,-.28,.38),(.52,-.27,.46)]),.25))*np.array([-1,1,1]),(1,0,0),.056,.013))
            P.pon((*JP,18),lean=mas(vivo(T,3,.4),(.5+1.5*inc,0,0)),mira=tuple(kf(t,(0,(20,2)),(.5,(-20,2),.2),(1.1,(0,-1),.2),(ve+.3,(16,0),.15),(ve+.9,(0,-2),.15))),par=max(parp(T,2,2.7),pul(t,3.45,3.6,.07)),boca=(op*.9,.35,0,0),ceja=(.012-.010*inc,4),lid=(-10,6,0),brazos=ar,suelo=SUV); estira(P,.03*op*sn(T*11)); cuelgas(P,T)
            CK(t,(0,1,(-.72,-3.55,2.04),(-1.50,-1.6,1.98),42,3.6,(-1.6,-1.78,2.0)),(0,2.4,(-.88,-3.12,2.06),(-1.53,-1.6,2.01),42,3.4,(-1.6,-1.8,2.0)),(ve-.12,.001,(-1.98,-3.12,1.96),(-1.60,-1.6,1.99),44,3.4,(-1.6,-1.82,2.0)),(ve-.10,1.5,(-1.88,-2.78,2.0),(-1.60,-1.6,2.02),46,3.2,(-1.6,-1.82,2.0)))
        else:
            k=ss(0,.12,t); h=.10*abs(sn(T*8))*k; P.pon((JP[0],JP[1],JP[2]+h,14),lean=(-3,6*sn(T*8),0),mira=(0,2),boca=(max(op,.45),1,0,0),ceja=(.026,-10),lid=(14,-4,0),par=pul(t,.75,1.2,.07),brazos=((1,B_ALTO(T,1,1),(1,0,0),.056,.013),(-1,B_ALTO(T+.4,1,1)*np.array([-1,1,1]),(1,0,0),.056,.013)),suelo=SUV); estira(P,.16*k*math.exp(-4*t)+.05*sn(T*16)); cuelgas(P,T); c=V((JP[0],JP[1]-.05,JP[2]+.45))
            for o,a,v,z in CF: o.location=c+V((cs(a)*v*1.0*(1-math.exp(-3.5*t)),-.34+.20*sn(a)*v*(1-math.exp(-3*t)),z*(1-math.exp(-3.4*t))-.55*t*t)); o.rotation_euler=(t*5+a,t*7,a); o.scale=(max(.001,ss(0,.1,t)*(1-ss(1.2,1.5,t))),)*3
            CK(t,(0,1,(-1.05,-2.72,2.08),(-1.56,-1.6,2.04),42,3.6,(-1.6,-1.8,2.0)),(0,.22,(-.55,-4.55,1.80),(-1.20,-1.6,1.86),38,5.6,(-1.6,-1.8,2.0)))
        luces((JP[0],JP[1],JP[2]+.42),-20,22,d=1.8)
    return g
@toma('S22')
def _():
    w=fr('¡Pero')[1]-t0
    def g(T,t,f):
        h=.12*pul(t,w+.55,w+.75,.12); par_(T,t,f,dict(cab=mas(cab_h('angel',f,T),(-8,0,-14+10*sn(T*9)*pul(t,w+.5,w+1.3,.15))),ceja=(.012,-12),boca=(.10,-.8,0,0),lid=(4,0,0),R_=CABEZA(-1),L_=CABEZA(1)),dict(mira=tuple(kf(t,(0,(12,-14)),(w+.6,(0,2),.15))),boca=(abre('juanchi',f),1,0,0),ceja=(.018,-6),lean=(1,0,0)),br=((1,KB(t,(0,B_ALTO(T,1,1)),(w,ruta([(.26,-.14,.26),(.40,-.18,.42),(.42,-.22,.62),(.30,-.27,.76),(.20,-.29,.80)]),.22)),(1,0,0),.056,.013),(-1,B_ALTO(T,1,1)*np.array([-1,1,1]),(1,0,0),.056,.013)),arr=h)
        luces((-1.2,-1.8,1.7),-20,32,d=2.2); CK(t,(0,1,(-.35,-4.15,1.70),(-1.08,-1.6,1.76),40,4,(-1.4,-1.7,1.9)),(0,1.7,(-.40,-3.90,1.74),(-1.10,-1.6,1.80),40,4,(-1.4,-1.7,1.9)))
    return g
@toma('S23')
def _():
    m=mat('PielCambio','#7a45c4',.36,coat=.35,bump=.10,bumpe=38); nt=m.node_tree; N=nt.nodes; L=nt.links; b_=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord'); se=N.new('ShaderNodeSeparateXYZ'); no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=7; L.new(tc.outputs['Object'],se.inputs[0]); L.new(tc.outputs['Object'],no.inputs['Vector'])
    def mt(op,a,b): n=N.new('ShaderNodeMath'); n.operation=op; [L.new(x,n.inputs[i]) if hasattr(x,'links') else setattr(n.inputs[i],'default_value',x) for i,x in enumerate((a,b))]; return n
    h_=mt('ADD',mt('ADD',se.outputs['Z'],mt('MULTIPLY',se.outputs['X'],-.35).outputs[0]).outputs[0],mt('MULTIPLY',mt('SUBTRACT',no.outputs[0],.5).outputs[0],.22).outputs[0]); UM=mt('SUBTRACT',h_.outputs[0],-.3); d_=UM.outputs[0]; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=lin('#12a24a'); mx.inputs[7].default_value=lin('#7a45c4'); L.new(mt('GREATER_THAN',d_,0.).outputs[0],mx.inputs[0]); L.new(mx.outputs[2],b_.inputs['Base Color']); b_.inputs['Emission Color'].default_value=lin('#ffd45a'); L.new(mt('MULTIPLY',mt('LESS_THAN',mt('ABSOLUTE',d_,0.).outputs[0],.018).outputs[0],4.).outputs[0],b_.inputs['Emission Strength'])
    P=pj('PT',lambda:Pulpo(.70,piel=m),lambda o:o.pon(LEJ)); Q=COLI(); A=ANGEL()
    COL=[mat('Ch1','#ffd45a',.4,em=6),mat('Ch2','#ffffff',.4,em=7),mat('Ch3','#8dffb0',.4,em=5),mat('Ch4','#7dffd8',.4,em=5)]; ES=[Tubo('Esp_',COL[i],None,120,8) for i in(0,2,3)]; g_=random.Random(12)
    ST=[(estrella(g_.uniform(.012,.030),COL[g_.randrange(4)],None,(0,0,-9),(0,0,0),.005),g_.random(),g_.random()*tau,g_.uniform(.7,1.3),g_.uniform(.3,1.)) for i in range(60)]; PL=[mat('PlC%d'%i,c,.4,coat=.4) for i,c in enumerate(('#17b257','#0aa6b4','#7a45c4','#3cf0d0'))]; PLU=[(pluma((0,0,0),(0,0,1),(0,-1,0),g_.uniform(.06,.11),.013,PL[i%4],vac('PluV'),.2),g_.random()*tau,g_.uniform(.6,1.4),g_.random()) for i in range(30)]
    lu=D.lights.new('Pt','POINT'); lu.color=lin('#ffcf70')[:3]; lu.shadow_soft_size=.3; lo=D.objects.new('Pt',lu); S.collection.objects.link(lo); fl=esfera('Flash',(0,0,-9),1,mat('FlashM','#fff3d0',.5,em=9),None); BU=.98; x0,y0,z0=JP
    SUS=lambda s:P_((s*.30,-.24,.40),(s*.30,-.35,1),(-s*.25,-1,.1),'abierta',(s*.85,.3,-.8))
    def g(T,t,f):
        lo_=t<BU; s2=ss(BU,BU+.2,t); su=ss(.25,.5,t); A.pon(T,(*AP,-34),lean=(-5*su-4*s2,0,0),cab=(-12,0,-14),mira=(-14,14),par=pul(t,BU-.02,BU+.10,.05),ceja=(.022,-12),lid=(14*su,-6*su,0),boca=(.75*su,-.1,.5*su,0),R_=K(t,(0,CABEZA(-1)),(.2,SUS(-1),.25)),L_=K(t,(0,CABEZA(1)),(.2,SUS(1),.25)))
        sub=ss(.02,.55,t); gi=360*ss(.15,BU,t); 
        if lo_:
            Q.pon(LEJ); UM.inputs[1].default_value=-.35+1.75*ss(.22,.92,t); w=ss(.45,.95,t); ti=.7*sn(T*60)*ss(.5,BU,t); r_=1-.72*w; P.root.scale=(.70*(1-.42*w),)*3; estira(P,-.16*pul(t,.02,.15,.1)+.03*sn(T*30)*w); P.pon((x0,y0,z0+.10*sub+.16*w,16+gi if gi<359.9 else 16),lean=(-4*sub,ti*2,0),boca=(.35+.65*ss(.15,.4,t),1,0,0),ceja=(.014+.014*sub,-10),lid=(8*sub,-4*sub,0),brazos=((1,B_ALTO(T,1,1.2),(1,0,0),.056*r_+.004,.013*r_+.002),(-1,B_ALTO(T,1,1.2)*np.array([-1,1,1]),(1,0,0),.056*r_+.004,.013*r_+.002)),suelo=tuple((a_,l*(1-.5*w),gg,rr) for a_,l,gg,rr in((4,.60,.4,.8),(176,.60,-.4,.8),(300,.42,.6,.7),(240,.42,-.6,.7))))
        else:
            P.pon(LEJ); u=t-BU; pop=1+.30*math.exp(-5*u)*cs(13*u)-math.exp(-16*u); Q.root.scale=(max(.01,.74*pop),)*3; Q.pon((x0+.02,y0-.10,z0+.30+.03*sn(T*9),14),lean=(-10,5*sn(T*6),0),cab=(8,0,0),mira=(2,0),pico=.6,ceja=(.012,-10),vuela=1,t=T,f=f); S.render.use_motion_blur=True; S.render.motion_blur_shutter=.35
        if lo_: S.render.use_motion_blur=False
        ex=ss(BU,BU+.55,t); C=V((x0,y0-.03,z0+.40)); fu=ss(.10,.5,t)*(1-ss(BU+.05,BU+.5,t))
        for j,E in enumerate(ES): f0=(0,2.1,4.2)[j]+T*8.5; E.pon([C+V(((.25+.20*(1-.3*q)+.5*ex*.6)*cs(f0+q*7.5),(.20+.16*(1-.3*q)+.3*ex)*sn(f0+q*7.5)*.8-.05,-.36+.86*q)) for q in np.linspace(0,1,40)],[max(.0002,fu*(.0010+.0068*sn(math.pi*i/39))) for i in range(40)])
        for o,a0,b0,v_,z_ in ST: u=t-(.12+a0*.7); p=C+V(((.36+.13*sn(b0*3))*cs(b0+u*6),.28*sn(b0+u*6)-.05,-.4+(u*.9+a0*.4)%1.0)) if lo_ else C+V((cs(b0)*v_*.95*(1-math.exp(-3.4*(t-BU))),sn(b0)*.35*v_*(1-math.exp(-3*(t-BU)))-.15,(z_*1.1-.45)*(1-math.exp(-3*(t-BU)))-.5*(t-BU)**2)); k=(1 if u>0 else 0)*(.55+.45*sn(T*17+b0*5))*(1-ss(BU+.35,BU+.75,t)); o.location=p; o.scale=(max(.001,k),)*3; o.rotation_euler=(.3*sn(T*5+b0),T*4+b0,.3)
        for o,b0,v_,z_ in PLU: u=t-BU+.12; e=o.parent; e.location=C+V((cs(b0)*v_*.75*(1-math.exp(-3*u)),sn(b0)*.35*v_*(1-math.exp(-3*u))-.25,(.1+.6*z_)*(1-math.exp(-3.5*u))-.40*u*u)) if u>0 else V((0,0,-9)); e.rotation_euler=(b0+u*5,u*4*v_,b0)
        br=ss(BU-.35,BU,t)*(1-ss(BU,BU+.55,t)); lu.energy=4+12*ss(.2,.8,t)*(1-ss(BU+.2,BU+.6,t))+70*br; lo.location=C+V((.10,-.55,.05)); r=.50*ss(BU-.12,BU,t)*(1-ss(BU+.02,BU+.14,t)); fl.location=C; fl.scale=(max(.0001,r),)*3
        luces((-1.2,-1.8,1.7),-20,28,d=2.2); sh=1.6*math.exp(-6*max(0,t-BU))*(t>=BU); CK(t,(0,1,(-.45,-3.95,1.76),(-1.28,-1.6,1.90),42,5.6,(-1.6,-1.7,2.0)),(0,BU,(-.50,-3.45,1.80),(-1.36,-1.6,1.98),42,5.6,(-1.6,-1.7,2.0)),(BU,.2,(-.40,-3.85,1.76),(-1.28,-1.6,1.96),42,5.6,(-1.6,-1.7,2.0)),sh=sh)
    return g
@toma('S25')
def _():
    Q=COLI()
    def g(T,t,f):
        S.render.use_motion_blur=True; S.render.motion_blur_shutter=.35; u=t/1.2; y=6+17*u; z=3.2+3.6*u+3.0*u*u; x=-4.6-.5*u; Q.pon((x,y,z,180),lean=(-34+10*u,10*sn(t*6),0),cab=(26,0,0),vuela=1,t=T,f=f); luces((x,y,z+.2),30,10,d=1.3); CK(t,(0,1,(x+.38,y-1.55-.5*u,z-.62),(x+.02,y+.6,z+.42+.12*u),25,9,(x,y,z+.2)),mano=3,rol=6*sn(t*5))
    return g
@toma('S27','S28')
def _():
    A=ANGEL(); Q=COLI(); b=TID=='S28'; w=fr('¡Arreg')[1]-t0; ce=pa('cedeño',fr('¡Arreg')[1])[0]-t0 if not b else 0; te=pa('te',fr('¡Arreg')[1])[0]-t0-.05 if not b else 0; AZ=(-.22,-1.70,0)
    def g(T,t,f):
        S.render.use_motion_blur=True; S.render.motion_blur_shutter=.30; u=ss(-.05,.50,t) if not b else 1; op=abre('juanchi',f); p=V(lz((-.9,3.5,3.0),((.34 if not b else .44),-1.98,1.44),u))+V((.05*sn(T*2.1),0,.035*sn(T*3.3)))
        Q.pon((p.x,p.y,p.z,8 if b else -40*(1-u)+tuple(kf(t,(0,(8,0)),(ce-.2,(-6,0),.3)))[0]),lean=(-26*(1-u)-6,6*sn(T*4),0),cab=mas(vivo(T,4),(6-8*op,5*sn(T*2.2),0)),mira=tuple(kf(t,(0,(-12,6)),(w+1.0,(0,0),.15),(ce+.9,(-12,6),.15))) if not b else (-14,6),par=parp(T,12,2.2),pico=min(1,op*1.15),ceja=(.010,-10),vuela=1,t=T,f=f)
        A.pon(T,(*AZ,10),lean=mas(vivo(T,0,.7),(-7*pul(t,.28,.8,.15) if not b else 3,0,0)),cab=mas(cab_h('angel',f,T),(0,-3,16)),mira=(16,-2),par=max(parp(T,17),0 if b else pul(t,.30,.42,.06)),ceja=(.014 if not b else .004,-8 if not b else 6),ceja2=0 if not b else .016,lid=(8,0,0) if not b else (-6,4,0),boca=(max(abre('angel',f)*.9,(.30*pul(t,.3,1.0,.15) if not b else 0)),.45*(1-b)-.3*b,.2,0),R_=CAE(-1),L_=K(t,(0,CAE(1)),(.6,PIDE(1),.35)) if not b else PIDE(1))
        luces((0,-1.8,1.45),-28,24); 
        if not b: CK(t,(0,1,(.34,-4.15,1.52),(.04,-1.7,1.42),42,4,(.1,-1.9,1.5)),(.4,1.4,(.28,-3.75,1.54),(.05,-1.7,1.45),43,3.6,(.15,-1.95,1.52)),(te,.001,(.66,-3.12,1.72),(.13,-1.92,1.60),44,3.4,(.24,-2.1,1.64)),(te+.01,2.2,(.58,-3.0,1.70),(.13,-1.92,1.61),45,3.4,(.24,-2.1,1.64)))
        else: CK(t,(0,1,(-.42,-3.05,1.46),(-.18,-1.7,1.46),50,3.2,(-.2,-1.87,1.5)),mano=1)
    return g
@toma('S29')
def _():
    Q=COLI(); A=ANGEL(); w=fr('Uy… no')[1]-t0
    def g(T,t,f):
        S.render.use_motion_blur=True; S.render.motion_blur_shutter=.30; op=abre('juanchi',f); k=ss(w,w+.4,t); A.pon(T,(-.62,-1.25,0,24),cab=(2,0,16),mira=(14,-2),ceja=(.0,14),ceja2=.012,lid=(-10,4,0),boca=(0,-.7,0,.4),R_=CADERA(-1),L_=CADERA(1),par=parp(T,3))
        Q.pon((.34,-1.98,1.44-.05*k+.02*sn(T*3.3),4),lean=(-5,-5*k,0),cab=mas(vivo(T,4),(4+8*k-6*op,-8*k,0)),mira=tuple(kf(t,(0,(-14,6)),(w-.02,(16,4),.12),(w+.55,(-16,4),.15),(w+1.1,(0,0),.15))),par=max(parp(T,12,2.6),pul(t,w+1.55,w+1.68,.07)),pico=min(1,op*1.1),ceja=(.016,-24*k-6),lid=(6,0,0),vuela=1,t=T,f=f)
        luces((.24,-1.98,1.66),-25,14,d=1.5); CK(t,(0,1,(.40,-3.02,1.66),(.31,-1.98,1.63),46,3.2,(.24,-2.1,1.66)),(0,1.9,(.38,-2.82,1.67),(.31,-1.98,1.635),50,3.2,(.24,-2.1,1.66)))
    return g
