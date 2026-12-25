exec(open('escena.py').read())
def paso(t,v,T=.96,alto=.06):
    """pies para caminar hacia adelante (-Y local) a velocidad v; devuelve pies, rebote y balanceo"""
    P={}; a=v*T*.30
    for s in(-1,1):
        u=(t/T+(.5 if s>0 else 0))%1
        if u<.6: q=u/.6; y=-a+2*a*q; z=0; pi=0
        else: q=(u-.6)/.4; q_=q*q*(3-2*q); y=a-2*a*q_; z=alto*sn(math.pi*q); pi=22*sn(math.pi*q)*(1-q)
        P[s]=((s*.080,y,z),pi)
    return P,-.022+.014*cs(2*tau*t/T),sn(tau*t/T)
def baston_en(B,pie,inc=(0,0),rz=0): p=V(pie); B.location=p+V((0,0,.862)); B.rotation_euler=(R(inc[0]),R(inc[1]),R(rz)); return p+V((0,0,.875))
def mano_b(p,s,dir_): d=V(dir_); return dict(w=1,pos=tuple(p-d*.045+V((0,0,.022))),dedos=tuple(d+V((0,0,-.25))),palma=(0,0,-1),forma='toma',polo=(s*.9,.5,-.4))
def rostro(g): return g.M@(V((0,0,.52))+g.ca.rotation_euler.to_matrix()@V((0,-.20,.25)))
if TOMA=='FOTO':
    exterior(); A=chepe(True,'Joven'); M=mercedes(); A.pon(0,(.20,-1.0,0,-6),cab=(0,3,-4),boca=(.0,.8,0,0),lid=(-4,8,0),R_=dict(pos=(-.27,-.16,.12),dedos=(-1,-.1,.0),palma=(0,1,0),polo=(-1,.2,-.5))); M.pon(0,(-.17,-1.02,-.02,8),cab=(0,-6,6),boca=(.35,1,0,0),lid=(-4,10,0),R_=dict(pos=(-.05,-.17,.12),dedos=(1,-.1,.1),palma=(0,1,0)),L_=dict(pos=(.05,-.18,.08),dedos=(-1,-.1,.1),palma=(0,1,0)))
    luz_ext(); camara((.02,-3.35,1.50),(.02,-1,1.45),62,8,mano=0)
    def pose(f): pass
elif TOMA=='T1':
    exterior(); C=chepe(); B=baston(); luz_ext(); a=fr('me van')
    def pose(f):
        t=(f-F0)/FPS; T=f/FPS; o=bo('chepe',f,.85,.15-.55*ss(a[1],a[1]+.6,T)); tr=ss(a[1]-.2,a[1]+.5,T); hm=ss(3.0,3.3,T)*(1-ss(4.0,4.3,T))
        p=baston_en(B,(-.02,-1.33,0)); d=(0,1,0)
        C.pon(T,(0,-1.0,0,4),lean=(5,0,0),cab=mas(vivo(T),(2+5*o[0]*.6-3*hm+5*tr,3-7*tr,-2+4*hm)),mira=(kf(T,(0,0),(2.5,-14),(2.95,0),(6.0,-6)),kf(T,(0,0),(a[1]+.3,-4),(6.0,-10))),par=parp(T,1),lid=(-8-4*tr,2,5+8*tr),ceja=(.002+.006*hm,-6-13*tr),boca=o,R_=mano_b(p,-1,(.5,-.85,0)),L_=mano_b(p+V((.012,-.012,.032)),1,(-.75,-.65,0)))
        k=ss(0,6.6,t); camara((.30-.12*k,-3.05+.68*k,1.44+.06*k),(.0,-1.0,1.38+.10*k),49,2.6,(0,-1.15,1.45),T)
