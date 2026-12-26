"""El hermano del espejo: 41 tomas."""
import sys,json,os
import guion, guion_e
if not os.path.exists('tiempos.json') or json.load(open('tiempos.json'))['tomas'][0][0]!='E01':
    guion.P=[(i,a,[('sami',x) for x in L],d) for i,a,L,d in guion_e.P]; _d=guion.estima(); json.dump(_d,open('tiempos.json','w'),ensure_ascii=False); import wave; w=wave.open('voz.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes(b'\0\0'*int(48000*_d['dur'])); w.close()
from espejo import *
# ---------- luces del día
def dia_(sem=2.6,**k): return cielo(**{**dict(elev=40,rot=212,nubes=.52,sem=sem,sol_e=6.,sol_c='#fff0d6',col_nube=('#a9bbd6','#ffffff'),tinte='#a9d0ff'),**k})
def lluvia_(sem=4.,**k): return cielo(**{**dict(elev=34,rot=212,nubes=.95,sem=sem,sol_e=3.2,sol_c='#f3ecdf',col_nube=('#7d8fae','#e6edf7'),tinte='#a9c4e8'),**k})
def tarde(sem=5.,**k): return cielo(**{**dict(elev=9,rot=222,nubes=.62,sem=sem,sol_e=4.2,sol_c='#ffb878',col_nube=('#8f7fb8','#ffd2a6'),ho=('#ffc68c','#b9a3d6',.85),cerro=('#9a8fc0','#6a6399','#ffe3d2')),**k})
def noche_(sem=9.,**k): return cielo(**{**dict(elev=4,rot=222,fz=.10,nubes=.9,sem=sem,sol_e=.55,sol_c='#9fb4ff',col_nube=('#1d2547','#4a5788'),ho=('#3a4a86','#141b3d',.98),cerro=('#273058','#1a2145','#5d6ba0')),**k})
def pueblito():
    tierra_orilla(3.4); casita(-2.3,8.6,16); casita(4.2,12.5,-12,3.2,2.5,1.9,'#a8502f',2); casita(-8.5,13,24,3.4,2.6,1.95,'#3f7f5a',3); [monton(6.5+1.9*i+.4*(j%2),1.0+2.2*j,.8+.1*((i*j)%3)) for i in range(3) for j in range(2)]
def montones(y=9,n=5,x0=-3.6,dx=2.4): [monton(x0+dx*i,y+1.5*(i%2),1.) for i in range(n)]
def pon(g,x,y,rz,cab=None,oj=None,cej=None,bo=None,m=None,o=False,z=0):
    g.root.location=V((x,y,z+(.007 if o else 0)))+(OFF if o else V((0,0,0))); g.root.rotation_euler[2]=R(rz)
    if cab: g.cab.rotation_euler=tuple(R(a) for a in cab)
    if oj: g.mira(*oj)
    if cej: g.cejas(*cej)
    if bo: g.boc(*bo)
    for s in(m or {}): q=m[s]; g.mano(s,q,V((s*.35,-.55 if q[1]>-.2 and abs(q[0])>.35 else -.05,-.8)))
    return g
def rodilla(g): g.cad.location[2]=.252; [g.pie(s,(s*.13,.24,.042),R(-s*8),R(35)) for s in(-1,1)]
class Lluvia:
    def __init__(s,cen=(0,0),a=7,n=520,H=5.,otro_=True,sem=1,k=1.,libre=0.):
        r=np.random.default_rng(sem); n=int(n*k); x=cen[0]+r.uniform(-a,a,n); y=cen[1]+r.uniform(-2.0,a,n); z=r.uniform(0,2*H,n); l=r.uniform(.14,.30,n); q=(np.abs(x)>libre)|(y>.8); x,y,z,l=x[q],y[q],z[q],l[q]; e=.0028; v=[]  # libre: ninguna gota cae encima ni por delante de los personajes
        for d in((1,0),(0,1)): v.append(np.stack([np.stack([x-e*d[0],y-e*d[1],z],1),np.stack([x+e*d[0],y+e*d[1],z],1),np.stack([x+e*d[0],y+e*d[1],z+l],1),np.stack([x-e*d[0],y-e*d[1],z+l],1)],1))
        z2=np.where(z>H,z-H,z+H); m=mat('Lluv','#e8f2fb',.2,em=.55,alfa=.55); V_=np.concatenate(v).reshape(-1,3); s.o=malla('Lluv',V_,np.arange(len(V_)).reshape(-1,4),m,None,None,False); s.H=H; s.o.visible_shadow=False; s.O=[s.o]
        if otro_: q=s.o.copy(); lib.S.collection.objects.link(q); s.O.append(q)
        s.z=z
    def an(s,t): 
        for i,o in enumerate(s.O): o.location=V((0,0,-((t*7.5)%s.H)))+(OFF if i else V((0,0,0)))
def anillos(t,pts,f=.12,per=None):
    """pts: [(x,y,t0)] uno por ranura"""
    for i,(x,y,t0) in enumerate(pts):
        u=t if per is None else t0+((t-t0)%per if t>=t0 else -1); anillo(i,(x,y),u,t0,f)
def T_(t): AG['t'].default_value=t*1.2
def nubes_(t,v=(.05,.02)): mv,b=AG['nub']; mv.inputs[1].default_value=tuple(b+V((v[0]*t,v[1]*t,0)))
def corre(g,t,f=5.2): camina(g,t,f,.27,.16,1.15,11)
def papel_d(img,p=None,w=.50): return papelito(img,p,w,.05)
from gigante import papelito
def dib_mano(g,img,w=.52,al=.20,inc=-10): n=papelito(img,g.tor,w); n.location=(0,-.47,al); n.rotation_euler=(R(inc),0,0); h=w*1.11; [g.mano(s,(s*(w*.5+.09),-.44,al-.02),(s,.1,-.5)) for s in(-1,1)]; return n
FE=dict(cab=(-3,0,6),oj=(.1,.3),cej=(.5,-.2),bo=(1.15,0,.07))
def de_la_mano(t,x=.43,k=1.,cie=False):
    """Sami arriba sola; abajo, Sami y el niño de la mano"""
    if not cie: de_la_mano.g=(sami(),sami(),nino()); return
    a,b,c=de_la_mano.g; w=.05*sn(t*2.6)*k; h=1.6*sn(t*2.1)
    for g,o in((a,0),(b,1)): vida(g,t); pon(g,x,0,4,(-3,h,6+3*sn(t*1.3)),(.1,.3),(.5,-.2),(1.15,0,.07),{-1:(-.38,-.07+w,.04+abs(w)*.3),1:(.33,-.05,.05)},o); [setattr(tr,'rotation_euler',(R(34 if q<0 else 14),R(-q*(-24 if q<0 else 0)),0)) for q,tr in g.trenzas]  # la trenza cuelga por detrás, lejos de las manos
    vida(c,t,1.3); pon(c,x-.945,0,-4,(-3,-h,-8-3*sn(t*1.3)),(-.1,.3),(.5,-.2),(1.2,0,.07),{1:(.38,-.07+w,.04+abs(w)*.3),-1:(-.33,-.05,.05)},True)
# ---------------- 1. gancho
@toma('E01')
def _(d):
    dia_(); agua(); K=Cam(); de_la_mano(0); doble(montones)
    def an(t): de_la_mano(t,cie=True); T_(t); anillos(t,((.4,-.05,-.4),)); K.va(t/d,((.02,-5.3,1.0),(-.02,0,.10),37),((.0,-4.9,.95),(-.02,0,-.04),37),(0,-.3,.6),6,t=t)
    an.ex=.3; return an
@toma('E02')
def _(d):
    lluvia_(); agua(ani=4,onda=.016); K=Cam(); de_la_mano(0); doble(montones); L=Lluvia((0,-1),libre=1.05); g=de_la_mano.g
    def an(t):
        de_la_mano(t+1.4,cie=True); k=ss(.1,.45,t); [q.mano(1,V((.33,-.05,.05)).lerp(V((.40,-.30,.42)),k),V((.4,-.2,-.8))) for q in g[:2]]; [q.mira(.2,.9) for q in g]; [(setattr(q.cab.rotation_euler,'x',R(-3-9*k))) for q in g]; L.an(t); T_(t*2); anillos(t,((-.5,-.8,-.1),(.9,-1.1,.15),(-1.2,-.3,.0),(.35,-1.6,.3)),.10,.8); K.va(t/d,((.0,-4.6,.92),(-.02,0,.16),36),((-.02,-4.2,.88),(-.02,0,.14),36),(0,-.3,.6),6,t=t)
    an.ex=.45; return an
# ---------------- 2. el lugar
@toma('E03')
def _(d):
    dia_(3.4); agua(); K=Cam(); doble(pueblito); g=sami(); g2=sami(); n=nino()
    def an(t):
        x,y=.55-.25*t,1.6-2.0*t
        for q,o in((g,0),(g2,1)): corre(q,t); pon(q,x,y,-8,(-6,0,4),(0,.3),(.5,-.2),(1.2,.0,.075),None,o)
        corre(n,t+.1); pon(n,x-1.10,y+.1,-8,(-6,0,-6),(0,.3),(.5,-.2),(1.2,0,.075),None,True); T_(t); anillos(t,((x,y,t-.10),(x+.05,y+.5,t-.3)),.14); K.va(t/d,((1.6,-5.2,1.75),(-.4,5,1.15),29),((1.3,-5.9,1.6),(-.3,5,1.05),29),(x,y,.7),7,t=t)
    an.ex=.3; return an
@toma('E04')
def _(d):
    dia_(6.1,nubes=.45); agua((0,0),0.0,ani=0); K=Cam(); g=sami(); [monton(7+2.4*(i%5)+.6*(i//5),14+2.6*(i//5),1.) for i in range(20)]
    def an(t): vida(g,t); pon(g,0,0,175,(-6,0,10*sn(t)),(0,.2),(.5,0),(.8,0),{-1:(-.42,-.02,.24),1:(.42,-.02,.24)}); K.va(t/d,((.4,-5.2,2.1),(0,6,1.1),25),((.8,-15,8.5),(0,14,0),25),(0,0,.7),11,t=t,lin_=False)
    an.ex=.15; return an
@toma('E05')
def _(d):
    lluvia_(4.6,nubes=.8); agua((0,2.),.1,sem=2.,ani=4); K=Cam(); L=Lluvia((0,0),8,700); doble(lambda:montones(12,6,-6,2.6))
    def an(t): AG['radio'].default_value=.2+16*ss(-.1,d*.92,t)**1.7; L.an(t); T_(t*2); anillos(t,((-.4,1.2,.1),(.8,2.2,.3),(-1.,2.6,.2),(.2,3.4,.45)),.12,.8); nubes_(t,(.10,.05)); K.va(t/d,((0,-4.6,1.5),(0,6,.35),25),((0,-4.2,1.05),(0,6,.55),25),(0,3,0),8,t=t)
    an.ex=.35; return an
def _solita(sem,y=0,**k): dia_(sem,nubes=.6,**k); agua(); de_la_mano(0); return Cam()
@toma('E06')
def _(d):
    K=_solita(2.6)
    def an(t): de_la_mano(t,cie=True); [q.mira(0,1.) for q in de_la_mano.g]; T_(t); nubes_(t,(.03,.02)); K.va(t/d,((.2,-6.2,.75),(0,0,1.25),27),((.2,-6.2,.70),(0,0,2.9),27),(0,0,.9),6,t=t)
    an.ex=.3; return an
@toma('E07')
def _(d):
    K=_solita(2.6)
    def an(t): de_la_mano(t+1,cie=True); T_(t); nubes_(t+.9,(.03,.02)); K.va(t/d,((.2,-6.2,.78),(0,0,.6),27),((.0,-6.0,1.05),(0,0,-.55),29),(0,0,-.5),8,t=t)
    an.ex=.3; return an
# ---------------- 3. la regla
@toma('E08')
def _(d):
    dia_(2.); agua(); doble(pueblito); K=Cam(); m=mama()
    def an(t): a=ss(.2,.5,t); vida(m,t); pon(m,-1.2,4.4,14,(3,2*sn(t*2),-8),(.4,-.3),(.2,.55),(-.3,.10+.15*max(0,sn(t*9)),.05),None,False,.045); m.mano(1,V((.33,-.05,.05)).lerp(V((.27,-.36,.50+.02*sn(t*12))),a)); m.mano(-1,(-.33,-.06,.06)); K.va(t/d,((-.35,-.6,1.72),(-1.15,4.4,1.30),40),((-.5,.1,1.72),(-1.15,4.4,1.40),42),(-1.2,4.1,1.5),4,t=t)
    an.ex=.35; return an
@toma('E09')
def _(d):
    dia_(2.); agua(); doble(pueblito); K=Cam(); A=[(mama(),sami(),0),(mama(),sami(),1)]; n=nino(); T0=voz('E09')[1][0]-.1
    def an(t):
        k=ss(T0-.25,T0+.15,t)
        for m,g,o in A: vida(m,t); vida(g,t,2); pon(m,-.62,.25,30,(13,0,14),(.5,-.8),(.1,.5),(-.4,.1+.14*max(0,sn(t*10)),.05),{-1:(-.33,-.05,.05)},o); m.mano(1,(.30+.04*sn(t*8)*(1-k),-.28,.46)); pon(g,.58,0,-26,(-10+16*(1-ss(.1,.4,t))+14*k*(1-ss(T0+.5,T0+.8,t)),0,-14),(-.4,.7-1.5*k),(.6,-.6),(.2,0,.05),{-1:(-.30,-.05,.05),1:(.30,-.05,.05)},o)
        vida(n,t,3); pon(n,1.52,.10,-24,(-10,0,-10+4*sn(t*2)),(-.4,.7),(.6,-.6),(.9,0,.06),{1:(.49,-.25,.31+.06*sn(t*11)),-1:(-.30,-.05,.05)},True); T_(t); u=ss(T0+.2,d,t); K.va(u,((.1,-6.2,1.35),(.02,0,.95),39),((.38,-6.8,1.35),(.42,0,.50),35),(0,0,.8),6,t=t)
    an.ex=.3; return an
@toma('E10')
def _(d):
    dia_(2.); agua(); doble(pueblito); K=Cam(); g=sami()
    def an(t): k=ss(d*.52,d*.66,t); pon(g,.0,.0,0,(3+15*k,0,14*sn(min(t,d*.5)*7)*(1-k)),(.8*sn(min(t,d*.5)*7)*(1-k),-.95*k+.1),(.6*k,.3-.6*k),(.4+.6*k,0,.06)); g.parp(.35*(1-k)); K.va(t/d,((.0,-3.0,1.05),(0,0,.84),44),((.0,-2.7,.95),(0,0,.84),45),(0,-.3,.85),4,t=t)
    an.ex=.35; return an
# ---------------- 4. lo que se ve abajo
def _abajo(): dia_(2.6); agua(fondo=.045); de_la_mano(0); return Cam()
@toma('E11')
def _(d):
    K=_abajo()
    def an(t): de_la_mano(t,cie=True); [q.mira(0,-.95) for q in de_la_mano.g]; [setattr(q.cab.rotation_euler,'x',R(12)) for q in de_la_mano.g[:2]]; T_(t); K.va(t/d,((.35,-3.6,1.25),(.36,0,.55),34),((.0,-3.1,1.2),(.0,0,-.36),42),(0,0,-.3),6,t=t)
    an.ex=.3; return an
@toma('E12')
def _(d):
    K=_abajo(); a,b,c=de_la_mano.g; T0=voz('E12')[0][1]-.15
    def an(t):
        de_la_mano(t+1.2,cie=True); [q.mira(0,-.95) for q in(a,b)]; k=ss(0,.65,t); s=ss(T0,T0+.25,t); c.mano(-1,V((-.33,-.05,.05)).lerp(V((-.49,-.25,.32+.07*sn(t*13))),s),V((-.3,-.5,-.9))); c.mira(.1,-.5); c.cab.rotation_euler=(R(10),R(-8*s),R(6)); T_(t); u=t/d; K.pon(V((.0,-3.1,1.2)).lerp(V((-.46,-2.9,1.10)),k),V((0,0,-.36)).lerp(V((-.46,0,-.62)),k),42+4*k+2*u,(-.4,0,-.7),5,roll=180*k)
    an.ex=.3; return an
@toma('E13')
def _(d):
    dia_(2.6); agua(); K=Cam(); g=sami(); doble(montones)
    def an(t): k=ss(.02,.22,t); pon(g,.0,0,0,(4-6*k,0,-62*k),(-.6*k,-.6+.7*k),(1.,-.5),(-.3,.25*k,.04),{-1:(-.36,-.10,.12),1:(.37,-.05,-.06)}); [tr.__setattr__('rotation_euler',(0,R(s*4-26*pul(t,.03,.25,.08,.2)),0)) for s,tr in g.trenzas]; K.va(t/d,((.2,-3.1,1.02),(-.02,0,.80),42),((.1,-3.0,1.02),(-.10,0,.82),43),(0,-.2,.85),4,t=t)
    an.ex=.35; return an
@toma('E14')
def _(d):
    dia_(2.6); agua(); K=Cam(); de_la_mano(0); a,b,c=de_la_mano.g; doble(montones)
    def an(t):
        de_la_mano(t,cie=True); 
        for q,o in((a,0),(b,1)): pon(q,.43,0,4,(0,0,-55+8*sn(t*3)),(-.7,0),(1,-.7),(-.5,.15,.04),{1:(.33,-.05,.05),-1:(-.38,-.07,.04)},o)
        c.mano(-1,(-.49,-.25,.32+.07*sn(t*12)),V((-.3,-.5,-.9))); T_(t); K.va(t/d,((-.05,-5.0,1.05),(-.05,0,.55),36),((-.05,-5.9,1.10),(-.05,0,-.02),36),(0,0,.6),7,t=t)
    an.ex=.3; return an
# ---------------- 5. cada tarde
@toma('E15')
def _(d):
    tarde(3.,nubes=.7,elev=12); agua(); K=Cam(); doble(pueblito); g=sami(); n=nino()
    def an(t): x,y=1.4-1.0*t,.9-1.5*t; corre(g,t); pon(g,x,y,-20,(-6,0,0),(0,.2),(.5,-.2),(1.2,0,.075)); corre(n,t); pon(n,x,y,-20,(-6,0,0),(0,.2),(.5,-.2),(1.2,0,.075),None,True); T_(t); nubes_(t,(.45,.2)); anillos(t,((x,y,t-.1),(x+.25,y+.4,t-.32)),.14); K.va(t/d,((.2,-6.2,1.2),(.3,2,.75),30),((.0,-6.4,1.15),(.1,2,.65),30),(x,y,.7),7,t=t)
    an.ex=.4; return an
@toma('E16')
def _(d):
    dia_(5.2); agua(); K=Cam(); g=sami(); n=nino(); doble(lambda:montones(8,9,-6,2.6))
    def an(t): x=-1.6+2.6*t; corre(g,t,5.6); pon(g,x,0,82,(-4,0,-28),(-.4,0),(.6,-.2),(1.2,0,.075)); corre(n,t,5.6); pon(n,x,0,82,(-4,0,-28),(-.4,-.3),(.6,-.2),(1.2,0,.075),None,True); T_(t); anillos(t,((x-.1,0,t-.08),(x-.6,.0,t-.28)),.16); K.va(t/d,((x-.1,-5.4,.95),(x+.15,0,.02),36),((x-.1,-5.2,.95),(x+.15,0,.02),36),(x,0,.5),7,t=t,mano=.012)
    an.ex=.3; return an
@toma('E17')
def _(d):
    dia_(5.2); agua(fondo=.05); K=Cam(); g=sami(); p=dib_mano(g,'dib_sami'); n=nino(); dib_mano(n,'dib_nino')
    def an(t): vida(g,t); pon(g,0,0,0,(12,3*sn(t*2),5),(0,-.7),(.6,-.3),(1.2,0,.07)); vida(n,t,1); pon(n,0,0,0,(8,0,-5),(0,-.6),(.6,-.3),(1.1,0,.07),None,True); T_(t); K.va(t/d,((.25,-3.7,1.15),(.02,0,.70),41),((.15,-3.3,1.12),(.02,0,.62),41),(0,-.4,.7),4,t=t)
    an.ex=.35; return an
@toma('E18')
def _(d):
    dia_(5.2); agua(fondo=.04); K=Cam(); g=sami(); dib_mano(g,'dib_sami'); n=nino(); dib_mano(n,'dib_nino')
    def an(t): vida(g,t); pon(g,0,0,0,(12,0,5),(0,-.7),(.6,-.3),(1.,0,.07)); vida(n,t,1); pon(n,0,0,0,(6,4*sn(t*2),-5),(0,-.4),(.6,-.3),(1.15,0,.07),None,True); k=ss(0,.5,t); T_(t); K.pon(V((.1,-3.5,1.05)).lerp(V((.0,-2.9,1.02)),t/d),(0,-.25,-.52-.06*k+.03*t/d),41+16*t/d,(0,-.4,-.6),4,roll=90+90*k)
    an.ex=.35; return an
# ---------------- 6. la casa
def dentro(noche=False,espejo=False,mesa=True,lam=1.):
    if noche: noche_(); 
    else: dia_(3.,rot=30,elev=38)
    O=cuarto(espejo=espejo,mesa=mesa)
    if noche: area((0,1.75,1.5),(0,-1,.6),16,1.0,'#8fa8f0',.9); l=punto((0,-.75,2.40),80*lam,'#ffd2a0',.12); O['luz']=l; esfera('Bomb',(0,-.75,2.52),.05,mat('BombC','#ffdf9f',.4,em=16)).visible_shadow=False; tubo('CblB',[(0,-.75,2.56),(0,-.75,2.9)],.006,mat('CblN','#15120f',.7)); area((-.7,-3.3,1.7),(0,.4,.9),34,1.4,'#ffeedd')
    else: area((0,1.75,1.5),(0,-1,.6),80,1.0,'#dcebff',.9); area((-.9,-3.2,2.1),(0,.6,.6),75,1.6,'#ffe2bd' if not espejo else '#cfe0ff'); punto((0,-.3,2.1),18,'#ffcf94' if not espejo else '#dfe8ff',.3)
    return O
@toma('E19')
def _(d):
    O=dentro(); K=Cam()
    def an(t): K.va(t/d,((-.5,-3.3,1.55),(0,1,.80),23),((.35,-3.1,1.5),(0,1,.80),24),(0,.8,.7),8,t=t)
    an.ex=.6; return an
def vapor(p,n=6,e=.075):
    m=mat('Vap','#ffffff',1,alfa=.10,em=.2); N=m.node_tree.nodes; k=m.node_tree.links; b=next(x for x in N if x.type=='BSDF_PRINCIPLED'); w=N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value=.5; r=N.new('ShaderNodeMath'); r.operation='SUBTRACT'; r.inputs[0].default_value=1; q=N.new('ShaderNodeMath'); q.operation='POWER'; q.inputs[1].default_value=2.6; f=N.new('ShaderNodeMath'); f.operation='MULTIPLY'; f.inputs[1].default_value=.17; k.new(w.outputs['Facing'],r.inputs[1]); k.new(r.outputs[0],q.inputs[0]); k.new(q.outputs[0],f.inputs[0]); k.new(f.outputs[0],b.inputs['Alpha']); G=[esfera('Vp',(0,0,-9),1,m,nu=24,nv=16) for _ in range(n)]
    def an(t):
        for i,o in enumerate(G): u=(t*.45+i/n)%1; o.location=V(p)+V((.02*sn(u*7+i),.0,.02+.26*u)); s=e*(.35+.9*u)*sn(math.pi*u)+1e-4; o.scale=(s,s,s*1.6)
    return an
@toma('E20')
def _(d):
    O=dentro(); K=Cam(); a,b=O['t1'],O['t2']; O['mesa'].location=(0,.4,0)
    def an(t): K.va(t/d,((.42,-1.10,1.16),(0,.32,.80),42),((-.26,-1.02,1.12),(0,.32,.80),42),(0,.3,.78),3.5,t=t)
    an.ex=.5; return an
@toma('E21')
def _(d):
    O=dentro(); K=Cam(); m=mama(); g=sami()
    def an(t): vida(m,t); u=ss(.2,.7,t); pon(m,.0,.30,-8,(12+4*u,0,26*u),(-.7*u+.2,-.8),(.7,-1),(-.6,.10+.12*max(0,sn(t*9))*(t<d-.4),.045),z=.032); m.mano(1,(.24,-.30,.26)); m.mano(-1,(-.24,-.30,.26)); vida(g,t,2); pon(g,.72,-.78,-40,(-7,0,-8),(-.4,.8),(.8,-.5),(-.2,0,.05),{-1:(-.30,-.18,.06),1:(.30,-.18,.06)},False,.024); K.va(t/d,((.35,-4.3,1.42),(.22,0,.98),32),((.3,-4.0,1.42),(.20,0,1.05),33),(0,0,1),5,t=t)
    an.ex=.6; return an
@toma('E22')
def _(d):
    O=dentro(mesa=False); K=Cam(); g=sami(); c=-1.38
    def an(t): vida(g,t); pon(g,-.42,.42,-68,(12,0,-12),(-.3,-.7),(.8,-1),(-.6,0,.045),{-1:(-.26,-.18,.12),1:(.26,-.18,.12)},z=.03); K.va(t/d,((.42,-2.4,1.62),(-.85,.72,.66),32),((.30,-2.1,1.58),(-.92,.72,.66),33),(-.6,.5,.7),5,t=t)
    an.ex=.6; return an
# ---------------- 7. se seca
@toma('E23')
def _(d):
    tarde(6.,elev=14); agua((0,1.),9.,sem=3.,ani=1); K=Cam(); g=sami(); n=nino(); doble(lambda:montones(12,6,-6,2.6))
    def an(t): AG['radio'].default_value=8.5-5.6*ss(0,d,t); vida(g,t); pon(g,0,.6,0,(10,0,10*sn(t*1.8)),(.5*sn(t*1.8),-.7),(1,-.9),(-.6,.15,.04),{-1:(-.36,-.10,.14),1:(.36,-.10,.14)}); vida(n,t); pon(n,0,.6,0,(8,0,0),(0,-.5),(1,-1),(-.7,0,.045),{-1:(-.24,-.30,.24),1:(.24,-.30,.24)},True); T_(t); K.va(t/d,((.3,-6.0,2.0),(0,1.0,.22),29),((.2,-6.5,2.3),(0,1.0,.15),29),(0,.6,.6),8,t=t)
    an.ex=.35; return an
@toma('E24')
def _(d):
    tarde(5.); agua((0,-1.25),1.6,sem=3.,ani=1); K=Cam(); g=sami(); n=nino()
    def an(t): AG['radio'].default_value=1.75-.2*t/d; vida(g,t); k=ss(.15,.6,t); pon(g,0,.12,0,(12,0,0),(0,-.9),(.9,-1.1),(-.8,.1,.045),{-1:(-.30+.10*k,-.05-.29*k,.06),1:(.30-.10*k,-.05-.29*k,.06)}); g.cad.location[2]=.40-.148*k; [g.pie(s,(s*.13,.24*k,.042*k),0,R(35*k)) for s in(-1,1)]; vida(n,t); pon(n,0,.12,0,(14,0,0),(0,-.9),(1,-1.2),(-1,0,.045),{-1:(-.20,-.34,.10),1:(.20,-.34,.10)},True); rodilla(n); T_(t); K.va(t/d,((1.4,-5.4,3.4),(0,-.6,.1),29),((1.0,-5.2,2.6),(0,-.6,.1),31),(0,0,.5),7,t=t)
    an.ex=.3; return an
def charco(): tarde(5.); agua((.0,-1.35),1.55,sem=3.,onda=.006,ani=1,fondo=.05); doble(lambda:montones(10,4,-4,2.7)); return Cam(),sami(),nino()
def lloran(g,n,t,k=1.):
    vida(g,t); pon(g,0,0,0,(12,2*sn(t),0),(0,-.9),(.9,-1.1),(-.9,.06,.045),{-1:(-.20,-.34,.06),1:(.20,-.34,.06)}); rodilla(g); vida(n,t,1.1); pon(n,0,0,0,(10+2*sn(t*5),0,3*sn(t*1.4)),(0,-.8),(1,-1.3),(-1.3,.12+.05*sn(t*5),.05),{-1:(-.20,-.34,.06),1:(.20,-.34,.06)},True); rodilla(n); llora(n,k,t)
@toma('E25')
def _(d):
    K,g,n=charco()
    def an(t): lloran(g,n,t+.4); T_(t); anillo(0,(0,-.5),(t%1.0),.1,.06); K.va(t/d,((.05,-4.7,1.32),(0,-.55,-.02),38),((.03,-3.9,1.22),(0,-.5,-.45),43),(0,-.3,-.5),6,t=t)
    an.ex=.3; return an
# ---------------- 8. lo que escribe
LET=['PERDÍ A','MI HERMANA','SOLO LA VEO','CUANDO LLUEVE']
class Escrito:
    """letras trazadas con el dedo en la sal, aparecen de una en una; al = altura"""
    def __init__(s,cx,cy,filas,tam=.24,rev=True,paso=.30):
        s.L=[]; m=mat('LetS','#fdfaf2',.8,em=.35); f=1 if not rev else -1
        for j,tx in enumerate(filas):
            o=texto('Let',tx,(cx,cy-paso*j,.012),tam,m,None,.004,(0,0,0),font='PatrickHand-Regular.ttf'); o.scale=(f,1,1); s.L.append((o,tx))
    def an(s,u):
        """u 0..1"""
        N=sum(len(t) for _,t in s.L); k=int(u*N+.001)
        for o,t in s.L: q=max(0,min(len(t),k)); o.data.body=t[:q] if q<len(t) else t; o.data.align_x='LEFT'; o.location.x=s.x0(o,t); k-=len(t); o.hide_render=q==0
    def x0(s,o,t):
        if t not in _W: b=o.data.body; o.data.body=t; bpy.context.view_layer.update(); _W[t]=o.dimensions.x/max(1e-6,abs(o.scale.x)); o.data.body=b
        return s.cx-_W[t]/2*(1 if o.scale.x>0 else -1)
_W={}
def escrito(cx,cy,filas,**k): e=Escrito(cx,cy,filas,**k); e.cx=cx; return e
@toma('E26')
def _(d):
    tarde(5.); agua((0,-1.25),2.0,sem=3.,onda=.005,ani=1); K=Cam(); g=sami(); n=nino(); E=escrito(0,-1.60,LET[:2],tam=.42,paso=.42)
    def an(t): lloran(g,n,t+1.2,.8); pon(g,0,.35,0); pon(n,0,.35,0,None,None,None,None,{1:(.12+.16*sn(t*9),-.50,.10)},True); E.an(ss(.1,d-.15,t)); T_(t); K.va(t/d,((.2,-5.0,2.8),(0,-.95,-.02),33),((.0,-4.6,2.8),(0,-1.05,.0),34),(0,-1.2,0),8,t=t)
    an.ex=.3; return an
@toma('E27')
def _(d):
    tarde(5.); agua((0,-1.1),1.75,sem=3.,onda=.005,ani=1); K=Cam(); g=sami(); doble(lambda:montones(10,4,-4,2.7))
    def an(t): lloran(g,g,t) if False else None; vida(g,t); k=ss(.1,.5,t); pon(g,0,.35,0,(10,16*k,0),(.5*sn(t*5),-.9),(.7-1.2*k,.5),(-.2,0,.035),{-1:(-.20,-.34,.06),1:(.20,-.34,.06)}); rodilla(g); K.va(t/d,((.1,-3.0,1.0),(0,.3,.66),38),((.05,-2.8,1.0),(0,.3,.66),39),(0,0,.7),4,t=t)
    an.ex=.35; return an
@toma('E28')
def _(d):
    tarde(5.); agua((0,-1.1),2.3,sem=3.,onda=.005,ani=1); K=Cam(); E=escrito(0,-1.12,LET[:2],tam=.36,paso=.40,rev=False); n=nino(); E.an(1.)
    def an(t): vida(n,t); pon(n,0,.5,0,(12,0,0),(0,-.9),(1,-1.3),(-1.2,.05,.05),{-1:(-.20,-.34,.06),1:(.20,-.34,.06)},True); rodilla(n); llora(n,1,t); T_(t); K.va(t/d,((0,-3.3,2.5),(0,-.95,0),32),((0,-2.9,2.3),(0,-1.05,0),33),(0,-.9,0),8,t=t)
    an.ex=.3; return an
@toma('E29')
def _(d):
    K,g,n=charco(); g.root.hide_render=True
    def an(t): lloran(g,n,t+.8); g.root.location=(0,60,0); n.mira(.0,-.55); K.pon(V((.0,-3.1,1.05)).lerp(V((0,-2.6,.98)),t/d),(0,0,-.72),46,(0,-.2,-.8),4,roll=180); T_(t); anillo(0,(0,-.75),(t%1.1),.5,.012)
    an.ex=.35; return an
# ---------------- 9. su lado
@toma('E30')
def _(d):
    O=dentro(espejo=True); K=Cam(); n=nino()
    def an(t): vida(n,t); pon(n,0,-.55,150,(8,0,-20+30*ss(.3,d,t)),None,None,None,None,False,.024); k=ss(0,.75,t); K.pon(V((.2,-3.4,1.5)).lerp(V((0,-3.1,1.5)),t/d),(0,1,.85),23+2*t/d,(0,.6,.8),8,roll=180*(1-k))
    an.ex=.6; return an
def foto(x,z,w=.42):
    g=vac('Foto',(x,1.885,z)); bl('FoM',(0,0,0),(w+.09,.035,w*.8+.09),AN_.mad('Cam','#6b4528','#9c6c42',.3),g,.01); plano('FoP',(0,-.020,0),w,w*.8,mat('FotoM','#fff',.5,img=T+'foto.png'),g); return g
@toma('E31')
def _(d):
    O=dentro(espejo=True,mesa=False); K=Cam(); foto(-1.38,1.55,.56); f=voz('E31'); T0=f[1][0]-.1; area((-.6,-.4,2.0),(-1.38,1.6,1.0),14,.6,'#fff1da')
    def an(t): k=ss(T0-.25,T0+.35,t); K.pon(V((.25,-2.0,1.55)).lerp(V((-.95,-.75,1.45)),k*.9+.1*t/d),V((-1.2,.75,.62)).lerp(V((-1.36,1.7,1.36)),k),30+8*k,V((-1.38,.8,.6)).lerp(V((-1.38,1.86,1.5)),k),5)
    an.ex=.6; return an
# ---------------- 10. las mamás
@toma('E32')
def _(d):
    K,g,n=charco(); m=mama()
    def an(t): lloran(g,n,t); T_(t); y=6.2-1.5*t; camina(m,t,2.2,.16,.06,.35); pon(m,-1.05,y,6,(4,0,8),(.3,-.2),(.6,-.6),(-.5,0,.05),None,False,.025); u=t/d; K.va(u,((.45,-4.3,1.25),(-.2,1.5,.78),33),((.45,-4.1,1.25),(-.3,1.5,.86),33),V((-1.05,y,1)).lerp(V((0,0,.6)),.0),4.5,t=t)
    an.ex=.35; return an
def dos(M,t,k=1.,kn=1.,o=(0,1)):
    for q in o:
        m,g=M[q]; vida(m,t,q); pon(m,-.36,.12,8,(20*kn+3*sn(t*1.3),0,-6),(0,-.9),(1,-1.3),(-.7,.06+.04*sn(t*4),.05),{-1:(-.20,-.36,.10),1:(.22,-.36,.10)},bool(q)); m.cad.location[2]=.40-.148*kn; [m.pie(s,(s*.13,.24*kn,.042*kn),R(-s*8*kn),R(35*kn)) for s in(-1,1)]; llora(m,k,t+.5*q)
        vida(g,t,2+q); pon(g,.78,-.05,-16,(8,0,16),(-.7,.3),(.9,-1),(-.4,.03,.045),{-1:(-.28,-.12,.08),1:(.30,-.05,.05)},bool(q))
def mamas(r=2.35): tarde(7.); agua((.1,-1.75),r,sem=3.,onda=.006,ani=1,fondo=.05); doble(lambda:montones(10,4,-4,2.7)); return Cam(),[(mama(),sami()),(mama(),nino())]
@toma('E33')
def _(d):
    K,M=mamas(); m=M[0][0]
    def an(t): dos(M,t,0,0,(0,1)); k=ss(.2,.5,t); m.parp(.98*k); m.cab.rotation_euler=(R(2),0,R(-6)); m.boc(-.8,0,.045); K.va(t/d,((-.2,-3.6,1.55),(-.36,.1,1.18),44),((-.22,-3.3,1.55),(-.36,.1,1.2),46),(-.36,-.3,1.25),4,t=t)
    an.ex=.35; return an
@toma('E34')
def _(d):
    K,M=mamas(); m=M[0][0]
    def an(t): k=ss(.15,.45,t); dos(M,t,ss(.6,1.0,t),0,(0,1)); m.parp(.98*(1-ss(.35,.6,t))); m.cab.rotation_euler=(R(2+18*k),0,R(-6)); m.mira(0,-.95); m.cejas(1.1,-1.4); m.boc(-.5,.35*ss(.5,.7,t),.045); K.va(t/d,((-.1,-3.4,1.15),(-.36,.1,1.12),46),((-.1,-3.1,1.05),(-.36,.1,1.10),47),(-.36,-.3,1.2),4,t=t)
    an.ex=.35; return an
@toma('E35')
def _(d):
    K,M=mamas(); T0=voz('E35')[0][0]+.9
    def an(t): k=ss(T0,T0+.6,t); dos(M,t,ss(.2,.5,t),k); T_(t); anillo(0,(-.36,-.3),t,T0+.35,.10); K.va(t/d,((.08,-5.6,1.5),(.08,-.4,.50),37),((.08,-5.9,1.5),(.08,-.5,-.10),37),(0,0,-.3),8,t=t)
    an.ex=.3; return an
@toma('E36')
def _(d):
    K,M=mamas()
    def an(t): dos(M,t+1.5); T_(t); K.va(t/d,((.08,-5.4,1.42),(.08,-.5,.02),38),((.08,-6.6,1.62),(.08,-.5,.04),38),(.08,0,.3),9,t=t)
    an.ex=.3; return an
# ---------------- 11. el charco se seca
@toma('E37')
def _(d):
    K,M=mamas()
    def an(t): dos(M,t+2,.6); T_(t); AG['radio'].default_value=2.35-3.1*ss(0,d*.85,t); K.va(t/d,((.08,-5.6,1.7),(.08,-.7,.0),38),((.08,-5.3,1.9),(.08,-.7,.05),38),(.08,-.3,.2),8,t=t)
    an.ex=.3; return an
@toma('E38')
def _(d):
    tarde(8.,elev=5,sol_e=3.); agua((0,0),0.,sem=3.,ani=0); K=Cam(); pueblito(); m=mama(); g=sami()
    def an(t): y=-1.6+.9*t; camina(m,t,2.2,.15,.06,.5); camina(g,t+.2,3.0,.14,.07,.5); pon(m,-.50,y,176,(8,0,0),z=.025); pon(g,.98,y-.05,184,(6,0,0),z=.01); m.mano(1,(.36,-.05,.02)); g.mano(-1,(-.33,-.05,.05)); m.mano(-1,(-.42,-.05,-.02),V((-.35,-.5,-.8))); g.mano(1,(.33,-.05,.05)); K.va(t/d,((.5,-7.2,1.55),(-.2,4,1.0),28),((.4,-7.0,1.7),(-.2,4,1.05),28),(0,y,.8),7,t=t)
    an.ex=.5; return an
@toma('E39')
def _(d):
    O=dentro(True); K=Cam(); me=O['mesa']; me.location=(0,-.45,0); m=mama(); g=sami(); f=voz('E39'); T0=f[1][0]; b,a=O['t2'],O['t1']; x0=-.20; a.location=(.20,-.02,.726)
    def an(t):
        k=ss(T0-.35,T0+.35,t); q=V((-.02,-.02,.90)).lerp(V((x0,-.08,.726)),k); b.location=q; vida(m,t); pon(m,.0,.53,0,(20,0,-8),(-.1,-.9),(.6,-.9),(.5,0,.05),z=.032); r=m.root; bpy.context.view_layer.update(); iv=m.tor.matrix_world.inverted(); h=iv@(me.matrix_world@(q+V((-.03,.235,.115)))); m.mano(-1,h,(-1,-.1,-.5)); m.mano(1,(.26,-.20,.22)); vida(g,t,2); pon(g,.98,-.98,-50,(0,0,10-6*k),(-.3,-.5+.9*ss(T0+.5,T0+.9,t)),(.9,-.5),(.6*k,0,.05),{-1:(-.27,-.14,.10),1:(.27,-.14,.10)}); K.va(t/d,((.25,-4.7,1.6),(.26,.1,1.02),30),((.18,-4.2,1.5),(.27,.1,1.0),31),(0,-.4,.85),4.5,t=t)
    an.ex=.9; return an
# ---------------- 12. ya va a llover
@toma('E40')
def _(d):
    noche_(nubes=1.); agua((0,0),0.,sem=3.,ani=0); K=Cam(); w=casita(0,1.75,0,noche=True); g=sami(); punto((-.2,-1.0,1.7),16,'#ffb870',.25); area((1.8,-3.2,2.4),(0,0,.8),42,1.2,'#a9bcff'); T0=voz('E40')[0][1]+.25; l=area((-4,-3,5),(0,0,.8),0,3,'#dfe8ff')
    def an(t): fl=pul(t,T0,T0+.05,.03,.12)+.7*pul(t,T0+.20,T0+.24,.03,.25); AG['flash'].default_value=1+4*fl; l.data.energy=380*fl; k=ss(T0+.05,T0+.35,t); vida(g,t); pon(g,.0,-.55,4,(-2-14*k,0,-4),(.1,.1+.85*k),(.4+.5*k,-.3),(.8+.4*k,.0,.065)); K.va(t/d,((.3,-4.0,1.12),(0,-.5,.84),41),((.2,-3.6,1.08),(0,-.5,.88),42),(0,-.8,.85),4.5,t=t)
    an.ex=.75; return an
@toma('E41')
def _(d):
    noche_(nubes=1.,elev=8); agua((0,-1.55),0.,sem=3.,onda=.004,ani=3,fondo=.04); K=Cam(); n=nino(); T0=voz('E41')[0][1]+.10; go=esfera('Gota',(0,0,-9),(.022,.022,.034),mat('Lagr2','#d8ecfa',.03,coat=1,em=.5)); area((2,-4,3),(0,0,.4),60,1.5,'#a9bcff'); a=area(tuple(V((1.5,-3,1.8))+OFF),tuple(V((0,0,.9))+OFF),95,1.2,'#ffe0b8'); L=Lluvia((0,0),6,260,libre=.95)
    def an(t):
        z=max(-9,2.4-7.*(t-T0+.34)) if t>T0-.34 else 9; go.location=(0,-1.55,z if z>0 else -9); k=ss(T0,T0+.75,t); AG['radio'].default_value=-.6+2.1*k; anillo(0,(0,-1.55),t,T0,.10*(1-ss(T0+.45,T0+.8,t))); anillo(1,(.8,-2.0),t,T0+.9,.03); anillo(2,(-.9,-1.3),t,T0+1.2,.03); s=ss(T0+.55,T0+.8,t); vida(n,t); pon(n,0,0,0,(4,-6*s,4),(0,-.3),(.7,-.4),(1.25,0,.075),{-1:(-.49,-.25,.32+.07*sn(t*13)*s) if s>0 else (-.33,-.05,.05),1:(.33,-.05,.05)},True,z=.024); T_(t); L.an(t)
        for o in L.O: o.hide_render=t<T0+.35
        K.va(ss(0,d*.8,t),((.0,-4.6,1.9),(0,-1.3,.0),36),((.0,-3.7,1.25),(0,-.45,-.42),38),(0,-.6,-.4),7,t=t,roll=180*ss(T0+.75,T0+1.45,t))
    an.ex=.95; return an
if __name__=='__main__': main()
