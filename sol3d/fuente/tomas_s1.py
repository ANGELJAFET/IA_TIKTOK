"""Tomas S01 a S22"""
from gestos_s import *
KEY=dict(c='#d6e2ff')
def fila(n=4,x=2.55,y=.75,dx=1.12,dy=.34,i0=1): return [vecino_n(i0+k,x+dx*k,y+dy*k,0,-58) for k in range(n)]
def quieto(L,t,s=0):
    for i,g in enumerate(L): vida(g,t,i*1.7+s)
def base_n(c=(0,.4),r=2.35,**k):
    O=plaza_n(**k); O.hz=haz(c[0],c[1],r); O.cop=nevada(); return O
def aire(O,t):
    for h in O.hum: h(t)
    if hasattr(O,'cop'): O.cop(t)
@toma('S01')
def s01(d):
    O=base_n((.15,.75)); tb,pl=tumbona(); tb.location=(.25,.95,0); tb.rotation_euler[2]=R(-8); a=acuesta(rico(),pl); p,_,ag=parq(); p.location=(-1.25,-.75,0); p.rotation_euler[2]=R(8); q=vecino_n(5,-2.12,-.62,0,62); F=fila(3,2.72,.75); gt=Gato(0,'echado').en(1.30,-.35,-30); m=moneda(None,.085); C=Cam(); llave((0,-.5,1),60,'#c4d4ff',(-2,-4,3)); a.mano(1,(.30,-.16,.0)); a.mano(-1,(-.30,-.16,.0))
    def an(t):
        aire(O,t); quieto(F,t); vida(q,t,1); u=t/d; gt.an(t); k=ss(.25,.85,t); s=V((-1.25,-.75,0))+Matrix.Rotation(R(8),3,'Z')@V((0,-.24,1.10)); b=V((-1.68,-1.02,.92)); w=b.lerp(s,k); e=ss(.95,1.12,t); m.location=w+V((0,.12*e,0)); m.rotation_euler=(0,0,R(90)); m.scale=(1-.99*(e>.98),)*3; toca(q,1,w+V((-.155,-.03,-.06))); q.mano(-1,(-.40,-.10,.06)); cab(q,8*k,0,-6); q.mira(.6,-.3); ag.rotation_euler[1]=R(-90+180*ss(1.1,1.5,t)); a.boc(.9); cab(a,0,3*sn(t*2.2),0); [a.pie(z,(z*.15,-.02+.02*sn(t*5+z),-.0),R(z*8+6*sn(t*4+z))) for z in(-1,1)]
        C.va(u,((-.66,-6.7,1.95),(-.62,.4,1.28),32),((-.50,-5.7,1.62),(-.54,.4,1.10),33),(0,.2,.8),4.5); return .30
    return an
@toma('S02')
def s02(d):
    O=base_n((.05,.6)); G=[]
    for i,(f,x) in enumerate(((rico,-.82),(rica,.82))): tb,pl=tumbona(['#e8564c','#2f8fa8'][i]); tb.location=(x,.75,0); tb.rotation_euler[2]=R(10-20*i); G.append(acuesta(f(),pl)); [G[-1].mano(z,(z*(.31+.03*i),-.16,.0)) for z in(-1,1)]
    F=fila(3,2.95,.95); C=Cam(); mn=__import__('sets').muneco_nieve(None,(-2.15,2.3,0),.62,20)
    def an(t):
        aire(O,t); quieto(F,t); 
        for i,g in enumerate(G): cab(g,0,(4 if i else -4)*sn(t*2+i),(-10 if i else 12)*ss(.4,.9,t)*(1-ss(1.5,1.9,t))); g.boc(.9,.25*pul(t,.5,1.4),.07); [g.pie(z,(z*.15,-.02+.02*sn(t*5+z+i),0),R(z*8+7*sn(t*4+z+i))) for z in(-1,1)]
        C.va(t/d,((.0,-5.2,2.3),(0,.6,.85),32),((.0,-4.2,1.75),(0,.6,.80),33),(0,.3,.7),4.); return .30
    return an
