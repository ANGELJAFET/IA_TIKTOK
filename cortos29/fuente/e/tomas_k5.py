"""Tomas G (el campanario) e I (el final)."""
from motor_k import *
from tomas_k1 import recuerdo,relleno
from tomas_k3 import arropa_
from tomas_k4 import en,Lp,Dp,Bp
from gente import camina,gcamina,pelo_corto
from tomas_k4 import pies_des
from base3 import bocanada
AZ='#3c6ea5'
def zap(g,c=AZ):
    """Lía con zapatos nuevos"""
    m=pinta('Bota'+c,c,.45,.12)
    for s,t,b in g.pi: b.data=b.data.copy(); b.data.materials[0]=m
    return g
def dong(ca,t,ts,a=24): ca.rotation_euler=(0,R(sum(a*sn((t-q)*5.6)*math.exp(-(t-q)*.9) for q in ts if t>=q)),0)
def AM(ex=.40): ALBA(ex); area((3,-8,7),(0,2,2),420,7,'#ffd9b8')
def cuelga_torre(k,y=.86,z=-.30): t,ca=campanario(k.cu,(0,y,z)); t.scale=(1/k.e,)*3; return t,ca
def tronco(x,y,rz=0,L=1.1,r=.22): g=vac('Tronco',(x,y,zp(x,y)+r-.05)); g.rotation_euler[2]=R(rz); loft('TroM',[(-L/2,.02,.02,0),(-L/2,r*.95,r*.95,0),(0,r,r,0),(L/2,r*.92,r*.92,0),(L/2,.02,.02,0)],madera('MadTr','#a89778'),g,26).rotation_euler=(0,R(90),0); return g
@toma('G01')
def _(d):
    AM(); K=Cam(); b=Bp(.18,-.2,-12); tronco(-.98,-.80,6,1.0,.17); D=D_(-.86,-.80,4,0); D.root.location[2]=zp(-.86,-.80)+.305; Q=[(panadero(),-2.2,1.7,175),(chente(),1.75,1.0,-170),(vecino(2,0,0),2.95,1.9,165),(vecino(3,0,0),-3.35,2.5,190)]; g=Lp(-1.55,.35,160); Q.append((g,-1.45,.45,170)); t_,ca=campanario(None,(3.6,17.5,-.4)); k=Cangrejo(3.1,desnudo=True); en(k,-1.2,12.5,-125); f=voz('G01')[0]
    def an(t):
        k_=hb('G01',t); j=.5+.5*sn(t*12); mir(b,t,2.4,cab=(-6+3*j,0,4*sn(t*6)),oj=(0,.0),cej=(1.1,-.2),bo=(-.6,.25+k_*.9,.075)); b.mano(1,(.72,-.10,.50+.06*j),(1,.1,-.2)); b.mano(-1,mundo_a_tor(b,V((-.76,-1.12,zp(-.86,-.80)+.70))),(-1,-.1,-.3)); en(b,.18,-.2,-12)
        for i,(q,x,y,rz) in enumerate(Q): u=ss(.25+.12*i,.70+.12*i,t); r1=rz*(1-u)+(8-5*i)*u; mir(q,t,i,cab=(2,0,0),oj=(0,0),cej=(1,-.6),bo=(-.2,.25*(1-u)+.06,.05)); en(q,x,y,r1); q.root.location[2]+=.06*sn(math.pi*u); w=ss(.8+.1*i,1.1+.1*i,t); [q.mano(s,lerp((s*.36*q.w,-.10,.05),(s*.20,-.47,.70),w),(s,-.4,-.2)) for s in(-1,1)]
        dv(D,t,1,(0,0,8*sn(t*5)),(0,0)); kv(k,t); K.va(t/d,((.0,-6.6,1.45),(-.10,.2,1.10),52),((-.02,-5.9,1.4),(-.18,.2,1.04),56),(0,-.6,1.2),5,t=t,mano=.005)
    return an
