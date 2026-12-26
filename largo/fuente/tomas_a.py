"""Tomas 1 a 26: el pueblo bajo el cielo."""
from base3 import *
L0=(1.0,-1.3)
def barre(tele=True,do=True,nubes=NUB,globos=True):
    dia(nubes,globos); L=L0; H=zc(*L); escalera((L[0]+.15,L[1]-1.5,0),(L[0],L[1]+.38,H-.35),.62)
    g=lia(); g.root.location=(L[0]-.12,L[1]-.40,H-2.05); g.root.rotation_euler=(R(4),0,R(-30)); g.cab.rotation_euler=(R(-9),R(-10),R(10)); g.tor.rotation_euler=(R(-6),R(-8),0); g.pie(-1,(-.13,.30,.03)); g.pie(1,(.13,.34,.33)); g.mira(-.5,.9); g.cejas(.6,-.2); g.boc(.9,.7,.07)
    d=None
    if do:
        d=Domingo(); d.root.location=(L[0]+.40,L[1]-1.25,H-2.95); d.root.scale=(1.15,)*3; d.root.rotation_euler[2]=R(-20); d.cab.rotation_euler=(R(-22),0,R(-16)); d.mira(-.5,.9); bl('Tabla',(L[0]+.42,L[1]-1.17,H-2.98),(1.10,.4,.05),madera(),None,.02); [tubo('Cuelga',[(L[0]+.42+s*.50,L[1]-1.17,H-2.98),(L[0]+.42+s*.50,L[1]-1.17,H-.02)],.016,mat('Hilo','#c9a46a',.8),nu=6) for s in(-1,1) if tele]
    if tele: telarana(V((L[0]-1.83,L[1]-.25,H-.03)))
    spot((L[0]-1.6,L[1]-2.6,H-3.4),(L[0]-.3,L[1]+.2,H),420,'#ffe2ba',60,.07)
    return g,d,escoba(),L,H
def telarana(c0,e=1):
    hi=mat('Seda','#ffffff',.6,em=.5); g=vac('Tela',c0); g.scale=(e,)*3
    for k in range(7): a=-.2+k*.5; tubo('S',[(0,0,-.12),(.5*cs(a),.5*sn(a),.03)],.004,hi,g,nr=2,nu=5)
    for q in(.2,.45,.7,.95): tubo('S',[(.5*q*cs(-.2+k*.25),.5*q*sn(-.2+k*.25),-.12+.15*q-(.02 if k%2 else 0)) for k in range(13)],.0035,hi,g,nu=5)
    return g
def barrida(g,E,L,H,t,amp=.30,w=6.2,z=-.05):
    s=sn(t*w); fin=V((L[0]-1.34+amp*s,L[1]-1.02+.06*cs(t*w),H+z-.03*abs(cs(t*w)))); ag=V((L[0]-.90+.10*s,L[1]-1.12,H-1.25)); escobazo(g,E,fin,fin-ag); return fin,s
@toma('T01')
def _(d):
    g,do,E,L,H=barre(); K=Cam(); P_=polvo((0,0,0),70,(0,.5,1.0,1.5,2.0,2.4))
    def an(t):
        f,s=barrida(g,E,L,H,t); vida(g,t); g.tor.rotation_euler[1]=R(-8+3*s); g.cab.rotation_euler[2]=R(10+4*s); gvida(do,t); do.cab.rotation_euler[2]=R(-16+10*s); P_(t,f)
        K.va(t/d,((-.55,-6.3,6.7),(.45,1.4,8.7),23),((-.35,-5.0,8.15),(.40,.6,9.55),25),(L[0],L[1],H-1),4,t=t,mano=.015)
    an.ex=.1; return an
@toma('T02')
def _(d):
    g,do,E,L,H=barre(tele=False); K=Cam(); P_=polvo((0,0,0),110,(-.2,0,.2,.4,.6,.8),r0=(.004,.013))
    def an(t):
        f,s=barrida(g,E,L,H,t,.42,8.5,-.03); vida(g,t); P_(t,f); K.va(t/d,((L[0]-2.4,L[1]-2.0,H-1.05),(L[0]-.75,L[1]-.35,H-.38),33),((L[0]-2.2,L[1]-1.75,H-.98),(L[0]-.78,L[1]-.35,H-.33),35),t=t,mano=.02,ap=4)
    an.ex=.1; return an
@toma('T03')
def _(d):
    g,do,E,L,H=barre(tele=False); K=Cam(); v=voz('T03'); g.root.rotation_euler[2]=R(-22)
    pl=[pluma(None,(0,0,-99),0,pinta('PlumaO','#e9a24e'),.03,.1) for _ in range(5)]
    def an(t):
        E.parent=g.tor; E.location=(.485,-.30,.46); E.rotation_mode='XYZ'; E.rotation_euler=(R(17),R(7),0); g.mano(1,(.455,-.225,.22)); a=ss(v[1][0]-.1,v[1][0]+.2,t); g.mano(-1,V((-.33,-.05,.06)).lerp(V((-.12,-.27,.20)),a),(-1,.1,-.3)); vida(g,t); g.cab.rotation_euler=(R(-3+5*pul(t,v[1][0],v[1][0]+.3,.12)),R(-7+12*a),R(8)); g.mira(-.1,-.2); g.cejas(.2+.8*a,-.2); g.boc(1.1,.0,.08); g.tor.rotation_euler=(R(-3),R(4*a),0)
        gvida(do,t); e=pul(t,1.45,1.6,.12,.25); do.cab.rotation_euler=(R(-26*ss(1.0,1.4,t)*(1-ss(1.45,1.5,t))+30*e),0,R(-10)); do.mira(.0,-.2); pico(do,25*e)
        for i,p in enumerate(pl): q=t-1.5; p.location=(L[0]+.24+.3*sn(i*2.4)*min(1,q*2),L[1]-1.8-.2*q*(i%3),H-2.4+.5*min(1,q*3)*(.6+.15*i)-.35*q*q) if q>0 else (0,0,-99); p.rotation_euler=(t*3+i,t*2,i)
        K.va(t/d,((L[0]-1.05,L[1]-3.5,H-1.35),(L[0]+.10,L[1],H-1.28),44),((L[0]-.95,L[1]-3.1,H-1.25),(L[0]+.10,L[1],H-1.22),45),t=t,mano=.012)
    an.ex=.12; return an
