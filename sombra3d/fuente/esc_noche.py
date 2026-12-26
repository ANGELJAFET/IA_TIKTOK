# ============ NOCHE: PUENTE ============
def pisa(root,pies,ho):
    """ajusta la altura de cada pie al suelo"""
    M=Matrix.Rotation(R(root[3]),3,'Z'); r={}
    for s,q in pies.items(): p,g_=q[0],q[1:]; w=V(root[:3])+M@V(p); r[s]=((p[0],p[1],p[2]+ho(w.x,w.y)-root[2]),*g_)
    return r
def en(x,y,rz,ho,dz=0): return (x,y,ho(x,y)+dz,rz)
def pisa_b(b,root,ho,ech=0,mov=None):
    M=Matrix.Rotation(R(root[3]),3,'Z'); e=b.e; r={}
    for s in(-1,1):
        for q in(0,1):
            f=V((s*.24,-.50 if q==0 else .74,0))+V((s*.10,-.42 if q==0 else -.10,0))*ech
            if mov and (s,q) in mov: f=f+V(mov[(s,q)])
            w=V(root[:3])+M@(f*e); f.z+=(ho(w.x,w.y)-root[2])/e; r[(s,q)]=tuple(f)
    return r
def puente(): ho=bajo_puente(RAP); luz_puente(); EX[0]=.85; return ho
def piedra_asiento(x,y,ho): o=esfera('Asi',(x,y,ho(x,y)+.02),1,D.materials['RocaM'],nu=26,nv=18); [setattr(q,'co',q.co*(1+.16*MN.noise(q.co*1.6+V((21,0,0))))) for q in o.data.vertices]; o.scale=(.30,.24,.19); o['de']='mundo'; return o
def lagr_teo(g,L,T,sem=0,v=.55):
    bpy.context.view_layer.update(); p=g.p
    for k,q in enumerate(L):
        s=-1 if k%2 else 1; u=(T*v+k*.31+sem)%1; x=s*(.062+.006*u); z=-.045-.10*u; q.location=p.h.matrix_world@V((x,p.sup(x,z)-.004,z)); esc3(q,.75,.6,1.15)
def lagr_cad(b,L,T,v=.8):
    e=b.e; c=b.c; M=Matrix.Translation(b.root.location)@Matrix.Rotation(b.root.rotation_euler.z,4,'Z')@Matrix.Scale(e,4)
    for k,q in enumerate(L):
        s=-1 if k%2 else 1; u=(T*v+k*.27)%1; w=M@(b.cz+b.Mh@V((s*.19,-.27,.00))); q.location=w-V((0,0,.02+1.1*u*u)); k2=ss(0,.15,u); esc3(q,1.6*k2,1.6*k2,2.1*k2)
SENT_P={-1:((-.10,-.36,0),0),1:((.10,-.39,0),0)}
LLORA=lambda s:P_((s*.075,-.33,.12),(-s*.5,-.2,.9),(0,1,.1),'suelta')
@toma('E1','E2')
def f(i,D):
    ho=puente(); g=T_(ho,descalzo=True); x0,y0=-.15,.55; piedra_asiento(x0+.02,y0+.10,ho); L=lagrima(4,em=.45); luz=area((x0+1.3,y0-1.6,1.5),(x0,y0,.8),9 if i=='E2' else 12,.8,'#ffc890')
    def p(t,T):
        rt=en(x0,y0,14,ho); so=.012*sn(T*9)*(sn(T*2.1)>-.2); g(T,rt,sube=-.40+so,lean=(13,0,0),cab=(20-9*ss(.7,1.2,t)*(i=='E2')+so*150,0,4),mira=(0,-10),par=.35,boca=(.10+3*max(0,so),-.75,0,0),ceja=(.018,-14),ceja2=.004,lid=(12,-2,0),pies=pisa(rt,SENT_P,ho),R_=P_((-.10,-.36,.075),(.4,-.8,-.25),(.1,.1,-1),'suelta'),L_=P_((.11,-.37,.075),(-.4,-.8,-.25),(-.1,.1,-1),'suelta')); lagr_teo(g,L,T)
        if i=='E1': C(t,D,((1.45,-4.6,1.15),(.45,1.6,1.50),25),((1.15,-3.5,1.02),(.30,1.6,1.32),26),foco=(x0,y0,.8),ap=8)
        else: C(t,D,((.30,-1.05,.80),(x0+.01,y0,.92),34),((.24,-.85,.80),(x0+.01,y0,.92),37),foco=(x0,y0-.15,.9),ap=3)
    return p
