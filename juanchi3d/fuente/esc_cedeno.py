import cedeno2 as C2
EXG=.22; C2.cedeno2(RAP); C2.luz_tarde(); AV=aves(6,-14,60,14,12,.9,5)
for o in [o for o in S.collection.objects if o.name.split('.')[0]=='Concha' and abs(o.location.x)<.8 and -1<o.location.y<4]: D.objects.remove(o,do_unlink=True)
def su(x,y): dq=x-orilla(y); return -.02+max(-3,min(0,dq))*.10+max(0,min(3,dq))*.055+max(0,dq-3)*.02+.006
def viento(T):
    lib.MAR(T); muta('MarR',(.12*T,.05*T,.35*T)); AV(T)
    for o,top,i in lib.PALMAS: q=Euler((R(1.3*sn(T*1.1+i)),R(1.8*sn(T*.9+i*1.3)),R(1.0*sn(T*1.4+i))),'XYZ').to_matrix().to_4x4(); o.matrix_world=Matrix.Translation(top)@q@Matrix.Translation(-top)
# mesa servida
MX,MY=.95,2.55; MZ=su(MX,MY)-.01; C2.mesa(KA.pinta('PlasB','#eeece4',.35),(MX,MY,MZ),mat('MantelB','#fbf3e6',.8,bump=.1)); [C2.silla(D.materials["PlasB"],(MX+.80*cs(R(a)),MY+.80*sn(R(a)),MZ),a-90) for a in(10,95)]
C2.focos((-.9,4.6,3.0),(2.4,.9,3.6),13,.55,14); LP=Lote(); LP.barra((-.9,4.6,-.4),(-.88,4.6,3.05),.045,9,.036); LP.sale('PaloMe',D.materials['PaloR']); LLA=[C2.candela(None,(MX+dx,MY+dy,MZ+.742)) for dx,dy in((-.05,-.02),(.10,.08))]; lv=D.lights.new('Vela','POINT'); lv.energy=5; lv.color=lin('#ffb060')[:3]; lv.shadow_soft_size=.05; lvo=D.objects.new('Vela',lv); S.collection.objects.link(lvo); lvo.location=(MX,MY,MZ+1.02)
for s_ in(-1,1): cil('Plato',(MX+.24*s_,MY-.10,MZ+.752),.12,.012,mat('Loza','#ffffff',.2,coat=1),None); tubo('Copa',[(MX+.20*s_,MY+.16,MZ+.745),(MX+.20*s_,MY+.16,MZ+.83),(MX+.20*s_,MY+.16,MZ+.84),(MX+.20*s_,MY+.16,MZ+.92)],[.030,.006,.026,.034],mat('Vaso','#f2e2d0',.05,alfa=.35,coat=1),None)
CP=(.02,2.05); CZ=su(*CP); AQ=(-.42,.55); AZ_=su(*AQ)
FLO=P_((-.05,-.345,.085),(.75,-.45,.35),(.5,.8,.1),'toma',(-1,.3,-.6)); FLX=P_((-.05,-.44,.17),(.70,-.55,.35),(.5,.8,.1),'toma',(-1,.3,-.6)); FLB=P_((-.10,.24,.05),(-.5,.1,-.8),(0,1,0),'toma',(-1,.6,0))
def ram(C,rx=14,ry=0,rz=0,k=.155): RM=cosa('ramo',lambda:ramo(1.2)); T_,de,pa_=C.mw[-1]; RM.location=T_+de*.066+pa_*.064+V((0,-.5*k*sn(R(rx)),k)); RM.rotation_euler=(R(rx),R(ry),R(rz)); return RM
def coli(T,f,p,rz=0,op=None,**k):
    Q=COLI(); S.render.use_motion_blur=True; S.render.motion_blur_shutter=.30; op=abre('juanchi',f) if op is None else op; d=dict(lean=(-6,5*sn(T*4),0),cab=mas(vivo(T,4),(5-8*op,5*sn(T*2.2),0)),par=parp(T,12,2.3),pico=min(1,op*1.15),ceja=(.010,-10)); d.update(k); Q.pon((p[0]+.03*sn(T*2.1),p[1],p[2]+.03*sn(T*3.3),rz),vuela=1,t=T,f=f,**d); return Q
