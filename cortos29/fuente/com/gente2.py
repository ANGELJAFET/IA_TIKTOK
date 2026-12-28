"""Cuerpos con actuación: Mateo y el viejo. Usa las caras de expre.py."""
from expre import *; from gente_p import bestia, VERDE, VERDEs
KC=1.10
def pol(a): a=math.radians(a); return np.array((math.cos(a),math.sin(a)))
def mano(d,m,a,ade,ab=0.,e=1.,som=True):
    """a = hacia dónde apunta; ab = dedos abiertos 0..1"""
    c=PIEL if ade else PIELs; m=np.array(m,float)
    if ab>.25:
        for k in range(4): q=a+(-39+26*k)*ab; d.f(LineString([tuple(m),tuple(m+pol(q)*.092*e)]).buffer(.0165*e),c,.013)
        d.f(LineString([tuple(m),tuple(m+pol(a+75)*.072*e)]).buffer(.0165*e),c,.013); d.f(elip(m[0],m[1],.044*e,.044*e),c,0)
    else: d.f(elip(m[0],m[1],.055*e,.055*e),c,som=PIELs if ade else None,d=.02)
def brazo2(d,h,a1,a2,ade,ab=0.,e1=1.,e2=1.,z=1.):
    """hombro h, ángulo del brazo y del antebrazo (0 = derecha, 90 = arriba)"""
    h=np.array(h,float); c=h+pol(a1)*.27*e1; m=c+pol(a2)*.25*e2; col=(ROJO,ROJOs) if ade else (ROJOs,None); mano(d,m+pol(a2)*.02,a2,ade,ab,z); d.f(tubo([tuple(h),tuple(c),tuple(m-pol(a2)*.045)],.070,.056*z**.6),col[0],som=col[1]); return m
def tronco(d,H,u,v,lar,ancho=1.):
    B=[(-.15,-.04),(-.17,.25),(-.13,.50),(.0,.54),(.13,.49),(.16,.25),(.15,-.04),(.0,-.08)]; k=lar/.50; f=lambda x,y:tuple(H+v*x*ancho+u*y*k); d.f(blob([f(*q) for q in B]),ROJO,som=ROJOs,d=-.06); d.l([f(.10,.45),f(.02,.26),f(-.12,.09)],.018,'#7d5f22')
def mochila(d,C,u,v,g=0): q=C-u*.21-v*.20; an=math.degrees(math.atan2(v[1],v[0])); d.f(A.translate(A.rotate(blob([(-.13,-.20),(.13,-.20),(.14,.18),(.0,.24),(-.15,.16)]),an+g),*q),MOCH,som=MOCHs,d=-.05)
def lado(e,t,H,inc,pies,br,yaw=.8,cab=0.,lar=.50,hund=0.,ab=(0,0),punta=(0,0),atras_arriba=False,ancho=1.,kc=KC):
    """pies=[atrás,adelante] (x,y); br=[(a1,a2) atrás,(a1,a2) adelante]; hund = cabeza metida en los hombros"""
    d=Dib(); H=np.array(H,float); a=math.radians(inc); u=np.array((math.sin(a),math.cos(a))); v=np.array((u[1],-u[0])); C=H+u*lar; hb=C-u*(.05-.04*hund)
    brazo2(d,hb,*br[0],False,ab[0]); k,f=ik(H,pies[0],.44,.46,1); pierna(d,tuple(H),tuple(k),tuple(f),False,punta=punta[0]); mochila(d,C,u,v)
    k,f=ik(H,pies[1],.44,.46,1); pierna(d,tuple(H),tuple(k),tuple(f),True,punta=punta[1]); tronco(d,H,u,v,lar,ancho)
    J=max(0,e['jaw']); hc=C+u*((.27-.09*hund)*kc/.92+.75*J)+v*.03; hb2=C-u*(.06-.04*hund+.75*J); d.mete(cara(e,yaw,t).mueve(lambda g:A.translate(A.rotate(A.scale(g,kc,kc,origin=(0,0)),-inc*.35+cab,origin=(0,0)),*hc))); brazo2(d,hb2,*br[1],True,ab[1]); return d
