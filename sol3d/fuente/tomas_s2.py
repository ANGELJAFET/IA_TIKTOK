"""Tomas S23 a S43"""
from gestos_s import *
from gestos_s import _nube
from base3 import farolito,bocanada
SU=lambda x,y: float(suelo_c(np.float64(x),np.float64(y)))
@toma('S23')
def s23(d):
    cuesta(); l=liv(); C=Cam(); fa=farolito(l,-1,(-.40,-.26,.02),e=30); vh=vaho((0,0,0)); O=nevada(60,(0,-1,3))
    def an(t):
        O(t); x=-1.1+.62*t; z=float(suelo_q(np.float64(x),np.float64(-.6))); pon(l,x,-.6,68,z+.02); camina(l,t,2.5,.17,.12); vida(l,t); l.tor.rotation_euler[0]=R(15); l.mano(-1,(-.40,-.26,.18)); l.mano(1,(.33,-.20,.12+.05*sn(t*7.8))); cab(l,-14,0,10); l.cejas(-.2,.9); l.boc(-.1,.12); l.mira(.2,.5); vh(t,(.1,1.15,2.1),V((x+.38,-.75,z+.90))); C.va(t/d,((x*.4-.1,-5.4,1.35),(x*.75+.15,0,1.05),32),((x*.4-.1,-4.9,1.30),(x*.75+.15,0,1.10),33),(x,-.6,z+.8),3.4,roll=-13); return .85
    return an
def cumbre_f(tapa=0.,**k):
    """cara al pueblo: en sombra, con el amanecer detrás"""
    O=cumbre('frente',tapa=tapa,**k); return O
@toma('S24')
def s24(d):
    O=cumbre('frente',tapa=0.,mar_=False); M=Monte(lambda A,B: pared(A,B,300,360,8,None,620)-120,x0=-900,x1=900,y0=260,y1=1200,nx=360,ny=170,luz=(-.2,-.93,.30),e=3.2,Lb=1500,bc='#c3b4cc',cs_='#ffb27a',fb=.9); M.o.scale=(1,-1,1); l=liv(); C=Cam(); fa=farolito(l,-1,(-.40,-.26,.02),e=10); vh=vaho((0,0,0)); llave((.5,-11,1),190,'#d9dcff',(1.5,5,3),2.2)
    def an(t):
        u=min(1,t/(d*.9)); y=-14.2+1.9*u; pon(l,.35,y,176,SU(.35,y)+.01-.25*(1-ss(0,.5,u))); camina(l,t,2.3,.16,.11); vida(l,t,1.1); l.mano(-1,(-.40,-.26,.18)); l.mano(1,(.33,-.20,.10)); cab(l,-8-14*ss(.4,.9,u),0,0); l.mira(0,.8*u); l.cejas(.3+.7*u,-.3); l.boc(0,.4*ss(.5,.9,u),.06); vh(t,(.1,.9),V((.35,y+.42,.95))); C.va(t/d,((.95,-7.6,1.30),(.25,-13,1.0),32),((.85,-8.3,1.15),(.28,-13,1.0),33),(.35,-12.5,.9),4.); return .95
    return an
@toma('S25')
def s25(d):
    O=cumbre('frente',tapa=0.,es=5.); l=liv(); C=Cam(); pon(l,-.28,-11.2,176,SU(-.28,-11.2)); llave((-.5,-11.2,1),120,'#cfd4ff',(-2,-5,3),2.5); area((0,-16,6),(0,0,7),900,9,'#b9c2ee')
    def an(t): vida(l,t); k=ss(.0,.8,t/d); cab(l,-12-20*k,0,0); l.mano(-1,(-.36,-.08,.05)); l.mano(1,(.36,-.08,.05)); C.va(ss(0,1,t/d),((.45,-15.0,1.15),(.0,0,3.6),24),((.55,-15.6,.80),(.0,0,7.6),24),(-.5,-10.5,1),9); return .85
    return an