LT='#ffd2a0'
@toma('S30')
def _():
    A,C=ANGEL(),CHEPED()
    def g(T,t,f):
        viento(T); q=T*tau*.95; y=-1.10+.62*min(t,1.7); u=1-ss(1.55,1.85,t); A.pon(T,(-.52,y,su(-.52,y),172),lean=(2+3*(1-u),1.5*sn(q)*u,0),sube=-.012+.012*abs(sn(q))*u,cab=(0,0,-6),R_=braceo(q,-1,.4*u),L_=braceo(q,1,.4*u),pies=corre(q,.19*u+.001,.06*u)); C.pon(T+4,(*CP,CZ,168),lean=(1,0,0),cab=(2,0,0),R_=P_((-.03,-.34,.18),(.75,-.45,.35),(.5,.8,.1),'toma',(-1,.3,-.6)),L_=CAE(1)); ram(C,-14)
        coli(T,f,(.44,y+.10,1.50),168,0); luces((-.3,1.0,1.3),150,40,col=LT,d=2.6,con=.5); CK(t,(0,1,(.10,-4.30,1.62),(.16,2.0,1.18),36,6,(.1,1.9,1.2)),(0,2.0,(.06,-3.70,1.56),(.18,2.0,1.20),37,6,(.1,1.9,1.2)),mano=1)
    return g
def che(T,t,f,root=None,**k):
    C=CHEPED(); d=dict(lean=mas(vivo(T,2,.7),(1,0,0)),cab=mas(cab_h('chepe',f,T,2.4),(4,0,-3)),mira=(-5,-1),par=parp(T,8),ceja=(.008,-9),ceja2=0,lid=(-4,5,-3),boca=hab('chepe',f,1,.55,.2),sube=.030,R_=FLO,L_=P_((.15,-.31,.00),(-.80,-.45,.15),(-.3,.75,.45),'suelta',(1,.3,-.6))); d.update(k); C.pon(T,root or (*CP,CZ,-12),**d); return C
@toma('S31')
def _():
    def g(T,t,f):
        viento(T); u=ss(.05,.52,t); C=che(T,t,f,(*CP,CZ,168-180*u),cab=(4,0,-26*pul(t,.05,.30,.15)),mira=(-10*(1-u),0),boca=(0,.7*ss(.55,.9,t),0,0),lid=(-6,7*ss(.55,.9,t),-3),ceja=(.004+.010*u,-8)); ram(C,14)
        luces((*CP,1.45),-38,34,col=LT); CK(t,(0,1,(-.34,-.85,1.50),(.06,2.0,1.36),42,3.6,(CP[0],1.9,1.45)),(.10,1.1,(-.22,-.02,1.46),(.05,2.0,1.38),44,3.6,(CP[0],1.88,1.45)))
    return g
@toma('S32')
def _():
    def g(T,t,f):
        viento(T); u=ss(.0,.35,t); C=che(T,t,f,lean=(1+5*u,0,0),boca=(0,.9,0,0),lid=(-10,9,-3),R_=K(t,(0,FLO),(0,FLX,.35)),L_=K(t,(0,P_((.15,-.31,.00),(-.80,-.45,.15),(-.3,.75,.45),'suelta',(1,.3,-.6))),(0,P_((.15,-.41,.09),(-.80,-.45,.15),(-.3,.75,.45),'suelta',(1,.3,-.6)),.35))); r=ram(C,24+6*u); c=r.location+V((0,-.05,.10)); luces((CP[0],CP[1]-.2,1.35),-38,30,col=LT)
        CK(t,(0,1,(CP[0]-.10,CP[1]-1.55,1.32),(CP[0],CP[1],1.34),42,3.2,tuple(c)),(0,.6,(CP[0]-.05,CP[1]-1.22,1.30),(CP[0]+.0,CP[1],1.30),42,3.2,tuple(c)))
    return g