@toma('G02')
def _(d):
    AM(); K=Cam(); k=Cangrejo(3.1,desnudo=True); k.root.location=(.2,7.6,zp(.2,7.6)-.05); t_,ca=campanario(None,(.2,7.6+1.22*3.1,-.12)); Q=[(berta(),-2.6,-1.0,4),(panadero(),-1.05,-1.3,6),(chente(),.55,-1.2,-4),(vecino(2,0,0),2.0,-1.15,-8),(lia(),3.2,-1.35,-10)]; [en(q,x,y,rz) for q,x,y,rz in Q]; f=voz('G02')[0]
    def an(t):
        w=(.4+.6*max(0,sn(t*7)))*sn(t*41); t_.rotation_euler=(0,R(.55*w),0); dong(ca,t,(-.2,.5),7); kv(k,t,0,.2,.65*max(0,sn(t*7))); k.boc(-.2,.13); k.cu.location[2]+=.02*w; k.pinza(-1,(-.82,-.46,.20),(-.5,-.3,.8),16+8*w); k.pinza(1,(.76,-.46,.18),(.5,-.3,.8),16+8*w)
        for i,(q,x,y,rz) in enumerate(Q):
            u=pul(t,.55+.2*i,.8+.2*i,.12,.2) if i in(1,3,4) else 0; mir(q,t,i,cab=(3,0,(-1 if x>0 else 1)*-30*u),oj=((-1 if x>0 else 1)*-.8*u,0),cej=(.9,-.4),bo=(-.1,.12,.05)); manos(q,(-.33*q.w,-.12,.05),(.33*q.w,-.12,.05))
        K.va(t/d,((.45,-10.6,2.0),(.25,4,2.55),50),((.35,-9.9,1.9),(.25,4,2.65),50),(.2,2.5,1.8),9,t=t,mano=.004+.004*abs(w))
    return an
@toma('G03')
def _(d):
    AM(); K=Cam(); k=Cangrejo(3.1,desnudo=True); X0=1.0; k.root.location=(X0,3,zp(X0,3)-.05); k.root.rotation_euler[2]=R(-90); t_,ca=campanario(None,(X0+1.22*3.1,3,-.12)); t_.rotation_euler[2]=R(-90); q=Cangrejo(.62); con_lata(q); T=1.95; spot((-6,-5,3.4),(-1.5,2,.8),700,'#ffe0bc',40,.7); GR=[esfera('GrA',(0,0,-9),.02,mat('Gra','#e6d3a8',1.),None,nu=6,nv=5) for _ in range(26)]; rr=random.Random(3); Gq=[(rr.uniform(0,1.4),rr.uniform(-.3,.3),rr.uniform(.6,1.4),rr.uniform(.8,1.8)) for _ in GR]
    def an(t):
        u=ss(.0,T-.25,t); w=ss(T-.1,T+.15,t); e=w*sn(t*37); v=ss(d-.42,d-.12,t); x=-7.2+2.95*u+1.0*v; en(q,x,2.02,90); kv(q,t,1,0,.5*w-.02,0)
        if t<T-.2 or v>0: kcam(q,t,4.2,.13,.10)
        else:
            for s in(-1,1):
                for i in(0,1): q.pata(s,i,(s*(.72+.06*i),-.42+.46*i+.10+.03*sn(t*26+i*3+s),0))
        q.mira(.0,.5*(1-w)); q.boc(.3-1.0*w,.11); baja(q); q.pinza(-1,lerp((-.60,-.50,-.10),(-.20,-.72+.02*e,.10),w),(.15,-1,.25),8); q.cu.rotation_euler=(R(-7*w),0,R(2*e))
        k.root.location[0]=X0+1.05*v; kv(k,t,0,.2,.2+.4*w-.6*v); k.boc(-.3+.5*w,.12); k.mira(-.3+.0*w,-.8); k.pinza(-1,(-.31,-.74,-.33),(.0,-1,-.05),8+4*e); k.pinza(1,(.62,-.44,-.06),(.4,-.8,.2),18); k.cu.location[2]+=.008*e; t_.rotation_euler=(R(.35*e),0,R(-90)); dong(ca,t,(T+.3,),6)
        for o,(t0,dx,vz,vx) in zip(GR,Gq): z=t-T-t0*.9; o.location=(x-.3-vx*z*.8,2.02+dx,zp(x,2)+.05+vz*z-2.4*z*z) if z>0 and vz*z-2.4*z*z>-.05 else (0,0,-9)
        K.va(0,*[(tuple(lerp((-5.9,-5.2,.95),(-3.6,-6.6,1.25),ss(.2,T,t))),tuple(lerp((-6.2,2.0,.55),(-2.2,2.5,1.25),ss(.2,T,t))),46)]*2,lerp((-6.5,2,.4),(-4,2,.5),u),4.5,t=t,mano=.004+.004*w)
    return an
