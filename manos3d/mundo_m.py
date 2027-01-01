"""Las manos: pueblo futbolito, vecinos con mangas largas, mano gigante, niños, pastel, cono"""
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ)
from mundo_s import *
# mangas largas: a los vecinos no se les ven las manos
_mano=vol.mano; G.manga=None
def mano2(p,c,m,di=(0,0,-1),abre=0.,w=.011,s=1.,nor=(0,-1,0)):
    if not G.manga: return _mano(p,c,m,di,abre,w,s,nor)
    u=V(di).normalized(); G.fin.append((p,V(c)+V((u.x*.13,u.y*.13,-.45)))); c=V(c)-u*.07; a=c+u*.10+V((0,0,-.03)); b=a+V((u.x*.10,u.y*.10,-.16)); d=b+V((u.x*.02,0,-.20)); M_=mat(G.manga,ru=.72,bump=.10,esc=46); tubo([c,a,b,d],[.064,.066,.070,.088],M_,p,w); return torre([(-.03,.10,.060),(.02,.098,.058)],mat('#f4f0e6',amb=.2),vac(p,d+V((0,0,-.06))),w*.8,ex=2.6)
vol.mano=mano2; G.fin=[]
ROJ=('#d8362f','#8f1c22'); AZU=('#2f6fd0','#1d4690')
def _ab(p,e,w=.014,**k):
    def ex(K,T,r):
        m=mat('#e6e3ee',ru=.6,amb=.16); casco(K,r,'#e6e3ee',al=1.18); bola((0,.03,.43),(.16,.15,.14),m,K,.012,n=20); [bola((s*.262,.0,.10),.085,m,K,.012,n=14) for s in(-1,1)]
        N_=mat('#3b3550',ru=.3,amb=.15); [tubo([(s*.104+.104*math.cos(a),-.285,-.012+.104*math.sin(a)) for a in np.linspace(0,tau,21)],.010,N_,K,0,n=6,sua=False) for s in(-1,1)]; tubo([(-.01,-.288,0),(.01,-.288,0)],.010,N_,K,0,n=6)
        torre([(-.52,.34,.28),(-.25,.27,.22),(.02,.205,.155)],mat('#2f6fd0','#2860b8',9,ru=.7,amb=.13),T,.013)
    return persona(p,e,tipo='pay',piel=('#e8b48c','#bf865c'),ropa='#2f6fd0',ropa2='#f4f0e6',pan='#dcb090',zap='#3b3550',pelo='#b9b4c6',extra=ex,w=w,**k)

def vec(i,az=0,man=None,w0=None,extra2=None,**ov):
    """vecino i de rojo (0) o azul (1); man=True lleva las mangas largas que esconden las manos"""
    c=(ROJ,AZU)[az]; q=dict(VE[i%6]); pe,ty=q.pop('pe'),q.pop('t'); q.update(ropa=c[0],ropa2=c[1]); q.update(ov)
    def ex(K,T,r):
        casco(K,r,pe)
        if ty=='mono': bola((0,.05,.40),(.13,.13,.12),mat(pe,ru=.5,amb=.13),K,.012,n=18)
        if ty=='cola': [tubo([(s*.25,.06,.05),(s*.36,.07,-.02),(s*.36,.05,-.22)],[.07,.085,.03],mat(pe,ru=.5,amb=.13),K,.012,n=12) for s in(-1,1)]
        if extra2: extra2(K,T,r)
    def f(p,e='calma',w=.014,**k):
        G.manga=q['ropa'] if (G.sm if man is None else man) else None; o=persona(p,e,tipo='pay',pelo=pe,extra=ex,w=w,**q,**k); G.manga=None; return o
    return f
G.sm=True
def abuela(p,e='serio',w=.014,**k): G.manga='#2f6fd0' if G.sm else None; o=_ab(p,e,w,**k); G.manga=None; return o
def _bigote(K,T,r):
    m=mat('#3a2418',ru=.5,amb=.13); [tubo([(s*.006,-.272,-.135),(s*.07,-.277,-.142),(s*.14,-.245,-.150)],[.030,.028,.008],m,K,.009,n=12) for s in(-1,1)]
def _corbatin(K,T,r):
    h=.40; m=mat('#17151d',ru=.5,amb=.12); corbatin(vac(T,(0,-.145,h-.05)))
