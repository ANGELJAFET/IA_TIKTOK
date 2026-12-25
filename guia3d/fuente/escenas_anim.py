A=angel(); EX=-.42; t0=F0/FPS; t1=F1/FPS
def cabl(o,k=4): return 3-k*o   # la barbilla baja al hablar
PIES={-1:((-.10,-.02,0),0),1:((.10,.03,0),0)}
# ================= PUENTE
if TOMA in('S1','S2'):
    puente_real(RAP); cielo(33,146,.13,1.05,1.45,4.0,5.6,'#ffe6c4'); area((-2.2,-4.2,2.4),(0,0,1.1),26,2.4,'#fff0dc'); P=Pulpo(); MA=mapa_de(P); maleta((.52,-.14,0),-9); AV=aves(5,10,75,20,16,1.0)
    a=fr('Juanchi,'); b=fr('llévame'); c=fr('¡Claro'); d=fr('¡La playa')
    def pose(f):
        T=f/FPS; t=T-t0; oa=bo('angel',f,.95,.75); oj=bo('juanchi',f,1.0,1); muta('AguaR',(T*.5,T*.12,T*.25)); AV(T)
        e=ss(b[1]+.6,b[1]+1.0,T); es=ss(c[1]-.15,c[1]+.25,T); des=ss(d[2]-.5,d[2]+.1,T)
        A.pon(T,(-.50,0,0,14),lean=mas(vivo(T,1,.5),(2-3*oa[0]*.5,1.5*sn(T*2.2),0)),sube=-.006+.010*sn(T*5)*e*(1-es),cab=mas(vivo(T,0,.7),(cabl(oa[0]),5-7*e,14+4*e-4*es)),mira=tuple(kf(T,(0,(18,-14)),(b[1]+.5,(6,2),.25),(b[1]+1.7,(18,-13),.25))),par=parp(T,1),ceja=(.010+.006*e+.006*es,-7),boca=(max(oa[0],.10+.20*es),*oa[1:]),lid=(2,2+4*e,0),
            R_=K(T,(0,SALUDA(-1)),(b[1]+.15,PIDE(-1),.35),(b[1]+1.0,ALTO(-1),.35),(c[1]+.1,PIDE(-1),.4),(d[2],REP(-1),.5)),L_=K(T,(0,REP(1)),(b[1]+.95,PIDE(1),.4),(d[1]+.3,REP(1),.5)),pies=PIES)
        br=KB(T,(0,B_ALTO(T,1,.4)),(c[1]-.1,B_ALTO(T,1,1.6),.2),(d[1]-.05,B_PUNTA((.75,-.35,.75)),.28),(d[2]-.1,B_ALTO(T,1,.8),.35)); sal=.07*sn(math.pi*ss(c[1]-.12,c[1]+.38,T)); k=.06*oj[0]*sn(T*13)+.16*(ss(c[1]-.12,c[1]+.0,T)-ss(c[1]+.15,c[1]+.42,T))
        estira(P,k); P.pon((.52,-.22,ALM,-13),lean=mas(vivo(T,3,.8),(-5-4*es,4*sn(T*3.1)*es,0)),sube=sal,mira=tuple(kf(T,(0,(-16,16)),(c[1]+.2,(-6,6),.25),(d[1]+.2,(10,10),.2),(d[2],(-16,14),.3))),par=parp(T,2,2.3),boca=(max(oj[0],.22*(1-ss(b[1],b[1]+.3,T))+.25*des),1,0,0),ceja=(.014+.012*es,-8),brazos=((1,br,(1,0,0),.056,.013),(-1,B_MAPA(),(0,-.3,-1),.054,.014)),suelo=tent(T,SUM),alto=.075); pon_mapa(MA,(-10+3*sn(T*2.3),4,-4+3*sn(T*3.1)))
        if TOMA=='S1': k=ss(-.6,3.6,t); camara(lz((.22,-4.70,1.86),(.10,-3.75,1.66),k),lz((-.06,0,1.50),(-.02,0,1.30),k),33,6.5,(0,-.1,1.3),T)
        else: k=ss(0,3,t); z=ss(d[2]-.25,d[2]+.05,T); camara(lz(lz((.40,-3.55,1.52),(.38,-3.38,1.50),k),(.34,-3.05,1.44),z),lz((.05,-.1,1.20),(.06,-.12,1.12),z),34,5.6,(.45,-.35,1.1),T)
