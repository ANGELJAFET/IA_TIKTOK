"""Mi gallo se tragó el sol: 45 tomas."""
from tomas_c import *
from gallo import *
import base3 as _B3, render as _R
EXA=[.95]
def _listo(sal,w,h,n,ex=0):
    S=lib.S; S.world.cycles.sampling_method='MANUAL'; S.world.cycles.sample_map_resolution=256; _R.listo(sal,w,h,n,EXA[0],'AgX - Punchy')
_B3.listo=_listo
F=1.35; ZD=.07; ZP=.045
def N(k=1.,ama=0.,ex=.95,**kw): EXA[0]=ex; kw.setdefault('noche',False); kw.setdefault('vol',True); return noche_calle(k,1.,ama,**kw)
def Dm(x,y,rz=0,e=F,z=ZD,k=6.,luz=46,empolla=True,nada=False):
    d=Domingo(); d.root.location=(x,y,z); d.root.rotation_euler[2]=R(rz); d.root.scale=(e,)*3
    if not nada: panza(d,k,luz=luz); d.esponja(1 if empolla else 0); d.brilla(1 if empolla else 0)
    return d
def dv(d,t,s=0,cab=(0,0,0),m=(0,0),al=None,br=None):
    """vida del gallo; al: alas; br: brillo"""
    gvida(d,t,s); d.cab.rotation_euler=tuple(R(a) for a in cab); d.mira(*m)
    if al is not None: palas(d,al)
    if br is not None: d.brilla(br*(1+.07*sn(t*3.1+s)))
TZ={'B24':(24,28),'B42':(34,24),'B08':(-14,10),'B15':(34,20),}; TZ0=(float(os.environ.get('TX','0')),float(os.environ.get('TY','14')))
_vida=vida
def vida(g,t,s=0,k=1):
    """como siempre, y además aparta las trenzas de los brazos"""
    _vida(g,t,s,k); a,b=TZ.get(sys.argv[1] if sys.argv[0].startswith('tomas') else globals().get('id_',''),TZ0)
    for q,tr in getattr(g,'trenzas',[]): tr.rotation_euler=(tr.rotation_euler[0]+R(a),tr.rotation_euler[1]-q*R(b),0)
def ojg(d,k):
    if not hasattr(d,'cerr'): d.cerr=[tubo('CerrG',[(s*.072+q*.040*cs(R(28)),-.098-.022+abs(q)**2*.012+s*q*.040*sn(R(28)),.128-.014*(1-q*q)) for q in(-1,-.5,0,.5,1)],[.004,.007,.008,.007,.004],mat('Pestana','#1c1214',.5),d.cab,nu=8,nr=16) for s in(-1,1)]
    f=k>.86
    for _,o,_p in d.ojos:
        o.scale=(1,1,max(.07,1-k)); [setattr(q,'hide_render',f) for q in o.children_recursive]
    for c in d.cerr: c.hide_render=not f
def manos(g,a,b): g.mano(-1,a); g.mano(1,b)
def mir(g,t,s=0,rz=0,cab=(0,0,0),oj=(0,0),cej=(0,0),bo=(.4,0,.06),x=0,y=0,z=ZP): vida(g,t,s); pon(g,x,y,rz,z,cab,oj,cej,bo)
def corro(quien='bpvw'):
    """la gente alrededor, como en la imagen aprobada"""
    G_={}
    if 'b' in quien: b=G_['b']=pon(berta(),1.16,-2.45,-24,ZP,(12,0,-4),(-.3,-.7),(.6,-.3),(-.3,.8,.055)); manos(b,(-.42,-.12,.12),(.42,-.12,.12))
    if 'p' in quien: G_['p']=pon(panadero(),-1.05,-1.7,24,ZP,(10,0,0),(.2,-.7),(1,-.6),(-.2,.6,.05)); manos(G_['p'],(-.47,-.10,.08),(.47,-.10,.08))
    if 'v' in quien: G_['v']=pon(vecino(1,0,0),.35,-1.5,-6,ZP,(8,0,0),(0,-.7),(1,-.6),(-.2,.6,.05))
    if 'w' in quien: G_['w']=pon(vecino(4,0,0),1.75,-.9,-20,ZP,(8,0,0),(0,-.6),(1,-.6),(-.2,.4,.05)); manos(G_['w'],(-.39,-.08,.06),(.39,-.08,.06))
    return G_
def agacha(g,h=.19,ab=.10,ade=-.10):
    """en cuclillas: baja la cadera y dobla las rodillas"""
    g.cad.location[2]=.40-h
    for s in(-1,1): g.pie(s,(s*(.115+ab*.3),ade,0),s*R(10))
def rueda(h,x,y,k,ang,ov=1.,suelo=.045):
    """el sol rodando: k escala, ov 0 redondo 1 huevo"""
    r=h.r*k; z=1/1.18+(1-1/1.18)*ov; h.es.scale=(h.e0[0],h.e0[1],h.e0[2]*z); h.es.rotation_euler=(R(ang),0,0); a=R(ang); hz=((r*1.18*z*cs(a))**2+(r*sn(a))**2)**.5; h.q.scale=(k,)*3; h.q.location=(x,y,suelo+hz)
