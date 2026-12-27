"""Tomas H (avance) y A (lunes)."""
from motor_k import *
CX=-1.12
# ---------------- 1. avance
def sombra(x,y,e=3.7,rz=-14):
    k=Cangrejo(e,rod=.12); k.root.location=(x,y,.03); k.root.rotation_euler[2]=R(rz); fuera(k.root); return k
def relleno(k=1.): area((3,-12,7),(1,-2,1),520*k,7,'#9fb4f2'); spot((3.4,-9.0,3.4),(1.9,-3.6,1.1),620*k,'#ffd2a0',34,.6); spot((-3.5,-10.5,4.4),(-2.4,-3.2,1.1),700*k,'#c9ccff',50,.8)
@toma('H01')
def _(d):
    NOCHE(); K=Cam(); Q=fila_camas('vwl'); relleno(); k=sombra(-6.5,2.2); L=Q['l']; Q['l'].g.boc(.5,0,.05)
    def an(t):
        u=ss(.35,1.35,t); x=-5.6+4.5*ss(0,1.9,t); k.root.location=(x,1.6,.03); k.pinza(-1,(-.66,-.62,.05+.2*u),(-.2,-.8,.5),18); k.pinza(1,(.50,-.62,.0),(.1,-.8,.5),18); kv(k,t)
        L.pon(t,0,1.,2,(.25,.03,.05),sub=.22+.78*u,ex=lambda X,Y:.05*(1-abs(2*u-1))*ss(L.c.v[-1][1]-.55,L.c.v[-1][1],Y)); L.g.cejas(.2*u,-.5)
        for i,q in enumerate('vw'): Q[q].pon(t,1+i,1,(-14,10)[i])
        K.va(t/d,((2.75,-6.95,2.35),(1.92,-3.75,1.10),54),((2.62,-6.6,2.32),(1.93,-3.7,1.13),57),(1.98,-3.6,1.2),4,t=t,mano=.004)
    an.fijas=[L.g]; return an
@toma('H02')
def _(d):
    NOCHE(); K=Cam(); Q=fila_camas('wl'); relleno(); k=sombra(-1.1,1.6); L=Q['l']; T=fr('H02')[1]
    def an(t):
        a=ss(.45,.62,t)*(1-ss(T-.35,T-.20,t)); k.root.location=(-1.1+.5*sn(t*.9),1.6,.03); kv(k,t); L.pon(t,0,(1-.72*a,1.),2+3*a,(-.2,.02,.045),oj=(-.9*a,.9*a),cej=(.8*a,-.8)); Q['w'].pon(t,2,1,10)
        K.va(t/d,((2.18,-5.55,2.55),(1.97,-3.55,1.18),74),((2.14,-5.35,2.52),(1.97,-3.52,1.2),78),(1.98,-3.7,1.35),3.2,t=t,mano=.003)
    an.fijas=[L.g]; return an
@toma('H03')
def _(d):
    NOCHE(); K=Cam(); Q=fila_camas('wl'); relleno(); k=sombra(-.9,1.5); L=Q['l']; T=.55
    def an(t):
        p1,p2=pul(t,T,T+.13,.09,.14),pul(t,T+.42,T+.55,.09,.14); m=pul(t,.02,.40,.12); k.pinza(-1,(-.66,-.70,-.02-.13*(p1+p2)),(-.1,-.8,.2),10); kv(k,t)
        ex=lambda X,Y: -.075*(p1+p2)*math.exp(-((X-.05)/.17)**2-((Y+.10)/.20)**2)-.05*m*math.exp(-((X-.40)/.10)**2-((Y-.05)/.25)**2)
        L.pon(t,0,1.,4,(.25,.03,.05),ex=ex); Q['w'].pon(t,2,1,10); K.va(t/d,((3.05,-6.6,1.95),(1.98,-4.15,1.02),58),((3.0,-6.4,1.92),(1.98,-4.1,1.04),60),(2.0,-4.3,1.2),3.4,t=t,mano=.003)
    an.fijas=[L.g]; return an