elif TOMA=='T2':
    exterior(); C=chepe(); B=baston(); luz_ext()
    def pose(f):
        t=(f-F0)/FPS; T=f/FPS; v=.40; y0=-3.65; an=1-ss(3.3,3.8,t); dist=v*min(t,3.55); P,bz,ba=paso(min(t,3.55),v); P={s:((q[0][0],q[0][1]*an,q[0][2]*an),q[1]*an) for s,q in P.items()}; y=y0+dist; z=-.10
        ph=(t/.96)%1; bp=V((.26,y+.24+.14*(0 if an<.5 else cs(tau*ph)),z+.05*max(0,sn(tau*ph))*an)); p=baston_en(B,bp,rz=180); mi=ss(1.6,2.4,t)
        C.pon(T,(0,y,z,180),lean=(9-4*mi,2*ba*an,0),sube=bz*an-.01,cab=mas(vivo(T),(4-24*mi,0,6)),par=parp(T,1),R_=mano_b(p,-1,(0,1,0)),L_=dict(pos=(.235,-.03-.09*ba*an,-.04),dedos=(.04,-.2,-1),palma=(-1,0,0)),pies=P,boca=(0,0,0,0),mira=(0,10*mi))
        k=ss(0,4.6,t); camara((-.75+.35*k,-7.1+.7*k,.95+.55*k),(.05,-.4,1.62+.20*k),36,5.6,(0,-1.5,1.5),T)
elif TOMA=='T3':
    interior(); foto((0,1.695,2.06),'tex/foto.png'); G=maynor(); K=karla(); ce=celular(); luz_int(); tr=mat('Trapo','#f6f0e0',.9)
    TP=esfera('Trapo',(0,0,0),(.055,.035,.03),tr)
    def pose(f):
        t=(f-F0)/FPS; T=f/FPS; bl=ss(2.35,2.7,t)*(1-ss(3.5,3.9,t)); ri=ss(.9,1.2,t)*(1-ss(2.0,2.4,t))
        G.pon(T,(.34,.86,0,-4),lean=(10,0,0),cab=mas(vivo(T),(13-3*ri,4*sn(T*1.3),6)),mira=(-6,-24),par=parp(T,2),lid=(-14,4+6*ri,-5),ceja=(.004*ri,2),boca=(.16*ri+.10*abs(sn(T*5))*(1-ri),.7*ri,0,.8),R_=dict(w=1,pos=(.03,.52,.985),dedos=(.75,-.5,-.05),palma=(0,0,-1),forma='suelta'),L_=dict(pos=(.10,-.30,.27),dedos=(-.75,-.35,.65),palma=(.1,1,.25),forma='toma',polo=(1,.1,-.9)))
        ce.location=V((.30,.86,.86)); Tm,de,pa=G.mw[1]; ce.location=Tm+de*.070+pa*.030+V((0,0,.035)); ce.rotation_euler=(R(-28),0,R(-4)); 
        w=sn(T*5.2); hv=V((-.52+.10*w,1.46,1.42+.02*cs(T*5.2))); K.pon(T,(-.40,1.10,0,158),lean=(4,0,0),cab=mas(vivo(T,1),(-4,0,-52*bl)),mira=(-18*bl,0),par=parp(T,3),boca=(0,-.2,0,0),lid=(-4,0,6),ceja=(.003,-8),L_=dict(w=1,pos=tuple(hv),dedos=(-.1,1,.1),palma=(0,.2,-1),forma='toma'),R_=caida(-1)); TP.location=hv+V((0,.075,-.02)); K.cola.rotation_euler=(R(4*sn(T*2.6)),0,R(6*sn(T*2.6)))
        k=ss(0,4,t); camara((-.16+.16*k,-2.05+.35*k,1.60-.05*k),(.03+.09*k,.85,1.40),42,3.2,(.3,.8,1.45),T)
elif TOMA=='T4':
    interior(True,False); C=chepe(); B=baston(); luz_int_r(lejos=True)
    def pose(f):
        t=(f-F0)/FPS; T=f/FPS; v=.40; te=min(t,4.35); an=1-ss(4.1,4.6,t); P,bz,ba=paso(te,v); P={s:((q[0][0],q[0][1]*an,q[0][2]*an),q[1]*an) for s,q in P.items()}; y=-3.35+v*te; ph=(t/.96)%1; bp=V((.36,y+.24+.14*(cs(tau*ph) if an>.02 else 1)*an,.05*max(0,sn(tau*ph))*an)); p=baston_en(B,bp,rz=180); mi=pul(t,1.6,3.3,.5)
        C.pon(T,(.10,y,0,180),lean=(8,2*ba*an,0),sube=bz*an-.01,cab=mas(vivo(T),(0-4*mi,0,-26*mi+10*ss(3.4,4,t))),mira=(-16*mi,4),par=parp(T,5),lid=(-8,0,8),ceja=(.004,-9),R_=mano_b(p,-1,(0,1,0)),L_=dict(pos=(.235,-.03-.09*ba*an,-.04),dedos=(.04,-.2,-1),palma=(-1,0,0)),pies=P)
        k=ss(0,5.6,t); camara((-.42+.14*k,1.25-.15*k,1.58),(.10,-2.2+.4*k,1.24+.06*k),38,3.5,(.1,y,1.4),T)
