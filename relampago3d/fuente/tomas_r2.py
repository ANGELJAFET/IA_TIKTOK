"""R19 (en r1) y R23 a R40"""
from tomas_r1 import *
from mundo_r import *
def z_(x,y): return suelo_z(x,y)+.01
def alba(): RL.cielo(7,238,.20,.95,1.25,7.,3.4,'#ffc08c',col_nube=('#b58fc0','#ffc9a8'),tinte='#ff9fa6')
AGUA=dict(col=('#2a4d70','#7f94b4'),bru='#edc0bd',Lb=420)
@toma('R23')
def _(d):
    C=Carrera([(.45,-50,230,9,.8),(1.25,30,260,6,.6)],mas=20,dobles=4,casas=False,fondo=0,n_ag=560); K=Cam(); llave((0,8,1),500,'#ffcf9c',(3,-6,7),6)
    def an(t): C.an(t,3.6); C.timon(C.g,t,(3,0,-6)); C.g.boc(1.1,.7+.3*sn(t*9),.09); C.g.cejas(.8,.3); K.va(t/d,((4.6,-6.5,6.2),(-.3,9.5,.2),25),((3.2,-8.2,7.6),(-.3,10.5,.2),25),(0,5,1),9,t=t); return .2
    return an
PJ=[(-.93,3.7,-86,1),(.98,4.2,-95,4),(-.2,8.6,-90,3),(-4.2,8.4,-80,2),(3.8,9.2,-99,0),(-2.2,13,-88,5),(2.2,13.5,-92,1)]
@toma('R24')
def _(d):
    C=Carrera([(.12,20,230,12,.8)],n=7,luz_=False,casas=False,C=PJ,dobles=0); K=Cam(); llave((0,3.2,1.),170,'#ffdcb8',(-.6,-3.2,1.2),1.6)
    def an(t): C.an(t); K.va(t/d,((.05,-2.0,1.75),(.02,4.2,1.12),28),((.05,-1.7,1.65),(.02,4.2,1.10),28),(0,3.4,1.2),6,t=t,mano=.02); return .15
    return an
@toma('R25')
def _(d):
    C=Carrera([(.0,-14,230,6,.8)],n=7,luz_=False,casas=False,C=PJ,dobles=0,quien=(5,6)); K=Cam(); llave((0,3.2,1.),170,'#ffdcb8',(-.6,-3.2,1.2),1.6)
    def an(t): C.an(t); K.va(t/d,((-.5,.1,1.35),(-.62,4.2,1.22),31),((-.5,.4,1.35),(-.62,4.2,1.22),31),(-.9,3.0,1.3),5,t=t,mano=.03); return .15
    return an
# ------------------------------------------------ la otra orilla
GN=[('p',.50,-3.0),('c',1.72,-2.5),(1,-1.78,-1.85),(2,-.42,-1.55),(4,.98,-1.0),(0,2.75,-1.2),(3,-2.6,-1.3)]
LUZ_=(-.80,-4.0)
def corro(ag,ola_=False,lan=True):
    orilla(); G=[(papa() if k=='p' else chela() if k=='c' else vecino_p(k,0,0,0),x,y,i) for i,(k,x,y) in enumerate(GN)]; B=[Lancha(ag,x,2.75+.2*i,84+8*i,i,sem=i) for i,x in enumerate((-3.9,-1.7,.6,3.0))] if lan else []; return luz(),G,B
def hacia(x,y,X,Y): return math.degrees(math.atan2(X-x,-(Y-y)))
def regana(w,t,i,k=1):
    """el dedo que regaña"""
    s=1 if i%2 else -1; W=max(1,w.w); a=sn(t*9+i*1.7)
    if w.root.name.startswith('Papa'): jarras(w)
    elif w.w>1.6: w.boc(-.6,.35+.5*abs(sn(t*8+i)),.075); jarras(w)
    else: w.mano(s,(s*.36*W**.4,-.38-.03*a,.40+.06*a),(s,.2,-.4)); w.mano(-s,(-s*.38*w.w**.5,-.10,.05),(-s,.4,-.1))
    w.cejas(-.3,1.25); w.boc(-.6,.35+.5*abs(sn(t*8+i)),.075)
