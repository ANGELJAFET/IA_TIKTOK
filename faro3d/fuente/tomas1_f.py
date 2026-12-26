"""El cuarto de la luz y la torre."""
from motor_f import *
CX,CY=-1.66,.50   # la cuerda
def cuarto_(luz=.85,barco=None,ey=1.,luna=(-42,26),dos=False,n=300,isla=True,cu=(-1.66,.50)):
    """solo lo que se ve desde arriba: cuarto, mar y noche"""
    O=type('O',(),{})(); noche_f(.6,luna,.9); O.L=cuarto_luz(luz,0.); O.luz=Luz(O.L,luz,True,cu[0],cu[1],dos); O.mar=Mar(TOP.x,TOP.y+30,noche=True,n=n); O.B=barco_grande((0,0,-90),0,ey) if barco else None; area(TOP+V((-1.0,-1.9,2.6)),TOP+V((-1.35,.4,1.0)),70,1.2,'#a9c8ff'); return O
def navega(O,t,x,y,rz,vx,vy,e): O.mar.flota(O.B,x+vx*t,y+vy*t,t,rz,e)
def en_cuerda(O,a,x=-1.14,y=.73,rz=6): en_cuarto(a,O.L,x,y,rz); return a
@toma('F01')
def _(d):
    O=cuarto_(1.,True,5.); a=en_cuerda(O,marina()); K=Cam()
    def an(t):
        u=ss(.7,d-.2,t); navega(O,t,-29.5,61.5,-50,.5,-.62,5.); O.luz.an(.10+.56*u,t); O.mar.an(t); vida(a,t); agarra(a,O.L,CX,1.04-.30*u); a.mano(1,(.35,-.13,.03)); cara(a,(2+3*u,0,-14+8*ss(1.6,2.6,t)),(.75-.5*ss(1.6,2.6,t),.05),(-.1,-.35),(-.25,0,.055)); K.va(t/d,(TOP+V((-1.00,-1.33,1.32)),TOP+V((-0.76,0.92,1.14)),25),(TOP+V((-1.10,-1.08,1.30)),TOP+V((-0.84,0.92,1.12)),27),TOP+V((-1.25,0.67,1.2)),4,t=t,mano=.006)
    return an
@toma('F02')
def _(d):
    O=cuarto_(1.); a=en_cuerda(O,marina()); K=Cam(); area(TOP+V((-2.4,-1.6,1.9)),TOP+V((-1.1,.1,1.2)),24,.8,'#a9c8ff')
    def an(t):
        u=ss(0,d*.8,t); O.luz.an(.62+.38*u,t); O.mar.an(t); vida(a,t+1.1,.2); agarra(a,O.L,CX,.80-.12*u); a.mano(1,(.35,-.13,.03)); cara(a,(3,0,-4+4*u),(.15,.1),(-.25,-.5),(-.35,0,.05)); K.va(t/d,(TOP+V((-0.72,-0.85,1.30)),TOP+V((-1.18,0.57,1.20)),40),(TOP+V((-0.78,-0.65,1.29)),TOP+V((-1.19,0.57,1.21)),42),TOP+V((-1.20,0.41,1.2)),3.4,t=t,mano=.005)
    an.ex=.25; return an
@toma('F04')
def _(d):
    O=cuarto_(1.,True,5.); a=en_cuerda(O,marina()); K=Cam(); area(TOP+V((-2.2,-1.7,2.1)),TOP+V((-1.1,.1,1.2)),46,1.,'#a9c8ff')
    def an(t):
        k=ss(d*.52,d*.52+.8,t); navega(O,t,-34,74,128,-.55,.75,5.); O.luz.an(1.,t); O.mar.an(t); vida(a,t+2.2,.4); agarra(a,O.L,CX,.70); a.mano(1,(.35,-.13,.03)); cara(a,(1+10*k,0,46*(1-k)-4),(.9*(1-k)-.1,.15-.9*k),(.35,-.55),(-.45,0,.052)); K.va(t/d,(TOP+V((-0.82,-1.15,1.36)),TOP+V((-1.12,0.77,1.17)),33),(TOP+V((-0.90,-0.83,1.32)),TOP+V((-1.16,0.77,1.16)),36),TOP+V((-1.20,0.47,1.2)),4,t=t,mano=.006)
    an.ex=.45; return an
