# ============ CUARTO: careo final (A, H4-H7, I1-I2, J) ============
TEO0=(.66,-.34,0,80); CAD0=(-.90,-.98,0,97); COLA=(.10,.13); ISM0=(1.52,.12,0,-82)
def coge_tij(t,g,s=-1,rot=(0,180,0),dz=0):
    T,de,pal=g.p.mw[s]; e=t.scale[0]; Q=Euler([R(x) for x in rot]).to_matrix(); t.rotation_euler=[R(x) for x in rot]; t.location=T+(de*.112+pal*.045)*g.p.root.scale[0]-Q@V((0,0,-.27*e))+V((0,0,dz))
TJ_ABAJO=lambda:P_((-.34,-.16,-.02),(-.1,-.55,-.8),(.8,-.3,0),'toma',(-.8,.5,-.4)); TJ_ALTO=lambda:P_((-.20,-.34,.30),(.1,-.6,.7),(.7,-.4,.2),'toma'); FA_=lambda z=.34:P_((.23,-.38,z),(-.1,-.8,.5),(-.7,-.4,-.2),'toma')
def careo(ism=True,cad=True,tij=True,abierta=True,lam=.5,som=False):
    O=cuarto(); mira_cuarto(.9,lam,O); O['pta'].rotation_euler=(0,0,R(-168 if abierta else 0)); o={'O':O}; area((-.6,-2.9,2.3),(.6,0,1.1),15,1.6,'#7f9cf0'); area((.8,-2.7,1.5),(.7,-.3,1.3),8,.8,'#ffc48a')
    o['t']=T_(0,som,descalzo=True,chaq=False)
    if cad: o['c']=B_('cadejo',.93); o['c'].c=dict(o['c'].c,cola=COLA)
    if ism:
        o['i']=Act(ismael(),'ismael',0); o['f']=farol(None,1.,24)
        for q in [o['f']]+list(o['f'].children_recursive): q['de']='farol'
        if tij:
            o['tj']=tijeras(None,.78,7)
            for q in [o['tj']]+list(o['tj'].children_recursive): q['de']='tij'
    return o
def pon_ism(o,t,T,root=ISM0,tem_=0.,fz=.34,tj=None,**k):
    k.setdefault('R_',TJ_ABAJO()); L=FA_(fz); L['pos']=tuple(V(L['pos'])+V((tem(t,.010*tem_),0,tem(t+1,.008*tem_)))); k.setdefault('L_',L); o['i'](T,root,**k); T_m,de,pal=o['i'].mano(1); o['f'].location=T_m+(de*.075+pal*.05)*1.24+V((0,0,-.0)); o['f'].rotation_euler=(R(4*sn(t*2.2)+tem(t,5*tem_)),R(5*sn(t*1.7)+tem(t+2,6*tem_)),0)
    if 'tj' in o and tj!='no': coge_tij(o['tj'],o['i'],-1,tj or (-9,176,0))
def pon_cad(o,T,root=CAD0,**k): k.setdefault('cab',(10,0,0)); k.setdefault('cuello',(0,.16,.10)); k.setdefault('cola',(-1.,.15)); o['c'].pon(T,root,**k)
def solo(o):
    o['t'].p.root.location=(0,40,0); esc(o['t'].p.root); [setattr(q,'hide_render',True) for q in S.collection.objects if q.get('de')=='teo']
    if 'c' in o: o['c'].pon(0,(0,45,0,0))
def ojos_luz(p,e,c='#ff9a2a'): return punto(p,e,c,.08)
@toma('A1')
def f(i,D):
    o=careo(cad=False,lam=.0); o['t'].p.root.location=(0,9,0); pasil=area((3.6,.1,1.7),(1.2,.1,1.),55,.9,'#9fb8ff'); EX[0]=.95
    def p(t,T):
        k=.42+.58*su(min(1,t/.50)); o['O']['pta'].rotation_euler=(0,0,R(-8-150*k)); w,sb,la,_=camina(t,1.5,.13,.05); a=1-ss(1.1,1.4,t); ag=pul(t,.45,1.0,.22); pi=w if a>.01 else PIES
        xi=2.55-.99*su(max(0,min(1,(t-.30)/.95))); pu=ss(1.66,1.88,xi)*(1-ss(2.6,2.9,xi)); pon_ism(o,t,T,(xi,.12+.07*pu,0,-90),sube=sb*a-.10*ag-.07*pu,lean=(3+8*ag+5*pu,la*a*(1-pu),0),cab=(8+6*ag,0,4),mira=(2,-3),ceja=(-.008,10),lid=(-10,2,0),boca=(0,-.35,0,0),pies=pi,R_=P_((-.215,-.27,.0),(-.05,-.7,-.7),(.8,-.3,0),'toma',(-.6,.6,-.4))); C(t,D,((-.55,-1.05,.60),(1.95,.12,1.18),24),((-.30,-.90,.64),(1.75,.12,1.42),26),foco=(1.6,.12,1.6),ap=5,mano=.008)
    return p
@toma('A2')
def f(i,D):
    o=careo(cad=False,lam=0); o['t'].p.root.location=(0,9,0); EX[0]=.95; area((.6,-.8,.9),(1.3,-.1,.7),9,.4,'#cfe0ff')
    def p(t,T):
        abre_tij(o['tj'],4+9*pul(t,.35,.75,.18)); pon_ism(o,t,T,(1.52,.12,0,-82),cab=(8,0,0),ceja=(-.008,10),lid=(-10,2,0),boca=(0,-.35,0,0)); h=V(o['tj'].location); C(t,D,(h+V((-.72,-.42,-.02)),h+V((0,0,.00)),40),(h+V((-.60,-.40,.10)),h+V((0,0,.06)),44),foco=h,ap=2.8,mano=.005)
    return p