@toma('S33','S34')
def _():
    b=TID=='S34'; m=pa('carta',fr('Mijo')[1])[0]-t0 if not b else 0; o_=pa('ojos',fr('Dice que')[1])[0]-t0 if b else 0; mi=pa('miel.',0)[0]-t0 if 0 else fr('Dice que')[2]-t0-.55
    def g(T,t,f):
        viento(T)
        if not b:
            k=4*sn(T*2.4); C=che(T,t,f,(*CP,CZ+0,-12+k*.8),lean=mas(vivo(T,2,.7),(2,k*.5,0)),mira=tuple(kf(t,(0,(-5,0)),(.55,(-14,-14),.2),(m-.1,(-5,1),.2),(m+.9,(8,-14),.2))),cab=mas(cab_h('chepe',f,T,2.4),(5,4*sn(T*1.9),-3)),lid=(-8,8,-4)); ram(C,14)
            luces((*CP,1.45),-38,34,col=LT); CK(t,(0,1,(-.46,.42,1.42),(.02,2.0,1.33),44,3.6,(CP[0],1.86,1.45)),(0,1.4,(-.40,.54,1.43),(.02,2.0,1.35),44,3.6,(CP[0],1.86,1.45)),(m-1.0,.001,(.56,.62,1.22),(.04,2.0,1.37),44,3.6,(CP[0],1.86,1.45)),(m-.99,2.0,(.46,.78,1.26),(.04,2.0,1.39),45,3.6,(CP[0],1.86,1.45)))
        else:
            fl=pul(t,mi+.05,mi+.55,.08)*(.5+.5*sn((t-mi)*34)); C=che(T,t,f,lean=mas(vivo(T,2,.5),(4,0,0)),mira=tuple(kf(t,(0,(0,-10)),(o_-.25,(0,1),.18))),par=max(parp(T,8)*(t<mi-.2),fl),ceja=(.004+.016*ss(o_-.2,o_+.1,t),-8),lid=(-6+14*ss(o_-.2,o_+.1,t),8,-2),cab=mas(cab_h('chepe',f,T,2.4),(4,6*ss(mi,mi+.3,t),-3))); ram(C,14)
            luces((CP[0],CP[1],1.48),-32,28,col=LT); CK(t,(0,1,(-.12,.95,1.50),(.02,2.0,1.45),50,3.2,(CP[0],1.87,1.5)),(o_-.25,.4,(-.02,1.02,1.52),(.02,2.0,1.500),50,3.2,(CP[0],1.87,1.52)))
    return g
@toma('S35')
def _():
    A=ANGEL()
    def g(T,t,f):
        viento(T); A.pon(T,(*AQ,AZ_,24),lean=(-4,0,0),cab=(-2,0,6),mira=tuple(kf(t,(0,(4,2)),(.28,(16,2),.12))),ceja=(.018,-10),ceja2=.010,lid=(12,-2,0),boca=(.12,-.6,.2,.4),R_=CAE(-1),L_=CAE(1)); coli(T,f,(AQ[0]+.44,AQ[1]-.10,1.44-.06*ss(.2,.5,t)),-6,0,mira=tuple(kf(t,(0,(0,0)),(.30,(-14,2),.10),(.5,(14,8),.1))),ceja=(.016,-26),lean=(-4,6,0))
        luces((*AQ,1.45),-38,26,col=LT); CK(t,(0,.7,(-.30,-1.10,1.46),(-.20,.55,1.46),44,4,(AQ[0]+.1,.4,1.5)))
    return g