@toma('H04')
def _(d):
    NOCHE(); K=Cam(); Q=fila_camas(); relleno(); spot((-7,-12,6),(-3,-3,1),900,'#a9bcff',50,.8); spot((-.6,-9.6,2.9),(5.4,1.8,1.7),2600,'#ffd2a0',26,.5).data.shadow_soft_size=.05; k=sombra(3.,-2.4,1.6,-8)
    def an(t):
        u=ss(0,d*.9,t); k.root.location=(1.2+1.75*u,-2.4,1.15); k.root.rotation_euler[1]=R(9*u); k.pinza(-1,(-.70,-.30,.10+.2*u),(-.5,-.2,.8),34); k.pinza(1,(.66,-.35,.30+.25*u),(.35,-.2,.9),34); kv(k,t)
        for i,q in enumerate('bpcvwl'): Q[q].pon(t,i*1.3,1,(-10,8,-12,14,-8,4)[i])
        K.va(t/d,((-1.0,-11.4,3.0),(-1.0,-1,1.5),42),((-.8,-10.9,3.1),(-.7,-1,1.6),43),(0,-4,1),8,t=t,mano=.005)
    an.fijas=[Q['l'].g]; return an
@toma('H05')
def _(d):
    NOCHE(ex=.85); K=Cam(); C=V((.6,-7,1.3)); m=V(LUNA).normalized(); P=C+m*11.; k=Cangrejo(3.7); k.root.rotation_euler[2]=R(-20); W=V((-.60,-.55,.10)); area((3,-12,7),(1,-2,1),220,7,'#8fa6ee')
    der={o.name for o in k.pz[1][2].children_recursive}
    for o in k.root.children_recursive:
        n=[];q=o
        while q: n.append(q.name.split('.')[0]); q=q.parent
        if 'CPi' not in n or o.name in der: o.hide_render=True
    def an(t):
        u=ss(.05,1.15,t); k.pinza(-1,W,(-.05,.0,1.),64-56*ss(.70,1.15,t)); w=k.root.rotation_euler.to_matrix()@(V((W.x,W.y,W.z+.55+.30*1.62))*3.7); k.root.location=P-w+V((.0,0,-4.2*(1-u)-1.1*(1-ss(.8,1.35,t)))); EXA[0]=NEG['ex']-9*ss(1.25,1.5,t); K.va(t/d,(C,C+m*10+V((0,0,-.4)),70),(C,C+m*10+V((0,0,-.4)),76),tuple(P),9)
    return an
# ---------------- 2. lunes
@toma('A01')
def _(d):
    DIA(); K=Cam(); c,g=en_cama(); cosas_lejos()
    def an(t):
        u=ss(.15,.75,t)*(1-ss(1.45,1.95,t)); a=ss(.9,1.3,t); mir(g,t,2.5,cab=(-10*u+2,6*u,8-4*a),oj=(.1*a,.1),cej=(.7*u,-.5),bo=(.3,.75*u,.055)); g.parp(1-ss(.85,1.15,t)); manos(g,lerp((-.32,-.24,.24),(-.50,-.05,.66),u),lerp((.32,-.24,.24),(.50,-.05,.62),u)); g.tor.rotation_euler=(R(-5*u),0,0); K.va(t/d,((-.35,-8.1,1.62),(-1.05,-4.7,1.32),52),((-.30,-7.8,1.60),(-1.05,-4.7,1.36),54),(-1.0,-5.0,1.4),4,t=t,mano=.004)
    return an
@toma('A02')
def _(d):
    DIA(); K=Cam(); c,g=en_cama(); cosas_lejos(); D=D_(1.52,-4.95,-16); servilleta(D); lata(None,(2.16,-5.15,.27),.225,.46,(R(-90),0,R(158)))
    def an(t):
        a=ss(.3,.6,t); b=ss(.95,1.25,t); mir(g,t,2.2,cab=(-2,0,26*a-34*b),oj=(.6*a-1.1*b,.1),cej=(.4+.8*a,-.7),bo=(-.3,.20+.25*a,.05)); manos(g,(-.32,-.24,.24),(.32,-.24,.24),(-1,.3,-.4),(1,.3,-.4)); dv(D,t,.4,(-4,0,-10),(-.5,.2)); K.va(ss(0,1.15,t),((.10,-8.7,1.60),(-.95,-4.7,1.36),50),((1.35,-10.9,1.75),(-.02,-2.2,1.42),44),(-.9,-4.8,1.1),6,t=t,mano=.004)
    return an
@toma('A03')
def _(d):
    DIA(); K=Cam(); g=L_(-2.15,-1.75,-84); arena_suelta(-4.9,-3.0,.150,34,1.5); arena_suelta(-3.7,-2.7,.148,8,.5,3); spot((2.5,-6,5),(-5,-2.8,.3),500,'#ffe6c4',46,.8)
    def an(t): mir(g,t,1,-2.15,-1.75,-84,cab=(6,0,-22+8*sn(t*1.3)),oj=(0,-.2),cej=(1,-.8),bo=(-.6,.1,.05)); manos(g,(-.33,-.05,.05),(.33,-.05,.05)); K.va(t/d,((2.1,-4.5,2.45),(-5.2,-2.75,.55),46),((1.6,-4.2,2.3),(-5.2,-2.75,.55),47),(-3,-2.6,.6),7,t=t,mano=.004)
    return an