@toma('R26')
def _(d):
    ag=Lago(0,4,460); g,G,B=corro(ag); ci=Cielo([(.5,-30,230,6,.8)],-8,17,1.0); K=Cam(); llave((-.4,-3.9,1.),120,'#ffd9b0',(-1.2,-3.2,1.2),1.6); llave((1.,-2.6,1.2),100,'#ffd9b0',(-.9,-3.,1.))
    def an(t):
        ci.an(t); ag.an(t); [b.an(t) for b in B]; pon(g,*LUZ_,z_(*LUZ_),62,cab=(6,0,-16),oj=(-.1,-.1),cej=(.5,-.9),bo=(-.7,0)); vida(g,t); cola_(g,t); [g.mano(s,(s*.10,-.36,.04),(s,.2,-.4)) for s in(-1,1)]
        for w,x,y,i in G: a=max(-62,min(62,hacia(x,y,*LUZ_))); pon(w,x,y,z_(x,y),a,cab=(10+3*sn(t*8+i),0,0),oj=(0,-.5)); vida(w,t,i); regana(w,t,i)
        K.va(t/d,((-.1,-8.6,2.0),(.05,2,1.70),27),((-.1,-8.1,1.9),(.05,2,1.70),27),(0,-3.4,1.3),7,t=t,mano=.006); return .15
    return an
@toma('R27')
def _(d):   # desde el agua: ella mira por encima de todos
    ag=Lago(0,4,300); orilla(); monte(); g=luz(); W=[(papa(),.62,-2.75),(vecino_p(2,0,0,0),-1.12,-2.6)]; ci=Cielo([(d*.62,150,-260,9,1.1)],174,17,1.05); K=Cam(); [palma_(x,y,s) for x,y,s in((-2.9,-9.5,1),(2.6,-10.5,2),(.4,-12,4))]; llave((-.2,-4,1.),110,'#cfd0ff',(.9,3.2,1.6),1.6); ll=llave((-.2,-4,1.),1,'#e6dcff',(-.3,3.4,3.),2.)
    def an(t):
        e=ci.an(t); ag.an(t); u=ss(d*.42,d*.66,t); pon(g,-.20,-4.0,z_(-.2,-4),180,cab=(4-22*u,0,0),oj=(0,-.3+1.2*u),cej=(.4+.8*u,-.9),bo=(-.6+.4*u,.9*u,.08)); vida(g,t,0,0); cola_(g,t); [g.mano(s,V((s*.10,-.36,.04)).lerp(V((s*.42,-.16,.12)),u),(s,.2,-.4)) for s in(-1,1)]; ll.data.energy=75+260*e
        for i,(w,x,y) in enumerate(W): pon(w,x,y,z_(x,y),hacia(x,y,-.2,-4),cab=(10+3*sn(t*8+i),0,0)); regana(w,t,1-i)
        K.va(t/d,((-.10,.35,1.75),(-.20,-5,1.72),30),((-.14,-.35,1.62),(-.20,-5,1.86),32),(-.2,-3.8,1.4),4.5,t=t,mano=.006); return .15+.1*e
    return an
def palma_(x,y,s):
    from palma_r import palma
    palma(x,y,suelo_z(x,y)-.05,4.2+.5*s,(.5*(-1)**s,.2),s,1.)