def corbatin(p,s=1.,c='#c62b22'):
    q=vac(p,s=s); m=mat(c,ru=.4,amb=.2); [lamina([(0,.02),(k*.10,.065),(k*.10,-.065),(0,-.02)][::k],m,q,.035,.008) for k in(-1,1)]; bola((0,-.01,0),(.026,.026,.026),m,q,.006,n=12); return q
senor=lambda man=True,**k: vec(3,0,man,extra2=_bigote,**k)
def novio(p,e='feliz',w=.014,man=None,**k):
    def ex(K,T,r):
        casco(K,r,'#2b1d18',al=1.2,brillo=.6); corbatin(vac(T,(0,-.150,.35))); torre([(-.02,.055,.02,0,-.138),(.20,.075,.02,0,-.138),(.33,.045,.02,0,-.122)],mat('#ffffff',amb=.25),T,0)
    G.manga='#26232e' if (G.sm if man is None else man) else None; o=persona(p,e,tipo='pay',piel=('#f0c096','#cf9468'),ropa='#26232e',ropa2='#17151d',pan='#1f1d27',zap='#17151d',pelo='#2b1d18',extra=ex,w=w,**k); G.manga=None; return o
def novia(p,e='feliz',w=.014,**k):
    def ex(K,T,r):
        pe='#5a2f1c'; casco(K,r,pe,al=1.18); bola((0,.06,.36),(.15,.15,.13),mat(pe,ru=.5,amb=.13),K,.012,n=18); V_=mat('#ffffff',ru=.9,amb=.35); torre([(-.55,.40,.10,0,.30),(-.1,.34,.10,0,.27),(.25,.24,.10,0,.18),(.34,.12,.08,0,.12)],V_,K,.010); [bola((.235*math.cos(a),-.02+.2*math.sin(a),.24),.042,mat(('#ff9fc0','#ffffff')[i%2],amb=.25),K,.008,n=10) for i,a in enumerate(np.linspace(R(200),R(340),7))]
        torre([(-.66,.46,.38),(-.40,.34,.29),(-.10,.21,.17),(.02,.20,.155)],mat('#fffaf4',ru=.8,amb=.26),T,.014)
    G.manga='#fffaf4' if G.sm else None; o=persona(p,e,tipo='pay',piel=('#d99a6c','#b57447'),ropa='#fffaf4',ropa2='#ffe3ec',pan='#d99a6c',zap='#ffffff',pelo='#5a2f1c',extra=ex,w=w,**k); G.manga=None; return o
def mama(p,e='decidido',w=.014,con=True,**k):
    def ex(K,T,r):
        pe='#1d1720'; casco(K,r,pe,al=1.18); m=mat(pe,ru=.5,amb=.13); bola((.0,.20,.20),(.17,.15,.17),m,K,.012,n=18); [bola((s*.262,.02,.02),(.06,.08,.12),m,K,.012,n=14) for s in(-1,1)]; [bola((s*.285,-.03,-.13),.028,mat('#ffd35a',ru=.2,brillo=1.,amb=.25),K,.006,n=10) for s in(-1,1)]
        torre([(-.34,.235,.05,0,-.155),(-.05,.19,.03,0,-.148),(.16,.15,.03,0,-.140),(.30,.11,.03,0,-.125)],mat('#ffe9b8',ru=.8,amb=.2),T,.010); torre([(-.50,.33,.27),(-.25,.27,.22),(.0,.205,.155)],mat('#2f6fd0','#2860b8',9,ru=.7,amb=.13),T,.013)
        if con: con_=cono(vac(K,(0,0,-.10)),(0,-.70,0),(-90,0,0),.98); tubo([(.28*math.cos(a),-.02+.275*math.sin(a),-.085) for a in np.linspace(R(-70),R(250),24)],.012,mat('#2c2430',amb=.12),K,.004,n=6,sua=False)
    G.manga='#2f6fd0' if G.sm else None; o=persona(p,e,tipo='pay',piel=('#d99a6c','#b57447'),ropa='#2f6fd0',ropa2='#1d4690',pan='#d99a6c',zap='#8c3f38',pelo='#1d1720',extra=ex,w=w,**k); G.manga=None; return o