@toma('S36','S37')
def _():
    b=TID=='S37'
    def g(T,t,f):
        viento(T); C=che(T,t+(1.83 if b else 0),f,lean=mas(vivo(T,2,.5),(2,0,0)),cab=mas(cab_h('chepe',f,T,2.4),((8*(1-ss(.4,.9,t)) if not b else 2),0,-3-8*b*ss(1.2,1.7,t))),mira=tuple(kf(t,(0,(0,-14)),(.45,(-5,1),.25))) if not b else tuple(kf(t,(0,(-5,1)),(1.55,(14,0),.2))),ceja=(.006,-14),lid=(-6,3,-4),boca=hab('chepe',f,.95,.15 if not b else .3,.1)); ram(C,14)
        A=ANGEL(); luces((*CP,1.45),-38,30,col=LT)
        if not b: CK(t,(0,1,(-.30,.55,1.46),(.02,2.0,1.42),50,3.2,(CP[0],1.86,1.45)),(0,1.9,(-.26,.72,1.47),(.02,2.0,1.43),50,3.2,(CP[0],1.86,1.45)))
        else: A.pon(T,(-.88,.62,su(-.88,.62),168),cab=(0,0,-10),R_=CAE(-1),L_=CAE(1)); CK(t,(0,1,(-.86,-.62,1.62),(-.10,2.0,1.36),40,3.6,(CP[0],1.86,1.45)),(0,2.3,(-.78,-.46,1.60),(-.08,2.0,1.36),40,3.6,(CP[0],1.86,1.45)))
    return g
NP=(-.02,2.95)
def nov(T,t,f,root,**k):
    N=NOVIA(); d=dict(lean=mas(vivo(T,5,.6),(0,0,0)),cab=mas(cab_h('novia2',f,T,2.6),(2,4,-4)),mira=(-4,0),par=parp(T,23,3.0),ceja=(.002,12),lid=(-10,2,3),boca=hab('novia2',f,1,.05,.2),R_=CADERA(-1),L_=CADERA(1)); d.update(k); N.pon(T,root,**d); return N
@toma('S38')
def _():
    def g(T,t,f):
        viento(T); u=ss(.30,.95,t); q=u*math.pi*2; x=CP[0]+(.98-0)*0+u*.0; X=lz((CP[0],CP[1]),(-.80,2.30),u); C=che(T,t,f,(X[0],X[1],su(*X),-12+14*math.sin(math.pi*u)*0),lean=(2,-5*math.sin(math.pi*u),0),sube=.015-.015*abs(sn(q)),mira=(12*pul(t,.2,.9,.12),0),boca=(0,.6,0,0),pies={s:((s*.085+.06*math.sin(math.pi*u)*(-1 if s<0 else .3),0,.06*max(0,sn(q+(math.pi if s>0 else 0)))*(0<u<1)),0) for s in(-1,1)}); ram(C,14)
        N=nov(T,t,f,(*NP,su(*NP),0),boca=(0,-.35,0,.4),mira=(-4,-1)); luces((NP[0],NP[1]-.3,1.45),-36,40,col=LT); CK(t,(0,1,(-.02,-.75,1.44),(-.04,2.6,1.30),46,4,(CP[0],1.9,1.4)),(.45,.5,(-.02,-.60,1.44),(-.05,2.8,1.30),46,4,(NP[0],NP[1]-.15,1.35)),(.95,.9,(-.02,.10,1.42),(-.02,2.9,1.32),46,4,(NP[0],NP[1]-.15,1.35)))
    return g
