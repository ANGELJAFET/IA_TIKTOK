"""Mateo en la batalla. python tomas_b.py carpeta ancho alto muestras a b paso | f1,f2,..."""
import sys,os; A_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A_,A_+'/com']
from tiempos_p import *; import tiempos_p as Q; from mundo_b import *; from gente_b import *
PO.LO,PO.LOs,PO.LOc='#6d5148','#48352f','#87685c'; PO.ST.update(lodo=1.,mochila=False); FPS=24; E_=2.6
EX.update(apretado=E(ci=-.02,ce=.0,ap=1.,mw=.080,mh=.030,mc=-.5,dt=1,pel=.5,sy=.95,sx=1.03,tem=.5),triste=E(ci=.060,ce=-.010,ex=1.06,ey=1.16,pu=.85,mw=.050,mh=.0,mc=-1.1,my=-.15,pel=.1))
lp3=lambda a,b,k:tuple(lp((*a,0),(*b,0),k))[:2]
def aplasta(D_,q,rot=0): return D_.mueve(lambda G_:A.rotate(A.scale(G_,1+q,1-q,origin=(0,0)),rot,origin=(0,0)))
_fr=frente_
def frente_(e,t,br=(((-.33,1.05),(-.36,.80),0),((.33,1.05),(.36,.80),0)),**q):
    """el antebrazo nunca se encoge al pasar de un gesto a otro"""
    L=[]
    for k_,(c,m,ab) in zip((-1,1),br):
        dx,dy=c[0]-m[0],c[1]-m[1]; d=math.hypot(dx,dy); w_=max(0,1-d/.24); dx+=k_*.16*w_; dy-=.12*w_; d=max(1e-6,math.hypot(dx,dy)); r_=max(.24,d); L.append(((m[0]+dx/d*r_,m[1]+dy/d*r_),m,ab))
    return _fr(e,t,br=tuple(L),**q)
