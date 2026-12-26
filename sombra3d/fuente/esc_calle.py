# ============ CALLE DE DÍA ============
Zs=K.ZC+.055
class Gente:
    """compañeros que solo caminan o miran"""
def calle_dia(quien=(),tr=True): calle_sl(RAP,trafico=tr); EX[0]=.05; o={}; area((3.,-9.5,3.5),(4.6,-3,1.2),260,3,'#fff0da'); return o
def coma(n,suelo=Zs): return Act(companero(n),'comp%d'%n,suelo)
@toma('B1')
def f(i,D):
    calle_dia()
    def p(t,T): C(t,D,((4.9,-13.,9.2),(5.2,40,9.8),27),((4.9,-10.5,3.6),(5.2,30,5.6),29),ap=16,mano=.004)
    return p
XV=4.55
@toma('B2')
def f(i,D):
    calle_dia(); v=Act(vera(),'vera',Zs); a=coma(1); b=coma(4); gl=[]
    for k,(x,c) in enumerate(((-.0,'#ffc23c'),(.16,'#e8564c'))): gl.append((x,texto('Num','15'[k],(0,0,0),.52,mat('GloN'+c,c,.25,coat=.8),None,.045)))
    def p(t,T):
        v(T,(XV,-3.2,Zs,0),cab=(-3,4*sn(t*4),0),mira=(0,4),boca=(.4,1,0,0),ceja=(.014,-5),R_=P_((-.22,-.30,.50),(-.1,-.2,1),(.3,-1,0),'puno'),L_=P_((.26,-.26,.34+.05*sn(t*9)),(.2,-.3,1),(-.3,-1,.1),'abierta')); T_m,de,pal=v.mano(-1)
        for k,(x,q) in enumerate(gl): q.location=T_m+V((-.30+.30*k,.10,.62+.02*sn(t*3+k))); q.rotation_euler=(R(90),R(6*sn(t*2+k)),R(6*sn(t*1.7)))
        a(T,(XV-1.05,-2.3,Zs,22),cab=(0,0,10),boca=(.3,1,0,0),R_=P_((-.135-.03*sn(t*18),-.33,.30),(.1,-.7,.7),(1,0,0),'abierta'),L_=P_((.135+.03*sn(t*18),-.33,.30),(-.1,-.7,.7),(-1,0,0),'abierta')); b(T,(XV+1.1,-2.2,Zs,-22),cab=(0,0,-10),boca=(.3,1,0,0),R_=ALTO(-1),L_=ALTO(1)); C(t,D,((XV-.2,-8.6,.95),(XV,-2.6,1.35),36),((XV-.1,-7.9,1.0),(XV,-2.6,1.32),38),foco=(XV,-3.2,1.2),ap=5)
    return p
def cuerda_ojos(ch): 
    m=mat('OjCh','#4dffe4',.4,em=2.4); L=[]
    for s in(-1,1): q=vac('OCh',(0,0,0)); malla('OChM',[(.13*cs(a),.075*sn(a),0) for a in np.linspace(0,tau,28,False)],[tuple(range(28))],m,q,None,False); malla('OChP',[(.040*cs(a),.052*sn(a),.004) for a in np.linspace(0,tau,20,False)],[tuple(range(20))],mat('PupB','#050206',.2,coat=1),q,None,False); L.append((s,q))
    return L
@toma('B3')
def f(i,D):
    calle_dia(tr=False); v=Act(vera(),'vera',Zs); ch=charco('ChV','#1fd9bd',1.1); oj=cuerda_ojos(ch)
    def p(t,T):
        k=ss(0,.6,t); v(T,(XV,-3.2,Zs,0),cab=(20,0,0),mira=(0,-16),boca=(.3,.2,.3,0),ceja=(.016,-6)); ch.location=(XV+.15,-4.05,Zs+.030); ch.scale=(.25+.55*k,.30+.55*k,1); ab=ss(.45,.75,t)*(1-pul(t,.85,.90,.04)); 
        for s,q in oj: q.location=(XV+.15+s*.21,-4.10,Zs+.036); q.scale=(1,max(.03,ab),1); [setattr(z,'hide_render',k<.75) for z in q.children]
        C(t,D,((XV+.35,-6.1,2.0),(XV+.10,-3.95,.05),30),((XV+.30,-5.7,1.6),(XV+.10,-3.95,.05),33),foco=(XV,-4.0,0),ap=5)
    return p