@toma('T04')
def _(d):
    g,do,E,L,H=barre(tele=False,do=False); c=V((L[0]-1.30,L[1]-1.04,H-.03)); w=telarana(c,1.15); K=Cam(); P_=polvo((0,0,0),40,(.55,.65,.8),r0=(.004,.010))
    ar=vac('Ara',(0,0,0)); m=pinta('Ara','#6d4a78',.8,.2,20); esfera('A',(0,0,0),(.055,.055,.05),m,ar); 
    for s in(-1,1): esfera('Ao',(s*.022,-.048,.01),.018,mat('Escl','#fffaf2',.25,coat=.8),ar,nu=12,nv=8); esfera('Ap',(s*.022,-.063,.008),.009,mat('OjoN','#1c1214',.12,coat=1),ar,nu=10,nv=6)
    for s in(-1,1):
        for i in range(4): tubo('Pa',[(s*.04,0,0),(s*.10,-.03+.03*i,.05),(s*.14,-.05+.04*i,-.05)],[.007,.006,.003],m,ar,nu=6)
    def an(t):
        u=ss(.35,.75,t); s=kf(t,(0,.55),(.30,-.35,.45),(.80,.4,.4)); fin=V((c.x+.05+s,L[1]-1.04,H-.05)); escobazo(g,E,fin,(fin-V((L[0]-.6,L[1]-1.14,H-1.25)))); vida(g,t); w.location=c.lerp(fin+V((0,0,-.05)),u); w.scale=(1.15*(1-.75*u),1.15*(1-.6*u),1.15*(1+1.2*u)); w.rotation_euler=(0,0,R(120*u)); P_(t,fin)
        q=max(0,t-.45); ar.location=(c.x-.15,c.y-.1,c.z-.16-.03*sn(t*9)-1.9*q*q); ar.rotation_euler=(0,R(200*q),0); K.va(t/d,((c.x-.35,c.y-1.9,H-.85),(c.x+.10,c.y,H-.24),42),((c.x-.30,c.y-1.75,H-.85),(c.x+.12,c.y,H-.27),43),t=t,mano=.012,ap=4)
    an.ex=.1; return an
@toma('T05')
def _(d):
    n0=(L0[0]-1.80,L0[1]-.30); g,do,E,L,H=barre(tele=False,do=False,nubes=[(n0[0],n0[1],1.0,.85)]+NUB[1:]); N=[o for o in D.objects if o.name.startswith('Nube') and o.type=='EMPTY'][0]; K=Cam(); ts=(.28,.72); B=bocanada((n0[0]+.45,n0[1]-.25,H-.95),ts,12,e=.2); P_=polvo((n0[0]+.3,n0[1]-.2,H-1.1),60,ts)
    def an(t):
        a=sum(pul(t,q-.02,q+.02,.16,.18) for q in ts); fin=V((L[0]-.95-.34*a,L[1]-1.06,H-.60-.12*a)); escobazo(g,E,fin,fin-V((L[0]-.40,L[1]-1.16,H-1.28)),m1=1.42,m2=1.12); vida(g,t); g.boc(1.1,.8,.08); g.tor.rotation_euler=(R(-4),R(-14*a),0); x=golpes(t,ts,7,7); N.rotation_euler=(0,R(7*x),R(3*x)); N.scale=(1-.08*x,1,1+.10*x); B(t); P_(t); K.va(t/d,((L[0]-1.0,L[1]-4.1,H-1.35),(L[0]-.62,L[1],H-1.15),38),((L[0]-1.0,L[1]-3.8,H-1.3),(L[0]-.62,L[1],H-1.12),38),t=t,mano=.012)
    an.ex=.1; return an
@toma('T06')
def _(d):
    g,do,E,L,H=barre(tele=False,do=True); E.location=(0,0,-50); K=Cam(); m=mat('EstP','#ffcf5e',.25,coat=1,em=.15); st=V((L[0]-.74,L[1]-.84,H-1.20)); o=estrella(tuple(st),.27,m,None); tubo('Hi',[st+V((0,0,.28)),st+V((0,0,1.21))],.012,mat('Hilo','#c9a46a',.8),nu=6); g.root.rotation_euler[2]=R(-48); pa=esfera('Trapo',(0,0,0),(.09,.05,.08),tela('TraF','cuadros.png',(2,2)),None); bpy.context.view_layer.update()
    do.root.location=(st.x-.05,st.y-.85,H-2.42); do.root.rotation_euler[2]=R(150); bl('Rm',(st.x-.05,st.y-.85,H-2.45),(1.16,.5,.05),madera(),None,.02); br=estrella((0,0,-99),.09,mat('Dest','#ffffff',.5,em=9),None)
    pt=punto(tuple(st+V((-.1,-.5,.1))),0,'#ffd98a',.1)
    def an(t):
        a=t*13; p=st+V((.15+.10*cs(a),-.20,.09*sn(a))); iv=g.tor.matrix_world.inverted(); g.mano(1,iv@(p+V((.05,-.05,-.02))),(1,-.4,-.6)); pa.location=p; g.mano(-1,(-.31,-.14,.12)); vida(g,t); g.cab.rotation_euler=(R(4),R(-6+3*sn(a*.5)),R(4)); g.mira(-.2,.1); g.boc(1.0,.2,.07); b=ss(.9,1.5,t); emi(m,.15+2.4*b); pt.data.energy=26*b; o.rotation_euler=(0,R(3*sn(a)),0); gvida(do,t); do.cab.rotation_euler=(R(-14),0,R(6*sn(t*3)))
        q=t-1.25; br.location=st+V((.12,-.14,.16)) if 0<q<.5 else (0,0,-99); br.rotation_euler=(0,q*4,0); br.scale=(max(.01,sn(min(math.pi,q*6.3))),)*3; K.va(t/d,((st.x-.75,st.y-2.7,st.z+.12),(st.x+.26,st.y,st.z+.08),42),((st.x-.62,st.y-2.35,st.z+.17),(st.x+.24,st.y,st.z+.10),44),t=t,mano=.01)
    an.ex=.12; return an
@toma('T07')
def _(d):
    dia(NUB,False); X,Y=(-2.2,-3.0); K=Cam(); C=[('#e8564c',0,0),('#f2b63c',.75,.35),('#4aa39a',-.7,.30),('#7a6bb5',.25,.95),('#e8564c',-.55,1.15),('#5fa0d8',1.15,1.2),('#f2b63c',-1.35,1.0)]
    Z0=zc(X,Y)-3.35; bl('Terr',(X,Y+.6,Z0-.1),(4.6,3.2,.2),pinta('Grada','#c79a80',.9),None,.04); bl('TerM',(X,Y+.6,Z0/2-.1),(4.4,3.0,Z0-.2),pinta('Muro#e9a37e','#e9a37e',.85,.12,1.1,.35),None,.05); [copon(None,X+i*2.2,Y-.85,Z0,.7,pinta('CalC','#f8ecd0',.85,.07,1.5,.3)) for i in(-1,1)]
    for c,x,y in C: globo(X+x,Y+y,c,largo=.55)
    k=[vecino(i,X+x,Y+y,0,rz,.95) for i,x,y,rz in((0,-.72,.2,20),(1,.72,.35,-14),(5,.05,1.35,0))]
    def an(t):
        for i,g in enumerate(k):
            h=.28*max(0,sn(t*6+i*2)) if i!=2 else 0; g.root.location[2]=Z0+h; g.cab.rotation_euler=(R(-34),0,R(6*sn(t*2+i))); g.mira(0,.9); g.boc(1.1,.9,.07); g.cejas(.8,-.2); vida(g,t,i); w=.05*sn(t*8+i)
            for s in(-1,1): g.mano(s,(s*(.50+w),-.10,.74+.05*sn(t*7+i+s)),(s,.1,-.3)) if not(i==2 and s<0) else g.mano(s,(-.32,-.1,.05))
            for s in(-1,1): g.pie(s,(s*.12,.05*h,-.25*h*0),0,R(-25*min(1,h*6)))
        H=zc(X,Y); K.va(t/d,((X+.7,Y-4.6,Z0+.55),(X+.05,Y+.6,Z0+1.95),30),((X+.35,Y-4.2,Z0+.45),(X+.05,Y+.6,Z0+2.1),30),(X,Y+.3,Z0+1),6,t=t,mano=.02)
    an.ex=.15; return an
