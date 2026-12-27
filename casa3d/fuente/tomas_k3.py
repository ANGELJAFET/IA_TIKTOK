"""Tomas D: el ladrón, la casita y la puerta."""
from motor_k import *
from tomas_k1 import relleno,sombra
from tomas_k2 import portal,abre_
from gente import camina,gcamina
from base3 import bocanada
def farol_(x,y,e=150):
    """farolito de piso que se prende: devuelve f(k)"""
    a=set(lib.S.collection.objects); s=farola_suelo(x,y,e); l=[o for o in lib.S.collection.objects if o not in a and o.name.startswith('Pt')][0]
    def f(k): l.data.energy=e*k; s.hide_render=k<.3
    return f
@toma('D01')
def _(d):
    NOCHE(ex=1.3); K=Cam(); X,y=portal(); MA['luz'].data.energy=26; abre_(1); D.objects  # puerta abierta
    [setattr(o.data,'materials',o.data.materials) for o in ()]
    for o in lib.S.collection.objects:
        if o.name.startswith('PoF'): o.data.materials.clear(); o.data.materials.append(mat('NegroP','#050304',1.))
    q=Durm(panadero(),4.4,y,-90,.22,1.12,None,TELAS[0],.30,16,rul=.10); w=Durm(berta(),-.55,10.6,8,.03,1.5,None,TELAS[2],.36,14,rul=.06); spot((-3.6,2.2,4.2),(1.8,6.6,.9),760,'#ffd2a0',44,.6); spot((-6,1,6),(0,9,1),500,'#a9bcff',50,.8); k=sombra(-2.6,9.6,3.7,30)
    def an(t):
        u=ss(-.4,3.6,t); u=u+.03*sn(u*tau*2)/1.; q.c.g.location=(4.75-3.5*u,y,.22+.03*sn(t*3)-.0*u); q.c.g.rotation_euler=(R(1.2*sn(t*2.3)),0,R(-90)); q.pon(t,0,1,10*sn(t*.8),(.5,.10+.14*max(0,sn(t*2.1)),.055)); w.pon(t,2,1,6); k.root.location[0]=-2.6-.6*u; kv(k,t)
        K.va(t/d,((-2.15,2.35,1.85),(2.05,6.7,1.05),46),((-2.0,3.0,1.75),(1.65,6.8,1.0),48),(1.9,6.5,1),5,t=t,mano=.004)
    return an
@toma('D02')
def _(d):
    NOCHE(ex=1.15); K=Cam(); Q=fila_camas(); relleno(1.2); spot((-7,-12,7),(-3,-3,1),900,'#a9bcff',50,.8); k=sombra(-3.,3.4,3.7,0)
    def an(t):
        for i,q in enumerate('bpcvwl'): Q[q].pon(t,i*1.3,1,(-10,8,-12,14,-8,4)[i])
        a=ss(-.5,.45,t); b=ss(.35,1.25,t); Q['w'].c.g.location[1]=-4.2+3.4*(1-a); Q['l'].c.g.location[1]=-4.25+4.4*(1-b); Q['l'].c.g.rotation_euler[2]=R(5*(1-b)); k.root.location=(-3+3.2*ss(0,1.5,t),3.4,.03); kv(k,t)
        K.va(t/d,((-1.6,-10.9,5.3),(-1.7,-3.4,.55),36),((-1.3,-10.4,5.0),(-1.4,-3.4,.6),37),(-1,-4,.8),9,t=t,mano=.004)
    an.fijas=[Q['l'].g]; return an