@toma('G04')
def _(d):
    AM(); K=Cam(); k=Cangrejo(3.1); k.root.location=(0,5,zp(0,5)-.05); t_,ca=campanario(None,(0,5+.86*3.1,-.15)); po=bocanada((0,4.6,.5),(.12,),26,'#ecd9ae',.55,3,2.6,.7); T=.12; DE=mat('DenT','#1a120c',1.); bl('DenP',(0,7.4,1.7),(3.4,.1,3.2),DE,None,0); [setattr(o,'hide_render',True) for s,i,p in k.pt for o in(p.o,)]
    for _,b,h,m in k.pz: [setattr(o,'hide_render',True) for o in [b.o]+list(h.children_recursive)]
    [setattr(o,'hide_render',True) for o in k.codo.values()]
    [palmera(None,(x,y,-.1),e,q) for x,y,e,q in((-8,14,1.4,2),(8.5,15,1.3,3))]
    def an(t):
        po(t); j=pul(t,T,T+.06,.06,.16); t_.location[2]=-.15+.35*j; t_.scale=(1+.03*j,1+.03*j,1-.04*pul(t,T+.2,T+.24,.06,.2)); dong(ca,t,(T+.1,),30); u=ss(1.0,1.35,t); k.root.location[1]=6.3-1.15*u; kv(k,t,0,0,1.02*(1-ss(1.15,1.3,t))-.05); k.cu.location[2]-=.30-.22*u; k.mira(.8*sn((t-1.3)*4)*ss(1.4,1.5,t),.1); k.boc(.9,.13); K.va(ss(.1,d,t),((1.5,-10.2,1.9),(.1,5,5.0),30),((.6,-6.6,1.7),(.0,5,2.55),40),(0,4,2),8,t=t,mano=.004+.03*pul(t,T,T+.1,.05,.3))
    return an
ORDEN=[(2.05,'caracol',con_tubo,16),(1.55,con_tubo,con_tinaco,-14),(1.15,con_tinaco,con_barril,14),(.86,con_barril,con_olla,-12),(.62,con_olla,con_lata,14)]
def cambio(d,i,orgullo=False,T=.24):
    """el cangrejo i cambia su concha vieja por la del que iba adelante"""
    AM(.46); K=Cam(); e,nueva,vieja,rz=ORDEN[i]; k=Cangrejo(e); k.root.location=(0,3,zp(0,3)-.02*e); a=set(D.objects); vieja(k); Vi=[o for o in D.objects if o not in a]; a=set(D.objects)
    if nueva=='caracol': caracol(k.cu,(.0,.10,.02),.98)
    else: nueva(k)
    Nu=[o for o in D.objects if o not in a and o.parent]; nn=[o for o in Nu if o.parent==k.cu][0]; s0=V(nn.scale); po=bocanada((0,3-.05*e,.45*e),(T-.02,),16,'#ecd9ae',.24*e,3+i,1.1*e,.3*e); area((-3*e,-4*e,4*e),(0,3,.5*e),160*e*e,2.4*e,'#ffe6c8')
    n=Cangrejo(ORDEN[i+1][0]) if i<4 else None
    if n: ORDEN[i+1][2](n); en(n,2.25*e*(1 if rz>0 else -1),3.5+.5*e,rz); baja(n)
    def an(t):
        po(t); b=t>=T+.03; [setattr(o,'hide_render',b) for o in Vi]; [setattr(o,'hide_render',not b) for o in Nu]; q=max(0,t-T-.03); r=.16*math.exp(-q*7)*cs(q*26) if b else 0; k.root.rotation_euler[2]=R(rz); kv(k,t,i*.4,0,(.5*pul(t,.02,.12,.05) if not b else -.10*ss(0,.2,q))); k.cu.location[2]=k.alto-.10*pul(t,.0,T,.12)+.06*r; nn.scale=s0*(1+.5*r); k.mira(-.7 if not b else .0,.1); k.boc(-.1 if not b else 1.0,.13)
        if orgullo and b: u=ss(.10,.30,q); k.pinza(-1,lerp((-.60,-.50,-.24),(-.82,-.40,.32),u),lerp((-.12,-.95,.1),(-.15,-.1,1),u),20+20*u*abs(sn(t*9))); k.pinza(1,lerp((.54,-.50,-.22),(.76,-.40,.30),u),lerp((.10,-.95,.05),(.15,-.1,1),u),20+20*u*abs(sn(t*9)))
        else: baja(k,.05*r)
        if n: kv(n,t,2); n.mira(-.6 if rz>0 else .6,.1)
        K.va(t/d,((-.55*e,3-6.0*e,1.15*e),(.42*e*(1 if rz>0 else -1),3,.60*e),58),((-.45*e,3-5.6*e,1.12*e),(.36*e*(1 if rz>0 else -1),3,.60*e),59),(0,3-.4*e,.7*e),5,t=t,mano=.004*e)
    return an