@toma('R28')
def _(d):   # la ola sube detrás
    ag=Lago(0,4,520,1.6); g,G,B=corro(ag); ola(H=16); O=[o for o in lib.S.collection.objects if o.name.startswith('Ola') or (o.name.startswith('Go') and o.type=='MESH')]; e0=vac('EjO',(0,26,0)); K=Cam()
    for o in O: o.parent=e0; o.location=V(o.location)-V((0,26,0)) if not o.name.startswith('Ola') else V((0,-26,0))
    ci=Cielo([(.15,-24,190,6,1.),(1.15,20,210,9,1.)],-8,22,1.05,k0=.75,claro=.12); llave((-.4,-3.9,1.),130,'#ffd9b0',(-1.2,-3.2,1.2),1.6); llave((1.,-2.6,1.2),90,'#ffd9b0',(-.9,-3.,1.)); luzO=area((0,8,16),(0,24,9),5200,18,'#8fa6ff')
    def an(t):
        e=ci.an(t); ag.an(t); [b.an(t,k=1+1.5*ss(.3,1.5,t)) for b in B]; u=ss(-.2,d*.85,t); e0.scale=(1,1,.04+1.30*u); e0.location=(0,30-6*u,-1.2*(1-u)); a=ss(.25,.7,t); pon(g,*LUZ_,z_(*LUZ_),118+20*a,cab=(-14*a,0,-10*a),oj=(.2,.9),cej=(1.1,-.9),bo=(-.2,1.2*a,.095)); cola_(g,t,1.4); g.mano(-1,V((-.42,-.12,.10)).lerp(V((-.40,-.34,.60)),a),(-1,.2,-.4)); g.mano(1,(.42,-.10,.12))
        for w,x,y,i in G: r=max(-62,min(62,hacia(x,y,*LUZ_))); pon(w,x,y,z_(x,y),r,cab=(10+3*sn(t*8+i),0,0),oj=(0,-.5)); vida(w,t,i); regana(w,t,i)
        K.va(t/d,((-.05,-8.2,1.70),(.05,2,1.95),26),((-.05,-8.5,1.55),(.05,2,3.25),25),(0,-3.4,1.3),7,t=t,mano=.012*u+.003); return .1
    return an
@toma('R29')
def _(d):   # todos se voltean
    ag=Lago(0,4,300); orilla(); monte(); ci=Cielo([(.02,155,-260,9,1.1),(.55,190,-240,6,1.)],174,17,1.05); K=Cam(); [palma_(x,y,s) for x,y,s in((-3.4,-10,1),(3.0,-10.5,2),(.4,-12,4))]; F=[(papa(),.94,-3.40),(chela(),-1.86,-3.75),(vecino_p(2,0,0,0),2.05,-4.5),(vecino_p(1,0,0,0),-.55,-4.95),(vecino_p(4,0,0,0),.75,-5.15),(vecino_p(3,0,0,0),-2.3,-5.2),(vecino_p(0,0,0,0),1.9,-6.0)]; g=luz(); llave((0,-3.6,1.2),430,'#d6d6ff',(.6,3.6,2.0),2.4)
    def an(t):
        ci.an(t); ag.an(t); K.va(t/d,((-.12,.6,2.0),(-.12,-6,1.62),24),((-.12,1.1,2.45),(-.12,-6,1.72),24),(0,-3.6,1.4),6,t=t,mano=.025)
        for i,(w,x,y) in enumerate(F): u=ss(.02+.05*i,.24+.05*i,t); pon(w,x,y,z_(x,y),hacia(x,y,-.15,-3.4) if False else (180+(60 if x>0 else -60)*(1-u)),cab=(-16*u,0,0),oj=(0,.8),cej=(1.2*u,-.9),bo=(-.3,1.45*u,.12)); bocota(w,(.90+.08*sn(t*23+i))*u,.10,.080 if w.w<1.6 else .075); [w.mano(s,(s*.45*max(1,w.w),-.15,.10+.48*u),(s,.2,-.2)) for s in(-1,1)]
        pon(g,-.30,-3.30,z_(-.30,-3.30),176,cab=(0,0,14*ss(.3,.5,t)-6),oj=(.5,.3),cej=(.6,.3),bo=(.4,0)); vida(g,t,0,0); cola_(g,t); g.mano(1,V((.40,-.1,.06))); g.mano(-1,(-.38,-.40,.44),(-1,.2,-.4)); return .15
    return an