def arropa_(d,rie=0,dur=1.35,cam=None):
    K=Cam(); Q=fila_camas('vwl'); relleno(); k=sombra(-6.5,2.2); L=Q['l']
    def an(t):
        u=ss(.10,dur-.25,t); k.root.location=(-3.4+2.4*ss(0,dur,t),1.6,.03); k.pinza(-1,(-.66,-.62,.05+.2*u),(-.2,-.8,.5),18); k.pinza(1,(.50,-.62,.0),(.1,-.8,.5),18); kv(k,t)
        L.pon(t,0,1.,2,(.25+.85*rie*ss(dur-.4,dur+.1,t),.03,.05+.02*rie),sub=.22+.78*u,ex=lambda X,Y:.05*(1-abs(2*u-1))*ss(L.c.v[-1][1]-.55,L.c.v[-1][1],Y)); L.g.cejas(.2*u+.5*rie*u,-.5)
        for i,q in enumerate('vw'): Q[q].pon(t,1+i,1,(-14,10)[i])
        a,b=cam or (((2.70,-6.7,2.33),(1.93,-3.72,1.12),58),((2.62,-6.4,2.30),(1.93,-3.68,1.14),61)); K.va(t/d,a,b,(1.98,-3.6,1.2),4,t=t,mano=.004)
    an.fijas=[L.g]; return an
@toma('D03')
def _(d): NOCHE(); return arropa_(d,0,1.2)
SOGA=lambda: Tubo('Cuerda',mat('Soga','#c9a46a',.9),None,40,8,(1,18))
@toma('D04')
def _(d):
    NOCHE(ex=1.0); K=Cam(); relleno(1.1); c=Cama(1.98,-4.25,0,1.0,1.75,('#3f8f8a','#f3e6c8'),bulto_piernas,-.03,almo=((0,.755,.70),(.36,.075,.17)),z=.03); g=lia_cama(c); w=Durm(vecino(3,0,0,alto=1.02),.62,-4.2,0,.03,1.04,None,TELAS[3],.25); f=voz('D04')[0]; T_=SOGA(); fa=farol_(3.02,-4.9,60)
    def an(t):
        k=hb('D04',t); u=ss(-.02,.16,t); j=ss(.14,.30,t); fa(1); w.pon(t,2,1-.0*j,8,(.5,.1,.05)); g.tor.rotation_euler=(R(-8*(1-u)-8*j),0,R(6*j)); mir(g,t,2.4,cab=(6*(1-u)-10*j,0,14*j-6),oj=(.3,.6),cej=(.7,1.2-.8*j),bo=(-.5,.35+k*.75,.065)); g.parp(1-ss(.0,.08,t))
        a=lerp((-.10,-.36,.16),(-.26,-.36,.26),j); b=lerp((.16,-.40,.20),(.30,-.36,.42),j); g.mano(-1,a,(-1,.2,-.5)); g.mano(1,b,(1,.1,-.5)); bpy.context.view_layer.update(); M=g.tor.matrix_world; p=M@(a+V((0,-.07,0))); q=M@(b+V((0,-.07,0))); e=V((2.62,-4.78,.90)); T_.pon([q+V((.0,-.03,-.16)),q+V((0,-.02,.0)),(q+p)/2+V((0,-.02,.03)),p,(p+e)/2+V((.10,-.05,.10)),e,V((2.95,-5.05,.30)),V((3.3,-5.7,.17)),V((4.0,-7.,.17))],[.014]*9)
        K.va(ss(0,.5,t),((2.15,-7.75,1.75),(1.75,-4.1,1.22),56),((2.10,-7.2,1.60),(1.86,-4.1,1.34),58),(1.95,-4.2,1.3),4,t=t,mano=.006)
    return an
PO=[(-1.75,-5.3,.56,140,0),(-.75,-6.0,.48,30,1),(.15,-5.2,.60,-60,0),(1.05,-4.5,.50,80,2),(1.95,-5.4,.55,-20,1),(-1.35,-3.6,.50,200,2),(.35,-3.2,.46,110,0),(1.75,-2.7,.52,-100,1),(-.5,-1.9,.5,40,2)]
@toma('D05')
def _(d):
    NOCHE(ex=1.0); K=Cam(); O=[(olla(None,(x,y,.05),e),x,y,e,a,.05+.13*s) for x,y,e,a,s in PO]; F=[(farol_(x,y,e),t0) for x,y,e,t0 in((-2.35,-4.2,190,.55),(-1.95,-.6,170,.75),(2.35,-3.7,190,.65),(1.7,-.4,170,.9),(.1,.9,150,1.05))]; relleno(1.3)
    def an(t):
        for o,x,y,e,a,t0 in O:
            q=max(0,t-t0); c,s=cs(R(a)),sn(R(a)); u=min(1,q/.42); h=.62*4*u*(1-u) if u<1 else .10*max(0,math.sin((q-.42)*14))*math.exp(-(q-.42)*6); m=ss(0,.55,q); r=.36*e; dz=.05+r*m+h
            o.location=(x+c*.30*m,y+s*.30*m,dz); o.rotation_euler=(R(86*m+22*sn(q*16)*math.exp(-q*3.4)*(q>0)),0,R(a+90+30*m))
        for f,t0 in F: f(ss(t0,t0+.12,t)*(1+.12*sn(t*23+t0*9)))
        K.va(t/d,((-.35,-10.2,1.15),(.05,-4,.55),46),((-.25,-9.7,1.25),(.05,-4,.75),45),(0,-5,.4),7,t=t,mano=.010)
    return an
