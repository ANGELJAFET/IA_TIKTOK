"""Si parpadeo, esta ola nos cae encima. python tomas_o.py carpeta ancho alto muestras a b paso | f1,f2,..."""
import sys,os; A_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A_,A_+'/../com',A_+'/com']
from tiempos_p import *; import tiempos_p as Q; from mundo_o import *; from poses import *; import poses as PO
FPS=24; TI1='#e9e4ff'
AZ=['#7fe0d2','#2c9aa6','#14607a','#0c3550']
EX.update(aguanta=E(ci=-.030,ce=.044,ex=1.24,ey=1.62,pu=.34,my=.9,mw=.060,mh=.0,mc=-.75,on=.6,roj=.35,tem=.9,sud=1,pel=.35),
 aguanta2=E(ci=-.012,ce=.040,ex=1.26,ey=1.66,pu=.28,my=.6,mw=.090,mh=.030,mc=-.4,dt=1,roj=.75,tem=1.6,sud=1,pel=.6,lag=1.),
 cruza=E(ci=.030,ce=.0,ex=1.2,ey=1.5,pu=.34,my=-1.,mw=.040,mh=.0,mc=-.8,on=.4,roj=.3,tem=.6,sud=1,pel=.2),
 muerto=E(ci=.0,ce=.0,ex=1.04,ey=.98,ls=.50,pu=.62,mw=.060,mh=.0,mc=-.45,lag=1.),
 tuerto=E(ci=.030,ce=.0,cd=.06,ex=1.0,ey=1.0,od=1.2,ls=.62,pu=.6,mw=.050,mh=.0,mc=-.6,sud=1))
def rojos(d,e,t,k=1.):
    """venitas en los ojos resecos (dibujo de la cara, antes de escalar)"""
    for q in(-1,1):
        x=q*.100; r=.082*e['ex']; 
        for j in range(7):
            a=math.radians(j*51+q*17); p=[(x+r*c*math.cos(a+.10*math.sin(j+c*9)),-.018+r*1.35*c*math.sin(a+.10*math.sin(j+c*9))) for c in(.93,.74,.56)]; d.l(p,.0042*k,'#d83a3a')
    return d
def reflejo(D_,x,y,r,k=0.,cara=False,t=0.):
    """la ola dentro del espejito; k = cuánto se empaña"""
    c=Point(x,y).buffer(r,24); D_.f(c,'#8a78d6',0); W_=lambda g:g.intersection(c)
    D_.f(W_(blob([(x-r*1.3,y-r*1.2),(x-r*1.2,y+r*.1),(x-r*.7,y+r*.62),(x+r*.0,y+r*.74),(x+r*.52,y+r*.45),(x+r*.30,y+r*.18),(x+r*.05,y+r*.10),(x-r*.10,y-r*.25),(x+r*.2,y-r*.65),(x+r*1.2,y-r*.8),(x+r*1.2,y-r*1.3)])),AZ[1],0)
    for q in range(4): D_.l([(x-r*(1.05-.24*q),y-r*.8),(x-r*(.86-.22*q),y+r*(.0+.10*q)),(x-r*(.45-.16*q),y+r*(.45+.02*q))],r*.028,'#c9f6f2')
    for a,b,s in((.50,.42,.17),(.36,.24,.14),(.60,.26,.12),(.15,.60,.13),(.66,.44,.10)): D_.f(W_(Point(x+r*a,y+r*b).buffer(r*s)),'#ffffff',0)
    D_.f(W_(box(x-r*2,y-r*2,x+r*2,y-r*.72)),'#39508f',0)
    if k>0:
        for j,(a,b,s) in enumerate(((0,-.2,.55),(-.45,.3,.5),(.45,.2,.5),(0,.5,.5),(-.4,-.5,.5),(.45,-.5,.5),(0,0,1.0))): u=min(1,max(0,k*1.7-.1*j)); u>0 and D_.f(W_(Point(x+r*a,y+r*b).buffer(r*s*u)),'#dfe6f6',0)
    D_.f(W_(Polygon([(x-r*.95,y+r*.2),(x-r*.2,y+r*.98),(x+r*.0,y+r*.98),(x-r*.9,y-.0*r)])),'#f4fbff',0) if k<=0 else None
