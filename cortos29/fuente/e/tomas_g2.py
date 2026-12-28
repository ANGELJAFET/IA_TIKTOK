# segunda mitad (se carga desde tomas_g.py)
# ---------------- 7. el pingüino
class Pinguino:
    def __init__(g,loc=(0,0,0),rz=0,e=1.,huevo_=False):
        g.root=vac('Pingu',loc); g.root.rotation_euler[2]=R(rz); g.root.scale=(e,)*3
        def pc():
            q=G('PingC'); P=q.nd('ShaderNodeTexCoord').outputs['Object']; x,y,z=[q.eje(P,i) for i in range(3)]; fr=q.rg(q.ma('ADD',q.ma('ADD',y,q.ma('MULTIPLY',q.ma('ABSOLUTE',x),.55)),.055),.02,-.02); c=q.mz(q.rg(z,.62,.86),'#f7f4ea','#ffdf86'); c=q.mz(fr,'#1f2836',c); q.fin(c,.55,q.bu(q.ru(P,60,3),.25,.004)); return q.m
        m=wm('PingC',pc); ne=pinta('PingN','#1c2430',.5,.1,9,.3); am=pinta('PingA','#ffb62e',.6,.1,6)
        g.cu=vac('PCu',(0,0,0),g.root); loft('PingB',suaviza([(.05,.10,.10,0),(.08,.24,.22,.0),(.22,.31,.28,0),(.45,.31,.27,0),(.68,.25,.22,.01),(.84,.17,.155,.01),(.92,.13,.12,.0)],30),m,g.cu,48)
        g.cab=vac('PCa',(0,0,.90),g.cu); superel('PingH',(0,-.01,.13),(.165,.17,.165),ne,g.cab,2.2)
        for s in(-1,1): esfera('PingO',(s*.135,-.03,.085),(.045,.07,.075),am,g.cab,(0,0,s*R(12)),nu=20,nv=14)
        loft('PingK',[(0,.040,.030,0),(.07,.024,.020,0),(.17,.004,.004,-.02)],mat('PingK','#2a2a30',.35,coat=.4),g.cab,16,loc=(0,-.155,.13),rot=(R(94),0,0)); tubo('PingK2',[(0,-.17,.108),(0,-.25,.103),(0,-.31,.118)],[.014,.012,.004],am,g.cab,nu=8); g.ojos=[]
        for s in(-1,1): o=vac('PO',(s*.085,-.145,.185),g.cab); o.rotation_euler[2]=s*R(30); esfera('Ob',(0,0,0),(.036,.016,.040),mat('Escl','#fffaf2',.25,coat=.8),o,nu=18,nv=12); pu=vac('Pu',(0,-.010,0),o); esfera('On',(0,0,0),(.030,.011,.034),mat('OjoN','#1c1214',.12,coat=1),pu,nu=14,nv=10); esfera('Br',(-.008,-.010,.012),(.009,.004,.011),mat('Brillo','#ffffff',.3,em=2.5),pu,nu=8,nv=6); g.ojos.append((s,o,pu))
        g.al=[]
        for s in(-1,1): q=vac('PAl',(s*.268,.02,.73),g.cu); loft('PingF',[(0,.03,.055,0),(-.10,.034,.095,0),(-.30,.026,.085,0),(-.46,.008,.02,0)][::-1],ne,q,20); q.rotation_euler=(0,R(-s*12),0); g.al.append((s,q))
        for s in(-1,1): 
            for a in(-24,0,24): tubo('PingD',[(s*.115,-.06,.035),(s*.115+.12*sn(R(a+s*6)),-.06-.17*cs(R(a)),.022)],[.034,.020],mat('PingP','#2b2b33',.6),g.root,nr=5,nu=9)
        if huevo_: g.hu=esfera('PingE',(0,-.355,.158),(.088,.088,.112),mat('PingE','#9fc4b4',.5,bump=.2,bumpe=60,sss=.1),g.root,nu=30,nv=20)
    def pon(g,t,s=0,cab=(0,0,0),m=(0,0)):
        c=max(pul((t+s)%3.9,x,x+.05,.05) for x in(.9,2.6)); g.cu.scale=(1+.008*sn(t*2.4+s),)*2+(1,); g.cu.rotation_euler=(0,R(1.0*sn(t*1.7+s)),0); g.cab.rotation_euler=tuple(R(a) for a in cab)
        for q,o,pu in g.ojos: o.scale=(1,1,max(.08,1-c)); pu.location=(m[0]*.011,-.010,m[1]*.011)
        for q,o in g.al: o.rotation_euler=(0,R(-q*(12+3*sn(t*3+s))),0)