@toma('S26')
def s26(d):
    O=cumbre('atras',tapa=0.); l=liv(); C=Cam(); fa=None
    def an(t):
        u=ss(.05,1.,t/(d*.92)); y=-2.1+3.0*(t/(d*.92) if t<d*.92 else 1); pon(l,9.28,y,180,SU(9.28,y)+.01); camina(l,t,2.4,.17,.11); vida(l,t); l.mano(1,(.36,-.10,.10)); l.mano(-1,(-.34,-.16,.10)); cab(l,-4,0,8*ss(.4,.9,u)); l.cejas(.4,-.2); l.boc(0,.15); l.mira(-.4,.1); C.va(t/d,((8.35,6.1,1.35),(9.0,-1,1.25),30),((8.65,5.4,1.25),(9.1,-1,1.10),31),(9.3,y,.9),4.); return .45
    return an
@toma('S27')
def s27(d):
    O=cumbre('atras',tapa=0.); l=liv(); C=Cam(); pon(l,8.6,2.3,190,SU(8.6,2.3)); f=voz('S27'); vh=vaho((0,0,0)); K=punto((8.4,4.2,.9),0,'#ffd08a',.5)
    def an(t):
        k=ss(.15,.7,t); vida(l,t,.4,0); l.parp(.62*(1-k)*ss(.0,.1,t)); w=(1-ss(.55,1.0,t)); l.mano(1,(.10+.24*(1-w),-.40+.26*(1-w),.62*w+.10),(.9,.1,-.2)); l.mano(-1,(-.36,-.10,.06)); cab(l,-3-7*k,3*sn(t*1.4),0); l.mira(0,.35*k); l.cejas(-.2+1.3*k,-.2*k); l.boc(.2+.7*ss(1.7,2.3,t),.25+.5*k,.066); K.data.energy=26*k; C.va(t/d,((8.35,5.15,1.10),(8.6,0,.98),33),((8.40,4.45,1.02),(8.6,0,.95),35),(8.6,2.0,.95),3.4); return .35+.12*k
    return an
def solazo(rot=-14,el=8.5,D=2100,r=190):
    p=V((sn(R(rot))*cs(R(el)),cs(R(rot))*cs(R(el)),sn(R(el))))*D; m=mat('SolE','#ffd27a',.5,em=9.); o=esfera('SolE',p,r,m,nu=48,nv=30); o.visible_shadow=o.visible_diffuse=o.visible_glossy=False; h,f=halo(p*.93,r*4.2,'#ffb45a',1.0,(0,0,1.5),n='HaloE'); return o,f
@toma('S28')
def s28(d):
    O=cumbre('atras',tapa=0.,el=13.5,rot=-1,tin='#ff9a4a',hal=3.2,fz=.19); solazo(-1,13.5,2100,215); l=liv(); C=Cam(); pon(l,-.42,8.2,186,SU(-.42,8.2)); bp=nevada(30,(0,9,2),(6,6,4),7); BR=bpy.data.materials['Copo']; [setattr(q.inputs['Emission Strength'],'default_value',2.2) for q in BR.node_tree.nodes if q.type=='BSDF_PRINCIPLED']; [setattr(q.inputs['Emission Color'],'default_value',(1,.72,.36,1)) for q in BR.node_tree.nodes if q.type=='BSDF_PRINCIPLED']; llave((-.42,8.2,.9),60,'#ffc890',(-1.6,-4.0,2.0),2.)
    def an(t): vida(l,t); bp(t); k=ss(.05,.6,t); [l.mano(s,(s*(.36+.10*k),-.08,.05+.38*k),(s,.1,-.4)) for s in(-1,1)]; cab(l,-10*k,0,0); C.va(t/d,((.35,3.6,1.05),(-.15,20,2.75),29),((.30,3.0,1.25),(-.12,20,3.05),28),(-.4,8,1),7); return .15
    return an