@toma('A3')
def f(i,D):
    o=careo(lam=.15); EX[0]=.95; L=ojos_luz((.35,-.62,1.7),0)
    def p(t,T):
        k=ss(.25,.60,t); pon_ism(o,t,T,(1.66,.12,0,-84),cab=(4,0,0),fz=.30); [setattr(q,'hide_render',True) for q in S.collection.objects if q.get('de') in('ismael','tij')]; o['f'].location=(1.02,.16+.01*sn(t*3),1.52); o['t'](T,(.40,-.42,0,76),lean=(-3,0,0),cab=(-4,0,0),mira=(0,6),boca=(.2,-.5,0,0),ceja=(.016,-9),R_=ABRE(-1),L_=ABRE(1),pies=PIES); pon_cad(o,T,cuello=(.10,.42,.34),par=1-k,luz=1.1*k+.01,enoj=.25,mira=(0,-2)); L.data.energy=7*k; C(t,D,((1.78,.14,1.62),(.0,-.52,1.36),25),((1.66,.10,1.62),(.0,-.54,1.46),27),foco=(.3,-.5,1.5),ap=5,mano=.012)
    return p
@toma('A4')
def f(i,D):
    o=careo(lam=.4); EX[0]=.85; L=ojos_luz((.45,-.95,1.9),5)
    def p(t,T): pon_ism(o,t,T); o['t'](T,TEO0,lean=(-4,0,0),cab=(-6,0,2),mira=(-2,8),boca=(.3,-.6,0,0),ceja=(.018,-10),R_=ABRE(-1),L_=ABRE(1),par=0); pon_cad(o,T,enoj=.35,boca=.35,cab=(14,0,0)); C(t,D,((1.50,-1.62,1.20),(.36,-.42,1.45),26),((1.38,-1.50,1.18),(.39,-.41,1.48),28),foco=(.62,-.38,1.4),ap=4.5,rol=-3)
    return p
@toma('A5','H6')
def f(i,D):
    o=careo(lam=.3); EX[0]=.75; ojos_luz((.75,-.25,1.45),4); area((.6,-.7,1.9),(1.5,.1,1.7),5,.5,'#bcd0ff')
    def p(t,T):
        v=1 if i=='A5' else ss(.55,1.1,t); L=FA_(.44+.10*v*(i!='A5')); pon_ism(o,t,T,tem_=v,lean=(-4*v,0,0),cab=(-2+tem(t,.8*v),0,2-4*v),mira=(-5+3*sn(t*9)*v*.6,4),lid=(12*v-8*(1-v),0,0),ceja=(.018*v-.004,-12*v+6*(1-v)),boca=(.26*v+.05*abs(tem(t))*v,-.6,.2,0),fz=.36,parpadea=0,par=pul(t,.18,.26,.07) if i=='A5' else 0); solo(o)
        C(t,D,((.52,-.42,1.52),(1.48,.18,1.70),33),((.64,-.34,1.55),(1.48,.18,1.72),37),foco=(1.38,.08,1.75),ap=3.2,golpe=.0015*v)
    return p
# ============ COMEDOR ============
def mesa_(lamp=1.,padre=True):
    O=comedor(); o={'O':O}; t=tijeras(None,.80,9,(0,1.92,1.62)); O['lamp'][0].data.energy=11*lamp; O['lamp'][1].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2.4*lamp; area((0,-2.8,2.2),(0,0,1),34,2,'#9fb0e0'); o['t']=T_(0); o['i']=Act(ismael(),'ismael',0); o['i'].p.faldon.hide_render=True; EX[0]=.62; return o
MANO_M=lambda s,y=-.36,z=.372:P_((s*.17,y,z),(-s*.45,-.9,.04),(0,.05,-1),'abierta',(s,.25,.12)); TS_=(-1.28,0,0,68); IS_=(1.33,.06,0,-80)
def tsent(o,T,**k): k.setdefault('R_',MANO_M(-1)); k.setdefault('L_',MANO_M(1)); o['t'](T,TS_,sube=-.262,pies=SENTADO,**{**dict(lean=(8,0,0)),**k})
def isent(o,T,**k): k.setdefault('R_',MANO_M(-1,-.33,.285)); k.setdefault('L_',MANO_M(1,-.33,.285)); o['i'](T,IS_,sube=-.345,pies=SENTADO,**{**dict(lean=(6,0,0)),**k})
@toma('D1')
def f(i,D):
    o=mesa_()
    area((-.6,-1.6,1.0),(1.2,0,1.3),9,.8,'#ffd2a0')
    def p(t,T): tsent(o,T); isent(o,T,cab=(12-8*ss(.5,.9,t),0,-4),mira=(0,-14*(1-ss(.5,.8,t))),ceja=(-.004,8),lid=(-12,2,0),boca=(.07*max(0,sn(t*9)),-.3,.1,.3*sn(t*4.5))); C(t,D,((-.75,-1.25,1.30),(1.0,.25,1.28),29),((-.45,-1.05,1.30),(1.08,.18,1.32),32),foco=(1.1,0,1.4),ap=4)
    return p
@toma('D2')
def f(i,D):
    o=mesa_(); area((0,-.2,2.3),(0,2,1.6),16,.8,'#cfe0ff')
    def p(t,T): tsent(o,T); isent(o,T); C(t,D,((-1.05,.15,1.62),(-.85,2.,1.66),28),((-.02,.55,1.66),(.0,2.,1.66),31),foco=(0,1.9,1.66),ap=5)
    return p
@toma('D5')
def f(i,D):
    o=mesa_()
    def p(t,T): tsent(o,T,cab=(6,0,-6+10*ss(.4,.9,t)),mira=(4*ss(.4,.7,t),2),boca=(0,-.5,0,.2),ceja=(.014,-10)); isent(o,T,cab=(10,0,14),mira=(-10,-14),ceja=(-.004,6),lid=(-14,2,0),boca=(0,-.45,0,0)); C(t,D,((0,-3.15,1.32),(0,.4,1.20),20.5),((0,-2.95,1.30),(0,.4,1.22),21),ap=8)
    return p