@toma('A04')
def _(d):
    DIA(); K=Cam(); cosas_fila(); D=D_(1.12,-4.75,-20); servilleta(D); lata_calle(1.72,-4.85)
    def an(t): dv(D,t,.4,(4,0,-30),(-.7,0)); K.va(t/d,((-2.05,-6.5,1.45),(-1.75,-2.6,1.12),41),((1.15,-7.3,1.02),(1.22,-4,.62),47),(-.2+1.2*t/d,-3.6,.9),5.5,t=t,mano=.004)
    return an
@toma('A05')
def _(d):
    DIA(); K=Cam(); cosas_fila(); D=D_(1.12,-4.75,-20); servilleta(D); l=lata_calle(1.72,-4.85); r0=tuple(l.rotation_euler)
    def an(t):
        a=ss(.4,.7,t)-ss(1.7,1.95,t); b=ss(1.75,2.0,t)*(1-ss(3.0,3.3,t)); dv(D,t,.6,(-4+8*b,0,-34*a+24*b),(-.7*a+.7*b,.1)); w=tiembla(t,(2.75,3.0),.05,40,9); l.rotation_euler=(r0[0],w,r0[2]); K.va(t/d,((.95,-7.6,.92),(1.36,-4.7,.42),52),((1.05,-7.05,.80),(1.42,-4.7,.40),56),(1.2,-4.95,.4),3.6,t=t,mano=.003)
    return an
@toma('A06')
def _(d):
    DIA(); K=Cam(); b=berta(); b.root.location=(.62,-4.15,.045); E=escoba_(); g=L_(-.80,-4.75,30); f=voz('A06')
    def an(t):
        k=hq('A06','berta',t); k2=hq('A06','lia',t); a=ss(.05,.35,t); u=ss(f[1][0]-.15,f[1][0]+.15,t); mir(b,t,1,.62,-4.15,-34,cab=(6-3*k,0,-26*(1-a)-4),oj=(-.5,-.4),cej=(.2,.9),bo=(-.6,.10+k*.9,.065)); barre(b,E,(.105,-4.91,.075),-34,0,1.10,.78,.0)
        mir(g,t,2.4,-.80,-4.75,30,cab=(-4,0,16+4*u),oj=(.6,.4),cej=(.7,-.7-.3*u),bo=(-.3,k2*.8,.055)); manos(g,(-.33,-.06,.04),lerp((.33,-.06,.04),(.40,-.20,.22),u)); K.va(t/d,((-.05,-8.35,1.45),(-.05,-4.4,1.22),50),((-.08,-8.0,1.42),(-.06,-4.4,1.24),51),(-.2,-4.6,1.2),4.5,t=t,mano=.004)
    return an
def recuerdo(mac=True):
    """pared rosada con la puerta, luz de tarde"""
    EXA[0]=.55; mundo('#fbeedd',.60); sol((.45,.75,-.62),3.6,'#ffe0b4',2); mu=AN_._mur('Murosa',*MUR['rosa']); [bl('MuR',(q*3.13,.25,1.6),(5.0,.4,3.4),mu,None,.0) for q in(-1,1)]; bl('MuR',(0,.25,2.95),(1.36,.404,1.45),mu,None,.0); bl('PisR',(0,-2,-.05),(14,7,.1),wm('PisR',lambda:RL.simple('PisR','#9a5f42','#b87c56',1.8,.8,None,.4,.01).m),None,.0); area((-3,-6,3.4),(0,0,1.2),120,3,'#ffe9cc'); mac and (maceta(1.35,-.35,0,1.4,0),maceta(1.75,-.45,0,1.1,1))