def ladron(ollas=True,cama=True,luz=1.):
    """la escena de la muestra: Lía en su cama, el cangrejo con la casita"""
    r={}; NOCHE(ex=.85)
    c=r['c']=Cama(-1.75,-5.6,46,1.05,1.75,('#3f8f8a','#f3e6c8'),bulto_piernas,-.03,almo=((0,.755,.70),(.36,.075,.17))); g=r['g']=lia_cama(c)
    r['d1']=Durm(vecino(2,0,0),-4.45,-2.7,40,.16,1.10,None,TELAS[0],.25); r['d2']=Durm(gorrito(vecino(4,0,0),'#5f8a4f','#efe6cc'),-6.1,-.1,34,.16,1.10,None,TELAS[1],.25)
    k=r['k']=Cangrejo(3.7,rod=.12); k.root.location=(.62,1.4,.03); k.root.rotation_euler[2]=R(-4); h=r['h']=casa_suelta(3.4,2.6,'rosa',2,'pv',1.0); carga_casa(k,h,.0,-4)
    dm=r['dm']=D_(.02,-6.0,24)
    if ollas:
        for x,y,rz,e_ in((.75,-4.9,20,.55),(1.75,-5.6,-50,.62),(2.45,-4.6,80,.5),(1.5,-3.7,130,.45)): o=olla(None,(x,y,.03+.36*e_),e_); o.rotation_euler=(R(84),0,R(rz))
    farola_suelo(-.20,-3.6,170); farola_suelo(2.6,-3.1,150); r['s0']=spot((-1.0,-10.5,3.4),(-1.4,-5,1.0),760,'#ffd2a0',34,.4); r['s1']=spot((.5,-10,3.0),(1.0,1.2,3.4),1250*luz,'#ffc68c',40,.6); r['s2']=spot((6,-5,8),(1.2,2.2,5),420*luz,'#9fb8ff',46,.8); spot((-8,-4,6),(-3.6,2.6,.8),900,'#a9bcff',60,.8)
    area((3,-12,7),(1,-2,1),420,7,'#8fa6ee')
    def base(t,susto=1.):
        r['d1'].pon(t,1,1,6); r['d2'].pon(t,2,1,-6); mir(g,t,2.4,cab=(-14,0,30),oj=(.9,.7),cej=(1.3,-.9),bo=(-.5,.55+.1*sn(t*5),.055)); manos(g,(-.36,-.26,.40),(.36,-.26,.40),(-1,.3,-.4),(1,.3,-.4)); w=susto*(.5+.5*sn(t*17)); dv(dm,t,.5,(-22,0,26),(.4,.7),al=22+10*w,pi=16+10*w)
    r['base']=base; return r