@toma('S39','S41')
def _():
    b=TID=='S41'; w=fr('A mí me')[1]-t0; v=fr('Hoy es')[1]-t0; qe=pa('que',fr('A mí me')[1])[0]-t0-.03
    def g(T,t,f):
        viento(T); k=(4*sn(T*7)*pul(t,w,w+2.4,.3)) if not b else 0
        N=nov(T,t,f,(*NP,su(*NP),0),cab=mas(cab_h('novia2',f,T,2.6),(2 if not b else 5,4+k*.6,-4)),R_=CADERA(-1),L_=K(t,(-1,CADERA(1)),(w+.4,P_((.26,-.34,.36),(-.1,-.6,.8),(-.5,-.3,1),'plana',(1,.3,-.7)),.3),(w+2.3,CADERA(1),.3)) if not b else K(t,(-1,CADERA(1)),(v-.10,P_((.08,-.52,.24),(.05,-1,.12),(0,.05,1),'plana',(1,.3,-.7)),.28)),mira=(-4,0) if not b else (0,1),lean=mas(vivo(T,5,.6),(5*b*ss(v-.1,v+.2,t),0,0)),ceja=(.004,14 if not b else 8),ceja2=.0 if not b else .014*ss(v+.6,v+.9,t),boca=mas(hab('novia2',f,1,.05,.2),(0,(.55*ss(v+1.5,v+1.9,t) if b else 0),0,0)))
        luces((NP[0],NP[1],1.38),-36,30,col=LT)
        if not b: CK(t,(0,1,(-.34,1.18,1.40),(-.02,2.9,1.27),44,3.6,(NP[0],NP[1]-.16,1.4)),(0,1.4,(-.30,1.32,1.40),(-.02,2.9,1.30),45,3.6,(NP[0],NP[1]-.16,1.4)),(qe,.001,(.30,1.66,1.24),(0,2.9,1.36),46,3.6,(NP[0],NP[1]-.16,1.4)),(qe+.01,2.0,(.24,1.80,1.27),(0,2.9,1.38),47,3.6,(NP[0],NP[1]-.16,1.4)))
        else: CK(t,(0,1,(-.10,1.15,1.46),(0,2.9,1.26),38,4.5,(NP[0],NP[1]-.18,1.38)),(v-.15,.5,(-.06,1.24,1.50),(0,2.9,1.22),36,5,(NP[0],NP[1]-.18,1.38)))
    return g
@toma('S40')
def _():
    def g(T,t,f):
        viento(T); coli(T,f,(0,.45,1.40),-6,0,mira=tuple(kf(t,(0,(-10,0)),(.16,(15,12),.12))),pico=.12,ceja=(.018,-22),cab=(-2-6*ss(.14,.3,t),8*ss(.14,.3,t),0)); luces((0,.45,1.62),-30,14,col=LT,d=1.5); CK(t,(0,.6,(.05,-.55,1.62),(.0,.45,1.60),48,3.6,(0,.32,1.62)))
    return g
@toma('S42')
def _():
    A=ANGEL(); w=fr('A mí tam')[1]-t0
    def g(T,t,f):
        viento(T); AA=(-.10,1.25); PI=lambda s:P_((s*.20,-.42,.27),(-s*.10,-1,.25),(-s*.1,.25,1),'plana',(s,.3,-.7)); g2=ss(w+.85,w+1.05,t)
        N=nov(T,t,f,(.64,1.62,su(.64,1.62),-24),R_=PI(-1),L_=CADERA(1),mira=(-6,0),cab=(3,0,-6),boca=(0,.3,0,.3)); C=che(T,t,f,(-.86,1.62,su(-.86,1.62),24),mira=(8,0),cab=mas(cab_h('chepe',f,T,2.4),(3,0,8)),L_=K(t,(-1,CAE(1)),(w-.1,PI(1),.28)),R_=P_((-.16,-.30,.08),(.55,-.55,.35),(.6,.7,.1),'toma',(-1,.3,-.6)),ceja=(.010,-6),lid=(-8,5,0),boca=hab('chepe',f,1,.5,.2)); ram(C,14)
        A.pon(T,(*AA,su(*AA),0),cab=(-1,0,tuple(kf(t,(0,(14,0)),(w-.05,(-16,0),.18),(w+.95,(0,0),.15)))[0]),mira=tuple(kf(t,(0,(16,-4)),(w-.12,(-16,-4),.12),(w+.95,(0,0),.12))),ceja=(.020,-14),lid=(14,-6,0),boca=(.10+.10*g2,-.9,.2,0),R_=CAE(-1),L_=CAE(1)); luces((-.1,1.2,1.45),-30,44,col=LT,d=2.4); CK(t,(0,1,(-.10,-2.05,1.50),(-.10,1.3,1.22),34,5.6,(-.1,1.1,1.45)),(0,1.9,(-.10,-1.70,1.50),(-.10,1.3,1.24),34,5.6,(-.1,1.1,1.45)))
    return g