@toma('T08')
def _(d):
    nx,ny=(.3,-1.0); dia([(nx,ny,.86,1.0)]+NUB,True); H=zc(nx,ny); K=Cam(); a,b=V((nx-1.15,ny-.15,H-1.85)),V((nx+.60,ny-.15,H-1.85)); q=vac('Rop'); ropa(a,b,q,3); [tubo('Cg',[p,p+V((0,.05,.78))],.012,mat('Hilo','#c9a46a',.8),nu=5) for p in(a,b)]
    g=vecino(1,nx+1.16,ny-.32,H-3.05,-82,1.12,falda=tela('FaR','rayas2.png')); Z8=H-3.05; bl('Terr',(nx+1.55,ny-.3,Z8-.10),(1.7,1.7,.2),pinta('Grada','#c79a80',.9),None,.04); bl('TerM',(nx+1.55,ny-.3,Z8/2-.1),(1.5,1.5,Z8-.2),pinta('Muro#e9a37e','#e9a37e',.85,.12,1.1,.35),None,.05); T_=[o for o in D.objects if o.name.startswith('Tela')]; pz=bl('Pinza',(0,0,0),(.03,.03,.09),madera('MadE','#c08548'),None,.006)
    def an(t):
        for i,o in enumerate(T_): o.rotation_euler[0]=R(8*sn(t*3.2+i*.9)+4)
        u=.5+.5*sn(t*5); p=V((nx+.60,ny-.24,H-1.94+.04*u)); bpy.context.view_layer.update(); iv=g.tor.matrix_world.inverted(); g.mano(-1,iv@(p+V((.04,-.10,.0))),(-1,-.1,-.7)); g.mano(1,iv@(p+V((.04,.20,.0))),(1,-.1,-.7)); pz.location=p+V((.0,-.03,.05)); g.cab.rotation_euler=(R(-14),0,R(-4)); g.mira(-.2,.5); vida(g,t,2); g.boc(1.1,.3,.07); K.va(t/d,((nx+.0,ny-5.0,H-1.95),(nx+.34,ny,H-1.66),34),((nx+.2,ny-4.6,H-1.85),(nx+.36,ny,H-1.62),34),t=t,mano=.012)
    an.ex=.1; return an
def pinta_cielo(vac_=(0,0)):
    """el abuelo joven pinta el último pedazo de cielo"""
    X,Y=vac_; H=zc(X,Y); cr=pinta('Imprima','#efe3c8',.95,.10,2,.4); v=[];K_=40
    for j in range(8):
        for i in range(K_): a=tau*i/K_; r=(j/7)*(1.75+.22*sn(3*a+1)+.12*sn(7*a)); x,y=X+r*cs(a)*1.25,Y+r*sn(a)*.95; v.append((x,y,zc(x,y)-.018))
    malla('Imp',v,[q[::-1] for q in rejilla(K_,8)],cr); az=[pinta('AzP%d'%i,c,.6,.12,6,.5) for i,c in enumerate(('#6fb0dc','#86c0e4','#5c9fd2'))]; B=[]; r=random.Random(3)
    for i in range(13): y=Y-.80+.125*i; x0=X-1.75*max(.2,(1-((y-Y)/1.5)**2)**.5); o=Tubo('Bro',az[i%3],None,18,8,aplasta=.0+1); B.append((o,x0,y,-2*(x0-X)))
    return H,B
def brochazos(B,u,Y,X):
    n=len(B)*u
    for i,(o,x0,y,L) in enumerate(B):
        k=max(.012,min(1,n-i)); di=1 if i%2==0 else -1; s=x0 if di>0 else x0+L; pts=[(s+di*L*k*q,y+.03*sn(q*9+i),0) for q in np.linspace(0,1,7)]; pts=[(a,b,zc(a,b)-.03) for a,b,_ in pts]; o.pon(pts,[.055,.075,.08,.08,.08,.075,.055 if k==1 else .07])
    i=min(len(B)-1,int(n)); k=min(1,n-i); o,x0,y,L=B[i]; return V(((x0+L*k) if i%2==0 else (x0+L-L*k),y,0))
def pintor(X,Y,z):
    andamio(X,Y-.1,z); g=abuelo(True); q=[o for o in g.cab.children if o.name.startswith('Somb')][0]; q.parent=None; q.location=(X-1.22,Y-.12,z+.05); q.rotation_euler=(0,0,R(20)); q.scale=(.8,)*3; cubeta((X+1.18,Y-.25,z+.03)); return g
def pinta_con(g,B,u,X,Y,t):
    """pinta con la brocha en una vara larga: la mano se queda delante del pecho"""
    p=brochazos(B,u,Y,X); f=V((p.x,p.y,zc(p.x,p.y)-.07)); g.root.location[0]=X+.1+.22*(p.x-X); g.root.rotation_euler=(0,0,R(4)); g.cab.rotation_euler=(R(-20),0,R(8*(p.x-X))); g.mira(.3*(p.x-X),.9); vida(g,t); h=V((-.36,-.44,.50)); g.mano(-1,h,(-1,-.2,-.7)); bpy.context.view_layer.update(); w=g.tor.matrix_world@h; c=f-(f-w).normalized()*.44; g.mano(1,g.tor.matrix_world.inverted()@(w-(f-w).normalized()*.26),(1,-.2,-.7)); return f,c
def brocha(vara=0,p=None):
    g=vac('Brocha',(0,0,0),p); 
    if vara: cil('Bm',(0,0,-.72),.02,1.5,madera('MadE','#c08548'),g,nu=12)
    cil('Bm',(0,0,0),.02,.5,madera('MadE','#c08548'),g,nu=12); bl('Bv',(0,0,.28),(.15,.06,.09),mat('Acero','#aab4bd',.3,metal=.9),g,.015); bl('Bc',(0,0,.375),(.16,.06,.13),pinta('AzP0','#6fb0dc'),g,.02); return g
def andamio(X,Y,z,w=2.6):
    m=madera('MadE','#c08548')
    for x in(-w/2,w/2):
        for y in(-.45,.45): cil('An',(X+x,Y+y,z/2+.3),.05,z+.6,m,nu=10)
    for k in np.arange(1.2,z,1.5): tubo('Ax',[(X-w/2,Y-.45,k),(X+w/2,Y-.45,k+1.2)],.035,m,nu=7); tubo('Ax',[(X+w/2,Y-.45,k),(X-w/2,Y-.45,k+1.2)],.035,m,nu=7)
    for y in(-.3,0,.3): bl('Ap',(X,Y+y,z),(w+.3,.28,.06),madera(),None,.015)