# ---------------- 1. el gancho
@toma('B01')
def _(d):
    N(); K=Cam(); D_=Dm(0,-4.0,-8); G_=corro(); g=pon(lia(),-.83,-3.62,40); manos(g,(-.17,-.31,.30),(.17,-.31,.30))
    def an(t):
        dv(D_,t,1.6,(4,0,6+10*sn(t*2.2)),(.1+.5*sn(t*2.2),-.1),br=1.0+.9*pul(t,0,.12,.05,.5)); mir(g,t,1,40,(10,0,8),(.4,-.6),(1,-.8),(-.3,.7,.05),-.83,-3.62)
        for i,q in enumerate(G_.values()): vida(q,t,2+i); q.cab.rotation_euler[0]=R(10+2*sn(t*2+i))
        K.va(t/d,((.20,-7.3,1.24),(.07,-2,1.32),28),((.16,-6.75,1.16),(.04,-2,1.22),27),(0,-4.0,.6),5,t=t,mano=.006)
    return an
@toma('B02')
def _(d):
    N(); K=Cam(); D_=Dm(.66,-4.32,-14); g=pon(lia(),-.34,-3.9,6); manos(g,(-.20,-.30,.10),(.20,-.30,.10))
    def an(t):
        k=hb('B02',t); dv(D_,t,.4,(2,0,-22*ss(.7,1.0,t)),(-.6*ss(.7,1,t),.4),br=1); mir(g,t,0,6,(2-4*pul(t,.75,1.5),6*sn(t*1.6),-2),(.15*ss(.0,.2,t),0),(.5+.5*pul(t,.75,1.3),-.2),(.5,k*.75,.06),-.34,-3.9)
        K.va(t/d,((.04,-6.2,1.05),(-.22,-3.9,1.03),43),((.02,-6.0,1.08),(-.25,-3.9,1.08),45),(-.28,-4.2,1.2),3.4,t=t,mano=.006)
    return an
# ---------------- 2. el sol baja
@toma('B03')
def _(d):
    C=N(1.2,.95,.45); K=Cam(); s=Huevo((30,700,150),52,2.6,0)
    def an(t):
        u=t/d; q=u*u*.6+.4*u; s.q.location=(51,700,203-84*q); s.es.scale=(52,52,52); C['amanece'](.95-.35*u); K.va(u,((0,16.5,7.4),(26,420,86),34),((0,16.8,7.2),(28,420,80),36),(30,420,90),8,lin_=True)
    return an
@toma('B04')
def _(d):
    C=N(1.,.6,.55); K=Cam(); h=huevo((0,18,1),.125,2.2,34)
    def an(t):
        u=.06+.94*min(1,t/d); y=19-19.2*(u**.9); k=max(1,(1.55*(1-u)**1.1+.13)/.125-.04); rueda(h,.10*sn(u*5),y,k,-t*(520/max(.6,k*.32)),ss(.8,1,u),.05); h.pon(1.)
        for l,w in zip(h.pt,(1,.7,.7)): l.data.shadow_soft_size=h.r*k; l.data.energy=(34+520*(1-u)**1.3)*w
        C['amanece'](.6-.42*u); EXA[0]=.55+.30*u; K.va(u,((.25,-6.3,1.0),(0,6,1.75),27),((.12,-6.0,.62),(.0,-2,.74),31),tuple(h.q.location),5)
    return an
E5=(-.26,-4.22); D5=(.50,-4.0)
@toma('B05')
def _(d):
    N(1.,.18,.85); K=Cam(); h=huevo((0,0,1),.125,2.1,34); D_=Dm(*D5,-62,empolla=False)
    def an(t):
        u=1-(1-min(1,t/1.35))**2; y=.1+(E5[1]-.1)*u; x=-.12+(E5[0]+.12)*u-.25*sn(u*math.pi); ang=-(.1-y)/.135*57.3; f_=-(.1-E5[1])/.135*57.3; w=round(f_/180)*180-f_; ang+=w*u+13*sn((t-1.35)*11)*math.exp(-(t-1.35)*4)*(t>1.35); rueda(h,x,y,1,ang)
        dv(D_,t,1.5,(10*ss(1.0,1.4,t)-4,0,-14+10*ss(.3,1.3,t)),(-.4,-.6*ss(.6,1.2,t)),al=8*pul(t,.9,1.3,.1)); K.va(t/d,((.12,-7.1,.62),(.06,-3.2,.72),36),((.10,-6.6,.52),(.10,-3.6,.60),38),(0,-4.1,.4),4,t=t,mano=.005)
    return an
@toma('B06')
def _(d):
    N(1.,.14,.88); K=Cam(); h=huevo((0,0,1),.125,2.1,34); D_=Dm(*D5,-62,empolla=False); rueda(h,*E5,1,0)
    def an(t):
        a=ss(.15,.32,t)-2*ss(.55,.72,t); dv(D_,t,2.9,(24,26*a,-6),(-.3,-.9)); K.va(t/d,((-.05,-6.1,.62),(.10,-4,.66),41),((-.02,-5.95,.60),(.10,-4,.64),42),(.35,-4.2,.8),3.6,t=t,mano=.004)
    return an