@toma('S43')
def _():
    w=fr('La próx')[1]-t0; n=pa('nombres',fr('La próx')[1])[0]-t0; A=ANGEL()
    def g(T,t,f):
        viento(T); op=abre('juanchi',f); A.pon(T,(-.62,2.1,su(-.62,2.1),0),cab=(0,0,14),mira=(14,2),ceja=(0,12),lid=(-12,4,0),boca=(0,-.7,0,0),R_=CAE(-1),L_=CAE(1)); coli(T,f,(.05,.45,1.38),tuple(kf(t,(0,(-22,0)),(w-.15,(0,0),.25)))[0],mira=tuple(kf(t,(0,(-14,4)),(w-.2,(0,0),.15))),par=max(parp(T,12,2.7),pul(t,n+.75,n+1.0,.07) if 0 else 0,0) if t<n+.55 else (0,pul(t,n+.60,n+1.05,.08)),cab=mas(vivo(T,4),(4-8*op,7*ss(n+.4,n+.7,t),0)),ceja=(.012,-8)); luces((.05,.45,1.6),-28,14,col=LT,d=1.5); CK(t,(0,1,(.10,-.85,1.58),(.03,.45,1.56),46,3.6,(.05,.32,1.6)),(0,2.8,(.08,-.56,1.60),(.04,.45,1.58),46,3.2,(.05,.32,1.6)))
    return g
@toma('S44')
def _():
    A,C,N=ANGEL(),CHEPED(),NOVIA()
    def g(T,t,f):
        viento(T); q=T*tau*2.3; y=1.5-2.4*t; X=-.42; A.pon(T,(X,y,su(X,y),0),lean=(13,3*sn(q),6*sn(q)),sube=-.05+.045*abs(sn(q+.6)),cab=(-8,0,4*sn(q)),mira=(0,0),ceja=(.018,-12),lid=(14,-6,0),boca=(.6,-.2,.1,0),R_=braceo(q,-1,1.15),L_=braceo(q,1,1.15),pies=corre(q,.34,.25))
        q2=T*tau*1.75; PI=lambda s:P_((s*.14,-.44,.20),(0,-1,.10),(0,.05,1),'plana',(s,.3,-.7)); y2=y+1.65-.05*t; C.pon(T,(-1.02,y2,su(-1.02,y2),0),lean=(4,2*sn(q2),0),sube=-.012,cab=(0,0,0),mira=(4,0),ceja=(.006,2),lid=(-6,5,0),boca=(0,.5,0,0),L_=P_((.25,-.42,.20),(0,-1,.10),(0,.05,1),"plana",(1,.3,-.7)),R_=FLO,pies=corre(q2,.21,.07)); ram(C,14); N.pon(T,(.14,y2-.1,su(.14,y2-.1),0),lean=(4,2*sn(q2+2),0),sube=.015,cab=(1,0,0),mira=(-4,0),ceja=(.002,10),lid=(-8,3,0),boca=(0,.4,0,0),R_=PI(-1),L_=braceo(q2,1,.6),pies=corre(q2+1,.055,.028,.06))
        coli(T,f,(X+.42,y+.15,1.78+.05*sn(T*7)),4,0,mira=(-4,-4),pico=.5,lean=(-22,6*sn(T*6),0)); luces((X,y,1.35),-35,44,col=LT,d=2.4); CK(t,(0,1,(X-.02,y-2.9,1.05),(X,y+.4,1.10),33,7,(X,y,1.3)),(0,1.9,(X+.03,y-3.0,1.25),(X,y+.4,1.12),33,7,(X,y,1.3)),mano=3,sh=.3)
    return g