@toma('S03')
def s03(d):
    O=base_n((1.0,.6),2.0); g=vecino_n(0,-1.62,-.35,0,62); b=g.pi[0][2]; pal=vac('PaloC'); cil('PcP',(0,0,.80),.017,1.62,madera('MadE','#c08548'),pal,nu=10); k=calcetin(); C=Cam(); tb,pl=tumbona(); tb.location=(1.45,1.1,0); tb.rotation_euler[2]=R(-20); a=acuesta(rico(),pl); llave((-1.5,-.3,1),46,'#c4d4ff',(-1.5,-4,2.4)); p,_,_=parq(); p.location=(2.75,-.6,0)
    for s,t_,bb in g.pi[:1]: bb.data.materials[0]=g.P
    def an(t):
        aire(O,t); vida(g,t); pu=V((-1.05,-.62,.72)); q=.05*sn(t*5); pt=V((.52,-.30,1.62+q)); dr=(pt-pu).normalized(); pal.location=pu-dr*.05; pal.rotation_euler=dr.to_track_quat('Z','Y').to_euler(); k.location=pu-dr*.05+dr*1.60-V((0,0,.02)); k.rotation_euler=(0,R(8*sn(t*6)),R(14*sn(t*3))); toca(g,1,pu+dr*.05+V((-.03,-.03,-.065))); toca(g,-1,pu+V((-.30,-.16,-.10))) ; cab(g,-6,0,-4); g.mira(.5,.6); g.boc(.9); g.cejas(.8,-.3); cab(a,0,0,-16*ss(.4,.8,t)); a.boc(-.3)
        C.va(t/d,((.0,-5.6,1.60),(-.02,0,.98),32),((.05,-5.0,1.50),(.05,0,1.0),32),(-1,-.4,1),3.6); return .35
    return an
@toma('S04')
def s04(d):
    O=base_n((2.3,1.6),1.9,det=False); v=viktor(); pon(v,.30,-.2,-22); g=vecino_n(0,-1.25,-.65,0,75); C=Cam(); M=[moneda(None,.085,'Mon%d'%i) for i in range(2)]; llave((0,-.2,1.2),70,'#dbe4ff',(-1.2,-4,2.4)); v.boc(1.)
    def an(t):
        aire(O,t); vida(v,t); vida(g,t,2); h=V((-.42,-.92,.93)); toca(v,-1,h+V((.10,.06,-.10))); v.mano(1,(.42,-.10,.05)); cab(v,8,0,-14); cejv(v,.8*ss(.1,.3,t),.2); cab(g,10,0,0); g.mira(.6,-.4); g.cejas(.9,-1.); g.boc(-.9)
        for i,m in enumerate(M): u=ss(.10+.24*i,.36+.24*i,t); m.location=h+V((-.10*(1-u)+.018*i,0,.42*(1-u)-.022+.034*i)); m.rotation_euler=(R(90+360*(1-u)),0,R(30*i))
        toca(g,1,h+V((-.24,.0,.05))); g.mano(-1,(-.38,-.10,.05)); C.va(t/d,((-.42,-4.9,1.55),(-.42,-.4,1.08),33),((-.40,-4.4,1.48),(-.40,-.4,1.05),33),(0,-.7,1.1),3.2); return .45
    return an
@toma('S05')
def s05(d):
    O=base_n((0,-.35),2.0); G=[Gato(0,'echado',.80).en(-.95,-.55,18),Gato(1,'sentado',.80).en(-.28,-.05,8),Gato(2,'echado',.80).en(.36,-.85,-14),Gato(3,'sentado',.80).en(1.02,-.25,-12)]; v=viktor(); pon(v,-.10,2.35,0); C=Cam(); p,_,_=parq(); p.location=(1.95,1.0,0); vh=voz('S05')
    def an(t):
        aire(O,t); vida(v,t); [g.an(t,i*1.3) for i,g in enumerate(G)]; z=22*sn(t*2.6); cab(v,10,0,z); cejv(v,.4,.9); v.boc(-.8); v.mano(-1,(-.455,-.06,.70) if t>vh[1][0] else (-.42,-.08,.05)); v.mano(1,(.42,-.08,.05)); G[1].ojos(t>vh[1][0]+.35); C.va(t/d,((0,-4.6,1.35),(0,.1,.95),33),((.0,-3.9,.95),(0,.1,.80),33),(0,-.4,.4),4.); return .35
    return an