@toma('D6')
def f(i,D):
    o=mesa_(); l,pm=o['O']['lamp']; cl=l.data; em=pm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; tk=max(.6,pa('lámpara')-XT['D6'][0]/24+.1)
    def p(t,T):
        k=1-ss(tk,tk+.05,t); cl.energy=17*k; em.default_value=2.4*k; EX[0]=.62; tsent(o,T,cab=(6,0,8-22*pul(t,tk+.25,9,.25)),mira=(4-14*ss(tk+.2,tk+.35,t),2),boca=(0,-.55,0,.2),ceja=(.014,-10))
        brazo=K_(t,(0,P_((-.30,-.24,.20),(-.3,-.8,.2),(.5,0,-1),'suelta')),(tk-.45,P_((-.22,-.46,.26),(.1,-1,.05),(1,.1,-.1),'toma'),.4),(tk+.2,CAE(-1),.4)); o['i'](T,(-1.30,1.02,0,-108),lean=(8*ss(0,.4,t),0,0),cab=(10,0,0),mira=(0,-10),ceja=(-.004,8),lid=(-14,2,0),boca=(0,-.4,0,0),R_=brazo); C(t,D,((-.10,-1.35,1.34),(-1.42,.42,1.18),30),((-.22,-1.20,1.34),(-1.40,.40,1.20),32),foco=(-1.2,0,1.2),ap=5)
    return p
@toma('D7')
def f(i,D):
    o=mesa_(0); a,b=fr('4h'); m=pa('¿y',a) if 0 else a+.6
    def p(t,T): isent(o,T); q=bo('teo',T,1.,-.35,.1); tsent(o,T,boca=(q[0],q[1],q[2],.15),cab=(6-10*ss(m,m+.35,T)-3*q[0],3,2),mira=(kf(T,(0,-4),(a+.1,8,.15),(m+.8,2,.2)),kf(T,(0,-14),(a+.1,4,.15))),ceja=(.018,-12),ceja2=.004,lid=(4,-2,0)); C(t,D,((.05,-.72,1.18),(-1.12,.02,1.20),36),((-.06,-.60,1.18),(-1.14,.02,1.22),40),foco=(-1.02,-.05,1.24),ap=3.2)
    return p
@toma('D8')
def f(i,D):
    o=mesa_(0); a,b=fr('4i')
    def p(t,T): tsent(o,T); q=bo('ismael',T,1.,-.4,0); isent(o,T,boca=(q[0],q[1],q[2],0),cab=(12-7*ss(a-.55,a-.25,T)+5*ss(b+.1,b+.5,T),0,4),mira=(kf(T,(0,-2),(a-.5,-8,.12),(b+.05,2,.15)),kf(T,(0,-14),(a-.5,3,.12),(b+.1,-16,.2))),ceja=(kf(T,(0,-.002),(a-.4,.006),(b,-.004)),kf(T,(0,8),(a-.5,-3,.2),(b,8,.3))),lid=(-10+6*pul(T,a-.5,b,.15),2,0),parpadea=0,par=pul(T,b+.08,b+.2,.07)); C(t,D,((-.05,-.72,1.26),(1.10,.05,1.40),34),((.06,-.62,1.28),(1.12,.05,1.42),38),foco=(1.0,-.02,1.45),ap=3.2)
    return p
# ============ CUARTO: tres días ============
def dias(lam=1.,cad=True,chaq=False,e=.8):
    O=cuarto(); mira_cuarto(1.,lam,O); o={'O':O,'t':T_(0,False,descalzo=True,chaq=chaq)}; area((-.6,-2.9,2.2),(-.2,.3,.8),13,1.6,'#8fa8f0'); area((.9,-2.4,1.5),(-.2,.2,.8),12,.8,'#ffc48a'); EX[0]=.75
    if cad: o['c']=B_('cadejo',e); o['c'].c=dict(o['c'].c,cola=COLA)
    return o
@toma('F1')
def f(i,D):
    o=dias(1.); c=o['c']; c.o.hide_render=True; c.oc.hide_render=True; esc(c.dA); esc(c.dB)
    def p(t,T):
        k=ss(.15,.7,t); o['t'](T,(.02,-.42,0,-115+0*k),sube=-.36,lean=(34,0,0),cab=(-18,0,18*ss(.7,1.,t)),mira=(6,-4),boca=(.05,.2,0,0),ceja=(.012,-6),pies={-1:((-.11,-.10,0),0),1:((.12,.22,.0),20)},R_=P_((-.24,-.38,.02),(-.1,-.9,-.3),(0,-.3,-1),'toma'),L_=P_((.24,-.36,.06),(.1,-.9,-.3),(0,-.3,-1),'toma'))
        c.pon(T,(-1.75,.70,0,62),ech=1,baja=.10,cuello=(0,.1,-.47),cab=(0,0,-20),mira=(sn(t*5)*7,0),par=max(parp(T,7,1.1),1-ss(.35,.55,t)),oreja=1); C(t,D,((.55,-1.95,.50),(-.75,.15,.46),27),((.35,-1.65,.40),(-.82,.2,.36),30),foco=(-.9,.2,.25),ap=5)
    return p
@toma('F2')
def f(i,D):
    o=dias(1.); c=o['c']; b=o['O']['cama']; b0=V(b.location)
    def p(t,T):
        r=.012*sn(t*7); k=.80+.20*ss(.0,.16,t); b.location=b0+V((0,0,.56*k+r)); b.rotation_euler=(R(-3),R(4*k+1.5*sn(t*5)),0); c.pon(T,(-1.28,.32,0,0),ech=1,cab=(-4,0,14*sn(t*3)),cuello=(0,.05,-.06),mira=(4,2),tri=.6,oreja=.8,cola=(0,-.3),agita=.3,viento=(0,1.2,-2.2))
        o['t'](T,(-.05,-.72,0,-38),lean=(-2,0,0),cab=(-2,0,-18+22*ss(.35,.6,t)),mira=(-10+12*ss(.35,.5,t),0),boca=(0,-.35,0,.5),ceja=(.004,2),R_=P_((-.10,-.24,.10),(.9,-.2,.1),(0,1,0),'suelta'),L_=P_((.10,-.27,.12),(-.9,-.2,.1),(0,1,0),'suelta')); C(t,D,((-.10,-3.12,1.0),(-.86,.2,.74),23),((-.12,-3.0,1.0),(-.86,.2,.76),24),ap=8,golpe=.004*(1-ss(0,.4,t)))
    return p