def corre2(p,e,t,inc=22,alo=0.,yaw=.8,cab=0.,hund=0.):
    """carrera de lado; alo = manoteo 0..1"""
    b=math.cos(4*math.pi*(p-.19)); H=(0,.82-.055*b); lar=.50*(1-.05*b); q=2*math.pi*p; s=math.sin(q+math.pi/2)
    F=[];Pu=[]
    for z in(p+.5,p): x,y=zancada(z); F.append((x*1.05,y*1.1)); Pu.append(-55*min(1,y/.35))
    nA=(-90-inc+68*-s, -90-inc+68*-s+88); nB=(-90-inc+68*s,-90-inc+68*s+88)
    fA=(142+24*math.sin(q+1),104+38*math.sin(q+.3)); fB=(-20+22*math.sin(q+2.6),18+38*math.sin(q+2.0))
    m=lambda a,b_:tuple(x+(y-x)*alo for x,y in zip(a,b_)); return lado(e,t,H,inc-10*alo,F,[m(nA,fA),m(nB,fB)],yaw,cab+4*b,lar,hund,(alo,alo),Pu)
def frente2(p,e,t,yaw=0,alo=0.,hund=0.,rueda=0.,agach=0.,kc=KC,ges=None):
    """ges=(k,m,ab,ángulo): la mano derecha hace un gesto; carrera de frente; alo = brazos arriba manoteando; agach = se encoge"""
    d=Dib(); b=math.cos(4*math.pi*(p-.19)); hy=(.82-.055*b)*(1-.22*agach); sw=.045*math.sin(2*math.pi*p); H=np.array((sw,hy)); C=H+np.array((-sw*2.0,.47*(1-.05*b)*(1-.16*agach)))
    def leg(q,k_):
        fx,fy=zancada(q); K,F=ik((0,hy),(fx,fy),.44,.46,1); h=(H[0]+k_*.085,hy); z=1+.55*max(-.35,fx); pierna(d,h,(H[0]+k_*(.125+.07*agach),K[1]),(k_*(.075+.05*agach)+sw*.5,F[1]),fx>-.1,esc=z,frente=True)
    def arm(q,k_,ade):
        w=math.sin(2*math.pi*q); th=math.radians(66*w); th2=th+math.radians(80+12*w); s=C+np.array((k_*.20,-.04+.05*hund-.55*max(0,e['jaw'])*(1-alo))); ab=(.05+.13*min(1,max(0,e['jaw'])))*max(0,w); c=s+np.array((k_*(.17+ab),-.27*math.cos(th))); m=c+np.array((k_*(.03-.05*max(0,w)+.6*ab),-.25*math.cos(th2))); z=1+.75*max(0,.27*math.sin(th)+.25*math.sin(th2))
        if alo>0:
            a1=18+22*math.sin(2*math.pi*q*1.0); a2=62+27*math.sin(2*math.pi*q+.9); c2=s+np.array((k_*math.cos(math.radians(a1)),math.sin(math.radians(a1))))*.25; m2=c2+np.array((k_*math.cos(math.radians(a2)),math.sin(math.radians(a2))))*.23; c=c+(c2-c)*alo; m=m+(m2-m)*alo; z=z+(1.05-z)*alo
        if ges and k_==1 and ges[0]>0: gm=C+np.array(ges[1]); s2=s; gc=(s2+gm)/2+np.array((.10,-.13)); c=c+(gc-c)*ges[0]; m=m+(gm-m)*ges[0]; z=z+(1.12-z)*ges[0]; ade=True
        u=m-c; an=math.degrees(math.atan2(u[1],u[0])); cor=True; col=(ROJO,ROJOs) if ade else (ROJOs,None); (None if cor else mano(d,m,an,ade,alo,z)); d.f(tubo([tuple(s),tuple(c),tuple(m-u/max(np.hypot(*u),1e-6)*min(.05,np.hypot(*u)*.5))],.070,.055*z**.6),col[0],som=col[1]); G_=ges if ges and k_==1 and ges[0]>0 else None; (G_ and G_[2]<.25 and d.f(LineString([tuple(m),tuple(m+np.array((-.085,.050)))]).buffer(.021),PIEL,.013)); mano(d,m+(0,.012),an if not G_ else 55,ade,max(alo,G_[2]*G_[0]) if G_ else alo,z)
    L=sorted([(zancada(p)[0],1,p),(zancada(p+.5)[0],-1,p+.5)]); d.f(A.translate(blob([(-.22,-.02),(-.23,.34),(.0,.42),(.23,.34),(.22,-.02)]),*H),MOCHs); leg(L[0][2],L[0][1]); AR=sorted([(math.sin(2*math.pi*(p+.75))+(9 if ges and ges[0]>.05 else 0),1,p+.75),(math.sin(2*math.pi*(p+.25)),-1,p+.25)]); arm(AR[0][2],AR[0][1],False); leg(L[1][2],L[1][1])
    an=1+.10*agach; d.f(blob([(H[0]-.17*an,hy-.05),(H[0]-.185*an,hy+.2),(C[0]-.225*an,C[1]-.02+.04*hund),(C[0]-.12,C[1]+.06),(C[0]+.12,C[1]+.06),(C[0]+.225*an,C[1]-.02+.04*hund),(H[0]+.185*an,hy+.2),(H[0]+.17*an,hy-.05),(H[0],hy-.08)]),ROJO,som=ROJOs,d=.06)
    for k in(-1,1): d.l([(C[0]+k*.12,C[1]+.04),(C[0]+k*.13,C[1]-.15),(H[0]+k*.155,hy+.12)],.024,'#a88336')
    d.l([(C[0],C[1]),(H[0],hy-.04)],.009,'#6d1319'); arm(AR[1][2],AR[1][1],True); d.mete(cara(e,yaw,t).mueve(lambda g:A.translate(A.rotate(A.scale(g,kc,kc,origin=(0,0)),rueda,origin=(0,0)),C[0]*.6,C[1]+(.275-.075*hund)*kc/.92))); return d