@toma('F25')
def _(d):
    O=cuarto_(1.,True,4.4,luna=(24,24),cu=(-1.70,-.78)); b=en_cuarto(simon(),O.L,-1.10,-1.04,180); K=Cam()
    def an(t):
        u=ss(.4,2.2,t); k=ss(d*.58,d*.58+.9,t); so=k*(.5+.5*sn(t*9)); navega(O,t,-6,84,196,-.8,.1,4.4); O.luz.an(.25+.72*u,t); O.mar.an(t); vida(b,t); b.tor.rotation_euler=(R(6*k+1.6*so),0,0); cara(b,(2+5*k,0,-8+4*k),(0,-.5),(.4,-.6),(-.3,0)); bpy.context.view_layer.update(); agarra(b,O.L,-1.70,1.02-.28*u,1,(.15,.5,-.8),-.78); b.mano(-1,V((-.42,-.10,.02)).lerp(V((-.36,-.34,.20)),k),V((-.6,.35,-.7)).lerp(V((-.9,-.1,-.5)),k))
        K.va(t/d,(TOP+V((-1.25,-4.25,1.75)),TOP+V((-1.0,.2,1.30)),38),(TOP+V((-1.40,-3.85,1.72)),TOP+V((-1.08,.2,1.32)),40),TOP+V((-1.28,-.9,1.5)),4,t=t,mano=.006)
    an.ex=.35; return an
@toma('F36')
def _(d):
    O=cuarto_(1.1); b=en_cuarto(simon(),O.L,1.40,.30,-34); area(TOP+V((.2,-1.7,2.0)),TOP+V((1.3,.3,1.4)),38,.9,'#8fe6da'); K=Cam(); h=voz('F36')[0]
    def an(t):
        p=ss(0,.7,t); O.luz.an(0.,t); O.mar.an(t); vida(b,t,.3); b.root.location=(1.38-.02*p,.66-.22*p,.047); b.root.rotation_euler[2]=R(-34); b.pie(-1,(-.12,-.10*sn(p*9)*(1-p),.04*abs(sn(p*9))*(1-p))); b.pie(1,(.12,.10*sn(p*9)*(1-p),.04*abs(cs(p*9))*(1-p))); k=ss(h[0]-.25,h[0]+.15,t); b.mano(-1,V((-.42,-.10,.02)).lerp(V((-.50,-.30,.38)),k),(-.8,.2,-.5)); b.mano(1,(.42,-.12,.02)); cara(b,(-2-4*k,0,-6),(-.3,.1),(-.5,.9)); dice(b,'simon','F36',t,-.3); b.tor.rotation_euler=(R(4+5*k),0,0)
        K.va(t/d,(TOP+V((.62,-1.80,1.55)),TOP+V((1.20,.3,1.42)),34),(TOP+V((.72,-1.55,1.52)),TOP+V((1.24,.3,1.44)),36),TOP+V((1.34,.3,1.5)),4,t=t,mano=.010)
    return an
@toma('F37')
def _(d):
    O=cuarto_(1.1,True,1.); O.B.location=(0,0,-90); a=en_cuerda(O,marina()); K=Cam()
    def an(t):
        O.luz.an(.0,t); O.mar.an(t); vida(a,t+1.,.4); agarra(a,O.L,CX,1.00); a.mano(1,V((.34,-.13,.03)).lerp(V((.12,-.36,.22)),ss(.1,.7,t))); cara(a,(-3,0,38),(.9,.25),(.55,-.7)); dice(a,'marina','F37',t,-.1); K.va(t/d,(TOP+V((-0.40,-1.28,1.30)),TOP+V((-1.18,0.72,1.15)),36),(TOP+V((-0.55,-0.98,1.28)),TOP+V((-1.20,0.72,1.17)),39),TOP+V((-1.10,0.57,1.2)),3.6,t=t,mano=.006)
    return an
def _abu(n,la,lb,ce,lag=False):
    def f(d):
        O=cuarto_(1.1); b=en_cuarto(simon(),O.L,1.30,.17,-28 if lag else -34); area(TOP+V((.30,-1.80,1.95)),TOP+V((1.25,.1,1.5)),75,.8,'#a8e8e0'); K=Cam(); gt=[]
        if lag:
            for s,o,pu in b.ojos: gt.append((s,esfera('Lagr',(s*.125,-.318,.285),(1,1,1),mat('Lagri','#dff6ff',.05,coat=1),b.cab,nu=12,nv=8)))
        def an(t):
            O.luz.an(0.,t); O.mar.an(t); vida(b,t+.8,.5,.9); quieto(b,.40); k=ss(.1,.9,t); cara(b,(2+4*k,0,-10),(-.45,-.15-.35*k),(.35,-1.)); dice(b,'simon',n,t,-.45); b.tor.rotation_euler=(R(2+2*k),0,0)
            for s,o in gt: w=ss(d*.35,d*.98,t); o.location=(s*(.125+.045*w),-.322+.018*w,.300-.055*w); o.scale=tuple(q*(.6+.4*w) for q in(.012,.008,.016))
            K.va(t/d,la,lb,TOP+V((1.08,0.45,1.62)),3.4,t=t,mano=.004)
        return an
    return f