@toma('F3')
def f(i,D):
    o=dias(.9); pn=pan(None,1.3); Ch=chispas(14,'#d9a05a',(.004,.009))
    def p(t,T):
        m=.42; k=ss(m-.22,m,t)*(1-ss(m+.1,m+.35,t)); o['t'](T,(.62,-.75,0,-70),sube=-.40,lean=(12,0,0),cab=(-6,0,-4),mira=(-4,6),boca=(.25*ss(m,m+.15,t),1,0,0),ceja=(.014,-3),pies={-1:((-.13,-.22,0),0),1:((.13,-.30,0),0)},R_=P_((-.10,-.50,.24),(.1,-1,.1),(0,0,1),'abierta'),L_=P_((.22,-.30,-.02),(0,-1,-.1),(0,0,-1),'suelta')); T_m,de,pal=o['t'].mano(-1); pn.location=T_m+de*.115+pal*.092; esc(pn,t>m)
        o['c'].pon(T,(-1.02,-1.17,0,84),ech=.72,cab=(16+10*k-7*sn(t*17)*ss(m+.1,m+.2,t),0,0),cuello=(0,-.10*k+.12,-.40+.0*k),boca=.75*ss(.1,.3,t)*(1-ss(m,m+.12,t))+.22*max(0,sn(t*17))*ss(m+.1,m+.2,t),oreja=.2,ojo=1.06,tri=.2,mira=(4,-4),cola=(.6*sn(t*9),.7),agita=2.); vuela(Ch,t-m,pn.location,.9,2.,.6); C(t,D,((.05,-3.15,1.0),(-.10,-.7,.78),24),((.05,-3.0,.98),(-.10,-.7,.80),25),ap=7)
    return p
@toma('F4')
def f(i,D):
    o=dias(.0); g=o['t'].p; b=o['O']['cama']; o['O']['colcha'].hide_render=True; colcha(0,-1.06,1.02,1.72,.615,tela_('ColchaT','#a63a35','#e8c98a',21),b,2,.17); EX[0]=1.25
    ver=set(g.h.children_recursive)
    def p(t,T):
        o['t'](T,(0,0,0,0),par=1,parpadea=0,cab=(2,0,22),boca=(.05,.25,0,0),vida=0,ceja=(.004,-3)); 
        for q in S.collection.objects:
            if q.get('de')=='teo' and q not in ver and q.type=='MESH': q.hide_render=True
            if q.name.startswith('Cont'): q.hide_render=True
        g.root.rotation_euler=(R(-88),0,0); g.root.location=(-1.28,-.17,.74); r=.02*sn(t*2.2)
        o['c'].pon(T,(.42,-1.22,0,-88),ech=1,cab=(8,0,6),cuello=(.0,.10,-.22+r),par=.92,oreja=.5,tri=.3,cola=(.3,.2),agita=.4); C(t,D,((-.15,-2.95,2.05),(-.62,.0,.45),24),((-.20,-2.75,2.0),(-.66,.05,.48),25),ap=7)
    return p
@toma('F5')
def f(i,D):
    o=dias(1.); tj=tijeras(None,.24,10); ro=mat('MangoR','#c8322b',.4); [setattr(x.data,'materials',x.data.materials) for x in []]
    for h in TIJ[tj.name]:
        for q in h.children:
            if q.name.startswith(('An','Br')): q.data.materials[0]=ro
    pa_=mat('PapelC','#f3ead2',.9); hj=malla('Hoja_',[(-.10,0,-.13),(.10,0,-.13),(.10,0,.13),(-.10,0,.13)],[(0,1,2,3)],pa_,None,None,False); L=lagrima(4,'#ffc36a',1.6); m=pa('tijeras',fr('6e')[0])-XT['F5'][0]/24
    def p(t,T):
        baja=ss(m+.25,m+.6,t); abre_tij(tj,14*(.5+.5*sn(t*11))*(1-baja)+3); o['t'](T,(.80,-.75,0,-72),cab=(8-8*baja,0,-6),mira=(-2-4*baja,-12+14*baja),boca=(.12*baja,-.4*baja,0,0),ceja=(.004+.014*baja,-9*baja),lean=(4,0,0),R_=K_(t,(0,P_((-.10,-.36,.26),(.5,-.8,.3),(.6,.3,-.6),'toma')),(m+.25,P_((-.20,-.10,-.02),(.0,-.4,-.9),(.8,.2,0),'toma'),.4)),L_=P_((.12,-.36,.30),(-.5,-.6,.6),(-.7,.2,-.2),'toma'))
        coge_tij(tj,o['t'],-1,(50-90*baja,30,-72)); T_m,de,pal=o['t'].mano(1); hj.location=T_m+de*.09+pal*.03+V((-.02,0,.08)); hj.rotation_euler=(R(-15),0,R(-72+90))
        z=tem(t,1.); o['c'].pon(T,(-1.08,-1.13,0,72),ech=.55,cab=(26+z,0,z),cuello=(0,.34,-.42),oreja=1,tri=1,mira=(5,5),ojo=1.05,cola=(-.4,-.4),agita=.3); 
        for k,q in enumerate(L):
            s=-1 if k%2 else 1; u=(t*1.1+k*.27)%1; h=o['c']; w=h.root.matrix_world@h.cz if False else (Matrix.Translation(h.root.location)@Matrix.Rotation(h.root.rotation_euler.z,4,'Z')@Matrix.Scale(.8,4))@(h.cz+h.Mh@V((s*.17,-.26,.02))); q.location=w-V((0,0,.42*u*u+.02)); esc3(q,1.3,1.3,1.6)
        C(t,D,((.14,-3.1,1.14),(.14,-.8,1.02),24),((.10,-2.92,1.10),(.12,-.8,1.0),25),ap=6)
    return p
# ============ LA NOCHE QUE SUBIÓ ============
@toma('H2')
def f(i,D):
    o=careo(ism=False,abierta=False,lam=.5); o['O']['pta'].parent.location.z=.035; q=area((2.7,.12,.35),(1.2,.12,.1),75,.8,'#dfe8ff',.5); EX[0]=.85; bt=[vac('BtS',(2.25,.02,0)),vac('BtS',(2.25,.26,0))]; [caja('BtM',(0,0,.12),(.16,.12,.24),mat('NegB','#0a0a0c',.9),b_,.02) for b_ in bt]
    def p(t,T):
        for k,b_ in enumerate(bt): b_.location=(2.22,-.75+.62*su(min(1,max(0,t*1.1-.15*k)))+.22*k,.05*abs(sn(t*6+k*1.6))*(t<1.2))
        o['t'](T,(.62,-.72,0,66),sube=-.40,lean=(6,0,0),cab=(-4,0,26*ss(.3,.6,t)),mira=(8*ss(.2,.4,t),2),boca=(.12,-.4,0,0),ceja=(.018,-9),lid=(8,0,0),pies={-1:((-.12,-.22,0),0),1:((.13,.22,0),22)},R_=P_((-.15,-.34,.075),(.1,-.9,-.2),(0,.1,-1),'suelta'),L_=P_((.26,-.12,.02),(.1,-.5,-.8),(-1,0,0),'suelta')); pon_cad(o,T,(-.90,-1.24,0,96),ech=.8,cuello=(.0,.52,.12),oreja=.5*ss(.3,.6,t),cab=(12,0,8),mira=(4,0),ojo=1.05); C(t,D,((.12,-3.15,1.15),(.30,-.10,.86),23),((.20,-2.95,1.08),(.42,-.05,.82),24),foco=(.4,-.7,1.1),ap=7)
    return p