# ------------------------------------------------ el amanecer
LEJ=((-8.2,20.5,24,4.),(-3.1,23,10,4.),(2.6,24,-6,4.2),(7.9,21.5,-22,4.),(12.8,26,-20,4.),(-13.2,25,30,4.))
def pueblo_lejos(ag,sillas=((-.55,1.9),(.75,3.6),(-1.6,4.8),(1.9,6.2),(-.4,7.4),(-3.2,8.5),(3.0,9.6))):
    for i,(x,y,rz,w) in enumerate(LEJ): palafito(x,y,rz,w,3.,CASAS[i],sem=i+3,luz=False,cosas=True)
    campanario(-.3,19,0,False); r=random.Random(5); S=[(silla(['#c8553f','#2f7f7a','#d99a2f','#3c6ea5'][i%4],None,(x,y,.05),(0,0,0),1.25,i),x,y,r.uniform(-60,80),r.uniform(-30,30),r.uniform(0,360),i) for i,(x,y) in enumerate(sillas)]
    def an(t):
        for o,x,y,a,b,c,i in S: o.location=(x,y,.05+ag.z(x,y)); o.rotation_euler=(R(a+4*sn(t*1.6+i)),R(b+4*sn(t*1.2+i)),R(c+3*t))
    return an
def gente_atras(L): return [(papa() if k=='p' else chela() if k=='c' else vecino_p(k,0,0,0),x,y,rz,i) for i,(k,x,y,rz) in enumerate(L)]
@toma('R30')
def _(d):   # de espaldas, todos en la orilla viendo el pueblo
    alba(); sol((.55,.75,-.30),2.6,'#ffc79a',8); orilla(); ag=Lago(0,2,480,.9,**AGUA); P=pueblo_lejos(ag); G=gente_atras((('p',.52,-3.3,176),('c',1.78,-2.9,184),(2,-1.45,-2.8,172),(4,3.32,-2.6,190),(3,-2.62,-2.5,168))); g=luz(); K=Cam(); llave((0,-4,1.),70,'#ffe4cc',(-1.2,-3.6,2.4),2.)
    def an(t):
        ag.an(t); P(t); pon(g,-.42,-3.55,z_(-.42,-3.55),178,cab=(-4,0,6*sn(t*.9))); cola_(g,t); baja(g)
        for w,x,y,rz,i in G: pon(w,x,y,z_(x,y),rz,cab=(-3,0,7*sn(t*.8+i))); vida(w,t,i); baja(w)
        K.va(t/d,((.0,-9.4,2.7),(.0,6,2.0),27),((.0,-8.6,3.0),(.0,6,1.9),28),(0,4,1.3),7,t=t); return .5
    return an
def dia_(): alba(); sol((.5,.75,-.32),3.6,'#ffc79a',8)
@toma('R31')
def _(d):
    dia_(); m=vacio(dia=True); K=Cam()
    def an(t): m(t); K.va(t/d,((.25,1.2,1.7),(.15,20,2.5),27),((.15,5.0,1.75),(.15,24,2.9),28),(.1,14,2),9,t=t); return .7
    return an
@toma('R32')
def _(d):
    dia_(); m=vacio(dia=True); K=Cam()
    def an(t): m(t); K.va(t/d,((.5,.2,1.15),(-.25,6,.35),30),((.1,.7,1.05),(-.35,6,.45),30),(-.3,3.2,.2),4,t=t); return .7
    return an