@toma('G05')
def _(d): return cambio(d,0)
@toma('G06')
def _(d): return cambio(d,1,T=.16)
@toma('G07')
def _(d): return cambio(d,2,T=.16)
@toma('G08')
def _(d): return cambio(d,3,T=.16)
@toma('G09')
def _(d): return cambio(d,4,True,T=.16)
@toma('G10')
def _(d):
    AM(.46); K=Cam(); r_=.225; D=Dp(-.42,0,34); q=vac('LatR'); l=lata(q,(0,0,0),r_,.46,(R(-90),0,0)); area((-2,-4,3),(0,0,.4),60,2,'#ffe6c8')
    def an(t):
        u=1-(1-min(1,t/1.25))**2.2; w=.05*sn(max(0,t-1.25)*9)*math.exp(-max(0,t-1.25)*4); x=1.75-1.62*u+w; q.location=(x,-.32,zp(x,-.1)+r_+.012); q.rotation_euler=(0,(x-.1)/r_,0); s=ss(1.2,1.35,t); dv(D,t,1,(6+10*s,0,14-26*s),(.5-.3*s,-.3*s),al=16*pul(t,1.2,1.3,.06,.2)); K.va(t/d,((.15,-3.5,.62),(.30,0,.36),66),((.05,-3.1,.58),(-.02,0,.36),68),(-.1,-.2,.4),3.6,t=t,mano=.003)
    return an
# ---------------- 9. final
def cargador(e,con,col,L,H,sem,pl,x,y,rz=0,ez=.62,top=.66):
    k=Cangrejo(e); con(k); k.root.location=(x,y,.05); k.root.rotation_euler[2]=R(rz); h=casa_suelta(L,H,col,sem,pl,ez); carga_casa(k,h); h.location=(0,.12,top); k.hh=h; return k
@toma('I01')
def _(d):
    DIA((0,1,2,3,4,5,6),torre=False); K=Cam(); A=[cargador(2.15,con_tubo,'rosa',3.2,2.6,2,'pv',.1,-1.2,4,.72,.72),cargador(1.9,con_tinaco,'azul',3.2,2.7,3,'pv',-.6,5.2,8,.66,.83),cargador(1.7,con_barril,'mel',3.0,2.6,6,'pv',.35,11.0,-4,.62,.76)]; G_=Cangrejo(3.1); G_.root.location=(-6.0,25,-.3); G_.root.rotation_euler[2]=R(10); t_,ca=cuelga_torre(G_); Q=[(lia(),-2.75,-5.4,120),(panadero(),2.75,-4.4,-132),(berta(),2.8,-1.9,-118),(vecino(2,0,0),-2.8,-3.6,112)]; [pon(q,x,y,rz,.145) for q,x,y,rz in Q]; pies=zap(Q[0][0])
    def an(t):
        for i,k in enumerate(A): f=2.0; kv(k,t,i); kcam(k,t+i*.3,f,.12,.09); k.root.location[1]=[-1.2,5.2,11.][i]-2*.12*f*k.e*t; k.mira(.2*sn(t+i),-.1); k.boc(1.,.13); k.pinza(-1,(-.80,-.38,.30),(-.02,.1,1),24); k.pinza(1,(.74,-.38,.28),(.02,.1,1),24); k.hh.rotation_euler=(0,R(1.6*sn((t+i*.3)*f*math.pi)),0)
        kv(G_,t); kcam(G_,t,1.2,.08,.05); dong(ca,t,(.4,),20)
        for i,(q,x,y,rz) in enumerate(Q): w=.10*sn(t*9+i); mir(q,t,i,cab=(-12,0,-8+16*ss(0,d,t)*(1 if x<0 else -1)),oj=(0,.4),cej=(.9,-.5),bo=(1,.3,.06)); q.mano(1,(.42*q.w,-.12+w,.72) if i in(0,2,3) else (.36*q.w,-.1,.05),(1,.1,-.2)); q.mano(-1,(-.36*q.w,-.1,.05)); q.root.location[2]=.145+(.07*abs(sn(t*6)) if i==0 else 0)
        K.va(t/d,((.35,-12.2,1.35),(-.1,0,2.55),42),((.30,-12.6,1.4),(-.1,0,2.6),42),(0,-3.6,1.8),8,t=t,mano=.005)
    return an
def zapc(c,s,e,p=None):
    """zapato de color c, tamaño e"""
    z=zapato(0,0,0,s,0,p); z.scale=(e,)*3; m=pinta('Bota'+c,c,.45,.12)
    for o in z.children:
        if o.name.startswith('ZpB'): o.data.materials[0]=m
    return z