@toma('B07')
def _(d):
    C=N(1.,.14,.9); K=Cam(); h=huevo((0,0,1),.125,2.1,34); D_=Dm(*D5,-62,empolla=False); rueda(h,*E5,1,0); X1=(E5[0],E5[1]+.165)
    def an(t):
        u=ss(.06,.62,t); q=min(1,max(0,(t-.06)/.56)); x=D5[0]+(X1[0]-D5[0])*u; y=D5[1]+.14*sn(math.pi*q)+(X1[1]-D5[1])*u; D_.root.location=(x,y,ZD+.44*4*q*(1-q)); D_.root.rotation_euler[2]=R(-62+62*u)
        a=ss(.04,.20,t); e=ss(.60,.80,t); D_.esponja(e,a); dv(D_,t,1.5,(14-10*e,0,0),(0,-.7+.7*e),al=70*pul(t,.10,.55,.1)*abs(sn(t*26))+6); D_.cu.location[2]=.26+.14*a-.02*pul(t,.62,.70,.05)
        n=ss(.62,.74,t); h.pon(1-n); D_.brilla(.95*ss(.92,1.25,t)); C['amanece'](.14*(1-n)); EXA[0]=.9-.5*pul(t,.72,.86,.1)
        K.va(t/d,((.0,-6.7,.72),(-.02,-4,.72),36),((-.10,-6.3,.70),(-.14,-4,.68),38),(-.1,-4.2,.6),4,t=t,mano=.004)
    return an
# ---------------- 3. el pueblo lo aprovecha
def berta_olla(b): return olla(b.tor,(0,-.68,.02),.72)
def sube(b,o,z): o.location[2]=.02+z; manos(b,(-.345,-.66,.255+z),(.345,-.66,.255+z))
@toma('B08')
def _(d):
    N(); K=Cam(); D_=Dm(-.98,-4.35,30,1.25,k=5.5,luz=42); g=pon(lia(),-.26,-3.74,36); manos(g,(-.46,-.16,.32),(.34,-.27,.36)); spot((-.6,-7.2,2.6),(.9,-3,1.1),120,'#ffc98a',34,.5); b=pon(berta(),1.20,-2.86,-42); o=berta_olla(b); f=voz('B08')[0]
    def an(t):
        k=hb('B08',t); dv(D_,t,.5,(-10,0,22+4*sn(t*3)),(.6,.7),br=1); mir(g,t,2,36,(-12,0,22+2*sn(t*3)),(.6,.7),(.1,.8),(-.6,.35,.055),-.26,-3.74); mir(b,t,1,-42,(16-5*k+3*sn(t*6),0,-6),(-.3,-.7),(-.2,1.2),(-.6,.15+k*.95,.065),1.20,-2.86); sube(b,o,.05*pul(t,f[0]+(f[1]-f[0])*.5,f[1],.12))
        K.va(t/d,((.04,-7.7,1.25),(.10,-2,1.36),30),((.14,-7.1,1.22),(.26,-2,1.40),33),(.4,-3.6,1.0),5,t=t,mano=.006)
    return an
@toma('B09')
def _(d):
    C=N(ex=1.05); K=Cam(); spot((1.6,8.0,3.4),(0,12.6,6.4),500,'#ffc27a',30,.4)
    def an(t): manecillas(C['re'],11.90+.05*ss(.2,.4,t)+.05*ss(.75,.95,t)); K.va(t/d,((.7,7.2,4.9),(.05,12.7,6.5),40),((.55,7.7,5.1),(.03,12.7,6.5),42),(0,12.6,6.4),5,t=t)
    return an
@toma('B10')
def _(d):
    N(1.3,ex=1.05); K=Cam(); g=pon(lia(),.0,-3.6,-6); punto((-.9,-4.9,.6),62,'#ffb545',.2); manos(g,(-.33,-.10,.05),(.33,-.10,.05))
    def an(t):
        k=hb('B10',t); u=ss(.72,.95,t); mir(g,t,2,-6,(-30+30*u,0,-8*(1-u)),(.0,.8*(1-u)),(.9,-.4),(.0,k*.7,.055),0,-3.6); K.va(t/d,((.20,-5.9,.62),(.03,-3.4,1.40),29),((.18,-5.75,.66),(.03,-3.4,1.34),30),(0,-3.9,1.2),4,t=t,mano=.005)
    return an
A_,B_=V((-3.05,-1.6,2.75)),V((3.05,-1.6,2.75))
def ropa():
    so=[A_.lerp(B_,u/16)-V((0,0,.55*4*(u/16)*(1-u/16))) for u in range(17)]; tubo('Soga',so,.012,mat('Soga','#c9a46a',.9),None,nr=40,nu=6); Q=[]
    def pre(u,w,h,m,tipo):
        c=A_.lerp(B_,u)-V((0,0,.55*4*u*(1-u)+.02)); pts={'cam':[(-w*.5,-h),(w*.5,-h),(w*.5,-h*.42),(w*.82,-h*.55),(w*.95,-h*.30),(w*.42,0),(-w*.42,0),(-w*.95,-h*.30),(-w*.82,-h*.55),(-w*.5,-h*.42)],'pan':[(-w*.5,0),(-w*.5,-h),(-w*.08,-h),(0,-h*.35),(w*.08,-h),(w*.5,-h),(w*.5,0)],'san':[(-w/2,0),(-w/2,-h),(w/2,-h),(w/2,0)]}[tipo]; Q.append(poly('Ropa',pts,.02,m,None,tuple(c),(0,0,0),.006)); [bl('Pinza',(c[0]+k*w*.35,c[1],c[2]+.02),(.025,.045,.09),madera(),None,.004) for k in(-1,1)]
    pre(.24,.42,.62,tela('Rp1','rayas2.png',(2,2)),'cam'); pre(.40,.44,.70,pinta('Rp2','#3c6ea5',.9),'pan'); pre(.57,.60,.62,tela('Rp3','cuadros.png',(2,2)),'san'); pre(.75,.42,.60,pinta('Rp4','#d9533f',.9),'cam'); r0=[tuple(o.rotation_euler) for o in Q]
    def an(t): [setattr(o,'rotation_euler',(r[0]+R(7*sn(t*2.3+i*.9)+4*sn(t*3.7+i)),r[1],r[2])) for i,(o,r) in enumerate(zip(Q,r0))]
    return an