@toma('R33')
def _(d):
    alba(); orilla(); monte(); g=luz(); K=Cam(); [palma_(x,y,s) for x,y,s in((-2.6,-10,1),(2.4,-10.5,2),(.2,-12.5,4))]; sol((-.35,-.85,-.35),3.6,'#ffcfa4',6); llave((0,-3.4,1.2),50,'#ffe4cc',(-.8,3.,1.2),1.6); W=gente_atras(((2,1.25,-5.3,170),(4,-1.45,-5.6,188)))
    def an(t):
        u=ss(.5,1.1,t); pon(g,0,-3.4,z_(0,-3.4),180,cab=(-2-4*u,0,4),oj=(0,.2+.2*u),cej=(.3+.8*u,-.6),bo=(-.3+.5*u,.45*u,.065)); vida(g,t); cola_(g,t); baja(g)
        for w,x,y,rz,i in W: pon(w,x,y,z_(x,y),rz,cab=(-3,0,6*sn(t+i))); vida(w,t,i); baja(w)
        K.va(t/d,((.12,.2,1.95),(.02,-5,1.78),33),((.08,-.7,1.85),(.02,-5,1.80),34),(0,-3.2,1.7),4.5,t=t); return .5
    return an
@toma('R34')
def _(d):   # recorre las caras de todos
    alba(); orilla(); monte(); K=Cam(); [palma_(x,y,s) for x,y,s in((-6,-10,1),(-2.4,-11,3),(2.2,-10.5,2),(6,-11,4))]; sol((-.35,-.85,-.35),3.6,'#ffcfa4',6); llave((0,-3.4,1.2),160,'#ffe4cc',(-.8,4.,1.6),4.)
    L=((3,-4.75,-4.1),(0,-3.55,-3.7),('c',-2.25,-3.5),(1,-1.10,-3.75),('p',.98,-3.5),(4,2.12,-3.85),(2,3.45,-3.6),(5,4.75,-4.0),(6,-4.1,-5.2),(7,-1.7,-5.3),(3,.45,-5.3),(1,2.7,-5.4)); G=gente_atras([(k,x,y,180) for k,x,y in L]); g=luz()
    def an(t):
        k=ss(-.2,d*.80,t); X=3.6-3.6*k
        for w,x,y,rz,i in G: u=ss(1.2+.09*i,1.7+.09*i,t); pon(w,x,y,z_(x,y),180,cab=(-2,0,(18 if x<-.1 else -18)*u*(abs(x)<3)+5*sn(t+i)),oj=(0,.1),cej=(.4+.5*u,-.6),bo=(-.2+.2*u,.35*u,.06)); vida(w,t,i); baja(w)
        pon(g,-.16,-3.22,z_(-.16,-3.22),180,cab=(0,0,-14+14*k),oj=(0,.1),cej=(.6,-.5),bo=(.2+.9*k,.2*k,.075)); vida(g,t); cola_(g,t); baja(g)
        K.va(1,((X+.05,1.6,2.0),(X,-5,1.62),29),((X+.05,1.6-.9*k,2.0),(X,-5,1.62),29),(X,-3.4,1.5),6,t=t); return .5
    return an
def escena_abrazo():
    alba(); sol((.55,.75,-.30),1.2,'#ffc79a',10); orilla(); ag=Lago(0,2,480,.9,**AGUA); P=pueblo_lejos(ag); G=gente_atras((('c',1.95,-.75,190),(2,-2.1,-.9,170),(4,2.75,-1.6,196),(3,-2.9,-1.7,164))); llave((0,-4,1.),90,'#ffe4cc',(-1.2,-3.6,1.4),2.); return ag,P,G,papa(),luz()
def resto(G,t): 
    for w,x,y,rz,i in G: pon(w,x,y,z_(x,y),rz,cab=(-2,0,6*sn(t*.8+i))); vida(w,t,i); baja(w)