def ico(s,r):
    n=9; v=[]; F_=[]
    for j,(z,k) in enumerate(((-.4,1.1),(.2,1.),(.75,.72),(1.05,.35))): v+=[(s*k*cs(tau*i/n+j*.3)*r.uniform(.8,1.2),s*k*sn(tau*i/n+j*.3)*r.uniform(.8,1.2),s*(z+r.uniform(-.1,.1))) for i in range(n)]
    for j in range(3):
        for i in range(n): F_.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    F_.append(tuple(3*n+i for i in range(n))); return v,F_
def hielo():
    """la Antártida: hielo, bloques y noche azul"""
    EXA[0]=1.0; w=D.worlds.new('WH'); lib.S.world=w; w.use_nodes=True; t=w.node_tree; g=G.__new__(G); g.t=t; bg=next(x for x in t.nodes if x.type=='BACKGROUND'); q=g.nd('ShaderNodeTexCoord').outputs['Generated']; z=g.eje(q,2); c=g.mz(g.rg(z,-.02,.50),'#a9c6e4','#1c3566'); a=g.ru(g.esc(q,(3.,3.,.5)),2.2,5,.6,1.2); v=g.ma('MULTIPLY',g.rg(a,.50,.66),g.ma('MULTIPLY',g.rg(z,.10,.24),g.rg(z,.62,.34))); c=g.mz(v,c,'#58e0b0'); t.links.new(c,bg.inputs[0]); bg.inputs[1].default_value=.75
    sol((-.5,.55,-.5),2.6,'#ffd9b8',4); m=G('Nieve'); P=m.P; m.fin(m.mz(m.rg(m.ru(P,1.3,6,.6),.35,.7),'#dfeaf6','#b4cbe6'),.6,m.bu(m.ru(P,3,8,.6),.5,.05)); K=60; v=[((i/K-.5)*60,-9+j,.10*sn(i*.9)*cs(j*.7) if j>16 else 0) for j in range(K+1) for i in range(K+1)]; malla('NieveS',v,rejilla(K+1,K+1,False),m.m); r=random.Random(7)
    h=G('HieloB'); P=h.P; h.fin(h.mz(h.rg(h.ru(P,.8,6,.6),.3,.7),'#8fc0e4','#e4f1fa'),.25,h.bu(h.ru(P,2.2,7,.6),.6,.06),0,Coat_Weight=.4)
    for i in range(13): x=r.uniform(3.4,12)*(-1 if i%2 else 1); y=r.uniform(8,24); s=r.uniform(1.2,3.6); malla('Tempano',*ico(s,r),h.m,None,None,False,(x,y,s*.25),(r.uniform(-.2,.2),r.uniform(-.2,.2),r.uniform(0,6)))
def nevada(n=150,sem=3,y=(-5.2,1)):
    r=random.Random(sem); m=mat('Copo','#ffffff',.8,em=.6); L=[(esfera('Copo',(0,0,0),r.uniform(.006,.015),m,nu=6,nv=4),r.uniform(-3,3),r.uniform(*y),r.uniform(0,3.4),r.uniform(.7,1.3)) for _ in range(n)]
    def an(t):
        for o,x,y_,z,k in L: o.location=((x+2.3*k*t+3)%6-3,y_,(z-.8*k*t)%3.4+.02)
    return an