REG['F38']=_abu('F38',(TOP+V((.66,-1.86,1.58)),TOP+V((1.22,.12,1.42)),38),(TOP+V((.70,-1.66,1.58)),TOP+V((1.22,.12,1.45)),40),0)
REG['F39']=_abu('F39',(TOP+V((.62,-1.42,1.64)),TOP+V((1.22,.12,1.52)),46),(TOP+V((.66,-1.30,1.64)),TOP+V((1.22,.12,1.54)),49),0,True)
@toma('F40')
def _(d):
    O=cuarto_(1.15); a=en_cuerda(O,marina()); K=Cam(); s0=voz('F40')[0][1]-1.0
    def an(t):
        k=ss(s0,s0+.9,t); u=.42*(1-ss(s0+.05,d+.8,t)); O.luz.an(u,t,suelta=.05*k if t>s0 else 0); O.mar.an(t); vida(a,t+1.8,.2); 
        if k<=0: agarra(a,O.L,CX,.95)
        else:
            bpy.context.view_layer.update(); iv=a.tor.matrix_world.inverted(); p=iv@(O.L['g'].matrix_world@V((CX,CY,.95)))+V((.074,.012,-.02)); a.mano(-1,p.lerp(V((-.36,-.15,.03)),k)+V((.10,-.02,0))*sn(k*math.pi),(-.12,.5,-.8))
        a.mano(1,(.35,-.13,.03)); cara(a,(2-9*k,0,-8+4*k),(.2,-.5+1.2*k),(-.1+.5*k,-.5),(-.1+.5*k,0,.05)); K.va(t/d,(TOP+V((-0.82,-1.15,1.22)),TOP+V((-1.32,0.67,1.08)),36),(TOP+V((-0.90,-0.95,1.24)),TOP+V((-1.30,0.67,1.14)),38),TOP+V((-1.30,0.47,1.1)),3.8,t=t,mano=.005)
    return an
@toma('F50')
def _(d):
    O=cuarto_(1.25,dos=True); a=en_cuerda(O,marina(),-1.14,.73,0); b=en_cuarto(simon(),O.L,1.15,.93,4); area(TOP+V((1.0,-1.9,2.3)),TOP+V((.8,.9,1.3)),60,1.,'#8fe6da'); [setattr(c,'hide_render',True) for c in O.L['g'].children if c.name.startswith('Post') and c.location[1]<-1.9]; K=Cam()
    def an(t):
        j=lambda f:max(0,sn(t*5.2+f))**2; A,B_=j(0),j(1.7); O.luz.an(.16+.02*(A+B_)+.01*sn(t*38),t,baja=(.05*A,.05*B_)); O.mar.an(t,rem=.6); vida(a,t); vida(b,t+1)
        for g,q,s,f in((a,A,-1,1),(b,B_,1,1.)): g.tor.rotation_euler=(R(-3-5*q),R(s*-4*q),0); g.cad.location[2]=.40+.012*q; [g.pie(z,(z*.13,.02 if z<0 else -.03,0)) for z in(-1,1)]
        agarra(a,O.L,CX,1.02-.07*A); agarra(b,O.L,-CX,1.08-.08*B_,1,(.12,.5,-.8)); a.mano(1,(.35,-.13,.03)); b.mano(-1,(-.42,-.12,.03)); cara(a,(-10,0,4),(.3,.9),(-.5,.8),(-.5,.5,.05)); cara(b,(-8,0,-4),(-.3,.9),(-.5,.9),(-.5,.4,.05)); w=tiembla(t,.55)
        K.va(t/d,(TOP+V((0,-3.35,1.78)),TOP+V((0,.2,1.36)),30),(TOP+V((0,-3.05,1.74)),TOP+V((0,.2,1.38)),31),TOP+V((0,.1,1.4)),5,t=t); K.o.location=V(K.o.location)+w
    return an
