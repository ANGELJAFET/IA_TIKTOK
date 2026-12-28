"""Muñecos planos con contorno negro: se dibujan en 2D (metros, x derecha, y arriba) y se vuelven una sola malla por cuadro."""
import math, numpy as np
from shapely.geometry import Polygon, LineString, Point, MultiPolygon, box
from shapely.ops import unary_union, triangulate
from shapely import affinity as A
import shapely
N='#0b0a10'
def lin(h): h=h.lstrip('#'); return [((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2],16)/255 for i in(0,2,4))]
def curva(P,n=7,cerrada=True):
    P=np.array(P,float); m=len(P); o=[]
    for i in range(m if cerrada else m-1):
        a,b,c,d=(P[(i-1)%m],P[i],P[(i+1)%m],P[(i+2)%m]) if cerrada else (P[max(0,i-1)],P[i],P[i+1],P[min(m-1,i+2)])
        for k in range(n):
            t=k/n; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not cerrada: o.append(P[-1])
    return o
def blob(P,n=7): return Polygon(curva(P,n)).buffer(0)
def tubo(P,r0,r1=None,sua=True):
    """miembro que se adelgaza de r0 a r1"""
    r1=r0 if r1 is None else r1; Q=curva(P,6,False) if sua and len(P)>2 else P; m=len(Q); cs=[Point(q).buffer(r0+(r1-r0)*i/(m-1),12) for i,q in enumerate(Q)]
    return unary_union([unary_union([cs[i],cs[i+1]]).convex_hull for i in range(m-1)])
def elip(x,y,a,b,g=0): return A.rotate(A.scale(Point(x,y).buffer(1,20),a,b),g)
def _tri(p):
    for q in (p,None,None):
        try:
            if q is None: p=p.buffer(2e-5,2).simplify(1e-5); q=p
            return [t for g in (q.geoms if hasattr(q,'geoms') else [q]) if g.geom_type=='Polygon' and not g.is_empty for t in shapely.constrained_delaunay_triangles(g).geoms]
        except shapely.errors.GEOSException: pass
    return []
class Dib:
    def __init__(s,w=.026,luz=(.6,.5)): s.it=[]; s.k=0; s.w=w; s.luz=luz
    def f(s,g,c,w=None,som=None,d=.045):
        """forma con contorno; som = color de la sombra pintada"""
        w=s.w if w is None else w
        if g.is_empty: return
        if w: s.it.append((g.buffer(w,8),N,s.k)); s.k+=1
        s.it.append((g,c,s.k)); s.k+=1
        if som: h=g.difference(A.translate(g,s.luz[0]*d,s.luz[1]*d)); s.it.append((h,som,s.k)) if not h.is_empty else None; s.k+=1
    def l(s,P,w,c=N,sua=True): s.f(LineString(curva(P,6,False) if sua and len(P)>2 else P).buffer(w,8),c,0)
    def mueve(s,fn): s.it=[(fn(g),c,k) for g,c,k in s.it]; return s
    def mete(s,o): s.it+=[(g,c,k+s.k) for g,c,k in o.it]; s.k+=o.k+1
    def malla(s,eps=.0012):
        V=[];T=[];C=[]
        for g,c,k in s.it:
            c=lin(c) if isinstance(c,str) else c
            for p in (g.geoms if hasattr(g,'geoms') else [g]):
                if p.geom_type!='Polygon' or p.area<1e-7: continue
                for t in _tri(p):
                    q=list(t.exterior.coords)[:3]
                    if (q[1][0]-q[0][0])*(q[2][1]-q[0][1])-(q[1][1]-q[0][1])*(q[2][0]-q[0][0])<0: q=q[::-1]
                    n=len(V); V+=[(a,b,k*eps) for a,b in q]; T.append((n,n+1,n+2)); C+=[c]*3
        return np.array(V),np.array(T),np.array(C)
def ik(a,b,l1,l2,sg=1):
    a=np.array(a,float); b=np.array(b,float); d=b-a; D=np.hypot(*d); D2=min(max(D,1e-4),(l1+l2)*.999); u=d/max(D,1e-6); x=(l1*l1-l2*l2+D2*D2)/(2*D2); h=math.sqrt(max(0,l1*l1-x*x)); n=np.array([-u[1],u[0]])
    return a+u*x+n*h*sg, a+u*D2