@toma('S06')
def s06(d):
    O=plaza_n(); H=haz(.3,.2,2.2); C=Cam(); p,_,_=parq(); p.location=(-1.6,-.6,0); F=[vecino_n(i,-1.2+1.15*i,2.1+.3*(i%2),0,180+20*i) for i in range(3)]
    def an(t): aire(O,t); quieto(F,t); C.va(t/d,((1.6,-13.5,8.6),(.4,20,8.0),28),((1.0,-12.0,9.8),(1.6,60,24.),29),(0,20,4),11); return .30
    return an
@toma('S07')
def s07(d):
    O=plaza_s(); H=haz(0,1.4,2.0,(0,60,18),fu=.0); v=viktor(); pon(v,-.72,-1.9,22); C=Cam(); llave((-1,-2,1.2),44,'#cfdcff',(-1,-3.5,2)); v.boc(1.)
    def an(t):
        aire(O,t); vida(v,t); u=ss(.2,.75,t); v.mano(1,(.44+.02*u,-.02+.10*u,.05+.62*u),(1,.2,-.4)); v.mano(-1,(-.34,-.16,.08),(-1,.4,-.1)); cab(v,-6*u,0,16*u); cejv(v,.5,0); C.va(ss(.2,1.,t/d),((.25,-6.6,1.55),(-.15,0,1.55),31),((.65,-6.3,1.45),(.25,30,13.2),33),(-.9,-1.9,1.2),7); return .30
    return an
@toma('S08')
def s08(d):
    O=plaza_n(); l=liv(); pon(l,-.52,-2.7,128); C=Cam(); pa=papel(1,.52); lp=lapiz(None,'#26365c'); O.cop=nevada(50); llave((-.4,-2.7,1),36,'#cfdcff',(-2.4,-2.2,2))
    def an(t):
        aire(O,t); vida(l,t); upd(); M=l.root.matrix_world; pa.location=M@V((-.03,-.60,.66)); pa.rotation_euler=(R(-40),0,R(308)); q=V((.06*sn(t*11),-.60+.02,.66+.05*sn(t*7))); q.y-=(q.z-.66)*.84; w=M@(V((.02,0,0))+q); lp.location=w; dr=(M.to_3x3()@V((.20,-.10,.90))).normalized(); lp.rotation_euler=dr.to_track_quat('Z','Y').to_euler(); toca(l,1,w+dr*.15+M.to_3x3()@V((.03,-.02,-.0))); toca(l,-1,M@V((-.345,-.46,.52))); z=ss(.55,.85,t)*(1-ss(1.35,1.6,t)); cab(l,14-24*z,0,0); C.va(t/d,((.55,-5.9,1.50),(-.12,3,2.15),31),((.42,-5.4,1.42),(-.08,3,2.35),31),(-.4,-2.7,1),4.5); return .30
    return an
@toma('S09')
def s09(d):
    O=plaza_n(); C=Cam(); pa=papel(1,.60); O.cop=nevada(40); mi=pinta('MitL','#2a8f96',.95,.10,14,.6); H=[]; cu=pinta('AbrL','#c92f63',.85,.10,4,.35)
    for s in(-1,1): g=vac('ManS'); superel('Man',(0,0,0),(.062,.058,.075),mi,g,2.4,nu=24,nv=16); esfera('Pul',(-s*.045,-.050,.02),(.024,.024,.042),mi,g); tubo('Mng',[(s*.03,-.095,-.05),(s*.10,-.15,-.28),(s*.17,-.24,-.56)],[.066,.088,.112],cu,g,nr=12,nu=16); H.append((s,g))
    lib.S.camera=C.o
    def an(t):
        aire(O,t); u=ss(.0,.55,t); w=.012*sn(t*2.3); pa.location=(.02+w*.4,-4.6,1.36-.52*(1-u)+w); pa.rotation_euler=(R(-5+3*w),R(1.5*sn(t*1.7)),0); upd()
        for s,g in H: g.location=pa.matrix_world@V((s*.322,.0,-.23)); g.rotation_euler=(0,R(s*6),0)
        C.va(t/d,((.0,-6.35,1.62),(.0,-2,1.66),31),((.0,-6.15,1.60),(.0,-2,1.66),31),(0,-4.6,1.5),16); return .30
    return an