def policia(p,e='serio',w=.014,**k):
    def ex(K,T,r):
        casco(K,r,'#2b1d18'); A_=mat('#23407c',ru=.5,amb=.14); N_=mat('#17151d',ru=.3,amb=.1); torre([(.155,.29,.28),(.24,.30,.29),(.33,.37,.35),(.39,.30,.29),(.41,.05,.05)],A_,K,.013,ex=2); torre([(.15,.20,.13,0,-.24),(.175,.20,.13,0,-.24)],N_,K,.010,ex=2); bola((0,-.335,.285),(.045,.02,.055),mat('#ffd35a',ru=.2,brillo=1.,amb=.25),K,.006,n=14); _bigote(K,T,r); bola((.10,-.14,.24),(.035,.015,.04),mat('#ffd35a',ru=.2,brillo=1.,amb=.25),T,.005,n=12)
    G.manga='#2f6fd0'; o=persona(p,e,tipo='pay',piel=('#c98d5f','#a5683f'),ropa='#2f6fd0',ropa2='#1d4690',pan='#23305a',zap='#17151d',pelo='#2b1d18',extra=ex,w=w,**k); G.manga=None; return o
def mesero(p,e='panico',w=.014,**k):
    def ex(K,T,r): casco(K,r,'#7a4526'); corbatin(vac(T,(0,-.150,.35)),c='#17151d'); torre([(-.05,.196,.145),(.16,.195,.142),(.30,.19,.137)],mat('#b3262f',ru=.6,amb=.14),T,.010)
    G.manga='#f4f6fa'; o=persona(p,e,tipo='pay',piel=('#ffd9b8','#e0aa84'),ropa='#f4f6fa',ropa2='#d5dbe6',pan='#26232e',zap='#17151d',pelo='#7a4526',extra=ex,w=w,**k); G.manga=None; return o
def barra(y,z,a=40,ropa_=(),r=.17,w=.03,topes=(),figs=(),fs=1.5):
    """barra de acero con ropa tendida y estatuas; devuelve el eje, que puede girar"""
    E_=vac(None,(0,y,z)); m=mat('#c3ccd9',ru=.18,brillo=1.,amb=.16,cap=.5); tubo([(-a,0,0),(0,0,0),(a,0,0)],r,m,E_,w,n=18,sua=False)
    for x in topes: tubo([(x-.22,0,0),(x+.22,0,0)],r*1.75,mat('#23252e',ru=.5,amb=.1),E_,w,n=18,sua=False)
    for x,c in figs: figura(x,-.05,0,c,fs,p=E_,w=w)
    for i,(x,t,c) in enumerate(ropa_):
        v=vac(E_,(x,-r-.02,.02),(0,(-1)**i*3,0)); mm=mat(c,ru=.85,amb=.16)
        if t=='camisa': lamina([(-.34,0),(-.62,-.22),(-.50,-.44),(-.34,-.32),(-.36,-1.0),(.36,-1.0),(.34,-.32),(.50,-.44),(.62,-.22),(.34,0),(.12,0),(0,-.10),(-.12,0)],mm,v,.05,.02)
        if t=='pan': lamina([(-.32,0),(-.38,-1.15),(-.08,-1.15),(0,-.38),(.08,-1.15),(.38,-1.15),(.32,0)],mm,v,.05,.02)
        if t=='calz': lamina([(-.30,0),(-.34,-.34),(-.10,-.40),(0,-.28),(.10,-.40),(.34,-.34),(.30,0)],mm,v,.05,.02)
        [caja((s*.24,-.05,-.02),(.05,.07,.18),mat('#e0b070',amb=.2),v,0,.008) for s in(-1,1)]
    return E_
def cono(p,c=(0,0,0),rot=(0,0,0),s=1.,w=.012,boca=False):
    v=vac(p,c,rot,s); O_=mat('#ff7a22',ru=.45,amb=.2); B_=mat('#fff6e6',ru=.5,amb=.25); torre([(.0,.27,.27),(.035,.27,.27),(.04,.20,.20)],O_,v,w,ex=5); torre([(.04,.195,.195),(.17,.150,.150)],O_,v,w,ex=2); torre([(.17,.152,.152),(.30,.106,.106)],B_,v,w,ex=2); torre([(.30,.105,.105),(.46,.050,.050),(.475,.02,.02)],O_,v,w,ex=2); return v