@toma('H3')
def f(i,D):
    o=careo(cad=False,lam=0); o['t'].p.root.location=(0,9,0); EX[0]=.85; area((.5,-.9,1.7),(1.3,-.1,1.4),16,.4,'#cfe0ff'); m=.72
    def p(t,T):
        abre_tij(o['tj'],24*ss(.1,.5,t)*(1-ss(m,m+.08,t))+3); pon_ism(o,t,T,(1.55,.12,0,-86),fz=-.02,R_=P_((-.12,-.52,.24),(.15,-.8,.5),(.6,-.5,.1),'toma'),tj=(16,22,0),cab=(6,0,0),mira=(0,0),ceja=(-.010,14),lid=(-14,4,0),boca=(0,-.5,0,0)); C(t,D,((.02,-.20,1.42),(1.4,-.02,1.62),30),((.16,-.18,1.44),(1.4,-.02,1.64),32),foco=V(o['tj'].location)+V((0,0,.2)),ap=4.,golpe=.006*pul(t,m,m+.12,.03))
    return p
@toma('H4')
def f(i,D):
    o=careo(lam=.5); a,b=fr('8c'); EX[0]=.80
    def p(t,T):
        q=bo('ismael',T,1.,-.3); pon_ism(o,t,T,(1.62-.10*ss(.2,.7,t),.12,0,-82),boca=q,cab=(4-3*q[0],0,3),mira=(-1,-4),ceja=(-.010,12-6*ss(a+1.,a+1.5,T)),lid=(-8,2,0),R_=K_(t,(0,TJ_ABAJO()),(.85,P_((-.48,-.30,.12),(-.1,-.8,.1),(.7,-.4,0),'toma'),.25),(1.10,TJ_ALTO(),.28)),tj=lz((0,176,0),(20,16,0),ss(.9,1.3,t))); solo(o)
        C(t,D,((.22,-.98,1.42),(1.50,.15,1.62),30),((.32,-.90,1.42),(1.50,.15,1.66),33),foco=(1.45,.1,1.7),ap=4.5)
    return p
@toma('H5')
def f(i,D):
    o=careo(lam=.5); a,b=fr('8d'); EX[0]=.85; ojos_luz((.6,-.95,1.9),3)
    def p(t,T):
        q=bo('teo',T,1.15,-.5); k=ss(-.05+a-XT['H5'][0]/24,.22+a-XT['H5'][0]/24,t); pon_ism(o,t,T,R_=TJ_ALTO(),tj=(20,16,0),cab=(4,0,0)); o['t'](T,TEO0,lean=(6*k-3*(1-k),0,0),boca=(q[0],q[1],q[2],0),cab=(-8-4*q[0],0,2+3*sn(t*8)*(t<.9)),mira=(0,8),ceja=(.002,9),lid=(0,2,0),R_=K_(t,(0,CAE(-1)),(.02,ABRE(-1),.2)),L_=K_(t,(0,CAE(1)),(.02,ABRE(1),.2)),pies={-1:((-.15,-.05,0),0),1:((.15,.05,0),0)}); pon_cad(o,T,enoj=.2,cab=(12,0,2),mira=(0,-3)); C(t,D,((1.62,-1.76,1.12),(.36,-.44,1.42),23),((1.48,-1.62,1.10),(.38,-.43,1.45),24.5),foco=(.62,-.4,1.4),ap=5,golpe=.004*pul(t,.05,.5,.05))
    return p
@toma('H7')
def f(i,D):
    o=careo(lam=.5); EX[0]=.85; tj=o['tj']; m=.42
    def p(t,T):
        pon_ism(o,t,T,tem_=1,tj='no',R_=P_((-.24,-.24,.06),(-.1,-.7,-.5),(.5,-.2,-.8),'abierta'),cab=(0,0,0)); o['t'](T,TEO0); pon_cad(o,T); q=t-m; z=1.15-4.6*max(0,t-.02)**2*1.05
        if z<.06 or t>m+.08: b_=max(0,t-.50); z=.045+max(0,.16*sn(min(1,b_/.30)*math.pi) if b_<.30 else .05*max(0,sn(min(1,(b_-.30)/.18)*math.pi)))
        k=ss(.45,.95,t); tj.location=(1.12,-.62,z); tj.rotation_euler=(R(90*k+0),R(178+60*k*0),R(40+70*k)); abre_tij(tj,7+14*k); C(t,D,((.42,-1.62,.20),(1.14,-.22,.34),27),((.48,-1.50,.17),(1.14,-.24,.26),29),foco=(1.05,-.45,.15),ap=4,golpe=.010*pul(t,.49,.60,.03))
    return p