elif TOMA in('T5','T9'):
    interior(True,False); C=chepe(); B=baston(); luz_int_r()
    ag=fr('¿Me regala'); so=fr('Solo dígame'); ya=fr('Ya me voy')
    def pose(f):
        t=(f-F0)/FPS; T=f/FPS; o=bo('chepe',f,.9,.35 if TOMA=='T5' else -.45); p=baston_en(B,(.22,-.32,0),rz=180)
        if TOMA=='T5':
            g=ss(ag[1]-.25,ag[1]+.15,T); no=ss(fr('Buenas')[1]-.15,fr('Buenas')[1]+.12,T)*(1-ss(fr('Buenas')[1]+.4,fr('Buenas')[1]+.8,T)); ten=T-ag[1]
            C.pon(T,(0,-.62,0,180),lean=(7+3*no,0,0),cab=mas(vivo(T),(0+9*no+3*g+3*o[0],4*g,5)),mira=(4,2),par=parp(T,6),lid=(-6,4,8),ceja=(.004+.007*g,-8-7*g),boca=o,R_=mano_b(p,-1,(0,1,0)),L_=dict(pos=tuple(kf(T,(0,(.235,-.02,-.05)),(ag[1]-.2,(.10,-.30,.17),.4),(ag[2]+.1,(.13,-.27,.13),.4))),dedos=tuple(kf(T,(0,(.04,-.2,-1)),(ag[1]-.2,(-.55,-.7,.45),.4))),palma=tuple(kf(T,(0,(-1,0,0)),(ag[1]-.2,(-.5,.25,-.55),.4))),forma='toma' if g>.4 else 'suelta'))
            k=ss(0,4,t); camara((.42-.06*k,1.22-.16*k,1.52),(.02,-.6,1.36),52,2.4,rostro(C),T)
        else:
            gi=ss(ya[1]+.35,ya[1]+1.0,T)*(1-ss(so[1]-.15,so[1]+.35,T)*.75); up=ss(so[1]+.35,so[1]+1.0,T)
            C.pon(T,(0,-.62,0,180+15*gi),lean=(10-4*up,0,0),cab=mas(vivo(T),(17*(1-up)-9*up+3*o[0],3,(12*gi-9*up))),mira=(-6*up,-12+26*up),par=max(parp(T,8),pul(T,ya[1]-.5,ya[1]-.2,.12)),lid=(-15+13*up,0,13),ceja=(.002+.006*up,-17),boca=o,R_=mano_b(p,-1,(0,1,0)),L_=caida(1))
            k=ss(0,3.3,t); camara((-.34,1.10-.22*k,1.56),(.0,-.6,1.38+.03*k),56,2.3,rostro(C),T)
elif TOMA in('T10','T14'):
    interior(); foto((0,1.695,2.06),'tex/foto.png'); luz_int(); area((-.5,.5,2.5),(0,1.69,2.06),9,.5,'#ffe9c4')
    def pose(f):
        t=(f-F0)/FPS; k=ss(-.3,3.1,t) if TOMA=='T10' else ss(-.1,1.5,t)
        if TOMA=='T10': camara((.02,.35+.35*k,1.86+.08*k),(0,1.69,2.0+.03*k),50,4,(0,1.69,2.06),t)
        else: camara((.02+.03*k,.92+.24*k,2.05),(.035+.022*k,1.69,2.055-.01*k),50+14*k,5,(0,1.69,2.06),t,.5)