@toma('E3')
def f(i,D):
    ho=puente(); g=T_(ho,descalzo=True); x0,y0=.42,-.10; piedra_asiento(x0+.02,y0+.10,ho); b=B_('cadejo',.95); L=lagrima(4,em=.45); area((x0+1.0,y0-1.5,1.4),(x0,y0,.8),7,.7,'#ffc890')
    def p(t,T):
        rt=en(x0,y0,20,ho); k=ss(.30,.55,t); g(T,rt,sube=-.40,lean=(8,0,0),cab=(14-10*k,0,4-34*k*0),mira=(-9*k,-8+8*k),boca=(.05+.15*k,-.6,0,0),ceja=(.018,-12),lid=(9-14*k,-2,0),parpadea=0,pies=pisa(rt,SENT_P,ho),R_=P_((-.10,-.36,.075),(.4,-.8,-.25),(.1,.1,-1),'suelta'),L_=P_((.11,-.37,.075),(-.4,-.8,-.25),(-.1,.1,-1),'suelta')); lagr_teo(g,L,T)
        r2=en(-1.05,3.0,10,ho); a=ss(.10,.30,t)*(1-pul(t,.52,.56,.05)); b.pon(T,r2,ech=.75,cab=(12,0,6),cuello=(.05,.05,-.10),mira=(4,-1),tri=1,oreja=.8,par=1-a,luz=.55,pies=pisa_b(b,r2,ho,.75)); C(t,D,((.42,-2.35,1.10),(-.18,1.4,1.02),27),((.36,-2.10,1.08),(-.24,1.4,1.02),29),foco=V((-.2,2.2,1.)) if t>.35 else (x0,y0,.9),ap=5)
    return p
@toma('E4')
def f(i,D):
    ho=puente(); b=B_('cadejo',.95); L=lagrima(6,'#ffc36a',2.4)
    def p(t,T):
        r2=en(-1.05,2.6,14,ho); so=.02*sn(T*8); b.pon(T,r2,ech=.75,cab=(14+so*120,6,6),cuello=(.05,.0,-.15+so),mira=(1,-3),tri=1.1,oreja=.9,boca=.0,par=parp(T,5,1.7)*.9+.12,pies=pisa_b(b,r2,ho,.75),luz=.9); lagr_cad(b,L,T,.9); C(t,D,((-.05,-.55,.86),(-.72,1.3,.98),33),((-.12,-.32,.88),(-.72,1.3,.98),36),foco=(-.72,1.05,1.0),ap=4)
    return p
@toma('E5','E6')
def f(i,D):
    ho=puente(); g=T_(ho,descalzo=True); b=B_('cadejo',1.12); x0,y0=.30,-.55
    if i=='E6': area((x0-1.0,y0-1.9,1.5),(x0,y0,1.2),10,.8,'#ffb46a'); area((-1.2,1.2,1.8),(x0,y0,1.),14,1.,'#6f7dff')
    else: area((-2.6,-1.5,2.6),(-.8,2.,1.4),40,2.,'#6f8ed8')
    def p(t,T):
        if i=='E5':
            k=su(min(1,t/.8)); r2=en(-.75,2.3,16,ho); b.pon(T,r2,ech=.8*(1-k),cab=(10+4*k,0,8),cuello=(.0,.05,.10*k),mira=(4,-4),tri=.6,oreja=.3*(1-k),cola=(.3,.6),pies=pisa_b(b,r2,ho,.8*(1-k)),luz=1.1)
            rt=en(.72,-1.05,152,ho); g(T,rt,sube=-.10,lean=(-9,0,0),cab=(-12,0,0),pies=pisa(rt,{-1:((-.13,-.20,0),0),1:((.12,.20,0),14)},ho),R_=ABRE(-1),L_=ABRE(1)); C(t,D,((.16,-3.38,.85),(-.02,1.0,1.26),24.5),((.10,-3.25,.80),(-.04,1.0,1.34),24),foco=(-.6,1.2,1.6),ap=7,golpe=.004*(t<.5))
        else:
            b.pon(T,(0,60,0,0)); rt=en(x0,y0,-22,ho); g(T,rt,sube=-.05,lean=(-9-3*t,0,0),cab=(-2+tem(t,.7),0,-12),mira=(-9,5),boca=(.35,-.6,.2,0),ceja=(.024,-12),lid=(-14,-6,0),par=0,parpadea=0,pies=pisa(rt,PIES,ho),R_=P_((-.22,-.34,.40),(-.1,-.3,1),(.2,-1,.1),'abierta'),L_=P_((.20,-.34,.38),(.1,-.3,1),(-.2,-1,.1),'abierta')); C(t,D,((.10,-2.35,1.10),(.26,-.45,1.20),36),((.12,-2.2,1.10),(.28,-.45,1.22),37),foco=(x0,y0-.15,1.3),ap=3.5)
    return p