# ================= BUS
elif TOMA in('S3','S4'):
    EX=.50; bus_real(RAP); cielo(30,232,.20,.95,1.2,6.0,6.0,'#ffe2b8'); area((.2,-2.6,1.75),(-.4,0,1.15),30,1.6,'#fff0de'); area((0,1.6,2.28),(0,1.6,0),10,2.6,'#f4ecd8',1.0); P=Pulpo(); MA=mapa_de(P); a=fr('¿Seguro'); b=fr('¡Segur'); c=fr('Olas'); VE=9.
    FU=lib.FUERA; FU.location=(0,-2*VE,0); FU.keyframe_insert('location',frame=0); FU.location=(0,28*VE,0); FU.keyframe_insert('location',frame=720)
    off=t0*VE-6
    for fc in (FU.animation_data.action.fcurves if hasattr(FU.animation_data.action,'fcurves') else [x for l in FU.animation_data.action.layers for s_ in l.strips for cb in s_.channelbags for x in cb.fcurves]):
        for kp in fc.keyframe_points: kp.interpolation='LINEAR'; kp.co.y-=off if fc.array_index==1 else 0
        fc.update()
    S.render.use_motion_blur=True; S.render.motion_blur_shutter=.45
    def pose(f):
        T=f/FPS; t=T-t0; yo=FU.location.y; muta('ZacateF',(0,-yo,0)); muta('TierraF',(0,-yo,0)); oa=bo('angel',f,.95,-.25,.3); oj=bo('juanchi',f,1,1)
        bz=.006*sn(T*17)+.005*sn(T*11.3+1)+.004*sn(T*27); bl=1.1*sn(T*4.1)+.6*sn(T*7.3); du=ss(a[1]-.25,a[1]+.15,T); so=ss(b[1]-.1,b[1]+.2,T); su=ss(c[1]-.05,c[1]+.4,T)*(1-ss(c[2]-.1,c[2]+.3,T))
        A.pon(T,(-.84,-.02,0,8),lean=(-3,bl,0),sube=-.235+bz,cab=mas(vivo(T,0,.5),(cabl(oa[0],3),-6-bl*1.2,22+4*so)),mira=tuple(kf(T,(0,(2,-8)),(a[1]-.2,(20,-10),.2),(c[1]+1.2,(22,-6),.3),(c[2]+.1,(4,2),.2))),par=max(parp(T,4),pul(T,c[2]+.12,c[2]+.22,.07)),ceja=(.006,3),ceja2=.016,boca=(oa[0],-.35,oa[2]*.6+.1,.7*(1-min(1,oa[0]*2))),lid=(-8,4,0),R_=K(T,(0,FRB),(a[1]-.1,PIDE(-1),.35),(b[1],FRB,.5)),L_=FLB,pies={-1:((-.12,-.46,0),0),1:((.12,-.44,0),0)})
        v=[]; br=KB(T,(0,B_CARA(T)),(b[1]-.15,B_ALTO(T,1,1.6),.25),(c[1]-.05,B_PUNTA((.5+.35*sn(T*3.4),-.55,.75)),.3),(c[2]-.1,B_CARA(T),.4)); k=.05*oj[0]*sn(T*12)+.12*(ss(b[1]-.12,b[1],T)-ss(b[1]+.12,b[1]+.4,T))
        estira(P,k); P.pon((.06,-.03,.47+bz*.7,4),lean=(-4-3*so,bl*1.3,0),par=max(parp(T,5),su*.98),mira=(-12*(1-su),8),lid=(0,0,0),boca=(max(oj[0],.18),1,0,0),ceja=(.014+.010*so,-9),suelo=tent(T,((12,.72,.4,.9),(168,.72,-.4,.9),(325,.80,.8,1),(215,.80,-.8,1),(292,.80,.5,1)),.8),brazos=((1,br,(1,0,0),.056,.013),(-1,B_MAPA(),(0,-.3,-1),.054,.014))); pon_mapa(MA,(-12+2*sn(T*9),-4,4+2*sn(T*6)))
        j=V((.004*sn(T*13),0,.007*sn(T*16)+.004*sn(T*29)))
        if TOMA=='S3': k=ss(0,2.3,t); camara(V(lz((.62,-2.70,1.50),(.46,-2.45,1.46),k))+j,lz((-.50,.05,1.18),(-.52,.05,1.20),k),35,6,(-.8,-.15,1.3),T,1,.4*sn(T*2.1))
        else: k=ss(0,3.6,t); camara(V(lz((.42,-2.95,1.42),(.30,-2.68,1.38),k))+j,lz((-.33,.05,1.06),(-.31,.02,1.05),k),35,6,(0,-.2,1.1),T,1,.4*sn(T*2.1))
    FRB=P_((-.36,-.18,.05),(.35,-.9,-.35),(.3,.2,-1),'suelta',(-1,.5,.1)); FLB=REP(1)