@toma('B4','B5')
def f(i,D):
    calle_dia(tr=False); v=Act(vera(),'vera',Zs); b=B_('venado',.95); ch=charco('ChV','#1fd9bd',1.1); Ch=chispas(26,'#4dffe4',(.008,.020))
    def p(t,T):
        k=ss(.05,.85,t) if i=='B4' else 1.; ch.location=(XV+(1.05 if i=='B4' else 1.45),-2.35 if i=='B4' else -2.75,Zs+.03); ch.scale=(.85,.95,1); b.pon(T,(XV+1.15,-2.1,Zs,-32),sale=max(.02,k+.04*sn(k*9)*(1-k)),cab=(8,0,-14),mira=(-6,-5),luz=.6)
        if i=='B4':
            v(T,(XV-.35,-3.0,Zs,28),lean=(-7*k,0,0),cab=(-8*k,0,18),mira=(8,10*k),boca=(.45,.4,.3,0),ceja=(.018,-6),R_=P_((-.24,-.26,.36),(-.1,-.5,1),(.3,-1,0),'abierta'),L_=P_((.24,-.26,.36),(.1,-.5,1),(-.3,-1,0),'abierta')); vuela(Ch,t-.1,(XV+1.1,-2.3,.6),2.6,1.,.9); C(t,D,((XV+.35,-7.4,.55),(XV+.35,-2.6,.85),31),((XV+.35,-7.0,.65),(XV+.40,-2.6,1.45),31),ap=6,golpe=.006*(1-ss(.5,1.,t)))
        else:
            b.pon(T,(XV+1.35,-2.75,Zs,-78),cab=(22,0,-4),cuello=(0,-.10,-.62),mira=(-4,-4),luz=.6,tri=.3); v(T,(XV-.62,-2.95,Zs,72),cab=(-4,0,6),mira=(4,4),boca=(.2,1,0,0),ceja=(.012,-4),L_=P_((.02,-.46,.42),(.0,-1,.3),(0,-.3,-1),'abierta'),R_=P_((-.16,-.40,.36),(.1,-1,.25),(0,-.3,-1),'abierta')); esc(Ch[0][0]); C(t,D,((XV+.12,-6.9,1.20),(XV+.12,-2.85,1.36),35),((XV+.10,-6.5,1.20),(XV+.10,-2.85,1.36),36),foco=(XV,-3,1.3),ap=4)
    return p
@toma('B6')
def f(i,D):
    calle_dia(); L=[(coma(1),-.25,5.9,0),(coma(2),.36,2.3,1),(coma(5),.98,6.0,2)]; B=[B_('perro',.72,n='perro'),B_('garza',.95),B_('jaguar',.62,n='jag2')]; of=[(-.62,.35),(.50,.75),(-.50,.75)]
    def p(t,T):
        for (g,x,y,s),b,(dx,dy) in zip(L,B,of):
            w,sb,la,ph=camina(t+s*.4,1.5,.15,.06); Y=-y+4.2-t*.75; g(T,(XV+x,Y,Zs,0),sube=sb,lean=(2,la,0),cab=(0,0,-14 if dx<0 else 14),mira=(-6 if dx<0 else 6,2),boca=(.12,1,0,0),pies=w,R_=P_((-.24,-.05-.09*cs(ph),-.04),(0,-.3,-1),(1,0,0),'suelta'),L_=P_((.24,-.05+.09*cs(ph),-.04),(0,-.3,-1),(-1,0,0),'suelta'))
            q=t*1.5*math.pi+s; e=b.e; P_ie={(sd,k):(sd*.22,(-.50 if k==0 else .74)*(1 if 1 else 1)-.16*cs(q+(0 if (sd>0)==(k==0) else math.pi)),max(0,.12*sn(q+(0 if (sd>0)==(k==0) else math.pi)))) for sd in(-1,1) for k in(0,1)}; b.pon(T,(XV+x+dx,Y+dy,Zs,0),pies=P_ie,cab=(10,0,18 if dx<0 else -18),mira=(6 if dx<0 else -6,2),luz=.6,lomo=.02*sn(q*2))
        C(t,D,((XV+.2,-6.9,1.0),(XV+.22,-1.,1.38),31),((XV+.2,-6.9,1.0),(XV+.22,-1.,1.38),32),ap=7)
    return p
