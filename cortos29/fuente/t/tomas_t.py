"""Yo ya salté de este tren. python tomas_t.py carpeta ancho alto muestras a b paso | f1,f2,..."""
import sys,os; A_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[A_,A_+'/../com',A_+'/com']
from tiempos_p import *; import tiempos_p as Q; from mundo_t import *; from poses import *; import poses as PO
FPS=24; YS=6.35; NOCHE='#c3d0ee'; TIB='#fff0d8'; ROJ='#ffab9c'
def st(media=False,lodo=0.,mochila=True): ST['media'],ST['lodo'],ST['mochila']=media,lodo,mochila
def sentado(e,t,cruza=0.,yaw=0.,br=None,cab=(0,0),rueda=0.,balan=0.):
    """en la banca, de frente. cruza 0..1 pone un pie sobre el otro"""
    H=(0,.60); k=cruza; b=.03*math.sin(t*6)*balan
    pi=((-.13+.20*k,.0+.10*k+b),(.13-.10*k,.0)); ro=((-.15+.05*k,.52+.04*k),(.15,.52)); br=br or (((-.31,.80),(-.17,.60),0),((.31,.80),(.17,.60),0))
    return frente_(e,t,H,(0,1.05),pi,ro,br,yaw,rueda,piernas_encima=True,mochila=False,cab=cab,ma=-1)
def en_piso(e,t,yaw=0,mira=0.,mano=0.):
    """sentado en el piso, piernas hacia la cámara; el pie en calcetín (derecha de la pantalla) queda de frente"""
    H=(0,.12); C=(0,.56-.03*mira); return frente_(e,t,H,C,((-.30,-.02),(.27+.02*math.sin(t*5)*(1-mira),.02)),((-.27,.38),(.30,.40)),(((-.36,.30),(-.42,.05),0),((.38-.02*mano,.40),(.42-.10*mano,.10+.18*mano),.5*mano)),yaw,0,.4*mira,(1.25,1.45),piernas_encima=True,mochila=True,cab=(0,-.03*mira),ma=1)
def tirado(e,t,k):
    """de panza en el lodo mirando a la cámara; k 0..1 levanta la cara"""
    d=Dib(); y=.02+.33*k; ST['media']=False
    d.f(blob([(-.30,.0),(-.27,.26+.05*k),(0,.36+.08*k),(.27,.26+.05*k),(.30,.0)]),MOCH,som=MOCHs)
    d.f(blob([(-.36,-.02),(-.33,.14+.05*k),(-.16,.24+.10*k),(.16,.24+.10*k),(.33,.14+.05*k),(.36,-.02)]),ROJO,som=ROJOs); manchas(d,[(-.25,.08),(.22,.10),(.02,.16)],box(-.33,0,.33,.22),[.08,.07,.09])
    d.mete(cara_(e,0,t).mueve(lambda g:A.translate(A.rotate(g,3*math.sin(t*2),origin=(0,0)),0,.27+y)))
    for q in(-1,1): d.f(tubo([(q*.33,.10),(q*.50,.10+.10*k),(q*.42,.02)],.075,.060),ROJO,som=ROJOs); G2.mano(d,(q*.42,.01),90-q*-10,True,.9,1.1)
    return d.mueve(lambda g:g.intersection(box(-2,-.02,2,3)))
def salpica(k,t,n=22,r=1.):
    """gotas de lodo que saltan; k segundos desde el golpe"""
    d=Dib(); g=np.random.default_rng(4)
    for i in range(n):
        a=math.radians(g.uniform(15,165)); v=g.uniform(1.6,4.2)*r; x=.1*math.cos(a)+v*math.cos(a)*k*.8; y=.05+v*math.sin(a)*k-4.9*k*k*1.3; s=g.uniform(.018,.05)*r
        if y>-.02: d.f(elip(x,y,s*.8,s*1.15,math.degrees(math.atan2(v*math.sin(a)-12.7*k,v*math.cos(a)))-90),LO,.012)
    return d if d.it else None