@toma('S29')
def s29(d):
    O=cumbre('atras',tapa=0.); l=liv(); C=Cam(); pon(l,1.3,5.4,-14,SU(1.3,5.4)); M=Monte(lambda A,B: pared(A,B,300,360,8,None,620)-120,x0=-1100,x1=1100,y0=260,y1=1200,nx=360,ny=170,luz=(-.2,-.93,.30),e=.6,Lb=1500,bc='#c3b4cc',cs_='#ffb27a',fb=.9); M.o.scale=(1,-1,1); f=voz('S29')
    def an(t): vida(l,t); cab(l,-24*ss(.1,.8,t),0,10*sn(t*1.3)); l.mano(-1,(-.36,-.08,.05)); l.mano(1,(.36,-.08,.05)); C.va(ss(0,1,t/d),((2.6,10.6,1.6),(.6,0,3.2),26),((3.6,15.0,5.2),(.1,0,5.6),23),(1.3,4,2),9); return .5
    return an
@toma('S30')
def s30(d):
    O=valle(1.); C=Cam()
    def an(t): k=ss(.30,.86,t/d); u=t/d; a=((.0+2*u,-10,112-8*u),(0,-8.0,0),30); b=((30,232,112),(0,84,20),30); r=V(a[0]).lerp(V(b[0]),k)+V((0,0,30*sn(math.pi*k))); C.pon(r,V(a[1]).lerp(V(b[1]),k),30,None,40); C.c.dof.use_dof=False; return .45
    return an
def saco(p,x,y,e=1.,sem=1):
    g=vac('Saco',(x,y,SU(x,y)),p); g.scale=(e,)*3; m=mat('Yute','#b89a68',.95,bump=.9,bumpe=60); loft('ScC',suaviza([(0,.17,.16,0),(.05,.24,.22,0),(.20,.26,.24,0),(.34,.19,.18,0),(.40,.17,.16,0),(.43,.20,.19,0)],20),m,g,30,tapa=True); r=random.Random(sem)
    for i in range(16): c=moneda(g,.062); c.location=(r.uniform(-.11,.11),r.uniform(-.10,.10),.44+.010*i*.5); c.rotation_euler=(R(90+r.uniform(-28,28)),R(r.uniform(-28,28)),R(r.uniform(0,180)))
    return g
@toma('S31')
def s31(d):
    O=cumbre('atras',tapa=0.); P=O.p; l=liv(); C=Cam(); pon(l,2.45,2.05,28,SU(2.45,2.05)); [saco(None,x,y,e,i) for i,(x,y,e) in enumerate(((4.35,1.5,1.25),(4.95,2.0,1.05),(5.05,1.15,1.35)))]; f=voz('S31'); H=rayo((0,-.4,HZ),(0,-14,HZ-4.0),RH*.95,RH*1.2,'#ffd890',.0,'HazC',40); kk=[n for n in H.data.materials[0].node_tree.nodes if n.type=='MATH' and n.operation=='MULTIPLY'][0]
    def an(t):
        k=ss(.35,1.25,t); P.pon(k,90.); vida(l,t); upd(); w=P.ma.matrix_world@V((0,.13,.27)); toca(l,1,w+V((-.03,.07,-.06))); l.mano(-1,(-.36,-.10,.06)); cab(l,-24*ss(.6,1.2,t),0,-22*ss(.6,1.2,t)); l.cejas(.2,.9*ss(.8,1.3,t)); l.boc(-.7); kk.inputs[1].default_value=.0; C.va(ss(0,1,t/d),((4.2,7.8,2.2),(2.5,0,2.6),26),((3.4,9.6,2.6),(1.75,0,4.1),23.5),(2.4,1,2),8); return .5
    return an
@toma('S32')
def s32(d):
    O=cumbre('atras',tapa=1.); P=O.p; C=Cam(); l=liv(); pon(l,-1.05,1.9,52,SU(-1.05,1.9))
    def an(t): vida(l,t); cab(l,2,0,6); l.mira(.4,0); l.cejas(.6,-.1); l.boc(-.1,.12); l.mano(-1,(-.36,-.10,.06)); l.mano(1,(.36,-.10,.06)); k=ss(.0,.78,t/d); C.pon(V((3.6,7.4,8.2)).lerp(V((.55,3.35,1.42)),k),V((1.6,.6,6.6)).lerp(V((-.12,.6,.98)),k),28+6*k,(0,.7,.98) if k>.6 else None,6); return .5
    return an