def agachado(k,e,t):
    """toma impulso: k 0..1"""
    H=(-.10-.10*k,.80-.30*k); return lado(e,t,H,22+30*k,[(-.36,.0),(.16,.0)],[(-90-40-75*k,-90-20-60*k),(-90-20-80*k,-90-10-50*k)],.85,-6*k+22*k,.50-.05*k,.6*k,(0,0),(-30*k,0),ancho=1+.10*k)
def vuela(k,e,t):
    """en el aire: sale estirado, pedalea, y al final alarga los brazos"""
    s=max(0,1-k*3.2); f=sua_(.55,1.,k); inc=34*s+(8-30*f)*(1-s); H=(0,.92); lar=.50*(1+.16*s+.05*f); q=k*2.6
    F=[];
    for z in(q+.5,q): x,y=zancada(z); F.append((x*(.9)+.05,.12+y*1.05))
    if s>0: F=[(a*(1-s)+b*s,c*(1-s)+d_*s) for (a,c),(b,d_) in zip(F,[(-.72,.34),(-.42,.12)])]
    w=math.sin(t*21); A1=(140+28*w)*(1-f)+(30+5*w)*f; A2=(104+42*math.sin(t*21+.8))*(1-f)+(26+5*w)*f; B1=(-40+14*math.sin(t*21+2))*(1-f)+(2-4*w)*f; B2=(-14+22*math.sin(t*21+1.4))*(1-f)+(20-5*w)*f
    return lado(e,t,H,inc,F,[(A1,A2),(B1,B2)],.85,8*f+5*w*(1-f),lar,.0,(1,1),(-40,-15),ancho=1-.06*s)