@toma('I02')
def _(d):
    DIA(()); K=Cam(); L=[(berta(),-1.98,0.,'#e6a63e',1.25),(panadero(),-.76,.05,'#6b4630',1.15),(chente(),.36,0.,AZ,1.05),(lia(),1.46,-.05,'#d9552f',.92)]; Q=[]
    for i,(g,x,y,c,e) in enumerate(L): pon(g,x,-4.4+y,4-2*i); Q.append((g,x,-4.4+y,zapc(c,-1,e),zapc(c,1,e),e))
    nin=nina(); pon(nin,2.42,-4.45,-14); [pies_des(q) for q in [z[0] for z in L]+[nin]]
    T0=.55; P_=.95
    def an(t):
        c=max(0,(t-T0)/P_); n=int(c); u=ss(.10,.62,c-n) if t>T0 else 0
        for i,(g,x,y,za,zb,e) in enumerate(Q):
            w=g.w*g.root.scale[0]; mir(g,t,i,x,y,4-2*i,cab=(8,0,20*(1-2*0)*(.5 if u<.5 else .2)),oj=(.5,-.5),cej=(.6,-.4),bo=(.9,.08,.055))
            a=V((x+(.30*w if i<3 else .16),y-(.52 if i<3 else .60),.95*g.root.scale[0]*.72+.05)); nx=Q[i+1] if i<3 else None
            b=(V((nx[1]-(.20*nx[0].w*nx[0].root.scale[0] if i<2 else .14),nx[2]-(.54 if i<2 else .60),.95*nx[0].root.scale[0]*.72+.05)) if nx else V((2.28,-5.0,.66)))
            v=u if n==0 else 1.; p=a.lerp(b,v)+V((0,-.03,.10*sn(math.pi*v)))
            g.mano(1,mundo_a_tor(g,p.lerp(a,ss(.72,1,v) if n==0 else 1)+V((-.15,.12,0))),(1,-.1,-.4)); g.mano(-1,(-.30*g.w,-.20,.10))
            r_=0 if v<1 else 0
            za.location=p+V((-.075*e,-.02,-.08)); zb.location=p+V((.105*e,-.02,-.08)); za.rotation_euler=zb.rotation_euler=(R(6),0,R(-8))
        for i in range(1,4): g=Q[i][0]; v=u if n==0 else 1.; z=Q[i-1][3].location; pz_=ss(.55,.95,v); g.mano(-1,mundo_a_tor(g,lerp(V((Q[i][1]-.30*g.w*g.root.scale[0],Q[i][2]-.28,.50)),V(z)+V((.16,.14,.08)),pz_)),(-1,-.1,-.4))
        mir(nin,t,3,cab=(-6,0,-14),oj=(-.4,.1),cej=(1,-.5),bo=(1,.2,.05)); nin.mano(1,(.30,-.10,.05)); nin.mano(-1,mundo_a_tor(nin,lerp((2.22,-4.72,.45),V(Q[3][3].location)+V((.16,.14,.06)),ss(.55,.95,u if n==0 else 1))),(-1,-.1,-.4))
        K.va(ss(0,d,t),((-1.4,-9.0,1.45),(-.75,-4.4,1.02),52),((.9,-8.9,1.35),(.62,-4.4,.95),54),(.5*t-.5,-4.9,1),6,t=t,mano=.004)
    return an
def monitos(g):
    pelo_corto(g)
    for s in(-1,1): esfera('Mono',(s*.27,.05,.74),(.135,.13,.125),g.Pe,g.cab); toro('MonoL',(s*.235,.05,.665),.075,.024,pinta('ListN','#e8564c',.6),g.cab,(0,s*R(24),0),nu=20,nv=8); esfera('Fle',(s*.13,-.245,.53),(.15,.085,.09),g.Pe,g.cab)
def nina(): g=Muneco('Nina','#a86d47','#241815','#f2b63c',None,'#d9552f',.80,.95,monitos,tela('FaC','cuadros.png')); return g
@toma('I03')
def _(d):
    DIA(()); K=Cam(); g=nina(); l=zap(L_(-1.0,-4.25,34)); f=voz('I03')
    def an(t):
        T=.55; q=0; z=0
        for t0,h,du in((.45,.34,.48),(1.05,.26,.42),(1.6,.18,.36)):
            v=(t-t0)/du
            if 0<v<1: z=h*4*v*(1-v)
        s=z/.34; mir(g,t,2.4,.28,-4.9,-8,.045+z,cab=(14-20*min(1,s*2+ss(.4,.5,t)),0,4*sn(t*4)),oj=(0,-.7*(1-ss(.3,.45,t))),cej=(.8,-.5),bo=(1.1,.25+.3*s,.065)); agacha(g,-.03*min(1,s*3)+.05*pul(t,.32,.42,.08,.05),0,-.02) if s<=0 else [g.pie(k,(k*(.115+.05*s),-.02,-.02),k*R(8),R(18*s)) for k in(-1,1)]; g.mano(-1,(-.38-.06*s,-.10,.12+.42*s)); g.mano(1,(.38+.06*s,-.10,.12+.42*s))
        w=abs(sn(t*8)); mir(l,t,1,cab=(4,0,12),oj=(.5,-.2),cej=(.7,-.5),bo=(1.1,.1,.06)); l.mano(-1,(-.07-.10*w,-.40,.26),(-1,-.1,-.3)); l.mano(1,(.07+.10*w,-.40,.26),(1,-.1,-.3)); K.va(t/d,((.10,-8.4,.85),(-.20,-4.6,.86),52),((.12,-7.9,.80),(-.12,-4.6,.84),54),(.2,-5,.6),4,t=t,mano=.004)
    return an