@toma('E7')
def f(i,D):
    ho=puente(); g=T_(ho,descalzo=True); b=B_('cadejo',.95); area((2.0,-2.9,1.7),(.4,-.4,1.0),18,1.,'#ffc890'); area((-2.4,-.4,2.4),(-1.0,1.6,.6),34,1.2,'#8fa4ff')
    def p(t,T):
        k=ss(.15,.75,t); r2=en(-1.05,2.35,10,ho); q=tem(t,.016*(1+k),.8); b.pon(T,r2,ech=.35+.60*k,cab=(12+10*k,0,14+q*60),cuello=(q,.10+.12*k,-.12-.10*k+q*.6),mira=(3,-4),tri=1.1,oreja=.4+.6*k,ojo=1.04,agita=1.6,pies=pisa_b(b,r2,ho,.35+.60*k),cola=(.2,-.0)); rt=en(.66,-.55,-138,ho); g(T,rt,lean=(-4+6*k,0,0),cab=(4*k,0,-6),mira=(0,-3),boca=(.12,-.3,.1,0),ceja=(.016,-9),pies=pisa(rt,PIES,ho),R_=K_(t,(0,P_((-.20,-.32,.36),(-.1,-.4,1),(.2,-1,.1),'abierta')),(.6,CAE(-1),.5)),L_=K_(t,(0,P_((.20,-.32,.36),(.1,-.4,1),(-.2,-1,.1),'abierta')),(.7,CAE(1),.5))); C(t,D,((.55,-3.5,1.10),(-.32,1.0,.92),31),((.40,-3.0,1.05),(-.36,1.0,.84),33),foco=(-.7,1.2,.9),ap=6)
    return p
def cinta_sombra(P,w0,w1,ho,n=60):
    """sombra plana en el suelo; termina en un corte recto con filo de plata"""
    pts=[V((*p,0)) for p in P]; c=lambda u:(lambda s,k:pts[k].lerp(pts[k+1],s))((u*(len(pts)-1))%1 if u<1 else 1,min(len(pts)-2,int(u*(len(pts)-1)))); q=[c(j/n) for j in range(n+1)]
    for _ in range(12): q=[q[0]]+[(q[j-1]+q[j]*2+q[j+1])/4 for j in range(1,n)]+[q[n]]
    v=[];F=[];M=9
    for j in range(n+1):
        a=q[max(0,j-1)];b=q[min(n,j+1)]; d=(b-a).normalized(); o=V((-d.y,d.x,0)); u=j/n; w=(w0+(w1-w0)*u)*(1+.16*sn(u*19)*(1-u))*(1-.0*u)
        for i in range(M): p=q[j]+o*w*(2*i/(M-1)-1)*(1+.05*sn(j*1.7+i)*(1-u)); v.append((p.x,p.y,ho(p.x,p.y)+.014))
    F=[(j*M+i,j*M+i+1,(j+1)*M+i+1,(j+1)*M+i) for j in range(n) for i in range(M-1)]; malla('Cinta',v,F,mat('CintaM','#010206',1.),None,None); bpy.data.materials['CintaM'].node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0
    E=[V(v[n*M+i])+V((0,0,.006)) for i in range(M)]; tubo('Filo',E,.011,mat('FiloM','#dfe8ff',.3,em=9),None,nr=20,nu=8); ribe=mat('RibeM','#5560ff',.5,em=2.2)
    for i in(0,M-1): tubo('Rib',[V(v[j*M+i]) for j in range(0,n+1,3)],[.004]+[.007]*19+[.007],ribe,None,nr=60,nu=6)
    return E
