# El mensaje a la novia: base común
import extra, elenco, mama as MM_, calle as KA; MM_.S=lib.S
from extra import celu
from colibri import Colibri, novia, domingo, ramo
NT=int(TOMA[1:3]); GR='calle' if NT<=14 or NT in(24,26) else 'puente' if NT<=29 else 'cedeno'
EXT=[0.]; TOM={}; PJ={}; EN=[]; pose=None; t0=0; du=1
def toma(*ids):
    def d(f): [TOM.__setitem__(i,f) for i in ids]; return f
    return d
def pon_toma(i):
    """arma la toma i: guarda a los que no salen y deja pose(f) lista"""
    global pose,t0,du,TID
    TID=i; a,b=next((a,b) for q,a,b in TI['tomas'] if q==i); t0=a/FPS; du=(b-a)/FPS; EN.clear(); EXT[0]=EXG
    for o in LUZ: o.hide_render=True
    for n,(o,fu) in PJ.items(): fu()
    S.render.use_motion_blur=False; g=TOM[i](); pose=lambda f: g(f/FPS,f/FPS-t0,f)
def pj(n,crea,fuera):
    if n not in PJ:
        an=set(S.collection.objects); o=crea(); PJ[n]=(o,lambda:fuera(o))
        for q in set(S.collection.objects)-an: q['de']=n
    return PJ[n][0]
LEJ=(0,0,-600,0)
def _an():
    from personajes import angel; return angel(flota=False)
def _ch():
    g=elenco.chepe(); g.llavec.hide_render=True; [setattr(o,'hide_render',True) for o in g.cordon+list(g.llavec.children_recursive)]; return g
def _chd(): g=_ch(); domingo(g); return g
gente=lambda o:o.pon(0,LEJ)
ANGEL=lambda:pj('A',_an,gente); CHEPE=lambda:pj('C',_ch,gente); CHEPED=lambda:pj('CD',_chd,gente); NOVIA=lambda:pj('N',novia,gente)
PULPO=lambda:pj('P',lambda:Pulpo(.70),lambda o:o.pon(LEJ)); COLI=lambda e=.62:pj('Q',lambda:Colibri(e),lambda o:o.pon(LEJ))
def cosa(n,crea):
    return pj(n,crea,lambda o:setattr(o,'location',(0,0,-600)))
TELS=lambda n,img,e=1.4: cosa('tel'+n,lambda:celu(img,e))
# ---- luz de cara: una llave cálida, un relleno frío y un contraluz que siguen al personaje
LUZ=[]
def luces(c,az=-35,e=26,col='#ffe6c8',rel=.22,con=.9,d=1.9,alt=1.0,s=1.1,ccon='#ffd9a0'):
    global LUZ
    if not LUZ: LUZ+= [area((0,0,-500),(0,0,0),1,1,'#ffffff') for _ in range(3)]
    c=V(c)
    for o,a,dd,h,en,cc,sz in zip(LUZ,(az,-az*1.1+8,180+az*.6),(d,d*1.15,d*.95),(alt,alt*.35,alt*1.35),(e,e*rel,e*con),(col,'#cfe0ff',ccon),(s,s*1.8,s*.7)):
        o.hide_render=False; o.location=c+V((dd*sn(R(a)),-dd*cs(R(a)),h)); o.rotation_euler=(c-o.location).to_track_quat('-Z','Y').to_euler(); o.data.energy=en; o.data.color=lin(cc)[:3]; o.data.size=sz
def CK(t,*k,mano=1.4,sh=0,rol=0,T=0):
    """cámara por claves: (inicio,dura,lugar,mira,lente,f,foco)"""
    v=[np.array(k[0][2],float),np.array(k[0][3],float),k[0][4],k[0][5],np.array(k[0][6] if len(k[0])>6 and k[0][6] else k[0][3],float)]
    for q in k[1:]:
        u=ss(q[0],q[0]+q[1],t); w=[np.array(q[2],float),np.array(q[3],float),q[4],q[5],np.array(q[6] if len(q)>6 and q[6] else q[3],float)]; v=[a+(b-a)*u for a,b in zip(v,w)]
    s=sh*np.array([sn(t*61),sn(t*53+1),sn(t*71+2)])*.012; r=rol+sh*.6*sn(t*47)
    camara(tuple(v[0]+s),tuple(v[1]+s*.4),v[2],v[3],tuple(v[4]),T or t+t0,mano,r)
def orden(k): return k
# ---- correr y caminar
def corre(q,l=.30,h=.20,ab=.075,incl=1):
    P={}
    for s in(-1,1): a=q+(0 if s>0 else math.pi); z=h*max(0,-sn(a)); P[s]=((s*ab,-l*cs(a),z),(38*max(0,-sn(a-.5)) if incl else 0)-14*max(0,cs(a))*(1 if h>.1 else .6))
    return P
def braceo(q,s,amp=1): a=q+(math.pi if s>0 else 0); k=cs(a)*amp; return P_((s*.255,-.13-.17*k,.13+.13*max(0,k)),(-s*.25,-.75,.45+.5*k),(-s,0,-.1),'puno',(s*.8,.7,-.5))
CABEZA=lambda s:P_((s*.285,-.13,.72),(-s*.10,.05,1),(-s,.10,-.1),'suelta',(s,.1,-.4))
ATRAS=lambda s:P_((s*.09,.215,.02),(-s*.9,.1,-.25),(0,1,0),'suelta',(s,.55,.1))
CAE=lambda s:P_((s*.300,-.05,-.040),(s*.04,-.25,-1),(-s,0,0),'suelta',(s*.7,.7,-.4))
SECRETO=lambda s:P_((s*.165,-.215,.455),(-s*.10,-.10,1),(-s*1,.10,0),'abierta',(s,.1,-.7))
DOS=lambda s:P_((s*.215,-.30,.40),(-s*.05,-.12,1),(-s*.15,-1,.05),'dos',(s,.3,-.8))
MOSTR=P_((-.10,-.36,.27),(.10,-.20,1),(.30,-1,.05),'abierta',(-1,.3,-.7))
SUPL=lambda s:P_((s*.035,-.27,.33),(-s*.12,-.30,1),(-s,.05,.05),'suelta',(s,.35,-.6))
def pon_tel(o,g,s=-1,rx=-10,rz=8,arr=.135,af=.052): T_,de,pa_=g.mw[s]; e=g.root.scale[0]; o.location=T_+de*arr*e+pa_*af*e; o.rotation_euler=(R(rx),0,R(rz))
hab=lambda q,f,k=1,s=0,r=.35: bo(q,f,k,s,r*(1-min(1,abre(q,f)*2)))
def cab_h(q,f,T,k=3,s=0): return mas(vivo(T,s,.7),(3-k*abre(q,f)*1.6,0,0))
CTR=SN=None
exec(open('esc_'+GR+'.py').read())