@toma('I04')
def _(d):
    recuerdo(False); K=Cam(); M=puerta_marco(rayas=6,remiendo=True); repisa(1.42,-.20,0,caracolito=True); g=zap(L_(-.20,-.60,2,0)); b=berta(); b.root.location=(-1.75,-.92,0); lp=lapiz(None,(0,0,0)); f=voz('I04'); T=f[1][0]; H=1.50; r=rayita(M,(-.56,-.083,H),5)
    def an(t):
        k=hq('I04','lia',t); k2=hq('I04','berta',t); u=ss(.2,.6,t)*(1-ss(T+.5,T+.75,t)); w=.045*sn(t*9)*pul(t,T+1.0,T+1.7,.1); mir(g,t,2.2,-.20,-.60,2,.085*u,cab=(-3-2*u,0,-4+10*ss(T+.5,T+.8,t)),oj=(-.2*ss(T,T+.2,t),.5*(1-ss(T,T+.2,t))),cej=(.6+.5*pul(t,T+.4,T+1,.1),-.5),bo=(.9,k*.8,.06)); [g.pie(s,(s*.105,0,-.055*u),s*R(6),R(34*u)) for s in(-1,1)]; manos(g,(-.27,-.12,.0),(.29,-.08,.0))
        h=V((-.66+w,-.29,H+.12-.06*ss(T+.7,T+.95,t))); h=lerp((-1.05,-.80,1.30),h,ss(.3,.9,t)); mir(b,t,1,-1.75,-.92,62,cab=(8,0,10-6*ss(T,T+.2,t)),oj=(.2,-.2),cej=(.2,.8-1.2*ss(T+.2,T+.6,t)),bo=(-.3+.8*ss(T+1.6,T+2,t),.05+k2*.85,.065)); b.mano(1,mundo_a_tor(b,h+V((-.03,-.02,.02))),(.5,-.5,-.6)); b.mano(-1,(-.52,-.16,.08)); lp.location=h+V((.06,.19,-.065)); lp.rotation_euler=(R(58),R(-14),0); r.scale=(max(.01,ss(T+1.0,T+1.6,t)),1,1.5); K.va(t/d,((-.10,-4.9,1.42),(-.15,-.2,1.12),50),((-.25,-4.4,1.42),(-.30,-.2,1.20),54),(-.6,-.7,1.2),4.5,t=t,mano=.003)
    return an
@toma('I05')
def _(d):
    AM(.42); K=Cam(); k=Cangrejo(3.1); k.root.location=(0,5,zp(0,5)-.05); t_,ca=campanario(None,(0,5+.86*3.1,-.12)); yF=5+.86*3.1-2.2-.08; m=mesita(1.98,yF-.72,0,'#3c6ea5',(.95,.85,.86)); m.location[2]=zp(1.75,yF-.7)-.02; zt=m.location[2]+.875; g=zap(L_(2.05,yF-.66,170,zt)); lp=lapiz(None,(0,0,0)); D=D_(2.95,yF-2.1,140,zp(2.95,yF-2.1)); dd=2.32; Rj=vac('RjG',(1.575,yF-.006,dd)); tubo('RayM',[(-.12,0,.002),(0,-.004,-.004),(.12,0,.004)],.013,mat('Lapiz','#2b2624',.9),Rj,nu=6); bl('DenP',(0,7.4,1.7),(3.4,.1,3.2),mat('DenT','#1a120c',1.),None,0)
    for s,i,p in k.pt: p.o.hide_render=True
    def an(t):
        j=ss(.2,.7,t); kv(k,t,0,0,-.06); k.cu.location[2]=k.alto-.30+.05*j; k.mira(.6,.8*j); k.boc(1.,.12); k.pinza(-1,(-.62,-.62,-.12),(-.1,-.9,.25),20); k.pinza(1,(.42,-.56,-.26),(-.55,-.8,-.05),14); k.cu.rotation_euler=(R(-3*j),0,0); w=.10*sn(t*8)*pul(t,1.0,2.0,.12); h=V((1.60+w,yF-.10,dd)); mir(g,t,1,cab=(-6,0,4),oj=(-.1,.4),cej=(.6,-.4),bo=(1.,.1,.055)); g.mano(1,mundo_a_tor(g,h+V((.05,-.22,.04))),(1,-.1,-.3)); g.mano(-1,(-.34,-.10,.02)); lp.location=h+V((.0,.085,-.0)); lp.rotation_euler=(R(72),R(10),0); lp.scale=(1.25,)*3; Rj.scale=(max(.01,ss(1.0,1.8,t)),1,1); dv(D,t,1,(-14,0,10*sn(t*1.5)),(0,.6)); dong(ca,t,(1.9,),12); K.va(t/d,((3.7,-2.0,1.95),(.95,5,1.72),46),((3.5,-1.4,2.0),(1.0,5,1.82),49),(1.3,yF-.5,1.9),7,t=t,mano=.004)
    return an