def viktor_abajo():
    v=viktor(); pon(v,0,-7.02,180,SU(0,-7.02)); return v
@toma('S33')
def s33(d):
    O=cumbre('frente',tapa=1.,mar_=False); M=Monte(lambda A,B: pared(A,B,300,360,8,None,620)-120,x0=-900,x1=900,y0=260,y1=1200,nx=360,ny=170,luz=(-.2,-.93,.30),e=3.0,Lb=1500,bc='#c3b4cc',cs_='#ffb27a',fb=.9); M.o.scale=(1,-1,1); v=viktor(); C=Cam(); llave((0,-8,1.3),260,'#e3e2ff',(1.6,5,3),2.2); f=voz('S33'); vh=vaho((0,0,0),9)
    def an(t):
        y=-9.6+1.5*ss(.0,.55,t); pon(v,.05,y,180,SU(.05,y)); vida(v,t); 
        if t<.5: camina(v,t,3.2,.18,.12)
        else: [v.pie(s,(s*.13,0,0)) for s in(-1,1)]; v.cad.location[2]=.40; v.tor.rotation_euler=(R(6+3*sn(t*9)),0,0)
        [v.mano(s,(s*(.46+.03*sn(t*13+s)),-.14,.56+.05*sn(t*12+s*1.4)),(s,.2,-.2)) for s in(-1,1)]; dice(v,'S33',t,1.15,.085,-.2); cab(v,-8,2*sn(t*11),0); cejv(v,1.2,-.7); vh(t,(.1,1.0,1.75),V((.05,y+.52,1.32))); C.va(t/d,((-.55,-3.1,1.05),(.0,-9,1.32),31),((-.35,-3.9,1.12),(.0,-9,1.28),33),(0,-8.4,1.3),4.); return .55
    return an
@toma('S34')
def s34(d):
    O=cumbre('atras',tapa=1.); l=liv(); C=Cam(); pon(l,-.62,1.95,198,SU(-.62,1.95)); m=moneda(None,.115)
    def an(t):
        vida(l,t); k=ss(.05,.4,t); p=V((-.42,2.42,.55+.20*k)); m.location=p+V((0,0,.015*sn(t*5))); m.rotation_euler=(R(4),0,R(192+14*sn(t*3))); toca(l,-1,m.location+V((.02,-.055,-.15)),(-1,.1,-.4)); l.mano(1,(.36,-.12,.05)); z=ss(.75,1.05,t); cab(l,8-12*z,0,-8*(1-z)); l.mira(-.4*(1-z),-.6*(1-z)); l.cejas(.2-.5*z,1.1*z); l.boc(.1+.6*z); C.va(t/d,((-.10,4.75,1.18),(-.45,0,.92),35),((-.18,4.25,1.10),(-.48,0,.92),36),(-.6,2.3,.9),3.6); return .5
    return an
@toma('S35')
def s35(d):
    O=cumbre('atras',tapa=1.); P=O.p; l=liv(); C=Cam(); pon(l,-.88,1.50,56,SU(-.88,1.50)); m=moneda(P.t,.17,'MonG'); f=voz('S35'); t1=f[0][1]-.25; t2=f[1][0]+.05
    def an(t):
        k=ss(.15,t1,t); g=ss(t2,t2+.75,t)*150+ss(t2+.8,t2+1.3,t)*130; P.pon(1.,90.,g); q=max(0,t-t2-.2); P.t.location[1]=P.ty+.10*ss(t2+.3,t2+1.3,t); m.location=(0,.145+.55*(1-k),0); m.rotation_euler=(0,0,R(90)); vida(l,t); upd(); w=P.t.matrix_world@V((0,m.location[1]+.16,0)); a=R(g*.35); toca(l,1,w+V((-.06,.03,-.055))); l.mano(-1,(-.30,-.26,.12)); cab(l,6,0,4); l.mira(.5,-.2); l.cejas(-.3,1.3); l.boc(-.3,.0); s=.006*sn(t*60)*(t>t2+.75); C.va(t/d,((.95+s,3.10,1.42),(-.16,.6,1.00),33),((.72+s,2.70,1.30),(-.12,.6,.99),35),(-.05,.8,1.0),4.); return .5
    return an