PIEL,PIELs='#d99a6c','#b57447'; ROJO,ROJOs='#d8362f','#9c1f27'; PAN,PANs='#3e4a63','#2a3349'; BOTA='#5a3b28'; MOCH,MOCHs='#c9a14a','#94712d'; PELO='#1d1720'
def cabeza(yaw=0,cejas=0,boca=.5,ojo=1.,mira=(0,0),pelo=0,sudor=0,esp=1):
    """Mateo. centro de la cabeza en (0,0); yaw -1..1"""
    d=Dib(.020); y=yaw*.075; s=1-.15*abs(yaw)
    d.f(blob([(-.24,-.03),(-.27,.12),(-.22,.27),(-.08,.33),(.07,.33),(.21,.27),(.27,.12),(.24,-.03),(.10,.02),(-.10,.02)]),PELO)
    if yaw<.75: d.f(elip(-.215+y*.3,-.03,.045,.065),PIEL,som=PIELs,d=.02)
    if yaw>-.75: d.f(elip(.215+y*.3,-.03,.045,.065),PIEL,som=PIELs,d=.02)
    cara=blob([(-.205,.12),(-.21,-.05),(-.165,-.20),(-.075,-.275),(.075,-.275),(.165,-.20),(.21,-.05),(.205,.12),(.12,.21),(-.12,.21)]); d.f(cara,PIEL,som=PIELs,d=.05)
    barba=cara.intersection(blob([(-.26,-.02),(-.17+y,-.10),(-.08+y,-.115),(y,-.10),(.08+y,-.115),(.17+y,-.10),(.26,-.02),(.3,-.35),(-.3,-.35)])); d.f(barba,'#4a3230',0)
    # boca
    b=boca
    if b>.05: M=elip(y,-.175,.062+.018*b,.018+.045*b); d.f(M,'#3a0f14',.008); d.f(M.intersection(box(-1,-.175+.012+.018*b,1,1)),'#f6efe2',0); d.f(M.intersection(elip(y,-.175-.06*b,.05,.03+.01*b)),'#c4474a',0)
    else: d.l([(y-.06,-.175),(y,-.165),(y+.06,-.178)],.010)
    d.l([(y+.005,.02),(y+.035+.02*yaw,-.045),(y+.0,-.055)],.0085)
    for k in(-1,1):
        x=k*.088*s+y; e=elip(x,.035,.052*s,.056*ojo+.002); d.f(e,'#fbf7ee',.010); p=elip(x+.022*mira[0]+.012*yaw,.035+.02*mira[1],.0185,.0215); d.f(p.intersection(e),N,0)
        d.l([(x-k*.052,.105-.035*cejas),(x+k*.055,.118+.018*cejas)],.017,PELO)
    if sudor: 
        for x,yy,r in((-.13+y,.13,.016),(.155+y*.5,.03,.014),(.02+y,.15,.011)): d.f(blob([(x,yy+r*2),(x+r,yy-r*.3),(x,yy-r),(x-r,yy-r*.3)]),'#cfeaff',.004)
    # flequillo mojado
    q=pelo; d.f(blob([(-.235,.10),(-.23,.24),(-.10,.33),(.10,.33),(.23,.24),(.235,.10),(.17+q*.02,.15),(.12+q*.03,.10),(.06,.19),(.0+q*.03,.105),(-.07,.19),(-.13+q*.02,.11),(-.18,.17)],5),PELO,0)
    d.l([(-.13,.27),(-.04,.295),(.06,.285)],.010,'#4d4560')
    return d.mueve(lambda g:A.scale(g,.92,.92,origin=(0,0)))
def pierna(d,h,k,f,ade,esc=1,punta=1,frente=False):
    c,cs=(PAN,PANs) if ade else (PANs,'#1f2637')
    if frente: b=elip(f[0],f[1]+.05*esc,.075*esc,.085*esc)
    else:
        u=punta; b=blob([(-.07,.10),(-.08,.0),(.0,-.015),(.15,-.01),(.17,.045),(.07,.09),(.055,.13)]); b=A.translate(A.rotate(b,u,origin=(0,.05)),f[0],f[1]+.02)
    d.f(b,BOTA if ade else '#432b1e',som='#3a2417' if ade else None,d=.03); d.f(tubo([h,k,(f[0],f[1]+.11)],.088*esc**.3,.062*esc**.5),c,som=cs)