def espejito(m,ang=90,cara='dorso',k=0.,r=.135,t=0.):
    """espejo de moto agarrado del palito en m; cara: dorso, luna o canto"""
    D_=Dib(.018); D_.f(tubo([(-.05,0),(.16,.0)],.016,.012),'#aab2d0'); c=(.16+r*.9,0)
    if cara=='canto': D_.f(elip(c[0],c[1],r,r*.24),'#5b6286'); D_.f(elip(c[0],c[1]+r*.12,r*.90,r*.08),'#c9f6f2',0)
    else:
        D_.f(Point(c).buffer(r,24),'#5b6286',som='#3e4468' if cara=='dorso' else None,d=.03)
        if cara=='dorso': D_.f(elip(c[0],c[1],r*.30,r*.30),'#8a92b8',.008)
    D_.mueve(lambda g:A.translate(A.rotate(g,ang,origin=(0,0)),*m))
    if cara=='luna': a=math.radians(ang); reflejo(D_,m[0]+c[0]*math.cos(a),m[1]+c[0]*math.sin(a),r*.86,k,t=t)
    return D_
def mosca(x,y,t,s=1.):
    d=Dib(.006); w=math.sin(t*140)*30
    for q in(-1,1): d.f(A.rotate(elip(x+q*.034*s,y+.030*s,.034*s,.014*s),q*(35+w*.6),origin=(x,y)),'#dfe9ff',.004)
    d.f(elip(x,y,.013*s,.024*s),'#3b2f45',.004); d.f(elip(x,y+.026*s,.012*s,.011*s),'#5a4664',.004); d.l([(x,y+.018*s),(x,y-.040*s)],.0028*s,N); 
    for q in(-1,1):
        for j in(0,1,2): d.l([(x,y),(x+q*(.026+.006*j)*s,y-.004*s),(x+q*(.034+.004*j)*s,y-(.030+.008*j)*s)],.0022*s,N)
    return d
def cara_ola(t,par=0.,mira=(0,-1),sonr=1.,peina=0.,guino=0.,s=1.):
    """la cara de la ola: ojos con pestañas, cachetes y copete de espuma. mide ~2 de ancho"""
    d=Dib(.030); T_='#ffffff'
    for q in(-1,1):
        x=q*.42; ab=1-max(par,guino if q>0 else 0); e=elip(x,.10,.25,.30*max(.03,ab))
        if ab>.15:
            d.f(e,'#fffdf6'); P=elip(x+.09*mira[0],.10+.13*mira[1]*ab,.125,.155); d.f(P.intersection(e),'#1b4a6b',0); d.f(elip(x+.09*mira[0],.10+.13*mira[1]*ab,.075,.095).intersection(e),N,0); d.f(elip(x+.09*mira[0]+.045,.16+.13*mira[1]*ab,.038,.042).intersection(e),'#ffffff',0)
            zz=.10+.30*ab*.30; d.f(e.intersection(box(x-1,zz,x+1,9)),AZ[2],0); d.l([(x-.25,zz-.02),(x,zz+.02),(x+.25,zz-.02)],.022); y0=zz
        else: d.l([(x-.24,.12),(x,.03),(x+.24,.12)],.030); y0=.08
        for j in range(3): a=math.radians(90-q*(28+24*j)); b=(x+q*(.13+.05*j),y0+.02-.03*j); d.l([b,(b[0]+.17*math.cos(a),b[1]+.17*math.sin(a))],.020)
        d.l([(x-q*.20,.50),(x,.56+.03*math.sin(t*3)),(x+q*.22,.50)],.040,AZ[3]); d.f(elip(x+q*.20,-.26,.12,.06),'#f59ab5',0)
    w=.20+.10*sonr; d.l([(-w,-.36),(-w*.4,-.36-.10*sonr),(w*.4,-.36-.10*sonr),(w,-.33)],.028)
    # copete
    g=.10*peina*math.sin(t*9); B=[(-.62,.78),(-.40,.98),(-.10,1.12+g),(.22,1.20+g),(.50,1.10+g*1.4),(.70,.92+g),(.62,.78)]
    F=unary_union([Point(x,y).buffer(.20-.02*j,16) for j,(x,y) in enumerate(B)]+[Polygon(B).buffer(.05)]); d.f(F,T_,som='#b9dbe8',d=.07); d.l([(.05,.92),(.35,1.04+g),(.58,.96+g),(.52,.86)],.018,'#9cc6d8')
    if peina>0: # manita de agua que se peina
        hx,hy=.62+.16*math.sin(t*9),1.08+.13*math.cos(t*9); d.f(tubo([(1.35,-.7),(1.42,.35),(1.05,1.05),(hx+.10,hy+.05)],.17,.10),AZ[1],som=AZ[2],d=.05); [d.f(elip(hx-.02+.05*j,hy+.09-.055*j,.10,.045,160-10*j),AZ[1],.018) for j in range(3)]
    return d.mueve(lambda q:A.scale(q,s,s,origin=(0,0)))