@toma('S36')
def s36(d):
    O=cumbre('atras',tapa=1.,es=5.); P=O.p; M=Monte(lambda A,B: pared(A,B,300,360,8,None,620)-120,x0=-900,x1=900,y0=260,y1=1200,nx=300,ny=140,luz=(-.2,-.93,.30),e=.6,Lb=1500,bc='#c3b4cc',cs_='#ffb27a',fb=.9); M.o.scale=(1,-1,1); v=viktor_abajo(); v.root.rotation_euler[2]=R(180); l=liv(); pon(l,-1.1,1.75,-4,SU(-1.1,1.75)); C=Cam(); t0,t1=.35,1.62; r=random.Random(3); m=_nube('PolvN','#f4f7ff',.62); B_=[(esfera('PvN',(0,0,-99),1,m,nu=16,nv=12),V((r.choice((-1,1))*(WP/2+r.uniform(-.5,.8)),-r.uniform(.5,HP),0)) if i%3 else V((r.uniform(-WP/2,WP/2),-HP-r.uniform(-.2,.8),0)),r.uniform(.5,1.3)) for i in range(70)]
    for o,_,_ in B_: o.visible_shadow=False
    llave((0,-7,1.2),120,'#dfe2ff',(4,-6,3),2.5)
    def an(t):
        u=min(1,max(0,(t-t0)/(t1-t0))); a=90-87.6*(u**2.3); a+=2.2*math.exp(-7*(t-t1))*abs(sn(14*(t-t1)))*(t>t1); P.pon(1.,a,280); P.t.location[1]=P.ty+.10; cr=.10*sn(t*38)*(t<t0+.1); P.g.rotation_euler[1]=R(cr); vida(v,t,0,0); vida(l,t); z=ss(t1+.15,t1+.45,t); [v.mano(s,(s*(.30+.16*z),-.30+.14*z,.60-.50*z*0+.02*sn(t*30+s)*(1-z)),(s,.2,-.2)) for s in(-1,1)]; cab(v,-16*(1-ss(t0,t1,t))+6*z,0,18*sn(t*6)*z*(t>t1+.3)); v.boc(-.9,.75*(1-z)+.2*z,.075); cejv(v,1.4,-.9); v.tor.rotation_euler=(R(-6*(1-z)),0,0); [l.mano(s,(s*.38,-.16,.50*ss(t1,t1+.3,t)+.05),(s,.2,-.3)) for s in(-1,1)]; cab(l,-4,0,0); l.boc(.9,.5*ss(t1,t1+.3,t),.07); l.cejas(.9,-.2)
        for o,p,e in B_:
            q=(t-t1+.10)/1.1
            if 0<q<1: o.location=p+V((0,0,.15+1.3*e*(1-(1-q)**2)))+V((p.x*.10,-.10*abs(p.y)*.5,0))*q*2; k=e*(.25+.85*q)*(1 if q<.5 else (1-q)/.5); o.scale=(k,k,k*.8)
            else: o.location=(0,0,-99)
        sh=.10*math.exp(-7*max(0,t-t1))*sn(55*(t-t1))*(t>t1); C.va(ss(.1,1,t/d),((8.6,-15.4+sh,2.3),(.2,-3.4,4.7),27),((3.7,-13.6+sh,4.3+sh),(.0,-6.9,1.05),32),(0,-7,1.2),6); return .35+.25*ss(t0+.4,t1,t)
    return an