def sua_(a,b,x): u=min(1,max(0,(x-a)/(b-a))); return u*u*(3-2*u)
def colgado2(m,g,e,t,pat=1.,yaw=.45,cab=14,est=0.):
    """cuelga de la mano m; pat = pataleo; est = estirón al ser agarrado"""
    d=Dib(); L_=1+.14*est; C=np.array((.02,-.62*L_)); H=C+np.array((-.03,-.50*(1+.08*est))); w=math.sin(t*15)*pat; w2=math.sin(t*15+1.9)*pat
    a1=198+30*w2; brazo2(d,(C[0]-.12,C[1]+.02),a1,a1+62+34*w,False,.4+.6*pat)
    kn=H+np.array((.20+.13*w,-.36+.05*abs(w))); pierna(d,tuple(H+np.array((.05,0))),tuple(kn),(kn[0]-.20-.20*w2,kn[1]-.46+.12*pat*max(0,w2)),False,punta=-35-20*w)
    d.f(A.translate(A.rotate(blob([(-.13,-.20),(.13,-.20),(.14,.18),(.0,.24),(-.15,.16)]),4+6*w),C[0]-.17,C[1]-.24),MOCH,som=MOCHs,d=-.05)
    kn=H+np.array((-.13-.15*w2,-.40+.06*abs(w2))); pierna(d,tuple(H-np.array((.05,0))),tuple(kn),(kn[0]-.06+.22*w,kn[1]-.50+.12*pat*max(0,-w)),True,punta=-25+20*w2)
    d.f(A.translate(blob([(-.15,-.04),(-.18,.25),(-.15,.47),(.0,.52),(.15,.50),(.16,.25),(.15,-.04),(.0,-.08)]),*H),ROJO,som=ROJOs,d=-.06); d.l([(C[0]+.05,C[1]-.02),(H[0]+.03,H[1]+.25),(H[0]-.06,H[1]+.02)],.018,'#7d5f22')
    d.f(tubo([(C[0]+.12,C[1]-.02),(.115,-.33*L_),(.012,-.07)],.070,.050),ROJO,som=ROJOs); d.f(elip(0,-.01,.052,.06),PIEL,som=PIELs,d=.02)
    d.mete(cara(e,yaw,t).mueve(lambda q:A.translate(A.rotate(A.scale(q,KC*.94,KC*.94,origin=(0,0)),cab,origin=(0,0)),C[0]-.185,C[1]+.235)))
    return d.mueve(lambda q:A.translate(A.rotate(q,g,origin=(0,0)),*m))
# ---------- el viejo
VB=dict(ci=0.,ce=0.,ey=1.,ls=0.,pu=1.,mx=0.,my=0.,mh=0.,mw=.05,dt=0.,som=0.,sud=0.,bar=0.,pal=0.,roj=0.,tem=0.,bl=0.)
VX={k:{**VB,**v} for k,v in dict(
 fuerza=dict(ci=-.040,ce=.020,ey=.80,ls=.20,pu=.9,mx=-.7,my=-.5,mh=.032,mw=.080,dt=1,sud=1,bar=.3,roj=.7,tem=.4),
 serio=dict(ci=-.030,ce=.014,ey=1.0,ls=.42,pu=1.,mx=-.5,my=-.4),
 frio=dict(ci=-.046,ce=.024,ey=1.0,ls=.52,pu=.85,mx=0,my=0),
 mira=dict(ci=.020,ce=.010,ey=1.22,pu=.75,mx=0,my=.1,mh=.014,mw=.030,som=.42),
 horror=dict(ci=.045,ce=.0,ey=1.62,pu=.28,mx=0,my=.1,mh=.066,mw=.054,som=1.,sud=1,bar=1.,pal=1.,tem=1.2)).items()}
def mezv(a,b,k): a=VX[a] if isinstance(a,str) else a; b=VX[b]; return {q:a[q]+(b[q]-a[q])*k for q in a}
def pistav(t,P,d=.15):
    e=VX[P[0][1]]
    for ti,n in P[1:]:
        if t<=ti: break
        u=(t-ti)/d; e=mezv(e,n,1-math.exp(-u*3.2)*math.cos(u*2.6) if u<3 else 1.)
        if u*d<.085: e={**e,'bl':1.}
    return e