@toma('E8')
def f(i,D):
    ho=puente(); g=T_(ho,descalzo=True); b=B_('cadejo',.95); E=cinta_sombra([(-1.0,1.5),(-.75,.8),(-.35,.35),(-.05,-.45)],.42,.24,ho); a_,b_=fr('5i'); m=c=V(E[4]); fl=punto(tuple(c+V((0,-.05,.16))),0,'#dfe8ff',.05); area((1.8,-2.4,1.8),(0,-.4,.2),16,.8,'#ffc890'); fm=bpy.data.materials['FiloM'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
    def p(t,T):
        q=tem(t,.010,.8); r2=en(-1.15,2.75,6,ho); b.pon(T,r2,ech=.95,cab=(24,0,10+q*50),cuello=(q,.15,-.20),mira=(4,-6),tri=1.1,oreja=1.,pies=pisa_b(b,r2,ho,.95)); rt=en(.62,-1.15,-196,ho); g(T,rt,sube=-.04,lean=(14,0,0),cab=(26,0,0),pies=pisa(rt,PIES,ho)); k=ss(1.25,1.9,t); br=1+1.6*pul(t,1.7,1.9,.12)+.2*sn(t*5); fm.default_value=6*br; fl.data.energy=2.2*br
        C(t,D,((.75,-2.9,1.75),(-.62,1.0,.35),27),((.10,-1.45,.95),(c.x-.02,c.y+.12,.02),36),foco=(c.x,c.y,0) if t>1.2 else (-.7,1.2,.5),ap=5,suave=1.)
    return p
@toma('E9')
def f(i,D):
    ho=puente(); g=T_(ho,descalzo=True); ci=cicatriz(g.p,1); em_=ci.node_tree.nodes['Principled BSDF'].inputs; em_['Emission Color'].default_value=lin('#dfe8ff'); fl=punto((0,0,-9),0,'#cfdcff',.03); area((-.9,-2.2,.9),(.2,-.4,.1),5,.5,'#ffc890'); area((1.6,.2,.8),(.2,-.4,.1),6,.6,'#8fb0ff')
    def p(t,T):
        k=ss(.35,.7,t)*(1+.15*sn(t*16)); rt=en(.20,-.40,182,ho); g(T,rt,pies=pisa(rt,{-1:((-.10,-.06,0),0),1:((.10,.05,.0),12*ss(.35,.55,t))},ho)); em_['Emission Strength'].default_value=.2+9*k; z=g.p.pier[1][1].location; fl.location=z+V((0,-.16,.07)); fl.data.energy=.35*k; C(t,D,((z.x+.22,z.y-.95,z.z+.30),(z.x+.0,z.y+.02,z.z+.09),42),((z.x+.12,z.y-.70,z.z+.22),(z.x+.0,z.y+.02,z.z+.07),46),foco=(z.x,z.y-.05,z.z+.06),ap=4,mano=.003)
    return p
@toma('E10','E11')
def f(i,D):
    ho=puente(); g=T_(ho,descalzo=True); b=B_('cadejo',.95); pn=pan(None,1.25); area((1.9,-2.7,1.6),(.3,-.2,1.0),16,1.,'#ffc890'); punto((.05,.35,1.5),2.5,'#ffd2a0',.15); a0=XT['E10'][0]/24
    def p(t,T):
        tt=T-a0; k=ss(.10,.55,tt); rt=en(.50,-.05,-78,ho); q=bo('teo',T,1.,.25); g(T,rt,sube=-.40,lean=(15,0,0),cab=(-10,0,-4),mira=(-3,3),boca=q,ceja=(.016,-7),pies=pisa(rt,{-1:((-.12,-.22,0),0),1:((.13,.22,0),22)},ho),R_=K_(tt,(0,P_((-.10,-.26,.10),(.2,-1,.1),(0,0,1),'abierta')),(.10,P_((-.15,-.46,.19),(.1,-1,.1),(0,0,1),'abierta'),.45)),L_=P_((.25,-.20,.07),(-.2,-.8,-.2),(-.4,0,-1),'suelta')); T_m,de,pal=g.mano(-1); pn.location=T_m+de*.135+pal*.082; pn.rotation_euler=(0,0,R(10))
        h=ss(.75,1.5,tt); r2=en(-1.12,1.85,14,ho); so=.012*sn(T*13)*h; b.pon(T,r2,ech=.62,cab=(10-6*h+so*200,0,12),cuello=(.12+.14*h,.18-.14*h,-.18+so),mira=(5,-2),tri=1.-.35*h,oreja=.8-.5*h,ojo=1.03,pies=pisa_b(b,r2,ho,.62),cola=(.2+.25*sn(T*6)*h,.2))
        if i=='E10': C(t,D,((.02,-3.75,1.05),(.02,.9,1.02),28),((.00,-3.45,1.04),(.02,.9,1.02),29),foco=(.0,.3,1.),ap=6)
        else: C(t,D,((.10,-2.6,1.05),(.06,.7,1.02),32),((.08,-2.4,1.05),(.06,.7,1.02),33),foco=(-.2,.55,1.),ap=4.5)
    return p
# ============ CALLEJÓN ============
def focos(O,i,k): o,m=O['f'][i]; o.data.energy=330*k; m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.02+18*k
def callej(): O=callejon(); EX[0]=.55; return O
@toma('G1')
def f(i,D):
    O=callej(); g=T_(0); b=Act(bruno(),'bruno',0); j=B_('jaguar',.88); area((.6,-4.6,2.4),(-.5,-1.6,1.1),30,1.,'#8fb0ff')
    def p(t,T):
        k=1-ss(1.35,1.6,t); w,sb,la,ph=camina(t,1.35,.15,.06); w=w if k>.02 else PIES; g(T,(-.52,-2.45+min(t,1.5)*.72,0,178),sube=sb*k,lean=(3*k,la*k,0),cab=(6-8*ss(1.4,1.7,t),0,0),pies=w,R_=P_((-.24,-.05-.09*cs(ph)*k,-.04),(0,-.3,-1),(1,0,0),'suelta'),L_=P_((.24,-.05+.09*cs(ph)*k,-.04),(0,-.3,-1),(-1,0,0),'suelta')); b(T,(.36,1.35,0,-10),cab=(-6,0,-4),mira=(-2,0),lid=(-14,2,0),boca=(.04,.8,0,.6),ceja=(0,9),ceja2=.010,R_=P_((-.02,-.20,.265),(.95,-.2,.1),(0,1,.1),'suelta',(-1,.1,-.5)),L_=P_((.04,-.275,.165),(-.95,-.1,.1),(0,1,.1),'suelta',(1,.1,-.5))); j.pon(T,(-.35,3.0,0,4),cab=(8,0,2),enoj=.7,boca=.0,mira=(2,-1),luz=.9,cola=(.4*sn(t*3),.8)); C(t,D,((.02,-4.9,1.50),(-.06,2.0,1.20),27),((.02,-4.2,1.45),(-.05,2.0,1.20),28),foco=(.1,1.8,1.3),ap=6)
    return p
@toma('G2','G4')
def f(i,D):
    O=callej(); b=Act(bruno(),'bruno',0); j=B_('jaguar',.95); a_,b_=fr('7b')
    def p(t,T):
        q=bo('bruno',T,1.05,.3,.25)
        if i=='G2':
            k=ss(a_+1.2,a_+1.9,T); b(T,(.34,1.55-.25*ss(0,3,t),0,-8),lean=(5*k,0,0),cab=(2-4*q[0]+4*k,3*k,-6),mira=(-2,-2),boca=q,ceja=(.002+.006*q[0],8),ceja2=.008,lid=(-10,2,0),R_=K_(T,(0,P_((-.02,-.20,.265),(.95,-.2,.1),(0,1,.1),'suelta',(-1,.1,-.5))),(a_+1.1,P_((-.22,-.42,.30),(-.1,-1,.1),(.3,.1,-1),'punta'),.3)),L_=K_(T,(0,P_((.04,-.275,.165),(-.95,-.1,.1),(0,1,.1),'suelta',(1,.1,-.5))),(a_+1.1,CAE(1),.3))); pas=ss(1.4,3.0,t); j.pon(T,(-.66,3.0-.35*pas,0,9),cab=(10,0,8),enoj=.9,boca=.35*ss(2.2,2.8,t),mira=(3,-2),luz=1.,cola=(.5+.2*sn(t*3),.8)); C(t,D,((-.12,-1.75,.80),(-.10,1.6,1.22),29),((-.12,-1.15,.78),(-.08,1.6,1.24),31),foco=(.18,1.3,1.4),ap=5)
        else:
            fl=(.25 if sn(t*47)+sn(t*83)>.55 else 1.)*(1-.9*pul(t,.55,.64,.02)); [focos(O,n,fl) for n in range(3)]; u=ss(.25,.45,t); b(T,(.22,1.55,0,-6),lean=(-3*u,0,0),cab=(2-22*u,0,-8*u),mira=(-3*u,9*u),boca=(.18*u,-.2,.1,0),ceja=(.018*u,-6*u),lid=(-10*u,-4*u,0),par=0,R_=CAE(-1),L_=CAE(1)); j.pon(T,(-.62,2.6,0,8),cab=(6-16*u,0,8-14*u),enoj=.3,mira=(0,4*u),oreja=.6*u,luz=.95,lomo=.04*u); C(t,D,((-.10,-1.75,.75),(-.06,1.8,1.42),27),((-.08,-1.55,.72),(-.06,1.8,1.55),27),foco=(.2,1.4,1.4),ap=6)
    return p
@toma('G3')
def f(i,D):
    O=callej(); j=B_('jaguar',1.)
    def p(t,T):
        u=t/D; pi={(1,0):(.22,-.55-.30*u,.10*sn(math.pi*u)),(-1,0):(-.22,-.62+.12*u,0)}; j.pon(T,(-.05,2.1-.35*u,0,4),cab=(14,0,-4),cuello=(0,-.05,-.18),enoj=1.,boca=.25+.5*u,mira=(0,-1),luz=1.05,pies=pi,cola=(.5*sn(t*5),.9),lomo=.05); C(t,D,((.10,-1.35,.62),(.0,1.2,.92),30),((.06,-1.15,.60),(.0,1.2,.94),31),foco=(0,.5,1.),ap=5,golpe=.004)
    return p
def oscuro(k=1): 
    area((0,8.,4.4),(0,1.6,1.2),60*k,1.6,'#7f9cf0')
@toma('G5','G6')
def f(i,D):
    O=callej(); g=T_(0); b=B_('cadejo',1.18); mm=fr('7d')[0]-XT['G5'][0]/24; am=punto((0,1.5,2.4),0,'#ff9a2a',.2); area((.5,-2.6,1.6),(0,.7,1.2),18 if i=='G6' else 4,1.,'#8fb0ff')
    def p(t,T):
        if i=='G5':
            for n,c_ in((2,mm+.05),(1,mm+.40),(0,mm+.75)): focos(O,n,0 if t>=c_ else (.3 if c_-.07<t<c_-.035 else 1.))
            u=ss(mm+.0,mm+.3,t); g(T,(.0,.75,0,0),sube=-.03*u,cab=(0,0,14*u),mira=(8*u,3*u),boca=(.12+.12*u,-.4,.1,0),ceja=(.020,-8),lid=(-6*u,-3*u,0),R_=CAE(-1),L_=CAE(1)); b.pon(T,(0,30,0,0)); C(t,D,((-.05,-2.75,1.10),(.0,3.0,1.55),25),((-.05,-2.55,1.10),(.0,3.0,1.60),25),foco=(0,.6,1.3),ap=7)
        else:
            [focos(O,n,0) for n in range(3)]; a=ss(.22,.42,t); g(T,(.0,.75,0,0),cab=(-1,0,0),mira=(0,5),boca=(.2,-.4,.1,0),ceja=(.022,-8),lid=(-8,-4,0),par=0,parpadea=0,R_=CAE(-1),L_=CAE(1)); b.pon(T,(.0,2.95,0,0),cab=(16,0,-13*ss(.4,1.,t)),cuello=(0,.10,.26),par=1-a,enoj=.65,luz=.06+1.5*a,mira=(0,-3),cola=(.4,.8)); am.data.energy=7*a; C(t,D,((-.05,-2.55,1.10),(.0,3.0,1.60),25),((-.05,-2.20,1.05),(.0,3.0,1.78),26),foco=(0,.9,1.6),ap=9)
    return p
@toma('G7')
def f(i,D):
    O=callej(); [focos(O,n,0) for n in range(3)]; b=Act(bruno(),'bruno',0); j=B_('jaguar',.80); area((-.4,-1.6,2.6),(.1,1.6,1.2),34,.6,'#ff9a2a'); area((.8,6.,3.2),(0,2,1.),40,1.2,'#7f9cf0')
    def p(t,T):
        k=ss(.1,.7,t); q=tem(t,.012); b(T,(.10+q,1.35+.22*k,0,-4),sube=-.10*k,lean=(-9*k,0,0),cab=(-10+q*60,0,q*80),mira=(0,8),boca=(.55+.15*sn(t*21),-.7,.2,0),ceja=(.028,-14),lid=(-18,-8,0),par=0,parpadea=0,pies={-1:((-.15,-.10+.1*k,0),0),1:((.14,.10,0),0)},R_=P_((-.24,-.34,.40),(-.1,-.2,1),(.2,-1,.1),'abierta'),L_=P_((.24,-.34,.40),(.1,-.2,1),(-.2,-1,.1),'abierta')); j.pon(T,(-.50-.05*k,2.95+.35*k,0,14-10*k),ech=.75*k,cab=(16*k,0,10),cuello=(q,.12*k,-.1*k),tri=1.*k,mira=(3,6),oreja=.9*k,ojo=1.06,luz=.7,boca=0,cola=(.0,-.1)); C(t,D,((-.05,-1.85,1.32),(-.05,1.6,1.12),29),((-.04,-1.45,1.30),(-.05,1.6,1.10),30),foco=(.1,1.2,1.3),ap=6,golpe=.004)
    return p
@toma('G8')
def f(i,D):
    O=callej(); [focos(O,n,0) for n in range(3)]; g=T_(0); b=B_('cadejo',1.18); area((-.9,5.4,3.6),(0,2,1.4),110,1.4,'#7f9cf0'); area((.6,-2.8,1.0),(0,.8,1.2),48,1.,'#ffc08a'); punto((0,1.35,2.75),5,'#ff9a2a',.2)
    def p(t,T):
        g(T,(.0,.70,0,0),cab=(-5,0,0),mira=(0,8*(1-ss(.5,.9,t))),boca=(.10,-.2,.1,0),ceja=(.016,-4),par=0,parpadea=0,R_=CAE(-1),L_=CAE(1)); b.pon(T,(.0,2.85,0,0),cab=(20,0,17+3*sn(t)),cuello=(0,.10,.46),enoj=.45,mira=(0,-3),luz=1.35,cola=(.6*sn(t*1.5),1.),viento=(.3,.3,.7)); C(t,D,((-.35,-3.0,.55),(.0,1.5,1.42),25),((.20,-2.9,.50),(.0,1.5,1.46),25),foco=(0,.9,1.6),ap=9)
    return p
@toma('G9')
def f(i,D):
    O=callej(); [focos(O,n,0) for n in range(3)]; g=T_(0); b=B_('cadejo',1.05); area((-.9,5.4,3.6),(0,2,1.4),90,1.4,'#7f9cf0'); area((.9,-2.4,1.7),(0,.8,1.2),22,1.,'#ffc08a'); L=lagrima(2,em=1.)
    def p(t,T):
        [focos(O,n,.75*ss(1.6+.25*n,2.5+.25*n,t)) for n in range(3)]; k=su(min(1,max(0,(t-.2)/1.0))); h=ss(.7,1.5,t); g(T,(.52,.60,0,-15-62*k),lean=(3*h,0,0),cab=(-4+6*h,0,-10*h),mira=(-6*(1-h)-2,2),par=.95*ss(1.35,1.6,t),boca=(.05*(1-h),.75*h,0,0),ceja=(.010,-7),R_=K_(t,(0,CAE(-1)),(.9,P_((-.02,-.36,.40),(.1,-.8,.5),(.3,-.8,-.4),'abierta'),.6)),L_=K_(t,(0,CAE(1)),(1.0,P_((.16,-.34,.30),(-.1,-.9,.4),(-.3,-.8,-.3),'abierta'),.6))); b.pon(T,(-.50,2.45,0,10),cab=(30*h+8,0,6),cuello=(.04*h,.12-.04*h,.02-.30*h),mira=(5,-3),tri=.25+.35*h,oreja=.35*h,par=.9*ss(1.5,1.8,t),luz=1.,cola=(.5+.2*sn(t*2.5),.8)); C(t,D,((.05,-2.45,1.30),(-.02,1.2,1.36),29),((.02,-1.95,1.25),(-.02,1.2,1.30),32),foco=(.05,.75,1.3),ap=5.5)
    return p
@toma('H1')
def f(i,D):
    O=callej(); b=Act(bruno(),'bruno',0); s=Act(ismael(),'ismael',0); fa=farol(None,1.,26); EX[0]=.75
    for q in [fa]+list(fa.children_recursive): q['de']='farol'
    def p(t,T):
        a=.35+.35*abs(sn(t*11)); b(T,(-.42,.95,0,48),lean=(5,0,0),cab=(-8,0,6),mira=(5,5),boca=(a*(t<.95),-.2,.1,0),ceja=(.016,-6),R_=P_((-.20,-.40,.24),(-.3,-.9,.2),(.3,0,-.9),'punta'),L_=CAE(1)); s(T,(.52,.98,0,-52),lean=(6,0,0),cab=(14,0,-4),mira=(-4,-8),boca=(0,-.45,0,0),ceja=(-.006,10),lid=(-4,2,0),L_=FA_(.30),R_=CAE(-1)); T_m,de,pal=s.mano(1); fa.location=T_m+(de*.075+pal*.05)*1.24; fa.rotation_euler=(R(4*sn(t*2.2)),R(4*sn(t*1.7)),0); C(t,D,((-.05,-2.35,1.25),(.03,1.2,1.32),29),((-.03,-2.0,1.28),(.05,1.2,1.38),31),foco=(0,.8,1.4),ap=5)
    return p
# ============ CARTEL Y RUINAS ============
def imagen(n,ruta,rg_=.85):
    if n in D.materials: return D.materials[n]
    m=D.materials.new(n); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; x=t.nodes.new('ShaderNodeTexImage'); x.image=D.images.load(os.path.abspath(ruta)); t.links.new(x.outputs['Color'],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rg_; return m
@toma('D3')
def f(i,D):
    O=callej(); im=imagen('Cartel','tex/af1.png'); w,h=im.node_tree.nodes['Image Texture'].image.size; H=1.05; W=H*w/h; N,M=14,18; y0,z0=.15,1.50; uv=[(1-q/N,k/M) for k in range(M+1) for q in range(N+1)]; o=malla('Cart',np.zeros(((N+1)*(M+1),3)),rejilla(N+1,M+1,False),im,None,uv); lz_=spot((.9,-1.0,2.7),(-1.24,y0,z0),70,'#ffd9a0',50,.05,.5); area((1.0,1.4,1.4),(-1.2,y0,z0),5,.5,'#7f9cf0'); EX[0]=.75
    def p(t,T):
        v=[]
        for k in range(M+1):
            for q in range(N+1):
                a=q/N; u=k/M; e=max(0,a-.55)/.45; d=max(0,.45-u)/.45; v.append((-1.232+.004+.11*(e*d)*(1+.45*sn(t*9+u*4))+.010*e*sn(t*13+u*6)*(1 if 1 else 0)+.010*e,y0+W*(.5-a)*-1*-1,z0+H*(u-.5)))
        o.data.vertices.foreach_set('co',np.array(v).ravel()); o.data.update(); lz_.data.energy=70*(.45 if sn(t*31)+sn(t*53)>1.1 else 1.); C(t,D,((1.10,-.35,1.42),(-1.24,y0,z0-.02),31),((.55,-.12,1.46),(-1.24,y0,z0-.02),36),foco=(-1.22,y0,z0),ap=6)
    return p
def ruina(): c=ruinas(RAP); sol((.5,.55,-.6),1.3,'#a9b8ff',2); area((-6,-8,6),(0,0,1),700,4,'#ffb070'); EX[0]=.4; return c
@toma('D4','I6')
def f(i,D):
    ruina(); b=B_('cadejo',3.9 if i=='D4' else 2.35,vox=.030 if i=='D4' else .030); Ch=chispas(22,'#ffb070',(.02,.05)) if i=='D4' else []
    if i=='D4': area((0,14,9),(0,7.,4),2600,5,'#6f7dff')
    else: area((3.5,9.5,7),(0,5.,3),900,4,'#6f7dff'); punto((-.4,2.6,2.0),60,'#ffb070',.4)
    def p(t,T):
        if i=='D4': k=ss(0,.7,t); b.pon(T,(.2,11.8,-2.9*(1-k),0),cab=(12,0,-10+20*k),cuello=(0,.1,.2),enoj=.7,mira=(0,-3),luz=1.3,boca=.0,cola=(.5,1.),viento=(.5,.2,.8)); vuela(Ch,t,(0,5.,3.4),5.,2.,1.3); C(t,D,((-1.0,-7.6,1.1),(.1,5,4.4),25),((-.7,-6.9,1.1),(.1,5,4.9),25),ap=16,golpe=.03*(1-k))
        else: k=su(min(1,t/1.6)); b.pon(T,(.95,8.6,0,-10),cab=(20+16*k,0,-6),cuello=(-.10,-.05,-.04-.06*k),tri=.9,oreja=.35,mira=(-2,-5),luz=1.1,cola=(.3*sn(t*1.5),.4)); C(t,D,((2.3,-5.6,2.0),(.25,4.2,2.55),28),((1.5,-4.5,2.2),(.10,4.2,2.55),29),foco=(0,4,2.6),ap=12)
    return p
@toma('I7')
def f(i,D):
    ruina(); b=B_('cadejo',2.35); area((2.6,8.5,6.6),(-.3,4.6,3),500,3,'#6f7dff'); area((1.6,-.4,2.6),(-.6,2.6,.6),46,1.,'#ffc890'); punto((-.4,3.2,2.3),22,'#ff9a2a',.3)
    def p(t,T):
        k=su(min(1,t/1.3)); b.pon(T,(-.05,8.65,0,-2),cab=(26+8*k,-8*k,-2),cuello=(0,-.05,.02-.05*k),tri=1.,oreja=.5,mira=(-2,-7),par=parp(T,3,1.5)*.9,luz=1.15); C(t,D,((1.05,-.9,1.35),(-.32,3.9,1.75),26),((.75,-.5,1.45),(-.36,3.9,1.80),27),foco=(-.4,4.2,2.6),ap=9)
    return p
# ============ TODAS LAS SOMBRAS ============
@toma('J4','J5')
def f(i,D):
    calle_sl(RAP,True,trafico=True); EX[0]=.55; Z=Zs; V_=Act(vera(),'vera',Z); br_=Act(bruno(),'bruno',Z); A=Act(companero(1),'comp1',Z); E=Act(companero(0),'comp0',Z); G5=[(V_,3.2,-.9),(br_,6.2,-.4),(A,4.55,2.1),(E,6.6,3.2)]; B5=[(B_('venado',1.),2.1,.5),(B_('jaguar',.95),5.4,.9),(B_('perro',.85),3.75,3.0),(B_('garza',1.),7.4,4.2)]; area((4.8,-7.5,4.6),(4.8,1.,1.),260,3,'#ffd0a0'); sl=[charco('Ch%d'%k,q[0].c['rim'],1.3) for k,q in enumerate(B5)]
    def p(t,T):
        for n,((a,x,y),(b,bx,by),c) in enumerate(zip(G5,B5,sl)):
            q=.25+.32*n; k=ss(q,q+.45,t) if i=='J4' else 1.; cx=4.8; rz=lambda X:(cx-X)*7; d=(-70 if n%2 else 75)*(1-k); h=ss(.12+.05*n,.6+.05*n,t) if i=='J5' else 0; a(T,(x,y,Z,rz(x)+d),cab=(-14*k+8*h*0,0,(8 if n%2 else -8)*h),mira=((6 if n%2 else -6)*h,6*k-6*h),boca=(.22*k,-.2,.2,0),ceja=(.018*k,-2),lid=(-8*k,-3*k,0)); al=b.c['z'][1]; b.pon(T,(bx,by,Z,rz(bx)+d*.9),cab=((-10*k)*(1-h)+38*h,0,0),cuello=(0,.05*h,-(.55 if b.tipo!='garza' else .70)*h),baja=.42*h,pies={(s,z):(s*.24,(-.50-.42*h*(s>0)) if z==0 else .74,0) for s in(-1,1) for z in(0,1)},par=.95*ss(.5,.8,h),mira=(0,5*(1-h)),luz=1.,cola=(.3*sn(T*2+n),.3)); c.location=(bx,by,Z+.03); c.scale=(.8,1.05,1)
        if i=='J4': C(t,D,((4.7,-9.6,3.9),(4.75,3.,1.75),28),((4.75,-8.2,3.5),(4.75,3.,1.60),30),ap=11,suave=.8)
        else: C(t,D,((4.65,-7.4,2.4),(4.65,2.,1.20),29),((4.68,-6.9,2.3),(4.68,2.,1.05),30),ap=9)
    return p