PF=((-1.35,-1.3,14),(1.25,-1.6,-16),(-.62,.2,6),(.70,.1,-8),(1.95,.4,-20),(-2.0,.6,18),(.05,1.4,0))
@toma('B32')
def _(d):
    hielo(); K=Cam(); p=Pinguino((0,-3.7,0),6,1.15,True); L=[Pinguino((x,y,0),r,1.05+.05*sn(i*3),True) for i,(x,y,r) in enumerate(PF)]; nv=nevada(); T1=voz('B32')[1][0]
    def an(t):
        nv(t); u=ss(T1,T1+.35,t)-ss(T1+1.6,T1+1.9,t); p.pon(t,1.2,(4+30*u,6*sn(t*1.3)*(1-u),-14*(1-u)),(-.3*(1-u),-.8*u)); [q.pon(t,i*.7,(10+4*sn(t+i),0,9*sn(t*.9+i*2)),(0,-.3)) for i,q in enumerate(L)]; K.va(ss(T1-.3,T1+.5,t),((.35,-7.6,1.15),(.02,-3,1.02),32),((.12,-6.4,.62),(.0,-3.7,.55),39),(0,-3.95,.5),4.5,t=t,mano=.004)
    return an
@toma('B33')
def _(d):
    hielo(); K=Cam(); p=Pinguino((0,-3.7,0),14,1.15,True); L=[Pinguino((x,y,0),r,1.05) for x,y,r in PF[2:6]]; nv=nevada(90)
    def an(t): nv(t); u=ss(.35,.6,t); p.pon(t,2.3,(26-26*u,0,-10*u),(0,-.8*(1-u))); [q.pon(t,i*.7,(8,0,0)) for i,q in enumerate(L)]; K.va(t/d,((.15,-6.1,.92),(.03,-3.7,.80),40),((.13,-5.7,.96),(.03,-3.7,.88),42),(.02,-3.95,1.2),3.6,t=t)
    return an
# ---------------- 8. nace
@toma('B34')
def _(d):
    C=N(ex=1.0); K=Cam(); spot((1.6,8.0,3.4),(0,12.6,6.4),320,'#9fb4ff',30,.4); s2=spot((-.6,6.6,.6),(0,12.6,6.3),0,'#ffa53a',34,.6)
    def an(t): manecillas(C['re'],2.97+.03*ss(.35,.5,t)); s2.data.energy=2600*ss(.7,1.45,t)*(1+.25*sn(t*15)); K.va(t/d,((-.5,7.9,5.2),(-.02,12.7,6.5),42),((-.35,8.5,5.4),(-.02,12.7,6.48),43),(0,12.6,6.4),5,t=t)
    return an