# ---------- el pueblo con sol
def sol_barre(baja0,baja1,dirv=(.62,.70,-.55),e=6.0,c='#ffd08a'):
    """sol de verdad con una orilla de sombra que baja: devuelve pon(k)"""
    d=V(dirv).normalized(); s=sol(tuple(d),e,c,.6); u=d.cross(V((0,0,1))).normalized(); w=u.cross(d).normalized(); m=mat('TapaS','#000000',1); D_=90; o=malla('TapaS',[tuple(u*a+w*b) for a,b in((-160,-160),(160,-160),(160,0),(-160,0))],[(0,1,2,3)],m,None,None,False); o.visible_camera=o.visible_diffuse=o.visible_glossy=False
    def pon(k): o.location=-d*D_+w*(baja0+(baja1-baja0)*k)
    pon(0); return pon
def plaza_sol(z=True,**k):
    O=plaza_n(som=False,luces=False,k=1.35,**k); O.mo.k.outputs[0].default_value=3.4; return O
@toma('S37')
def s37(d):
    O=plaza_n(z1=62,abu=0); b=sol_barre(16,-9); F=[vecino_n(i,x,y,0,rz) for i,x,y,rz in((0,-1.7,.6,20),(1,-.55,1.9,5),(2,1.0,1.2,-10),(3,2.0,.1,-25),(5,.3,-.4,0))]; C=Cam(); mz=O.mo.z1.outputs[0]
    def an(t):
        aire(O,t); k=ss(.10,1.55,t); b(k); mz.default_value=62-78*ss(.0,.75,t); 
        for i,g in enumerate(F):
            vida(g,t,i); q=ss(1.05+.12*i,1.35+.12*i,t); [g.mano(s,(s*(.44 if q>.3 else .40),-.12,.05+(.50+.05*sn(t*10+i+s))*q),(s,.2,-.3)) for s in(-1,1)]; cab(g,-14*q,0,0); g.boc(.2+.8*q,.55*q,.07); g.cejas(.3+.6*q,-.2); g.cad.location[2]=.40; g.root.location[2]=.10*abs(sn(t*7+i))*q
        C.va(t/d,((.4,-8.4,3.2),(-.1,6,3.6),28),((.25,-6.6,2.0),(-.05,6,2.15),29),(0,1,1.2),6); return .30+.40*k
    return an
aire=lambda O,t: [h(t) for h in O.hum]+([O.cop(t)] if hasattr(O,'cop') else [])
def sol_atras(e=4.8): return sol((.50,-.62,-.62),e*1.3,'#ffd59a',.7)
@toma('S38')
def s38(d):
    O=plaza_sol(abu=78,det=True); sol_atras(); g=abuela(); C=Cam(); llave((-1,-1,.9),70,'#ffe9c8',(1.0,-4,1.6),2.); b=baston(); f=voz('S38')
    def an(t):
        aire(O,t); vida(g,t); e=1.55; u=min(1,t/e); x,y=-2.35+1.75*u,.9-2.3*u; pon(g,x,y,37 if u<1 else 37-37*ss(e,e+.35,t)); 
        if u<1: camina(g,t,2.6,.13,.07,manos=False)
        else: [g.pie(s,(s*.13,0,0)) for s in(-1,1)]; g.cad.location[2]=.40; g.tor.rotation_euler=(0,0,0)
        z=ss(e+.05,e+.5,t); g.mano(-1,(-.40,-.12,.02)); w=g.root.matrix_world; upd(); q=g.root.matrix_world@V((.46,-.20,0)); q.z=.035*abs(sn(t*8))*(u<1); b.location=q; b.rotation_euler[2]=g.root.rotation_euler[2]; toca(g,1,q+V((0,0,.840))+(g.root.matrix_world.to_3x3()@V((-.0,-.035,.005)))); cab(g,-6+30*z,0,6*z); g.mira(.1*z,-.9*z); g.cejas(.8,-.4+.8*z); g.boc(.8-.9*z); C.va(t/d,((-.10,-6.2,1.65),(-1.0,1,1.05),31),((.05,-5.0,1.55),(-.45,0,.72),33),(-.8,-1,.8),4.5); return .85
    return an