@toma('I1')
def f(i,D):
    o=careo(lam=.35); o['tj'].location=(1.0,-.60,.03); o['tj'].rotation_euler=(R(90),0,R(110)); a,b=fr('9a'); EX[0]=.75; ojos_luz((.75,-.25,1.45),3); area((.6,-.7,1.9),(1.5,.1,1.6),5,.5,'#bcd0ff'); L=lagrima(1)
    def p(t,T):
        q=bo('ismael',T,1.05,-.55); k=ss(.1,.8,t); pon_ism(o,t,T,tem_=1,tj='no',R_=P_((-.24,-.24,.06),(-.1,-.7,-.5),(.5,-.2,-.8),'abierta'),sube=-.10*k,lean=(8*k,0,0),cab=(-4+tem(t,.6),0,2),mira=(kf(T,(0,-6),(a+.7,-2,.2)),kf(T,(0,4),(a+.6,-8,.2),(a+1.5,-2,.2))),lid=(6,-3,0),ceja=(.018,-14),boca=(max(q[0],.05+.03*abs(tem(t))),-.6,q[2],0),fz=.30); solo(o)
        s=o['i'].p; u=ss(a+1.0,a+2.4,T); w=s.h.matrix_world@V((-.055,s.sup(-.055,-.05)-.012,-.035-.10*u)); bpy.context.view_layer.update(); w=s.h.matrix_world@V((-.055,s.sup(-.055,-.05-.09*u)-.008,-.045-.09*u)); L[0].location=w if T>a+.9 else (0,0,-9); esc3(L[0],.8,.8,1.2)
        C(t,D,((.62,-.46,1.42),(1.42,.22,1.60),29),((.76,-.36,1.44),(1.42,.21,1.58),34),foco=(1.36,.05,1.6),ap=3.2,golpe=.001)
    return p
@toma('I2')
def f(i,D):
    o=careo(lam=.5); o['tj'].location=(1.0,-.60,.03); o['tj'].rotation_euler=(R(90),0,R(110)); EX[0]=.75
    def p(t,T): pon_ism(o,t,T,tem_=1,tj='no',R_=CAE(-1)); o['t'](T,TEO0,cab=(-4,0,4),mira=(0,6),lid=(16,-4,0),ceja=(.022,-6),boca=(.22,-.2,.3,0),par=0,parpadea=0); pon_cad(o,T,tri=.7,cab=(16,0,0)); C(t,D,((1.46,-1.00,1.40),(.66,-.32,1.44),32),((1.36,-.92,1.40),(.66,-.32,1.45),35),foco=(.72,-.42,1.45),ap=2.8)
    return p
# ============ EL DÍA QUE NACÍ ============
def cunita(p=None):
    c=vac('Cuna',(0,0,0),p); m=MAD('MadCu','#d8c4a0'); L_('CuB',m,[((0,0,.42),(.62,1.06,.05)),((0,0,.86),(.0,.0,.0))]+[((s*.30,0,.90),(.045,1.10,.045)) for s in(-1,1)]+[((0,t*.53,.90),(.62,.045,.045)) for t in(-1,1)]+[((s*.30,t*.53,.48),(.05,.05,.96)) for s in(-1,1) for t in(-1,1)],.006,c); L_('CuV',m,[((s*.30,-.45+.10*k,.66),(.018,.018,.46)) for s in(-1,1) for k in range(10)]+[((-.24+.096*k,t*.53,.66),(.018,.018,.46)) for t in(-1,1) for k in range(6)],0,c)
    L_('CuC',tela_('Colchon','#e8e2d2'),[((0,0,.49),(.54,.98,.10))],.03,c); pi=mat('PielBeb','#c98a62',.5); ma=tela_('MantaB','#e9d6a6','#8fb3b0',40); esfera('BebM',(0,-.08,.60),(.13,.24,.10),ma,c); esfera('BebC',(0,.22,.62),(.090,.092,.085),pi,c); toro('BebG',(0,.20,.62),.082,.022,ma,c,(R(72),0,0)); ne=mat('PestB','#1a0f0c',.6)
    for s in(-1,1): tubo('BebO',[(s*.034+.018*q,.222-.012,.700+.004*q*q) for q in(-1,0,1)],.0028,ne,c,nr=8,nu=5)
    esfera('BebN',(0,.205,.706),(.010,.010,.010),pi,c); tubo('BebR',[(-.018,.165,.697),(0,.160,.698),(.018,.165,.697)],.003,mat('LabB','#a65a4c',.5),c,nr=8,nu=5)
    return c
def nacimiento(e=.62):
    O=cuarto(cuna=True); c=cunita(); c.location=(-.25,.35,0); noche('#5b2a2e','#160a14',1.); luna((10,120,46),7.,'#ffb08a'); area((.45,2.5,2.3),(-.2,-.4,.4),70,1.0,'#ff9a78',1.1); area((-1.2,-2.6,2.2),(-.2,.3,.8),18,1.5,'#ffb48a'); L_('Alf',tela_('AlfN','#7a3b34','#d9b36a',15),[((-.2,.1,.008),(2.2,2.0,.016))],.004); b=B_('cadejo',e); EX[0]=.85; return {'O':O,'c':b,'cuna':c}
def cinta(n=14): return Tubo('Cinta',humo('HumCi','#7a80ff','#d6dcff',1.2,False),None,40,10)
@toma('I3')
def f(i,D):
    o=nacimiento(); g=cinta(); a,b=fr('9b'); s=a+1.7
    def p(t,T):
        k=ss(s-.3,s+.5,T); r=.010*sn(t*2.4); o['c'].pon(T,(.78,1.02,0,-52),cab=(22+4*r*50,8,10),cuello=(0,.05,.21+.08*(1-k)+r),par=1-k,tri=.45,oreja=.35,mira=(-3,-8),ojo=1.0,cola=(.2,.1),baja=.06); w=.03*sn(t*2); g.pon([(-.25,.0,.62),(-.02,-.12,.56),(.14,-.30+w,.20),(.36,-.22,.035),(.62,.10+w,.03),(.80,.50,.10)],[.012,.016,.024,.034,.040,.05])
        C(t,D,((-.95,-2.30,1.78),(.06,.45,.78),26),((-.62,-1.62,1.80),(.03,.42,.80),31),foco=(-.2,.3,.8),ap=5)
    return p
@toma('I4')
def f(i,D):
    o=nacimiento(); n=ismael(guantes=False); D_=D
    for m,cx in(('Canas','#1a1412'),('BarbaI','#241a16')):
        q=bpy.data.materials.get(m); q.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=lin(cx)
    g=Act(n,'ismael',0); O=o['O']; O['pta'].rotation_euler=(0,0,R(-168)); area((3.4,.1,1.9),(1.2,.1,1.3),40,.8,'#ffb48a'); area((.4,-1.6,1.8),(1.3,-.1,1.6),9,.5,'#ff8f6a')
    def p(t,T): q=bo('ismael',T,.0); g(T,(1.30,.02,0,-72),cab=(6,0,tem(t,.7)),mira=(-3,-8),lid=(14,0,0),ceja=(.020,-12),boca=(.18,-.6,.1,0),R_=P_((-.10,-.26,.36),(.5,-.2,.9),(.1,1,.2),'suelta'),L_=CAE(1),parpadea=0); o['c'].pon(T,(.0,3.,0,0)); esc(o['c'].root); C(t,D,((.15,-1.15,1.42),(1.28,.0,1.66),36),((.32,-.98,1.44),(1.26,.0,1.68),42),foco=(1.2,-.05,1.7),ap=3.2)
    return p