elif TOMA=='T6':
    interior(); foto((0,1.695,2.06),'tex/foto.png'); G=maynor(); ce=celular(); luz_int(); a=fr('Aquí no'); b=fr('Si no trae')
    vj=a[2]-.45; va=b[2]-.62
    def pose(f):
        T=f/FPS; t=(f-F0)/FPS; o=bo('maynor',f,1,-.25,.5); up=ss(vj-.25,vj+.1,T); pi=pul(T,b[1]-.15,va-.05,.25); fl=ss(va,va+.16,T)*(1-ss(va+.5,va+.9,T)); br=sn(T*22)*pi
        G.pon(T,(.14,.86,0,-3),lean=(8-4*up,0,0),cab=mas(vivo(T),(13-15*up+3*o[0],5*up-7*fl,4-5*up+9*fl)),mira=(-5*(1-up),-24*(1-up)-4*up),par=max(parp(T,9),pul(T,vj-.35,vj-.2,.1)),lid=(-17,3,-5),ceja=(-.003+.006*up,7),ceja2=.012*up,boca=o,
            L_=dict(pos=(.09,-.30,.25-.08*up),dedos=(-.7,-.5,.5),palma=(.1,1,.25),forma='toma',polo=(1,.3,-.9)),
            R_=dict(pos=tuple(kf(T,(0,(-.17,-.36,.02)),(b[1]-.2,(-.17,-.33,.30),.3),(va-.05,(-.12,-.30,.27),.12),(va+.08,(-.25,-.38,.36),.18))),dedos=tuple(V(kf(T,(0,(.5,-1,-.05)),(b[1]-.2,(.1,-.35,1),.3),(va-.05,(.4,-.6,.2),.12),(va+.08,(-.75,-.55,.55),.18)))+V((.10*br,0,0))),palma=tuple(kf(T,(0,(0,0,-1)),(b[1]-.2,(.25,1,.2),.3),(va,(.2,.3,-1),.2))),forma='toma' if T<va else 'plana',polo=(-1,.3,-.9)))
        Tm,de,pa=G.mw[1]; ce.location=Tm+de*.070+pa*.030+V((0,0,.035)); ce.rotation_euler=(R(-24),0,R(6)); k=ss(0,4.4,t); camara((-.12,-1.30+.22*k,1.46),(.10,.8,1.46),50,2.6,(.14,.72,1.5),T)
elif TOMA=='T7':
    interior(); foto((0,1.695,2.06),'tex/foto.png'); G=maynor(); K=karla(); ce=celular(); va=vaso(); luz_int(); a=fr('Tenga'); b=fr('Yo se lo')
    def pose(f):
        T=f/FPS; t=(f-F0)/FPS; o=bo('karla',f,.95,.55); en=ss(0,.65,t); ex=ss(a[1]-.35,a[1]+.25,T); sue=ss(a[2]+.05,a[2]+.35,T); x=-.54+.20*en
        hp=V((-.42,.52,1.05)).lerp(V((-.25,.13,1.045)),ex); 
        K.pon(T,(x,.84,0,12),lean=(4+15*ex*(1-.4*sue),0,0),cab=mas(vivo(T,1),(4*o[0]-4*ex,-6+4*sue,8-6*sue)),mira=(0,3),par=parp(T,12),lid=(0,8*sue+3,5),ceja=(.006+.004*sue,-9),boca=o,
            R_=dict(w=1,pos=tuple(kf(T,(0,tuple(hp)),(a[2]+.05,(-.28,.50,1.20),.35),(b[1],(-.26,.58,1.24),.3))),dedos=tuple(kf(T,(0,(.35,-1,0)),(a[2]+.1,(.75,.1,.6),.4))),palma=tuple(kf(T,(0,(1,.3,0)),(a[2]+.1,(.2,1,-.1),.4))),forma='toma' if sue<.3 else 'plana'),L_=dict(pos=(.20,-.16,-.02),dedos=(-.4,-.7,-.4),palma=(-1,0,0)))
        Tm,de,pa=K.mw[-1]
        if sue<.05: va.location=Tm+de*.060+pa*.050-V((0,0,.055)); pose.u=va.location.copy()
        else: va.location=V((-.22,.06,.95))
        if f>=round((a[2]+.05)*FPS): va.location=V((-.22,.06,.952))
        s=ss(b[1]-.05,b[1]+.35,T); G.pon(T,(.44,.92,0,-10),lean=(8,0,0),cab=mas(vivo(T),(12-9*s,0,8-48*s)),mira=(-4-16*s,-22*(1-s)),par=parp(T,14),lid=(-14+12*s,3,-6-8*s),ceja=(.0-.004*s,4+13*s),boca=(0,-.4-.5*s,0,.5),L_=dict(pos=(.10,-.34,.10),dedos=(-.7,-.5,.5),palma=(.1,1,.25),forma='toma',polo=(1,.3,-.9)),R_=dict(pos=(-.20,-.36,.02),dedos=(.3,-1,-.05),palma=(0,0,-1),polo=(-1,.3,-.9)))
        Tm,de,pa=G.mw[1]; ce.location=Tm+de*.070+pa*.030+V((0,0,.035)); ce.rotation_euler=(R(-24),0,R(0)); k=ss(0,3.4,t); camara((-.12+.10*k,-1.80+.15*k,1.55),(.05,.75,1.36),41,3,(-.25,.7,1.45),T)