# ================= COPÁN
elif TOMA in('S5','S6','S7','S8','S9','S10','S11','S12'):
    EX=-.12; copan_real(RAP); cielo(40,138,.14,.9,1.35,4.2,4.0,'#ffeace'); area((-2.2,-4.2,2.4),(0,0,1.1),24,2.4,'#fff0dc'); AV=aves(4,-6,40,22,10,.9,3); oc=[]
    if TOMA in('S5','S6'):
        P=Pulpo(); MA=mapa_de(P); a=fr('Juanchi…'); b=fr('aquí')
        if TOMA=='S5':
            maleta((.60,.12,0),188)
            def pose(f):   # de espaldas, viendo las ruinas
                T=f/FPS; t=T-t0; AV(T); g=ss(.9,1.4,t)
                A.pon(T,(-.42,0,0,176),lean=vivo(T,1,.5),cab=mas(vivo(T),(-6,0,-6+10*ss(.1,.8,t)-32*g)),mira=(-10*g,4),R_=REP(-1),L_=REP(1),pies=PIES,boca=(0,-.3,0,0))
                P.pon((.60,.10,ALM,186),lean=mas(vivo(T,3,.8),(-4,3*sn(T*3),20*g)),boca=(.1,1,0,0),brazos=((1,B_ALTO(T,1,1.2),(1,0,0),.056,.013),(-1,B_MAPA(),(0,-.3,-1),.054,.014)),suelo=tent(T,SUM),alto=.075); pon_mapa(MA)
                k=ss(-.3,2.1,t); camara(lz((.12,-3.15,1.55),(.12,-4.6,1.95),k),lz((.06,2,1.95),(.06,4,2.35),k),30,8,(0,.5,1.4),T)
        else:
            maleta((.56,-.12,0),-9)
            def pose(f):
                T=f/FPS; t=T-t0; AV(T); oa=bo('angel',f,.9,-.45); n=ss(b[1]-.1,b[1]+.4,T); g=ss(a[1]+.35,a[1]+.75,T)
                A.pon(T,(-.48,0,0,14),lean=vivo(T,1,.4),cab=mas(vivo(T,0,.5),(cabl(oa[0],3)-2,-4*g,-22+42*g)),mira=tuple(kf(T,(0,(-10,4)),(a[1]+.15,(20,-10),.18),(b[1]+.1,(6,0),.2),(b[1]+.75,(20,-10),.2))),par=max(parp(T,7),pul(T,b[2]+.12,b[2]+.24,.07)),lid=(-10*g,-4,2),ceja=(.002,3),ceja2=.012*g,boca=(oa[0],-.6,oa[2],.3),R_=K(T,(0,REP(-1)),(b[1]-.15,PIDE(-1),.35)),L_=REP(1),pies=PIES)
                te=n*.8*sn(T*37); P.pon((.56,-.20,ALM,-13),lean=mas(vivo(T,3,.8),(-3+4*n,te,0)),mira=tuple(kf(T,(0,(-8,12)),(a[1]+.3,(-18,16),.2),(b[1]+.2,(16,6),.18),(b[1]+.65,(-18,14),.18))),par=parp(T,8,1.6),lid=(6*n,-4*n,0),boca=(.10+.12*n,1-1.7*n,0,0),ceja=(.012+.016*n,-10-8*n),brazos=((1,KB(T,(0,B_ALTO(T,1,.6)),(b[1],B_CARA(T),.4)),(1,0,0),.056,.013),(-1,B_MAPA(),(0,-.3,-1),.054,.014)),suelo=tent(T,SUM,1+n),alto=.075); pon_mapa(MA,(-10+4*n*sn(T*23),4,-4))
                k=ss(0,3.1,t); camara(lz((.24,-3.55,1.56),(.18,-3.20,1.50),k),lz((.07,0,1.36),(.08,0,1.34),k),34,6.5,(0,-.1,1.3),T)
    elif TOMA=='S7':
        from types import SimpleNamespace as SN
        maleta((.56,-.02,0),-9); m=mat('PielCambio','#7a45c4',.36,coat=.35,bump=.10,bumpe=38); nt=m.node_tree; N=nt.nodes; L=nt.links; b_=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord'); se=N.new('ShaderNodeSeparateXYZ'); no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=7; L.new(tc.outputs['Object'],se.inputs[0]); L.new(tc.outputs['Object'],no.inputs['Vector'])
        def mt(op,a,b): n=N.new('ShaderNodeMath'); n.operation=op; [L.new(x,n.inputs[i]) if hasattr(x,'links') else setattr(n.inputs[i],'default_value',x) for i,x in enumerate((a,b))]; return n
        h_=mt('ADD',mt('ADD',se.outputs['Z'],mt('MULTIPLY',se.outputs['X'],-.35).outputs[0]).outputs[0],mt('MULTIPLY',mt('SUBTRACT',no.outputs[0],.5).outputs[0],.22).outputs[0]); UM=mt('SUBTRACT',h_.outputs[0],-.3); d_=UM.outputs[0]; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=lin('#dc2a1c'); mx.inputs[7].default_value=lin('#7a45c4'); L.new(mt('GREATER_THAN',d_,0.).outputs[0],mx.inputs[0]); L.new(mx.outputs[2],b_.inputs['Base Color']); b_.inputs['Emission Color'].default_value=lin('#ffd45a'); L.new(mt('MULTIPLY',mt('LESS_THAN',mt('ABSOLUTE',d_,0.).outputs[0],.018).outputs[0],4.).outputs[0],b_.inputs['Emission Strength'])
        P=Pulpo(1.0,piel=m); MA=mapa_de(P); G_=Guacamaya(1.22); al=vac('Alas',(0,.02,-.06),P.cu); FA=SN(v=[],cu=al,az=mat('GAzul'),am=mat('GAma'),ro=mat('GRojo')); pl=[]
        for i,(x,l_,mm) in enumerate(((.10,.34,'az'),(.03,.46,'ro'),(.07,.50,'ro'),(.0,.36,'az'),(.13,.40,'ro'))): pl.append(pluma(V((x-.06,.05,.20-.01*i)),V((x*2.2-.13,.10,-.75)),(0,-1,.1),l_,.036,getattr(FA,mm),P.cu,-.08))
        COL=[mat('Ch1','#ffd45a',.4,em=6),mat('Ch2','#ffffff',.4,em=7),mat('Ch3','#7fe9ff',.4,em=5),mat('Ch4','#c58bff',.4,em=5)]; ES=[Tubo('Esp_',COL[i],None,120,8) for i in(0,2,3)]; g=random.Random(12)
        ST=[(estrella(g.uniform(.016,.042),COL[g.randrange(4)],None,(0,0,-9),(0,0,0),.006),g.random(),g.random()*tau,g.uniform(.7,1.3),g.uniform(.3,1.)) for i in range(64)]
        PLU=[(pluma((0,0,0),(0,0,1),(0,-1,0),g.uniform(.12,.18),.022,(FA.ro,FA.am,FA.az,mat('PlV','#7a45c4',.5))[i%4],vac('PluV'),.2),g.random()*tau,g.uniform(.6,1.4),g.random()) for i in range(26)]
        lu=D.lights.new('Pt','POINT'); lu.color=lin('#ffcf70')[:3]; lu.shadow_soft_size=.3; lo=D.objects.new('Pt',lu); S.collection.objects.link(lo); fl=esfera('Flash',(0,0,-9),1,mat('FlashM','#fff3d0',.5,em=9),None); fm=D.materials['FlashM'].node_tree; fo_=next(n for n in fm.nodes if n.type=='OUTPUT_MATERIAL'); lw_=fm.nodes.new('ShaderNodeLayerWeight'); lw_.inputs[0].default_value=.5; iv=fm.nodes.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; fm.links.new(lw_.outputs['Facing'],iv.inputs[1]); pw=fm.nodes.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=4.5; fm.links.new(iv.outputs[0],pw.inputs[0]); em_=fm.nodes.new('ShaderNodeEmission'); em_.inputs[0].default_value=lin('#fff0c4'); em_.inputs[1].default_value=11; tr_=fm.nodes.new('ShaderNodeBsdfTransparent'); mz_=fm.nodes.new('ShaderNodeMixShader'); fm.links.new(pw.outputs[0],mz_.inputs[0]); fm.links.new(tr_.outputs[0],mz_.inputs[1]); fm.links.new(em_.outputs[0],mz_.inputs[2]); fm.links.new(mz_.outputs[0],fo_.inputs['Surface']); BU=1.52   # segundo del cambio
        def pose(f):
            T=f/FPS; t=T-t0; AV(T); sub=ss(.15,.75,t); H_=.10+.30*sub; lo_=t<BU; gi=360*ss(.35,BU,t)*1.0; x0,y0=.56,-.20; pop=0 if lo_ else 1+.22*math.exp(-5*(t-BU))*cs(13*(t-BU))-math.exp(-16*(t-BU))
            oculta(P.root,not lo_)
            if lo_:
                an=ss(.10,.32,t)-ss(.32,.55,t); UM.inputs[1].default_value=-.35+1.75*ss(.42,1.42,t); w=ss(.62,1.35,t); ti=.7*sn(T*60)*ss(.9,BU,t)
                for o in FA.v: D.objects.remove(o,do_unlink=True)
                FA.v=[]; al.scale=(max(.01,1.75*w),)*3; q=.12*sn(T*22)
                if w>.03: Guacamaya.ala(FA,1,(.19,.03,.30+q*.5),(.27,.03,.40+q),(.7,.1,-.6),(0,-1,.1),85,1.15); Guacamaya.ala(FA,-1,(-.19,.03,.30+q*.5),(-.27,.03,.40+q),(-.7,.1,-.6),(0,-1,.1),85,1.15)
                for o in pl: o.scale=(max(.01,w),)*3
                r_=1-.72*w; estira(P,-.22*an+.10*sub*(1-w)+.03*sn(T*30)*w); P.pon((x0,y0,ALM*(1-sub)+(ALM+H_-.10)*sub,-10+gi*(1 if gi<359.9 else 0)),lean=(-6*sub,ti*2,0),mira=(-6,8),boca=(.35+.65*ss(.3,.6,t),1,0,0),ceja=(.014+.014*sub,-10),lid=(8*sub,-4*sub,0),brazos=((1,B_ALTO(T,1,2),(1,0,0),.056*r_+.004,.013*r_+.002),(-1,B_ALTO(T,1,2)*np.array([-1,1,1]),(1,0,0),.056*r_+.004,.013*r_+.002)) ,suelo=tuple((az,l*(1-.55*w),gg,rr) for az,l,gg,rr in tent(T,SUM,2)),alto=.075-.10*sub)
                for o in MA.children: o.hide_render=t>.45
                MA.location=(.02-.8*ss(.1,.5,t),-.375-.5*ss(.1,.5,t),.20+1.2*ss(.1,.5,t)); MA.rotation_euler=(3*t*4,t*9,0); oculta(G_.root,True)
                P.vis=P.tent
            else:
                u=t-BU; oculta(G_.root,False); fl_=.16*sn(T*24)*(1-.6*ss(.7,1.2,u)); G_.root.scale=(max(.01,1.22*pop),)*3; al_=dict(E=(.19,.0,.29+fl_*.5),H=(.30,-.01,.38+fl_),atras=(.5,.1,-1),cara=(0,-1,.1),abre=84)
                G_.pon((x0-.04*u,y0-.03,ALM+.02+.30*(1-ss(.05,.75,u)),-10),lean=(-8+8*ss(.6,1.0,u),4*sn(T*5),0),cab=mas(vivo(T),(-6,6*sn(T*4),-8)),mira=(-12,8),par=pul(t,BU+.62,BU+.74,.07),pico=.75-.35*ss(.7,1.2,u),ceja=(.014,-10),R_={**al_,'E':(-.19,.0,.29+fl_*.5),'H':(-.30,-.01,.38+fl_),'atras':(-.5,.1,-1)},L_=al_,cola=(6*sn(T*7),55))
                for o in MA.children: o.hide_render=True
            ex=ss(BU,BU+.55,t); C=V((x0,y0-.03,ALM+.28)); fu=ss(.25,.8,t)*(1-ss(BU+.05,BU+.5,t))
            for j,E in enumerate(ES):
                f0=(0,2.1,4.2)[j]+T*7.5; Q=[C+V(((.30+.34*(1-.3*q)+.9*ex*.6)*cs(f0+q*7.5),(.30+.30*(1-.3*q)+.5*ex)*sn(f0+q*7.5)*.8,-.42+1.15*q)) for q in np.linspace(0,1,40)]; E.pon(Q,[max(.0002,fu*(.0012+.0085*sn(math.pi*i/39))) for i in range(40)])
            for o,a0,b0,v_,z_ in ST:
                nace=.25+a0*1.1; u=t-nace; p=C+V(((.5+.2*sn(b0*3))*cs(b0+u*5),(.42)*sn(b0+u*5),-.4+(u*1.1+a0*.4)%1.2)) if t<BU else C+V((cs(b0)*v_*1.25*(1-math.exp(-3.4*(t-BU))),sn(b0)*.55*v_*(1-math.exp(-3*(t-BU)))-.15,(z_*1.5-.45)*(1-math.exp(-3*(t-BU)))-.55*(t-BU)**2)); k=(1 if u>0 else 0)*(.55+.45*sn(T*17+b0*5))*(1-ss(BU+.45,BU+1.25,t)); o.location=p; o.scale=(max(.001,k),)*3; o.rotation_euler=(.3*sn(T*5+b0),T*4+b0,.3)
            for o,b0,v_,z_ in PLU:
                u=t-BU+.12; e=o.parent; e.location=C+V((cs(b0)*v_*1.0*(1-math.exp(-3*u)),sn(b0)*.5*v_*(1-math.exp(-3*u))-.2,(.3+.9*z_)*(1-math.exp(-3.5*u))-.42*u*u)) if u>0 else V((0,0,-9)); e.location.z=max(.03,e.location.z) if u>0 else -9; e.rotation_euler=(b0+u*5,u*4*v_,b0)
            br=ss(BU-.35,BU,t)*(1-ss(BU,BU+.55,t)); lu.energy=6+20*ss(.3,1.2,t)*(1-ss(BU+.2,BU+.9,t))+130*br; lo.location=C+V((-.15,-.6,.25)); r=.62*ss(BU-.14,BU+.0,t)*(1-ss(BU+.02,BU+.16,t)); fl.location=C; fl.scale=(max(.0001,r),)*3
            su=ss(.35,.62,t); s2=ss(BU,BU+.2,t); re=ss(BU+.6,BU+1.0,t)
            A.pon(T,(-.52,.05,0,18),lean=(-9*su+5*re,-3*su,0),cab=mas(vivo(T,0,.6),(-4*su,-3*su,12+3*su)),mira=(18,-8+6*sub-6*re),par=max(parp(T,9),pul(t,BU-.02,BU+.10,.05),pul(t,BU+.85,BU+.95,.06)),ceja=(.004+.018*su,-12*su),boca=(.75*su+.15*sn(T*9)*su-.35*re,-.1,.55*su,0),lid=(14*su,-6*su,0),R_=K(T,(0,PIDE(-1)),(t0+.35,SUSTO(-1),.25),(t0+BU+.7,REP(-1),.5)),L_=K(T,(0,REP(1)),(t0+.35,SUSTO(1),.25),(t0+BU+.7,REP(1),.5)),pies={-1:((-.13,.05*su,0),0),1:((.10,-.02,0),0)})
            k=ss(0,1.5,t); k2=ss(BU,BU+.25,t); sh=.03*math.exp(-6*max(0,t-BU))*(t>=BU); camara(V(lz(lz((.16,-3.62,1.48),(.16,-3.42,1.42),k),(.14,-3.70,1.46),k2))+V((sh*sn(T*70),0,sh*cs(T*83))),lz((.08,0,1.30),(.11,0,1.27),k),34,7,(.2,-.1,1.2),T)
        SUSTO=lambda s:P_((s*.36,-.20,.42),(s*.35,-.3,1),(-s*.25,-1,.1),'abierta',(s*.85,.4,-.8))
    else:
        maleta((.78,.18,0),-16); G_=Guacamaya(1.12); a=fr('Pero mira'); b=fr('¿Por qué me'); c=fr('Porque'); c2=fr('Yo resp'); c3=fr('y a veces'); d=fr('¡Pero sona'); e_=fr('Sueno'); e2=fr('Por eso')
        cp=pa('comprueba',e2[1]-.1)
        BR=P_((.30,.24,.10),(.3,-.6,-.6),(-1,0,-.3),'suelta',(1,.8,.1))
        ABR=lambda k: dict(E=(.19,.03,.27+.02*k),H=(.29,.05,.36+.05*k),atras=(.6,.3,-.8),cara=(0,-1,.1),abre=80)
        PEG=dict(E=(.165,.025,.165),H=(.170,.035,.065),atras=(-.05,1,-.35),cara=(1,-.25,0),abre=40)
        def KA(T,*k):
            r=dict(k[0][1])
            for q in k[1:]:
                u=ss(q[0],q[0]+(q[2] if len(q)>2 else .3),T); r={n:(lz(r[n],q[1][n],u) if hasattr(r[n],'__len__') else r[n]+(q[1][n]-r[n])*u) for n in r}
            return r
        def pose(f):
            T=f/FPS; t=T-t0; AV(T); oa=bo('angel',f,1.0,-.45); op=abre('juanchi',f); en=ss(d[1]-.15,d[1]+.1,T)*(1-ss(d[2]+.2,d[2]+.7,T)); q1=ss(b[1]-.1,b[1]+.25,T); pi=ss(a[1]+.2,a[1]+.5,T)*(1-ss(a[2],a[2]+.3,T)); ve=ss(c3[1]+.4,c3[1]+.9,T)*(1-ss(d[1]-.3,d[1],T)); co=ss(cp[0]-.1,cp[0]+.2,T)
            fin=ss(e2[2],e2[2]+.35,T)
            A.pon(T,(-.24,0,0,6),lean=mas(vivo(T,1,.4),(-3*en,0,0)),sube=0,cab=mas(vivo(T,0,.6),(cabl(oa[0],4)-3+3*fin,-3-3*q1+3*en,20-8*pi-3*en)),mira=tuple(kf(T,(0,(18,-2)),(a[1]+.8,(-2,8),.25),(a[2]-.1,(20,-2),.2),(e2[1]+.1,(22,0),.2),(e2[2]+.05,(6,-4),.25))),par=max(parp(T,11),pul(T,a[2]+.08,a[2]+.2,.07),pul(T,e2[2]+.15,e2[2]+.3,.08)),ceja=(.010+.008*q1-.004*en,-9+22*en),ceja2=.010*(1-en),boca=(max(oa[0],0),-.5+.6*fin,oa[2],.4*(1-min(1,oa[0]*2))),lid=(4-6*en,-3,6-10*en),
                R_=K(T,(0,CEL),(b[1]-.1,PIDE(-1),.3),(c[1],REP(-1),.5),(d[1]-.15,ALTO(-1),.22),(d[2],REP(-1),.4),(e2[2],CADERA(-1) if 0 else PIDE(-1),.4)),L_=BR,pies=PIES)
            bb=A.M@V((.318,-.050,.026)); hop=.0; al=KA(T,(0,ABR(.5)),(a[1]+.15,dict(E=(.20,.0,.30),H=(.31,.03,.44),atras=(.8,.2,-.4),cara=(0,-1,.1),abre=74),.25),(a[2],PEG,.35),(c2[1]-.05,ABR(.2+.5*sn(T*6)),.3),(c3[1]+.3,PEG,.4),(e_[1]+.1,ABR(.3),.3),(e_[2],PEG,.3),(cp[0]-.12,dict(E=(.19,-.03,.28),H=(.28,-.08,.40),atras=(.7,.2,-.6),cara=(0,-1,.1),abre=60),.22),(e2[2],PEG,.4))
            G_.pon((bb.x,bb.y,bb.z,-10),lean=mas(vivo(T,2,.8),(3-3*op,4+3*sn(T*3.3),0)),cab=mas(vivo(T,4),(2-7*op+10*ve,-2+8*ve-6*co,-10+20*pi+14*co*(1-fin))),mira=tuple(kf(T,(0,(-18,8)),(a[1]+.5,(16,12),.2),(a[2]-.2,(-18,8),.2),(c3[1]+.35,(4,-14),.3),(d[1]-.1,(-18,8),.2),(cp[0]-.05,(4,0),.2),(e2[2],(-18,8),.25))),par=max(parp(T,12,2.2),pul(T,c[1]-.12,c[1]-.02,.06)),pico=min(1,op*1.05),ceja=(.010+.006*co,-8-10*ve),lid=(2,0,0),L_=al,cola=(10+3*sn(T*2),70))
            if TOMA=='S8': k=ss(0,3,t); camara(lz((.30,-3.55,1.52),(.22,-3.30,1.50),k),lz((.18,0,1.46),(.14,0,1.42),k),34,6.5,(0,-.1,1.3),T)
            elif TOMA=='S9': k=ss(0,2.2,t); camara(lz((.06,-2.35,1.50),(.04,-2.15,1.50),k),lz((-.04,0,1.33),(-.05,0,1.34),k),36,6,(-.2,-.2,1.4),T)
            elif TOMA=='S10': k=ss(0,6,t); camara(lz((.36,-2.30,1.42),(.34,-1.90,1.40),k),lz((.04,0,1.25),(.05,0,1.27),k),36,6,(.15,-.15,1.3),T)
            elif TOMA=='S11': k=ss(0,.35,t); camara(lz((-.10,-2.6,1.45),(-.12,-2.35,1.45),k),lz((-.06,0,1.32),(-.08,0,1.32),k),35,6,(-.2,-.2,1.4),T)
            else: k=ss(0,5.2,t); camara(lz((.34,-3.15,1.40),(.28,-2.65,1.40),k),lz((.14,0,1.24),(.12,0,1.28),k),34,6.5,(.05,-.15,1.3),T)
        CEL=P_((-.34,-.27,.22),(-.45,-.8,.45),(.2,.4,1),'abierta',(-1,.5,-.5))