def pastel(p,c,rot,s=1.,w=.014):
    v=vac(p,c,rot,s); B_=mat('#fffaf2',ru=.6,amb=.24); R_=mat('#ff8fb4',ru=.35,amb=.22,cap=.3); z=0; g=np.random.default_rng(2)
    torre([(-.05,.60,.60),(-.01,.62,.62),(0,.60,.60)],mat('#d9b45a',ru=.25,brillo=1.,amb=.2),v,w,ex=2)
    for r,h in((.54,.34),(.44,.32),(.345,.30),(.25,.27),(.16,.24)):
        torre([(z,r*.99,r*.99),(z+h*.9,r,r),(z+h,r*.95,r*.95)],B_,v,w,ex=2); torre([(z+h*.74,r*1.025,r*1.025),(z+h*.98,r*1.03,r*1.03),(z+h*1.03,r*.94,r*.94)],R_,v,w*.7,ex=2)
        k=int(r*34)
        for i in range(k): a=tau*i/k; l=g.uniform(.25,.60)*h; tubo([(r*1.02*math.cos(a),r*1.02*math.sin(a),z+h*.86),(r*1.03*math.cos(a),r*1.03*math.sin(a),z+h*.86-l)],[.030,.034],R_,v,w*.5,n=8)
        k=max(6,int(r*26)); [bola((r*1.02*math.cos(tau*i/k),r*1.02*math.sin(tau*i/k),z+.03),.034,mat('#ffd35a',amb=.25),v,w*.4,n=8) for i in range(k)]; z+=h
    for s_,c_ in((-.055,'#26232e'),(.055,'#ffffff')): torre([(z,.045,.04),(z+.13,.035,.03)],mat(c_,amb=.2),vac(v,(s_,0,0)),w*.5,ex=2); bola((s_,0,z+.17),.042,mat('#e8b48c',amb=.2),v,w*.5,n=12)
    return v
def figura(x,y,z,c='#d8362f',s=1.,g=0,w=.03,gi=0,p=None):
    """muñeco de futbolito: sin brazos, cuelga de la barra"""
    v=vac(p,(x,y,z),(gi,0,g),s); M_=mat(c,ru=.3,amb=.16,cap=.6); P_=mat('#e9b98c',ru=.35,amb=.16,cap=.5); N_=mat('#231c22',ru=.35,amb=.1,cap=.5); B_=mat('#f6f4ee',ru=.35,amb=.2,cap=.5)
    torre([(-.62,.40,.26),(-.3,.46,.30),(.1,.52,.33),(.38,.50,.30),(.56,.24,.20)],M_,v,w,ex=2.8); torre([(-1.05,.40,.27),(-.60,.41,.27)],B_,v,w,ex=2.8); torre([(-2.05,.26,.20),(-1.5,.29,.21),(-1.0,.34,.24)],P_,v,w,ex=3); torre([(-2.42,.30,.36,0,-.10),(-2.30,.32,.40,0,-.12),(-2.0,.27,.24,0,-.03)],N_,v,w,ex=3)
    K=vac(v,(0,0,.98)); bola((0,0,0),(.40,.37,.44),P_,K,w,n=28); bola((0,.05,.13),(.43,.40,.38),N_,K,w,n=28); bola((0,-.06,-.02),(.385,.345,.37),P_,K,0,n=28); [bola((k*.14,-.365,.02),(.045,.03,.06),N_,K,0,n=10) for k in(-1,1)]; tubo([(-.12,-.36,-.17),(0,-.375,-.19),(.12,-.36,-.17)],.018,N_,K,0,n=6); return v
PI_=('#eeb488','#d08f66')
_PA=[(.28,-.08,2.58),(.68,-.06,2.68)]
DEDOS=dict(
 corre=[((-.58,-.05,2.62),(-1.02,-1.05,1.72),(-.98,-.95,.22),.235),((-.16,-.02,2.52),(.02,.30,1.35),(.10,1.25,.75),.245),((.28,-.08,2.58),(.36,-.80,2.62),(.34,-.72,1.85),.235),((.68,-.06,2.68),(.80,-.62,2.74),(.77,-.56,2.10),.20),((-.78,-.05,3.25),(-1.42,-.35,3.15),(-1.72,-.60,2.62),.235)],
 pinza=[((-.58,-.05,2.62),(-.62,-.95,1.80),(-.22,-.80,.62),.235),((-.16,-.02,2.52),(.15,-.20,1.45),(.35,.25,.55),.245),((.28,-.08,2.58),(.66,-.10,1.60),(.85,.25,.80),.235),((.68,-.06,2.68),(1.12,-.05,1.85),(1.30,.25,1.15),.20),((-.78,-.05,3.25),(-1.35,-.75,2.20),(-.72,-.95,.95),.235)],
 abre=[((-.58,-.05,2.62),(-.95,-.75,1.65),(-.85,-.95,.55),.235),((-.16,-.02,2.52),(-.22,-.85,1.35),(-.20,-1.05,.25),.245),((.28,-.08,2.58),(.48,-.80,1.45),(.46,-1.0,.40),.235),((.68,-.06,2.68),(1.10,-.65,1.75),(1.12,-.85,.85),.20),((-.78,-.05,3.25),(-1.60,-.55,2.45),(-1.75,-.95,1.55),.235)])