elif TOMA=='T8':
    interior(); foto((0,1.695,2.06),'tex/foto.png'); G=maynor(); va=vaso(None,(-.22,.06,.952)); luz_int(); a=fr('¡Te lo'); b=fr('Y usted'); c=fr('Que me'); af=b[2]-.62; g0=a[1]-.12
    def pose(f):
        T=f/FPS; t=(f-F0)/FPS; o=bo('maynor',f,1.12,-.55); gi=1-ss(b[1]-.35,b[1]+.05,T); pu=ss(af-.12,af+.12,T)*(1-ss(c[1]+.55,c[1]+.95,T)); q=ss(c[1]+.55,c[1]+.95,T); gol=max(0,1-abs(T-g0-.05)/.30); vz=.06*max(0,sn(math.pi*min(1,max(0,(T-g0)/.28)))) if T>g0 else 0
        va.location=(-.22,.06,.952+vz); va.rotation_euler=(R(14)*sn(12*(T-g0))*math.exp(-6*max(0,T-g0)) if T>g0 else 0,0,0)
        G.pon(T,(.14,.86,0,-22*gi+4*pu),lean=(9+7*pu+5*gol,0,-10*gi),cab=mas(vivo(T),(2+6*o[0]*.6-5*pu,-5*gi+4*pu,-26*gi+2)),mira=(-10*gi,2*gi-3),par=pul(T,b[1]-.30,b[1]-.12,.09),lid=(-9,6,-13),ceja=(-.012,19),boca=o,
            L_=dict(w=1,pos=tuple(kf(T,(0,(.38,.50,1.32)),(g0-.16,(.36,.42,.995),.16))),dedos=(-.3,-1,-.1),palma=(0,0,-1) if T<g0 else (0,0,-1),forma='puno',polo=(1,.6,.2)),
            R_=dict(pos=tuple(kf(T,(0,(-.25,-.34,.12)),(a[1],(-.30,-.30,.30),.25),(af-.14,(-.40,-.27,.42),.16),(c[1]+.5,(-.24,-.33,.30),.35))),dedos=tuple(kf(T,(0,(-.1,-1,.2)),(af-.14,(-1,-.42,.10),.16),(c[1]+.5,(-.35,-.8,.5),.35))),palma=tuple(kf(T,(0,(1,.2,-.2)),(af-.14,(.4,0,-1),.16),(c[1]+.5,(.2,-.4,1),.35))),forma='punta' if af-.3<T<c[1]+.7 else 'plana' if q>.5 else 'suelta',polo=(-1,.4,-.4)))
        sh=.018*math.exp(-9*max(0,T-g0))*sn(60*(T-g0)) if T>g0 else 0; k=ss(af-.2,af+.25,T); camara((-.16+.02*k,-1.26+.16*k,1.24+sh),(.10-.10*k,.8,1.46+sh),43,2.8,(.14,.65,1.5),T)
elif TOMA=='T11':
    interior(); foto((0,1.695,2.06),'tex/foto.png'); G=maynor(); luz_int(); area((-.5,.5,2.5),(0,1.69,2.06),7,.5,'#ffe9c4'); a=fr('¿Esa vieja?'); b=fr('Ni sé'); c=fr('Mañana')
    def pose(f):
        T=f/FPS; t=(f-F0)/FPS; o=bo('maynor',f,1,.25,.9); at=ss(0.05,.45,t)*(1-ss(b[1]-.10,b[1]+.30,T)); en=pul(T,b[1]-.05,c[1]-.05,.2); pu=ss(c[1]-.05,c[1]+.25,T)
        G.pon(T,(.30,.92,0,-6-42*at),lean=(4-3*at,0,-26*at),cab=mas(vivo(T),(0-9*at+3*o[0],-6*en+5*pu,-44*at-2)),mira=(-24*at-2,16*at),par=max(parp(T,21),pul(T,b[1]-.05,b[1]+.12,.1)),lid=(-15,4,-3),ceja=(.006*en,5),ceja2=.014*(1-at),boca=o,
            L_=dict(pos=tuple(kf(T,(0,(.24,-.22,.02)),(b[1]-.05,(.33,-.26,.22),.25),(c[1]-.05,(.26,-.20,.04),.3))),dedos=tuple(kf(T,(0,(.1,-.8,-.4)),(b[1]-.05,(.6,-.8,.25),.25),(c[1]-.05,(.1,-.8,-.4),.3))),palma=tuple(kf(T,(0,(-1,0,0)),(b[1]-.05,(0,-.25,1),.25),(c[1]-.05,(-1,0,0),.3))),forma='plana' if en>.3 else 'suelta'),
            R_=dict(pos=tuple(kf(T,(0,(-.24,-.22,.02)),(b[1]-.05,(-.33,-.26,.22),.25),(c[1]-.05,(-.27,-.20,.40),.25))),dedos=tuple(kf(T,(0,(-.1,-.8,-.4)),(b[1]-.05,(-.6,-.8,.25),.25),(c[1]-.05,(.25,.75,.65),.25))),palma=tuple(kf(T,(0,(1,0,0)),(b[1]-.05,(0,-.25,1),.25),(c[1]-.05,(1,-.2,0),.25))),forma='plana' if en>.3 else 'punta' if pu>.3 else 'suelta',polo=(-1,.2,-.6)))
        k=ss(0,4.1,t); camara((.30,-1.35+.18*k,1.40),(.13,.95,1.60),43,4.5,(.28,.8,1.55),T)