def brazo(d,h,c,m,ade,esc=1,col=(ROJO,ROJOs)):
    a,b=col if ade else (col[1],None); d.f(elip(m[0],m[1],.055*esc,.055*esc),PIEL if ade else PIELs,som=PIELs if ade else None,d=.02); u=np.array(m)-np.array(c); u=np.array(m)-u/max(np.hypot(*u),1e-6)*.05; d.f(tubo([h,c,tuple(u)],.070,.055*esc**.6),a,som=b)
def zancada(p):
    """pie relativo a la cadera en carrera: x adelante, y altura del suelo"""
    p%=1
    if p<.38: u=p/.38; return .38-.86*u, .02*math.sin(math.pi*u)*0
    u=(p-.38)/.62; return -.48+.86*(u*u*(3-2*u)), .16*math.sin(math.pi*u)+.42*math.sin(math.pi*min(1,u*1.25))**1.2*(1-u*.7)
def corre_lado(p,inc=16,cab=None,yaw=.8,**kw):
    d=Dib(); bob=.045*math.cos(4*math.pi*(p-.19)); H=np.array((0,.84-bob*.6)); a=math.radians(inc); u=np.array((math.sin(a),math.cos(a))); C=H+u*.50; Hb=C-u*.05
    def arm(q,ade):
        w=math.sin(2*math.pi*q); th=math.radians(-inc*0+62*w); c=Hb+.27*np.array((math.sin(th),-math.cos(th))); th2=th+math.radians(80+12*w); m=c+.25*np.array((math.sin(th2),-math.cos(th2))); brazo(d,tuple(Hb),tuple(c),tuple(m),ade)
    arm(p+.5+.25,False); fx,fy=zancada(p+.5); k,f=ik(H,(fx,fy),.44,.46,1); pierna(d,tuple(H),tuple(k),tuple(f),False,punta=-55*min(1,fy/.35))
    # mochila
    q=C-u*.21-np.array((u[1],-u[0]))*.20; d.f(A.translate(A.rotate(blob([(-.13,-.20),(.13,-.20),(.14,.18),(.0,.24),(-.15,.16)]),-inc),*q),MOCH,som=MOCHs,d=-.05)
    fx,fy=zancada(p); k,f=ik(H,(fx,fy),.44,.46,1); pierna(d,tuple(H),tuple(k),tuple(f),True,punta=-55*min(1,fy/.35))
    d.f(A.rotate(A.translate(blob([(-.15,-.04),(-.17,.25),(-.13,.50),(.0,.54),(.13,.49),(.16,.25),(.15,-.04),(.0,-.08)]),*H),-inc,origin=tuple(H)),ROJO,som=ROJOs,d=-.06)
    d.l([tuple(H+u*.44+np.array((.10,.0))),tuple(H+u*.25+np.array((.02,0))),tuple(H+u*.10+np.array((-.12,.0)))],.018,'#7d5f22')
    h=(cab or cabeza)(yaw=yaw,**kw); hc=C+u*.25+np.array((.03,.0)); d.mete(h.mueve(lambda g:A.translate(A.rotate(g,-inc*.5,origin=(0,0)),*hc))); arm(p+.25,True); return d
