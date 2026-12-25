from extra import *
import mama as MM_; MM_.S=lib.S
A=angel(flota=TOMA[0]=='C'); EX=0; t0=F0/FPS; t1=F1/FPS
def cabl(o,k=4): return 3-k*o
PIES={-1:((-.10,-.02,0),0),1:((.10,.03,0),0)}
PEL=lambda T,s=4.: P_((-.17,-.30,.36),(.50,-.55,.55),(.55,.75,.1),'toma',(-1,.3,-.5))
PAL='tomas de La llamada de mamá'
NEG=(-.54,.40,1.335)     # donde se sienta Juanchi: arriba del respaldo
def mango_en(o,g,s=-1,giro=0):
    T,de,pa_=g.mw[s]; e=g.root.scale[0]; o.location=T+de*.080*e+pa_*.052*e; o.rotation_euler=(R(10),R(-18+giro),R(14))
def fr2(tx,n): return next(f for f in FR if f[3].startswith(tx) and f[4]==n)
def masca(T,on=1): k=on*(.5+.5*sn(T*10.5)); return (.05*k,.25-.25*k,.35*k,.5*sn(T*5.2)*on)
if TOMA[0]=='B':
    EX=.20; bus_real(RAP); cielo(30,232,.20,.95,1.2,6.0,6.0,'#ffe2b8'); area((.2,-2.6,2.0),(-.45,0,1.15),21,1.7,'#fff0de'); area((-1.0,-1.6,2.25),(-.9,0,1.1),6,1.0,'#ffe9cc'); area((-.30,-.75,2.22),(-.54,.36,1.66),7.5,.7,'#fff3e0'); area((0,1.6,2.28),(0,1.6,0),10,2.6,'#f4ecd8',1.0); VE=9.
    FU=lib.FUERA; FU.location=(0,-2*VE,0); FU.keyframe_insert('location',frame=0); FU.location=(0,88*VE,0); FU.keyframe_insert('location',frame=2160); off=t0*VE-6
    for fc in (FU.animation_data.action.fcurves if hasattr(FU.animation_data.action,'fcurves') else [x for l in FU.animation_data.action.layers for s_ in l.strips for cb in s_.channelbags for x in cb.fcurves]):
        for kp in fc.keyframe_points: kp.interpolation='LINEAR'; kp.co.y-=off if fc.array_index==1 else 0
        fc.update()
    S.render.use_motion_blur=True; S.render.motion_blur_shutter=.45
    M=mama(); M.root.scale=(.94,)*3; MG=mango(); CE=celu('cel_en') if TOMA in('B1','B2','B3','B4','B5') else None
    HAY_P=TOMA in('B5','B6','B7'); HAY_L=TOMA in('B9','B10','B11'); P=Pulpo(.70) if HAY_P else None; L_=lora(1.12) if HAY_L else None
    BZ=lambda T:.006*sn(T*17)+.005*sn(T*11.3+1)+.004*sn(T*27); BL=lambda T:1.0*sn(T*4.1)+.6*sn(T*7.3); JI=lambda T:V((.004*sn(T*13),0,.006*sn(T*16)+.004*sn(T*29)))
    # brazos en reposo sobre las piernas (sentados)
    REG=lambda s:P_((s*.19,-.30,-.055),(s*.05,-.95,-.25),(0,.1,-1),'suelta',(s,.5,.0))
    TEL=P_((-.12,-.36,.14),(.10,-.25,1),(.35,-1,.05),'toma',(-1,.3,-.7)); TELA=P_((-.20,-.40,.24),(.10,-.25,1),(.35,-1,.05),'toma',(-1,.2,-.7)); TELB=P_((-.15,-.35,.12),(.1,-.6,.8),(.35,-1,.05),'toma',(-1,.3,-.5))
    MAN=P_((-.11,-.285,.20),(.55,-.40,.50),(.55,.75,.15),'toma',(-1,.35,-.6)); MOR=P_((-.045,-.215,.42),(.62,-.10,.50),(.35,.95,.10),'toma',(-1,.25,-.7)); PECHO=lambda s:P_((s*.06,-.225,.26),(-s*.9,-.25,.35),(0,1,.1),'abierta',(s,.4,-.6)); MEJ=lambda s:P_((s*.225,-.17,.55),(-s*.25,.05,1),(-s*.7,.7,.1),'abierta',(s,.2,-.7)); DEDO=P_((.30,-.30,.36),(.15,-.35,1),(-.2,-1,.2),'uno',(1,.3,-.7))
    PA_={-1:((-.12,-.46,0),0),1:((.12,-.44,0),0)}; PM_={-1:((-.13,-.47,0),0),1:((.12,-.49,0),0)}
    def sienta(T,bA=(0,0,0,0),cabA=(0,0,0),mirA=(0,0),RA=None,LA=None,cejaA=(.006,-4),ceja2=0,lidA=(0,2,0),parA=0,leanA=(0,0,0),bM=(0,.2,0,0),cabM=(0,0,0),mirM=(0,0),RM=None,LM=None,cejaM=(.006,-5),lidM=(0,2,0),parM=0,leanM=(0,0,0),man=True):
        bz,bl=BZ(T),BL(T); yo=FU.location.y; muta('ZacateF',(0,-yo,0)); muta('TierraF',(0,-yo,0))
        A.pon(T,(-.15,-.02,0,-4),lean=mas((-3,bl,0),leanA),sube=-.235+bz,cab=mas(vivo(T,0,.5),(0,-bl*1.2,0),cabA),mira=mirA,par=max(parp(T,4),parA),ceja=cejaA,ceja2=ceja2,boca=bA,lid=lidA,R_=RA or REG(-1),L_=LA or REG(1),pies=PA_)
        M.pon(T+.7,(-.93,-.02,0,7),lean=mas((-3,bl*.9,0),leanM),sube=-.215+bz*.9,cab=mas(vivo(T,5,.5),(0,-bl,0),cabM),mira=mirM,par=max(parp(T,21,3.1),parM),ceja=cejaM,boca=bM,lid=lidM,R_=RM or MAN,L_=LM or REG(1),pies=PM_)
        if man: mango_en(MG,M)
        if CE:
            T_,de,pa_=A.mw[-1]; vib=.10*sn(T*70)*pul(T,VT[0],VT[1],.1); CE.location=T_+de*.150+pa_*.034+V((vib*.02,0,0)); CE.rotation_euler=(R(-10),R(vib*40),R(8))
    VT=(fr('¡Hijo, tuve')[1]-.05,fr('¡Mándame')[2]+.05)
    def onda(T): return pul(T,*VT,.08)
    ON=[]
    if TOMA in('B2',):   # ondas de sonido que salen del teléfono
        for k in range(3): ON.append([tubo('Onda',[((.10+.05*k)*cs(a)*q,0,(.10+.05*k)*sn(a)) for a in np.linspace(-.6,.6,9)],[.001]+[.0045]*7+[.001],mat('OndaM','#ffd23c',.5,em=1.6),vac('OnV'),nr=24,nu=8) for q in(-1,1)])
    if TOMA=='B1':
        a=fr('Me llamó'); b=fr('Lo raro'); c=pa('iba',b[1])[0]
        def pose(f):
            T=f/FPS; t=T-t0; oa=bo('angel',f,.95,-.15,.2); r=ss(c-.15,c+.75,T); mor=.5+.5*sn((T-c)*3.4)
            sienta(T,bA=(oa[0],-.2+.1*r,oa[2],.3*(1-min(1,oa[0]*2))),cabA=(cabl(oa[0],3)+3-2*r,-4+3*r,-2-18*pul(T,b[1]+.55,c+.9,.3)),mirA=tuple(kf(T,(0,(0,1)),(b[1]+.35,(-16,-3),.22),(c+1.0,(0,1),.22))),cejaA=(.016,-9),ceja2=.006*r,lidA=(-3,2,0),RA=TELB,leanA=(-3+2*r,0,0),
                RM=K(T,(0,MOR),(c+.75,MAN,.35)),bM=masca(T),mirM=tuple(kf(T,(0,(-20,2)),(c+1.05,(0,0),.25))),cabM=(4,0,-20+18*ss(c+1.0,c+1.35,T)),cejaM=(.010,-6))
            k=ss(-.3,c-t0,t); camara(V(lz(lz((-.10,-1.72,1.40),(-.12,-1.52,1.38),k),(-.53,-2.42,1.44),r))+JI(T),lz((-.15,0,1.285),(-.53,0,1.15),r),lz((44,),(37,),r)[0],lz((3.4,),(6,),r)[0],(lz((-.15,-.18,1.3),(-.45,-.15,1.2),r)),T,1,.35*sn(T*2.1))
    elif TOMA=='B2':
        def pose(f):
            T=f/FPS; t=T-t0; e=ss(0,.35,t); q=onda(T); sac=.6*sn(T*42)*q
            sienta(T,RA=TELA,bA=(.10+.10*q,-.5,.25,0),cabA=(-2+sac*.5,-3,-10),mirA=tuple(kf(T,(0,(-6,-8)),(VT[0]+1.15,(-24,-2),.2),(VT[0]+1.9,(-6,-8),.2))),cejaA=(.018,-9),lidA=(10,-4,0),bM=masca(T,1-ss(VT[1]-.4,VT[1],T)),RM=MAN,cabM=(2,0,18*ss(VT[0]+.6,VT[0]+1.0,T)),mirM=(18*ss(VT[0]+.5,VT[0]+.7,T),-4),cejaM=(.012,-3),parM=pul(T,VT[0]+1.7,VT[0]+1.85,.07))
            for k,par_ in enumerate(ON):
                g_=par_[0].parent; g_.location=CE.location+V((0,-.02,.02)); u=(T*2.6-k*.33)%1; z=q*(.75+.45*u); g_.scale=(max(.001,z),)*3
                for o in par_: o.parent.location=g_.location; o.parent.scale=g_.scale
            k=ss(0,3.4,t); camara(V(lz((-.56,-2.62,1.36),(-.56,-2.36,1.33),k))+JI(T)*1.5,lz((-.57,0,1.13),(-.57,0,1.14),k),40.5,5.6,(-.3,-.36,1.0),T,1,.4*sn(T*2.1))
    elif TOMA=='B3':
        a=fr('Mamá…'); b=fr('¿usted')
        def pose(f):
            T=f/FPS; t=T-t0; oa=bo('angel',f,.95,-.35,.2); g=ss(.05,.5,t)
            sienta(T,RA=TEL,bA=(oa[0],-.35,oa[2]*.8+.1,.4*(1-min(1,oa[0]*2))),cabA=(cabl(oa[0],3)+1,-5*g,-30*g+8*pul(T,b[1]+.35,b[2]-.1,.2)),mirA=tuple(kf(T,(0,(-4,-10)),(t0+.1,(-22,-2),.2),(b[1]+.25,(-2,-16),.18),(b[1]+.75,(-22,-2),.18))),cejaA=(.012,-10),ceja2=.012,lidA=(4,-2,0),bM=masca(T),RM=MAN,cabM=(0,0,24),mirM=(14,2))
            k=ss(0,2.4,t); camara(V(lz((-.40,-1.95,1.40),(-.34,-1.72,1.38),k))+JI(T),lz((-.24,0,1.24),(-.24,0,1.25),k),42,4,(-.15,-.18,1.3),T)
    elif TOMA=='B4':
        a=fr('¿Yo?'); b=fr('Si tengo')
        def pose(f):
            T=f/FPS; t=T-t0; om=bo('mama',f,.95,.1,.1); v=ss(b[1]-.1,b[1]+.3,T); mm=1-ss(a[1]-.12,a[1],T); mm=max(mm,ss(b[2]+.1,b[2]+.25,T)); mc=masca(T,mm)
            sienta(T,RA=TEL,bA=(.06,-.4,.1,.5),cabA=(0,-3,-24),mirA=(-20,0),cejaA=(.010,-9),
                bM=(max(om[0],mc[0]),.15,max(om[2],mc[2]),mc[3]),RM=K(T,(0,MOR),(a[1]-.25,MAN,.25),(b[1]-.05,P_((-.25,-.36,.36),(.35,-.35,.85),(.45,.85,-.1),'toma',(-1,.2,-.7)),.3),(b[2]+.05,MOR,.4)),LM=K(T,(0,REG(1)),(b[1]-.05,PIDE(1),.35),(b[2]+.25,REG(1),.4)),cabM=(cabl(om[0],3)-1,5*v,14-8*v),mirM=tuple(kf(T,(0,(20,2)),(b[1],(-14,-6),.2),(b[1]+.7,(20,2),.2))),cejaM=(.018,-10),lidM=(6,-2,0))
            k=ss(0,2.8,t); camara(V(lz((-.72,-1.82,1.36),(-.78,-1.58,1.34),k))+JI(T),lz((-.88,0,1.17),(-.90,0,1.17),k),42,4.5,(-.92,-.2,1.2),T)
    elif TOMA=='B5':
        a=fr('Le copiaron'); b=fr('A una IA')
        def pose(f):
            T=f/FPS; t=T-t0; oj=bo('juanchi',f,1,1); u=ss(.12,.42,t); s_=u+.16*math.exp(-6*max(0,t-.42))*sn(18*max(0,t-.42)); su=pul(t,.22,1.0,.12,.3)
            sienta(T,RA=TEL,bA=(.35*su,-.2,.4*su+.1,.3*(1-su)),cabA=(-14*u,0,-18*u),mirA=(-10*u,16*u),cejaA=(.010+.010*su,-9),lidA=(10*su,-4*su,0),bM=(.30*su,.0,.4*su,0),RM=MAN,cabM=(-14*u,0,22*u),mirM=(12*u,16*u),cejaM=(.012+.010*su,-8),lidM=(10*su,-4*su,0))
            br=KB(T,(0,B_ALTO(T,1,1.6)),(a[1]+.1,B_PUNTA((-.45,-.75,.35)),.3),(b[1]-.1,B_ALTO(T,1,.8),.35),(b[1]+.9,B_CARA(T),.4)); estira(P,.05*oj[0]*sn(T*13)+.22*(1-u)*(t>.1))
            P.pon((NEG[0],NEG[1],NEG[2]-1.30*(1-s_),0),lean=mas(vivo(T,3,.8),(4,3*sn(T*3.1),0)),mira=tuple(kf(T,(0,(-12,-14)),(b[1],(12,-14),.25),(b[1]+1.3,(0,-4),.25))),par=parp(T,2,2.3),boca=(max(oj[0],.2),1,0,0),ceja=(.014,-8),brazos=((1,br,(1,0,0),.056,.013),(-1,B_ALTO(T,1,1.)*np.array([-1,1,1]),(1,0,0),.056,.013)),suelo=((4,.60,.4,.8),(176,.60,-.4,.8)))
            cuelga(P,.105,T); cuelga(P,-.105,T,2)
            k=ss(0,4.5,t); camara(V(lz((-.50,-2.95,1.58),(-.52,-2.55,1.56),k))+JI(T),lz((-.54,.1,1.40),(-.54,.1,1.43),k),41,6,(-.54,.05,1.5),T)
    elif TOMA=='B6':
        a=fr('¿Y de dónde')
        def pose(f):
            T=f/FPS; t=T-t0; om=bo('mama',f,1,-.35,.1); 
            sienta(T,RA=REG(-1),bA=(.05,-.3,.1,.3),cabA=(-8,0,-16),mirA=(-12,8),bM=om,RM=MAN,LM=K(T,(0,REG(1)),(a[1]-.1,PECHO(1),.3)),cabM=(cabl(om[0],3)-11,-4,14),mirM=(10,16),cejaM=(.004,9),lidM=(-4,-3,-6))
            P.pon((*NEG,0),lean=(4,3*sn(T*3),0),mira=(-12,-14),boca=(.12,1,0,0),ceja=(.012,-8),brazos=((1,B_CARA(T),(1,0,0),.056,.013),(-1,B_ALTO(T,1,1.)*np.array([-1,1,1]),(1,0,0),.056,.013)),suelo=((4,.60,.4,.8),(176,.60,-.4,.8))); cuelga(P,.105,T); cuelga(P,-.105,T,2)
            k=ss(0,1.8,t); camara(V(lz((-.62,-2.25,1.36),(-.66,-2.05,1.36),k))+JI(T),lz((-.75,0,1.30),(-.76,0,1.30),k),41,4.5,(-.92,-.2,1.2),T)
    elif TOMA=='B7':
        a=fr('De sus videos'); b=fr('Hay treinta')
        def pose(f):
            T=f/FPS; t=T-t0; oj=bo('juanchi',f,1,1); v=ss(b[1]+.35,b[1]+.8,T)
            sienta(T,RA=REG(-1),bA=(0,.9*v,0,.4*v),cabA=(-6-2*v,0,-16-8*v),mirA=(-12-10*v,6-8*v),cejaA=(.012,-9),lidA=(0,4*v,0),bM=(.30*v*(1-ss(b[2]+.5,b[2]+.8,T)),.1-.5*v+.9*ss(b[2]+.5,b[2]+.9,T),.5*v*(1-ss(b[2]+.5,b[2]+.8,T)),0),RM=MAN,LM=K(T,(0,PECHO(1)),(b[1]+.3,MEJ(1),.35)),cabM=(-9+9*v,0,12-20*v),mirM=tuple(kf(T,(0,(10,16)),(b[1]+.35,(4,4),.2),(b[2]+.35,(-20,-6),.3))),cejaM=(.010+.008*v,-9),lidM=(8*v,0,0))
            br=KB(T,(0,B_CARA(T)),(b[1]-.1,B_ALTO(T,1,2.2),.3),(b[2]+.1,B_CARA(T),.4)); estira(P,.05*oj[0]*sn(T*13)); P.pon((*NEG,-3),lean=mas(vivo(T,3,.8),(7,4*sn(T*3.1),0)),mira=tuple(kf(T,(0,(-13,-14)),(b[1]-.05,(0,2),.2),(b[1]+.8,(-13,-14),.25))),par=max(parp(T,6,2.3),pul(T,b[2]+.25,b[2]+.4,.07)),boca=(max(oj[0],.16),1,0,0),ceja=(.014,-10),brazos=((1,br,(1,0,0),.056,.013),(-1,B_ALTO(T,1,1.)*np.array([-1,1,1]),(1,0,0),.056,.013)),suelo=((4,.60,.4,.8),(176,.60,-.4,.8))); cuelga(P,.105,T); cuelga(P,-.105,T,2)
            k=ss(0,3.2,t); camara(V(lz((-.54,-2.70,1.62),(-.56,-2.42,1.58),k))+JI(T),lz((-.56,.1,1.48),(-.58,.1,1.47),k),43,5.6,(-.6,.1,1.5),T)
    elif TOMA=='B8':
        from types import SimpleNamespace as SN
        m=mat('PielCambio','#7a45c4',.36,coat=.35,bump=.10,bumpe=38); nt=m.node_tree; N=nt.nodes; L=nt.links; b_=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord'); se=N.new('ShaderNodeSeparateXYZ'); no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=7; L.new(tc.outputs['Object'],se.inputs[0]); L.new(tc.outputs['Object'],no.inputs['Vector'])
        def mt(op,a,b): n=N.new('ShaderNodeMath'); n.operation=op; [L.new(x,n.inputs[i]) if hasattr(x,'links') else setattr(n.inputs[i],'default_value',x) for i,x in enumerate((a,b))]; return n
        h_=mt('ADD',mt('ADD',se.outputs['Z'],mt('MULTIPLY',se.outputs['X'],-.35).outputs[0]).outputs[0],mt('MULTIPLY',mt('SUBTRACT',no.outputs[0],.5).outputs[0],.22).outputs[0]); UM=mt('SUBTRACT',h_.outputs[0],-.3); d_=UM.outputs[0]; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=lin('#2f9e3a'); mx.inputs[7].default_value=lin('#7a45c4'); L.new(mt('GREATER_THAN',d_,0.).outputs[0],mx.inputs[0]); L.new(mx.outputs[2],b_.inputs['Base Color']); b_.inputs['Emission Color'].default_value=lin('#ffd45a'); L.new(mt('MULTIPLY',mt('LESS_THAN',mt('ABSOLUTE',d_,0.).outputs[0],.018).outputs[0],4.).outputs[0],b_.inputs['Emission Strength'])
        P=Pulpo(.70,piel=m); G_=lora(1.12); al=vac('Alas',(0,.02,-.06),P.cu); FA=SN(v=[],cu=al,az=mat('GAzul'),am=mat('GAma'),ro=mat('GRojo'))
        COL=[mat('Ch1','#ffd45a',.4,em=6),mat('Ch2','#ffffff',.4,em=7),mat('Ch3','#8dffb0',.4,em=5),mat('Ch4','#c58bff',.4,em=5)]; ES=[Tubo('Esp_',COL[i],None,120,8) for i in(0,2,3)]; g=random.Random(12)
        ST=[(estrella(g.uniform(.012,.030),COL[g.randrange(4)],None,(0,0,-9),(0,0,0),.005),g.random(),g.random()*tau,g.uniform(.7,1.3),g.uniform(.3,1.)) for i in range(60)]
        PLU=[(pluma((0,0,0),(0,0,1),(0,-1,0),g.uniform(.09,.14),.018,(FA.ro,FA.am,FA.az,mat('PlV','#7a45c4',.5))[i%4],vac('PluV'),.2),g.random()*tau,g.uniform(.6,1.4),g.random()) for i in range(26)]
        lu=D.lights.new('Pt','POINT'); lu.color=lin('#ffcf70')[:3]; lu.shadow_soft_size=.3; lo=D.objects.new('Pt',lu); S.collection.objects.link(lo); fl=esfera('Flash',(0,0,-9),1,mat('FlashM','#fff3d0',.5,em=9),None); BU=1.42; x0,y0,z0=NEG[0],NEG[1]-.10,NEG[2]
        SUS=lambda s:P_((s*.30,-.24,.40),(s*.30,-.35,1),(-s*.25,-1,.1),'abierta',(s*.85,.3,-.8))
        def pose(f):
            T=f/FPS; t=T-t0; su=ss(.35,.62,t); re=ss(BU+.6,BU+1.0,t); s2=ss(BU,BU+.2,t)
            sienta(T,RA=K(T,(0,REG(-1)),(t0+.35,SUS(-1),.25),(t0+BU+.7,REG(-1),.5)),LA=K(T,(0,REG(1)),(t0+.35,SUS(1),.25),(t0+BU+.7,REG(1),.5)),bA=(.75*su+.12*sn(T*9)*su-.40*re,-.1+.6*re,.5*su-.3*re,0),cabA=(-14*su,-3*su,-20*su),mirA=(-12*su,14*su),cejaA=(.004+.018*su,-12*su),lidA=(14*su,-6*su,0),parA=max(pul(t,BU-.02,BU+.10,.05),pul(t,BU+.85,BU+.95,.06)),leanA=(-5*su,4*su,0),
                RM=K(T,(0,MAN),(t0+.4,P_((-.26,-.34,.30),(.35,-.35,.85),(.45,.85,-.1),'toma',(-1,.2,-.7)),.25)),LM=K(T,(0,REG(1)),(t0+.35,SUS(1),.25),(t0+BU+.8,PECHO(1),.5)),bM=(.65*su+.12*sn(T*8+1)*su-.35*re,.1,.5*su-.2*re,0),cabM=(-14*su,3*su,20*su),mirM=(12*su,14*su),cejaM=(.006+.016*su,-11),lidM=(14*su,-6*su,0),parM=max(pul(t,BU-.02,BU+.12,.05),pul(t,BU+.95,BU+1.05,.06)),leanM=(-5*su,-4*su,0))
            sub=ss(.15,.75,t); lo_=t<BU; gi=360*ss(.35,BU,t); pop=0 if lo_ else 1+.22*math.exp(-5*(t-BU))*cs(13*(t-BU))-math.exp(-16*(t-BU)); oculta(P.root,not lo_); zz=z0+.05*sub
            if lo_:
                an=ss(.10,.32,t)-ss(.32,.55,t); UM.inputs[1].default_value=-.35+1.75*ss(.42,1.32,t); w=ss(.55,1.25,t); ti=.7*sn(T*60)*ss(.8,BU,t)
                for o in FA.v: D.objects.remove(o,do_unlink=True)
                FA.v=[]; al.scale=(max(.01,1.75*w),)*3; q=.12*sn(T*22)
                if w>.03: [Guacamaya.ala(FA,s,(s*.19,.03,.30+q*.5),(s*.27,.03,.40+q),(s*.7,.1,-.6),(0,-1,.1),85,1.15) for s in(1,-1)]
                r_=1-.72*w; estira(P,-.20*an+.06*sub*(1-w)+.03*sn(T*30)*w); P.pon((x0,y0,zz,gi if gi<359.9 else 0),lean=(-4*sub,ti*2,0),mira=(0,0),boca=(.35+.65*ss(.3,.6,t),1,0,0),ceja=(.014+.014*sub,-10),lid=(8*sub,-4*sub,0),brazos=((1,B_ALTO(T,1,2),(1,0,0),.056*r_+.004,.013*r_+.002),(-1,B_ALTO(T,1,2)*np.array([-1,1,1]),(1,0,0),.056*r_+.004,.013*r_+.002)),suelo=tuple((az_,l*(1-.5*w),gg,rr) for az_,l,gg,rr in((4,.60,.4,.8),(176,.60,-.4,.8),(300,.42,.6,.7),(240,.42,-.6,.7)))); oculta(G_.root,True)
            else:
                u=t-BU; oculta(G_.root,False); fl_=.16*sn(T*24)*(1-.8*ss(.7,1.2,u)); G_.root.scale=(max(.01,1.12*pop),)*3; ab=lambda s:dict(E=(s*.19,.0,.29+fl_*.5),H=(s*.30,-.01,.38+fl_),atras=(s*.5,.1,-1),cara=(0,-1,.1),abre=84,larg=.85)
                G_.pon((x0,y0+.06*ss(0,.7,u),z0+.02+.10*(1-ss(.05,.75,u)),0),lean=(-6+8*ss(.6,1.0,u),4*sn(T*5),0),cab=mas(vivo(T),(2,6*sn(T*4),0)),mira=(0,-6),par=pul(t,BU+.62,BU+.74,.07),pico=.75-.45*ss(.7,1.2,u),ceja=(.014,-10),R_=ab(-1),L_=ab(1),cola=(6*sn(T*7),75))
            ex=ss(BU,BU+.55,t); C=V((x0,y0-.03,z0+.34)); fu=ss(.25,.8,t)*(1-ss(BU+.05,BU+.5,t))
            for j,E in enumerate(ES):
                f0=(0,2.1,4.2)[j]+T*7.5; Q=[C+V(((.27+.22*(1-.3*q)+.5*ex*.6)*cs(f0+q*7.5),(.20+.16*(1-.3*q)+.3*ex)*sn(f0+q*7.5)*.8-.05,-.38+.90*q)) for q in np.linspace(0,1,40)]; E.pon(Q,[max(.0002,fu*(.0010+.0068*sn(math.pi*i/39))) for i in range(40)])
            for o,a0,b0,v_,z_ in ST:
                nace=.25+a0*1.0; u=t-nace; p=C+V(((.40+.15*sn(b0*3))*cs(b0+u*5),.28*sn(b0+u*5)-.05,-.4+(u*.9+a0*.4)%1.0)) if t<BU else C+V((cs(b0)*v_*.95*(1-math.exp(-3.4*(t-BU))),sn(b0)*.35*v_*(1-math.exp(-3*(t-BU)))-.15,(z_*1.1-.45)*(1-math.exp(-3*(t-BU)))-.5*(t-BU)**2)); k=(1 if u>0 else 0)*(.55+.45*sn(T*17+b0*5))*(1-ss(BU+.45,BU+1.25,t)); o.location=p; o.scale=(max(.001,k),)*3; o.rotation_euler=(.3*sn(T*5+b0),T*4+b0,.3)
            for o,b0,v_,z_ in PLU:
                u=t-BU+.12; e=o.parent; e.location=C+V((cs(b0)*v_*.75*(1-math.exp(-3*u)),sn(b0)*.35*v_*(1-math.exp(-3*u))-.25,(.1+.6*z_)*(1-math.exp(-3.5*u))-.40*u*u)) if u>0 else V((0,0,-9)); e.rotation_euler=(b0+u*5,u*4*v_,b0)
            br=ss(BU-.35,BU,t)*(1-ss(BU,BU+.55,t)); lu.energy=4+12*ss(.3,1.2,t)*(1-ss(BU+.2,BU+.9,t))+70*br; lo.location=C+V((-.10,-.55,.05)); r=.52*ss(BU-.14,BU,t)*(1-ss(BU+.02,BU+.16,t)); fl.location=C; fl.scale=(max(.0001,r),)*3
            k=ss(0,1.4,t); sh=.025*math.exp(-6*max(0,t-BU))*(t>=BU); camara(V(lz(lz((-.50,-2.75,1.56),(-.50,-2.45,1.55),k),(-.50,-2.85,1.56),s2))+V((sh*sn(T*70),0,sh*cs(T*83)))+JI(T),lz((-.54,.1,1.44),(-.54,.1,1.47),k),41,7,(-.54,.1,1.5),T)
    elif TOMA in('B9','B10','B11'):
        IZQ=lambda d:{**d,**{k:(-d[k][0],*d[k][1:]) for k in('E','H','atras')},'cara':(-d['cara'][0],*d['cara'][1:])}
        ABR=lambda k:dict(E=(.19,.0,.26+.03*k),H=(.30,-.02,.36+.06*k),atras=(.55,.2,-.9),cara=(0,-1,.1),abre=78,larg=.92); PEG=dict(E=(.165,.025,.165),H=(.170,.035,.065),atras=(-.05,1,-.35),cara=(1,-.25,0),abre=40,larg=.92); JARR=dict(E=(.235,.03,.18),H=(.140,-.055,.09),atras=(.4,.6,-.6),cara=(.4,-1,.1),abre=46,larg=.85); SEN=dict(E=(.19,-.04,.29),H=(.235,-.09,.42),atras=(.75,.2,-.5),cara=(0,-1,.1),abre=52,larg=.85)
        def KA(T,*k):
            r=dict(k[0][1])
            for q in k[1:]:
                u=ss(q[0],q[0]+(q[2] if len(q)>2 else .3),T); r={n:(lz(r[n],q[1][n],u) if hasattr(r[n],'__len__') else r[n]+(q[1][n]-r[n])*u) for n in r}
            return r
        if TOMA=='B9':
            a=fr('¡Hijo, ponte'); b=fr('¡Esa soy')
            def pose(f):
                T=f/FPS; t=T-t0; op=abre('lora',f); om=bo('mama',f,1,-.1); su=ss(a[1]+.35,a[1]+.7,T); sal=ss(b[1]-.15,b[1]+.1,T)
                sienta(T,RA=REG(-1),bA=(.18*su,.1,.2,0),cabA=(-14,0,-22+18*sal),mirA=tuple(kf(T,(0,(-12,14)),(b[1]-.05,(-22,0),.2))),cejaA=(.018*su+.004,-9),lidA=(8*su,0,0),RM=MAN,LM=K(T,(0,PECHO(1)),(b[1]-.15,DEDO,.25)),bM=(max(om[0],.30*su*(1-sal)),-.1,max(om[2],.4*su*(1-sal)),0),cabM=(cabl(om[0],3)-14,3*su-6*sal,18),mirM=(11,15),cejaM=(.010+.010*su-.004*sal,-9+12*sal),lidM=(12*su,-4*su,0),leanM=(-4*sal,0,0))
                G_=L_; G_.pon((NEG[0],NEG[1]-.04,NEG[2]+.02+.03*sn(math.pi*ss(a[1]-.1,a[1]+.2,T)),-4),lean=mas(vivo(T,2,.8),(2-3*op,5*sn(T*6.5)*(1-ss(a[2],a[2]+.3,T)),0)),cab=mas(vivo(T,4),(2-8*op,8*sn(T*6.5+.6)*(1-ss(a[2],a[2]+.3,T)),-6)),mira=tuple(kf(T,(0,(10,-14)),(b[1]-.1,(-12,-14),.2))),par=max(parp(T,12,2.2),pul(T,a[2]+.1,a[2]+.22,.07)),pico=min(1,op*1.1),ceja=(.010,12-22*ss(a[2],a[2]+.3,T)),lid=(-4,0,0),L_=KA(T,(0,JARR),(a[2]+.05,PEG,.4)),R_=IZQ(KA(T,(0,SEN),(a[2]+.05,PEG,.4))),cola=(6*sn(T*2),78))
                k=ss(0,3.4,t); camara(V(lz((-.54,-2.65,1.60),(-.62,-2.35,1.54),k))+JI(T),lz((-.56,.1,1.50),(-.62,.1,1.42),k),42,5.6,(-.65,.05,1.5),T)
        elif TOMA=='B10':
            a=fr('¿Y cómo sé')
            def pose(f):
                T=f/FPS; t=T-t0; oa=bo('angel',f,1,-.45,.2)
                sienta(T,bA=(oa[0],-.5,oa[2],.3*(1-min(1,oa[0]*2))),RA=K(T,(0,REG(-1)),(a[1]-.1,PIDE(-1),.3)),LA=K(T,(0,REG(1)),(a[1]+.3,PIDE(1),.35)),cabA=(cabl(oa[0],3)-7,-4,-8),mirA=tuple(kf(T,(0,(-12,14)),(a[1]+.7,(-22,0),.2),(a[1]+1.2,(-10,14),.2))),cejaA=(.014,-14),lidA=(3,-2,3),RM=MAN,cabM=(-6,0,18),mirM=(16,8),bM=(0,.1,0,0))
                L_.pon((*NEG,0),cab=(4,0,0),mira=(8,-14)); k=ss(0,2,t); camara(V(lz((.02,-1.85,1.32),(-.04,-1.60,1.30),k))+JI(T),lz((-.16,0,1.23),(-.17,0,1.24),k),42,4,(-.15,-.18,1.3),T)
        else:
            a=fr('Cuelga'); b=fr('Y tengan'); n_=pa('número',a[1])[0]; cl=pa('clave',b[1])[0]
            def pose(f):
                T=f/FPS; t=T-t0; op=abre('juanchi',f); asi=4*sn(T*7)*pul(T,n_+.3,n_+1.0,.2)+4*sn(T*7)*pul(T,b[2]-.2,b[2]+.6,.2)
                sienta(T,RA=REG(-1),cabA=(-13+asi,0,-16),mirA=(-11,14),bA=(0,.35,0,0),cejaA=(.010,-6),RM=MAN,cabM=(-13+asi*.8,0,16),mirM=(11,14),bM=(0,.45,0,0),cejaM=(.010,-6),LM=REG(1))
                G_=L_; G_.pon((NEG[0],NEG[1]-.04,NEG[2]+.02,0),lean=mas(vivo(T,2,.8),(3-3*op,4*sn(T*2.6),0)),cab=mas(vivo(T,4),(1-7*op,6*sn(T*1.9),4)),mira=tuple(kf(T,(0,(8,-13)),(n_-.1,(0,0),.2),(b[1]-.05,(-10,-13),.25),(cl-.5,(0,0),.2))),par=max(parp(T,13,2.2),pul(T,a[2]+.05,a[2]+.17,.07)),pico=min(1,op*1.05),ceja=(.012,-9),lid=(2,0,0),L_=KA(T,(0,PEG),(a[1]-.12,SEN,.25),(n_+.6,ABR(.2),.35),(cl-.45,SEN,.25)),R_=IZQ(KA(T,(0,PEG),(b[1]-.12,ABR(.3+.3*sn(T*5)),.3),(cl-.45,PEG,.35))),cola=(6*sn(T*2),78))
                k=ss(0,6,t); camara(V(lz((-.52,-2.62,1.62),(-.53,-2.02,1.64),k))+JI(T),lz((-.54,.1,1.50),(-.54,.1,1.58),k),42,5.6,(-.54,.05,1.55),T)