from shapely.ops import unary_union
CAM=dict({ROJO:'#e9b93c',ROJOs:'#b98a24',PAN:'#7b4f9a',PANs:'#573573',PELO:'#6b3320','#5a5272':'#a35a3a','#d99a6c':'#c98a5e','#b57447':'#9c6640'})
def otra(D_,extra=None):
    """cambia ropa, pelo y piel: la muchacha del relevo"""
    D_.it=[(g,CAM.get(c,c) if isinstance(c,str) else c,k) for g,c,k in D_.it]; return D_
def muchacha(e,t,br,yaw=0,rueda=0):
    ST['mochila']=False; d=Dib(); H=(0,.80); C=(0,1.27); hc=(C[0],C[1]+.275*KC/.92)
    d.f(blob([(hc[0]-.31,hc[1]-.42),(hc[0]-.34,hc[1]+.0),(hc[0]-.25,hc[1]+.30),(hc[0],hc[1]+.38),(hc[0]+.25,hc[1]+.30),(hc[0]+.34,hc[1]+.0),(hc[0]+.31,hc[1]-.42),(hc[0],hc[1]-.36)]),'#6b3320',som='#4d2315')
    d.mete(otra(frente_(e,t,H,C,br=br,yaw=yaw,rueda=rueda,mochila=False))); d.f(blob([(-.10+hc[0],hc[1]+.34),(-.13+hc[0],hc[1]+.48),(hc[0],hc[1]+.56),(.13+hc[0],hc[1]+.48),(.10+hc[0],hc[1]+.34)]),'#6b3320',som='#4d2315'); d.f(elip(hc[0],hc[1]+.35,.11,.030),'#e4574f',.012)
    ST['mochila']=True; return d
def cafe(m,t):
    d=Dib(.018); x,y=m; d.f(Polygon([(x-.055,y+.12),(x+.055,y+.12),(x+.040,y-.07),(x-.040,y-.07)]),'#f4efe6',som='#cfc4b8',d=.02); d.f(box(x-.050,y-.02,x+.050,y+.05),'#a86b3f',0); d.f(box(x-.062,y+.115,x+.062,y+.145),'#5b3a26'); [d.l([(x+q,y+.20+.02*math.sin(t*4+q*30)),(x+q+.012*math.sin(t*3),y+.215),(x+q-.006,y+.235)],.007,'#efeaff') for q in(-.025,.025)]; return d
def corrida(ph,e,t,yaw=0,lado=1,cara='dorso',alto=.12,k=0.):
    """corre de frente con el espejo por delante de la cara, a un lado"""
    gm=(.45,alto+.02*math.sin(ph*12.56)); D_=G2.frente2(ph,e,t,yaw,0,.15,3*math.sin(ph*6.28),ges=(1.,gm,0.,90)); b=math.cos(4*math.pi*(ph-.19)); hy=.82-.055*b; sw=.045*math.sin(2*math.pi*ph); C=(sw-2*sw,hy+.47*(1-.05*b)); m=(C[0]+gm[0],C[1]+gm[1]); X=espejito(m,94,cara,k,t=t); D_.mete(X); G2.mano(D_,(m[0],m[1]+.012),90,True,0,1.12); return D_
class P3(Plano3):
    """guarda el dibujo y lo pone cuando la cámara ya quedó en su sitio"""
    def pon(s,dib,*a,**k): s.d=dib; s.q=(dib,a,k)
    def ya(s):
        if getattr(s,'q',None): d,a,k=s.q; s.q=None; Plano3.pon(s,d,*a,**k)