class Pel:
    def __init__(s):
        s.w=w=Mundo(); s.z=Plano3(w.mp2); s.x=Plano3(w.mp)
    def cuadro(s,f):
        t=f/FPS; w=s.w; w.ll.o.hide_render=True; i,n,a,z=toma(t); u=t-a; k=u/(z-a); m,l=w.mu; v=w.v; cam=w.cam; v.faro.scale=(1,1,1); v.si.rotation_euler=(0,0,0); [q.fuera() for q in(m,l,s.z,s.x)]; [setattr(q,'hide_render',True) for q in w.som]
        w.ver(*(('monte',) if n=='monte' else ('vagon','afuera'))); v.g.location=(0,0,0); v.g.rotation_euler=(0,0,0); v.postes(); v.abre(0); v.pal.rotation_euler=(R(-18),0,0); v.fl.data.energy=1500; v.faro.hide_render=False; w.luna.energy=2.0
        ph=t*2.0; vel=4.8; Y=lambda y0,v_=vel: setattr(w.t.location,'y',-(y0+v_*t)); tem=ruido(t,3)*.018; oscuro=t>=Q.APAGA; 
        def luz(b,rojo=0.,amb=1.): v.luces(b,rojo); ambiente(amb,INT)
        def cam_(c,al,lens,roll=0,tr=1.): apunta(cam,V(c)+tem*tr,V(al)+tem*tr*.6,lens,roll)
        def som(j,p,rx=.32,ry=.24): w.sombra(j,V(p)+V((0,0,.02)),rx,ry)
        par=1+.05*noise.noise(V((t*9,0,0)))
        if oscuro and n not in('oigo','ventana','salta','terco'): luz(0,1.0+.25*math.sin(t*9),.42)
        else: luz(par)
        os_=oscuro and n not in('ventana','salta','terco'); tinte(w.mp,ROJ if os_ else TIB,.86 if os_ else 1.); tinte(w.mp2,NOCHE,.90); lod=lambda: st(True,1.)
        def corredor(P,y,x=2.75,e=None,g=1.,eje=(0,1,0),fase=0.):
            """el Mateo del lodo corriendo afuera, a la par del tren"""
            lod(); P.pon(corre(ph+fase,e or EX['grito'],t,24,grita=g),(x,y,alt(x,20)+.02),cam,eje=eje); som(1,(x,y,alt(x,20)),.24,.36); st()
        if n=='gancho':      # por la ventana: él mismo, lleno de lodo, corre y grita
            Y(4); v.postes(False,True); q=sal(k*1.2); cam_(lp((-.02,YS-.05,1.84),(.50,YS-.10,1.74),q),lp((2.6,YS-.12,.62),(2.7,YS-.12,.70),q),24,-2+3*k); e={**EX['grito'],'mh':.10+.03*math.sin(t*13)}; corredor(l,YS-.10+.10*math.sin(t*2.2),e=pista(t,[(0,'grito'),(a+1.25,'panico'),(a+1.9,'grito')]),x=2.70)
        elif n=='soyyo':     # la misma cara: el limpio adentro, el del lodo afuera
            Y(4); v.postes(False,True); q=sal(u/.7); cam_(lp((-1.18,YS,1.50),(-.98,YS,1.47),q),(1.2,YS,1.33),25,2); corredor(l,YS-.78,x=2.35,e=pista(t,[(0,'grito'),(a+.30,'panico')])); st(); e=pista(t,[(0,'duda'),(a+.30,'asombro'),(a+.62,'helado')],.13); m.pon(frente_(e,t,yaw=.75-.75*sua(a+.40,a+.54,t)),(.42,YS+.27,0),cam)
        elif n=='presenta':  # saluda; atrás, el otro sigue gritando
            Y(4); RA=W('mundo',1); e=pista(t,[(0,'helado'),(a+.06,'galan'),(RA-.05,'sonrie')],.13); e=habla(e,t,.85); g1=sua(a+.04,a+.24,t); g2=sua(RA-.14,RA+.10,t); mx=lp((.10,.98,0),(.50,1.30,0),g2); mx=lp((.36,.80,0),mx,g1); co=lp((.33,1.05,0),(.36,1.03,0),g1); cam_((-.42-.10*k,1.75+.25*k,1.50),(.12,4.0,1.22),26,-2+3*k); corredor(l,5.0,x=2.35,eje=(.35,.94,0)); st(); m.pon(frente_(e,t,br=(((-.33,1.05),(-.36,.80),0),((co.x,co.y),(mx.x,mx.y),g2)),yaw=-.10+.25*g2,rueda=3*g1*(1-g2)-3*g2,cab=(0,.006*math.sin(t*7))),(-.05,4.05,0),cam); som(0,(-.05,4.05,0),.28,.20)
        elif n=='monte':     # desde arriba, la vía le da la vuelta al monte
            w.pontren(-2.35+1.15*k); w.luna.energy=2.6; g=sal(k); cam_((600-10+6*g,-50+3*g,36-1.5*g),(600,0,9.0),22.5,-2*k,0)
        elif n=='pies':      # detalle: un pie en calcetín
            Y(4); cam_((4.55,YS-.45,.30),(2.7,YS+.06,.30),50,-3+4*k,1.2); corredor(l,YS,x=2.70); q=(ph*2)%1
        elif n in('sienta','luz','terco'):
            v.postes(False,True); yy=YS; ter=n=='terco'; Y(4 if not ter else -60)
            if n=='sienta': cr=sua(a+.95,a+1.30,t); e=pista(t,[(0,'duda'),(a+.75,'galan')]); cam_(lp((-1.22,yy+.10,1.12),(-1.05,yy+.05,1.10),k),(.9,yy,.92),21.5,-2)
            elif n=='luz': cr=1-sua(Q.APAGA+.06,Q.APAGA+.22,t); e=pista(t,[(0,'galan'),(Q.APAGA+.05,'susto'),(Q.APAGA+.40,'reojo')]); cam_((-1.05,yy+.05,1.10),(.9,yy,.92),21.5+3*sal(k),-2+4*k)
            else: cr=sua(a+.55,a+.90,t); e=pista(t,[(0,'duda'),(a+.45,'galan'),(z-1.1,'sonrie')]); cam_(lp((-1.22,yy+.10,1.12),(-1.0,yy+.05,1.12),sal(k)),(.9,yy,.92),21.5,-2)
            if n=='luz' and not oscuro: fl=1 if t<Q.APAGA-.42 else (.15 if math.sin(t*61)>0 else .9); luz(fl,0,.45+.55*fl); tinte(w.mp,TIB,.55+.45*fl)
            sie=1. if n!='terco' else sua(a+.10,a+.42,t); 
            if n=='sienta': sie=sua(a+.42,a+.76,t)
            ec=pista(t,[(0,'grito'),(a+.9,'esfuerzo'),(a+1.5,'grito')]) if not ter else pista(t,[(0,'grito'),(a+.8,'helado')]); corredor(l,yy-.74,x=2.30,e=ec,g=1. if not ter else 1-sua(a+.7,a+.95,t)); st(); bm=(((-.40,.92),(-.20,.70),0),((.40,.92),(.20,.70),0)) if cr<.5 else None
            if sie<.03: D_=frente_(e,t,mochila=False)
            else:
                hy=.82+(.60-.82)*sie; D_=sentado(e,t,cr,yaw=.0,balan=cr) if sie>.97 else frente_(e,t,(0,hy),(0,hy+.46),((-.13,0),(.13,0)),((-.15,.42+.10*sie),(.15,.42+.10*sie)),(((-.36,hy+.22),(-.26,hy),0),((.36,hy+.22),(.26,hy),0)),piernas_encima=sie>.3,mochila=False)
            m.pon(D_,(.76,yy+.26,0),cam); som(0,(.62,yy+.26,0),.24,.30)
        elif n=='corre':     # por el pasillo, hacia la cámara, a lo largo del vagón
            Y(4); y=2.4+4.9*u; cam_((.10,9.3-.2*k,1.42),(0,y,1.05),25,4*math.sin(t*3)); st(); m.pon(G2.frente2(ph*1.15,pista(t,[(0,'panico')]),t,.12*math.sin(t*6),.25,.2,3*math.sin(ph*6.28)),(0,min(y,8.0),0),cam); som(0,(0,min(y,8.0),0),.30,.24)
        elif n=='cabina':    # la silla vacía, la gorra y la palanca que se mueve sola
            Y(4,9); q=sua(.18,.75,u); v.pal.rotation_euler=(R(-22+52*q+3*math.sin(t*25)),0,0); v.si.rotation_euler=(0,0,R(8+172*sua(.05,.85,u)+10*math.sin(max(0,u-.8)*9)*math.exp(-max(0,u-.8)*4)*(u>.8))); [setattr(o,'rotation_euler',(R(-25),0,0)) for o in v.ag]; [o.rotation_euler.rotate_axis('Y',math.sin(t*19+j)*.9) for j,o in enumerate(v.ag)]; cam_(lp((.42,10.72,1.58),(.30,11.02,1.50),sal(k)),(-.14,12.45,.98),23,4-5*k); m.fuera()
        elif n=='puente':    # por el vidrio: la vía se corta
            d=34.5-14*u; w.t.location.y=-(YB-L_T-d); cam_((.34,12.20,1.52),(.10,16,1.12-.16*k),lp((21,0,0),(26,0,0),sua(.4,1.0,k)).x,2*math.sin(t*4),2.); v.fl.data.energy=9000; m.fuera()
        elif n=='puerta':    # la puerta se cierra sobre la punta del zapato
            Y(-20,9); c=1-.86*sua(Q.CIERRA-.13,Q.CIERRA,t); v.abre(c); ch=math.exp(-max(0,t-Q.CIERRA)*7)*(t>=Q.CIERRA); q=sua(a,Q.CIERRA-.10,t); cam_(lp((3.55,9.45,1.28),(2.95,9.75,1.02),sal(k)),lp((1.2,10.7,1.0),(1.30,10.92,.66),sua(Q.CIERRA-.05,Q.CIERRA+.5,t)),25,3-3*k,2+14*ch); st(); s.jalon(cam,m,t,-1.0+1.0*q,pista(t,[(0,'panico'),(Q.CIERRA,'grito'),(Q.CIERRA+.35,'esfuerzo')]),0,corre_=q<1)
        elif n=='jala':      # desde adentro: jala la pierna
            Y(-20,9); v.abre(.14); v.postes(False,False); fz=.5+.5*math.sin((t-a)*11); cam_(lp((-.62,8.15,1.05),(-.45,8.45,.98),k),(.42,10.98,.74),25,-3+3*k,1+fz); s.jalon(cam,m,t,0,pista(t,[(0,'esfuerzo'),(W('jalo',7,1)-.05,'grito'),(W('jalo',7,1)+.3,'esfuerzo')]),fz)
        elif n=='zafa':      # sale el pie en calcetín y el zapato se queda
            Y(-20,9); v.abre(.14); v.postes(False,False); q=sal(u/.34); st(); ST['media']=True; ST['lodo']=0; cam_(lp((-.45,8.45,.98),(.0,8.10,.98),sal(u/.5)),lp((.42,10.98,.74),(.30,10.98,.58),sal(u/.5)),25,2); caeN=sua(.10,.40,u); H=(.10-.42*q,.62-.46*caeN); D_=lado_(pista(t,[(0,'grito'),(a+.38,'susto'),(a+.8,'asombro')],.12),t,H,-24-14*caeN+22*sua(.5,.8,u),[(.30-.14*q,.0),(.92-.40*q,.52-.10*caeN)],[(-140-30*caeN,-120+10*caeN),(20-60*q,60-90*q)],.8,8,.50,.1,(.5,1),(0,38+20*q),mochila=True); m.pon(D_,(.12,10.98,0),cam,eje=(1,0,0)); st(); s.x.pon(zapato_solo(Q.GZ),(Q.XZ,10.985,Q.ZZ),cam,eje=(1,0,0)); st()
        elif n in('pie','yasoy'):
            Y(-20,9); v.abre(.14); st(True,0); e=pista(t,[(0,'asombro'),(a+.25,'duda')]) if n=='pie' else pista(t,[(0,'duda'),(a+.05,'susto'),(W('ya',8)-.05,'helado')],.16); e=habla(e,t,.8) if n=='yasoy' else e
            if n=='pie': e={**e,'my':-1.1,'mx':.9}; cam_(lp((.10,8.72,1.30),(.14,8.95,1.22),k),(.10,10.4,.34),25,3); m.pon(en_piso(e,t,.12,1.,1.),(0,10.35,.10),cam); som(0,(0,10.35,.01),.5,.4)
            else: up=sua(.05,.75,u); e={**e,'my':-1.1*(1-up),'mx':.9*(1-up)}; cam_(lp((.08,9.35,1.05),(.02,9.62,.98),sal(k)),(.0,10.4,.93),29,-3*k); m.pon(en_piso(e,t,.12*(1-up),1-up,1-up),(0,10.35,.10),cam)
        elif n=='salto':     # sale por la puerta y vuela a la orilla
            Y(-20,9); v.abre(min(1.,.14+u/.10)); q=max(0,(u-.16)/(z-a-.16)); x=lp((.55,0,0),(3.35,0,0),q).x; h=.02+1.55*q-2.05*q*q; cam_(lp((3.0,13.9,1.0),(3.5,13.6,.95),k),lp((1.6,10.5,1.05),(3.0,10.5,.62),q),21.5,-3+5*k,2); st(True,0); m.pon(vuela_(q,pista(t,[(0,'grito'),(a+.55,'panico')]),t),(x,10.55,h),cam,eje=(1,0,0)); tinte(w.mp,NOCHE,.95)
        elif n=='lodo':      # cara al lodo
            w.t.location.y=0; G_=.05; y0=60.; v.g.location.y=62+9*u; tinte(w.mp,NOCHE,.95); st(True,1); kk=sua(.34,.95,u); e=pista(t,[(0,'grito'),(a+.40,'alivio'),(a+.75,'reojo')]); cam_(lp((3.1,y0+1.75,.62),(3.1,y0+1.45,.60),sal(k)),(3.1,y0,.40),24,2-2*k,1+8*math.exp(-u*7)); m.pon(tirado(e,t,kk*.9+.10*(1-math.exp(-u*9))),(3.1,y0,alt(3.1,y0)+.0),cam); st(); D_=salpica(u,t); D_ and s.z.pon(D_,(3.1,y0+.25,alt(3.1,y0)),cam)
            luz(0,1,.42)
        elif n=='cae':       # el tren vacío se va al barranco
            w.t.location.y=0; s.cayendo(u); cam_(lp((3.4,YB-8.5,2.4),(3.0,YB-4.2,3.0),sua(0,1.5,u)),lp((.1,YB+4,.2),(.1,YB+7,-3.6),sua(.3,1.5,u)),21,0,1); st(); luz(.35 if u<1.3 and math.sin(t*40)>-.4 else .05,1.6,.42)
        elif n=='oigo':      # se levanta; una luz atrás
            w.t.location.y=0; y0=84.; v.g.location.y=y0-62+13*u; v.fl.data.energy=30000*sua(0,.5,u); tinte(w.mp,NOCHE,.95); st(True,1); q=sua(.45,.75,u); e=pista(t,[(0,'alivio'),(a+.35,'duda'),(a+.80,'susto')]); v.faro.scale=(1.6,)*3; cam_(lp((2.35,y0+2.7,1.50),(2.25,y0+2.4,1.42),k),(2.62,y0,1.10),24,2-3*k); m.pon(frente_(e,t,yaw=-.75*q,br=(((-.33,1.05),(-.36,.80),0),((.33,1.05),(.36,.80),0)),ma=1),(3.05,y0,alt(3.05,y0)+.02),cam); som(0,(3.05,y0,alt(3.05,y0))); st()
        elif n=='ventana':   # pasa la ventana iluminada, y adentro va él, limpio
            Y(-60,7); v.postes(False,False); q=sal(u/.55); yc=lp((YS+3.0,0,0),(YS,0,0),q).x; cam_((3.30-.45*k,yc,1.52),(1.0,yc-.05,1.34),25,-2+2*k); st(); m.pon(frente_(pista(t,[(0,'duda'),(a+.75,'asombro')]),t,yaw=.05),(.55,YS,0),cam)
        elif n=='salta':     # la primera imagen, ahora desde afuera
            Y(-60); v.postes(False,False); cam_(lp((5.30,YS+.55,1.05),(4.75,YS+.35,1.05),sal(k)),(2.2,YS-.05,.88),24,3-3*k,2); st(); m.pon(frente_(EX['asombro'],t,yaw=.05),(.55,YS+.02,0),cam); corredor(l,YS-.62,x=2.85,e={**EX['grito'],'mh':.12}); tinte(w.mp2,NOCHE,1.)
        if n in('gancho','soyyo','sienta','luz','terco','presenta'): w.ll.pon(t,(1.55,YS-2.6,-.4),(4.2,YS+2.6,2.9),cam)
    def cayendo(s,u):
        """avanza, se asoma, cabecea y cae; el piso del vagón nunca atraviesa la orilla"""
        v=s.w.v; L=v.L; y=YB-9.0+14*u; c=y+L/2-YB          # centro respecto de la orilla
        if c<=0: v.g.location=(0,y,0); v.g.rotation_euler=(0,0,0); return
        tt=c/14; th=min(1.38,1.7*tt*tt+.40*tt); dy=min(L/2,5.0*tt+2.5*tt*tt); off=.5*9.8*max(0,tt-.62)**2+2*max(0,tt-.62)  # gira sobre la orilla y resbala
        P=V((0,YB,VZ+.20)); loc=V((0,-(L/2-dy),1.05-.20)); Mx=Matrix.Rotation(-th,3,'X'); o=P+Mx@loc-V((0,-1.2*max(0,tt-.62),off)); v.g.location=o; v.g.rotation_euler=(-th,0,0)
    def jalon(s,cam,m,t,av,e,fz,corre_=False):
        """de lado en la puerta: el zapato derecho queda prensado en la punta"""
        st()
        if corre_: m.pon(corre(t*2.3,e,t,18),(-.05+av*.9-.10,10.98,0),cam,eje=(1,0,0)); return
        H=(.42-.10*fz,.64); D_=lado_(e,t,H,-20-10*fz,[(.18,.0),(Q.XZ-.12,Q.ZZ-.02)],[(0,0),(0,0)],.8,6+4*math.sin(t*23)*fz,.50,.2,(0,0),(0,Q.GZ),manos=[(H[0]+.36,.62),(H[0]+.30,.66),-1],mochila=True); m.pon(D_,(.12,10.98,0),cam,eje=(1,0,0))
L_T=13.
INT=['Verde','Crema','Raso','Caoba','Laton','Piso','Asiento','Caratula','Negro','Perilla','Azul']
Q.APAGA=W('va',4)+.12; Q.CIERRA=W('cierra',6)-.02; Q.XZ=1.30; Q.ZZ=.36; Q.GZ=0
if __name__=='__main__': corre_main(Pel,NF,sys.argv)