@toma('R35')
def _(d):
    ag,P,G,p,g=escena_abrazo(); K=Cam()
    def an(t):
        ag.an(t); P(t); resto(G,t); v=hb('R35',t); pon(p,.62,-3.75,z_(.62,-3.75),-30,cab=(17+2*v,0,-22),oj=(-.5,-.6),cej=(.8,-1.),bo=(-.3,.75*v,.065)); vida(p,t); p.mano(-1,(-.12,-.40,.10),(-1,.2,-.4)); p.mano(1,(.12,-.40,.10),(1,.2,-.4)); pon(g,-.62,-4.0,z_(-.62,-4.0),30,cab=(-13,0,22),oj=(.6,.5),cej=(.6,-.6),bo=(.1,0)); vida(g,t,.6); cola_(g,t); baja(g)
        K.va(t/d,((-.02,-7.3,2.7),(.02,2,1.95),31),((-.02,-7.0,2.6),(.02,2,1.95),31.5),(0,-3.8,1.6),6,t=t); return .5
    return an
@toma('R36')
def _(d):
    ag,P,G,p,g=escena_abrazo(); K=Cam()
    def an(t):
        ag.an(t); P(t); resto(G,t); u=ss(.15,.95,t); x,rz=mezcla((.62,-30),(.50,-14),u); pon(p,x,-3.75,z_(x,-3.75),rz,cab=(15,0,-20),oj=(-.6,-.6),cej=(.7,-.8),bo=(-.3+1.3*u,.15*u)); vida(p,t); a=V((-.42,-.14,.10)).lerp(V((-.455,-.11,.215)),u); p.mano(-1,a,(-.8,.3,-.6)); p.mano(1,(.38,-.12,.06))
        X,RZ=mezcla((-.62,30),(-.50,12),u); pon(g,X,-4.0,z_(X,-4.0),RZ,cab=(-13,0,22),oj=(.6,.5),cej=(.6,-.5),bo=(.1+1.*u,.3*u)); vida(g,t,.6); cola_(g,t); baja(g)
        K.va(t/d,((-.05,-7.4,3.1),(.0,2,1.95),28),((-.05,-8.6,4.1),(.0,2,2.0),26),(0,-3.8,1.4),7,t=t); return .5
    return an
# ------------------------------------------------ otra vez de noche
FILA=[('c',1.92,.55),('p',.62,.35),(2,-1.66,.45),(1,3.32,.40),(3,-2.80,.55),(4,-1.05,1.75),(0,1.20,1.75)]
def noche_fila(rayos,cz):
    ag=Lago(0,-2,380); [palafito(x,y,rz,w,3.2,CASAS[c],sem=5+i) for i,(x,y,rz,w,c) in enumerate(((-5.5,7.7,14,4.,2),(.2,8.6,0,4.4,0),(5.9,7.8,-14,4.,5)))]; pasarela((-4.6,1.0),(4.8,1.0),3.0,sem=4,baranda=False); G=gente_atras([(k,x,y,0) for k,x,y in FILA]); return ag,Cielo(rayos,*cz,1.05),G,luz()
def miran(G,g,t,k=1.,u=1.):
    for w,x,y,rz,i in G: pon(w,x,y,sup(0),-5*x,cab=(-22*u+2*sn(t+i),0,5*sn(t*.7+i)),oj=(.1*sn(t+i),.8*u),cej=(.4+.6*u,-.6),bo=(.2-.3*u,(.5+.12*sn(t*1.7+i))*u*k,.065)); vida(w,t,i,.7); baja(w)
    pon(g,-.56,.05,sup(0),2,cab=(-20*u,0,4),oj=(0,.8*u),cej=(.7,-.4),bo=(1.,.3*u,.075)); vida(g,t,.4,.7); cola_(g,t); baja(g)
@toma('R37')
def _(d):
    ag,ci,G,g=noche_fila([(.35,-22,230,9,1.),(1.25,26,230,6,1.)],(-6,24)); K=Cam(); llave((0,.4,2.4),230,'#ffd2a0',(-1.,-3.4,.4),2.4)
    def an(t): ci.an(t); ag.an(t); miran(G,g,t,1.,ss(.1,.6,t)); K.va(t/d,((.0,-7.0,1.9),(.0,1.,2.75),26),((.0,-6.5,1.7),(.0,1.,2.95),26),(0,.2,2.3),7,t=t); return .15
    return an