@toma('S10')
def s10(d):
    mundo('#8fa3cf',.55); area((-1.2,-.6,2.2),(0,0,0),62,.7,'#ffe2b4'); area((1.6,1.2,1.8),(0,0,0),16,1.2,'#a9c2ff'); t_=AMAD('Pup','#9a6238','#c08a56'); [bl('Pu',(0,-1.2+.32*i,-.02),(2.6,.313,.04),t_,None,.006) for i in range(9)]; P=[papel(i,.60,None,(0,0,.030),(R(-90),0,R(-5))) for i in(1,2)]; lp=lapiz(None,'#d6281e',.30,.016); C=Cam(); XL=[lapiz(None,c,.24) for c in ('#2f8f86','#e0a73a')]; [setattr(o,'location',(.46+.05*i,.02*i,.0165)) for i,o in enumerate(XL)]; [setattr(o,'rotation_euler',(R(-90),0,R(-8))) for o in XL]
    ta=taza_((-.50,.34,0))
    def an(t):
        k=t>.62; ver(P[0].children,not k); ver(P[1].children,k); sh=.010*math.exp(-9*max(0,t-.62))*sn(60*(t-.62))*(t>.62); Q=[V((-.24,.33,.043)),V((.10,.35,.043)),V((.02,.28,.043)),V((.20,-.30,.043))]; u=min(2.999,max(0,t/.60*3)); i=int(u); w=Q[i].lerp(Q[i+1],u-i); w=w+V((.012*sn(t*50),.010*sn(t*43),0)); w=w.lerp(V((.55,-.42,.30)),ss(.68,1.05,t)); lp.location=w; lp.rotation_euler=V((.55,-.45,.75)).to_track_quat('Z','Y').to_euler(); C.va(t/d,((.0+sh,-.44,1.42),(0,-.14,0),30),((.02+sh,-.34,1.20),(.02,-.16,0),30),None,8); return .1
    return an
def taza_(p): 
    from espejo import taza
    return taza(p,'#c8443a')
@toma('S11')
def s11(d):
    O=plaza_n(z1=48); g=abuela(); pon(g,.05,-1.8,-6); b=baston(); C=Cam(); O.cop=nevada(70); llave((0,-1.8,.9),40,'#d3e0ff',(-1.6,-3.4,1.8)); vh=vaho((0,0,0))
    def an(t):
        aire(O,t); vida(g,t); z=kf(t,(0,-16),(.75,20,.4),(1.55,-4,.35)); cab(g,20-8*ss(1.6,1.9,t),0,z); g.mira(z/30,-.9+.7*ss(1.6,1.9,t)); g.cejas(.5,-1.2); g.boc(-.6,0,.055); w=V((.52,-2.02,.0)); b.location=w; b.rotation_euler[2]=R(0); toca(g,1,w+V((.0,-.035,.845))); g.mano(-1,(-.40,-.12,.02)); vh(t,(.2,1.4),(.02,-2.16,.80)); C.va(t/d,((.15,-4.7,1.45),(.05,-1,.98),35),((.10,-4.2,1.10),(.05,-1,.88),36),(0,-2,.9),3.); return .35
    return an