# ================= CEDEÑO
else:
    EX=.12; cedeno_real(RAP); cielo(3.2,-17,.15,1.0,.80,3.7,3.6,'#ff9c4e',col_nube=('#8a5360','#ffae72'),halo=1.5,est=(.55,1.5,0),tinte='#ffb27c'); area((-1.9,-4.0,2.6),(-.05,0,1.0),150,2.6,'#ffe0c4'); area((2.8,-3.0,1.8),(0,0,1),24,2,'#ffc9a0'); AV=aves(6,-14,60,14,12,.9,5); G_=Guacamaya(1.25); a=fr('¿Cruz'); b=fr('y la playa'); c=fr('Esta sí')
    def en_mano(o,g,s,d,v=(0,0,0),rot=(0,0,0)): T,de,pa_=g.mw[s]; o.location=T+de*d[0]+pa_*d[1]+V(v); o.rotation_euler=[R(x) for x in rot]; return o
    CO_=LG.coco(); ma=mat('MadT_','#7a5a44',.9,bump=.7,bumpe=14,ruido=.3); loft('Tocon',suaviza([(-.05,.27,.26,0),(.05,.23,.22,0),(.30,.19,.185,0),(.44,.20,.195,0)],14),ma,None,30,loc=(.46,-.12,0)); cil('TocT',(.46,-.12,.445),.185,.02,mat('MadT2','#c99a6c',.85,ruido=.25,bumpe=12)); maleta((.98,.55,.03),24)
    TOMAR=P_((-.25,-.34,.27),(.55,-.8,.15),(.7,.45,0),'toma',(-1,.2,-.7)); BEBE=P_((-.13,-.33,.40),(.62,-.7,.25),(.7,.55,0),'toma',(-1,.1,-.6)); PEG=dict(E=(.165,.025,.165),H=(.170,.035,.065),atras=(-.05,1,-.35),cara=(1,-.25,0),abre=40)
    def pose(f):
        T=f/FPS; t=T-t0; AV(T); lib.MAR(T); muta('MarR',(.12*T,.05*T,.35*T)); oa=bo('angel',f,1,-.15); op=abre('juanchi',f)
        for o,top,i in lib.PALMAS:
            q=Euler((R(1.3*sn(T*1.1+i)),R(1.8*sn(T*.9+i*1.3)),R(1.0*sn(T*1.4+i))),'XYZ').to_matrix().to_4x4(); o.matrix_world=Matrix.Translation(top)@q@Matrix.Translation(-top)
        n=ss(b[1]-.3,b[1]+.1,T); ri=ss(c[2]+.05,c[2]+.55,T); mu=ss(a[1]-.35,a[1]+.05,T)
        A.pon(T,(-.46,0,.058,14),lean=mas(vivo(T,1,.5),(-2,0,0)),cab=mas(vivo(T,0,.7),(cabl(oa[0],4)-4*ri,5-6*n,-26+40*mu)),mira=tuple(kf(T,(0,(-14,2)),(a[1]-.4,(18,-10),.25),(b[1],(-4,4),.25),(b[1]+.9,(18,-10),.25),(c[2]+.9,(-10,2),.4))),par=max(parp(T,14),pul(T,b[2]+.1,b[2]+.22,.07)),ceja=(.008+.008*mu,-6),ceja2=.012*mu*(1-ri),boca=(max(oa[0],.12*ri),-.3+1.1*ri,oa[2],.6*(1-ri)*(1-min(1,oa[0]*2))),lid=(-4,3+4*ri,4),R_=K(T,(0,TOMAR),(c[2]+.95,BEBE,.5)),L_=K(T,(0,REP(1)),(b[1]-.05,PIDE(1),.35),(b[2]+.2,REP(1),.5)),pies=PIES); en_mano(CO_,A,-1,(.075,.088),(0,0,.015),(0,0,20))
        br=ss(c[1]-.05,c[1]+.2,T); fl=.10*sn(T*16)*pul(T,c[2],c[2]+.6,.12); ab=dict(E=(.19,.0,.25+fl*.5),H=(.30,.0,.34+fl),atras=(.35,.2,-1),cara=(0,-1,.1),abre=76); izq=lambda d:{**d,**{k:(-d[k][0],*d[k][1:]) for k in('E','H','atras')}}; mz=lambda u:{k:(lz(PEG[k],ab[k],u) if hasattr(PEG[k],'__len__') else PEG[k]+(ab[k]-PEG[k])*u) for k in PEG}
        G_.pon((.46,-.14,.455+.05*sn(math.pi*ss(c[2]+.02,c[2]+.35,T)),-12),lean=mas(vivo(T,2,.8),(-4-5*br,3*sn(T*2.6),0)),cab=mas(vivo(T,4),(-2-6*op-4*br,6*sn(T*1.7),-10)),mira=tuple(kf(T,(0,(-14,8)),(a[1]+.4,(2,2),.3),(b[1]+.2,(12,8),.3),(b[2],(-16,10),.25))),par=max(parp(T,15,2.4),pul(T,b[2]+.28,b[2]+.40,.07)),pico=min(1,max(op,.45*ri)),ceja=(.008+.008*br,-6),lid=(0,3*ri,0),L_=mz(ss(c[1]-.12,c[1]+.18,T)),R_=izq(mz(ss(c[2]-.05,c[2]+.2,T))),cola=(8+4*sn(T*2),72))
        if TOMA=='S13': k=ss(-.4,4.8,t); camara(lz((.20,-4.75,1.72),(.14,-3.70,1.48),k),lz((-.10,0,1.62),(-.04,0,1.40),k),33,6.5,(0,-.1,1.2),T)
        else: z=ss(c[2]+.3,t1,T); camara(lz((.36,-2.95,1.34),(.10,-4.75,1.80),z),lz((.16,0,1.18),(-.12,0,1.66),z),33,6.5,(.2,-.1,1.2),T)