PIN=((-.72,-.52,.18),(-.45,-.25,.86)),((.60,-.62,-.12),(.30,-.75,.35))
def pinp(k,ab=30,j=0.): k.pinza(-1,V(PIN[0][0])+V((0,0,j)),PIN[0][1],ab); k.pinza(1,V(PIN[1][0])+V((0,0,j)),PIN[1][1],ab)
@toma('D06')
def _(d):
    r=ladron(); K=Cam(); k=r['k']; e1,e2=r['s1'].data.energy,r['s2'].data.energy
    def an(t):
        r['base'](t,.4); u=ss(.5,2.7,t); r['s1'].data.energy=e1*(.18+.82*ss(.6,2.2,t)); r['s2'].data.energy=e2*(.2+.8*ss(1.4,2.7,t)); r['s1'].rotation_euler=(V((1.0,1.2,.9+2.5*u))-r['s1'].location).to_track_quat('-Z','Y').to_euler()
        kv(k,t,0,.35); k.mira(-.45,-.6); k.boc(-.7,.10); pinp(k,30+6*sn(t*1.7),.012*sn(t*1.6)); K.va(ss(.35,3.0,t),((.35,-11.0,.80),(.55,.6,.85),50),((.25,-12.4,1.25),(-.25,1.0,3.10),37),lerp((1,.0,.8),(.4,-2,2),u),7,t=t,mano=.004)
    return an
@toma('D07')
def _(d):
    r=ladron(); K=Cam(); k=r['k']; T=1.05
    def an(t):
        r['base'](t); u=ss(T,T+.22,t); w=u*.010*sn(t*46); kv(k,t,0,.35*(1-u),-.42*u-.02); k.cu.location[2]=k.alto-.13*u+w; k.cu.rotation_euler=(R(5*u),0,R(w*60)); k.mira(-.35+.1*sn(t*9)*u,-.62); k.boc(-.6-.3*u,.10-.02*u); a,b=PIN; k.pinza(-1,lerp(a[0],(-.66,-.60,-.04),u),lerp(a[1],(.30,-.62,.62),u),30-18*u); k.pinza(1,lerp(b[0],(.60,-.62,-.06),u),lerp(b[1],(-.25,-.62,.62),u),30-18*u)
        K.va(ss(0,d,t),((.10,-6.6,2.55),(.62,.2,3.05),40),((.18,-6.2,2.5),(.66,.2,2.95),44),(.7,-.4,3),5,t=t,mano=.004)
    return an
@toma('D08')
def _(d):
    r=ladron(); K=Cam(); k=r['k']; f=voz('D08'); T=f[1][0]; spot((-3.4,-7.5,5.2),(.8,2.0,4.9),620,'#ffd9b8',30,.5)
    def an(t):
        r['base'](t,.3); kv(k,t,0,.8); k.cu.location[2]-=.10; k.mira(-.4,-.7); k.boc(-.8,.09); k.pinza(-1,(-.66,-.60,-.04),(.30,-.62,.62),12); k.pinza(1,(.60,-.62,-.06),(-.25,-.62,.62),12); u=ss(.15,1.55,t); v=ss(T-.12,T+.25,t); A=lerp((-.2,-7.4,2.9),(-1.4,-8.2,4.2),u); B=lerp((.7,.4,3.0),(.85,1.4,4.75+.25*v),u); al=42+20*v; K.va(0,(tuple(A),tuple(B),al),(tuple(A),tuple(B),al),(.8,.6,4),6,t=t,mano=.004)
    return an
def devuelve():
    """el cangrejo, en la calle, le pone la casita a su lote"""
    r={}; NOCHE(ex=.92); k=r['k']=Cangrejo(3.7,rod=.12); k.root.location=(.35,-2.8,.03); k.root.rotation_euler[2]=R(-90); h=r['h']=casa_suelta(2.3,2.6,'rosa',2,'pv',1.0); h.rotation_euler=(0,0,R(90)); r['p']=V((-3.05,-2.8,.15)); farola_suelo(-1.9,-6.6,170); farola_suelo(-2.2,.4,140); spot((-2.6,-13.5,4.2),(-3.4,-3.6,1.6),1500,'#ffcf9c',44,.6); spot((3.5,-10,5),(.2,-3,2.4),800,'#ffc68c',36,.6); area((-2,-14,8),(-2,-2,1),520,7,'#8fa6ee'); return r