@toma('B7')
def f(i,D):
    calle_dia(); v=Act(vera(),'vera',Zs); b=B_('venado',1.)
    def p(t,T): b.pon(T,(XV+1.0,-1.7,Zs,-14),cab=(8+4*sn(t*3),0,-10),mira=(-3,-3),luz=.6); v(T,(XV-.25,-3.1,Zs,6),cab=(-4,-5,4),mira=(0,2),boca=(.25,1,0,.2),ceja=(.010,-3),R_=P_((-.27,-.02,.02),(.8,-.3,-.5),(.4,.3,-.9),'puno',(-1,.6,.2)),L_=P_((.30,-.12,.50),(.4,-.2,.9),(-.3,-.6,.2),'abierta')); C(t,D,((XV-.3,-7.6,.80),(XV+.38,-2.6,1.52),35),((XV-.2,-7.0,.75),(XV+.38,-2.6,1.55),36),foco=(XV,-3,1.3),ap=5)
    return p
@toma('B8')
def f(i,D):
    calle_dia(); v=Act(bruno(),'bruno',Zs); b=B_('jaguar',1.05); 
    def p(t,T):
        r=pul(t,.35,.95,.12); b.pon(T,(XV+.95,-2.0,Zs,-10),cab=(6-10*r,0,-6),boca=.15+.85*r,enoj=.7,mira=(0,-2),luz=.75,cola=(.4*sn(t*3),.9),lomo=.03); v(T,(XV-.35,-3.2,Zs,8),cab=(-8,0,0),mira=(0,-4),lid=(-14,2,0),boca=(.05,.7,0,.5),ceja=(.0,9),ceja2=.012,R_=P_((-.02,-.20,.265),(.95,-.2,.1),(0,1,.1),'suelta',(-1,.1,-.5)),L_=P_((.04,-.275,.165),(-.95,-.1,.1),(0,1,.1),'suelta',(1,.1,-.5))); C(t,D,((XV-.2,-7.3,.62),(XV+.32,-2.8,1.18),34),((XV-.05,-6.5,.60),(XV+.34,-2.8,1.16),35),foco=(XV,-3,1.1),ap=5,golpe=.010*r)
    return p
@toma('B9','B10')
def f(i,D):
    calle_dia(); v=T_(Zs); L=[(coma(1),-1.35,-.4),(coma(2),1.45,-.2)]; B=[B_('perro',.7,n='perro'),B_('garza',.9)]
    def p(t,T):
        for (g,x,y),b in zip(L,B): g(T,(XV+x,y,Zs,-x*14),cab=(0,0,-x*6),mira=(-x*6,-2)); b.pon(T,(XV+x*1.45,y+.9,Zs,-x*16),cab=(10,0,-x*8),mira=(-x*4,-3),luz=.6)
        h=ss(.1,.4,t) if i=='B9' else 1; q=dict(cab=(22*h,0,0),mira=(0,-16*h),boca=(0,-.35,0,0),ceja=(.012,-9),R_=ABRE(-1) if 0 else CAE(-1),L_=CAE(1)) if i=='B9' else dict(cab=(4+6*ss(.5,.9,t),0,-3),mira=(0,-2-8*ss(.5,.8,t)),boca=(0,-.7,0,.15),ceja=(.016,-13),lid=(6,-2,0)); v(T,(XV,-3.3,Zs,0),**q)
        if i=='B9': C(t,D,((XV+.1,-6.6,2.35),(XV,-3.0,.55),31),((XV+.1,-6.3,2.25),(XV,-3.0,.60),32),foco=(XV,-3.3,.9),ap=5)
        else: C(t,D,((XV+.05,-5.35,1.25),(XV,-3.2,1.33),42),((XV+.03,-4.95,1.27),(XV,-3.2,1.36),45),foco=(XV,-3.45,1.4),ap=3.2)
    return p