@toma('S12')
def s12(d):
    O=plaza_n(det=True); l=liv(); C=Cam(); pl=pala(); O.cop=nevada(60); f=vac('Barril',(.95,-2.35,0)); loft('Brr',suaviza([(0,.21,.21,0),(.24,.255,.255,0),(.48,.21,.21,0)],12),madera('MadB','#7a4a2c'),f,30); [toro('BrA',(0,0,z),r,.014,mat('HieE','#3a3f48',.45,metal=.8),f,nu=36,nv=8) for z,r in((.10,.236),(.38,.236))]; j=frasco(None,(.95,-2.35,.494),1); m2=moneda(None,.075); pon(l,-.30,-2.1,38); llave((0,-2,.9),46,'#d3e0ff',(-1.6,-3.6,2)); mo=esfera('MonN',(-1.15,-1.35,-.10),(.75,.62,.62),nieve_m(),nu=40,nv=24); r=random.Random(3); GR=[(esfera('Gra',(0,0,-99),r.uniform(.010,.030),nieve_m(),nu=9,nv=7),V((r.uniform(-1.6,-.6),r.uniform(.2,.9),r.uniform(1.5,2.6))),r.random()) for _ in range(26)]
    def an(t):
        aire(O,t); vida(l,t); f_=1.15; ph=(t*f_)%1; k=ss(.15,.55,ph)*(1-ss(.72,1.,ph)); l.tor.rotation_euler=(R(12-10*k),0,R(-6-16*k)); upd(); h2=V((.02,-2.46,.62)).lerp(V((.0,-2.44,.66)),k); dr=-V((.25,-.78,-.57)).normalized().slerp(V((-.70,-.66,.28)).normalized(),k); c=h2-dr*.95; pl.location=c; pl.rotation_euler=dr.to_track_quat('Z','Y').to_euler(); toca(l,-1,c+dr*.95+V((0,-.02,0))) if False else None; toca(l,-1,h2-dr*.30+V((-.01,.02,-.04))); toca(l,1,h2-dr*.02+V((.01,.03,-.03))); cab(l,10,0,-6); l.cejas(-.1,.5); l.boc(.1)
        t0=.55/f_
        for o,v,e in GR: q=t-t0-e*.12; o.location=V((-.58,-2.95,.92))+v*q+V((0,0,-4.9*q*q)) if q>0 and .92+v.z*q-4.9*q*q>.02 else (0,0,-99)
        u=(t-.95)/.32; m2.location=(.95+.01,-2.35,.48+.098+max(0,.75*(1-u))) if t>.95 and u<1 else ((.962,-2.35,.578) if t>.95 else (0,0,-99)); m2.rotation_euler=(R(90+(1-min(1,u))*200),0,0); C.va(t/d,((.40,-6.2,1.55),(.16,-1.8,.86),32),((.50,-5.5,1.42),(.24,-1.8,.84),32),(.2,-2.3,.8),3.8); return .35
    return an
@toma('S13')
def s13(d):
    O=plaza_n(det=False); l=liv(); C=Cam(); pon(l,0,-2.2,0); M=[moneda(None,.125,'Mon%d'%i) for i in(0,1)]; llave((0,-2.2,1),42,'#e6ecff',(-1.4,-3.2,1.8)); punto((0,-3.1,1.0),7,'#ffcf70',.2)
    def an(t):
        aire(O,t); vida(l,t); k=.5+.5*ss(.0,.35,t)
        for i,(s,m) in enumerate(zip((-1,1),M)): p=V((s*.37,-2.60,.42+.36*k+.012*sn(t*7+i))); m.location=p; m.rotation_euler=(R(-4),R(10*sn(t*2+i)),R(s*14+8*sn(t*3+i))); toca(l,s,p+V((s*.045,.055,-.150)),(s,.1,-.5))
        cab(l,-4,5*sn(t*3),0); l.cejas(.9,-.3); l.boc(1.1,.55*k,.085); C.va(t/d,((0,-5.05,1.10),(0,-2,.93),37),((0,-4.70,1.08),(0,-2,.92),37),(0,-2.55,.9),4.); return .35
    return an
def junto(O,abre=1.):
    """abuela en el sillón bajo la luz y Liv a su lado"""
    s=sillon(.28,.1,-8); g=abuela(); sentada(g,.28,.06,-8); l=liv(); pon(l,-.82,-.10,22); p,_,ag=parq(); p.location=(1.62,.55,0); p.rotation_euler[2]=R(-14); return g,l,p,ag