# ================= CEDEÑO
else:
    EX=-.10; cedeno_real(RAP); cielo(3.2,-17,.15,1.0,.80,3.7,3.6,'#ff9c4e',col_nube=('#8a5360','#ffae72'),halo=1.5,est=(.55,1.5,0),tinte='#ffb27c'); AV=aves(6,-14,60,14,12,.9,5)
    def viento(T):
        lib.MAR(T); muta('MarR',(.12*T,.05*T,.35*T)); AV(T)
        for o,top,i in lib.PALMAS: q=Euler((R(1.3*sn(T*1.1+i)),R(1.8*sn(T*.9+i*1.3)),R(1.0*sn(T*1.4+i))),'XYZ').to_matrix().to_4x4(); o.matrix_world=Matrix.Translation(top)@q@Matrix.Translation(-top)
    OREJA=P_((-.245,-.085,.575),(.12,-.25,1),(.95,.30,.05),'toma',(-1,.2,-.8)); MIRA=P_((-.17,-.40,.26),(.10,-.25,1),(.35,-1,.05),'toma',(-1,.2,-.7)); BAJA=P_((-.36,-.24,.14),(.1,-.7,.6),(.5,-.8,.3),'toma',(-1,.4,-.5))
    if TOMA!='C2':
        area((-1.9,-4.0,2.6),(-.05,0,1.0),165,2.6,'#ffd9b8'); area((2.8,-3.0,1.8),(0,0,1),24,2,'#ffc9a0'); G_=lora(1.25); CE=celu('cel_entra' if TOMA=='C1' else 'cel_en')
        ma=mat('MadT_','#7a5a44',.9,bump=.7,bumpe=14,ruido=.3); loft('Tocon',suaviza([(-.05,.27,.26,0),(.05,.23,.22,0),(.30,.19,.185,0),(.44,.20,.195,0)],14),ma,None,30,loc=(.46,-.12,0)); cil('TocT',(.46,-.12,.445),.185,.02,mat('MadT2','#c99a6c',.85,ruido=.25,bumpe=12)); PEG=dict(E=(.165,.025,.165),H=(.170,.035,.065),atras=(-.05,1,-.35),cara=(1,-.25,0),abre=40)
        IZQ=lambda d:{**d,**{k:(-d[k][0],*d[k][1:]) for k in('E','H','atras')}}
        def tel(T,or_,vib):   # or_: 0 en la mano hacia la cámara, 1 en la oreja
            T_,de,pa_=A.mw[-1]; CE.location=T_+de*.150*(1-or_)+de*.085*or_+pa_*.034+V((.004*sn(T*80)*vib,0,0)); q0=Euler((R(-10),R(5*sn(T*80)*vib),R(10))).to_quaternion(); q1=Euler((R(-12),R(-6),R(82))).to_quaternion(); CE.rotation_mode='QUATERNION'; CE.rotation_quaternion=q0.slerp(q1,or_)
    if TOMA=='C1':
        a=fr('¿Palabra')
        def pose(f):
            T=f/FPS; t=T-t0; viento(T); oa=bo('angel',f,1,-.35,0); al_=ss(.35,.75,t); o_=ss(a[1]-.62,a[1]-.18,T); se=ss(a[1]-.15,a[1]+.1,T); vib=pul(t,.1,a[1]-t0-.75,.05)*(1 if sn(T*9)>-.2 else 0)
            A.pon(T,(-.46,0,.058,12),lean=vivo(T,1,.5),cab=mas(vivo(T,0,.6),(cabl(oa[0],3)+4*al_*(1-o_),-5*o_,-10+4*se)),mira=tuple(kf(T,(0,(14,-4)),(t0+.35,(-8,-14),.2),(a[1]-.25,(4,0),.2))),par=max(parp(T,14),pul(T,a[1]-.42,a[1]-.32,.06)),ceja=(.010-.008*se,-6+24*se),ceja2=.010*se,boca=(oa[0],-.35,oa[2],.3*(1-min(1,oa[0]*2))),lid=(-14*se,8*se,-4*se),R_=K(T,(0,BAJA),(t0+.35,MIRA,.35),(a[1]-.62,OREJA,.42)),L_=K(T,(0,REP(1)),(a[1]-.1,CADERA(1) if 0 else REP(1),.3)),pies=PIES); tel(T,o_,vib)
            G_.pon((.46,-.14,.455,-10),lean=mas(vivo(T,2,.8),(-3,3*sn(T*2.6),0)),cab=mas(vivo(T,4),(-2,5*sn(T*1.7),-14)),mira=(-16,10),par=parp(T,15,2.4),pico=.05,ceja=(.010,-6),L_=PEG,R_=IZQ(PEG),cola=(8+4*sn(T*2),72))
            k=ss(-.2,1.2,t); z=ss(a[1]-.55,a[1]+.1,T); camara(lz(lz((.12,-4.3,1.62),(.06,-3.75,1.52),k),(-.26,-2.45,1.52),z),lz(lz((-.04,0,1.52),(-.04,0,1.42),k),(-.36,0,1.42),z),34,6,(-.3,-.1,1.3),T)
    elif TOMA=='C2':
        EX=.22; X,Y=1.55,6.3; Z=-.02+3*.055+max(0,X-orilla(Y)-3)*.02+.004; M=mama(); M.root.scale=(.94,)*3; CH=chancla(); CE=celu('cel_en',1.25); area((X-1.6,Y-3.0,2.5),(X,Y,1.2),190,2.0,'#ffdcbc'); area((X+2.4,Y-2.2,1.9),(X,Y,1.),55,1.8,'#ffc9a0'); area((X-2.2,Y+1.6,2.6),(X,Y,1.3),120,1.2,'#ffa864'); area((X+1.2,Y+.6,2.6),(X+1.6,Y+3.5,1.6),90,2.,'#ffc890'); a=fr('¡CHANCLETA!'); b=fr('¡Ya está')
        ARR=P_((-.27,-.16,.72),(-.10,-.20,1),(.25,-1,.05),'toma',(-1,.1,-.4)); LISTA=P_((-.34,-.20,.40),(-.15,-.30,1),(.25,-1,.05),'toma',(-1,.2,-.6)); BOC=P_((.215,-.250,.440),(-.45,.10,.85),(-.7,.55,.35),'toma',(1,.3,-.7)); VEN=P_((.36,-.26,.36),(.1,-.35,1),(0,1,.3),'abierta',(1,.3,-.7))
        def pose(f):
            T=f/FPS; t=T-t0; viento(T); om=bo('mama',f,1.25,.25,0); g=ss(a[1]-.15,a[1]+.12,T); sac=sn((T-a[1])*15)*pul(T,a[1],a[2],.08); c_=ss(b[1]-.1,b[1]+.25,T); ve=sn(T*12)*c_
            M.pon(T,(X,Y,Z,-9),lean=mas(vivo(T,1,.6),(-7*g+3*c_,2.5*sac,0)),sube=.012*abs(sac),cab=mas(vivo(T,3,.7),(cabl(om[0],6)-6*g+4*c_,4*sac,-4)),mira=(-8,2),par=max(parp(T,8),.75*pul(T,a[1]+.08,a[2]-.05,.08)),ceja=(.016,-6),boca=(min(1,om[0]*2.0),.15,om[2]*.7,0),lid=(2,3,0),R_=K(T,(0,LISTA),(a[1]-.18,ARR,.2),(b[1]-.05,LISTA,.35)),L_=K(T,(0,BOC),(b[1]-.05,VEN,.35)),pies={-1:((-.13,-.02,0),0),1:((.12,.03,0),0)})
            T_,de,pa_=M.mw[-1]; CH.location=T_+de*.150+pa_*.030; CH.rotation_euler=(R(72+14*sac),R(-10+16*sac),R(10)); T_,de,pa_=M.mw[1]; CE.location=T_+de*.075+pa_*.030; CE.rotation_euler=(R(-14),0,R(-50+20*c_)) 
            CE.location.z-=.0; k=ss(-.2,.35,t); k2=ss(b[1]-.2,b[2]+.4,T); camara(lz(lz((X-.55,Y-3.7,1.45),(X-.45,Y-2.35,1.42),k),(X-.55,Y-2.95,1.44),k2),lz((X-.02,Y,1.52),(X+.02,Y,1.36),k2),36,6,(X,Y-.1,1.3),T)
    else:
        a=fr('Es ella'); b=fr('Sí.'); c=('',pa('pero',b[1])[0],b[2]); FI=c[2]+.45
        def pose(f):
            T=f/FPS; t=T-t0; viento(T); oa=bo('angel',f,1,.05); op=abre('juanchi',f); g=ss(b[1]-.05,b[1]+.3,T); fi=ss(FI,FI+.35,T); ri=ss(c[2]+.2,c[2]+.7,T)
            A.pon(T,(-.46,0,.058,14),lean=vivo(T,1,.5),cab=mas(vivo(T,0,.6),(cabl(oa[0],4)+4*pul(T,a[1],a[2]+.1,.15),-3,-2+20*g*(1-fi)-6*fi)),mira=tuple(kf(T,(0,(-12,2)),(a[1]-.05,(0,1),.2),(b[1]+.1,(18,-8),.2),(FI,(0,1),.25))),par=max(parp(T,16),pul(T,a[2]+.1,a[2]+.25,.08)),ceja=(.008+.010*pul(T,c[1]+.6,FI,.2),-6),ceja2=.010*g*(1-fi),boca=(oa[0],-.1+.9*ri,oa[2],.5*(1-ri)*(1-min(1,oa[0]*2))),lid=(-6*(1-g),3+4*ri,2),R_=K(T,(0,OREJA),(a[1]+.05,BAJA,.45)),L_=K(T,(0,REP(1)),(FI,PIDE(1),.4)),pies=PIES); tel(T,1-ss(a[1]+.05,a[1]+.45,T),0)
            ab=dict(E=(.19,.0,.25),H=(.30,.0,.34),atras=(.35,.2,-1),cara=(0,-1,.1),abre=76); BOCA=dict(E=(.185,-.06,.27),H=(.150,-.175,.375),atras=(.5,.3,-.8),cara=(.2,-1,.1),abre=50); mz=lambda A_,B_,u:{**{k:(lz(A_[k],B_[k],u) if hasattr(A_[k],'__len__') else A_[k]+(B_[k]-A_[k])*u) for k in A_}}
            G_.pon((.46,-.14,.455,-12),lean=mas(vivo(T,2,.8),(-2-5*g+4*fi,3*sn(T*2.6),0)),cab=mas(vivo(T,4),(-2-6*op,6*sn(T*1.7),-10+8*fi)),mira=tuple(kf(T,(0,(-14,8)),(c[1]+.1,(-4,4),.2),(c[1]+.9,(-14,8),.2),(FI,(0,0),.25))),par=max(parp(T,15,2.4),pul(T,b[2]+.08,b[2]+.22,.07)),pico=min(1,max(op,.35*ri)),ceja=(.010+.008*g,-10),lid=(0,3*ri,0),L_=mz(PEG,ab,.55*fi),R_=IZQ(mz(PEG,ab,ss(c[1]-.12,c[1]+.18,T)*(1-ri))),cola=(8+4*sn(T*2),72))
            k=ss(0,FI-t0,t); z=ss(FI-.3,t1-.4,T); camara(lz(lz((.22,-3.05,1.44),(.18,-2.45,1.42),k),(.10,-4.1,1.66),z),lz(lz((.02,0,1.28),(.04,0,1.26),k),(-.04,0,1.50),z),33,6.5,(.05,-.1,1.2),T)