def corre_frente(p,yaw=0,rueda=0,**kw):
    d=Dib(); bob=.045*math.cos(4*math.pi*(p-.19)); hy=.84-bob*.6; sw=.03*math.sin(2*math.pi*p); H=np.array((sw,hy)); C=H+np.array((-sw*1.6,.47))
    def leg(q,k_):
        fx,fy=zancada(q); K,F=ik((0,hy),(fx,fy),.44,.46,1); h=(H[0]+k_*.085,hy); e=1+.55*max(-.35,fx); pierna(d,h,(H[0]+k_*.125,K[1]),(k_*.075+sw*.5,F[1]),fx>-.1,esc=e,frente=True); return fx
    def arm(q,k_,ade=True):
        w=math.sin(2*math.pi*q); th=math.radians(62*w); th2=th+math.radians(80+12*w); s=C+np.array((k_*.20,-.04)); c=s+np.array((k_*.10,-.27*math.cos(th))); m=c+np.array((-k_*.09*max(0,w)-k_*.02,-.25*math.cos(th2))); z=.27*math.sin(th)+.25*math.sin(th2); brazo(d,tuple(s),tuple(c),tuple(m),ade,esc=1+.8*max(0,z)); return z
    L=[(zancada(p)[0],1,p),(zancada(p+.5)[0],-1,p+.5)]; L.sort()
    d.f(A.translate(blob([(-.22,-.02),(-.23,.34),(.0,.42),(.23,.34),(.22,-.02)]),*H),MOCHs)
    for z,k,q in L[:1]: leg(q,k)
    AR=[(math.sin(2*math.pi*(p+.75)),1,p+.75),(math.sin(2*math.pi*(p+.25)),-1,p+.25)]; AR.sort(); arm(AR[0][2],AR[0][1],False)
    leg(L[1][2],L[1][1])
    d.f(blob([(H[0]-.17,hy-.05),(H[0]-.185,hy+.2),(C[0]-.225,C[1]-.02),(C[0]-.12,C[1]+.06),(C[0]+.12,C[1]+.06),(C[0]+.225,C[1]-.02),(H[0]+.185,hy+.2),(H[0]+.17,hy-.05),(H[0],hy-.08)]),ROJO,som=ROJOs,d=.06)
    for k in(-1,1): d.l([(C[0]+k*.12,C[1]+.04),(C[0]+k*.13,C[1]-.15),(H[0]+k*.155,hy+.12)],.024,'#a88336')
    d.l([(C[0],C[1]+.0),(H[0],hy-.04)],.009,'#6d1319')
    h=cabeza(yaw=yaw,**kw); d.mete(h.mueve(lambda g:A.translate(A.rotate(g,rueda,origin=(0,0)),C[0]*.6,C[1]+.255))); arm(AR[1][2],AR[1][1]); return d
def machete(m,g,L=.72):
    """hoja desde la mano m con ángulo g"""
    d=Dib(.018); d.f(blob([(-.09,-.022),(.05,-.024),(.05,.024),(-.09,.022)]),'#6b4326'); h=Polygon(curva([(.05,-.03),(L*.55,-.045),(L*.9,-.075),(L,-.02),(L*.96,.035),(L*.5,.030),(.05,.028)],6)).buffer(0); d.f(h,'#c6d3dd'); d.f(h.intersection(box(0,-.2,L*1.1,-.018)),'#f5fbff',0); return d.mueve(lambda q:A.translate(A.rotate(q,g,origin=(0,0)),*m))
def cabeza_viejo(yaw=0,brillo=1.,mira=0,boca=0):
    d=Dib(.020); y=yaw*.07; d.f(blob([(-.19,.05),(-.20,-.08),(-.13,-.20),(.13,-.20),(.20,-.08),(.19,.05)]),'#a8704a',som='#7d4f31')
    d.f(blob([(-.20,-.06),(-.10+y,-.085),(y,-.055),(.10+y,-.085),(.20,-.06),(.185,-.24),(.09,-.37),(0+y*.6,-.44),(-.09,-.37),(-.185,-.24)]),'#cdd0d6',som='#959aa6')
    for q in(-.09,-.03,.04,.10): d.l([(q+y*.5,-.17),(q*.8+y*.5,-.33)],.006,'#7f8492')
    d.l([(y+.005,.01),(y+.04+.03*yaw,-.06),(y,-.07)],.010)
    d.f(blob([(y-.12,-.115),(y,-.075),(y+.12,-.115),(y+.05,-.125),(y,-.11),(y-.05,-.125)]),'#e4e6ea',.006)
    d.f(blob([(-.20,.09),(-.20,-.0),(y,-.015),(.20,-.0),(.20,.09)]),'#3b2219',0)
    for k in(-1,1): x=k*.085+y; e=elip(x,.012,.040,.021*brillo+.001); d.f(e,'#fff6d8',0); d.f(elip(x+.015*yaw+.015*mira,.012,.013,.016).intersection(e),N,0)
    d.f(blob([(-.44,.05),(-.30,.10),(0,.075),(.30,.10),(.44,.05),(.30,.16),(0,.18),(-.30,.16)]),'#b98f4e',som='#7c5a2b',d=.04); d.f(blob([(-.18,.14),(-.16,.30),(-.05,.35),(.02,.32),(.10,.355),(.17,.29),(.18,.14),(0,.12)]),'#c79c59',som='#8a6733',d=.05); d.f(blob([(-.185,.135),(0,.115),(.185,.135),(.18,.185),(0,.165),(-.18,.185)],5),'#5d1f1f',0)
    return d