elif TOMA in('T12','T17'):
    interior(True,False); C=chepe(); B=baston(); luz_int_r(.92 if TOMA=='T12' else .85); area((-.6,.75,1.5),(0,-.6,1.45),9 if TOMA=='T12' else 6,.4,'#fff2dc')
    if TOMA=='T12':
        L=[esfera('Lag',(0,0,0),(.0085,.0055,.012),mat('Lagr','#cfeaff',.03,coat=1),C.h) for _ in(0,1)]
        for o in L: o.data.materials[0]=mat('Lagr2','#dff0ff',.02,coat=1,alfa=.20)
    m1=fr('Esa vieja…'); m2=fr('era mi')
    def pose(f):
        T=f/FPS; t=(f-F0)/FPS; p=baston_en(B,(.22,-.32,0),rz=180)
        if TOMA=='T12':
            q=ss(m2[1]-.3,m2[1]+.4,T); ba=ss(m2[2]+.1,m2[2]+.7,T); C.pon(T,(0,-.62,0,180),lean=(6,0,0),cab=mas(vivo(T,0,.7),(-9+3*q+12*ba,4*q,-3)),mira=(-3,15-24*ba),par=max(parp(T,31,2.2)*(1-ba),pul(T,m2[2]+.05,m2[2]+.5,.18)),lid=(-7-7*q,5,16),ceja=(.004+.004*sn(T*9)*.4*q,-21-3*q),boca=(.0,-.75-.25*q,0,.12*sn(T*11)*q),R_=mano_b(p,-1,(0,1,0)),L_=caida(1))
            for i,(o,ti,x0) in enumerate(((L[0],m1[2]+.35,.082),(L[1],m2[2]-.2,-.078))):
                u=(T-ti)/1.55; o.hide_render=not 0<u<1; uu=.25*ss(0,.35,u)+.75*max(0,(u-.3)/.7)**1.7; z=-.028-.118*uu; x=x0+math.copysign(.012,x0)*sn(uu*2.4); o.location=(x,C.sup(x,z)-.004,z); o.scale=(.0085,.0055,.012*(1+.5*uu))
            k=ss(0,4.8,t); camara((.10-.05*k,.62-.18*k,1.49),(0,-.72,1.44+.01*k),60,2.6,rostro(C),T)
        else:
            u=ss(.55,1.5,t); s=ss(1.5,2.2,t); p=baston_en(B,(.22,-.34,0),rz=180); C.pon(T,(0,-.62,0,180),lean=(9-9*u,0,0),sube=.012*u,cab=mas(vivo(T,0,.6),(27-29*u,-3*s,-2)),mira=(0,8-8*u),par=max(parp(T,41,9)*0,pul(t,.35,.75,.2)),lid=(-13+3*u,3+6*s,-1+1*u),ceja=(-.004+.004*s,5*u),ceja2=.012*s,boca=(0,-.2+.95*s,0,.5*s),R_=mano_b(p,-1,(0,1,0)),L_=caida(1)); C.llavec.hide_render=True
            for o in [*C.llavec.children,*C.cordon]: o.hide_render=True
            k=ss(0,3.6,t); camara((.16-.10*k,.86-.38*k,1.30+.06*k),(0,-.65,1.38+.04*k),52,2.6,rostro(C),T)