# ============ COLEGIO ============
def cole(): colegio(RAP); EX[0]=.40; return {}
LIB=['#c0392b','#2f6f9a','#d9a02c']
def libro(k,e=1.): o=vac('Lib'); caja('LibT',(0,0,0),(.16*e,.035,.22*e),mat('Lib%d'%k,LIB[k%3],.6),o,.005); caja('LibH',(.004,0,0),(.158*e,.027,.208*e),mat('LibHo','#f1ead8',.9),o,.001); return o
@toma('C1')
def f(i,D):
    cole(); g=T_(0); L=[(coma(0),-1.35,2.6,62),(coma(3),-1.38,4.1,70),(coma(2),1.10,3.1,-62),(coma(4),1.12,4.9,-74)]; bk=[libro(k) for k in range(2)]
    def p(t,T):
        for k,(q,x,y,rz) in enumerate(L): q(T,(x,y,0,rz),cab=(4,0,(-24 if x<0 else 24)*(1 if 1 else 0)),mira=(-8 if x<0 else 8,0),boca=(.06,.7,0,.3),ceja=(-.002,6),R_=P_((-.04,-.30,.46),(.5,.2,.9),(.3,1,0),'suelta') if k%2==0 else CAE(-1))
        w,sb,la,ph=camina(t,1.35,.15,.05); g(T,(-.10,3.6-t*.8,0,0),sube=sb,lean=(7,la,0),cab=(12,0,-2+4*sn(t*3)),mira=(6*sn(t*4),-6),boca=(0,-.45,0,.1),ceja=(.010,-9),lid=(8,0,0),pies=w,R_=P_((-.09,-.29,.10),(.9,-.2,.2),(.1,1,.0),'suelta'),L_=P_((.12,-.30,.17),(-.9,-.2,.2),(-.1,1,0),'suelta'))
        M=g.p.M
        for k,b in enumerate(bk): b.location=M@V((.01+.01*k,-.205-.036*k,.20)); b.rotation_euler=(R(7),R(4-9*k),0)
        C(t,D,((-.12,-2.6,1.05),(-.10,3.2,1.28),31),((-.12,-1.6,1.10),(-.10,2.4,1.28),32),foco=(-.1,2.8,1.3),ap=5)
    return p