def cascara(loc,r,arriba,m):
    """media cáscara con borde dentado"""
    n=48; g=vac('Casc',loc); v=[]; J=12; zb=lambda i: .10*(1 if (i//4)%2 else -1)
    for k_ in(1.,.93):
        for j in range(J):
            for i in range(n): a=tau*i/n; b=zb(i)+.12; ph=b+((math.pi/2 if arriba else -math.pi/2)-b)*j/(J-1); v.append((r*k_*cs(ph)*cs(a),r*k_*cs(ph)*sn(a),r*k_*1.18*sn(ph)))
    F_=[(q*J*n+j*n+i,q*J*n+j*n+(i+1)%n,q*J*n+(j+1)*n+(i+1)%n,q*J*n+(j+1)*n+i) for q in(0,1) for j in range(J-1) for i in range(n)]+[(i,(i+1)%n,J*n+(i+1)%n,J*n+i) for i in range(n)]; malla('CascM',v,F_,m,g); return g
@toma('B35')
def _(d):
    r=.14; C=N(.8); K=Cam(); h=escena4(r=r); D_=Dm(.62,-3.55,-28,1.3,nada=True); m=solm(.9); z=ZE+r*1.18; a1=cascara((*EG,z),r,True,m); a0=cascara((*EG,z),r,False,m); s=Solecito((*EG,ZE+.028),.100,4.0,0); T0=voz('B35')[0][0]+.06; g=lia()
    def an(t):
        pre=t<T0; q=max(0,t-T0); tem=pul(t,.0,T0,.05); lia4(g,t,(24,0,4),(.8,.3+.6*ss(T0,T0+.1,t),.06)); h.q.rotation_euler=(R(5*sn(t*50)*tem),R(6*sn(t*43)*tem),0)
        for o in [h.es]+h.raj: o.hide_render=not pre
        for c in(a0,a1): [setattr(o,'hide_render',pre) for o in c.children]
        for o in s.root.children_recursive: o.hide_render=pre
        for a,q_ in s.ray:
            q_.scale=(max(.01,ss(.10,.28,q)),)*3
            if cs(a)<.05: [setattr(o,'hide_render',True) for o in q_.children]
        if not pre: s.duerme(1-ss(.10,.22,q))
        s.root.scale=(.74+.26*ss(.03,.24,q),)*3; s.root.location=(EG[0],EG[1],ZE+.028+.17*ss(.03,.24,q)+.03*sn(q*14)*math.exp(-q*4))
        a1.location=(EG[0]-.42*ss(0,.75,q),EG[1]-.75*ss(0,.75,q),max(ZE+.10,z+.06+1.9*q-3.4*q*q) if not pre else z); a1.rotation_euler=(R(-150*ss(0,.6,q)),R(-40*ss(0,.6,q)),0)
        fl=pul(t,T0,T0+.06,.04,.45); X=30*(1-ss(T0,T0+.05,t))+(60+130*fl)*ss(T0,T0+.05,t); [setattr(l.data,'energy',X*w) for l,w in zip(h.pt,(1,.7,.7))]; C['amanece'](.55*ss(T0,T0+.6,t)); EXA[0]=.95-.30*ss(T0,T0+.6,t); dv(D_,t,1.5,(26-6*fl,0,-14),(-.3,-.9),al=18+40*fl)
        K.va(ss(0,d,t),((.08,-6.5,1.05),(.05,-4,.60),37),((.08,-6.2,.95),(.05,-4,.60),37),(EG[0],EG[1]-.1,.3),4.5,t=t,mano=.004+.012*fl)
    return an
@toma('B36')
def _(d):
    N(.9,.55,.70); K=Cam(); b=pon(berta(),.10,-3.3,-6); o=berta_olla(b); o.parent=None; punto((.2,-6.2,.6),60,'#ffb545',.3); T0=.30; bpy.context.view_layer.update(); p0=b.tor.matrix_world@V((0,-.68,.02)); o.scale=(.72*b.root.scale[0],)*3; v=pon(vecino(1,0,0),-1.0,-2.2,16)
    def an(t):
        q=max(0,t-T0); mir(b,t,1.5,-6,(4,0,0),(.0,-.2),(1.3,-1.2),(.2,.9*ss(.1,.25,t),.075),.10,-3.3); u=ss(T0-.05,T0+.12,t); manos(b,(-.345-.09*u,-.66+.18*u,.255+.12*u),(.345+.09*u,-.66+.18*u,.255+.12*u)); vida(v,t,3); v.boc(.3,.7,.07); v.cejas(1.2,-1); g_=9.8/2.25; tc=(2*(p0.z-.06)/g_)**.5; v0=1.15; a=q-tc
        z=p0.z-.5*g_*q*q if a<0 else .06+max(0,v0*a-.5*g_*a*a); w=0 if a<0 else 7*sn(a*22)*math.exp(-a*5); o.location=(p0.x,p0.y-.10*min(q,tc)/tc,z+abs(w)*.006); o.rotation_euler=(R(w),R(w*.6),R(-6)); im=pul(t,T0+tc,T0+tc+.02,.02,.2); K.va(t/d,((.05,-7.1,1.05),(.02,-3,.98),32),((.05,-6.9,1.03),(.02,-3,.98),32),(.1,-3.7,1),5,t=t,mano=.02*im)
    return an
# ---------------- 9. aprender a volar
def solc(loc,r=.125,luz=90,e=4.5): return Solecito(loc,r,e,luz)
def salto(q,h): return h*4*q*(1-q) if 0<q<1 else 0
@toma('B37')
def _(d):
    N(.9,.55,.70); K=Cam(); s=solc((0,-4.4,.05)); D_=Dm(.72,-3.75,-44,1.3,nada=True); pf=bocanada((-.27,-4.55,.10),(.62,),7,'#d8c8a8',.05,2,.35,.1)
    def an(t):
        a=(t-.20)/.42; b=max(0,min(1,a)); ap=ss(.60,.66,t)*(1-ss(.80,1.0,t)); s.root.location=(.22-.50*b,-4.4-.1*b,.06+salto(a,.62)+.13*ap); s.root.rotation_euler=(R(20*pul(t,.2,.5,.1)+62*ap),R(8*sn(t*30)*pul(t,.25,.55,.05)),R(-10)); k=1-.16*pul(t,.05,.16,.06)+.10*pul(t,.22,.5,.1); s.root.scale=(1/k**.5,1/k**.5,k); pf(t); s.duerme(ap); dv(D_,t,1.2,(22,8*sn(t*3),-18-10*ss(.2,.6,t)),(-.4,-.7)); K.va(t/d,((.12,-7.0,.74),(.16,-3.8,.66),36),((.08,-6.8,.70),(.12,-3.8,.64),37),(0,-4.4,.4),4.5,t=t,mano=.004)
    return an
@toma('B38')
def _(d):
    N(.9,.55,.70); K=Cam(); s=solc((-.72,-4.35,.05)); s.root.rotation_euler[2]=R(38); D_=Dm(.95,-3.9,-70,1.3,nada=True); pf=bocanada((-.02,-4.0,.14),(.80,.84),9,'#e0d0b0',.09,3,.5,.12); pl=[plumita((0,0,-99),(0,0,0),1.2) for _ in range(5)]; rr=random.Random(3); dr=[(rr.uniform(-.6,.6),rr.uniform(-.5,.1),rr.uniform(.5,1.),rr.uniform(0,6)) for _ in pl]
    def an(t):
        a=max(0,min(1,(t-.16)/.64)); x=.95-.95*a; z=ZD+.62*4*a*(1-a); ca=ss(.70,.80,t); D_.root.location=(x,-3.95,z); dv(D_,t,1.5,(-10-34*ca,0,10),(-.3,.3)); f=pul(t,.10,.76,.05); palas(D_,12+72*f*abs(sn(t*30))+70*ca); D_.cu.rotation_euler=(R(10*f+58*ca),0,0); D_.cu.location=(0,-.08*ca,.26-.055*ca)
        for _,o in D_.pat: o.rotation_euler=(R(55*f+75*ca),0,0); o.location=(o.location[0],.10*ca,.10+.05*ca)
        ojg(D_,(ca>.9)*(1-ss(1.12,1.22,t)))
        pf(t)
        for o,(vx,vy,vz,a0) in zip(pl,dr): q=t-.80; o.location=(x+math.copysign(.46,vx)+vx*(1-math.exp(-3*q))*.8,-4.35+vy*(1-math.exp(-3*q)),max(.08,.55+vz*(1-math.exp(-4*q))*.7-.28*q)) if q>0 else (0,0,-99); o.rotation_euler=(a0+q*3,q*4,a0)
        s.root.location=(-.72,-4.35,.055+.02*abs(sn(t*7))*(1-ca)); K.va(t/d,((.10,-7.3,.88),(.06,-3.8,.70),31),((-.02,-7.0,.80),(-.08,-3.8,.64),33),(0,-4.1,.4),4.5,t=t,mano=.004+.02*pul(t,.78,.84,.03,.15))
    return an
ZA=5.5+.06+.06
@toma('B39')
def _(d):
    N(1.,.52,.70); K=Cam(); D_=Dm(1.46,12.34,-24,2.0,ZA+.02,nada=True); s=solc((.42,12.17,ZA+.01),.25,50); T0=d-.42
    def an(t):
        n=pul(t,.10,T0-.25,.12); q=max(0,t-T0); dv(D_,t,1.2,(12-10*n,0,-34),(-.6,-.3),al=12+58*n*abs(sn(t*11))); s.root.rotation_euler=(R(4),R(9*sn(t*11)*n),R(20*(1-ss(T0-.2,T0,t)))); k=1-.16*pul(t,T0-.16,T0-.02,.08); s.root.scale=(1/k**.5,1/k**.5,k); s.root.location=(.42,12.17-1.7*q,ZA+.01+2.6*q-4.6*q*q); K.va(t/d,((.60,6.9,5.85),(.88,12.4,6.30),42),((.55,6.7,5.75),(.86,12.4,6.24),43),(.4,12.2,6.2),6,t=t)
    return an
@toma('B40')
def _(d):
    C=N(1.,.50,.70); K=Cam(); s=solc((0,12,3),.30,900,5); L=girasoles(0,-3.0,((-1.55,-3.6,1.25),(-1.2,-2.7,1.35),(1.5,-3.5,1.2),(1.25,-2.6,1.4))); D_=Dm(1.46,12.34,-24,2.0,ZA+.02,nada=True)
    def an(t):
        u=t/d; z=5.6-3.2*sn(min(1,u/.42)*math.pi*.5)*(1-ss(.36,.60,u))+7.2*ss(.42,1,u); y=11.0-1.5*sn(min(1,u/.5)*math.pi); k=2.3+2.6*ss(.50,1,u); s.root.scale=(k,)*3; s.root.location=(-.35-1.0*ss(.45,1,u),y,z); s.root.rotation_euler=(R(-14+24*ss(.4,.6,u)),R(10*sn(t*12)*(1-ss(.6,.9,u))),0); s.luz.data.energy=160+4200*ss(.5,.95,u); s.luz2.data.energy=90; C['amanece'](.50+.50*ss(.45,.95,u)); EXA[0]=.70-.30*ss(.5,.95,u)
        for i,(g,rz) in enumerate(L): v=ss(.50+.05*i,.72+.05*i,u); g.rotation_euler[2]=R(20*sn(i*2+1)*(1-v)+(172 if i>=2 else -172)*v)
        w=ss(.4,.65,u); dv(D_,t,1.2,(20-40*w,0,-30),(-.4,-.4+.8*w),al=20+50*w*abs(sn(t*14))); K.va(ss(.2,1,u),((.1,-6.6,1.05),(0,8,3.6),25),((.1,-6.4,.95),(-.2,8,4.9),25),(0,2,3),7)
    return an
@toma('B41')
def _(d):
    EXA[0]=.5; K=Cam(); RL.cielo(5,212,.17,.55,1.05,2.,4.6,'#ffae66',col_nube=('#c98f96','#ffdcae'),tinte='#ffd9b8'); calle(); crater(); s=Solecito((-1.38,11.5,ZA+1.25),.46,3.2,200); D_=Dm(1.50,12.40,-24,2.2,ZA+.02,nada=True)
    def an(t):
        a=ss(.10,.34,t)*(1-ss(1.40,1.62,t)); dv(D_,t,1.2,(-26*a+2,0,-30),(-.4,.7*a),al=12+30*a+6*sn(t*30)*a); pico(D_,36*a+4*sn(t*44)*a); D_.cu.rotation_euler=(R(-8*a),0,0); s.root.location=(-1.38,11.5,ZA+1.22+.06*sn(t*3)); s.root.rotation_euler=(0,R(5*sn(t*4)),R(14)); K.va(t/d,((.15,5.7,5.6),(-.02,13,6.80),29),((.15,5.3,5.5),(-.02,13,6.88),29.5),(.4,12.4,6.4),8,t=t)
    return an
@toma('B42')
def _(d):
    EXA[0]=.12; K=Cam(); luz_dia(1,34,205); calle(); crater(); s=Solecito((2.2,20,10.5),1.35,4.,0); G_=corro('bpv'); g=lia(); D_=Dm(.42,-4.1,172,nada=True); Q=[g]+list(G_.values()); PO=((-.62,-3.9,-160),(1.25,-2.7,165),(-1.3,-1.9,-165),(.55,-1.3,175))
    def an(t):
        for i,(q,(x,y,rz)) in enumerate(zip(Q,PO)): vida(q,t,i); pon(q,x,y,rz,ZP,(-14,0,0),(0,.5),(.6,-.4),(.9,.3,.07)); w=sn(t*13+i); sd=1 if i%2 else -1; e=(.07,.10,.13,.06)[i]; q.mano(sd,(sd*(.50+.05*w+e*.4),-.12,.60),(sd,.2,-.2)); q.mano(-sd,(-sd*(.35+e),-.08,.07))
        dv(D_,t,1.2,(-20,0,8),(0,.6)); s.root.location=(-2.9,20,10.6+.6*ss(0,d,t)); s.root.rotation_euler=(0,R(6*sn(t*5)),0); K.va(t/d,((.05,-8.3,1.35),(.05,2,2.35),26),((.05,-8.1,1.40),(.05,2,2.50),26),(0,-2,1.5),7,t=t)
    return an
def dormidos(x=0,y=-4.1,rz=0,e=1.35,r=.135): D_=Dm(x,y,rz,e,nada=True); return D_,Solecito((0,0,0),r,1.5,34)
def duermen(D_,s,t,sx=.0,sy=-.50):
    """el gallo echado, dormido, con el solecito recostado delante del pecho"""
    b=sn(t*1.9); dv(D_,t,1.2,(26+2*b,10,10),(0,-.6)); D_.cu.location=(0,0,.215); D_.cu.scale=(1+.015*b,)*3; ojg(D_,.93); palas(D_,16); x,y=D_.root.location[:2]; rz=D_.root.rotation_euler[2]; p=Matrix.Rotation(rz,3,'Z')@V((sx,sy,0)); s.duerme(1); s.root.location=(x+p.x,y+p.y,.06); s.root.rotation_euler=(R(6),R(12),rz+R(-14)); s.root.scale=(1+.03*b,)*3; s.luz.data.energy=34*(1+.22*b); s.luz2.data.energy=14*(1+.22*b)
@toma('B43')
def _(d):
    N(1.,.34,.80); K=Cam(); D_,s=dormidos(0,-4.5,0); G_=corro(); g=lia(); Q=[g]+list(G_.values()); PO=((-1.14,-3.6,40),(1.16,-2.75,-24),(-1.05,-1.9,22),(.30,-1.7,-6),(1.75,-1.0,-20))
    def an(t):
        duermen(D_,s,t)
        for i,(q,(x,y,rz)) in enumerate(zip(Q,PO)): b=pul(t,.35*i+.05,.35*i+.75,.3,.3) if i else 0; vida(q,t,i); pon(q,x,y,rz,ZP,(10-20*b,4*sn(t*1.1+i),0),(.1,-.5),(.4+.5*b,-.3),(.3*(1-b),.95*b,.055)); i and q.parp(max(.30,.95*b)); manos(q,(-.20,-.38,.10),(.20,-.38,.10))
        K.va(t/d,((.15,-7.6,1.35),(.05,-2.6,1.15),28),((.12,-7.2,1.28),(.05,-2.6,1.08),28),(0,-4.4,.7),5,t=t)
    return an
@toma('B44')
def _(d):
    N(1.,.34,.80); K=Cam(); D_,s=dormidos(.72,-3.35,-10); g=pon(lia(),-.22,-4.1,4); T1=voz('B44')[1][0]; DE=superel('Dedo',(0,0,0),(.020,.020,.060),g.P,g.tor,2.3,nu=14,nv=12)
    def an(t):
        k=hb('B44',t); duermen(D_,s,t); u=ss(T1-.30,T1-.05,t); m=pul(t,.55,.95,.13); mir(g,t,2,4,(3+4*u,-5*sn(t*1.3)*(1-u),-3+14*m),(.6*m,-.1),(.3+.4*u,-.2),(.5,k*.65,.052),-.22,-4.1); h=V((.31,-.10,.08)).lerp(V((.085,-.545,.525)),u)+V((.10,-.06,0))*4*u*(1-u); g.mano(1,h,(1,.1,-.5)); g.mano(-1,(-.31,-.08,.05)); DE.location=h+V((-.055,.045,.085)); DE.hide_render=u<.5; DE.rotation_euler=(R(12),R(-22),0)
        K.va(t/d,((.06,-6.4,1.10),(-.10,-3.9,1.06),42),((.02,-6.1,1.10),(-.13,-3.9,1.08),43),(-.18,-4.4,1.15),3.6,t=t,mano=.004)
    return an
@toma('B45')
def _(d):
    C=N(1.,.34,.80); K=Cam(); D_,s=dormidos(0,-4.1,-6)
    def an(t): duermen(D_,s,t); C['amanece'](.34+.18*ss(1.,d,t)); K.va(t/d,((.12,-6.9,.95),(.0,-4,.78),37),((.05,-6.5,.82),(.0,-4,.76),40),(0,-4.5,.5),4,t=t)
    return an