elif TOMA=='T13':
    interior(True,False); C=chepe(); B=baston(); luz_int_r(); area((.5,.9,1.9),(0,.2,.95),10,.4,'#fff2dc'); k_=llave(None,(0,0,0),1.35); ca=fr('Solo saqué'); tp=ca[2]-.32
    cor=Tubo('CordK',mat('Cordon','#3a2a20',.8),None,40,8)
    def pose(f):
        T=f/FPS; t=(f-F0)/FPS; p=baston_en(B,(.34,-.34,0),rz=180); fi=V((.02,.17,.957)); h=V(kf(T,(0,(.10,-.36,1.30)),(ca[1]-.55,(.08,-.14,1.16),.6),(tp-.38,(.035,.06,1.016),.38),(tp+.32,(.03,-.02,1.05),.35),(tp+.6,(.10,-.30,1.02),.5)))
        C.pon(T,(0,-.62,0,180),lean=(8+9*ss(ca[1]-.3,tp,T),0,0),cab=mas(vivo(T),(12,0,0)),mira=(0,-14),par=parp(T,33),lid=(-10,0,8),ceja=(0,-10),boca=(0,-.2,0,0),R_=mano_b(p,-1,(0,1,0)),L_=dict(w=1,pos=tuple(h),dedos=(-.12,1,-.12),palma=(0,-.15,-1),forma='toma' if T<tp+.12 else 'suelta',polo=(.8,-.6,-.2)))
        for o in [*C.llavec.children,*C.cordon]: o.hide_render=True
        Tm,de,pa=C.mw[1]
        if T<tp: k_.location=Tm+de*.105+pa*.045; k_.rotation_euler=(R(90-90*ss(tp-.35,tp,T)),R(70*(1-ss(tp-.4,tp,T))),R(-60))
        if T>=tp-.04: k_.location=fi; k_.rotation_euler=(R(90),0,R(-60))
        A=k_.matrix_basis@V((-.074,0,0)); 
        if T<tp-.04: cor.pon([A,A+V((.03,-.02,-.05)),A+V((.05,-.05,-.13)),A+V((.02,-.07,-.05)),Tm+V((0,0,.0))],[.003]*5) if A.z>1.10 else cor.pon([A,A+V((.03,-.03,-.0)),A+V((.05,-.08,max(-.05,.957-A.z))),A+V((.0,-.10,max(-.05,.957-A.z))),Tm+V((0,0,.0))],[.003]*5)
        else: cor.pon([A,A+V((.05,-.01,0)),A+V((.10,-.06,0)),A+V((.05,-.12,0)),A+V((-.03,-.08,0)),A+V((-.02,-.02,0))],[.003]*6)
        k=ss(0,3.9,t); camara((.34-.08*k,.98-.16*k,1.40-.05*k),(.02,.02+.10*k,1.03-.05*k),46+8*k,2.8,(.02,.12,.99),T)
elif TOMA=='T15':
    interior(); foto((0,1.695,2.06),'tex/foto.png'); K=karla(); luz_int(); k_=llave(None,(.02,.17,.957),1.35); k_.rotation_euler=(R(90),0,R(-60)); a=fr('Don…'); b=fr('¿por qué')
    def pose(f):
        T=f/FPS; t=(f-F0)/FPS; o=bo('karla',f,.9,-.15); v=ss(.12,.62,t); m=ss(b[1]-.2,b[1]+.2,T)
        K.pon(T,(-.20,.90,0,150*(1-v)*.55),lean=(3+5*m,0,40*(1-v)),cab=mas(vivo(T,1),(-10*(1-v)+3*o[0],5*m,35*(1-v)-2)),mira=(14*(1-v),12*(1-v)+1),par=max(parp(T,51,2.6),pul(t,.2,.45,.1)),lid=(9*v,-3,5),ceja=(.012*v+.003,-13),boca=(max(o[0],.16*v*(1-ss(a[1]-.1,a[1],T))),*o[1:]),R_=dict(pos=tuple(kf(T,(0,(-.2,-.1,-.05)),(F0/FPS+.35,(-.05,-.20,.30),.45),(b[1]-.1,(-.12,-.33,.31),.4))),dedos=tuple(kf(T,(0,(0,-.4,-1)),(F0/FPS+.35,(.7,-.05,.75),.45),(b[1]-.1,(.2,-1,.35),.4))),palma=tuple(kf(T,(0,(1,0,0)),(F0/FPS+.35,(.2,1,-.1),.45),(b[1]-.1,(.3,.2,1),.4))),forma='plana'),L_=dict(pos=(.20,-.16,-.02),dedos=(-.4,-.7,-.4),palma=(-1,0,0)))
        K.cola.rotation_euler=(R(10*sn(t*7)*math.exp(-1.6*t)),0,R(26*sn(t*6)*math.exp(-1.6*t))); k=ss(0,3.5,t); camara((-.04-.05*k,-.80+.24*k,1.46),(-.17,.85,1.45),50,3,(-.2,.78,1.46),T)