def dedos_corre(ph,amp=1.):
    """el índice y el medio como piernas; ph en vueltas"""
    o=[]
    for k,(x0,r,f) in enumerate(((-.58,.235,0),(-.06,.245,.5))):
        a=tau*(ph+f); y=-1.05*amp*math.cos(a); al=max(0,math.sin(a)); z=.24+.85*amp*al; o.append(((x0,-.04,2.58),(x0*1.35+(-.1 if k==0 else .08),y*.45-.45-.25*al,1.50+.28*al),(x0*1.35+(-.08 if k==0 else .10),y,z),r))
    b=.06*math.sin(tau*ph*2); return o+[((.28,-.08,2.58),(.36,-.80,2.62+b),(.34,-.72,1.85+b),.235),((.68,-.06,2.68),(.80,-.62,2.74+b),(.77,-.56,2.10+b),.20),((-.78,-.05,3.25),(-1.42,-.35,3.15-b),(-1.72,-.60,2.62-b),.235)]
class Mano:
    def __init__(s,esc=1.18,lado=1): s.v=vac(None,s=(esc*lado,esc,esc)); s.q=None
    def pon(s,modo,loc=None,rot=None):
        for h in list(s.v.children): borra(h)
        manaza(s.v,modo); 
        if loc is not None: s.v.location=loc
        if rot is not None: s.v.rotation_euler=[R(a) for a in rot]
        return s
def manaza(p,modo='corre',w=.05,man=('#5f86e0','#f4f1ea')):
    """mano gigante de niño; en modo corre anda sobre el índice y el medio, con las uñas al frente"""
    v=vac(p); S_=mat(PI_[0],PI_[1],.5,ru=.6,amb=.14); U_=mat('#f7cdb8',ru=.25,amb=.16,brillo=.6); P_=mat(PI_[1],ru=.6,amb=.1)
    torre([(2.35,.70,.34),(2.6,.90,.42),(3.1,.94,.46),(3.6,.84,.44),(3.95,.60,.42),(4.1,.5,.4)],S_,v,w,ex=2.7)
    D_=DEDOS[modo] if isinstance(modo,str) else modo
    for a,b,c,r in D_:
        a,b,c=V(a),V(b),V(c); tubo([a,(a+b)/2+V((0,-.06,.04)),b,(b+c)/2+V((0,-.03,0)),c],[r*1.04,r,r*1.02,r*.95,r*.90],S_,v,w,n=22); u=(c-b).normalized(); f=V((0,-1,0)); f=(f-u*f.dot(u)).normalized(); o=bola((0,0,0),(r*.62,r*.22,r*.74),U_,v,w*.35,n=18); o.location=c+u*r*.30+f*r*.80; o.rotation_mode='QUATERNION'; o.rotation_quaternion=(-u).to_track_quat('Z','Y') if abs(u.z)>.2 else u.to_track_quat('Z','Y')
        k=b+f*r*.86; tubo([k+V((-r*.42,0,.05)),k+V((0,-.03,.07)),k+V((r*.42,0,.05))],.022,P_,v,0,n=6)
    for x in(-.56,-.16,.27,.66): bola((x,-.36,2.82),(.17,.10,.15),S_,v,0,n=14)
    L=[V((0,.05,3.95)),V((.05,.25,4.6)),V((.2,1.0,5.8)),V((.5,3.0,7.8)),V((.9,6,10.5)),V((1.4,10,15))]; C=curva3(np.array([tuple(h) for h in L]),12); tubo([tuple(h) for h in C[:22]],[.52+.01*i for i in range(22)],S_,v,w,n=24,sua=False); ms=[mat(c,ru=.85,amb=.14) for c in man]
    i0=13; k=0
    while i0<len(C)-3: P=C[i0:i0+5]; tubo([tuple(h) for h in P],.84+.012*i0,ms[k%2],v,w,n=28,sua=False); i0+=4; k+=1
    tubo([tuple(h) for h in C[11:14]],.95,ms[1],v,w,n=28,sua=False); return v