@toma('S39')
def s39(d):
    O=plaza_sol(det=False); sol_atras(); g=abuela(); pon(g,-.55,-1.4,2); C=Cam(); llave((-.5,-1.4,.9),64,'#ffe9c8',(1.0,-4,1.4),2.); b=baston(); f=voz('S39')
    def an(t):
        aire(O,t); vida(g,t); q=V((-.09,-1.60,0)); b.location=q; toca(g,1,q+V((0,-.035,.845))); k=ss(.9,1.2,t); g.mano(-1,(-.40+.12*k,-.14-.20*k,.02+.10*k)); cab(g,20+3*sn(t*3),4*sn(t*2.1),5-12*k); g.mira(.1,-.9); dice(g,'S39',t,1.05,.066,-.1); g.cejas(.3,.9); C.va(t/d,((-.10,-4.4,1.12),(-.36,0,.80),34),((-.14,-3.9,1.02),(-.38,0,.82),35),(-.5,-1.7,.9),3.4); return .85
    return an
@toma('S40')
def s40(d):
    O=plaza_sol(det=False,casas=True); sol((.34,-.72,-.46),6.6,'#ffd59a',.5); g=abuela(); pon(g,-.35,-1.1,6); C=Cam()
    def an(t):
        aire(O,t); vida(g,t); k=ss(.15,.4,t); g.mano(1,(.54+.05*sn(t*11)*k,-.18,.05+.50*k),(1,.1,-.2)); g.mano(-1,(-.44,-.05,.05)); cab(g,24,0,6); g.mira(.2,-.9); g.boc(1.2,.25*k,.075); g.cejas(.9,-.5); C.va(t/d,((.25,-5.8,2.35),(-.05,-1.7,.50),31),((.20,-5.4,2.75),(.0,-1.9,.36),31),(-.2,-1.4,.5),7); return .6
    return an
@toma('S41')
def s41(d):
    mundo('#b9ccf5',.75); sol((.45,.55,-.8),3.6,'#ffd9a0',1.2); area((-1.2,-.6,2.2),(0,0,0),18,.7,'#ffe2b4'); t_=AMAD('Pup','#9a6238','#c08a56'); [bl('Pu',(0,-1.2+.32*i,-.02),(2.6,.313,.04),t_,None,.006) for i in range(9)]; P=[papel(i,.60,None,(0,0,.030),(R(-90),0,R(-5))) for i in(2,3)]; lp=lapiz(None,'#1f9a4a',.30,.016); C=Cam(); es=vac('EstP',(-.255,-.32,.034)); es.rotation_euler=(R(-90),0,R(-12)); q=estrella((0,0,0),.048,mat('OroM','#eeb63c',.20,metal=1.),es); ms=[moneda(None,.05) for _ in range(2)]
    for i,m in enumerate(ms): m.location=(.45+.05*i,.12+.110*i,.0125); m.rotation_euler=(R(90),0,0)
    def an(t):
        k=t>.70; ver(P[0].children,not k); ver(P[1].children,k); sh=.010*math.exp(-9*max(0,t-1.1))*sn(60*(t-1.1))*(t>1.1); Q=[V((.10,-.24,.040)),V((.26,-.36,.040)),V((.10,-.30,.040)),V((.30,-.22,.040))]; u=min(2.999,max(0,t/.68*3)); i=int(u); w=Q[i].lerp(Q[i+1],u-i)+V((.012*sn(t*50),.010*sn(t*43),0)); w=w.lerp(V((.60,-.50,.34)),ss(.72,1.0,t)); lp.location=w; lp.rotation_euler=V((.55,-.45,.75)).to_track_quat('Z','Y').to_euler(); e=ss(.98,1.1,t); es.location[2]=.045+.8*(1-e); ver([q],t>.95); C.va(t/d,((.0+sh,-.44,1.42),(0,-.14,0),30),((.02+sh,-.34,1.22),(.02,-.17,0),30),None,8); return .35
    return an