@toma('R38')
def _(d):
    ag,ci,G,g=noche_fila([(.08,-22,230,12,1.1),(.62,26,230,6,1.),(1.15,-10,230,9,1.1)],(-6,24)); K=Cam(); llave((0,.4,2.4),120,'#ffd2a0',(-1.,-3.4,.4),2.4); f=llave((0,.3,2.5),1,'#dcd6ff',(.6,-3.6,2.4),2.4)
    def an(t): e=ci.an(t); f.data.energy=20+520*e; ag.an(t); miran(G,g,t,1.3); K.va(t/d,((.08,-3.7,2.10),(.05,1.,2.52),31),((.05,-3.3,2.02),(.05,1.,2.55),31),(0,.1,2.4),5,t=t); return .15
    return an
class Final:
    def __init__(s):
        s.ag=Lago(0,0,520,1.,estelas=[(0,1.0,-84,10)]); pueblo_lago(True,False,True); s.ci=Cielo([(.0,24,190,12,1.1)],4,20,1.0,.2); s.B=Lancha(s.ag,0,-1.3,-84,'#c9482f',2.55,.95,**{}) if False else None
        s.o=lancha_((.0,-1.3,.03),-84,'#c9482f','#f4d06a',2.55,.95,bancas=(-1.62,),faro=34,mrz=-34,bz=.075); s.ag.hueco(s.o,2.55,.95); s.v=v=Vaca(True,True); v.root.parent=s.o; v.root.location=(-1.60,.0,-.118); v.root.rotation_euler[2]=R(90); v.mano(-1,(-.455,.33,-.045),(-1,.2,.2)); s.luz=llave((0,.3,1.3),130,'#efe4ff',(1.2,-3.2,1.2))
    def an(s,t,y,fij=.72):
        s.ci.fijo=max(fij,s.ci.f(t)); s.ci.an(t); s.ag.an(t,(0,1.5)); L=Lancha.__new__(Lancha); L.__dict__.update(ag=s.ag,x=0,y=y,rz=-84,L=2.55,W=.95,o=s.o,f=0.); L.an(t,pr=2.5,k=.7); s.luz.location=(1.2,y-1.6,2.5); s.luz.rotation_euler=(V((0,y+1.6,1.3))-s.luz.location).to_track_quat('-Z','Y').to_euler(); s.v.mano(1,(.50,.06,-.02),(1,.2,-.3))
def guino(v,t,ts):
    c=max([max(0,1-abs(t-q)/.09) for q in ts]+[0])
    for s,o,pu in v.ojos: o.scale=(1,1,max(.08,1-c))
@toma('R39')
def _(d):
    F=Final(); K=Cam()
    def an(t): F.an(t,3.6-3.2*t/d); F.v.cab.rotation_euler=(R(5),0,R(-6+3*sn(t))); F.v.mira(.1,0); guino(F.v,t,(.9,)); K.va(t/d,((.95,-6.9,2.05),(-.30,6,2.15),28),((.95,-6.7,1.95),(-.42,6,2.05),29),(0,1.8,1.2),7,t=t); return .1
    return an
@toma('R40')
def _(d):
    F=Final(); K=Cam()
    def an(t): y=.1-.55*t; F.an(t,y); u=ss(1.35,1.8,t); F.v.cab.rotation_euler=(R(5-3*u),0,R(-10+22*u)); F.v.mira(.3-.3*u,0); guino(F.v,t,(.55,2.2,2.38)); q=ss(1.6,2.0,t)*(1-ss(2.7,3.1,t)); F.v.mano(1,V((.50,.06,-.02)).lerp(V((.52,-.12,.52+.03*sn(t*9))),q),(1,.2,-.3)); K.va(min(1,t/d),((.55,y-4.0,1.75),(-.05,y+4,1.34),33),((.50,y-4.4,1.75),(-.05,y+4,1.44),32),(0,y+1.4,1.3),6,t=t); return .1
    return an