def cubeta(loc):
    ac=mat('Acero','#aab4bd',.3,metal=.9); cil('Cu',(loc[0],loc[1],loc[2]+.15),.13,.3,ac,None,r2=.17,nu=24); cil('Cua',(loc[0],loc[1],loc[2]+.292),.155,.02,pinta('AzP0','#6fb0dc'),nu=24)
@toma('T09')
def _(d):
    dia([(-2.9,2.6,1.1,.8),(3.6,4.0,1.2,1.0)],False); X,Y=(0,-1.5); H,B=pinta_cielo((X,Y)); B.reverse(); z=H-2.35; g=pintor(X,Y,z); g.root.location=(X+.1,Y+.22,z+.03); br=brocha(1); K=Cam(); td=palabra('T09','desap')+.05; pf=brochazos(B,.88,Y,X); BB=bocanada((X+.1+.22*(pf.x-X),Y+.17,z+.9),(td,),16,'#e9dcc0',.30,vel=.7)
    partes=[o for o in g.root.children_recursive]; w=[None]; spot((X-2,Y-3.4,H-3.2),(X,Y,H),300,'#ffe2ba',60,.1)
    def an(t):
        u=.62+.26*min(t,td)/td; h=pinta_con(g,B,u,X,Y,t); g.boc(.8,.2); f,h=h
        if t<td: br.location=h; br.rotation_mode='QUATERNION'; br.rotation_quaternion=(f-h).to_track_quat('Z','Y'); w[0]=h
        else: q=t-td; br.location=V((X+.1,Y-.25,max(z+.08,z+1.3-3.5*q*q))); br.rotation_euler=(0,0,0); br.rotation_mode='XYZ'; br.rotation_euler=(R(90),0,R(62+40*min(q,.6)))
        for o in partes: o.hide_render=t>=td+.04
        BB(t); K.va(t/d,((X-1.3,Y-4.6,H-2.3),(X+.1,Y+.3,H-1.2),30),((X-1.0,Y-4.1,H-2.1),(X+.1,Y+.3,H-1.15),31),t=t,mano=.012)
    an.ex=.05; return an
@toma('T10')
def _(d):
    noche(); g,M,q=lunota((-1.2,-1.2),22,True); K=Cam(); be=berta(); T_=vecino(2,0,0,alto=.9); T2=vecino(1,0,0,alto=.85); H=M.z; tz=H-3.05; bl('Bal',(M.x+.1,M.y-.9,tz-.05),(4.2,1.5,.1),madera(),None,.02); [cil('Bp',(M.x+.1+s*2.0,M.y-.9,tz/2),.07,tz,madera('MadV','#6d4a35'),nu=10) for s in(-1,1)]
    be.root.location=(M.x+1.50,M.y-.75,tz); be.root.rotation_euler[2]=R(-30); T_.root.location=(M.x-1.62,M.y-1.2,tz); T_.root.rotation_euler[2]=R(150); T2.root.location=(M.x-.80,M.y-1.30,tz); T2.root.rotation_euler[2]=R(172); punto((M.x+.2,M.y-2.2,H-.6),60,'#ffe6b0',.4); v=voz('T10'); farolito(be,1,(.60,-.26,-.06),22)
    def an(t):
        vida(be,t,1); vida(T_,t,3); vida(T2,t,4); be.mano(1,(.60,-.25,.14)); a=ss(v[1][0],v[1][0]+.18,t); w=a*sn((t-v[1][0])*9)*.12*(1-ss(v[1][1],v[1][1]+.3,t)); be.mano(-1,(-.42,-.36+.0,.30+.12*a+w),(-1,.2,-.6)); be.cab.rotation_euler=(R(6),R(6*w*8),R(-14)); be.mira(-.6,-.5)
        for k,c in((T_,0),(T2,1)): c_=ss(v[1][0]+.2,v[1][0]+.5,t); k.cab.rotation_euler=(R(-24+34*c_),0,R(10 if c else -10)); k.tor.rotation_euler=(R(10*c_),0,0)
        q.rotation_euler=(R(3*sn(t*2.2)),0,R(2*sn(t*1.7))); K.va(t/d,((M.x+.9,M.y-6.9,H-1.45),(M.x+.25,M.y,H-1.0),30),((M.x+.45,M.y-5.0,H-1.25),(M.x+.12,M.y,H-1.0),32),t=t,mano=.012)
    an.ex=.35; return an
TJ=(-1.2,-3.4)
def tejado(rz=0,dom=True,farol=True):
    """Lía y Domingo de noche sobre un tejado, viendo la luna"""
    c,S=noche(); z=3.3; g=vac('Tejado',(TJ[0],TJ[1],0)); tejas('Tj',5.4,2.6,TEJA(),g,(0,1.2,z+.55),(R(20),0,0),seed=3); tejas('Tj',5.4,2.6,TEJA(),g,(0,1.2,z+.55),(R(20),0,math.pi),seed=4); tubo('Cm',[(-2.9,1.2,z+.62),(0,1.2,z+.60),(2.9,1.2,z+.62)],.15,TEJA(),g); bl('Mu',(0,1.2,z/2-.1),(4.8,3.6,z-.2),pinta('Muro#e9a37e','#e9a37e',.85,.12,1.1,.35),g,.06)
    p=V((TJ[0]-.2,TJ[1]+1.2,z+.66)); l=lia(); l.root.location=p; l.pie(-1,(-.13,-.32,-.10)); l.pie(1,(.13,-.34,-.10)); l.cad.location[2]=.24; dm=None
    if farol: farolito(l,1,(.40,-.36,.08),14)
    if dom: dm=Domingo(); dm.root.location=p+V((.94,-.05,.02)); dm.root.scale=(1.1,)*3
    return l,dm,p,S
@toma('T11')
def _(d):
    l,dm,p,S=tejado(); K=Cam(); l.root.rotation_euler[2]=R(10); punto(tuple(p+V((-.7,-1.3,.9))),26,'#ffc890',.3); spot(tuple(p+V((1.5,1.5,2.5))),tuple(p+V((0,0,1))),160,'#8fa6ff',40,.3)
    def an(t):
        a=ss(.10,.45,t); vida(l,t,.5); l.tor.rotation_euler=(R(10+9*a),0,R(4)); l.cab.rotation_euler=(R(-4),R(6*a),R(-6+3*sn(t*2))); l.mira(kf(t,(0,-.9),(.35,.8,.15),(.75,0,.15)),-.1); l.cejas(.5,-.3); l.boc(.4,.15,.05); l.mano(-1,V((-.32,-.15,.05)).lerp(V((-.16,-.36,.50)),a),(-1,-.1,-.6)); l.mano(1,(.40,-.35,.27)); gvida(dm,t); dm.root.rotation_euler[2]=R(-20); dm.cab.rotation_euler=(R(4),0,R(-30)); dm.mira(-.5,0); K.va(t/d,((p.x-.25,p.y-3.1,p.z+1.05),(p.x+.18,p.y,p.z+.86),42),((p.x-.15,p.y-2.5,p.z+1.0),(p.x+.10,p.y,p.z+.90),44),(p.x,p.y-.4,p.z+.95),3,t=t,mano=.01)
    an.ex=.45; return an