class Pel:
    def __init__(s): s.w=w=Mundo(); s.ya=P3(mat_plano(False,'ola')); [setattr(q,'__class__',P3) for q in w.mu]
    def cuadro(s,f): s.arma(f); [q.ya() for q in s.w.mu+[s.ya]]
    def arma(s,f):
        t=f/FPS; w=s.w; i,n,a,z=toma(t); u=t-a; k=u/(z-a); m,l,x3=w.mu; cam=w.cam; [q.fuera() for q in w.mu+[s.ya]]; [setattr(q,'hide_render',True) for q in w.som]; O=w.ola; tem=ruido(t,3)*.02
        tinte(w.mp,TI1,.98); tinte(w.mp2,TI1,.98); w.silla.location=(0,-1.55,0); [setattr(o,'hide_render',False) for o in [w.esp[0]]+list(w.esp[0].children)]
        B1=Q.BLK+.02; P2=ini[11]+.02          # los dos brincos de la ola
        def ola(ex=0.,y=None,**q):
            yy=14. if t<B1 else 4.; e=.55
            if n=='pum1': j=sua(0,.16,t-(ini[5]+.02)); yy=14-10*j; e=.55+.10*math.sin(max(0,t-ini[5]-.16)*16)*math.exp(-max(0,t-ini[5]-.16)*5)
            elif t>=B1 and t<P2: yy,e=4.,.55
            elif t>=P2: j=sua(0,.16,t-P2); yy,e=4-2*j,.55+.25*j
            O.pon(yy if y is None else y,e+ex,t=t,tem=1.,**q); return yy,e
        def cam_(c,al,lens,roll=0,tr=1.): apunta(cam,V(c)+tem*tr,V(al)+tem*tr*.6,lens,roll)
        def som(j,p,rx=.32,ry=.26): w.sombra(j,V(p)+V((0,0,.02)),rx,ry)
        G0=V((0,-1.0,0)); par=lambda e:{**e,'bl':0}
        w.gotas((0,0,0),(1,1,1),n=0); yy,ee=ola()
        colg=lambda c,r=.75,y0=-9,y1=6,z1=9,n=110,rr=(.025,.075),x1=6: w.gotas((-6,y0,.9),(x1,y1,z1),t,n=n,r=rr,evita=(c,r))
        abajo=(((-.33,1.05),(-.36,.80),0),((.33,1.05),(.36,.80),0))
        if n=='gancho':      # de los ojos resecos a la ola que tapa el cielo
            q=sua(.42,1.25,u); cam_(lp((0,.10,1.50),(.0,4.6,1.15),q),lp((0,-1.0,1.47),(0,-6,6.4),q),lp((44,0,0),(17.5,0,0),q).x,-3+3*q); e=pista(t,[(0,'aguanta'),(.75,'aguanta2')]); m.pon(frente_(par(e),t,(0,.82),cab=(0,.004*math.sin(t*40))),G0,cam); som(0,G0); colg((0,-1,1.0),1.2,y0=-14,y1=2.6)
        elif n=='presenta':  # se presenta sin quitar los ojos de la ola
            RA=W('mundo',1); e=pista(t,[(0,'aguanta2'),(a+.10,'aguanta')]); e=habla({**e,'dt':0},t,.8); g1=sua(a+.04,a+.24,t); g2=sua(RA-.14,RA+.10,t); mx=lp(lp((.36,.80,0),(.10,1.00,0),g1),(.46,1.14,0),g2); co=lp(lp((.33,1.05,0),(.36,.98,0),g1),(.34,.94,0),g2); m.pon(frente_(par(e),t,br=(abajo[0],((co.x,co.y),(mx.x,mx.y),g2)),rueda=2*math.sin(t*3)),G0,cam); cam_((.35-.2*k,1.35-.10*k,1.42),(.02,-1.0,1.24),24,2-3*k); som(0,G0); colg((0,-1,1.0),1.3,y1=1.0)
        elif n=='guardia':   # de costado: la ola entera sobre el pueblo, y él chiquito
            q=sal(k); cam_(lp((31,2.6,1.7),(17,.2,1.5),k),lp((0,-4.0,9.5),(0,-3.0,5.0),k),18.5,0,2); s.sentado(cam,m,t,EX['aguanta'],(0,-1.55,0)); m.o.hide_render=False
        elif n=='turno':     # la silla, el termo y la moto
            cam_(lp((4.3,-1.3,1.25),(3.5,-1.25,1.20),sal(k)),(0,-1.45,.86),25,-2+3*k); s.sentado(cam,m,t,pista(t,[(0,'aguanta')]),(0,-1.55,0),pul=sua(a+.35,a+.6,t)); colg((0,-1.5,1.),1.3,y0=-5,y1=3,z1=5,n=80,rr=(.015,.05),x1=-.4)
        elif n in('relevo','mosquito'):
            if n=='relevo': e=pista(t,[(0,'aguanta'),(a+.55,'aguanta2')]); cam_(lp((-.32,.55,1.46),(-.25,.35,1.47),k),(0,-1.0,1.40),30,3-2*k); D_=frente_(par(e),t)
            else:
                e=pista(t,[(0,'aguanta2'),(W('mosquito',3)+.15,'cruza')]); q=sua(.0,.95,u); mx,my=lp((.62,.36,0),(.01,-.055,0),q).xy; r_=(1-q)*.12; X_=mosca(mx+r_*math.cos(t*13),my+r_*math.sin(t*17),t,1.25); D_=frente_(par(e),t); hc=(0,.82+.47+.275*KC/.92); D_.mete(X_.mueve(lambda g:A.translate(A.scale(g,KC,KC,origin=(0,0)),*hc))); cam_(lp((.28,.25,1.50),(.14,-.05,1.52),sal(k)),(.06*(1-k),-1.0,1.50),32,-3+4*k)
            m.pon(D_,G0,cam); som(0,G0); colg((0,-1,1.2),1.0,y1=.2)
        elif n=='arruga':    # se le arruga toda la cara... y parpadea
            q=sua(a+.1,Q.BLK,t); e=mez('aguanta2','esfuerzo',.55*q); e={**e,'pu':.28,'tem':1.6+3*q,'sx':1.0+.05*q,'sy':1.-.07*q,'roj':.75+.25*q,'li':.16+.10*q,'ls':.10*q}; e={**e,'bl':0.}
            if t>=Q.BLK-.02: e={**EX['grito'],'mh':.05,'jaw':0.}
            D_=frente_(e,t); hc=(0,.82+.47+.275*KC/.92); D_.mete(mosca(.01,-.055,t*.2,1.25).mueve(lambda g:A.translate(A.scale(g,KC,KC,origin=(0,0)),*hc))); m.pon(D_,G0,cam); cam_(lp((.10,-.08,1.52),(.04,-.24,1.52),k),(.0,-1.0,1.50),33,2*math.sin(t*31)*q,1+q)
        elif n=='pum1':      # la ola brinca y se congela otra vez
            v=math.exp(-max(0,t-ini[5]-.10)*5)*(t>ini[5]); cam_(lp((7.2,-.2,1.15),(5.6,-.4,1.1),k),lp((0,-1.6,3.4),(0,-1.3,2.4),k),18,-4+3*k,1+16*v); e=pista(t,[(0,'grito'),(ini[5]+.14,'panico'),(ini[5]+.75,'aguanta2')]); m.pon(lado_(par(e),t,(0-.10*v,.80),-6-14*v,[(-.16,0),(.20,0)],[(200+30*v,120),(-20-40*v,60+30*v)],.75,6,ab=(.9,.9)),(0,-1.0,0),cam,eje=(0,1,0)); som(0,G0); w.gotas((-9,-10,.4),(-.3,5.0,9),t,n=150,r=(.03,.13),evita=((0,-1,1.),1.3))
        elif n=='sal':       # una gota colgada se suelta y le cae en el ojo
            tc=a+.34; e=pista(t,[(0,'aguanta2')]); e={**e,'roj':.95,'lag':1.}; 
            if t>tc: e={**e,'tem':3.,'mw':.10,'mh':.040,'dt':1,'lag':1.}
            D_=frente_(par(e),t); hc=np.array((0,.82+.47+.275*KC/.92)); q=(t-tc)/.16; ey=hc+np.array((.112,-.02)); gy=ey[1]+.42*max(0,-q)**1 if q<0 else None
            if gy: D_.f(blob([(ey[0],gy+.085),(ey[0]+.032,gy+.01),(ey[0],gy-.028),(ey[0]-.032,gy+.01)]),'#9fe6f2',.012)
            else:
                c=min(1,q/3); [D_.f(elip(ey[0]+.16*c*math.cos(b),ey[1]+.02+.16*c*math.sin(b)-.10*c*c,.016*(1-c*.6),.022*(1-c*.6)),'#9fe6f2',.007) for b in np.linspace(.3,2.8,6)] if c<1 else 0
                for sg in(-1,1): L=min(1,(t-tc)*2.2); D_.f(tubo([(ey[0]*sg,ey[1]-.095),(ey[0]*sg*1.10,ey[1]-.095-.10*L),(ey[0]*sg*1.16,ey[1]-.095-.21*L)],.010,.022),'#a5e4f5',.008)
            m.pon(D_,G0,cam); cam_(lp((-.16,-.02,1.50),(-.10,-.14,1.50),sal(k)),(.03,-1.0,1.49),33,-3+2*k); colg((0,-1,1.2),.9,y1=-.1)
        elif n in('avisar','volteo'):
            if n=='avisar':  # atrás, el pueblo duerme
                e=pista(t,[(0,'aguanta2')]); m.pon(frente_(par(e),t,br=(abajo[0],((.40,1.02),(.30+.04*math.sin(t*9),1.24),0))),G0-V((.42,0,0)),cam); cam_(lp((.55,2.3,1.75),(.45,2.0,1.70),k),(.12,-6,1.72),23,-2); som(0,G0-V((.42,0,0))); colg((-.4,-1,1.2),1.5,y1=1.0,n=70)
            else:            # empieza a voltearse y la ola se inclina
                vo=sua(a+.15,W('volteo',7)+.18,t)*(1-sua(W('se',7)-.02,W('se',7)+.12,t)); O.k=None; ola(.06*vo,baja=.55*vo); e=pista(t,[(0,'aguanta2'),(a+.2,'duda'),(W('se',7),'panico'),(W('cae',7)+.10,'reojo')]); e=par(e) if t>W('se',7) else e; yw=.80*vo; mi=sua(W('cae',7)+.02,W('cae',7)+.16,t); e={**e,'mx':e['mx']*(1-mi)+1.3*mi}; m.pon(frente_(e,t,yaw=yw+.25*mi),G0-V((.25,0,0)),cam); cam_(lp((-.15,2.0,.62),(-.12,1.7,.66),k),(-.12,-1.6,2.05),18.5,3-5*k); som(0,G0-V((.25,0,0))); colg((-.2,-1,1.2),1.6,y0=-12,y1=.2,n=80)
        elif n=='espejo':    # arranca el espejo de la moto
            tr=W('arranco',8)+.10; q=sua(tr,tr+.12,t); fz=sua(a+.35,tr,t); B=w.moto.matrix_basis@V((-.25,.40,1.04)); hid=t>=tr; [setattr(o,'hide_render',hid) for o in [w.esp[0]]+list(w.esp[0].children)]
            cam_(lp((B.x+.55,B.y+1.25,1.28),(B.x+.30,B.y+1.02,1.24),sal(k)),(B.x+.02,B.y,1.19),34,-6+6*k,1+3*fz*(1-q)); m.pon(s.brazo_largo(t,fz,q),(B.x-.05,B.y-.10 if q<.01 else B.y+.12,1.04),cam)
        elif n=='corre':     # calle arriba, con la ola atrás
            y=-4.5-4.6*u; p=(0,y,zc(y)); ph=t*2.1; m.pon(corrida(ph,pista(t,[(0,'decidido'),(a+.3,'esfuerzo')]),t,.12,cara='dorso'),p,cam); cam_((-.55,y-3.6+.5*k,zc(y)+1.05),(0,y+2,zc(y)+2.35),18.5,-3+4*k,2); som(0,p)
        elif n in('funciona','empana'): # la ola cabe entera en el espejito
            y=-8.-4.4*(t-CORTES[NOM.index('funciona')]); fo=sua(a+.15,z-.10,t) if n=='empana' else 0; c=V((0,y,zc(y)+1.42)); b=.035*math.sin(t*2.1*12.56); cam_(c+V((0,0,b*.5)),(0,y-6,zc(y-6)+1.62),24,1.5*math.sin(t*2.1*6.28),1.)
            D_=Dib(.007); X=espejito((0,0),88,'luna',fo,t=t); D_.mete(X.mueve(lambda g:A.scale(g,1.,1.,origin=(0,0)))); H_=Dib(); H_.f(tubo([(.30,-.62),(.16,-.36),(.012,-.09)],.10,.066),ROJO,som=ROJOs); G2.mano(H_,(0,0),95,True,0,1.25); [H_.f(elip(-.045+.028*j,.0+.012*(j%2),.020,.036,8),PIEL,.010) for j in range(4)]; D_.mete(H_)
            if n=='empana': q=max(0,(u-.05)%.62); [D_.f(elip(-.30+.05*j+q*.25,.10+.16*j*.5+q*.35,.05+.10*q,.04+.08*q),'#e6ecfa',0) for j in range(3)] if q<.35 else 0
            q=sua(0,.3,u) if n=='funciona' else 1; x3.pon(D_,V((.02+.10*(1-q),y-.62,zc(y)+1.30-.35*(1-q)+b*.3)),cam)
        elif n=='pum2':      # la sombra tapa la calle
            y=-17.2; p=(0,y,zc(y)); v=math.exp(-max(0,t-P2-.08)*5)*(t>P2); e=pista(t,[(0,'panico'),(P2+.05,'grito'),(P2+.35,'aguanta2')]); m.pon(frente_(par(e),t,(0,.82-.10*v),br=(((-.38,1.10),(-.44,1.36),.9),((.36,1.02),(.40,1.30),0))),p,cam); mm=(.40,1.30); D2=espejito(mm,95,'dorso'); m.d.mete(D2); m.pon(m.d,p,cam); cam_(lp((-.6,y-3.3,zc(y)+.45),(-.40,y-2.8,zc(y)+.50),k),(0,y+4,zc(y)+5.0),17,4-4*k,1+20*v); som(0,p); w.luna.energy=2.2-1.2*sua(P2,P2+.2,t); w.gotas((-4.2,y-5,2.2),(4.2,y+8,9),t,n=130,r=(.03,.10),evita=((0,y,zc(y)+1.),1.6))
        elif n in('limpia','frente','cierro'):
            y=-17.2; p=V((0,y,zc(y))); w.luna.energy=1.0
            if n=='limpia': e=pista(t,[(0,'aguanta2'),(a+.5,'esfuerzo')]); q=.05*math.sin(t*22); D_=frente_(par({**e,'la':.6,'ls':.1}),t,br=(((-.36,.98),(-.05+q,1.02),0),((.36,.98),(.20,1.00),0))); D_.mete(espejito((.20,1.00),140,'luna',max(0,.8-1.4*sua(a+.1,z-.1,t)),t=t)); G2.mano(D_,(.20,1.01),140,True,0); G2.mano(D_,(-.02+q,1.06),40,True,.2); m.pon(D_,p,cam); cam_(p+V((.35-.15*k,-2.0+.2*k,1.42)),p+V((.02,0,1.20)),25,-3+3*k); w.gotas((-4.2,y-1.6,2.4),(4.2,y+8,8),t,n=90,r=(.02,.07),evita=(p+V((0,0,1.2)),1.2))
            elif n=='frente': # de costado: el espejo en alto contra la ola
                q=sal(u/.30); O.k=None; ola(.10*k,baja=.25*k); e=pista(t,[(0,'esfuerzo'),(a+.3,'aguanta2')]); D_=lado_(par(e),t,(-.04,.80),-4-6*k,[(-.22,0),(.24,0)],[(0,0),(0,0)],.8,4,manos=[(.34,1.18+.36*q),(.42,1.22+.34*q),1],punta=(0,0)); D_.mete(espejito((.42,1.24+.34*q),78,'canto',t=t)); G2.mano(D_,(.42,1.24+.34*q),80,True,0); m.pon(D_,p,cam,eje=(0,1,0)); cam_(p+lp((3.5,.2,1.15),(3.6,.5,.70),sal(k)),p+lp((0,.25,1.15),(0,.75,1.75),sal(k)),18.5,-3+2*k); som(0,p); w.gotas((-4,y-2,2.3),(-.4,y+9,7),t,n=110,r=(.02,.08),evita=(p+V((0,0,1.2)),1.5))
            else: # aprieta los ojos
                q=sua(a+.10,a+.55,t); e=mez('aguanta2','susto',.0); e={**e,'ls':.75*q,'li':.15*q,'bl':0.}; e=e if t<W('cierro',12)+.25 else {**EX['esfuerzo'],'ap':1.,'dt':1}; D_=frente_(e,t,br=(((-.36,1.12),(-.30,1.46),0),((.36,1.12),(.30,1.46),0)),hund=.7*q); m.pon(D_,p,cam); cam_(p+lp((.10,-1.35,1.46),(.04,-1.02,1.49),sal(k)),p+V((0,0,1.46)),30,-2+3*k)
        elif n=='negro': cam_((0,-300,-200),(0,-301,-200),50); w.gotas((0,0,0),(1,1,1),n=0)
        elif n=='abre':      # abre un ojo
            y=-17.2; p=V((0,y,zc(y))); w.luna.energy=1.0; O.k=None; ola(.10,baja=.5); e=pista(t,[(0,'tuerto'),(ini[14]+.25,'duda'),(ini[14]+.6,'asombro')]); e={**e,'my':.9 if t>ini[14]+.6 else .4}; ap=t<a+.30; e={**EX['esfuerzo'],'ap':1.} if ap else e; D_=frente_(e,t,br=(((-.36,1.12),(-.30,1.46),0),((.36,1.12),(.30,1.50),0)),hund=.5*(1-sua(a+.5,a+.9,t))); D_.mete(espejito((.30,1.50),92,'dorso')); G2.mano(D_,(.30,1.51),90,True,0); m.pon(D_,p,cam); cam_(p+V((-.25,-1.75+.15*k,1.40)),p+V((.04,0,1.50)),24,2-3*k); w.gotas((-4.2,y-1.4,2.6),(4.2,y+8,8),t,n=90,r=(.02,.07),evita=(p+V((0,0,1.4)),1.3))
        else:                # la ola se está viendo
            y=-17.2; p=V((0,y,zc(y))); w.luna.energy=1.6; O.k=None; ola(.0,baja=.15); yo=2.+.4; tinte(s.ya.m,'#dff2ff',.95)
            if n=='viendo':   # por encima del espejo: ella, encantada
                pr=1. if .55<u<.66 else 0; s.ya.pon(cara_ola(t,pr,(.05,-1),1.,0,s=7.6),(-1.2,yo,12.4+.3*math.sin(t*2.2)),cam); cam_(lp((-1.0,y-3.6,zc(y)+1.75),(-.75,y-3.1,zc(y)+1.75),sal(k)),(0,y+8,zc(y)+5.0),20,-2+2*k); D_=Dib(); D_.f(tubo([(.36,-.80),(.20,-.42),(.0,-.06)],.085,.062),ROJO,som=ROJOs); D_.mete(espejito((0,0),92,'dorso')); G2.mano(D_,(0,.01),90,True,0,1.1); m.pon(D_,V((-.25,y-1.0,zc(y)+1.62+.02*math.sin(t*5))),cam)
            elif n=='vanidosa':
                e=pista(t,[(0,'asombro'),(W('y',15)-.10,'muerto')]); s.ya.pon(cara_ola(t,1. if u%1.5<.10 else 0,(.0,-1),1.,1.,s=7.4),(-.8,yo,13.3+.25*math.sin(t*2.2)),cam); D_=frente_(e,t,br=(abajo[0],((.38,1.18),(.30,1.50),0)),yaw=0); D_.mete(espejito((.30,1.50),92,'dorso')); G2.mano(D_,(.30,1.51),90,True,0); m.pon(D_,p+V((.15,0,0)),cam); cam_(lp((.05,y-3.5,zc(y)+1.05),(.05,y-3.2,zc(y)+1.10),sal(k)),(-.05,y+6,zc(y)+4.4),18.5,1-2*k); som(0,p+V((.15,0,0)))
            else:
                q=sal((u-.05)/.45); gu=sua(fin[-1]+.55,fin[-1]+.65,t)*(1-sua(fin[-1]+.95,fin[-1]+1.05,t)); s.ya.pon(cara_ola(t,1. if u%1.7<.10 else 0,(.0,-1+1.0*sua(fin[-1]+.4,fin[-1]+.5,t)*(1-sua(fin[-1]+1.1,fin[-1]+1.2,t))),1.,1.-gu,guino=gu,s=7.4),(-.6,yo,13.5+.25*math.sin(t*2.2)),cam)
                D_=frente_(EX['muerto'],t,br=(((-.38,1.18),(-.30,1.50),0),abajo[1]),yaw=.0); D_.mete(espejito((-.30,1.50),88,'dorso')); G2.mano(D_,(-.30,1.51),90,True,0); m.pon(D_,p+V((.46,0,0)),cam); e=pista(t,[(0,'sonrie'),(fin[-1]+.35,'asombro')]); e=habla({**e,'dt':0} if t>W('me',16) else e,t,.8) if t>W('me',16) else e
                x_=-.50-1.5*(1-q); Dm=muchacha(e,t,(((-.36,.94),(-.18,.98),0),((.36,.94),(.20,.98),0)),yaw=.35*(1-sua(fin[-1]+.3,fin[-1]+.4,t)),rueda=-3*math.sin(t*3)); [Dm.mete(cafe((sx,1.02),t)) for sx in(-.18,.20)]; [G2.mano(Dm,(sx,.97),90,True,0) for sx in(-.18,.20)]; Dm=otra(Dm); l.pon(Dm,p+V((x_,.30,0)),cam); cam_(lp((.0,y-3.7,zc(y)+1.15),(.0,y-3.35,zc(y)+1.15),sal(k)),(0,y+6,zc(y)+4.4),18.5,0); som(0,p+V((.46,0,0))); som(1,p+V((x_,.30,0)))
        if n not in('pum2','limpia','frente','cierro','abre','viendo','vanidosa','llega'): w.luna.energy=2.2
    def sentado(s,cam,m,t,e,p,pul=0.):
        """en su silla, de lado, viendo la ola"""
        D_=lado_({**e,'bl':0,'my':1.},t,(-.02,.62),-6,[(.40,.0),(.44,.0)],[(-80,-10),(-70+20*pul,8+110*pul)],.72,10,punta=(0,0),rod=(1,1),mochila=False); m.pon(D_,(p[0]+.31,p[1]+.02,p[2]),cam,eje=(0,1,0)); s.w.sombra(0,V(p)+V((.31,.1,.02)),.26,.40)
    def brazo_largo(s,t,fz,q):
        """la mano que jala el espejo; (0,0) es la base del palito"""
        D_=Dib(); j=.012*math.sin(t*46)*fz*(1-q); m=(.052+.30*q+j,.100+.13*q); D_.f(tubo([(m[0]+.60,m[1]-.62),(m[0]+.30,m[1]-.26),(m[0]+.050,m[1]-.03)],.085,.062),ROJO,som=ROJOs)
        if q>0: D_.mete(espejito(m,64+22*q,'luna',t=t,r=.10))
        G2.mano(D_,m,150,True,0,1.15); [D_.f(elip(m[0]-.035+.022*k_,m[1]+.012,.016,.034,12),PIEL,.010) for k_ in range(4)]; return D_
if __name__=='__main__': corre_main(Pel,NF,sys.argv)