@toma('C2','C4')
def f(i,D):
    cole(); g=T_(0); b=Act(bruno(),'bruno',0); L=[(coma(0),-1.30,4.6,40),(coma(3),1.05,3.2,-40),(coma(4),.35,4.2,-10)]; j=B_('jaguar',.9) if i=='C4' else None; bk=libro(0); a0,b0=fr('3b' if i=='C2' else '3c')
    def p(t,T):
        q=bo('bruno',T,1.1,.35,.25)
        for k,(c_,x,y,rz) in enumerate(L): c_(T,(x,y,0,rz),cab=(-4+5*abs(sn(t*8+k)),0,0),boca=(.35+.3*abs(sn(t*8+k)),1,0,0) if t>1.5 or i=='C4' else (.1,.8,0,0),ceja=(.008,3))
        if i=='C2':
            k2=ss(fr('3b')[0]+1.3,fr('3b')[0]+1.6,T); b(T,(-.52,.55,0,18),lean=(4+6*k2,0,0),cab=(4+10*k2-4*q[0],0,14),mira=(8,-2-10*k2),boca=q,ceja=(.012,2),R_=K_(t,(0,ABRE(-1)),(1.35,P_((-.40,-.24,.30),(-.4,-.8,.3),(0,0,-1),'abierta'),.25)),L_=K_(t,(0,ABRE(1)),(1.35,P_((.12,-.46,.02),(.1,-.7,-.7),(-.4,0,-.8),'punta'),.25))); g(T,(.42,.35,0,-34),lean=(-4,0,0),cab=(6,0,-10),mira=(-8,-2),boca=(0,-.5,0,0),ceja=(.014,-10),R_=P_((-.09,-.29,.10),(.9,-.2,.2),(.1,1,.0),'suelta'),L_=P_((.12,-.30,.17),(-.9,-.2,.2),(-.1,1,0),'suelta')); bk.location=g.p.M@V((.01,-.205,.20)); bk.rotation_euler=(R(7),0,R(-34)); C(t,D,((-.02,-3.0,1.05),(-.02,.8,1.20),28),((-.02,-2.6,1.05),(-.02,.8,1.22),29),ap=5)
        else:
            j.pon(T,(-1.02,2.2,0,16),cab=(6,0,10),mira=(6,0),enoj=.6,boca=.2,luz=.8,cola=(.3*sn(t*3),.8)); esc(bk); g(T,(.62,.0,0,-150),cab=(4,0,0)); b(T,(-.28,.50,0,12),lean=(6,0,0),cab=(-6-4*q[0]+(10 if T<a0+.7 else 0)*0,4*sn(t*5),6),mira=(6,0),boca=q,ceja=(.004+.008*q[0],7),ceja2=.008,lid=(-8,2,0),R_=P_((-.27,-.02,.02),(.8,-.3,-.5),(.4,.3,-.9),'puno',(-1,.6,.2)),L_=K_(t,(0,P_((.30,-.30,.26),(.2,-.9,.2),(-.2,.2,-1),'abierta')),(a0-XT['C4'][0]/24+1.0,P_((.20,-.36,.34),(.3,-.9,.3),(-.3,0,-.9),'punta'),.2))); C(t,D,((.12,-2.05,1.05),(-.22,.6,1.36),34),((.05,-1.65,1.08),(-.24,.6,1.42),38),foco=(-.25,.35,1.4),ap=4)
    return p
@toma('C3')
def f(i,D):
    cole(); L=[(coma(k),x,y,rz) for k,x,y,rz in((0,-.75,1.2,14),(3,-.05,1.0,0),(2,.62,1.25,-14),(4,-.40,1.9,6),(5,.30,2.0,-6))]
    def p(t,T):
        for k,(c_,x,y,rz) in enumerate(L): h=abs(sn(t*9+k*1.3)); c_(T,(x,y,0,rz),lean=(-4+7*h,0,0),cab=(-10+10*h,5*sn(k*3),0),boca=(.55+.35*h,1,0,0),ceja=(.012,2),par=.55,parpadea=0,R_=P_((-.10,-.34,.32),(.4,-1,.2),(.3,.2,-.2),'punta') if k in(1,2) else CAE(-1)); 
        C(t,D,((.0,-1.5,1.12),(-.02,1.3,1.30),32),((.0,-1.3,1.12),(-.02,1.3,1.31),33),ap=6,golpe=.004)
    return p