# ---------------- la torre por fuera, de día
def de_dia(sem=5.,elev=40,nub=.55,c='#ffe9c8',e=3.9,**k): RL.cielo(elev,222,.13,nub,1.,sem,e,c)
def _pinta(paso):
    def f(d):
        id_,camb=paso; de_dia(*((5.,40,.55) if not camb else (9.,31,.80,'#ffdcae',3.3))); I=Isla(False,.5); a=marina(); K=Cam(); a.root.scale=(.80,)*3 if not camb else (.92,)*3
        b=simon(); cubeta(8.25,-3.2,Z(8.25,-3.2),'#f4ecdb'); br=brocha(b.tor,'#f4ecdb'); br.location=(-.485,-.255,.27); br.rotation_euler=(R(18),R(-14),0)
        if not camb: m=pinta('BarbaJ','#c9c2b6',.95,.05,7,.7); [c.data.materials.__setitem__(0,m) for c in b.cab.children_recursive if c.type=='MESH' and c.data.materials and c.data.materials[0].name.startswith('BarbaS')]
        sigue(a,10.55,-3.35,28); sigue(b,9.05,-2.65,2); habla_b=id_ in('F11','F13'); ex=camb
        def an(t):
            I.mar.an(t); vida(a,t); vida(b,t+1.3); quieto(a); k=ss(.05,.45,t) if habla_b else 0
            b.mano(1,(.40,-.10,.02)); b.mano(-1,(-.46,-.20,.20),(-.8,.3,-.6)); cara(b,(6-4*k,0,24*(1-.0*k)),(.9,-.6),(-.1-.2*k,.3+.3*k),(-.2,0)); habla_b and dice(b,'simon',id_,t,-.25)
            if habla_b: q=ss(voz(id_)[0][1],voz(id_)[0][1]+.5,t); cara(b,(2+6*q,0,24-14*q),(.9-1.3*q,-.6)); cara(a,(-9+13*q,0,-22),(-.9,.7-1.2*q),(.6-.6*q,-.3*q),(.1-.5*q,0,.05))
            else: cara(a,(-9+2*sn(t*2),0,-22),(-.9,.7),(.6,-.1),(.35,.18+.18*abs(sn(t*7)) if t<1.2 else .1,.05))
            z=(.35 if habla_b else 0); K.va(t/d,((11.75-z,-7.3+z,1.92),(9.6,-1.8,1.80),39+z*7),((11.70-z,-7.1+z,1.92),(9.6,-1.8,1.81),40+z*7),(10,-3,1.8),4.5,t=t,mano=.006)
        return an
    return f
for q in('F10','F11','F12','F13'): REG[q]=_pinta((q,q in('F12','F13')))
@toma('F09')
def _(d):
    de_dia(); I=Isla(False,.5); b=simon(); K=Cam(); x,y=9.10,-1.55; sigue(b,x,y,226); br=brocha(b.tor,'#f4ecdb'); cubeta(9.75,-2.15,Z(9.75,-2.15),'#f4ecdb')
    def an(t):
        I.mar.an(t); vida(b,t); w=sn(t*3.0); z=.36+.08*w; b.mano(1,(.26,-.44,z),(.8,.3,-.6)); b.mano(-1,(-.40,-.12,.02)); br.location=(.26,-.50,z+.02); br.rotation_euler=(R(62-8*w),0,0); cara(b,(-5-4*w,0,-3),(.1,.2+.4*w),(.2,.1),(-.1,0)); b.tor.rotation_euler=(R(3),0,R(3*w)); K.va(t/d,((7.2,-5.3,Z(7.2,-5.3)+1.15),(8.55,-1.2,2.75),36),((7.5,-5.1,Z(7.5,-5.1)+1.25),(8.55,-1.2,2.95),37),(9.0,-1.7,2.7),5,t=t,mano=.006)
    return an
# ---------------- barandal, de noche
def baranda(luz=1.25,luna=(60,22),mar_=True,rem=0.,isla=False):
    O=type('O',(),{})(); noche_f(.6,luna,1.); O.L=cuarto_luz(luz,0.); O.luz=Luz(O.L,luz,True); O.mar=Mar(TOP.x+10,TOP.y,noche=True,n=300); area(TOP+V((3.6,-2.6,2.6)),TOP+V((1.4,0,1.2)),150,1.2,'#cfe0ff'); return O