@toma('S14')
def s14(d):
    O=base_n((.05,.05),1.95); g,l,p,ag=junto(O); p.location=(1.17,1.0,0); C=Cam()
    def an(t):
        aire(O,t); vida(g,t,1); vida(l,t); g.mano(1,(.40,-.20,.02)); q=V((-.26,-.32,.42)); toca(g,-1,q+V((.085,.02,.0))); toca(l,1,q+V((-.105,-.03,-.005))); l.mano(-1,(-.38,-.10,.05)); cab(l,-4,0,14); l.mira(.8,.1); l.boc(1.); l.cejas(.6,-.4); cab(g,-6*ss(.2,.8,t),0,-10); g.mira(-.5,.4); g.boc(.8); g.cejas(.7,-.6); C.va(t/d,((-.15,-5.3,1.55),(-.05,0,.86),34),((-.12,-4.7,1.32),(-.03,0,.82),34),(0,-.1,.8),4.); return .28
    return an
@toma('S15')
def s15(d):
    O=base_n((.05,.05),1.95,det=False); g,l,p,ag=junto(O); C=Cam(); f=voz('S15'); O.cop=nevada(24)
    def an(t):
        aire(O,t); vida(g,t,3.2,.0); g.parp(ss(f[0][0]+.05,f[0][1],t)*1.0); k=ss(f[1][0],f[1][0]+.5,t); cab(g,-9*ss(.1,.9,t),0,4*sn(t*1.1)); g.boc(.1+1.1*k,0,.060+.016*k); g.cejas(.3+.4*k,-.7); g.mano(1,(.40,-.20,.02)); toca(g,-1,(-.175,-.30,.42)); toca(l,1,(-.365,-.35,.415)); l.mano(-1,(-.38,-.10,.05)); cab(l,-6,0,16); l.mira(.9,.1); l.boc(.9); C.va(t/d,((.30,-3.05,1.12),(.26,0,.92),36),((.28,-2.55,1.06),(.25,0,.93),37),(.28,-.25,.95),3.); return .25
    return an
@toma('S16')
def s16(d):
    O=base_n((.05,.9),1.95,det=False); p,_,ag=parq(); p.location=(0,-.8,0); C=Cam(); neg=mat('Neg','#14161c',.6); [texto('Num',str(i),(.078*sn(R(-120+24*i)),-.8-.1455,1.36+.078*cs(R(-120+24*i))),.026,neg,None,.001,font='Poppins-ExtraBold.ttf') for i in range(0,11,1)]; f=voz('S16')
    def an(t): aire(O,t); k=(t/(f[0][1]))*4; ag.rotation_euler[1]=R(-120+24*min(4.05,max(0,k)+.05*sn(t*40)*(k<4))); C.va(t/d,((.05,-2.05,1.40),(0,-.8,1.36),42),((.02,-1.62,1.37),(0,-.8,1.355),42),(0,-.95,1.36),7); return .25
    return an
@toma('S17')
def s17(d):
    O=base_n((.05,.05),1.95); g,l,p,ag=junto(O); p.location=(1.17,1.0,0); C=Cam(); K=llave((0,0,.9),0,'#c4d4ff',(-1.6,-4,2.4)); ag.rotation_euler[1]=R(-24)
    def an(t):
        aire(O,t); k=1-ss(.10,.62,t); O.hz.pon(k); K.data.energy=46*(1-k); vida(g,t,3.2,0); g.parp(1-ss(.70,.85,t)); g.mano(1,(.40,-.20,.02)); toca(g,-1,(-.175,-.30,.42)); toca(l,1,(-.365,-.35,.415)); l.mano(-1,(-.38,-.10,.05)); z=ss(.55,.8,t); g.boc(1.1-1.9*z,0,.066); g.cejas(.6,-.6-.8*z); cab(g,-9+13*z,0,-8*z); vida(l,t); cab(l,-6-10*z,0,16-20*z); l.mira(.8-.8*z,.1+.8*z); l.boc(.9-1.5*z,.35*z,.06); l.cejas(.7,-.9*z); C.va(t/d,((-.15,-4.7,1.35),(-.03,0,.84),34),((-.15,-4.45,1.30),(-.03,0,.84),34),(0,-.1,.8),4.); return .28+.22*(1-k)
    return an