def nino(p,i,e='feliz',w=.010,**k):
    pe=('#7a3b1e','#1f1a22')[i]; c=(('#5f86e0','#f4f1ea'),('#f2b632','#d9502f'))[i]
    def ex(K,T,r):
        casco(K,r,pe,al=1.20); m=mat(pe,ru=.5,amb=.13)
        if i==0: [tubo([(s*.02,-.10,.33),(s*.10,-.12,.42),(s*.16,-.10,.44)],[.06,.045,.01],m,K,.010,n=10) for s in(-1,1)]; [bola((s*x,-.258,-.05+z),.012,mat('#c9805a',amb=.15),K,0,n=8) for s in(-1,1) for x,z in((.15,0),(.185,.02),(.17,-.035))]
        else: [bola((.20*math.cos(a),.02+.20*math.sin(a),.25),.12,m,K,.010,n=14) for a in np.linspace(0,tau,9)[:-1]]; bola((0,0,.33),.15,m,K,.010,n=14)
    return persona(p,e,tipo='pay',piel=(PI_,('#a8734c','#855534'))[i],ropa=c[0],ropa2=c[1],pelo=pe,extra=ex,w=w,**k)
def arco(y,w=.02):
    m=mat('#fff6ea',amb=.2); P=[(-1.7,y,0),(-1.7,y,2.2),(-1.2,y,3.2),(0,y,3.6),(1.2,y,3.2),(1.7,y,2.2),(1.7,y,0)]; tubo(P,.07,m,None,w); g=np.random.default_rng(1)
    for c in curva3(np.array(P,float),16): [bola(tuple(c+np.array((g.normal()*.07,-.06+g.normal()*.05,g.normal()*.07))),g.uniform(.07,.13),mat(('#ff9fc0','#ffffff','#7cbf5a','#ffd76a')[int(g.integers(4))],amb=.2),None,w*.5,n=10) for _ in range(2)]
def pasto():
    V1=mat('#68b150',ru=.95,amb=.13,bump=.15); V2=mat('#78bf5e',ru=.95,amb=.13,bump=.15)
    for i in range(24): caja((0,-12+i*3.6,-.1),(8.0,3.6,.2),(V1,V2)[i%2],None,0)
    g=mat('#6fae4a','#5a9a3e',.8,ru=.95,amb=.12,bump=.3); [caja((s*24,38,-.12),(40,100,.2),g,None,0) for s in(-1,1)]; B_=mat('#f6f8f4',ru=.8,amb=.22); caja((0,38,.006),(.24,100,.014),B_,None,0); return B_

ROPA=[(-2.9,'camisa','#ffd35a'),(-1.6,'calz','#ffffff'),(-.35,'pan','#3f8fc9'),(1.0,'camisa','#ff8fb4'),(2.35,'calz','#8fd0a0'),(3.5,'pan','#d9502f')]
def pueblo(tono='dia',barras=True,far=False,casas=True,arb=True):
    """calle del pueblo sobre el césped, con barras y estatuas; devuelve los ejes"""
    lugar(tono,piso_=False,far=far,casas=casas,arb=arb); pasto()
    if not barras: return []
    return [barra(9,7.6,ropa_=[(x*1.25,t,c) for x,t,c in ROPA[1:]],figs=[(-3.3,'#2f6fd0')]),barra(24,9.6,ropa_=[(x*1.5,t,c) for x,t,c in ROPA[::-1]],figs=[(5.0,'#d8362f')],fs=1.9)]