@toma('F46')
def _(d):
    O=baranda(); a=en_cuarto(marina(),O.L,1.42,.02,72); K=Cam()
    def an(t):
        O.luz.an(.12,t); O.mar.an(t); vida(a,t,.2,.6); quieto(a,.35,-.18,.05); k=ss(0,.5,t); cara(a,(9-3*k,0,-14+22*ss(.2,.9,t)*0),(.2,-.5),(.9,-.5)); dice(a,'marina','F46',t,-.5); q=ss(voz('F46')[0][1],d,t); q and a.boc(-.4,.45*q+.05,.045); K.va(t/d,(TOP+V((3.75,-.72,1.34)),TOP+V((1.42,.0,1.17)),42),(TOP+V((3.40,-.66,1.32)),TOP+V((1.42,.0,1.19)),44),TOP+V((1.6,0,1.2)),4,t=t,mano=.010)
    return an
def _abub(id_,camp):
    def f(d):
        O=baranda(); b=en_cuarto(simon(),O.L,1.26,.0,76); K=Cam()
        def an(t):
            O.luz.an(.12,t); O.mar.an(t); vida(b,t,.4,.9); quieto(b,.40,-.14,.03); cara(b,(6,0,6),(.1,-.6),(.3,-.9)); dice(b,'simon',id_,t,-.5); b.tor.rotation_euler=(R(3),0,0); K.va(t/d,camp[0],camp[1],TOP+V((1.55,0,1.6)),4,t=t,mano=.005)
        return an
    return f
REG['F48']=_abub('F48',((TOP+V((3.75,-.85,1.52)),TOP+V((1.26,.0,1.46)),40),(TOP+V((3.45,-.78,1.53)),TOP+V((1.26,.0,1.49)),42)))
REG['F63']=_abub('F63',((TOP+V((3.95,.55,1.50)),TOP+V((1.26,.0,1.48)),38),(TOP+V((3.40,.42,1.52)),TOP+V((1.26,.0,1.52)),42)))
@toma('F52')
def _(d):
    O=cuarto_(1.25); a=en_cuerda(O,marina(),-1.14,.73,4); K=Cam()
    def an(t):
        k=ss(d*.35,d*.35+.8,t); O.luz.an(.18+.01*sn(t*38),t,suelta=0); O.mar.an(t,rem=.0); vida(a,t); bpy.context.view_layer.update(); iv=a.tor.matrix_world.inverted(); p=iv@(O.L['g'].matrix_world@V((CX,CY,1.02)))+V((.074,.012,-.02)); a.mano(-1,p.lerp(V((-.36,-.15,.03)),k)+V((.10,-.02,0))*sn(k*math.pi),(-.12,.5,-.8)); a.mano(1,(.35,-.13,.03)); q=ss(d*.62,d*.62+.35,t); a.parp(max(q,0)); cara(a,(-8+8*k,0,6),(.2,.8-.8*k),(-.2+.5*k,.5-1.*k),(-.4+.6*k,0,.05)); K.va(t/d,(TOP+V((-0.65,-1.23,1.24)),TOP+V((-1.26,0.67,1.12)),36),(TOP+V((-0.82,-0.88,1.24)),TOP+V((-1.22,0.67,1.16)),40),TOP+V((-1.20,0.47,1.2)),3.6,t=t); K.o.location=V(K.o.location)+tiembla(t,.35)
    return an
@toma('F53')
def _(d):
    O=baranda(1.1,(128,17)); a=en_cuarto(marina(),O.L,1.36,-.40,-92); K=Cam(); area(TOP+V((-.4,-2.6,2.4)),TOP+V((1.3,-.3,1.1)),120,1.,'#d4e2ff')
    a.root.location=(1.42,-.20,.047); a.root.rotation_euler[2]=R(-62)
    def an(t):
        O.luz.an(.12+.008*sn(t*38)*(1-ss(1,3,t)),t); O.mar.an(t); tararea(a,t); quieto(a,.35,-.16,.03); K.va(t/d,(TOP+V((-.35,-1.62,1.30)),TOP+V((1.34,-.12,1.13)),36),(TOP+V((-.05,-1.48,1.28)),TOP+V((1.36,-.12,1.15)),41),TOP+V((1.35,-.25,1.2)),3.6,t=t,mano=.004); K.o.location=V(K.o.location)+tiembla(t,.30*(1-ss(1.2,3.4,t)))
    an.ex=.2; return an