GIR=((-1.55,-4.5,1.0),(-1.25,-3.7,1.2),(-1.6,-3.0,1.35),(-.95,-2.7,1.3),(1.55,-4.4,1.05),(1.3,-3.5,1.25),(1.65,-2.8,1.4),(.9,-2.6,1.32))
def girasoles(cx=0,cy=-3.9,L=GIR,inc=-18): return [(girasol((x,y,.0),0,h,1.25,inc,i),math.degrees(math.atan2(-(cx-x),(cy-y)))+180) for i,(x,y,h) in enumerate(L)]
@toma('B11')
def _(d):
    N(); K=Cam(); D_=Dm(.0,-3.9,0,luz=60); R_=ropa(); v=pon(vecino(1,0,0),-1.02,-2.15,175); manos(v,(-.25,-.25,.62),(.25,-.25,.62))
    def an(t):
        R_(t); dv(D_,t,1.5,(-14,0,-10+16*sn(t*1.8)),(.3*sn(t*1.8),.8),br=1.1); vida(v,t); v.cab.rotation_euler=(R(-14),0,0); K.va(t/d,((.35,-7.6,1.15),(.03,-2,1.72),29),((-.25,-7.3,1.25),(.03,-2,1.72),29),(0,-3.6,1.2),6,t=t)
    return an
@toma('B12')
def _(d):
    N(); K=Cam(); D_=Dm(-.42,-4.05,16); p=pon(panadero(),.95,-3.62,-38); co=vac('Comal',(0,-.60,.14),p.tor); cil('ComalM',(0,0,0),.30,.03,mat('ComalM','#2a2624',.6,bump=.3),co,nu=44); T_=[loft('Torti',suaviza([(0,.02,.02,0),(.002,.088,.088,0),(.012,.094,.094,0),(.022,.06,.06,0),(.024,.004,.004,0)],10),mat('Torti','#f3bd62',.9,em=.10,bump=.3,bumpe=16),co,26,loc=(.145*cs(a),.145*sn(a),.018)) for a in(.5,2.6,4.7)]; punto((.25,-5.2,1.35),16,'#ffc27a',.25)
    def an(t):
        dv(D_,t,1.5,(4,0,20),(.7,.0),br=1.1); mir(p,t,1,-38,(16,0,-4),(-.3,-.8),(.5,-.3),(.8,0,.07),.95,-3.62); manos(p,(-.27,-.50,.09),(.27,-.50,.09))
        for i,o in enumerate(T_): o.scale=(1,1,1+1.9*ss(.15+.28*i,.45+.28*i,t))
        K.va(t/d,((.38,-7.0,1.28),(.42,-3,1.02),35),((.42,-6.7,1.34),(.44,-3,.98),36),(.4,-4,.8),4,t=t,mano=.004)
    return an
@toma('B13')
def _(d):
    N(); K=Cam(); D_=Dm(.0,-3.9,0,luz=60); L=girasoles(); T0=voz('B13')[0][1]-.25
    def an(t):
        q=max(0,t-T0); dv(D_,t,1.5,(-4,0,30*sn(q*3.2)*ss(T0,T0+.3,t)),(.8*sn(q*3.2),.1),br=1.1)
        for i,(g,rz) in enumerate(L): a=T0+.09*[0,4,2,6,1,5,3,7][i]; b=ss(a,a+.42,t)+.10*sn((t-a-.42)*14)*math.exp(-(t-a-.42)*6)*(t>a+.42); dz=((rz-95+180)%360)-180; g.rotation_euler[2]=R(95+dz*b)
        K.va(t/d,((.35,-7.7,1.3),(.03,-2,1.32),30),((.15,-7.1,1.22),(.03,-2,1.25),30),(0,-3.9,.8),5,t=t)
    return an