def nin(i): return lambda p,e='feliz',**k:nino(p,i,e,**k)
GA=dict(br=(((-.38,-.16,.12),(-.31,-.36,.245)),((.38,-.16,.12),(.31,-.36,.245))),dedos=((0,-1,-.2),(0,-1,-.2)),palma=((0,-.2,-1),(0,-.2,-1)))
def futbolito(LA=50.,figs=True,casas=True,AN=17.):
    """el pueblo visto como mesa: madera, césped, rayas, porterías, barras"""
    niebla('#cfe6f5',.0022,.7); cielo([(0,'#ffe2b8'),(.35,'#f3b98a'),(1,'#b97a63')],'#ffe9d2',.72,1.,None,2.3,(1,1,2.6)); sol(3.2,'#fff0d2',(-.45,.55,-1.0),2)
    V1=mat('#5fb04a',ru=.9,amb=.14); V2=mat('#6fc058',ru=.9,amb=.14); B_=mat('#f8faf5',ru=.8,amb=.25); y0=-10; my=23
    n=int((LA-y0)/6)+1; [caja((0,y0+i*6+3,-.1),(AN*2,6,.2),(V1,V2)[i%2],None,0) for i in range(n)]
    def li(x0,y0_,x1,y1_,a=.45): caja(((x0+x1)/2,(y0_+y1_)/2,.03),(abs(x1-x0)+a,abs(y1_-y0_)+a,.05),B_,None,0)
    li(-AN+1,y0,-AN+1,LA-1); li(AN-1,y0,AN-1,LA-1); li(-AN+1,LA-1,AN-1,LA-1); li(-AN+1,my,AN-1,my); li(-7,LA-10,7,LA-10); li(-7,LA-10,-7,LA-1); li(7,LA-10,7,LA-1)
    tubo([(5*math.cos(tau*i/60),my+5*math.sin(tau*i/60),.05) for i in range(61)],.22,B_,None,0,n=8,sua=False)
    MA=mat('#a8623a','#8f4f2c',.35,ru=.45,amb=.14,est=(1,6,6),cap=.3); N_=mat('#3a2a2a',amb=.1); L=LA-y0+8; cy=(LA+y0)/2
    [caja((s*(AN+1.2),cy,3.2),(2.4,L,7.0),MA,None,.3,.06) for s in(-1,1)]; caja((0,LA+1.2,3.2),(AN*2+4.8,2.4,7.0),MA,None,.3,.06); [caja((s*(AN+1.2),cy,6.9),(2.7,L+.4,.5),N_,None,.15,.05) for s in(-1,1)]; caja((0,LA+1.2,6.9),(AN*2+5.1,2.7,.5),N_,None,.15,.05)
    caja((0,LA-.05,1.9),(8,.3,3.8),mat('#1b1720',amb=.05),None,.05,0); [tubo(P,.28,B_,None,.05,n=12,sua=False) for P in([(-4.1,LA-.5,0),(-4.1,LA-.5,4)],[(4.1,LA-.5,0),(4.1,LA-.5,4)],[(-4.1,LA-.5,4),(4.1,LA-.5,4)])]
    CS=(('#e58a7a','#7a4a52'),('#8cc3dc','#4b6b93'),('#f2d27a','#a4583f'),('#a9d3a2','#56705a'),('#c9a9dc','#5f5384'),('#f0b48a','#7f5240')); k=0
    if casas:
        for y in(10,17,29,36,43):
            for x in(-12.6,-7.0,7.0,12.6):
                if y>LA-9 or (y==43 and abs(x)<8): continue
                casita(vac(None,(x,y,0),(0,0,(k%3-1)*4),.82),*CS[k%6],al=3.3+.4*(k%3)); k+=1
        [arbol(x,y,3.2) for x,y in((-9.8,13),(9.9,14),(-3.9,17),(3.9,31),(-9.8,33),(9.8,40),(-4.,38)) if y<LA-6]
    E=[]
    if figs: E=[barra(y,9.2,AN+6,[(x*2.3,t,c_) for x,t,c_ in (ROPA if i%2 else ROPA[::-1])[i%2::2]],.26,.05,(-AN+1,AN-1),figs=[(x,('#d8362f','#2f6fd0')[c]) for x in((-9.8,9.8),(-5.2,5.2),(-9.8,9.8))[i]],fs=2.35) for i,(y,c) in enumerate(((14,0),(27,1),(40,0))) if y<LA-4]
    return E
def gigantes(LA=50.,z=-19.,s=26.,x=(-9.3,9.6),y=11): return [Actor(nin(i),None,(x[i],LA+y,z),(0,0,(-6,6)[i]),s,se=.3*i) for i in(0,1)]
def halo(p,n=12,r0=.1,r=.8,c='#ffe27a'):
    q=vac(p); m=mat(c,em=1.3,nie=False); [lamina([(r0*math.cos(a),r0*math.sin(a)),(r*math.cos(a-.10),r*math.sin(a-.10)),(r*math.cos(a+.10),r*math.sin(a+.10))],m,q,.004,0) for a in np.linspace(0,tau,n+1)[:-1]]; return q