@toma('I06')
def _(d):
    AM(.40); K=Cam(); k=Cangrejo(3.1); t_,ca=cuelga_torre(k); F=[(8.4,2.05,'caracol'),(13.0,1.55,con_tubo),(17.6,1.15,con_tinaco),(21.0,.86,con_barril),(23.4,.62,con_olla)]; C=[]
    for i,(x,e,q) in enumerate(F): c=Cangrejo(e); caracol(c.cu,(.0,.10,.02),.98) if q=='caracol' else q(c); baja(c); C.append((c,x,e))
    def an(t):
        x=-1.2-1.0*t; y=8.2+.15*t; en(k,x,y,-62,-.05); kv(k,t); kcam(k,t,1.3,.12,.07); k.mira(.3,.1); k.boc(1.,.13); k.pinza(-1,(-.60,-.55,-.12),(-.2,-.8,.4),24); k.pinza(1,(.54,-.52,-.14),(.1,-.8,.4),24); dong(ca,t,(-.5,1.3),26)
        for i,(c,x0,e) in enumerate(C): en(c,x0-1.0*t,8.6+.35*i,-64); kv(c,t,i); kcam(c,t+i*.2,1.0/(.26*e),.13,.09); c.mira(.2,.1); c.boc(1.,.13)
        K.va(t/d,((2.9,-10.6,1.5),(2.5,8,4.45),42),((2.4,-10.6,1.6),(1.9,8,4.45),42),(-1,7,3),9,t=t,mano=.004)
    return an
def en_lata(x,y,z,rz=0,r=.33,L=.34):
    """Domingo sentado en la lata, como en su nido"""
    q=lata(None,(x,y,z+L),r,L,(R(180),0,0)); d=D_(x,y,rz,z+L-.20); [setattr(o,'hide_render',True) for _,p_ in d.pat for o in p_.children]; return d,q
@toma('I07')
def _(d):
    DIA(()); K=Cam(); x,y=.38,-4.75; D,q=en_lata(x,y,.05,-42); g=zap(L_(-.62,-4.72,80))
    def an(t):
        w=(max(0,sn(t*6.4))**2)*ss(.25,.5,t); s=.010*sn(t*50)*w; ti=5*w; q.location=(x-.02*w+s,y,.05+.34); q.rotation_euler=(R(180),R(ti),0); D.root.location=(x-.02*w+s-.02*w,y,.05+.34-.20); D.root.rotation_euler[1]=R(-ti*.8); dv(D,t,1,(-6-4*w,0,-10-22*ss(1.2,1.5,t)),(-.2,.0),al=None); ojd(D,.55 if t>.8 else 0)
        mir(g,t,2,-.62-.05*w,-4.72,80,cab=(-2-10*w,0,10),oj=(.1,-.4),cej=(.3,1.1*w),bo=(-.4,.05+.12*w,.05)); agacha(g,.10,.16,-.10); g.tor.rotation_euler=(R(12-20*w),0,0); M=q.location; g.mano(-1,mundo_a_tor(g,V((M.x-.385,y-.17,.33))),(-1,.1,-.3)); g.mano(1,mundo_a_tor(g,V((M.x-.385,y+.17,.33))),(1,.1,-.3)); K.va(t/d,((-.05,-8.0,.95),(-.08,-4.7,.70),58),((-.02,-7.6,.92),(-.05,-4.7,.72),60),(0,-5,.6),4,t=t,mano=.004)
    return an
def abre_casas(a=104):
    """abre las puertas de todas las casas, con luz adentro"""
    lz=mat('LuzPu','#ffbe6e',.5,em=1.5); V_=[o for o in lib.S.collection.objects if o.name.startswith('VanoP')]
    for v in V_:
        bpy.context.view_layer.update(); c=v.matrix_world.translation; s=1 if c.x>0 else -1; v.data=v.data.copy(); v.data.materials.clear(); v.data.materials.append(lz); punto((c.x-s*.75,c.y,1.5),26,'#ffb765',.3)
        for o in lib.S.collection.objects:
            if o.name.split('.')[0] in('Hoja','Tablero') and o.parent is None and abs(o.location.y-c.y)<.56 and o.location.x*s>0:
                q=1 if o.location.y>c.y else -1; hx,hy=s*(AN+AC)-s*.10,c.y+q*.56; an_=-s*q*R(a)*-1; dx,dy=o.location.x-s*(AN+AC)+s*.02,o.location.y-hy; co,si=cs(an_),sn(an_); o.location=(hx+co*dx-si*dy,hy+si*dx+co*dy,o.location.z); o.rotation_euler[2]+=an_