# ---------------- 4. que lo escupa
@toma('B14')
def _(d):
    N(); K=Cam(); D_=Dm(.36,-4.05,-6); g=pon(lia(),-.62,-4.0,62); pl=vac('PlumaL',(0,0,0),g.tor); cil('PalP',(0,0,.0),.008,.30,mat('PalP','#f4ead2',.6),pl,nu=8); m=pinta('PlumaLm','#ff5a48',.7,.15,8); m2=pinta('PlumaLn','#ffe08a',.7,.15,8)
    for k in range(14): pluma(pl,(0,0,-.12-.005*k),2.4*k,m if k%2 else m2,.036,.13,24)
    def an(t):
        w=sn(t*17); dv(D_,t,.2,(2,-w,-26),(-.9,-.1),br=1); mir(g,t,2,62,(8,0,6),(.3,-.4),(.6,.3),(.9,.15,.075),-.62,-4.0); h=V((.16+.02*w,-.25,.35)); g.mano(1,h,(1,.1,-.6)); g.mano(-1,(-.30,-.12,.10)); pl.location=h+V((-.0,-.085,.05)); pl.rotation_euler=(R(-62+7*w),0,R(4*w))
        K.va(t/d,((-.02,-6.5,1.12),(-.17,-4,1.0),39),((.02,-6.3,1.10),(-.14,-4,1.0),40),(0,-4.2,1),4,t=t,mano=.005)
    return an
@toma('B15')
def _(d):
    N(); K=Cam(); D_=Dm(.05,-4.05,0); g=pon(lia(),-.80,-4.40,58); T0=.42
    def an(t):
        u=ss(T0,T0+.12,t); q=min(1,max(0,t-T0)/.42); z=1.2*q*(1-q); dv(D_,t,2.2 if t<T0 else 1.5,(3,0,0),(0,0),br=1); vida(g,t,2); g.cad.location[2]=.40-.22*(1-u); [g.pie(s,(s*.13,-.08*(1-u),0)) for s in(-1,1)]; pon(g,-.80,-4.40,58,ZP+z,(-6*u+18*(1-u),0,0),(0,-.4*u),(1.2,-.4+1.2*(1-u)),(.6,.95*u,.085))
        manos(g,(-.30-.12*u,-.16,.12+.52*u),(.30+.12*u,-.16,.12+.52*u)); K.va(t/d,((-.12,-7.3,1.15),(-.40,-4,1.02),34),((-.14,-7.1,1.13),(-.40,-4,1.04),35),(0,-3.9,1),5,t=t,mano=.004)
    return an
@toma('B16')
def _(d):
    N(); K=Cam(); D_=Dm(.22,-4.05,-10); g=pon(lia(),-.66,-4.24,74); q=vac('Pimen',(0,0,0),g.tor); cil('PiV',(0,0,0),.045,.13,mat('PiVi','#d8ccb8',.3,coat=.5),q,nu=20); cil('PiT',(0,0,.075),.048,.035,mat('Laton','#d9a441',.3,metal=.9),q,nu=20); r=random.Random(4); m=mat('Pim','#1b1512',.9); GR=[(esfera('PimG',(0,0,-99),r.uniform(.004,.008),m,nu=6,nv=4),r.uniform(.12,.62),r.gauss(0,.035),r.gauss(0,.035)) for _ in range(46)]; T0=1.02; pu=[plumita((0,0,-99),(0,0,0),1.1) for _ in range(4)]; dr=[(V((r.uniform(-.9,1.2),-.7-r.random()*.4,.15+r.random()*.5)),r.uniform(0,6)) for _ in pu]
    BO=V((.02,-4.66,1.27))
    def an(t):
        w=sn(t*24)*pul(t,.08,.62,.08); s1=ss(.68,.98,t)*(1-ss(T0,T0+.05,t)); s2=pul(t,T0,T0+.10,.05,.35); dv(D_,t,2.0,(6-26*s1+34*s2,0,-14),(0,.2),br=1+.8*s2); pico(D_,16*s1+34*s2); ojg(D_,.95*max(s1*.7,s2))
        D_.cu.rotation_euler=(R(-5*s1+8*s2),0,0); mir(g,t,2,72,(4,0,-10),(.4,.1),(.8,-.2),(.3,.1+.6*s2,.06),-.66,-4.24); bpy.context.view_layer.update(); p=g.tor.matrix_world.inverted()@(BO+V((0,0,.02*w))); k=ss(.66,.92,t); p=p.lerp(V((.32,-.16,.26)),k); g.mano(1,p,(1,.2,-.3)); g.mano(-1,(-.31,-.12,.08)); q.location=p+V((0,-.09,.0)); q.rotation_euler=(R(155-150*k),0,0)
        for o,t0,x,y in GR: a=t-t0; z=BO[2]-.10-1.6*a*a-.25*a; o.location=(BO[0]+x*(1+a)-.02,BO[1]+y*(1+a)-.10,max(.075,z)) if a>0 else (0,0,-99)
        for o,(v,a0) in zip(pu,dr): a=t-T0; o.location=(V((.16,-4.56,.66))+v*(1-math.exp(-2.6*a))*.42+V((0,0,-.10*a))) if a>0 else (0,0,-99); o.rotation_euler=(a0+a*5,a0*2+a*3,a0)
        K.va(t/d,((.10,-6.9,1.12),(-.10,-4,1.06),38),((.12,-6.7,1.10),(-.06,-4,1.04),39),(.1,-4.3,1),4.5,t=t,mano=.004+.02*s2)
    return an