@toma('S18')
def s18(d):
    O=plaza_n(det=False,z1=48); v=viktor(); pon(v,.18,-1.3,-8); p,_,ag=parq(); p.location=(-.92,-1.35,0); p.rotation_euler[2]=R(10); C=Cam(); O.cop=nevada(50); llave((0,-1.4,1.3),70,'#dce6ff',(-1.4,-3.6,2.2)); ag.rotation_euler[1]=R(-24)
    f=voz('S18')
    def an(t):
        aire(O,t); vida(v,t); dice(v,'S18',t,1.,.078,.2); k=ss(.1,.35,t); toca(v,-1,V((-.72,-1.42,1.12)).lerp(V((-.60,-1.45,1.47)),k*0)+V((.0,.0,.0))); w=ss(1.05,1.3,t)*(1-ss(2.1,2.4,t)); v.mano(1,(.44,-.10-.06*w,.05+.42*w),(1,.2,-.4)); cab(v,2,3*sn(t*3.2)*(t>f[0][0]),-6+10*sn(t*2.3)*w); cejv(v,.9*pul(t,.2,.8),.2+.5*w); C.va(t/d,((-.24,-5.1,1.75),(-.32,-1,1.34),36),((-.22,-4.6,1.68),(-.28,-1,1.36),36),(.1,-1.7,1.4),3.4); return .40
    return an
@toma('S19')
def s19(d):
    O=plaza_s(abre=0.); l=liv(); pon(l,-.35,-2.5,172); C=Cam(); O.es.pon(0)
    def an(t): aire(O,t); vida(l,t); k=ss(.1,.6,t); cab(l,-26*k,0,-6*sn(t*1.7)*k); l.mano(-1,(-.36,-.08,.05)); l.mano(1,(.36,-.08,.05)); C.va(ss(.1,1,t/d),((.55,-5.4,.95),(-.1,2,1.75),29),((.50,-5.6,.80),(.1,30,16.5),28),(-.35,-2.4,1),6); return .28
    return an
@toma('S20')
def s20(d):
    O=base_n((.6,1.5),1.7,det=False); p,_,ag=parq(); p.location=(-.12,-1.0,0); C=Cam(); q=vac('Cart2',(-.12,-1.070,2.085)); v=viktor(); pon(v,1.20,-.50,-34); g,_=cartel_n(q,(0,-.0,-.115),(('2 MONEDAS',1.),),.80,.20,'#ffd23c','#b3231c',tam=.145); [esfera('Clv',(s*.36,-.035,-.03),.016,mat('Acero','#aab4bd',.3,metal=.9),q,nu=10,nv=7) for s in(-1,1)]; llave((0,-1,1.8),50,'#dce6ff',(-1.4,-3.6,1.8)); v.boc(1.1)
    def an(t):
        aire(O,t); vida(v,t); t0=.42; u=max(0,t-t0); q.location[2]=2.085+(1.4*(1-ss(0,.16,u))); q.rotation_euler[0]=R(-28*math.exp(-6*u)*cs(20*u))*(u>0); q.rotation_euler[0]=-abs(q.rotation_euler[0]); ver(q.children_recursive,t>t0-.02); toca(v,-1,(.40,-1.26,1.70 if t>t0 else 1.9),(-1,-.1,-.9)); v.mano(1,(.42,-.08,.05)); cab(v,-4,0,-16); cejv(v,.8,0); C.va(t/d,((.05,-3.85,1.95),(.18,-1,1.86),36),((.05,-3.25,2.05),(.12,-1,1.95),37),(-.1,-1.1,2),4.); return .35
    return an