def caja_zapatos(w=.02):
    """adentro de la caja de zapatos: cartón, papel de seda y una media"""
    C1=mat('#c99a63','#bd8d57',3,ru=.9,amb=.16,bump=.15); C2=mat('#b5854f',ru=.9,amb=.14); caja((0,2,-.1),(13,15,.2),C1,None,0); [caja((s*6.3,2,3.4),(.3,15,7),C2,None,.02,.03) for s in(-1,1)]; caja((0,9,3.4),(13,.3,7),C1,None,.02,.03)
    P_=mat('#fdf6ee',ru=.9,amb=.28); g=np.random.default_rng(4)
    for i in range(26): x=g.uniform(-5.8,5.8); y=g.uniform(3.2,8.4); z=g.uniform(.0,.5)+.18*(y-3); bola((x,y,z),(g.uniform(.7,1.3),g.uniform(.5,.9),g.uniform(.35,.7)),P_,None,w,rot=(g.uniform(-20,20),g.uniform(-20,20),g.uniform(0,90)),n=10)
def media(p,w=.02):
    q=vac(p); m=[mat('#ffffff',ru=.95,amb=.25),mat('#d9502f',ru=.95,amb=.18)]; P=curva3(np.array([(-1.5,.3,.25),(-.6,.25,.28),(.3,.1,.30),(1.0,-.1,.32),(1.5,-.5,.30)]),10)
    for i in range(0,len(P)-3,4): tubo([tuple(h) for h in P[i:i+5]],.34,m[(i//4)%2],q,w,n=18,sua=False)
    return q
def nacho(p,c,rot=(0,0,0),s=1.,w=.006): q=vac(p,c,rot,s); lamina([(0,.10),(.09,-.06),(-.09,-.06)],mat('#f2b632','#d98f1e',18,ru=.7,amb=.22),q,.018,w); return q
def fuente_nachos(p,w=.012):
    q=vac(p); torre([(0,.30,.30),(.03,.34,.34),(.16,.44,.44),(.18,.43,.43)],mat('#d8362f',ru=.3,amb=.16,cap=.4),q,w,ex=2); g=np.random.default_rng(6); [nacho(q,(.30*math.cos(a)*b,.30*math.sin(a)*b,.18+.22*(1-b)),(g.uniform(-60,60),g.uniform(-60,60),g.uniform(0,180)),1.5) for a,b in zip(g.uniform(0,tau,34),g.uniform(0,1,34))]; bola((0,0,.36),(.17,.17,.08),mat('#ffd23a',ru=.25,amb=.25,cap=.5),q,w*.6,n=16); return q
def iglesia(p,w=.05):
    q=vac(p); B=mat('#f4efe2',ru=.8,amb=.18); T_=mat('#8c3f38',ru=.7,amb=.14); caja((0,3.,2.4),(5.,6.,4.8),B,q,.05,w); obj([(-2.9,-.3,4.7),(2.9,-.3,4.7),(2.9,6.3,4.7),(-2.9,6.3,4.7),(0,-.3,7.2),(0,6.3,7.2)],[(0,1,4),(2,3,5),(0,4,5,3),(1,2,5,4),(3,2,1,0)],T_,q,w,False)
    for s in(-1,1):
        for y in(-.35,1.05): caja((s*.95,y,6.6),(.35,.35,3.8),B,q,.03,w)
    caja((0,.35,8.6),(2.5,2.0,.3),B,q,.03,w); obj([(-1.4,-.75,8.7),(1.4,-.75,8.7),(1.4,1.45,8.7),(-1.4,1.45,8.7),(0,.35,11.)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(3,2,1,0)],T_,q,w,False)
    ca=vac(q,(0,.35,8.3)); torre([(-1.15,.62,.62),(-1.0,.52,.52),(-.5,.38,.38),(-.15,.24,.24),(0,.05,.05)],mat('#f0b13a',ru=.2,brillo=1.,amb=.2,cap=.5),ca,w*.7,ex=2); bola((0,0,-1.2),.14,mat('#5b3a22',amb=.14),ca,w*.5,n=12)
    caja((0,-.08,1.3),(1.5,.15,2.6),mat('#6b3c2a',ru=.6,amb=.14),q,.03,w*.6); bola((0,-.05,3.7),(.6,.10,.6),mat('#7fb7e0',ru=.15,amb=.35,brillo=.7),q,w*.5,n=24); return q,ca
def negro2(k=.5):
    from tomas_base import negro_; return negro_(k)