@toma('B17')
def _(d):
    N(); K=Cam(); D_=Dm(.58,-4.1,-4); g=pon(lia(),-.46,-3.9,6); manos(g,(-.345,-.06,.04),(.345,-.06,.04))
    def an(t): k=hb('B17',t); dv(D_,t,2.0,(0,0,2),(0,0),br=1); mir(g,t,2.2,6,(3,0,0),(0,0),(.1,.1),(-.1,k*.55,.05),-.46,-3.9); K.va(0,((.04,-6.8,1.10),(.03,-4,.98),31),((.04,-6.8,1.1),(.03,-4,.98),31),(0,-4.1,1),5)
    return an
# ---------------- 5. raro
@toma('B18')
def _(d):
    N(); K=Cam(); D_=Dm(0,-4.0,0)
    def an(t): a=ss(.15,.45,t)-2*ss(.65,.95,t); dv(D_,t,1.5,(6,0,34*a),(.9*a,-.3),br=.95); K.va(t/d,((.10,-6.3,.95),(0,-4,.80),44),((.02,-5.8,.92),(0,-4,.84),46),(0,-4.3,.9),3.6,t=t,mano=.005)
    return an
def plato(loc,n=60,sem=3):
    g=vac('Plato',loc); loft('PlatoM',[(0,.02,.02,0),(0,.13,.13,0),(.045,.215,.215,0),(.050,.215,.215,0),(.018,.13,.13,0),(.014,.01,.01,0)],mat('PlatoM','#5b87b8',.25,coat=.8),g,40,tapa=False); r=random.Random(sem); m=mat('Maiz','#ffbe2e',.4,em=.12)
    for i in range(n): a=r.uniform(0,tau); q=.125*r.random()**.5; esfera('Maiz',(q*cs(a),q*sn(a),.024+.05*(1-q/.125)*r.random()),(.017,.013,.013),m,g,(0,0,a),nu=8,nv=6)
    return g
@toma('B19')
def _(d):
    N(); K=Cam(); D_=Dm(.0,-3.9,0); plato((.02,-4.78,.055)); T1=voz('B19')[1][0]
    def an(t):
        a=ss(.25,.6,t)*(1-ss(T1-.12,T1+.12,t)); b=pul(t,T1+.02,T1+.42,.16,.2); dv(D_,t,1.2,(20*(1-ss(.2,.5,t))-14*b,0,52*a),(.8*a,-.6*(1-b)),br=.95); pico(D_,30*b); ojg(D_,.95*b)
        K.va(t/d,((.18,-6.9,1.05),(0,-4,.72),38),((.10,-6.5,1.0),(0,-4,.74),39),(0,-4.3,.7),4,t=t,mano=.004)
    return an
@toma('B20')
def _(d):
    N(); K=Cam(); D_=Dm(.7,-3.9,-78); D_.esponja(.80,1); [setattr(o,'location',(q*.045,o.location[1],.10)) for q,o in D_.pat]
    def an(t):
        n=t/.36; i=int(n); q=min(1,(n-i)/.62); x=.55-.16*(i+q*q*(3-2*q)); z=.045*4*q*(1-q); D_.root.location=(x,-3.9,ZD+z); dv(D_,t,1.5,(6,0,16),(.2,-.6),br=.95); D_.cu.location[2]=.40-.012*pul(n-i,.62,.72,.12); D_.cu.rotation_euler=(0,R(4*sn(math.pi*n)),0); K.va(t/d,((.15,-6.5,.36),(.12,-3.9,.60),36),((-.25,-6.5,.36),(-.12,-3.9,.60),36),(x,-4.2,.4),4,lin_=True,t=t)
    return an
@toma('B21')
def _(d):
    N(); K=Cam(); D_=Dm(0,-4.0,34); pl=plumita((0,0,0),(0,0,0),.85); pl.parent=D_.pico; pl.location=(0,-.135,-.02); pl.rotation_euler=(R(70),0,R(10)); ca=[plumita((0,0,-99),(0,0,0),.95) for _ in range(5)]; su=ca[4]
    for o,a in zip(ca[:4],(.3,1.7,3.0,5.4)): o.location=(.30+.33*cs(a),-4.62+.16*sn(a),.075); o.rotation_euler=(R(4),R(5),a*3)
    def an(t):
        a=ss(.10,.42,t)*(1-ss(.62,.82,t)); b=ss(1.25,1.5,t)*(1-ss(1.72,1.95,t)); s=max(a,b); dv(D_,t,1.5,(4+36*s+(3*sn(t*40) if .45<t<.62 or 1.55<t<1.72 else 0),0,-10*(1-s)),(0,-.8*s),br=.9); pl.hide_render=not(.58<t<1.05 or t>1.70); pico(D_,10*(1-s)*pul(t,1.0,1.1,.05))
        if t>1.05: q=t-1.05; su.location=(.32+.05*sn(q*6),-4.68,max(.075,.86-.62*q)); su.rotation_euler=(R(60+30*sn(q*7)),R(20*sn(q*5)),1.)
        else: su.location=(0,0,-99)
        K.va(t/d,((.15,-6.2,.80),(.10,-4,.68),43),((.17,-5.9,.78),(.11,-4,.68),44),(.1,-4.3,.8),3.6,t=t,mano=.004)
    return an
