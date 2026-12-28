"""Contexto de cada toma: cámara, muñecos, la Máquina, trampas y gente. Uso:
python motor_l.py salida ancho alto muestras cuadro1,cuadro2,...   (dibuja cuadros globales, agrupados por lugar)"""
import sys,os; A0=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A0,A0+'/com']
from tiempos_l import TOMAS,POR,FPS,NF; from mundo_l import *; from actores import *; import poses as PO
TN={}; LUG={}
def s_(lugar,*ids):
    def f(fn): [TN.__setitem__(i,fn) or LUG.__setitem__(i,lugar) for i in ids]; return fn
    return f
QUIEN=dict(mateo='Mateo',tencha='Tencha',rolo='Rolo',chepito='Chepito')
def pz(n,b,u):
    r=brazos(b,u)
    if n=='rolo': r=[((c[0]*1.55,c[1]+.12),(m[0]*1.45,m[1]*1.0+.14),a) for c,m,a in r]
    if n=='tencha': r=[(c,(m[0],m[1]-.09*(1.15<m[1]<1.55)),a) for c,m,a in r]
    if n=='chepito': r=[((c[0]*.95,c[1]+.05),(m[0],m[1]+.05),a) for c,m,a in r]
    return r
class Ctx:
    def __init__(c,w,T,u): c.w=w; c.T=T; c.u=u; c.D=T['D']; c.k=u/c.D; c.t=T['t']+u; c.L=T['L']; c.id=T['id']
    def l(c,i=0,f=0.): q=c.L[i]; return q[2]+f*(q[3]-q[2])
    def fin(c,i=-1): return c.L[i][3]
    def ha(c,q): return any(x[0]==q and x[2]<=c.u<x[3] for x in c.L)
    def s(c,a,b): return sua(a,b,c.u)
    # cámara -----------------------------------------------------------
    def cam(c,p0,l0,p1=None,l1=None,lens=50,r0=0,r1=None,ea=None,tem=1.):
        k=(ea or (lambda x:x*x*(3-2*x)))(c.k); p=lp(p0,p1 or p0,k); q=lp(l0,l1 or l0,k); T_=ruido(c.t,3)*.010*tem; apunta(c.w.cam,p+T_,q+T_*.5,lens,r0+((r1 if r1 is not None else r0)-r0)*k)
    def pl(c,x,y,h,H,push=.10,lens=50,dx=0.,dz=0.,r0=0,r1=None,mx=0.,H2=None,h2=None,ea=None,tem=1.):
        """encuadre de alto H (metros) centrado en (x,h); push acerca; dx,dz mueve la cámara a un lado; mx viaja a lo ancho"""
        a=H*lens/36; b=(H2 or H*(1-push))*lens/36; z2=h if h2 is None else h2; c.cam((x+dx,y-a,h+dz),(x,y,h),(x+dx+mx,y-b,z2+dz),(x+mx,y,z2),lens,r0,r1,ea,tem*H/2)
    # muñecos ----------------------------------------------------------
    def m(c,n,x,y,z=0.,e='calma',b='lados',mir=None,caja=None,caja_y=None,esc=1.,girar=0.,yaw=0.,rueda=0.,hund=0.,extra=None,num=None,som=1.,habla=None,lejos=False,key=None,cos=False,hu=None,ven=False,suelo=0.,mano_=True,**o):
        t=c.t; se=abs(hash(n) if 0 else sum(map(ord,n)))%7
        if isinstance(e,list): E_=pista(c.u,e,parp=False)
        else: E_=dict(EX[e]) if isinstance(e,str) else e
        on=(c.ha(QUIEN.get(n,'-')) and hu is None) if habla is None else habla; E_=boca(ojos(E_,t,se,mir),t,on,se) if key is None else E_; E_={**E_,'od':min(E_['od'],1.42/max(.12,E_['ey']))}; br=pz(n,b,c.u); bob=.006*math.sin(t*2.6+se)
        br0=br
        def hace():
            br=br0
            if n=='mateo':
                if o.get('sent'): S_=-.56; br=[((c_[0],c_[1]+S_),(m_[0],m_[1]+S_),a_) for c_,m_,a_ in br]; d=PO.frente_(E_,t,br=br,yaw=yaw,rueda=rueda,hund=hund,mochila=False,H=(0,.26),C=(0,.73+bob),pies=((-.19,.0),(.19,.0)),rod=((-.27,.33),(.27,.33)),piernas_encima=True); hc=(0,.73+bob+.275*1.10/.92)
                else: d=PO.frente_(E_,t,br=br,yaw=yaw,rueda=rueda,hund=hund,mochila=False,C=(0,1.29+bob)); hc=(0,1.29+bob+.275*1.10/.92)
            elif n=='tencha':
                F=lambda d:None; d=tencha(E_,t,br,para=o.get('para',False),yaw=yaw,num=7 if num is None else (None if num==0 else num),pollo=o.get('pollo',False),cabp=o.get('cabp')); hc=(0,1.455)
                if o.get('dl'): pass
            elif n=='rolo':
                d=rolo(E_,t,br,num=1 if num is None else num,yaw=yaw) if num!=0 else rolo_sin(E_,t,br); hc=(0,1.72)
                if o.get('dl'): q=Dib(); q.f(blob([(-.16,1.16),(.16,1.16),(.20,.95),(.27,.62),(0,.52),(-.27,.62),(-.20,.95)],5),'#fff1d6',som='#dcc39c',d=.04); [q.f(box(x-.022,0,x+.022,2).intersection(blob([(-.16,1.16),(.16,1.16),(.20,.95),(.27,.62),(0,.52),(-.27,.62),(-.20,.95)],5).buffer(-.003)),'#e0463c',0) for x in(-.16,-.08,0,.08,.16)]; d.mete(q)
                if o.get('esp'): espuma(d,[(-.17,1.92,.05),(-.08,1.95,.06),(.03,1.96,.055),(.14,1.93,.05),(-.12,1.06,.05),(.10,.98,.06),(.02,1.10,.04)])
            elif n=='chepito': d=chepito(E_,t,o.get('cab',False),yaw=yaw,br=br,num=o.get('bol')); hc=(0,1.59)
            elif n in('burrito','estrella','gallo'): d=mascara(n,t,br,ph=o.get('ph',0)); hc=(0,1.55)
            elif n=='gotera': return gotera(t)
            else: i=int(n[3:]); d=relleno(i,t,num=num,br=br,dl=() if o.get('dl') else None,E2=E_); hc=(0,1.52)
            if n=='tencha': br=[tuple([(q[0][0]*.8,q[0][1]*.8),(q[1][0]*.8,q[1][1]*.8),q[2]]) for q in br]; hc=(0,hc[1]*.8)
            if ven: venda(d,*hc,k=(1.1 if n not in('rolo','tencha') else 1.0 if n=='rolo' else .84))
            if hu is not None: cuchara(d,.0+.10,hc[1]-.215*(.8 if n=='tencha' else 1),huevo=hu)
            if cos:
                if n=='tencha': q=Dib(); costal(q,.88,se); d.mete(q.mueve(lambda g:A.scale(g,.8,.8,origin=(0,0))))
                else: costal(d,.88,se)
            if o.get('pl'): plato(d,0,br[0][1][1]+.10,.15); [d.f(elip(k*.12,br[0][1][1]+.02,.05,.05),'#ffffff',.008) for k in(-1,0,1)]
            if o.get('go'): d.mete(mueve(gotera(t,.46),.315,1.325) if n!='tencha' else mueve(gotera(t,.46),.285,.985))
            if caja is not None:
                L=[np.array(q[1]) for q in br]; pc=((L[0]+L[1])/2 if caja_y is None else np.array(caja_y)); q=pizza2(**(caja if isinstance(caja,dict) else {}),t=t) if isinstance(caja,dict) else pizza2(); q=A_mueve(q,pc[0],pc[1]+.03); d.mete(q)
                for i in(0,1):
                    m_=br[i][1]
                    if abs(m_[0]-pc[0])<.34 and abs(m_[1]-pc[1])<.12: mano(d,m_,90,True,0) if n=='mateo' else None
            if extra: extra(d,br,hc)
            return d
        kk=None if key is None else (n,key)
        return c.w.fig(hace,x,y,z,esc,girar,kk,lejos,som,suelo=suelo)
    def gm(c,n,x,y,z,g,h=1.0,**o):
        a=math.radians(g); return c.m(n,x+math.sin(a)*h,y,z+(1-math.cos(a))*h,girar=g,**o)
    def d(c,dib,x,y,z,esc=1.,girar=0.,key=None,som=0.,lejos=False): return c.w.fig(dib,x,y,z,esc,girar,key,lejos,som)
    def maq(c,an=None,mira=(0,0),foco='#ffe27a',loco=None,parp=0.,papel=False,x=None,y=None,esc=EMQ,z=0.,girar=0.,extra=None):
        on=c.ha('Máquina'); an=an or ('cerrada','habla','grita','habla','grita')[int(c.t*8.5)%5] if on else (an or 'cerrada'); x=MAQ[0] if x is None else x; y=MAQ[1] if y is None else y; q=int(c.t*6)%2; mi=(round(mira[0],1),round(mira[1],1)); key=('maq',an,q,foco,mi,None if loco is None else round(loco,1),round(parp,1),papel,None if extra is None else c.id)
        def h(): d=maquina(q/6+.01,an,foco,papel,mira=mi,loco=loco,parp=round(parp,1)); extra and extra(d); return d
        c.w.fig(h,x,y,z+(.03*math.sin(c.t*22)*esc/2 if on else 0),esc,girar,key,False,2.2)
    def gente(c,F,e='sonrie',b='lados',y0=3.,x0=0.,sx=1.5,sy=1.7,hop=None,i0=0,num=True,hueco=1.3,lejos=True,mir=None,quita=(),**o):
        """filas F=[n,n,...] hacia el fondo; hop(i)->altura"""
        i=i0; g=np.random.default_rng(12+i0)
        for r,n in enumerate(F):
            for k in range(n):
                x=x0+(k-(n-1)/2)*sx+g.uniform(-.18,.18); y=y0+r*sy+g.uniform(-.25,.25); i+=1
                if abs(x-x0)<hueco or i in quita: continue
                ee=e if isinstance(e,str) else e[i%len(e)]; bb=b if isinstance(b,(str,tuple)) else b[i%len(b)]; z=hop(i) if hop else 0.
                c.m('rel%d'%(i%12),x,y,z,ee,bb,mir=mir,num=0 if not num else (i*7+11)%98+2,key=(ee,str(bb),i%36,num,mir,str(sorted(o.items()))),lejos=lejos,**o)
    def caen(c,L,e0='susto',b0='lados',sz=1.):
        """L=[(i,j,ti,rel)]: gente parada sobre la trampa, que se abre en ti"""
        d={}
        for i,j,ti,r in L:
            u=c.u-ti; d[(i,j)]=sua(0,.16,u)*(1-0*u)
            if r is None: continue
            f=max(0,u-.10); z=-5.5*f*f-.6*f
            if z<-3.0: continue
            if isinstance(r,str): n_,r_=r,0
            else: n_,r_='rel%d'%(r%12),r
            ca=u>.02; c.m(n_,2*i,2*j+.12,z,'panico' if ca else e0,'arriba' if ca else b0,num=None,key=('cae',ca,e0,b0,r),girar=(6 if r_%2 else -6)*min(1,f*3),som=0 if ca else 1,habla=False)
        return d
    def foco(c,x,y,z=0.,r=1.1,k=0,f=1.,col='#fff0b0',desde=None): c.w.alumbra(x,y,z,r,9,k,col,f,desde)