@toma('I5')
def f(i,D):
    o=nacimiento(); g=cinta(); a,b=fr('9d'); m=pa('corté',a)-XT['I5'][0]/24+.12; tj=tijeras(None,.62,22); em=[]; Ch=chispas(26,'#cfd8ff',(.004,.012)); fl=punto((.36,-.42,.30),0,'#eaf0ff',.2)
    def p(t,T):
        k=ss(m-.05,m+.03,t); abre_tij(tj,26-24*k); cx=V((.36,-.22,.055)); tj.location=cx+V((.02,-.235,.13)); tj.rotation_euler=(R(-62),0,R(4)); w=.012*sn(t*3); sep=.10*ss(m+.02,m+.16,t); g.pon([(-.25,.0,.62),(-.02,-.12,.56),(.14,-.30+w,.20),(.30-sep,-.24,.035),(.34-sep,-.225,.035),(.345-sep,-.223,.035)] if t>m+.02 else [(-.25,.0,.62),(-.02,-.12,.56),(.14,-.30+w,.20),(.36,-.22,.045),(.62,.10+w,.03),(.80,.50,.10)],[.012,.016,.024,.034,.034,.034] if t>m+.02 else [.012,.016,.024,.034,.040,.05])
        o['c'].pon(T,(.93,.88,0,-46),cab=(20,0,8),cuello=(0,.05,-.10),tri=1,ojo=1.1,oreja=.9*k,boca=.6*k,mira=(-4,-10)); vuela(Ch,t-m-.02,cx,2.2,1.,.6); fl.data.energy=60*pul(t,m,m+.04,.02,.18); C(t,D,((-.02,-1.42,.46),(.36,.05,.32),29),((.06,-1.22,.40),(.37,.02,.34),33),foco=cx,ap=4,golpe=.012*pul(t,m,m+.14,.02)); EX[0]=.85+2.*pul(t,m,m+.03,.02,.12)
    return p
# ============ FINAL ============
def sombra_pared(y=1.885):
    """cabeza enorme del Cadejo en la pared: silueta negra con orilla de humo y dos ojos"""
    v=[(-.95,-1.5),(-1.05,-.6),(-.98,-.1),(-1.28,.05),(-.92,.18),(-1.25,.50),(-.82,.45),(-.98,.92),(-.62,.74),(-.66,1.55),(-.36,1.08),(-.18,.90),(0,.98),(.18,.90),(.36,1.08),(.66,1.55),(.62,.74),(.98,.92),(.82,.45),(1.25,.50),(.92,.18),(1.28,.05),(.98,-.1),(1.05,-.6),(.95,-1.5)]
    p=vac('SomP',(0,y,0)); g=G('SomPM'); g.fin('#010103',1.); P=[]
    cu=np.array(v); n=len(v); den=[]
    for i in range(n-1): den+= [tuple(cu[i]+(cu[i+1]-cu[i])*k/8) for k in range(8)]
    den.append(v[-1]); o=malla('SomPS',[(0,0,0)]+[(x,0,z) for x,z in den],[(0,k+1,k+2) for k in range(len(den)-1)],g.m,p,None,False); e=mat('OjoP','#ff9a0a',.4,em=0.); L=[]
    for s in(-1,1): q=vac('OjP',(s*.36,-.012,.22),p); q.rotation_euler=(0,R(s*14),0); L.append(q); malla('OjPM',[(.23*cs(a),0,.105*sn(a)*(1 if sn(a)<0 else .8)) for a in np.linspace(0,tau,32,False)],[tuple(range(32))],e,q,None,False); malla('OjPP',[(.035*cs(a),-.004,.095*sn(a)*.9) for a in np.linspace(0,tau,24,False)],[tuple(range(24))],g.m,q,None,False)
    d0=np.array([(0,0,0)]+[(x,0,z) for x,z in den])
    def f(t,abre,e_=3.):
        w=d0.copy(); k=np.arange(len(w)); a=np.arctan2(w[:,2],w[:,0]); r=1+.030*np.sin(t*2.3+a*9)+.022*np.sin(t*3.7-a*17); r[0]=1; w[:,0]*=r; w[:,2]*=r; o.data.vertices.foreach_set('co',w.ravel()); o.data.update(); emi=e.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; emi.default_value=e_*min(1,abre*2); [setattr(q,'scale',(1,1,max(.01,abre))) for q in L]
    return p,f
@toma('J1')
def f(i,D):
    o=careo(lam=.5); o['tj'].location=(1.25,-.95,.03); o['tj'].rotation_euler=(R(90),0,R(110)); ch=charco('ChJ','#5560ff',1.1); EX[0]=.85
    def p(t,T):
        k=ss(.25,1.35,t); pon_ism(o,t,T,(1.62,.16,0,-82),tem_=1,tj='no',R_=CAE(-1),cab=(6,0,0),mira=(0,-10),ceja=(.016,-10),lid=(8,0,0)); o['t'](T,(.78,-.42,0,30),cab=(14,0,-20),mira=(-4,-16),boca=(.12,.2,0,0),ceja=(.016,-6)); pon_cad(o,T,(-1.00+.12*k,-1.08+.10*k,0,97),sale=max(.02,1-k),cab=(12,0,0),tri=.6,par=.9*k,agita=.6); esc(o['c'].root,k>.97)
        ch.location=(lz((-.9,),(.36,),k)[0],lz((-.86,),(-.52,),k)[0],.019); ch.scale=(.30+.55*k,.25+.28*k,1); ch.hide_render=k<.05; C(t,D,((.80,-3.1,1.35),(.10,-.5,.92),23),((.80,-2.9,1.25),(.34,-.5,.76),25),ap=7)
    return p