def cara_v(e,yaw=0,t=0.):
    """el viejo: misma idea, cabeza lisa que gira; barba de una sola pieza, cejas blancas gruesas y ojos grandes"""
    d=Dib(.021); rx,ry=.225,.250; yw=yaw*52; B=max(0,e['bar']); mh=max(0,e['mh']); L=mh*1.2; pal=sol_(e['pal'],0,1); tm=e['tem']
    def X(l,y): a=math.radians(l+yw); return rx*math.sqrt(max(.05,1-(y/ry)**2))*math.sin(max(-1.55,min(1.55,a))),math.cos(a)
    Q1='#a8704a'; P1=mx3(Q1,'#c2442f',sol_(e['roj'],0,1)*.7); P2=mx3('#7d4f31','#8d2f22',sol_(e['roj'],0,1)*.7)
    cab=elip(0,0,rx,ry); 
    for k in(-1,1):
        x,c=X(k*96,-.02)
        if -.35<c<=.12: d.f(elip(k*rx,-.02,.042,.056),P1,som=P2,d=.015)
    d.f(cab,P1,som=P2,d=.026)
    if pal>.01: W_=box(-1,.12-.40*pal,1,1); d.f(cab.intersection(W_),mx3(Q1,'#dfe2e6',.80),0); d.f(cab.intersection(box(-1,.12-.10*pal,1,1)),'#93a3c4',0)
    for k in(-1,1):
        x,c=X(k*96,-.02)
        if c>.12: d.f(elip(x,-.02,.042,.056),P1,som=P2,d=.015)
    if e['som']>.05: h=.115*e['som']; fr=blob([(-.185,.10),(-.165,.20+h*.5),(0,.235+h*.6),(.165,.20+h*.5),(.185,.10),(.0,.05)]); d.f(fr,mx3(Q1,'#93a3c4',pal)); d.f(cab.buffer(-.004).intersection(box(-1,.03,1,1)),mx3(Q1,'#93a3c4',pal) ,0); pal>.01 and d.f(cab.buffer(-.004).intersection(box(-1,.12-.40*pal,1,.12-.10*pal)),mx3(Q1,'#dfe2e6',.80),0)
    m0=X(0,-.12)[0]; ab=.02*B; bz,cz=X(-88,-.08); bd,cd=X(88,-.08); bz=bz if cz>.02 else -rx-.012; bd=bd if cd>.02 else rx+.012
    d.f(blob([(bz,-.010),(bz*.6+m0*.4-.02,-.105),(m0,-.092),(bd*.6+m0*.4+.02,-.105),(bd,-.010),(rx+.005+ab,-.17-L*.5),(.135+ab,-.33-L),(m0*.55,-.425-L*1.3),(-.135-ab,-.33-L),(-rx-.005-ab,-.17-L*.5)]),'#eceef2',som='#b4bac8',d=.04)
    if mh>.008:
        M=elip(m0,-.172-mh*.8,e['mw'],mh); d.f(M,'#3d0d16',.0115)
        if e['dt']>.5: d.f(M.buffer(-.001),'#fffaf0',0); d.f(box(-1,-.176-mh*.8,1,-.168-mh*.8).intersection(M),N,0); [d.f(box(m0+q-.003,-.5,m0+q+.003,0).intersection(M),N,0) for q in(-.030,.030)]
        else: d.f(M.intersection(elip(m0,-.172-mh*1.9,e['mw']*.75,mh*.7)),'#e0555a',0)
    cl=cab.buffer(.004); bl=e['bl']; ZE=.004
    def tr(P,w,c=N): d.f(LineString(curva(P,6,False) if len(P)>2 else P).buffer(w,8),c,0)
    for k in(-1,1):
        x,c=X(k*22,ZE)
        if c<.10: continue
        c=.35+.65*c if c<.9 else c; a=.056*c; b=.056*e['ey']; x=max(-rx+.4*a,min(rx-.4*a,x))
        if bl>.6: tr([(x-a,ZE+.004),(x,ZE-.024),(x+a,ZE+.004)],.014); continue
        g=elip(x,ZE,a,b).intersection(cl); d.f(g,'#fffdf6',.0115); r=max(.0075,.030*e['pu']); px=x+sol_(.034*e['mx']+.018*yaw,-(a-r*.6*c),a-r*.6*c)+.005*tm*math.sin(t*83+k); pz=ZE+sol_(.030*e['my'],-(b-r*.8),max(0,b-r*.8)); d.f(elip(px,pz,r*c**.5,r*1.1).intersection(g),N,0)
        if r>.014: d.f(elip(px+r*.34,pz+r*.40,r*.32,r*.32).intersection(g),'#ffffff',0)
        if e['ls']>.03: zz=ZE+b-2*b*e['ls']; an=.018 if e['ci']<-.01 else 0; d.f(g.buffer(.004).intersection(Polygon([(x-k*.1,zz-an),(x+k*.1,zz+an),(x+k*.1,ZE+.3),(x-k*.1,ZE+.3)])),P1,0); d.f(LineString([(x-k*.1,zz-an),(x+k*.1,zz+an)]).buffer(.011).intersection(g.buffer(.0115)),N,0)
    for k in(-1,1):
        x,c=X(k*22,.08)
        if c<.10: continue
        c=.35+.65*c if c<.9 else c; T_=ZE+.056*e['ey']*(1 if bl<.6 else .8)+.026; w=.062*c; x=max(-rx+w*.7,min(rx-w*.7,x)); d.f(LineString(curva([(x-k*w,T_+e['ci']),(x,T_+.012+(e['ci']+e['ce'])*.45),(x+k*w,T_+e['ce'])],6,False)).buffer(.0195,8),'#ffffff',.010)
    x,c=X(2,-.07); d.f(elip(x+.012*(1 if yaw>-.2 else -1),-.076,.030,.024),P1 if pal<.5 else mx3(Q1,'#dfe2e6',.80),.011)
    d.f(blob([(m0-.120,-.150+.012*B),(m0-.058,-.108),(m0,-.098),(m0+.058,-.108),(m0+.120,-.150+.012*B),(m0+.05,-.146),(m0,-.130),(m0-.05,-.146)]),'#ffffff',.010)
    h=.115*e['som']; r=5*e['som']; S_=Dib(.021)
    S_.f(blob([(-.46,.085),(-.30,.125),(0,.105),(.30,.125),(.46,.085),(.31,.19),(0,.212),(-.31,.19)]),'#c79c59',som='#8a6733',d=.04); S_.f(blob([(-.19,.17),(-.17,.335),(-.05,.385),(.02,.355),(.10,.39),(.18,.325),(.19,.17),(0,.15)]),'#d2a764',som='#93703a',d=.04); S_.f(blob([(-.195,.165),(0,.145),(.195,.165),(.19,.215),(0,.195),(-.19,.215)],5),'#6b2222',0)
    d.mete(S_.mueve(lambda q:A.translate(A.rotate(q,-r,origin=(0,.1)),0,h)))
    if e['sud']>=1: x,c=X(46*(1 if yaw<0 else -1),.03); z=.03-.05*((t*1.5)%1); r_=.017; c>.1 and d.f(blob([(x,z+r_*2),(x+r_,z-r_*.3),(x,z-r_),(x-r_,z-r_*.3)]),'#a9e0ff',.008)
    tx=.006*tm*math.sin(t*91); return d.mueve(lambda q:A.translate(q,tx,0))