@toma('T12')
def _(d):
    noche(); K=Cam(); C=[o for o in D.objects if o.name.startswith('Reloj')][0]; C.scale=(1.35,)*3; mn=[o for o in C.children if o.name.startswith('Man')]; cp=[o for o in D.objects if o.name.startswith('Camp') and o.type=='EMPTY']; bpy.context.view_layer.update(); c=C.matrix_world.translation.copy(); punto(tuple(c+V((-1.2,-2.0,.7))),60,'#ffd9a0',.4)
    def an(t):
        u=min(1,int(t*4+.999)/4/1.0); h=11.93+.07*u; mn[0].rotation_euler[1]=R(h/12*360+.0); mn[1].rotation_euler[1]=R((h%1 if h<12 else 1)*360+2.2*golpes(t,[.25*k for k in range(1,5)],20,16)); s=ss(1.0,1.1,t); 
        for i,o in enumerate(cp): o.rotation_euler[0]=R(26*s*sn((t-1.0)*7+i))
        K.va(t/d,((c.x+.75,c.y-3.7,c.z-.5),(c.x+.05,c.y,c.z+.18),36),((c.x+.55,c.y-3.4,c.z-.35),(c.x+.05,c.y,c.z+.42),33),(c.x,c.y,c.z),4,t=t,mano=.008)
    an.ex=.35; return an
@toma('T13')
def _(d):
    noche(); g,M,q=lunota((-1.2,-1.2),14,True); K=Cam(); ts=tocs('T13'); P_=polvo(tuple(M+V((0,-.2,1.1))),70,ts,esp=.55,cae=1.4,c='#cdbfa0'); do=Domingo(); do.root.location=(M.x+1.02,M.y-1.35,M.z-1.75); do.root.rotation_euler[2]=R(168); do.root.scale=(.95,)*3; bl('Cu',(M.x+.7,M.y-1.3,M.z-1.83),(3,.5,.14),TEJA(),None,.05); punto(tuple(M+V((.4,-1.9,-.2))),70,'#ffe6b0',.4); luz=mat('LunaM','#fff')
    def an(t):
        x=golpes(t,ts,16,9); g.location=M+V((0,-.075*abs(x),.02*x)); g.rotation_euler=(R(6+2.6*x),R(.8*x),R(14)); emi(luz,.33+.5*sum(pul(t,k,k+.03,.03,.2) for k in ts)); q.rotation_euler=(R(3*sn(t*2)+16*x),0,R(5*x)); P_(t); gvida(do,t); s=sum(pul(t,k,k+.05,.04,.2) for k in ts); do.root.location[2]=M.z-1.75+.16*s; palas(do,60*s); do.cab.rotation_euler=(R(-12-10*s),0,R(8)); sh=.03*x; K.va(t/d,((M.x+.5,M.y-5.6,M.z-.75),(M.x+.12,M.y,M.z-.42),36),((M.x+.35+sh,M.y-4.5,M.z-.65),(M.x+.10+sh,M.y,M.z-.36+sh),38),t=t,mano=.006)
    an.ex=.35; return an
@toma('T14')
def _(d):
    l,dm,p,S=tejado(); K=Cam(); l.root.rotation_euler[2]=R(-8); punto(tuple(p+V((-.9,-1.6,1.0))),40,'#ffd9a0',.3)
    def an(t):
        vida(l,t,2); a=ss(.05,.25,t); l.cab.rotation_euler=(R(-10),0,R(-12+6*sn(t*3))); l.mira(-.4,.8); l.cejas(1,-.5); l.boc(-.1,.7,.045); b=.5*ss(.0,.3,t); q=ss(.0,.28,t); dm.root.location=p+V((1.06-.12*q,-.05-.12*q,.02+.45*sn(math.pi*q)+.0*q)); dm.root.rotation_euler[2]=R(-20-20*q); dm.cab.rotation_euler=(R(20*q),0,R(-30*q)); dm.mira(-.3,.9); palas(dm,40*sn(math.pi*q)+6*abs(sn(t*30))*q); dm.root.rotation_euler[1]=R(1.6*sn(t*34)*q); l.mano(1,(.40,-.35,.27)); l.mano(-1,V((-.32,-.15,.05)).lerp(V((-.06,-.42,.20)),q),(-1,-.2,-.6)); K.va(t/d,((p.x+.1,p.y-3.2,p.z+.70),(p.x+.15,p.y,p.z+.78),42),((p.x+.1,p.y-2.9,p.z+.70),(p.x+.15,p.y,p.z+.80),42),t=t,mano=.014)
    an.ex=.45; return an
@toma('T15')
def _(d):
    E_=[(.0,-2.0),(-.9,-1.0),(.95,-.7),(-1.9,.4),(.1,.9),(1.9,1.0),(-.9,2.2),(2.6,3.0)]; noche(E_); K=Cam(); S=[lib._M['Est0']]; o=[q for q in D.objects if q.name.startswith('Estr')][0]; pl=[q for q in D.objects if q.name.startswith('Pt') and q.type=='LIGHT'][0]; H=zc(0,-2); o.scale=(1.5,)*3; c=V((0,-2.0,H-.42)); td=1.55; B=bocanada(tuple(c+V((0,-.1,.12))),(td,),6,'#8d8aa0',.10,vel=.15,sube=.6)
    def an(t):
        f=1 if t<.7 else (.25+.75*(sn(t*17)>-.2)) if t<td else 0; emi(S[0],9*f); pl.data.energy=14*f*1.6; o.rotation_euler=(0,R(6*sn(t*2)),0); B(t); K.va(t/d,((-1.0,-5.4,H-1.15),(.10,-1.6,H-.60),38),((-.55,-4.5,H-1.0),(.05,-1.7,H-.52),41),tuple(c),2.4,t=t,mano=.008)
    an.ex=.3; return an
@toma('T16')
def _(d):
    l,dm,p,S=tejado(); K=Cam(); l.root.rotation_euler[2]=R(186); dm.root.rotation_euler[2]=R(172); dm.root.location=p+V((1.12,-.05,.02))
    def an(t):
        vida(l,t); a=int(t*5)%3; l.mano(-1,(-.28+.12*a,-.36,.56+.04*sn(t*15)),(-1,.2,-.4)); l.cab.rotation_euler=(R(-22),0,R(-8+8*a)); gvida(dm,t); dm.cab.rotation_euler=(R(-25),0,R(8*a-8)); K.va(t/d,((p.x+.5,p.y-3.6,p.z+.65),(p.x+.35,p.y+3,p.z+2.2),23),((p.x+.4,p.y-3.2,p.z+.80),(p.x+.35,p.y+3,p.z+2.35),23),tuple(p+V((0,1.5,1))),6,t=t,mano=.01)
    an.ex=.5; return an