@toma('J2')
def f(i,D):
    o=careo(ism=False,cad=False,lam=.6); g=o['t'].p; mc=cicatriz(g,1); EX[0]=.75; som=malla('Tira',np.zeros((44,3)),rejilla(2,22,False),mat('CintaM','#010206',1.),None,None,False); D_mat=bpy.data.materials['CintaM'].node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level']; D_mat.default_value=0; so2=malla('Tir2',np.zeros((44,3)),rejilla(2,22,False),mat('RibeM','#5560ff',.5,em=2.2),None,None,False); fl=mat('Costura','#ffb84a',.4,em=0); co=tubo('CostT',[(0,0,0),(0,.01,0)],.004,fl); m=.42; pl=punto((0,0,0),0,'#ffb04a',.03); area((-.2,-2.2,.5),(.5,-.3,.05),7,.4,'#ffcf9a'); co.hide_render=True
    def p(t,T):
        o['t'](T,(.55,-.40,0,150)); z=g.pier[1][1]; bpy.context.view_layer.update(); h=z.matrix_world@V((0,.075,.004)); d=(z.matrix_world.to_3x3()@V((0,1,0))).normalized(); s=V((d.y,-d.x,0)); k=ss(0,m,t); q=.16*(1-k)-.035; v=[]
        for j in range(22):
            u=j/21; w=.050+.16*u**1.3; c=h-s*.028+d*(q+u*1.1)+s*(.03*sn(u*5+t*2)*u); v+=[c-s*w+V((0,0,.018)),c+s*w+V((0,0,.018))]
        A_=np.array([tuple(x) for x in v]); som.data.vertices.foreach_set('co',A_.ravel()); som.data.update(); B2=A_.copy(); cc=(A_[0::2]+A_[1::2])/2; hw=np.repeat(cc,2,0); B2=hw+(A_-hw)*(1+.007/np.maximum(.02,np.linalg.norm(A_-hw,axis=1)))[:,None]; B2[:,2]-=.003; so2.data.vertices.foreach_set('co',B2.ravel()); so2.data.update(); e=pul(t,m,m+.2,.05,.6); co.data; co.location=h+V((0,0,.022)); emi=fl.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; emi.default_value=12*e; mc.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=lin('#ffae3a'); mc.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=1+9*ss(m-.2,m,t); pl.location=h+V((0,0,.09))+d*.06; pl.data.energy=1.6*e+.1
        C(t,D,(h+d*.62+s*.34+V((0,0,.20)),h+V((0,0,.05)),42),(h+d*.52+s*.28+V((0,0,.17)),h+V((0,0,.05)),46),foco=h+V((0,0,.05)),ap=3.2,mano=.002)
    return p
def pared(som=True,ism=True):
    o=careo(cad=False,ism=ism,tij=False,lam=.0,som=False); b=B_('cadejo',1.25); b.root.scale=(1.25,.012,1.25); b.oc.hide_render=True; b.c=dict(b.c,ore=(.60,.135,30)); f_=lambda t,sale=1.,ojos=1.,**k:b.pon(t,(-.30,1.872,0,0),sale=sale,par=1-ojos,luz=1.25,agita=1.,viento=(-.5,.0,.2),cuello=(.06,0,-.36),oreja=.0,**k); s=b; area((.3,-2.6,.5),(.2,1.5,1.4),16,.5,'#ffb06a'); EX[0]=.8; o['s']=s; o['fs']=f_; return o
@toma('J3')
def f(i,D):
    o=pared(); 
    def p(t,T):
        k=su(min(1,t/.8)); o['fs'](t,max(.05,k),ss(.72,1.0,t),cab=(4,-6,8)); pon_ism(o,t,T,(1.42,.10,0,-120),tem_=1,cab=(-8,0,-10),lean=(-8,0,0),mira=(-6,10),lid=(14,0,0),ceja=(.02,-12),boca=(.3,-.6,0,0)); o['t'](T,(.52,-.75,0,0),cab=(2,0,0),mira=(0,0),boca=(0,.05,0,0),ceja=(.004,0),par=0,parpadea=0); C(t,D,((.20,-3.05,1.45),(.14,.8,1.26),23),((.20,-2.85,1.45),(.14,.8,1.34),25),ap=8)
    return p
@toma('J6')
def f(i,D):
    o=pared(); a,b=fr('10e'); l=ojos_luz((.75,-.5,1.9),7,'#ff9a2a')
    def p(t,T): q=bo('ismael',T,.85,-.6); o['fs'](t); pon_ism(o,t,T,(1.40,-.30,0,-70),tem_=1,cab=(-7+tem(t,.7),0,-6),lean=(-5,0,0),mira=(kf(T,(0,-6),(a-.3,-3,.2)),kf(T,(0,10),(a-.3,5,.2))),lid=(14,-2,0),ceja=(.020,-14),boca=(max(.05+.04*abs(tem(t)),q[0]),-.65,q[2],0)); o['t'](T,(0,9,0,0)); l.data.energy=6+1.5*sn(t*3); C(t,D,((.42,-1.35,1.40),(1.38,-.32,1.68),40),((.62,-1.18,1.42),(1.37,-.32,1.70),46),foco=(1.28,-.38,1.7),ap=3.,golpe=.001)
    return p
@toma('J7')
def f(i,D):
    o=pared(ism=False); ir=bpy.data.materials.get('IrisTeo'); e=ir.node_tree.nodes['Principled BSDF']; e.inputs['Emission Color'].default_value=lin('#ff9a0a')
    def p(t,T):
        k=ss(.7,1.1,t); o['fs'](t,1.,1.,cab=(4,-6,8),mira=(1,-1)); e.inputs['Emission Strength'].default_value=1.1*k; o['t'](T,(.52,-.75,0,0),cab=(9-6*ss(.2,.9,t),4*ss(.9,1.6,t),0),mira=(0,5+0*t),lid=(-6,3,0),ceja=(-.004,5*k),boca=(0,.10+.35*ss(1.1,1.7,t),0,.25*k),parpadea=0,par=1-ss(.25,.5,t)); C(t,D,((.20,-3.0,1.42),(.16,.8,1.40),28),((.20,-2.65,1.42),(.18,.8,1.44),31),foco=(.5,-.9,1.4),ap=6)
    return p