# ---------- el cuarto
def enlacama(n0=1):
    cuarto_a(); c=vac('CamG',(-.16,.38,0)); b=cama(0,0,'sami',True,p=c)
    for o in b.children_recursive:
        if o.name.startswith('Cobi'): o.data.materials[0]=tela('CoT0','rayas2.png',(1.6,1.6))
    g=abuela(); pon(g,-.16,.89,0,.42); g.tor.rotation_euler[0]=R(-7); [g.pie(s,(s*.12,-.10,.0)) for s in(-1,1)]; 
    for s,t_,b_ in g.pi: t_.o.hide_render=True; b_.hide_render=True
    superel('AlmG',(-.16,1.19,.86),(.40,.10,.27),pinta('AlmB','#fbf4e4',.95),None,3.2,(R(-10),0,0)); gd=gorro_d(g); return g
def gorro_d(g):
    gorro_noche(g)
    for o in g.cab.children:
        if o.name.split('.')[0] in('MonA','MonL'): o.hide_render=True
@toma('S21')
def s21(d):
    g=enlacama(); k=[cobija(i,None) for i in range(2)]; [setattr(q,'location',(-.16,.25,.60+.105*i)) for i,q in enumerate(k)]; l=liv(); pon(l,-1.13,-.12,75); C=Cam(); vh=vaho((0,0,0))
    def an(t):
        vida(g,t); tirita(g,t,1.6); cab(g,8,0,-14); g.cab.rotation_euler[1]=R(1.4*sn(t*51)); g.mira(-.7,-.1); g.cejas(.7,-1.3); g.boc(-.5,.22+.16*sn(t*34),.055); g.mano(-1,(-.20,-.30,.26)); g.mano(1,(.20,-.30,.26)); vida(l,t,2); cab(l,2,0,6); l.mira(.7,0); l.cejas(.7,-1.3); l.boc(-.8); l.mano(1,(.36,-.18,.12)); l.mano(-1,(-.36,-.12,.05)); vh(t,(.15,.95),(-.20,.51,1.19)); C.va(t/d,((.30,-2.85,1.62),(-.42,.8,.98),31),((.20,-2.35,1.50),(-.42,.8,1.0),31),(-.35,.8,1.1),3.4); return .95
    return an
@toma('S22')
def s22(d):
    g=enlacama(); K=[cobija(i,None) for i in range(12)]; l=liv(); pon(l,-1.13,-.12,75); C=Cam(); f=voz('S22'); T0=[]
    for i in range(12): T0.append(-1 if i<2 else f[0][0]+.12*(i-2) if i<4 else f[1][0]-.10+.10*(i-4) if i<7 else f[2][0]-.12+.085*(i-7))
    def an(t):
        vida(g,t); tirita(g,t,1.6); 
        for i,q in enumerate(K): u=max(0,t-T0[i]); h=max(0,(1.0 if i<8 else 1.0-.13*(i-7))*(1-(u/.16)**2)) if u<.16 else 0; q.location=(-.16+.012*sn(i*2.3),.25-.034*i-.42*min(1,h/.22),.60+.108*i+h); q.rotation_euler[2]=R(3*sn(i*3.1)); s=1-.20*math.exp(-14*max(0,u-.16))*cs(30*(u-.16))*(u>.16); q.scale=(1,1,s if i==max(j for j in range(12) if t>=T0[j]) else 1); ver(q.children_recursive,t>=T0[i])
        n=sum(t>=x for x in T0); cab(g,-3*min(1,(n-2)/5),0,0); g.cab.rotation_euler[1]=R(1.4*sn(t*51)); g.cejas(.9,-1.); g.boc(-.3,.4,.055); g.mira(0,.5); g.mano(-1,(-.20,-.12,.10)); g.mano(1,(.20,-.12,.10)); vida(l,t,2); cab(l,-3-16*ss(2,12,n),0,6); l.mira(.6,.4); l.cejas(1.,-.6); l.boc(-.3,.3,.055); l.mano(-1,(-.36,-.12,.05)); l.mano(1,(.34,-.20,.15+.25*pul(t,f[1][0]-.1,f[2][1]))); C.va(t/d,((.35,-3.2,1.65),(-.50,.8,1.05),31),((.22,-3.4,1.75),(-.54,.8,1.22),31),(-.35,.6,1.1),4.); return .95
    return an