def puerta():
    noche(); casa(-3.6,-3.0,0,4.4,3.2,2.9,'#8fb9cc','#c8553f',2,True); X,Y=-3.6,-5.30; bl('Esc',(X,Y+.12,.10),(1.7,1.42,.2),pinta('Grada','#c79a80',.9),None,.03); be=berta(); be.root.location=(X+.15,Y,.2); l=lia(); l.root.location=(X-1.10,Y-1.20,0); l.root.rotation_euler[2]=R(142); dm=Domingo(); dm.root.location=(X-.05,Y-1.75,0); dm.root.rotation_euler[2]=R(160); dm.root.scale=(1.1,)*3
    fa=farolito(be,1,(.60,-.42,.12),30); punto((X-1.2,Y-1.8,2.3),46,'#ffcf98',.4); return be,l,dm,X,Y
@toma('T17')
def _(d):
    be,l,dm,X,Y=puerta(); K=Cam()
    def an(t):
        vida(be,t,1); be.root.rotation_euler[2]=R(-24); be.mano(-1,(-.58,-.14,.12),(-1,.6,0)); be.mano(1,(.60,-.40,.32)); be.cab.rotation_euler=(R(10),0,R(-6)); be.mira(-.3,-.6); vida(l,t); p=sn(t*9); l.mano(-1,(-.30,-.34,.42+.12*p),(-1,.1,-.5)); l.mano(1,(.30,-.36,.40-.10*p),(1,.1,-.5)); l.cab.rotation_euler=(R(-20),0,R(4*p)); l.boc(.3,.6,.05); gvida(dm,t); dm.cab.rotation_euler=(R(-24),0,0); K.va(t/d,((X-1.6,Y-5.2,1.25),(X-.25,Y,1.12),34),((X-1.35,Y-4.7,1.2),(X-.20,Y,1.15),34),t=t,mano=.01)
    an.ex=.4; return an
@toma('T18')
def _(d):
    be,l,dm,X,Y=puerta(); K=Cam(); be.root.rotation_euler[2]=R(-10); dm.root.location=(X-2.1,Y-1.7,0)
    def an(t):
        a=habla('T18',t); vida(be,t,1,.0); w=sn(t*17); be.mano(-1,(-.22+.07*w,-.46,.44),(-1,0,-.6)); be.mano(1,(.60,-.40,.32)); be.boc(-.8+.5*a,.35+1.5*a,.085); be.cejas(-.2-.6*a,1.5); be.parp(.20+.15*a); be.cab.rotation_euler=(R(8-7*a),R(5*sn(t*7)),R(-8+4*w)); be.mira(-.3,-.7); be.tor.rotation_euler=(R(8),R(2*w),0); K.va(t/d,((X-.65,Y-2.7,1.05),(X+.08,Y,1.52),38),((X-.55,Y-2.25,1.05),(X+.08,Y,1.55),38),t=t,mano=.012)
    an.ex=.4; return an
@toma('T19')
def _(d):
    be,l,dm,X,Y=puerta(); K=Cam(); e=escalera((0,0,-1.45),(0,0,1.45),.5); g=vac('Eg'); e.parent=g
    def an(t):
        x=X-.1+1.05*t; be.root.location=(x,Y-1.24,0); be.root.rotation_euler[2]=R(90); camina(be,t,3.0,.16,.07,manos=False); be.mano(1,(.52,-.05+.10*sn(t*9),.10)); be.mano(-1,(-.56,-.06,.36),(-1,.3,-.4)); g.location=(x+.05,Y-1.24-.56*1.28-.05,.78+.02*sn(t*18)); g.rotation_euler=(0,R(90+1.2*sn(t*9)),0); be.cab.rotation_euler=(R(-6),0,0); be.cejas(-.3,1.3)
        l.root.location=(X-2.15,Y-2.10,0); l.root.rotation_euler[2]=R(60); vida(l,t,3); l.cab.rotation_euler=(R(4),0,R(6)); l.boc(-1,0,.05); l.cejas(.9,-.9); l.mira(.4,.2); l.mano(-1,(-.29,-.05,0)); l.mano(1,(.29,-.05,0)); dm.root.location=(X-.85,Y-3.05,0); dm.root.rotation_euler[2]=R(50); c=ss(.1,.3,t)*(1-ss(1.0,1.2,t)); dm.cu.location[2]=.26-.03*c; dm.cab.location[2]=.27-.12*c; gvida(dm,t); dm.mira(.3,.9); K.pon((X-.85,Y-5.7+.2*t,1.2),(X-.55,Y-1,1.0),28)
    an.ex=.4; return an