def agarra(k,dz=0.,ab=20): k.pinza(-1,(-.62,-.78,.10+dz),(.03,-1,.10),ab,(-.62,-.56,.10)); k.pinza(1,(.54,-.80,.10+dz),(-.03,-1,.10),ab,(.56,-.56,.10))
@toma('D09')
def _(d):
    r=devuelve(); K=Cam(); k,h=r['k'],r['h']
    def an(t): z=.62-.26*ss(0,d,t)+.012*sn(t*9); kv(k,t,0,.2); k.mira(0,-.6); k.boc(.2,.09); agarra(k,z*.12); h.location=r['p']+V((0,0,z)); h.rotation_euler=(R(1.5*sn(t*3)),R(3.5),R(90)); K.va(t/d,((-2.0,-13.2,1.25),(-2.35,-2.6,1.75),42),((-2.1,-12.2,1.15),(-2.45,-2.6,1.60),43),(-2.2,-4,1.4),8,t=t,mano=.004)
    return an
@toma('D10')
def _(d):
    r=devuelve(); K=Cam(); k,h=r['k'],r['h']; o=olla(None,(-.7,-6.6,.05),.62); T=.42
    def an(t):
        q=max(0,t-.02); u=min(1,q/.36); m=ss(0,.45,q); o.location=(-.7+.28*m,-6.6,.05+.36*.62*m+(1.5*(1-u)**1*u*1.0+.9*(1-u) if u<1 else .12*abs(sn((q-.36)*15))*math.exp(-(q-.36)*5))); o.rotation_euler=(R(14+72*m),0,R(60+50*m))
        j=pul(t,T,T+.10,.10,.24); v=ss(T+.12,T+.36,t); kv(k,t,0,.2,-.14*ss(T-.05,T+.05,t)-.02); k.root.location[2]=.03+.55*j; k.mira(0,.2); k.boc(-.8,.13); agarra(k,.05+.10*j,20+40*ss(T,T+.1,t)); z=.36+.35*j*(1-v)-.36*v**2; h.location=r['p']+V((0,0,max(0.0,z))); h.rotation_euler=(R(-5*ss(T+.1,T+.3,t)),R(3.5-7*v),R(90)); K.va(t/d,((-2.1,-12.2,1.15),(-2.45,-2.6,1.60),43),((-2.1,-11.9,1.15),(-2.45,-2.6,1.55),44),(-2.2,-4,1.4),8,t=t,mano=.004+.02*ss(T,T+.1,t)); EXA[0]=NEG['ex']-11*ss(T+.42,T+.50,t)
    return an
ZQ=1.262
def pedazo(k,p=None):
    """pedazo del poste con las rayitas: 0 abajo (hasta la quebrada), 1 arriba. Origen en la quebrada, la cara con rayas mira a -Y"""
    g=vac('Pedazo',(0,0,0),p); m=mad('MarcoL','#8a5a34','#b98250',.35); D_=[(-.075,.010),(-.052,-.022),(-.030,.026),(-.010,-.018),(.014,.034),(.034,-.012),(.054,.020),(.075,-.016)]
    if k==0: pts=[(.075,-.86),(-.075,-.86)]+D_
    else: pts=[(-.075,.66),(.075,.66)]+[(x,z*.72+.004*(-1)**i) for i,(x,z) in enumerate(D_)][::-1]
    poly('PeM',pts,.16,m,g,b=.004); poly('PeA',[(x*.93,z+(.004 if k==0 else -.004)) for x,z in (D_ if k==0 else D_[::-1])]+[(.07*(1 if k==0 else -1),-.05 if k==0 else .06),(-.07*(1 if k==0 else -1),-.05 if k==0 else .06)],.15,madera('MadCl','#e2b276'),g,b=0)
    for i,z in enumerate(RAY[:6]):
        if (z<ZQ)==(k==0): setattr(rayita(g,(0,-.085,z-ZQ),5),'scale',(1,1.5,2.2))
    return g