@toma('A07')
def _(d):
    recuerdo(); K=Cam(); M=puerta_marco(rayas=4); g=L_(-.54,-.62,8,0); g.root.scale=(.82,)*3; a=abuelo(); a.root.location=(.38,-.90,0); lp=lapiz(None,(0,0,0),(R(100),0,R(-150))); r=rayita(M,(-.56,-.083,RAY[4]),4); po=mat('MotaR','#fff0c8',.5,em=2.5); rr=random.Random(5); PO=[(esfera('MotaR',(0,0,-9),rr.uniform(.004,.009),po,nu=6,nv=4),V((rr.uniform(-1.4,1.4),rr.uniform(-1.6,-.6),rr.uniform(.6,2.2))),rr.uniform(0,6)) for _ in range(40)]
    def an(t):
        w=.055*sn(t*9)*pul(t,1.5,2.9,.15); r.scale=(max(.01,ss(1.5,2.3,t)),1,1); mir(g,t,2,-.54,-.62,8,cab=(-2,0,0),oj=(.1,.9),cej=(.8,-.6),bo=(.9,.1,.06)); g.root.location[2]=.02*pul(t,.7,1.3,.2); manos(g,(-.29,-.06,.0),(.29,-.06,.0)); vida(a,t,1); a.root.rotation_euler[2]=R(-48); a.cab.rotation_euler=(R(18),0,R(-14)); a.mira(-.4,-.6); a.boc(.8,.05,.07)
        h=V((-.40+w,-.27,1.51+.08*(1-ss(.6,1.3,t)))); a.mano(-1,mundo_a_tor(a,h),(-.8,-.5,.2)); a.mano(1,(.40,-.10,.06)); lp.location=h+V((-.05,.175,-.105)); lp.rotation_euler=(R(58),R(14),0)
        for o,p,q in PO: o.location=p+V((.10*sn(t*.5+q),.05*sn(t*.7+q),.05*sn(t*.9+2*q)))
        K.va(t/d,((-1.05,-4.3,1.46),(-.10,-.2,1.16),52),((-.95,-3.9,1.46),(-.16,-.2,1.24),58),(-.4,-.7,1.2),4,t=t,mano=.003)
    return an
@toma('A08')
def _(d):
    recuerdo(); K=Cam(); M=puerta_marco(rayas=6)
    def an(t): K.va(t/d,((-.12,-1.62,1.06),(-.50,0,1.14),58),((-.22,-1.36,1.36),(-.52,0,1.33),62),(-.56,-.08,1.3),3.2,t=t,mano=.002)
    return an
def dedos(g):
    """los dedos empujan la punta del zapato"""
    Q=[]
    for s,_,b in g.pi:
        for i in range(3): x=-.42+.42*i; Q.append((esfera('DedZ',(x,-.80,-.12),(.26,.20,.34),b.data.materials[0],b,nu=14,nv=10),i+(s>0)*1.3,x))
    def an(t):
        for o,p,x in Q: m=max(0,sn(t*5.2+p*1.1)); o.location=(x,-.80-.13*m,-.12+.05*m)
    return an
@toma('A09')
def _(d):
    DIA(); K=Cam(); g=L_(-.2,-5.0,12); De=dedos(g); f=voz('A09')
    def an(t): mir(g,t,1,-.2,-5.0,12,cab=(20,0,0)); a=ss(f[0][1]-.9,f[0][1]-.3,t); g.pie(1,(.13,-.02-.05*a,.0),R(8),R(-9*a)); g.pie(-1,(-.13,0,0),R(-8)); De(max(t,.5)); K.va(t/d,((.45,-7.0,.60),(-.14,-5.0,.20),84),((.30,-6.6,.46),(-.14,-5.05,.17),88),(-.1,-5.15,.1),3.0,t=t,mano=.003)
    return an
@toma('A09b')
def _(d):
    DIA(); K=Cam(); g=L_(-.2,-5.0,6)
    def an(t): u=ss(1.1,1.5,t); mir(g,t,2.6,-.2,-5.0,6,cab=(12-14*u,0,-2+2*u),oj=(0,-.7+.75*u),cej=(-.2,.7-1.1*u),bo=(-.35-.2*(1-u),0,.05)); manos(g,(-.31,-.08,.05),(.31,-.08,.05)); K.va(t/d,((.16,-7.55,1.36),(-.16,-5.0,1.24),62),((.12,-7.1,1.34),(-.16,-5.0,1.26),66),(-.18,-5.3,1.25),3.2,t=t,mano=.003)
    return an
@toma('A10')
def _(d):
    DIA(); K=Cam(); g=L_(-4.05,-2.8,70,.152); arena_suelta(-5.6,-3.0,.150,26,1.3); spot((1.5,-6,4),(-4.1,-2.8,.9),420,'#ffe6c4',40,.8)
    def an(t): u=ss(2.0,2.6,t); mir(g,t,1,-4.05,-2.8,70,cab=(8-6*u,0,-14*u),oj=(.3*u,-.5+.5*u),cej=(.8,-1.),bo=(-.5,.05,.05)); manos(g,(-.29,-.10,.04),(.29,-.10,.04)); K.va(t/d,((-.9,-3.6,1.45),(-4.1,-2.75,1.05),54),((.95,-4.0,1.85),(-4.4,-2.7,.95),46),(-4,-2.9,1),5,t=t,mano=.004)
    return an