# formación: tipo, x, y, escala (miden el doble), bruma, dibujo. Marchan todos al mismo paso
GU=((0,-7.0,15.,14.,.0,0),(1,10.2,27.,14.,.20,1),(2,-13.5,39.,14.,.48,2),(0,3.0,42.,14.,.52,2),(1,-3.5,53.,14.,.74,3),(2,14.5,52.,14.,.72,3),(0,24.5,54.,14.,.76,3)); HUMO='#743341'
class Pel:
    def __init__(s,cal): s.w=None; s.l=None; s.cal=cal
    def cuadro(s,fr_):
        t=fr_/FPS; i,n,a,z=toma(t); u=t-a; k=u/(z-a); l=LUGAR[n]
        if l!=s.l: s.w=dict(b=Batalla,a=Arbol,c=Cuantico)[l](); s.l=l; calidad(*s.cal)
        w=s.w; w.nada(); cam=w.cam; l=='b' and w.paso_libre(False); tem=ruido(t,3)*.035; gol=lambda tp,v=1.,c=8:v*math.exp(-max(0,t-tp)*c)*(t>=tp)
        def cam_(c,al,lens,roll=0,sac=0.): r=ruido(t*3.1,9)*sac; apunta(cam,V(c)+tem+r,V(al)+tem*.6+r*.7,lens,roll)
        def mateo(j,D_,p,e=E_,so=True,sj=0): w.mu[j].pon(D_,V(p),cam,esc=e); so and w.sombra(sj,V((p[0],p[1]-.1,so if so is not True else p[2]))+V((0,0,.035)),.42*e,.26*e)
        if n=='hola':
            p=(-.15,-5.2,suelo(-.15,-5.2)); w.vivo(t,[(BOOM0,(5.5,17,.2),3.6),(GOLCOL,(-3.5,8.5,0),1.3),(BOOM1,(1.5,30,1),4.5)]); tc=w.col[0]; q=min(1,max(0,(t-COLUMNA)/1.0)); tc.rotation_euler=(0,-R(4*math.sin(t*30)*(1-q)*(t>COLUMNA-.3))-0*q+R(88)*q**2.4-R(4)*abs(math.sin(max(0,t-GOLCOL)*9))*math.exp(-max(0,t-GOLCOL)*5)*(t>GOLCOL),0); tc.location=(-6.4+.0*q,8.6,suelo(-7,6)-.1+.5*q)
            cam_(lp((.35,-9.9,3.1),(.10,-9.0,3.35),sal(k)),(p[0]+.10,-5.2,3.25),30,-3+4*k,.05+.5*gol(BOOM0)+.7*gol(GOLCOL)+.35*gol(BOOM1)); e=habla(pista(t,[(0,'panico'),(.30,'sonrie'),(W('hoy','m1')-.1,'duda'),(W('cosas','m1'),'asombro')]),t,1.); h1=sua(.12,.34,t)*(1-sua(W('mateo','m1')+.1,W('mateo','m1')+.35,t)); pt=sua(W('mateo','m1')-.18,W('mateo','m1')+.04,t)*(1-sua(W('hoy','m1')-.05,W('hoy','m1')+.2,t)); ec=sua(W('cosas','m1')-.10,W('cosas','m1')+.12,t); enc=gol(.0,1,5)+.6*gol(GOLCOL,1,5)
            iz=lp3((-.36,.80),(-.40,1.50),h1); iz=(iz[0]+.07*math.sin(t*17)*h1,iz[1]); iz=lp3(iz,(-.50,1.22),ec); ci=lp3((-.33,1.05),(-.46,1.18),max(h1,ec)); de=lp3((.36,.80),(.06,1.06),pt); de=lp3(de,(.50,1.22),ec); cd=lp3((.33,1.05),(.40,.98),pt); cd=lp3(cd,(.44,1.00),ec)
            mateo(0,aplasta(frente_(e,t,br=((ci,iz,max(h1,ec)),(cd,de,ec)),yaw=.22*math.sin(t*2.1)-.35*gol(GOLCOL,1,3),rueda=3*math.sin(t*3.2)-6*gol(GOLCOL,1,4),hund=.8*min(1,enc),cab=(0,-.03*min(1,enc))),.05*min(1,enc)),p)
        elif n in('campo','atras'):   # los robots gigantes avanzan hacia la batalla; Mateo va atrás
            c_=n=='campo'; w.paso_libre(1 if c_ else 2); tr=t-T0['campo']; w.vivo(t,[(BOOM2,(-17,52,1),8.5),(BOOM3,(13,51,1),8.),(a+.55 if n=='atras' else -9,(5,52,1),8.)]); tem2=0.; fz=tr*RIT; av=VR*tr; capa={}
            for j,(ti,x,y,h,br_,c__) in enumerate(GU): capa.setdefault(c__,[]).append((j,ti,x,y+av*(1-.5*br_),h,br_))
            for c__,L_ in capa.items():
                x0,y0=L_[0][2:4]; z0=suelo(x0,y0-.1) if c__<2 else .2; D_=Dib(); [D_.mete(bruma(guerra(ti,t+j*.7,fz,c__<2),HUMO,br_).mueve(lambda G_,x=x,h=h:A.translate(G_,(x-x0)/L_[0][4],0))) for j,ti,x,y,h,br_ in L_]; w.mu[c__].pon(D_,V((x0,y0,z0)),cam,esc=L_[0][4]); c__<2 and w.sombra(c__,V((x0,y0-.3,z0+.06)),L_[0][4]*.62,L_[0][4]*.20)
            for o,(x,y,z,rx,rz) in zip(w.hum,((4,21+av,0,26,7),(-6,33+av,3,34,13),(6,47+av*.7,5,44,17),(0,56.5,6,60,20))): o.location=(x+1.5*math.sin(t*.5+y),y,z); o.scale=(rx,rz,1); o.hide_render=False
            u2=(fz*2%1)/2/RIT; tem2=math.exp(-u2*9)*.42   # cada pisada: polvo y temblor, todos a la vez
            if u2<.55:
                for j in(0,1): _,x,y,h,*_r=GU[j]; lado=-1 if int(fz*2)%2 else 1; Pv=polvo_r(u2,j*7+int(fz*2),5.6); Pv.it and w.mu[4+j].pon(Pv,V((x+lado*h*.25,y+av*(1-.5*GU[j][4])-.5,suelo(x,y+av))),cam)
            if c_:
                p=V((2.1,1.6+1.0*tr,0)); p.z=suelo(p.x,p.y); cam_(lp((1.6,-12.0,.95),(.9,-10.9,1.15),k),lp((.7,4,7.3),(.5,4,8.1),k),21.5,2.0-3*k,.05+tem2+.25*gol(BOOM2)+.25*gol(BOOM3)); br=.085*max(0,math.sin(math.pi*min(1,u2/.24))); e=habla(pista(t,[(0,'asombro'),(W('todos','m2')-.1,'susto')]),t,.9); q=sua(a+.2,a+.5,t); de=lp3((.36,.80),(.52,1.62),q); mateo(7,aplasta(frente_(e,t,br=(((-.42,1.04),(-.34,1.22),1),((.44,1.16),(de[0]+.03*math.sin(t*13),de[1]),1)),yaw=.35*math.sin(t*1.9),rueda=2.5*math.sin(t*5)),.04*math.exp(-abs(u2-.27)*14)),p+V((0,0,E_*br)),so=p.z,sj=7)
            else:
                p=(.15,-5.6,suelo(.15,-5.6)); tj=f('m2b'); sb=sua(a-.10,a+.16,t); s2=sua(W('atrás','m2b')-.05,W('atrás','m2b')+.15,t); cam_(lp((-.25,-12.2,1.7),(-.05,-11.5,1.8),sal(k)),(p[0]-.05,p[1],3.95),26,-2+3*k,.04+.8*tem2); br=.30*max(0,math.sin(math.pi*min(1,u/.30))); e=habla(pista(t,[(0,'susto'),(tj+.02,'galan'),(W('atrás','m2b')-.05,'sonrie'),(g_('m2b')+.12,'reojo')]),t,1.); de=lp3((.36,.80),(.05,1.05),sb); cd=lp3((.33,1.05),(.41,.96),sb); de=lp3(de,(.50,1.26),s2); cd=lp3(cd,(.44,1.02),s2); iz=lp3((-.36,.80),(-.50,1.26),s2); ci=lp3((-.33,1.05),(-.44,1.02),s2)
                mateo(7,aplasta(frente_(e,t,br=((ci,iz,s2),(cd,de,s2)),yaw=-.25*(1-sb)+.12*s2,rueda=6*s2-3*sb,hund=.65*s2,cab=(0,.02*s2)),-.03*br+.04*gol(a+.30,1,9)),(p[0],p[1],p[2]+E_*br),so=p[2],sj=7)
        elif n in('mirada','corazon'):
            c_=n=='corazon'; ap=(.06+.30*sua(W('morir','m3'),z,t)) if not c_ else .25+.75*sua(a+.05,a+1.35,t); w.vivo(t,ap,(1. if not c_ else 1-sua(a+.1,a+.5,t))*.7); fl=gol(SACA,1,5) if c_ else 0; w.res.energy=0; w.lu[1].energy=w.le[1]*(1-.6*ap)+16000*fl; osc=(1-.52*sua(.35,1.,ap))
            [m.node_tree.nodes['E'].inputs[1].__setattr__('default_value',1.85*osc+1.0*fl) for m in w.mats]; w.mu[1].fuera()
            H_=MAT+V((0,0,3.35)); ca=lp((4.3,-7.6,1.4),(4.65,-7.05,1.55),sal(k)) if not c_ else lp((4.75,-6.85,1.6),(5.1,-6.35,1.7),k); cam_(ca,H_+V((0,0,-.25 if not c_ else .0)),27,2-3*k,.03+.9*fl*c_)
            if not c_:
                e=habla(pista(t,[(0,'susto'),(W('morir','m3')-.05,'helado')]),t,1.); q=sua(W('morir','m3')-.10,W('morir','m3')+.12,t); br=(((-.40,1.02),lp3((-.36,.80),(-.30,1.62),q),q),((.40,1.02),lp3((.36,.80),(.30,1.62),q),q)); D_=frente_(e,t,br=br,yaw=-.30*(1-q),rueda=2*math.sin(t*3),cab=(0,0))
            else:
                tc=a; q=sua(tc-.02,tc+.14,t); ab=sua(g_('m4b')+.40,g_('m4b')+.62,t); e=habla(pista(t,[(0,'susto'),(0.1,'panico'),(a+.16,'apretado'),(g_('m4b')+.42,'helado'),(g_('m4b')+.95,'triste')]),t,1.); m1=lp3((-.34,1.22),(-.22,1.50),q); m1=lp3(m1,(-.24,1.18),ab); m2=lp3((.34,1.22),(.22,1.50),q); m2=lp3(m2,(.24,1.18),ab)
                D_=frente_(e,t,br=(((-.42,1.04),m1,1),((.42,1.04),m2,1)),yaw=-.45*q*(1-ab),rueda=-7*q*(1-ab)+1.2*math.sin(t*20)*(1-ab),hund=.6*q*(1-.5*ab))
            mateo(0,D_,MAT,2.4)
        elif n=='saca':   # en el árbol, desde detrás del de la máscara: entra el brazo, su hombro tapa el punto, destello
            w.vivo(t,.25*sua(SACA,z,t),sua(SACA,SACA+.1,t)); fl=gol(SACA,1,6); av=-sua(a+.03,a+.30,t)*(1-sua(METE-.10,METE+.06,t))+1.*sua(METE-.10,SACA,t); q=sal(k); cam_(lp((.75,-15.6,7.0),(.55,-14.0,6.9),q),lp((-.05,-4,7.15),(-.05,-4,7.05),q),30,3-4*k,.03+.9*fl)
            [m.node_tree.nodes['E'].inputs[1].__setattr__('default_value',1.85) for m in w.mats]; w.mats[0].node_tree.nodes['E'].inputs[1].default_value=1.45; su=sua(a+.10,a+.35,t); w.mu[1].pon(koki(t,(-5+3*su,-3),.12,16*su,0,-3*su-4*fl,-8*su,su),KOK,cam); w.res.energy=260+9000*fl
            w.mu[0].pon(masc_atras(t,av,-3*(av<0)*abs(av)+5*max(0,av)),V((-1.38,-8.9,2.0)),cam,esc=1.); [setattr(o,'location',(0,0,-99)) for o,_ in w.caen]
            if t>=SACA-.02:   # rayos de luz por detrás de su silueta
                D_=Dib(); u2=t-SACA; R1=1.2+7.5*max(0,u2)**.55; [D_.f(Polygon([(.45*math.cos(b),.45*math.sin(b)),(R1*math.cos(b-.06),R1*math.sin(b-.06)),(R1*math.cos(b+.06),R1*math.sin(b+.06))]),'#fff2c0' if j%2 else '#ffd86a',0) for j,b in enumerate(np.linspace(0,tau,15)[:-1]+t*.6)]; D_.f(elip(0,0,.32+.25*fl,.32+.25*fl),'#fffbe6',0); w.mu[2].pon(D_,V((0,-5.7,6.35)),cam)
        elif n=='koki':
            w.vivo(t,0.,.10); [m.node_tree.nodes['E'].inputs[1].__setattr__('default_value',1.85) for m in w.mats]; q=sua(.05,1.,k); cam_(lp((0,-25.5,4.9),(0,-15.2,7.0),q),lp((0,0,8.0),(0,0,7.7),q),30,1.5-2*k); pa=1. if (.62<u<.74 or 1.62<u<1.72) else .12; mi=8*math.sin(u*2.6); w.mu[1].pon(koki(t,(mi,0),pa,5*math.sin(u*2.0),.5+.5*math.sin(u*2),2.5*math.sin(u*2.2),6*math.sin(u*2.4)),KOK,cam)
            mateo(0,frente_(pista(t,[(0,'asombro')]),t,br=(((-.42,1.04),(-.34,1.22),1),((.42,1.04),(.34,1.22),1)),yaw=-.5),V((5.75,-4.6,-1.86)),2.4)
        elif n in('llega','mascara'):
            pv=V((-1.0,.6,suelo(-1.0,.6))); q=(t-(CAE-.26))/.26; ca=(math.exp(-(t-CAE)*3.6)*(1-.25*math.sin((t-CAE)*9)) if t>=CAE else 0.); h=0 if q>=1 else 13*(1-max(0,q)**1.6); w.vivo(t,[(T0['mascara']+.35,(9,30,1),4.)])
            if n=='llega':
                cam_(lp((.3,-13.0,2.4),(.1,-12.2,2.7),sal(k)),(-.1,0,4.2),30,-2+2.5*k,.04+1.5*gol(CAE,1,6)); vis=q>0; D_=masc(t,ca,3*math.sin(t*2),(28*(1-min(1,max(0,q)))+30*ca+4*math.sin(t*2.3),28*(1-min(1,max(0,q)))+30*ca+4*math.sin(t*2.3+1)),1.,0,.3*ca+.4*(q<1))
                if vis: w.mu[0].pon(D_,pv+V((0,0,h)),cam); w.sombra(0,pv+V((0,-.15,.04)),2.3*(1-.05*h),.95*(1-.05*h))
                Pv=polvo_b(t-CAE,4,3.3,11); Pv.it and w.mu[1].pon(Pv,pv+V((0,-.5,0)),cam)
                pm=V((1.35,-7.2,suelo(1.35,-7.2))); sa=.16*max(0,math.sin(math.pi*min(1,max(0,(t-CAE)/.26)))); vo=sua(CAE+.05,CAE+.22,t); D2=frente_(pista(t,[(0,'susto'),(CAE+.03,'panico')]),t,br=(((-.42,1.10),(-.42+.03*math.sin(t*31),1.36),1),((.42,1.10),(.42+.03*math.sin(t*29),1.36),1)),yaw=-.6*vo,rueda=5*vo+1.5*math.sin(t*27)*vo,hund=.5*vo); mateo(2,aplasta(D2,-.25*sa),pm+V((0,0,2.0*sa)),2.0,so=pm.z,sj=2)
            else:
                q2=sal(k); cam_(lp((.55,-7.0,4.6),(.05,-4.6,5.0),q2),pv+V((.05,0,5.15)),27,4-6*k,.05); pas=lambda x:max(0,math.sin(x)); w.mu[0].pon(masc(t,.0,-9+15*sua(.1,.75,k)+1.2*math.sin(t*3),(5*math.sin(t*2.1),5*math.sin(t*2.1+1)),1.+.5*sua(.35,.7,k)+.12*math.sin(t*19),.6*math.sin(u*3),0,(0,0),1.2*math.sin(t*2.2)),pv,cam); w.sombra(0,pv+V((0,-.15,.04)),2.3,.95)
        elif n=='luz':
            tb=BRINCO; q=min(1,u/(tb-a)); y=1.5-6.1*q; p=V((.0,y,suelo(0,y))); L=V((.05,-6.9,.62+.10*math.sin(t*4))); br=max(0,(t-tb)/.26); w.vivo(t,[(a+.20,(-6.5,20,.5),3.6),(a+1.25,(6,24,.5),4.2)]); cam_(lp((.55,-12.2,1.9),(.1,-11.5,2.2),sal(k)),lp((0,-4,2.55),(0,-5,2.5),k),28,2-3*k,.05)
            s_=.17*(1+.18*math.sin(t*11))+2.6*br**3; w.luz.location=L; w.luz.scale=(s_,)*3; [(setattr(o,'location',L),setattr(o,'scale',((.30+.11*j+.03*math.sin(t*5+j))*(1+5*br**2),)*3),setattr(o,'rotation_euler',(t*(1.6+.5*j)+j,t*(1.1+.4*j),j*1.1))) for j,o in enumerate(w.anl)]; w.pl.location=L+V((0,.6,.2)); w.pl.data.color=(.3,1,.9); w.pl.data.energy=130*(1+.2*math.sin(t*11))*(1+20*br)
            e=habla(pista(t,[(0,'decidido'),(W('hombre','m5')-.05,'sonrie'),(tb-.05,'asombro')]),t,1.); D_=corre_f(t*2.35,e,t,alo=.35*br,yaw=.10*math.sin(t*3),rueda=2.5*math.sin(t*2.35*2*math.pi)); w.mu[0].pon(D_,p+V((0,0,1.1*math.sin(math.pi*min(1,br)*.6))),cam,esc=E_*(1-.55*br**2)); w.sombra(0,p+V((0,-.1,.04)),1.0,.62)
        else:
            w.vivo(t); z0=w.piso(0,-.6); tp=PISA; TF=tp+.50; cq=min(1,(t-a)/(tp-a)); h=11.5*(1-cq**1.25); ca=gol(tp,.13,7)*math.cos(max(0,t-tp)*22); q=sua(a+.30,tp+.75,t); q3=sua(TF+.2,z,t); cam_(lp(lp((-3.2,-25.5,8.6),(.1,-7.6,2.7),q),(.35,-6.6,2.45),q3),lp((1.6,6,10.2),(0,-.6,2.75),q),lp((24,)*3,(29,)*3,q)[0],-5*(1-q)+2*q,.02+.4*gol(tp,1,7))
            v1=sua(tp+.25,tp+.5,t)*(1-sua(TF+.75,TF+1.0,t)); mir=sua(tp+.95,tp+1.25,t); yaw=(-.55+1.10*mir)*v1; vi=sua(tp+.30,tp+.55,t)*(1-sua(TF+.70,TF+.95,t)); sal_=sua(TF+.95,TF+1.2,t); e=habla(pista(t,[(0,'panico'),(tp+.18,'asombro'),(TF+.80,'duda'),(TF+1.15,'sonrie')]),t,1.); e={**e,'dt':0} if t<fin[-1] else e
            de=lp3((.42,1.36),(.19,1.79),vi); de=lp3(de,(.50,1.50),sal_); de=(de[0]+.08*math.sin(t*15)*sal_,de[1]); cd=lp3((.42,1.08),(.50,1.40),vi); cd=lp3(cd,(.47,1.18),sal_); iz=lp3((-.42,1.36),(-.36,.80),sua(tp,tp+.35,t)); ci=lp3((-.42,1.08),(-.35,1.05),sua(tp,tp+.35,t)); p=V((0,-.6,z0)); D_=aplasta(frente_(e,t,br=((ci,iz,1-sua(tp,tp+.3,t)),(cd,de,max(1-vi,sal_) if t<tp+.4 else sal_)),yaw=yaw,rueda=3*math.sin(t*2)*v1+(1-cq)*(9*math.sin(t*4.2)+6)),ca); mateo(0,D_,p+V((-2.4*(1-cq)**1.3,0,h)),1.7,so=p.z if h<4 else False)
if __name__=='__main__':
    sal_c,W_,H_,n=sys.argv[1],*map(int,sys.argv[2:5]); corre_main(lambda:Pel((W_,H_,n)),NF,sys.argv)