def A_mueve(d,x,y): return d.mueve(lambda q:A.translate(q,x,y))
def rolo_sin(E_,t,br):
    q=F_.boleto; F_.boleto=lambda *a:Dib()
    try: return rolo(E_,t,br)
    finally: F_.boleto=q
LG=dict(feria=FeriaL,cocina=Cocina,afuera=Afuera)
def cuadro(w,T,u):
    w.limpia(); c=Ctx(w,T,u); w.luz(1.); 
    if isinstance(w,FeriaL): w.trampas({}); w.abre(0,0); [o.__setattr__('hide_render',False) for o in getattr(w,'apag',[])]
    if isinstance(w,Cocina): w.puerta(0); w.noche[1].hide_render=T['id']=='J03'
    r=TN[T['id']](c); 
    if isinstance(w,FeriaL): w.trampas(r if isinstance(r,dict) else {})
    if not (isinstance(r,tuple) and r[0]=='luz'): pass
    bpy.context.view_layer.update()
def de(f):
    t=f/FPS+1e-6; T=[q for q in TOMAS if q['t']<=t][-1]; return T,t-T['t']
if __name__=='__main__':
    import tomas_l; from collections import defaultdict
    sal_,W_,H_,n=sys.argv[1],*map(int,sys.argv[2:5]); os.makedirs(sal_,exist_ok=True); X=motor=sys.modules.get('motor_l') or sys.modules['__main__']; G_=defaultdict(list)
    for f in map(int,sys.argv[5].split(',')): T,u=de(f); G_[X.LUG[T['id']]].append((f,T,u))
    t0=time.time(); N_=0
    for lu,F in G_.items():
        w=X.LG[lu](); ajusta(W_,H_,n); G.S.cycles.use_light_tree=False; G.S.render.image_settings.quality=90
        for f,T,u in F:
            sf=f'{sal_}/{f:05d}.jpg'
            if os.path.exists(sf): continue
            try: X.cuadro(w,T,u); saca(sf); N_+=1
            except Exception as ex:
                import traceback; print('FALLA',T['id'],round(u,2),traceback.format_exc()[-700:],flush=True)
            if N_%40==0: print('AV',lu,N_,round((time.time()-t0)/max(1,N_),2),flush=True)
    print('FIN',N_,round(time.time()-t0,1),flush=True); os._exit(0)