@toma('C5')
def f(i,D):
    cole(); g=T_(0); j=B_('jaguar',.90); bk=[libro(k) for k in range(3)]; pa_=[malla('HojV',[(-.09,0,-.12),(.09,.01,-.12),(.09,0,.12),(-.09,.012,.12)],[(0,1,2,3)],mat('LibHo','#f1ead8',.9),None,None,False) for _ in range(7)]; r=random.Random(2); vv=[(V((r.uniform(.3,1.5),r.uniform(-.8,.4),r.uniform(1.2,2.6))),r.uniform(0,6),r.uniform(5,14)) for _ in range(10)]; m=.16
    def p(t,T):
        k=ss(m-.12,m+.06,t); j.pon(T,(-1.31,.89,0,58),cab=(10,0,10),enoj=.9,boca=.7,mira=(4,-4),luz=.8,pies={(1,0):(.24-.10*k,-.60-.42*k,.30+.50*sn(math.pi*min(1,k*.62)))},cola=(0,.9)); s=ss(m,m+.25,t); g(T,(.42+.14*s,.05,0,-48),lean=(-10*s,8*s,0),cab=(-8*s,10*s,8),mira=(-8,-4),boca=(.45*s,-.4,.2,0),ceja=(.018,-8),lid=(10*s,0,0),R_=K_(t,(0,P_((-.09,-.29,.10),(.9,-.2,.2),(.1,1,.0),'suelta')),(m-.05,ABRE(-1),.10)),L_=K_(t,(0,P_((.12,-.30,.17),(-.9,-.2,.2),(-.1,1,0),'suelta')),(m-.05,ABRE(1),.10)))
        q=max(0,t-m)
        for n,b in enumerate(bk+pa_):
            v,a,w=vv[n]; b.location=V((.24,-.18,1.02))+V((.03,-.30,.12))*min(1,q/.05)+v*q*.85-V((0,0,4.6*q*q*(1 if n<3 else .45))); b.rotation_euler=(a*(q>0)+w*q,w*q*.7,a+q*w*.5); 
            if n>=3: b.hide_render=q<=0
            elif q<=0: b.location=g.p.M@V((.01,-.205-.036*n,.20)); b.rotation_euler=(R(7),0,R(-48)); esc(b,n>0 and 0)
        C(t,D,((.05,-2.9,.95),(-.05,.3,1.10),27),((.05,-2.75,.95),(.0,.3,1.12),28),ap=6,golpe=.014*pul(t,m,m+.12,.03))
    return p
@toma('C6')
def f(i,D):
    cole(); g=T_(0); bk=[libro(k) for k in range(3)]; A=coma(1); B=coma(0); r=random.Random(4); ho=[malla('HojV',[(-.09,-.12,0),(.09,-.12,0),(.09,.12,0),(-.09,.12,0)],[(0,1,2,3)],mat('LibHo','#f1ead8',.9),None,None,False) for _ in range(5)]
    for k,h in enumerate(ho): h.location=(r.uniform(-.9,.9),r.uniform(-.7,.9),.006+.002*k); h.rotation_euler=(0,0,r.uniform(0,3))
    for b,(x,y,z) in zip(bk,((-.42,-.35,30),(.50,-.42,-20),(.10,-.72,75))): b.location=(x,y,.020); b.rotation_euler=(R(90),0,R(z))
    def p(t,T):
        for q,x,s in((A,-.95,0),(B,.95,1.5)): w,sb,la,ph=camina(t+s,1.6,.10,.05); q(T,(x,1.9-t*1.1+s*.2,0,0),sube=sb,lean=(0,la,0),pies=w,boca=(.2,1,0,0),mira=(0,4))
        g(T,(.02,.25,0,0),sube=-.40,lean=(20,0,0),cab=(-2-4*0,0,0),mira=(0,-10+16*ss(.25,.45,t)),boca=(0,-.7,0,.1),ceja=(.014,-12),lid=(6,-2,0),pies={-1:((-.12,-.20,0),0),1:((.13,.20,0),18)},R_=P_((-.27,-.44,-.10),(-.1,-.6,-.8),(.2,0,-1),'toma'),L_=P_((.29,-.38,-.10),(.1,-.6,-.8),(-.2,0,-1),'toma')); C(t,D,((.05,-2.75,.55),(.02,.2,.72),30),((.04,-2.5,.55),(.02,.2,.76),33),foco=(0,0,.9),ap=5)
    return p