def viejo2(m,t,e,alza=0.,yaw=-.75,cab=9.,tir=0.):
    """de rodillas en la orilla; tir = cuánto jala hacia atrás"""
    d=Dib(); r=.012*math.sin(t*5)+.05*tir; dx=.06*tir; S1=np.array((.24+dx,.80+r))
    a=math.radians(-35+80*alza); sh=S1+np.array((.12,-.02)); c=sh+.30*np.array((math.cos(a),math.sin(a))); an=math.radians(20+75*alza); mm=c+.27*np.array((math.cos(an),math.sin(an))); d.mete(machete(tuple(mm),62+58*alza,.80)); d.f(elip(mm[0],mm[1],.058,.058),'#a8704a',som='#7d4f31',d=.02); d.f(tubo([tuple(sh),tuple(c),tuple(mm-(mm-c)*.18)],.085,.062),VERDEs,som='#22331c')
    d.f(tubo([(.62,.40),(.40,.10),(.74,.075)],.105,.075),'#3a3230',som='#28211f'); d.f(blob([(.66,.0),(.84,-.0),(.86,.11),(.76,.15),(.66,.13)]),'#2a1c16')
    d.f(blob([(.08+dx,.62),(.10+dx,.86+r),(.26+dx,.97+r),(.46+dx*.6,.90+r),(.67,.66),(.82,.30),(.75,.17),(.60,.24),(.50,.14),(.36,.26),(.24,.20),(.14,.36)]),VERDE,som=VERDEs,d=.10); d.l([(.17,.38),(.34,.42),(.50,.33),(.66,.41),(.83,.33)],.020,'#c9a14a'); d.l([(.13,.46),(.32,.50),(.50,.41),(.68,.49),(.80,.42)],.012,'#a33a2c')
    s=np.array((.17+dx,.74+r)); co=(s+np.array(m))/2+np.array((.07,.03)); d.f(tubo([tuple(s),tuple(co),(m[0]+.02,m[1]+.07)],.095,.062),VERDE,som=VERDEs); d.f(elip(m[0]+.005,m[1]-.02,.066,.052,-25),'#a8704a',som='#7d4f31',d=.02); [d.f(elip(m[0]-.042+.026*k,m[1]-.045-.004*k,.016,.034,-15),'#a8704a',.010) for k in range(4)]
    d.mete(cara_v(e,yaw,t).mueve(lambda q:A.translate(A.rotate(q,cab,origin=(0,0)),.10+dx,1.10+r)))
    return d