def casa_puesta(): h=casa_suelta(2.6,2.6,'rosa',2,'v',1.0); h.location=(-3.05,-2.8,.15); h.rotation_euler=(0,0,R(90)); return h
@toma('D11')
def _(d):
    NOCHE(ex=1.0); K=Cam(); casa_puesta(); a=pedazo(0); a.location=(-1.78,-5.35,.155); a.rotation_euler=(R(-90),0,R(-52)); b=pedazo(1); b.location=(-1.40,-5.02,.160); b.rotation_euler=(R(-90),0,R(-24)); m=mad('MarcoL','#8a5a34','#b98250',.35); bl('MaP',(-.55,-3.1,.15),(.15,1.9,.16),m,None,.012,(0,0,R(38))); bl('MaD',(-1.75,-2.6,.13),(1.3,.15,.18),m,None,.012,(0,0,R(12))); h=bl('HoL',(.9,-4.5,.09),(.96,1.98,.06),mad('HojaL','#3f6f7f','#5f93a0',.35),None,.012,(0,0,R(-28))); farola_suelo(-2.6,-6.4,120); spot((-3.2,-9,3.2),(-1.5,-5.1,.1),1100,'#ffe2bd',34,.4); po=bocanada((-1.6,-4.6,.2),(-.45,),12,'#d8c8a8',.14,3,.5,.2); rr=random.Random(8); [bl('Ast',(-1.55+rr.gauss(0,.16),-5.17+rr.gauss(0,.12),.085),(.012,rr.uniform(.04,.10),.010),madera('MadCl','#e2b276'),None,.001,(0,0,rr.uniform(0,3))) for _ in range(14)]
    def an(t): po(t); K.va(ss(0,d,t),((-2.0,-8.6,2.1),(-1.45,-4.75,.25),44),((-1.78,-6.35,1.25),(-1.62,-5.17,.13),62),(-1.6,-5.1,.15),4,t=t,mano=.003)
    return an
@toma('D12')
def _(d):
    NOCHE(ex=1.0); K=Cam(); casa_puesta(); g=L_(-.35,-5.0,0,.045); a=pedazo(0); b=pedazo(1); k=Cangrejo(3.7,rod=.12); k.root.location=(-.18,2.7,.03); k.root.rotation_euler[2]=R(-8); farola_suelo(-1.75,-4.4,170); farola_suelo(1.55,-4.3,120); spot((-1.8,-10.5,2.6),(-.35,-5,.8),620,'#ffd2a0',30,.4); spot((1,-9,4),(1.3,2,3.0),900,'#ffc68c',34,.6); area((3,-12,7),(0,-2,1),330,7,'#8fa6ee')
    def an(t):
        j=ss(.4,1.1,t)-.45*ss(1.5,1.8,t)+.45*ss(2.0,2.4,t); w=.004*sn(t*30)*ss(2.2,2.5,t)*(1-ss(3.2,3.5,t)); s=.13*(1-j)+.078; y=-5.60
        a.location=(-.42-s/2+w,y,.20); a.rotation_euler=(R(-62),0,R(-90)); a.rotation_mode='XYZ'
        a.rotation_euler=(0,R(90),0); b.rotation_euler=(0,R(90-5*(1-j)-4),0); a.location=(-.42-s/2+w,y,.165); b.location=(-.42+s/2-w,y,.165+.02)
        for q in(a,b): q.rotation_euler[0]=0
        kv(k,t,0,.8); k.cu.location[2]-=.08; k.mira(-.4,-.7); k.boc(-.9,.10); k.pinza(-1,(-.66,-.60,-.04),(.30,-.62,.62),12); k.pinza(1,(.60,-.62,-.06),(-.25,-.62,.62),12)
        l=ss(2.6,3.1,t); mir(g,t,2.4,-.40,-4.98,0,cab=(26-10*l,0,4-10*l),oj=(0,-.8+.5*l),cej=(.8,-1.3),bo=(-.7,.06,.045)); agacha(g,.21,.18,-.0); g.tor.rotation_euler=(R(16),0,0); g.mano(-1,mundo_a_tor(g,V((-.42-s/2-.20,y+.06,.35))),(-1,.1,-.2)); g.mano(1,mundo_a_tor(g,V((-.42+s/2+.20,y+.06,.36))),(1,.1,-.2))
        K.va(ss(0,d,t),((-.95,-9.2,1.05),(-.05,-4.7,1.02),45),((-.75,-8.5,1.0),(-.15,-4.7,1.04),48),(-.4,-5.2,.8),5,t=t,mano=.003)
    return an