def sombrilla(p=None):
    g=vac('Sombri',(0,0,0),p); cil('SbP',(0,0,1.43),.035,2.86,mat('Acero','#aab4bd',.3,metal=.9),g); n=12; K=[pinta('SbA','#3d5fa8',.85,.05,4,.2),pinta('SbB','#fff3dc',.85,.05,4,.2)]; Rr,h0,h1=1.55,2.36,2.92
    for i in range(n):
        v=[]; 
        for j in range(8):
            u=j/7
            for q in range(5): a=tau*(i+q/4)/n; r=Rr*u*(1-.035*sn(math.pi*q/4)*u); v.append((r*cs(a),r*sn(a),h1-(h1-h0)*u**1.55))
        o=malla('SbT',v,rejilla(5,8,False),K[i%2],g); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.014
    esfera('SbC',(0,0,h1+.03),(.06,.06,.05),mat('OroM','#eeb63c',.20,metal=1.),g); return g
def puesto(gatos=False):
    O=plaza_sol(det=True); sol((.35,.15,-.95),6.6,'#ffd59a',.7); s=sombrilla(); s.location=(-.12,.55,0); v=viktor(); pon(v,.57,.32,-6); p,_,ag=parq(None,(('SOMBRA',1.05),('10 MIN',.95),('1 MONEDA',.80)),True); p.location=(-.94,-1.25,0); p.rotation_euler[2]=R(8); return O,v,p
@toma('S42')
def s42(d):
    O,v,p=puesto(); C=Cam(); F=[vecino_n(i,x,y,0,rz) for i,x,y,rz in((1,-2.5,1.75,70),(3,2.7,2.75,-60))]; f=voz('S42'); llave((.4,0,1.2),60,'#ffe9cf',(-.6,-4,1.6),2.)
    def an(t):
        aire(O,t); vida(v,t); [camina(g,t,2.6) for g in F]; F[0].root.location[0]=-2.5+.65*t; F[1].root.location[0]=2.8-.6*t; [vida(g,t,2) for g in F]; [g.boc(1.,.2) for g in F]; w=ss(1.2,1.5,t); z=sn(t*7)*w; v.mano(1,(.46+.05*z,-.10,.05+.45*w*(1-ss(3.3,3.7,t))),(1,.2,-.3)); v.mano(-1,(-.42,-.10,.05)); cab(v,2,0,-10+20*sn(t*1.6)); cejv(v,.9,-.5); v.boc(1.-1.6*ss(2.8,3.4,t),.3*w*(1-ss(2.8,3.4,t)),.072); C.va(t/d,((-.30,-6.4,1.35),(-.32,0,1.30),32),((-.25,-6.0,1.22),(-.24,0,1.36),31),(0,-.4,1.2),4.5); return .6
    return an
@toma('S43')
def s43(d):
    O,v,p=puesto(); C=Cam(); G=[Gato(0,'echado',.80).en(-.56,-.58,24),Gato(1,'echado',.80).en(.12,-.74,-6),Gato(2,'echado',.80).en(.78,-.62,-22),Gato(3,'sentado',.80).en(1.42,-.02,-20)]; f=voz('S43'); llave((.4,0,1.2),60,'#ffe9cf',(-.6,-4,1.6),2.)
    def an(t):
        aire(O,t); vida(v,t); [g.an(t,i*1.4) for i,g in enumerate(G)]; k=ss(.3,.8,t); cab(v,18*k,0,-14*k+10*sn(t*1.3)*k); cejv(v,.2,1.2*k); v.boc(-1.*k,0,.07); [v.mano(s,(s*(.44-.05*k),-.10-.05*k,.05+.05*k)) for s in(-1,1)]; z=ss(f[1][0]+.5,f[1][0]+.62,t)*(1-ss(f[1][0]+1.1,f[1][0]+1.2,t)); G[0].ojos(z>.5); C.va(min(1,t/3.6),((-.20,-5.0,1.35),(-.10,0,.98),31),((-.24,-6.1,1.50),(-.18,0,1.42),31),(0,-.8,.8),5.); return .6
    return an
