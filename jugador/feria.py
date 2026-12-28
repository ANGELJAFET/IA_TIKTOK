"""La feria por dentro: carpa, foquitos, papel picado, puestos, palo encebado y piso de trampas."""
import sys,os; A0=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A0,A0+'/com']
from base_m import *; import random
from plano import Dib,elip,blob
from shapely.geometry import box,Polygon,LineString
import gente_f as F_
CEN=V((0,11,0)); RAD=23.; PAR=7.2; PUN=19.
COL=['#ff4f78','#ffc22e','#25a9e6','#6ccc42','#9a5cff','#ff7a1c']
def dib3(d,m,loc,rot=(0,0,0),esc=1,padre=None,eps=.0012):
    v,t,c=d.malla(eps); o=obj('Dib',v*esc,t,m,False,padre,loc,rot); a=o.data.color_attributes.new('col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[c,np.ones(len(c))].astype(np.float32).ravel()); return o
class Feria:
    LADO=2.
    def __init__(w,abiertas=(),punos=True,palo=(6.6,8.6),filas=((1.5,10.2,13,1.35),(10.2,10.6,15,1.5),(15,11.6,14,1.6))):
        limpiar(); random.seed(5); niebla('#7a2a5c',.008,.30); w.mu=[]; w.som=[]
        w.mp=mat_plano(False); w.mpn=mat_plano(True)
        w.piso(set(abiertas)); w.carpa(); w.foquitos(); w.papel(filas); w.puestos(); w.palo(*palo)
        cielo('#2a0f33','#3a1540',.3,'#ff9a7a',.30)
        for p,e,c,r in(((0,5,10),1900,'#ffcf8f',1.2),((-9,4,7),1000,'#ff9ac0',.8),((9,4,7),1000,'#ffd08a',.8),((0,19,7),1100,'#ffb36b',1.2),((0,-7,8),900,'#ffe2b8',1.5)): punto(p,e,c,r)
        w.cam=camara_nueva()
    def piso(w,ab):
        L=w.LADO; m=[mat('Tab%d'%k,c1,c2,1.1,.25,(1,7,1),amb=.07) for k,(c1,c2) in enumerate((('#a8492a','#c86a35'),('#d99c4e','#e8b56a')))]; bor=mat('Junta','#4a1c22',amb=.12); hoy=mat('Hoyo','#2a0d20',amb=.10,nie=False); luz=mat('HoyoL','#7a2a3a','#3a1024',.6,0,amb=.35,nie=False); hier=mat('Bisagra','#e8b23c',amb=.3)
        obj('Base',[(-40,-14,-6),(40,-14,-6),(40,44,-6),(-40,44,-6)],[(0,1,2,3)],hoy)
        for i in range(-9,10):
            for j in range(-6,16):
                x,y=i*L,j*L
                if (i,j) in ab:
                    # marco, paredes y tapa colgando hacia atrás
                    for s in(-1,1): caja((x+s*(L/2-.03),y,-1.5),(.06,L,3.),luz); caja((x,y+s*(L/2-.03),-1.5),(L,.06,3.),luz)
                    for s in(-1,1): caja((x+s*(L/2-.10),y,-.46),(.07,L-.16,.92),m[(i+j)%2],rot=(0,R(s*6),0)); [caja((x+s*(L/2-.05),y+q*.5,.012),(.16,.22,.03),hier) for q in(-1,1)]
                    for s in(-1,1): caja((x+s*(L/2),y,.012),(.09,L+.09,.035),bor); caja((x,y+s*(L/2),.012),(L+.09,.09,.035),bor)
                    continue
                caja((x,y,-.08),(L-.045,L-.045,.16),m[(i+j)%2],b=0)
        obj('Junta',[(-40,-14,-.10),(40,-14,-.10),(40,44,-.10),(-40,44,-.10)],[(0,1,2,3)],bor) if not ab else [obj('Junta',[(i*L-L/2,j*L-L/2,-.10),(i*L+L/2,j*L-L/2,-.10),(i*L+L/2,j*L+L/2,-.10),(i*L-L/2,j*L+L/2,-.10)],[(0,1,2,3)],bor) for i in range(-9,10) for j in range(-6,16) if (i,j) not in ab]
        # confeti
        g=np.random.default_rng(3); cm=[mat('Conf%d'%k,c,amb=.5) for k,c in enumerate(COL)]
        for k in range(260):
            x,y=g.uniform(-14,14),g.uniform(-5.5,18)
            if (round(x/L),round(y/L)) in ab: continue
            obj('cf',[(-.05,-.03,0),(.05,-.03,0),(.05,.03,0),(-.05,.03,0)],[(0,1,2,3)],cm[k%6],loc=(x,y,.006),rot=(0,0,g.uniform(0,6)))
    def carpa(w):
        a_=mat('LonaR','#c8283a','#a81c33',.5,.15,amb=.13); b_=mat('LonaC','#f2d19c','#e3b678',.5,.15,amb=.10); n=40
        P=lambda i,z,r:(CEN.x+r*math.sin(tau*i/n),CEN.y+r*math.cos(tau*i/n),z)
        for q,m in((0,a_),(1,b_)):
            v=[];f=[]
            for i in range(q,n,2):
                A=[(PAR,RAD),(PAR+1.6,RAD*.74),(PAR+4.6,RAD*.46),(PAR+8.0,RAD*.20),(PUN,.4)]; b=len(v)
                for z,r in A: v+=[P(i,z,r),P(i+.5,z-.18*(r/RAD),r),P(i+1,z,r)]
                f+=[(b+3*k+s,b+3*k+1+s,b+3*k+4+s,b+3*k+3+s) for k in range(4) for s in(0,1)]
                b=len(v); v+=[P(i,-.1,RAD),P(i+.5,-.1,RAD+.35),P(i+1,-.1,RAD),P(i,PAR,RAD),P(i+.5,PAR,RAD+.35),P(i+1,PAR,RAD)]; f+=[(b,b+1,b+4,b+3),(b+1,b+2,b+5,b+4)]
            obj('Lona',v,f,m,True)
            v=[];f=[]
            for i in range(1-q,n,2):   # faldón de ondas
                b=len(v); v+=[P(i,PAR+.1,RAD-.3),P(i+1,PAR+.1,RAD-.3)]+[P(i+1-k/8,PAR-.45-.75*math.sin(math.pi*k/8)**.7,RAD-.3) for k in range(9)]; f.append(tuple(range(b,b+11)))
            obj('Onda',v,f,m)
        cil((CEN.x,CEN.y+8,PUN/2),.28,PUN,mat('Poste','#7a3b2a',amb=.2))
    def foquitos(w):
        me=bola((0,0,-99),.095,mat('Foco','#fff0b8',em=2.6,nie=False),sub=2); hb=mat('Cable','#2a1420',amb=.1); cs=[mat('FocoC%d'%k,c,em=1.5,nie=False) for k,c in enumerate(COL)]; mc=[bola((0,0,-99),.11,c,sub=2) for c in cs]
        for i in range(18):
            a=tau*i/18+.09; p0=V((CEN.x,CEN.y,PUN-3.4)); p1=V((CEN.x+(RAD-.9)*math.sin(a),CEN.y+(RAD-.9)*math.cos(a),PAR-.1)); P=[]
            for k in range(23): u=k/22; q=p0.lerp(p1,u); q.z-=2.3*math.sin(math.pi*u)**1.0; P.append(tuple(q)); (k>1 and copia(me if (k+i)%3 else mc[(k+i)%6],(q.x,q.y,q.z-.12)))
            tubo3(P,.018,hb)
    def papel(w,filas):
        g=random.Random(4)
        def pieza(c,k):
            d=Dib(.0); B=box(-.36,-.50,.36,0)
            for i in range(6): B=B.difference(elip(-.30+.12*i,-.50,.045,.07))
            if k%3==0: B=B.difference(elip(0,-.235,.115,.115)).union(elip(0,-.235,.045,.045)); 
            elif k%3==1: B=B.difference(Polygon([(0,-.10),(.13,-.235),(0,-.37),(-.13,-.235)])).union(Polygon([(0,-.17),(.06,-.235),(0,-.30),(-.06,-.235)]))
            else: B=B.difference(LineString([(-.12,-.15),(0,-.31),(.12,-.15)]).buffer(.030)).difference(elip(0,-.13,.035,.035))
            for s in(-1,1): B=B.difference(elip(s*.24,-.13,.040,.040)).difference(elip(s*.24,-.35,.040,.040))
            d.f(B.buffer(0),c,0); return d
        base=[dib3(pieza(c,k),w.mpn,(0,0,-99)) for k,c in enumerate(COL)]; hb=G.mats['Cable']; cu=0
        for y,z,x0,s in filas:
            P=[]; n=int(2*x0/(.86*s))
            for k in range(n+1): u=k/n; x=-x0+2*x0*u; zz=z-1.5*math.sin(math.pi*u)-.35*abs(math.sin(math.pi*u*3)); P.append((x,y,zz)); o=copia(base[(k+cu)%6],(x,y,zz),(math.pi/2+g.uniform(-.12,.12),g.uniform(-.06,.06),0),s)
            tubo3(P,.02,hb); cu+=2
    def puestos(w):
        ma=mat('Mad','#8a4a2a','#a8623a',1.5,.2,(1,1,6),amb=.18); bl=mat('PBl','#fff0d2',amb=.28); T=[('#e23b4e','#fff0d2'),('#1fa3a0','#fff0d2'),('#f5a623','#fff0d2'),('#7d52d6','#fff0d2')]; n=0
        for sx in(-1,1):
            for j,(x,y) in enumerate(((10.4,1.5),(11.3,6.6),(12.6,11.8),(12.2,17.2))):
                c1,_=T[(n)%4]; m1=mat('Pu%d'%(n%4),c1,amb=.28); e=vac('Pu',(sx*x,y,0),None); e.rotation_euler=(0,0,R(-sx*38)); e.scale=(1.18,)*3
                caja((0,0,.5),(3.2,.9,1.0),ma,e); [caja((-1.4+.4*k,-.47,.5),(.2,.05,.96),bl if k%2 else m1,e) for k in range(8)]; caja((0,-.05,1.04),(3.4,1.1,.09),bl,e,b=.02)
                [caja((s*1.55,.4 if q else -.45,1.6 if q else 1.43),(.09,.09,3.2 if q else 2.86),ma,e) for s in(-1,1) for q in(0,1)]; caja((0,1.2,1.6),(3.2,.08,3.2),m1,e); [caja((0,1.02,1.45+.75*q),(3.1,.36,.06),ma,e) for q in(0,1)]
                for k in range(8):   # toldo de rayas con ondas
                    x0=-1.75+.4375*k; m_=m1 if k%2 else bl; v=[(x0,.7,3.45),(x0+.4375,.7,3.45),(x0+.4375,-1.05,2.75),(x0,-1.05,2.75)]; q=[(x0+.4375*(1-t/6),-1.07,2.75-.10-.24*math.sin(math.pi*t/6)) for t in range(7)]; obj('Tol',v+q,[(0,1,2,3),(3,2)+tuple(range(4,11))],m_,padre=e)
                g=np.random.default_rng(n)
                if n%4 in(0,2):   # peluches
                    for q in(0,1):
                        for k in range(6): m=mat('Pel%d'%((k+q*2+n)%6),COL[(k+q*2+n)%6],amb=.30); x_=-1.3+.52*k; z_=1.48+.75*q; bola((x_,.98,z_+.17),.17,m,e,2); bola((x_,.92,z_+.42),.14,m,e,2); [bola((x_+s*.10,.93,z_+.54),.055,m,e,1) for s in(-1,1)]; [bola((x_+s*.05,.79,z_+.44),.020,mat('Ojo','#140a1c',amb=.05),e,1) for s in(-1,1)]; bola((x_,.80,z_+.38),.045,bl,e,1)
                elif n%4==1:   # algodón de azúcar
                    for q in(0,1):
                        for k in range(5): m=mat('Alg%d'%((k+q)%3),('#ff9fc8','#9fdcff','#fff0a8')[(k+q)%3],amb=.42); x_=-1.2+.6*k; y_,z_=((.0,1.09) if not q else (1.0,2.26)); cil((x_,y_,z_+.16),.02,.34,bl,e,r2=.05,n=10); [bola((x_+dx,y_+dy,z_+.45+dz),r_,m,e,2) for dx,dy,dz,r_ in((0,0,0,.17),(.09,0,.08,.12),(-.09,.02,.07,.12),(0,-.03,.15,.12))]
                else:   # botellas y aros
                    for k in range(9): m=mat('Bot%d'%(k%3),('#3fbf6a','#25a9e6','#ff7a1c')[k%3],amb=.30); x_=-1.35+.335*k; cil((x_,.0,1.23),.075,.30,m,e,n=12); cil((x_,.0,1.45),.032,.16,m,e,n=10)
                    for k in range(6): bola((-1.3+.52*k,.98,1.66),.18,mat('Pel%d'%k,COL[k],amb=.30),e,2); bola((-1.3+.52*k,.98,2.42),.18,mat('Pel%d'%((k+3)%6),COL[(k+3)%6],amb=.30),e,2)
                f=mat('Foco',''); [bola((-1.6+.4*k,-1.12,2.98),.055,f,e,1) for k in range(9)]; punto((0,-.2,2.5),70,'#ffd9a0',.3,e); n+=1
    def palo(w,x,y,A_=9.6):
        e=vac('Palo',(x,y,0)); e.scale=(1.25,1.25,1); m=mat('PaloM','#b9763a','#cf8d4a',2.2,.2,(4,4,.4),amb=.12); gr=mat('Manteca','#f7d77a',amb=.16); cil((0,0,A_/2),.20,A_,m,e,r2=.15); cil((0,0,.10),.75,.2,mat('Mad',''),e); cil((0,0,.28),.5,.2,mat('LonaR',''),e)
        g=np.random.default_rng(8)
        for k in range(26):
            z=.8+k*.40+g.uniform(-.1,.1); a=g.uniform(-2.6,-.5); r=.205-.05*z/A_; l=g.uniform(.18,.62); cil((math.cos(a)*r,math.sin(a)*r,z),.045,l,gr,e,n=8,r2=.02); bola((math.cos(a)*r,math.sin(a)*r,z-l/2),.066,gr,e,2,(1,1,1.3))
        for k in range(7): a=k*.9; bola((.55*math.cos(a),.55*math.sin(a)-.1,.02),.26,gr,e,2,(1.2,.9,.10))
        o=mat('Oro','#ffc63a','#ffe07a',1.4,0,amb=.22); caja((0,0,A_+.05),(1.9,.13,.13),mat('Mad',''),e); 
        c=[(.10,.62),(.17,.56),(.22,.40),(.26,.20),(.36,.02),(.40,-.05)]; n=24; v=[(r*math.cos(tau*i/n),r*math.sin(tau*i/n),z) for r,z in c for i in range(n)]; b=obj('Camp',v,[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(5) for i in range(n)]+[tuple(range(n))],o,True,e,(-.72,-.05,A_-.68)); bola((-.72,-.05,A_-.76),.10,mat('Bisagra',''),e,2); toro=cil((-.72,-.05,A_-.02),.03,.2,mat('Bisagra',''),e)
        s=mat('Costal','#c79a5e','#ddb77c',5,.4,amb=.28); so=bola((.62,-.05,A_-.85),.56,s,e,4,(1,.8,1.08))
        for q in so.data.vertices: q.co*=1+.05*noise.noise(q.co*7); q.co.z=max(q.co.z,-.46)
        cil((.62,-.05,A_-.24),.13,.22,mat('LonaR',''),e,n=14); bola((.62,-.05,A_-.08),.20,s,e,2,(1.1,.9,.6)); d=Dib(.03); d.f(elip(0,0,.27,.27),'#ffe9c4'); d.l([(.10,.10),(0,.15),(-.10,.08),(0,0),(.10,-.08),(0,-.15),(-.10,-.10)],.028,'#1d7546'); d.l([(0,.20),(0,-.20)],.018,'#1d7546'); dib3(d,w.mp,(.60,-.62,A_-.92),(math.pi/2-.1,0,0),padre=e); w.pal=e
        foco((x-2,y-6,4),(x,y,A_-1),1500,'#fff0c8',40,.3)
    def pon(w,d,x,y,esc=1.,z=0.,girar=0,som=True,lejos=True,k=1.):
        """un muñeco parado en (x,y)"""
        m=Plano3(w.mpn if lejos else w.mp); m.pon(d,(x,y,z),w.cam,girar,esc); w.mu.append(m)
        if som: s=sombra_c('#1a0614',.62); s.location=(x,y+.02,.010); s.scale=(.52*esc*k,.26*esc*k,1); w.som.append(s)
        return m
def remata(f,sal,k=.30):
    from PIL import Image,ImageFilter,ImageChops
    a=Image.open(f).convert('RGB'); x=np.asarray(a).astype(np.float32)/255; l=np.clip((x.max(2)-.80)/.2,0,1)[...,None]; b=Image.fromarray((x*l*255).astype(np.uint8)); s=a.size[0]/1920; g=np.zeros_like(x)
    for r,q in((6,.45),(22,.35),(60,.30)): g+=np.asarray(b.filter(ImageFilter.GaussianBlur(r*s))).astype(np.float32)/255*q
    y=1-(1-x)*(1-g*k*1.6); H,W=y.shape[:2]; yy,xx=np.mgrid[0:H,0:W]; v=1-.30*np.clip((((xx/W-.5)*1.25)**2+((yy/H-.5)*1.25)**2)*1.5-.15,0,1); y*=v[...,None]; Image.fromarray((np.clip(y,0,1)*255).astype(np.uint8)).save(sal,quality=93)