def camas_calle():
    Q=[]; L=[(berta(),-1.15,-6.4,1.62,.36,14,.06,TELAS[2]),(panadero(),.95,-6.3,1.42,.33,8,.10,TELAS[0]),(gorrito(chente(),'#4a6fa0'),-1.25,-3.1,1.12,.25,20,0,TELAS[1]),(gorrito(vecino(2,0,0),'#b5503c'),.15,-3.0,1.10,.25,20,0,TELAS[4]),(vecino(3,0,0,alto=1.02),1.5,-3.1,1.04,.25,20,0,TELAS[3]),(lia(),-1.2,.05,1.0,.235,20,0,('#3f8f8a','#f3e6c8')),(nina(),.05,.05,.92,.22,20,0,TELAS[5]),(gorrito(vecino(4,0,0),'#5f8a4f','#efe6cc'),1.35,.35,1.12,.25,20,0,TELAS[1])]
    for g,x,y,W,dp,cb,ru,te in L: Q.append(Durm(g,x,y,0,.03,W,None,te,dp,cb,rul=ru))
    return Q
@toma('I08')
def _(d):
    NOCHE((),1.05,torre=False); K=Cam(); Q=camas_calle(); abre_casas(); area((0,-14,9),(0,-3,1),520,7,'#9fb4f2'); G_=Cangrejo(3.1); G_.root.location=(-2.2,24,-.3); G_.root.rotation_euler[2]=R(14); t_,ca=cuelga_torre(G_); [farola_suelo(x,y,60) for x,y in((-2.3,-4.7),(2.35,-1.6))]
    def an(t):
        for i,q in enumerate(Q): q.pon(t,i*1.3,1,(-10,8,-12,14,-8,4,9,-6)[i],(.8,.05,.05))
        dong(ca,t,(-.4,),16); K.va(t/d,((.35,-15.6,6.0),(.05,-2.6,.9),40),((.30,-14.9,5.4),(.05,-2.0,1.15),40),(0,-4,.8),11,t=t,mano=.004)
    an.fijas=[Q[5].g]; return an
@toma('I09')
def _(d):
    NOCHE((),1.0,torre=False,luna=(-.10,1,.36)); K=Cam(); G_=Cangrejo(3.1); G_.root.location=(-1.6,23,-.3); G_.root.rotation_euler[2]=R(12); t_,ca=cuelga_torre(G_); area((0,-6,9),(0,6,1),420,7,'#9fb4f2')
    def an(t): kv(G_,t); kcam(G_,t,.8,.05,.03); dong(ca,t,(.1,1.5),28); K.va(ss(-.3,d+.2,t),((.6,-5.5,1.9),(-.7,14,3.9),38),((.5,-5.0,2.0),(-.9,14,6.2),38),(-1,18,5),11,t=t,mano=.004)
    return an
@toma('I10')
def _(d): NOCHE((),1.2); relleno(1.1); return arropa_(d,1,1.75,(((2.75,-6.95,2.35),(1.92,-3.75,1.10),54),((2.58,-6.3,2.30),(1.94,-3.66,1.15),62)))
def babero(q,r=.33):
    """la servilleta colgada del borde de la lata, por fuera"""
    v=[];uv=[];N=18
    for j in range(N):
        for i in range(N): a=(i/(N-1)-.5)*1.25; z=-.022+.24*j/(N-1); rr=r+.022+.006*sn(9*a)*(j/(N-1)); v.append((rr*sn(a),rr*cs(a),z)); uv.append((i/(N-1)*.8,j/(N-1)*.5))
    o=malla('Serv',v,rejilla(N,N,False),telaC('TelServ','#d9463b','#fbf4e4',4),q,uv); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.008; s.offset=0; return o
@toma('I11')
def _(d):
    NOCHE((),1.0,torre=False); K=Cam(); x,y=1.15,-4.9; D,q=en_lata(x,y,.05,-18); babero(q); farola_suelo(2.05,-4.45,90); relleno(1.3); G_=Cangrejo(3.1); G_.root.location=(-4.4,25,-.3); t_,ca=cuelga_torre(G_)
    def an(t):
        u=ss(.2,.8,t); r=sn(t*1.8); dv(D,t,1,(14*u+3*r,0,-16*u),(0,-.4)); ojd(D,.3+.7*u); D.cu.scale=(1+.012*r,)*3; dong(ca,t,(.9,2.6),22); K.va(ss(0,2.2,t),((.55,-7.4,.92),(.66,-4.6,.66),62),((.30,-7.8,1.02),(.30,-4.6,.78),58),(x,y,.6),3.6,t=t,mano=.002)
    return an