elif TOMA=='T16':
    interior(); foto((0,1.695,2.06),'tex/foto.png'); G=maynor(); ce=celular(); luz_int(); a=fr('¿Cómo…'); b=fr('que sale'); ca=b[1]+.15
    def pose(f):
        T=f/FPS; t=(f-F0)/FPS; o=bo('maynor',f,1.05,-.45); s=ss(a[1]-.30,a[1]-.02,T); tem=.8*sn(T*31)*s
        G.pon(T,(.20,.88,0,-4),lean=(6-9*s,0,0),cab=mas(vivo(T),(9*(1-s)-3*s+tem*.4,0+3*ss(b[1],b[1]+.4,T),10*(1-s)-6+tem)),mira=(-8*s+4*(1-s),-20*(1-s)+1),par=pul(T,a[1]-.42,a[1]-.28,.09),lid=(-14*(1-s)+17*s,3-10*s,9*s),ceja=(.026*s,-15*s+4),boca=(max(o[0],.14*s,.42*ss(b[2],b[2]+.2,T)),*o[1:]),L_=dict(pos=(.13,-.34,.13-.02*s),dedos=(-.7,-.5,.5),palma=(.1,1,.25),forma='toma' if T<ca else 'suelta',polo=(1,.3,-.9)),R_=dict(pos=tuple(kf(T,(0,(-.2,-.36,.02)),(b[1]-.1,(-.24,-.30,.24),.4))),dedos=tuple(kf(T,(0,(.3,-1,-.05)),(b[1]-.1,(.1,-.7,.7),.4))),palma=tuple(kf(T,(0,(0,0,-1)),(b[1]-.1,(.6,-.8,.1),.4))),forma='suelta',polo=(-1,.3,-.9)))
        Tm,de,pa=G.mw[1]; l=Tm+de*.070+pa*.030+V((0,0,.035)); u=max(0,T-ca); ce.location=l-V((0,.10*u,4.9*u*u)); ce.rotation_euler=(R(-24+300*u),R(80*u),R(6)); 
        if ce.location.z<1.03: ce.location=(l.x,.40,.958); ce.rotation_euler=(R(90),0,R(24))
        k=ss(a[1]-.3,a[1]+.5,T)+.5*ss(a[1]+.5,F1/FPS,T); camara((.04,-1.10+.34*k,1.48),(.17,.85,1.47),50,2.8,(.2,.74,1.5),T)
# ---------- render ----------
def arg(n,d): return sys.argv[sys.argv.index(n)+1] if n in sys.argv else d
def principal():
    w,h,spp=[int(x) for x in arg('--res','1080,1920,24').split(',')]; sal=sys.argv[2]; os.makedirs(sal,exist_ok=True)
    if '--lista' in sys.argv: L=[int(x) for x in arg('--lista','').split(',')]
    elif '--muestra' in sys.argv: n=int(arg('--muestra','3')); L=[round(F0+(F1-1-F0)*(i+.5)/n) for i in range(n)]
    else: k,n=map(int,arg('--parte','0/1').split('/')); L=list(range(F0,F1))[k::n]
    c=S.cycles; S.render.engine='CYCLES'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.04; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=2; c.transparent_max_bounces=6; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4
    S.render.use_persistent_data=True; S.render.resolution_x,S.render.resolution_y,S.render.resolution_percentage=w,h,100; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.48; S.render.image_settings.file_format='PNG'; S.render.fps=24
    for f in L:
        p=os.path.abspath(f'{sal}/{f:04d}.png') if TOMA!='FOTO' else os.path.abspath(f'{sal}/foto.png')
        if os.path.exists(p): continue
        pose(f); a=time.time(); q=p[:-4]+'.tmp.png'; S.render.filepath=q; bpy.ops.render.render(write_still=True); os.replace(q,p); print('CUADRO',TOMA,f,round(time.time()-a,1),flush=True)
principal()