@toma('B22')
def _(d):
    N(); K=Cam(); D_=Dm(0,-4.0,0,luz=60); G_=corro(); g=pon(lia(),-.95,-3.7,44); manos(g,(-.16,-.27,.20),(.16,-.27,.20)); Q=[g]+list(G_.values()); X=[1.0,.62,.36,.20]
    for q in G_.values(): manos(q,(-.20,-.38,.16),(.20,-.38,.16))
    def an(t):
        n=min(3,int(t/(d*.27))); u=t/(d*.27)-n; b=X[n] if n==0 else X[n-1]+(X[n]-X[n-1])*ss(0,.25,u); dv(D_,t,1.5,(4+14*(n/3),0,8*sn(t)),(0,-.3),br=b)
        for i,q in enumerate(Q): vida(q,t,2+i); q.tor.rotation_euler=(R(4),0,R(1.6*sn(t*38+i))); q.cab.rotation_euler=(R(10),0,q.cab.rotation_euler[2]); q.cejas(1,-1); q.boc(-.7,.1,.05)
        K.va(t/d,((.15,-7.6,2.15),(.05,-2.6,.95),29),((.05,-8.1,2.45),(.05,-2.6,.85),29),(0,-3.6,.8),6,t=t)
    return an
@toma('B23')
def _(d):
    N(); K=Cam(); b=pon(berta(),.0,-3.4,-10); o=berta_olla(b); punto((-.5,-5.3,.75),60,'#ffb050',.25); f=voz('B23')[0]
    def an(t):
        k=hb('B23',t); mir(b,t,1,-10,(12-6*k,0,2+3*sn(t*5)),(-.1,-.6),(-.2,1.3),(-.6,.12+k*.95,.065),0,-3.4); sube(b,o,-.15+.05*ss(f[0],f[0]+.2,t)); K.va(t/d,((-.30,-5.85,.80),(.0,-3.5,1.22),31),((-.26,-5.6,.82),(.0,-3.5,1.25),32),(0,-3.9,1.2),4.5,t=t,mano=.005)
    return an
# ---------------- 6. lo de abajo
@toma('B24')
def _(d):
    N(); K=Cam(); D_=Dm(.22,-4.05,0); g=pon(lia(),-.56,-4.05,86)
    def an(t):
        u=ss(.0,.38,t); dv(D_,t,1.5,(4,0,-16*u),(-.5*u,-.2),br=.42); vida(g,t,2); pon(g,-.72+.12*u,-4.06,88,ZP,(6*u,0,-42*u),(0,-.2),(.6,-1.),(.5,0,.06)); g.parp(.95*ss(.35,.5,t))
        for s in(-1,1): g.mano(s,(s*(.42+.10*(1-u)),-.50*u-.30*(1-u),.14+.10*(1-u)),(s,0,-.2))
        K.va(t/d,((-.05,-6.7,1.05),(-.14,-4,.92),40),((-.07,-6.5,1.03),(-.14,-4,.92),41),(-.1,-4.3,.9),4,t=t,mano=.004)
    return an
@toma('B25')
def _(d):
    N(); K=Cam(); D_=Dm(.22,-4.05,0); g=pon(lia(),-.62,-4.10,88); L=tocs('B25',.12,.40)
    def an(t):
        p=sum(pul(t,q,q+.05,.04,.22) for q in L); ab=ss(L[0],L[0]+.08,t); dv(D_,t,1.5,(8,0,-26),(-.6,-.5),br=.45+.75*p); D_.cu.scale=(1+.02*p,)*3; vida(g,t,2,0); pon(g,-.80,-4.10,88,ZP,(8,0,-62),(-.2+.4*ab,-.1),(.3+1.0*ab,-.8),(.3-.2*ab,.35*ab,.05)); agacha(g,.17); g.parp(.95*(1-ab)); [g.mano(s,(s*.44,-.52,.24),(s,0,-.2)) for s in(-1,1)]; K.va(t/d,((-.14,-6.5,.90),(-.30,-4,.88),38),((-.18,-6.2,.88),(-.32,-4,.88),40),(-.3,-4.4,.9),3.6,t=t,mano=.004)
    return an
@toma('B26')
def _(d):
    N(); K=Cam(); D_=Dm(.12,-4.288,0); g=pon(lia(),-.74,-4.25,82); T0=voz('B26')[1][0]-.10
    def an(t):
        u=ss(T0-.05,T0+.75,t); p=pul(t,T0+.7,T0+.8,.08,.3)+pul(t,T0+1.05,T0+1.15,.08,.3); dv(D_,t,1.5,(20*u,0,-10+10*u),(0,-.6*u),br=.45+.6*p); mir(g,t,2,82,(10+16*u,0,-30*(1-u)-12),(-.1,-.7),(1,-.7),(.1,.25,.05),-.74,-4.25); manos(g,(-.30,-.22,.16),(.30,-.22,.16)); K.va(u,((.05,-6.3,1.18),(.02,-4.2,.98),46),((.10,-6.0,.36),(.10,-4.2,.30),50),(.12,-4.6,.5),4,t=t,mano=.003)
    return an