@toma('T20')
def _(d):
    noche(); K=Cam(); l=lia(); dm=Domingo(); dm.root.scale=(1.1,)*3; C=['#c8553f','#2f7f7a','#d99a2f','#3c6ea5','#8a5a9a']; pila=vac('Pila'); sil=[silla(C[i],pila,(.03*sn(i*3),.03*cs(i*2),.50*i),(0,0,R(12*sn(i*5)))) for i in range(4)]
    ca=vac('Carro'); bl('Cb',(0,0,.24),(1.3,.8,.08),madera(),ca,.02); ru=[]
    for x in(-.4,.4):
        for y in(-.42,.42): w=vac('Ru',(x,y,.18),ca); cil('R',(0,0,0),.18,.07,madera('MadP','#6d4a35'),w,rot=(R(90),0,0)); bl('Rr',(0,0,0),(.30,.08,.04),madera(),w,.005); ru.append(w)
    for i in range(5): silla(C[(i+2)%5],ca,(-.35+.35*(i%3),-.12+.2*(i%2),.28+.46*(i//3)),(R(8*sn(i)),R(10*cs(i*2)),R(70*i)),.95,i)
    so=Tubo('Soga',pinta('Soga','#d8b06a',.9),None,10,8); lz=punto((0,0,0),90,'#ffcf98',.5)
    def an(t):
        x=-3.4+1.55*t; y=-3.6; l.root.location=(x,y,0); l.root.rotation_euler[2]=R(78); camina(l,t,3.6,.20,.10,0,4,False); by=.03*abs(sn(t*3.6*math.pi)); l.mano(-1,(-.27,-.50,.27)); l.mano(1,(.27,-.50,.27)); dx=.80; pila.location=(x+dx,y-.02,.62+by); pila.rotation_euler=(R(3*sn(t*5)),R(5*sn(t*6.3)),R(78)); l.cab.rotation_euler=(R(-4),R(10),R(-24)); l.mira(-.6,0); l.boc(.8,.5,.06); l.cejas(.2,.3)
        for i,s in enumerate(sil): s.rotation_euler[1]=R(3*i*sn(t*6.3+.4)); s.location[0]=.02*i*sn(t*6.3)
        X=x-1.55; dm.root.location=(X,y-.35,0); dm.root.rotation_euler[2]=R(90); gcamina(dm,t,7); dm.cu.rotation_euler[0]=R(16); palas(dm,20+15*abs(sn(t*20))); ca.location=(X-1.55,y-.30,.02*abs(sn(t*23))); ca.rotation_euler=(0,R(1.2*sn(t*19)),0); 
        for w in ru: w.rotation_euler[1]=t*1.55/.18
        so.pon([(X+.12,y-.35,.52),(X-.3,y-.36,.40),(X-.9,y-.32,.30)],[.02]*3); lz.location=(x-1.0,y-2.4,2.2); K.pon((x-1.5+.25*t,y-4.9,.80+.02*sn(t*7)),(x-1.05+.05*t,y,1.22),25,None,5)
    an.ex=.45; return an
@toma('T21')
def _(d):
    noche(); K=Cam(); y=-4.2; m=marimba(None,(0,y,0)); m.scale=(1.25,)*3; l=lia(); dm=Domingo(); dm.root.scale=(1.05,)*3; so=Tubo('Soga',pinta('Soga','#d8b06a',.9),None,10,8); lz=punto((0,y-2.2,2.4),90,'#ffcf98',.5); K_=[o for o in m.children if o.name.startswith('Tec')]; base=[o.location.z for o in K_]
    def an(t):
        x=-.5+.8*t; m.location=(x,y,.015*abs(sn(t*20))); l.root.location=(x+1.65,y-.05,0); l.root.rotation_euler[2]=R(84); camina(l,t,3.2,.16,.08,0,16,False); l.mano(-1,(-.12,.22,.20),(-1,.5,-.5)); l.mano(1,(.12,.20,.26),(1,.5,-.5)); l.cab.rotation_euler=(R(-8),0,R(-20)); l.boc(.9,.4,.06); so.pon([(x+1.42,y-.05,.68),(x+1.2,y-.02,.72),(x+1.0,y,.82)],[.022]*3)
        u=-.62+1.05*t; dm.root.location=(x+u*1.25,y,.90); dm.root.rotation_euler[2]=R(90-25); gcamina(dm,t,6,.09); dm.cab.rotation_euler[2]=R(-20)
        for i,o in enumerate(K_): k=abs((-.78+i*.111)-u)<.09; o.location.z=base[i]-(.018 if k else 0)
        lz.location=(x,y-2.4,2.2); K.pon((x+.30,y-4.6,1.0),(x+.42,y,1.22),27)
    an.ex=.45; return an
@toma('T22')
def _(d):
    noche(); K=Cam(); dm=Domingo(); p=V((-1.2,-3.6,0)); cil('Bar',tuple(p+V((0,0,.3))),.35,.6,madera(),nu=28); dm.root.location=p+V((0,0,.6)); dm.root.scale=(1.4,)*3; v=voz('T22')[1]; a0=v[0]+.05; b0=v[1]+.05; pl=pluma(None,(0,0,-99),0,pinta('PlumaO','#e9a24e'),.03,.11); B=bocanada(tuple(p+V((-.05,-.42,1.42))),(b0,),3,'#fbf4e6',.07,vel=.25); punto(tuple(p+V((-1,-1.7,1.9))),45,'#ffd6a0',.35); l=lia(); l.root.location=p+V((.95,.25,0)); l.root.rotation_euler[2]=R(-42)
    def an(t):
        gvida(dm,t); a=ss(a0-.35,a0,t)*(1-ss(b0,b0+.12,t)); f=ss(b0+.02,b0+.3,t); dm.root.rotation_euler[2]=R(-10); dm.cu.rotation_euler=(R(-20*a+4*f),R(1.5*sn(t*40)*a),0); dm.cab.rotation_euler=(R(-28*a+16*f),0,R(-34*f)); dm.cab.location=(0,-.075,.27+.06*a-.05*f); palas(dm,70*a); pico(dm,42*ss(a0-.05,a0+.1,t)*(1-ss(b0+.1,b0+.25,t))); dm.mira(.8*f*(1 if t<b0+.6 else -1),.5*a-.6*f); 
        for q,o,_ in dm.ojos: o.scale=(1,1,1-.85*a if t>a0 else 1)
        B(t); q=t-b0; pl.location=p+V((.25+.12*sn(q*5),-.35,1.55-.45*q)) if q>0 else V((0,0,-99)); pl.rotation_euler=(R(40*sn(q*5)),R(50*cs(q*5)),q)
        vida(l,t,1); l.cab.rotation_euler=(R(4),R(8),0); l.boc(.2-.9*f,.3*a,.05); l.cejas(.5+.4*a,-.5*f); l.mira(-.6,0); l.mano(-1,(-.12,-.32,.22+.02*a)); l.mano(1,(.12,-.33,.23)); K.va(t/d,((p.x-.55,p.y-3.5,1.15),(p.x+.22,p.y,1.02),40),((p.x-.45,p.y-3.0,1.15),(p.x+.18,p.y,1.06),41),tuple(p+V((0,-.2,1.2))),4,t=t,mano=.008)
    an.ex=.45; return an
def trepa(l,t,f=2.2):
    p=t*f*math.pi
    for s in(-1,1): q=p+(0 if s>0 else math.pi); l.pie(s,(s*.13,-.30,.16+.15*sn(q)),0,0); l.mano(s,(s*.30,-.42,.60-.16*sn(q)),(s,.1,-.4))
    l.tor.rotation_euler=(R(6),R(4*cs(p)),0); l.cab.rotation_euler=(R(-14),0,R(5*cs(p)))
@toma('T23')
def _(d):
    noche(nubes=()); K=Cam(); B=(-.4,-1.0); x,y,z,Z=torre(B); l=lia(); dm=Domingo(); dm.root.parent=l.cab; dm.root.location=(0,.02,.74); dm.root.scale=(.9,)*3; farolito(l,1,(.30,.28,.06),16); punto((B[0]-1.2,B[1]-2.5,7.6),60,'#ffcf98',.5)
    def an(t):
        u=t/d; zz=4.3+2.6*u; l.root.location=(x+.06,y-.98,zz); l.root.rotation_euler=(0,0,R(180)); trepa(l,t); k=int(t*2.4); q=t*2.4-k; dm.root.rotation_euler=(R(20),0,R(10*sn(t*2))); palas(dm,30*sn(math.pi*min(1,q*1.6))); gvida(dm,t); K.pon((3.1-.2*u,-6.6,4.9+3.0*u),(-1.05,2.0,5.4+2.8*u),27,(x,y,zz+.9),6)
    an.ex=.5; return an
@toma('T24')
def _(d):
    noche(nubes=((-.1,-2.95,1.95,.82),(-2.9,1.6,1.5,.95),(4.0,3.6,1.7,1.1),(-2.2,-.2,1.75,1.0),(2.4,-.2,1.8,1.0))); K=Cam(); H=zc(0,-1.6); l=lia(); dm=Domingo(); dm.root.parent=l.cab; dm.root.location=(0,.0,.74); dm.root.scale=(.9,)*3; B=bocanada((-.1,-1.75,H-1.55),(.30,.42),12,'#d6d2ee',.20,vel=.9); punto((-1.0,-3.4,H-.9),60,'#ffe0b0',.4)
    def an(t):
        u=1-(1-min(1,max(0,t-.15)/.6))**3; l.root.location=(-.1,-1.60,H-3.35+.86*u); l.root.rotation_euler[2]=R(-8); vida(l,t); l.mano(-1,(-.34,-.24,.48-.1*u)); l.mano(1,(.34,-.24,.50-.1*u)); l.cab.rotation_euler=(R(-10-8*u),0,R(12*sn(t*4))); l.boc(1.2,.8,.08); l.cejas(1,-.3); l.mira(0,.7); gvida(dm,t); dm.root.rotation_euler[1]=R(8*sn(t*12)*(1-ss(.6,1,t))); palas(dm,50*(1-ss(.7,1,t))); B(t); K.va(t/d,((-.6,-5.0,H-1.25),(-.05,-1.6,H-1.10),36),((-.45,-4.6,H-1.15),(-.05,-1.6,H-1.02),37),t=t,mano=.01)
    an.ex=.45; return an
def sin_respaldo(z):
    """la silla de arriba queda como banco: Lía está de pie encima"""
    bpy.context.view_layer.update()
    for o in list(D.objects):
        if o.type=='MESH' and o.name.split('.')[0] in('Re','Tr') and o.matrix_world.translation.z>z-.05 and o.matrix_world.translation.z<z+.9: o.hide_render=True
def cima(rl=-66,dx=0):
    B=(.1,-1.2); x,y,z,Z=torre(B); H=zc(*B); g,M,_=lunota((B[0]-1.6-dx,B[1]+.3),60); l=lia(); l.root.location=(x-.02,y-.02,z); l.root.rotation_euler=(0,0,R(rl)); dm=Domingo(); dm.root.location=(x+.84,y-.12,z-.02); dm.root.scale=(1.1,)*3; dm.root.rotation_euler[2]=R(-30); sin_respaldo(z); mesa('#c8553f',None,(x+.84,y-.10,z-.66),(0,0,R(-8)),(.62,.5,.64)); farolito(l); punto(tuple(M+V((1.1,-1.5,-.9))),110,'#ffe6b0',.5); spot((x+3,y-5,H-2.2),(x,y,H-3.4),420,'#9fb0ff',40,.5); return x,y,z,H,g,M,l,dm
@toma('T25')
def _(d):
    noche(); x,y,z,H,g,M,l,dm=cima(-66,.22); K=Cam(); lu=mat('LunaM','#fff'); tc=palabra('T25','toqu')+.30
    def an(t):
        a=ss(tc-.45,tc,t); vida(l,t); l.cab.rotation_euler=(R(-6),0,R(40-14*a)); l.mira(-.4,.2); l.cejas(.9,-.4); l.boc(.2,.6,.05); l.mano(1,V((.16,-.30,.26)).lerp(V((.10,-.70,.42)),a),(1,-.2,-.6)); l.mano(-1,(-.34,-.24,.10)); l.tor.rotation_euler=(R(3+6*a),0,0); gvida(dm,t); dm.cab.rotation_euler=(R(-6),0,R(-10)); dm.mira(-.5,.5); emi(lu,.33+.55*ss(tc,tc+.15,t)*(1-.6*ss(tc+.2,tc+.8,t))); K.va(t/d,((3.6,-5.4,H-1.05),(-.75,-.4,H-1.75),29),((2.6,-4.6,H-1.15),(-.85,-.6,H-1.40),33),(x,y,H-1.4),4,t=t,mano=.01)
    an.ex=.4; return an
@toma('T26')
def _(d):
    noche(); x,y,z,H,g,M,l,dm=cima(-60,.74); K=Cam(); b=vac('Bis0',M+(Matrix.Rotation(R(60),3,'Z')@V((-1.2,0,0)))); b.rotation_euler=(R(6),0,R(60)); bpy.context.view_layer.update(); g.parent=b; g.matrix_parent_inverse=b.matrix_world.inverted()
    # hueco con luz de adentro
    q=vac('Hue',M); q.rotation_euler=(R(6),0,R(60)); r=1.15; malla('Hu',[(0,.03,0)]+[(r*cs(tau*i/48),.03,r*sn(tau*i/48)) for i in range(48)],[(0,1+i,1+(i+1)%48) for i in range(48)],mat('Hueco3','#120c18',1),q); toro('HuA',(0,.0,0),r*1.02,.07,mat('Laton2','#c98f3f',.35,metal=.85),q,(R(90),0,0),nu=56)
    e=engrane(q,(.25,.0,-.25),.62,14,mat('EngO','#e0953a',.5,em=.5),.05); e2=engrane(q,(-.52,.0,.42),.40,10,mat('EngP','#4fb0a0',.5,em=.4),.05); so=[tubo('Sg',[(X,-.01,-.95+abs(X)*.3),(X,-.01,.95-abs(X)*.3)],.025,pinta('Soga','#d8b06a',.9),q,nu=6) for X in(-.12,.62)]
    d0=q.matrix_world; bpy.context.view_layer.update(); n=(Matrix.Rotation(R(60),3,'Z')@V((0,-1,0))); lz=punto(tuple(M+n*.55),0,'#ffbf60',.25); ry=rayo(tuple(M+n*.05),tuple(M+n*2.0),1.05,1.35,'#ffc870',.22,'RayoL'); rm=lib._M['RayoL']; mk=[k for k in rm.node_tree.nodes if k.type=='MATH' and k.operation=='MULTIPLY'][0]; v=voz('T26')[0]; ta=v[0]+.10; P_=polvo(tuple(M+V((0,0,1.1))),40,(ta,ta+.3),esp=.4,c='#cdbfa0')
    def an(t):
        u=ss(ta,ta+1.25,t); u=u*u*(3-2*u)*.4+u*.6; b.rotation_euler=(R(6),0,R(60-105*u)); lz.data.energy=190*u; mk.inputs[1].default_value=.10*u; e.rotation_euler[1]=t*.9; e2.rotation_euler[1]=-t*1.4; vida(l,t); l.cab.rotation_euler=(R(-5),0,R(26)); l.mira(-.5,.1); l.cejas(1,-.5); l.boc(.1,.6+.5*u,.055); l.mano(1,V((.10,-.70,.42)).lerp(V((.24,-.22,.40)),min(1,max(0,(t-ta+.12)/.22))),(1,-.2,-.6)); l.mano(-1,(-.34,-.24,.10)); l.tor.rotation_euler=(R(8-14*u-10*pul(u,.25,.75,.2)),0,0); gvida(dm,t); palas(dm,45*pul(t,ta+.2,ta+.7,.15)); dm.mira(-.6,.4); P_(t); K.va(t/d,((3.2,-4.7,H-1.45),(-.80,-.6,H-1.45),31),((2.7,-4.0,H-1.4),(-.85,-.65,H-1.35),33),(x-.5,y,H-1.4),4,t=t,mano=.01)
    an.ex=.4; return an