@toma('B27')
def _(d):
    N(); K=Cam(); D_=Dm(.62,-4.55,-30); g=pon(lia(),-.12,-3.95,20)
    def an(t):
        k=hb('B27',t); dv(D_,t,1.5,(4,0,-70),(-.6,.2),br=.62); vida(g,t,2); pon(g,-.12,-3.95,18,ZP,(12+4*sn(t*1.5),6,10),(.4,-.45),(.8,-1.2),(.55,k*.55,.055)); agacha(g,.12); manos(g,(-.18,-.30,.22),(.18,-.30,.22)); K.va(t/d,((.0,-6.0,1.0),(.08,-4,.98),46),((-.02,-5.7,1.0),(.06,-4,1.0),48),(-.05,-4.25,1.05),3.4,t=t,mano=.004)
    return an
EG=(.12,-4.45); ZE=.045+.02
def escena4(raj=True,r=.125,em=1.9,luz=30,nid=.245,n=70,evita=()): nido((*EG,.04),nid,n=n,evita=evita); return huevo((*EG,ZE+r*1.18),r,em,luz,raj)
def lia4(g,t,cab=(24,0,4),bo=(.6,.8,.055),oj=(.2,-.9),x=-.62): mir(g,t,2,44,cab,oj,(1,-.9),bo,x,-3.92); manos(g,(-.16,-.32,.28),(.16,-.32,.28))
@toma('B28')
def _(d):
    N(.8); K=Cam(); h=escena4(nid=.20,n=110,evita=[(.12+q,EG[1]+.165+w,.135) for q in(-.10,.10) for w in(-.05,.05)]); D_=Dm(.12,EG[1]+.165,0); g=lia(); A=V((.12,EG[1]+.165,ZD)); B=V((.60,-3.62,ZD))
    def an(t):
        q=min(1,max(0,(t-.18)/.78)); v=ss(.42,1.,q); p=A.lerp(B,v); p.z=ZD+.62*(ss(0,.42,q)*(1-ss(.55,1,q))); D_.root.location=p; D_.root.rotation_euler[2]=R(-26*v); e=1-ss(.10,.40,q); D_.esponja(e,1-ss(.16,.52,q)); fl=pul(t,.18,.92,.08); dv(D_,t,1.5,(4+22*ss(.7,1,q),0,-14*v),(-.2*v,-.8*v),al=18+62*fl*abs(sn(t*27))); D_.brilla(.62*e); h.pon(.35+.65*ss(.05,.5,q)); lia4(g,t,(10+12*v,0,6),(.3,.6*v,.055),(.4,-.2-.6*v),-.98); K.va(t/d,((-.04,-7.4,1.45),(-.10,-3.9,.92),31),((-.04,-7.1,1.5),(-.12,-3.9,.84),31),(EG[0],EG[1],.4),4.5,t=t)
    return an
@toma('B29')
def _(d):
    N(.8); K=Cam(); h=escena4(); D_=Dm(.60,-3.62,-26,1.3,nada=True); g=lia()
    def an(t): dv(D_,t,1.5,(26,0,-14),(-.3,-.9),al=18); lia4(g,t); h.pon(1+.10*sn(t*5)); K.va(t/d,((.02,-6.9,1.55),(.02,-3.9,.80),33),((.06,-6.2,1.25),(.05,-3.9,.62),35),(EG[0],EG[1]-.1,.25),4.5,t=t,mano=.004)
    return an
@toma('B30')
def _(d):
    N(.8); K=Cam(); h=escena4(); D_=Dm(.14,-3.80,0,1.3,nada=True)
    def an(t): u=ss(.25,.7,t); w=ss(.8,1.1,t); dv(D_,t,1.2,(30-26*w,0,-6),(-.05,-.9+.9*w),al=10+44*u); D_.cu.rotation_euler=(R(8),0,0); h.pon(1+.10*sn(t*5)); K.va(t/d,((.12,-6.2,.70),(.12,-4,.62),42),((.12,-5.95,.66),(.12,-4,.62),43),(.12,-4.2,.6),4,t=t,mano=.004)
    return an
@toma('B31')
def _(d):
    N(1.15,.10,1.); K=Cam(); h=huevo((0,0,1),.125,1.5,26); D0=V((.85,-3.35,ZD)); X=(-.05,-4.45); D1=V((X[0],X[1]+.165,ZD)); D_=Dm(D0.x,D0.y,-40,empolla=False); T1=voz('B31')[1][0]+.05
    def an(t):
        rueda(h,X[0],X[1],1,3.5*sn(t*34)*(1-ss(T1+.2,T1+.5,t))*pul(t%.8,.1,.45,.05)); q=min(1,max(0,(t-T1)/.62)); u=ss(0,1,q); p=D0.lerp(D1,u); p.z=ZD+.46*4*q*(1-q); D_.root.location=p; D_.root.rotation_euler[2]=R(-40+40*u); a=ss(T1-.02,T1+.15,t); e=ss(T1+.60,T1+.82,t); D_.esponja(e,a); dv(D_,t,1.5,(20-14*e,16*pul(t,.6,1.2,.15),0),(-.5*(1-u),-.8+.6*e),al=6+66*pul(t,T1+.04,T1+.55,.08)*abs(sn(t*26))); h.pon(.55*(1-e),1.-e); D_.brilla(.85*ss(T1+.95,T1+1.5,t)); K.va(t/d,((-.30,-6.7,.60),(.12,-3.9,.58),38),((-.12,-6.4,.66),(.0,-3.9,.62),38),(X[0],X[1],.4),4.5,t=t)
    return an
exec(open('tomas_g2.py').read())
if __name__=='__main__': main()
