"""Tomas 27 a 64: detrás del cielo, la carta, la última puerta y afuera."""
from base3 import *
from tomas_a import pinta_cielo,brochazos,brocha,andamio,cubeta,trepa,lunota,pintor,pinta_con
def anillo(x,y,luz='#ffd9a0',e=60):
    z=zt(x,y); la=mat('Laton2','#c98f3f',.35,metal=.85); toro('An',(x,y,z+.06),1.2,.12,la,None,nu=56,nv=12); malla('AnH',[(x,y,z+.03)]+[(x+1.15*cs(tau*i/40),y+1.15*sn(tau*i/40),z+.03) for i in range(40)],[(0,1+i,1+(i+1)%40) for i in range(40)],mat('AnL','#6f7fd6',1,em=.9)); punto((x,y,z+.5),e,luz,.5); g=luna((x-1.25,y+.4,z+1.25),1.16,(0,R(0),R(75)),.33); return z
CAN=[(-5,-6.5),(5.5,-7),(8.8,-1.5),(-9,-2.5),(5.5,8.5),(-3,9.5),(9.6,5),(1.2,10.2)]
def atico(letras=False,maq=True,cand=CAN,**k):
    tras(letras,**k); M=maquinas() if maq else []; C=[candil(None,(x,y,zt(x,y)),1.3,luz=60,gas=.18+.2*(i%2)) for i,(x,y) in enumerate(cand)]
    def an(t):
        for o,v in M: o.rotation_euler[1]=t*v
        for i,(g,f,l,ga) in enumerate(C): a=1+.12*sn(t*17+i*2)+.08*sn(t*29+i); f.scale=(1,1,a); l.data.energy=60*a
    return an
@toma('T27')
def _(d):
    A=atico(); X,Y=-1.0,-9.2; z=anillo(X,Y); K=Cam(); l=lia(); dm=Domingo(); dm.root.scale=(1.05,)*3; tambor(None,(-7.2,2.4,zt(-7,2.4)),1.5); farol_sol(None,(-9.8,8,zt(-9.8,8)+2.2),1.9); sabana(None,(-9.8,8,zt(-9.8,8)+2.2),1.95,2.2); caja_peces(None,(6.8,2.2,zt(6.8,2.2)),rot=(0,0,R(-25)),e=1.5)
    def an(t):
        A(t); u=ss(0,.7,t); l.root.location=(X+.1,Y+.1,z-1.0+1.0*u+.02); l.root.rotation_euler[2]=R(180-20*sn(t*1.2)); vida(l,t); l.mano(-1,V((-.42,-.22,.02)).lerp(V((-.30,-.08,.05)),u)); l.mano(1,V((.42,-.22,.02)).lerp(V((.30,-.08,.05)),u)); l.cab.rotation_euler=(R(-12-8*u),0,R(14*sn(t*1.5))); v=ss(.55,1.0,t); dm.root.location=(X+.72+.98*v,Y+.05+.35*v,z+.08-1.0*(1-v)+.95*sn(math.pi*v)); dm.root.rotation_euler[2]=R(170); palas(dm,70*sn(math.pi*v)); gvida(dm,t); dm.cab.rotation_euler=(R(-15),0,R(-16*sn(t*1.8))); K.va(t/d,((X+1.2,Y-4.2,z+1.3),(X+.3,3,1.7),25),((X+1.7,Y-5.6,z+3.5),(X+.7,3,2.7),23),(X,Y+1,z+1),6,t=t,mano=.01)
    an.ex=.45; return an
@toma('T28')
def _(d):
    A=atico(); K=Cam(); dm=Domingo(); dm.root.scale=(1.35,)*3; x,y=3.2-.42,9.4; punto((4.2,8.2,4.2),110,'#ffcf98',.5); so=pinta('Soga','#d8b06a',.9); l=lia(); l.root.location=(5.9,9.4,zt(5.9,9.4)); bl('Col',(0,0,-50),(1.45,.6,.06),madera(),None,.02); c=[o for o in D.objects if o.name.startswith('Col') and o.type=='MESH' and o.location.z<-40][0]
    cu=[tubo('Cz',[(0,0,0),(0,0,6)],.03,so,None,nu=6) for _ in(0,1)]
    def an(t):
        A(t); z=1.6+1.5*t; dm.root.location=(x,y-1.3,z); dm.root.rotation_euler[2]=R(20*sn(t*2)); c.location=(x,y-1.3,z-.03); c.rotation_euler=(0,R(4*sn(t*3)),0)
        for i,o in enumerate(cu): o.location=(x+(-.62 if i else .62),y-1.3,z)
        gvida(dm,t); dm.cab.rotation_euler=(R(-6),0,R(20*sn(t*2.4))); palas(dm,14+14*abs(sn(t*9))); dm.mira(0,.7); l.root.rotation_euler[2]=R(-60); K.va(t/d,((x+1.3,y-6.0,2.0),(x+.5,y+1,3.0),31),((x+.6,y-5.4,3.1),(x+.35,y+1,4.2),31),(x,y-.9,z+.5),4,t=t,mano=.01)
    an.ex=.35; return an
@toma('T29')
def _(d):
    A=atico(maq=False); K=Cam(); X,Y=-6.5,1.0; z=zt(X,Y); g,cu=tambor(None,(X,Y,z),1.45); H=z+1.45*1.21; dm=Domingo(); dm.root.scale=(1.2,)*3; l=lia(); l.root.location=(X+1.95,Y-.5,z); l.root.rotation_euler[2]=R(-62); tg=voz('T29')[0][1]-.02; P_=polvo((X,Y,H+.02),60,(tg,),esp=.55,cae=3.2,c='#efdcb4',r0=(.012,.03)); fl=punto((X-1,Y-3,H+2.5),0,'#cfe0ff',.4); ry=mat('RayoE','#fff2b0',.5,em=14); rz=poly('Ry',[(0,1.2),(.42,1.2),(.18,.55),(.46,.55),(-.22,-.9),(.02,.1),(-.26,.1)],.05,ry,None,(X-1.0,Y+1.2,-60),b=.01)
    punto((X+1.0,Y-2.4,H+1.0),80,'#ffcf98',.5); tz=vac('Trap',(X+.05,Y+.28,H+6)); bl('TrT',(0,0,-4.14),(1.72,.18,.05),madera(),tz,.015); [tubo('TrC',[(q,0,-4.12),(q,0,3)],.018,mat('Hilo','#c9a46a',.8),tz,nu=7) for q in(-.80,.80)]
    def an(t):
        tz.rotation_euler=((lambda k:R(13*(sn(k*6) if k<.262 else cs((k-.262)*2.2))))(t-tg+.75) if t>tg-.75 else 0,0,0); A(t); u=min(1,max(0,(t-(tg-.75))/.75)); dm.root.location=(X+.05,Y+.28-.38*ss(0,.45,u),H+1.96*(1-u*u)+.42*sn(math.pi*min(1,u*2.4))); q=t-tg; b=golpes(t,(tg,),9,5); cu.scale=(1,1,1); cu.location[2]=1.16-.05*b; g.scale=(1.45*(1+.03*b),1.45*(1+.03*b),1.45*(1-.05*b)); 
        if q>0: dm.root.location[2]=H+.42*abs(sn(q*7))*math.exp(-q*2.5)
        dm.root.rotation_euler[2]=R(-18); palas(dm,75*(1-ss(tg,tg+.25,t))+20*abs(b)); gvida(dm,t); dm.cu.scale=(1+.10*abs(b),1+.10*abs(b),1-.14*abs(b)); fl.data.energy=2200*max(0,1-q*6) if q>=0 else 0; rz.location[2]=H+1.6 if 0<=q<.16 else -60; P_(t); vida(l,t); a=ss(tg-.35,tg-.05,t)
        for s in(-1,1): l.mano(s,V((s*.30,-.10,.10)).lerp(V((s*.47,-.36,.72)),a),(s,.2,.1))
        l.parp(.9*a if t<tg+.35 else .1); l.cab.rotation_euler=(R(4*a),0,0); l.boc(.6,.0 if t<tg else .8,.06); sh=.05*b; K.va(t/d,((X+.75,Y-5.7,z+1.9),(X+.72,Y,z+1.75),32),((X+.70,Y-5.2,z+1.8),(X+.72,Y+sh,z+1.75+sh),32),(X+.3,Y-.3,H),5,t=t,mano=.01)
    an.ex=.4; return an
@toma('T30')
def _(d):
    A=atico(maq=False); K=Cam(); X,Y=6.0,-1.0; z=zt(X,Y); g,P=caja_peces(None,(X,Y,z),e=1.35,rot=(0,0,R(8))); l=lia(); l.root.location=(X-.25,Y+1.15,z); dm=Domingo(); dm.root.location=(X+1.85,Y-.30,z); dm.root.scale=(1.1,)*3; dm.root.rotation_euler[2]=R(-40); punto((X-1.6,Y-2.4,z+2.4),85,'#ffd6a0',.5); b0=[(tuple(p.location),tuple(p.rotation_euler)) for p in P]; T_=voz('T30')[0][1]-.1; pj=P[0]; pj.parent=None; pj.scale=(1.35,)*3
    def an(t):
        A(t); vida(l,t); l.cab.rotation_euler=(R(12),R(6),R(-6)); l.mira(.1,-.6); l.cejas(.9,-.3); l.boc(.7,.5,.06); l.mano(-1,(-.42,-.50,.62)); l.mano(1,(.42,-.50,.62))
        for i,p in enumerate(P[1:]): q=b0[i+1]; p.rotation_euler=(q[1][0]+R(10*sn(t*13+i*1.7)),q[1][1]+R(13*sn(t*16+i*2.3)),q[1][2]); p.location=(q[0][0],q[0][1],q[0][2]+.03*abs(sn(t*9+i)))
        u=(t-T_+.35)/.80; u=min(1,max(0,u)); pj.location=(X+.2+1.12*u,Y-.35-.35*u,z+.98+2.0*u*(1-u)*1.2-.84*u); pj.rotation_euler=(R(80*u*u),R(-60+60*u),R(10-40*u)); gvida(dm,t); k=ss(T_+.32,T_+.42,t); dm.cab.rotation_euler=(R(-28*pul(t,T_-.2,T_+.35,.15)),0,R(-18+20*k)); palas(dm,50*k*abs(sn(t*22))); dm.mira(-.4,.8*(1-k)); K.va(t/d,((X-.4,Y-5.4,z+1.35),(X+.28,Y,z+1.0),34),((X-.1,Y-4.6,z+1.25),(X+.30,Y,z+1.0),34),(X,Y-.5,z+.6),5,t=t,mano=.01)
    an.ex=.4; return an
def cuarto_sol():
    A=atico(maq=False); X,Y=-3.0,3.0; z=zt(X,Y)+2.25; g,em=farol_sol(None,(X,Y,z),1.8); [D.objects.remove(o) for o in list(D.objects) if o.name.startswith('Rayi')]; return A,X,Y,z,g,em
@toma('T31')
def _(d):
    A,X,Y,z,g,em=cuarto_sol(); K=Cam(); o=sabana(None,(X,Y,z),1.86,2.2); m=o.data; b=np.array([tuple(v.co) for v in m.vertices]); b[:,2]=b[:,2]; l=lia(); l.root.location=(X+1.20,Y-2.95,z-2.25); l.root.rotation_euler[2]=R(150); emi(em,2.0); lz=punto((X+.1,Y-2.35,z-.3),0,'#ffc45a',.5); an_=np.arctan2(b[:,1],b[:,0]); fr=np.clip(1-np.abs(((an_+math.pi/2-.12+math.pi)%(2*math.pi))-math.pi)/1.05,0,1)**.8
    def an(t):
        A(t); u=ss(.15,1.0,t); q=b.copy(); lo=np.clip((1.45-q[:,2])/3.4,0,1); q[:,2]+=u*fr*lo*3.3; q[:,1]-=u*fr*lo*.55; m.vertices.foreach_set('co',q.ravel()); m.update(); lz.data.energy=170*u; vida(l,t); l.mano(-1,V((-.20,-.42,.10)).lerp(V((-.14,-.40,.72)),u),(-1,.2,-.4)); l.mano(1,(.30,-.16,.10)); l.cab.rotation_euler=(R(-14),R(8),R(16)); g.scale=(1+.006*sn(t*3),)*3; K.va(t/d,((X+.3,Y-7.6,z-.9),(X+.22,Y,z-.35),33),((X+.15,Y-6.9,z-.8),(X+.22,Y,z-.25),33),(X,Y-1.8,z),6,t=t,mano=.01)
    an.ex=.25; return an
@toma('T32')
def _(d):
    A,X,Y,z,g,em=cuarto_sol(); K=Cam(); o=sabana(None,(0,0,0),1.86,2.2); o.parent=None; s=vac('Sa',(X,Y,z)); o.parent=s; emi(em,1.0); lz=punto((X,Y-2.7,z-1.7),70,'#ffc45a',.6); l=lia(); dm=Domingo(); dm.root.scale=(1.1,)*3; l.root.location=(X+1.55,Y-2.6,z-2.25); l.root.rotation_euler[2]=R(-32); dm.root.location=(X+.55,Y-3.45,z-2.23); dm.root.rotation_euler[2]=R(112)
    go=vac('Gorro',(.25,-.2,1.75),s); go.rotation_euler=(R(10),R(22),0); mg=mat('GorroM','#fff',.9,img=T+'puntos.png',esc=(2,2)); loft('Go',suaviza([(0,.62,.62,0),(.35,.50,.50,0,.02),(.8,.28,.28,0,.16),(1.05,.12,.12,0,.42),(.95,.05,.05,0,.66)],26),mg,go,32); toro('Gr',(0,0,.03),.62,.11,pinta('Algo','#fff7ea',.95,.05,8,.6),go,nu=36,nv=10); esfera('Gp',(.70,0,.88),.15,pinta('Algo','#fff7ea',.95,.05,8,.6),go)
    def an(t):
        A(t); b=.5+.5*sn(t*3.4-1.2); s.scale=(1+.020*b,1+.020*b,1+.045*b); go.rotation_euler[1]=R(22+3*b); vida(l,t); l.mano(-1,(-.08,-.52,.54),(-1,-.1,-.7)); l.mano(1,(.30,-.10,.05)); l.cab.rotation_euler=(R(6),0,R(-4)); l.mira(-.5,-.5); l.cejas(.6,-.2); l.boc(.2,.25,.03); gvida(dm,t); dm.cab.rotation_euler=(R(-16),0,R(24)); dm.cu.location[2]=.26-.01*ss(.3,.6,t); dm.mira(.3,.6); K.va(t/d,((X+.9,Y-9.2,z-1.0),(X+.42,Y,z-.35),32),((X+.8,Y-8.4,z-1.0),(X+.42,Y,z-.30),32),(X+1,Y-2.7,z-1),6,t=t,mano=.01)
    an.ex=.35; return an
def hoyo(x,y):
    m=mat('HoyE','#7f95ff',1,em=1.4); pts=[((1 if i%2==0 else .5)*.42*sn(tau*i/10),(1 if i%2==0 else .5)*.42*cs(tau*i/10)) for i in range(10)]; malla('Ho',[(x+a,y+b,zt(x+a,y+b)+.012) for a,b in pts],[tuple(range(9,-1,-1))],m)
@toma('T33')
def _(d):
    Cn=[(-1.6+.95*i+.18*sn(i*2),-5.4+1.5*i) for i in range(6)]+[(1.6-.2*i,-3.4+1.9*i) for i in range(1,5)]; A=atico(cand=Cn); [hoyo(x+.42,y-.30) for x,y in Cn]; K=Cam(); l=lia(); dm=Domingo(); X,Y=.55,-4.7; z=zt(X,Y); l.root.location=(X,Y,z-.12); l.pie(-1,(-.27,-.30,.10)); l.pie(1,(.27,-.32,.10)); l.cad.location[2]=.28; dm.root.location=(X+.85,Y-.2,z); dm.root.rotation_euler[2]=R(-70)
    def an(t):
        A(t); vida(l,t); l.root.rotation_euler[2]=R(-64); l.tor.rotation_euler=(R(16),0,0); l.cab.rotation_euler=(R(4),0,R(18)); l.mira(-.6,-.4); l.mano(-1,(-.20,-.50,.22)); l.mano(1,(.20,-.52,.24)); l.boc(.5,.3,.05); gvida(dm,t); dm.cab.rotation_euler=(R(8),0,R(10*sn(t*2))); K.va(t/d,((-2.2,-8.6,z+.55),(-.35,-3.6,z+.62),33),((-1.1,-8.2,z+.70),(-.15,-3.6,z+.66),33),(X-.6,Y,z+.6),4,t=t,mano=.008)
    an.ex=.35; return an
@toma('T34')
def _(d):
    A=atico(maq=False,cand=[(3,3),(-3,4)]); K=Cam(); z=zt(0,-3); g,f,lu,ga=candil(None,(0,-3,z),2.2,gas=.10,luz=70); td=voz('T34')[0][1]+.06; B=bocanada((0,-3,z+1.15),(td,),5,'#9a97ad',.10,vel=.12,sube=.7); m=mat('Llama','#ffb445'); ta=[o for o in g.children if o.name.startswith('Gas')][0]; hoyo(.75,-3.5); l=lia(); l.root.location=(.95,-1.9,z); l.root.rotation_euler[2]=R(-28); go=esfera('Gota',(0,0,-9),(.02,.02,.03),mat('Gas','#e8912f'),g)
    def an(t):
        A(t); u=min(1,t/td); fl=(1-.72*u)*(1+.22*sn(t*31)*u+.12*sn(t*47)); e=0 if t>=td else max(.05,fl); f.scale=(max(.01,.6+.4*e if e else .01),)*2+(max(.01,e),); lu.data.energy=70*e; ta.scale=(1-.03*u,1-.03*u,max(.2,1-.75*u)); B(t); vida(l,t); l.tor.rotation_euler=(R(18),0,0); l.cab.rotation_euler=(R(6),0,0); l.mira(-.2,-.6); l.cejas(.6,-1.0); l.boc(-1.0,.0 if t<td else .5,.045); l.mano(-1,(-.12,-.36,.30)); l.mano(1,(.12,-.36,.30)); K.va(t/d,((-.75,-6.7,z+.85),(.12,-3,z+.92),40),((-.60,-6.1,z+.85),(.12,-3,z+.95),41),(0,-3.1,z+.8),4,t=t,mano=.006)
    an.ex=.45; return an
@toma('T35')
def _(d):
    A=atico(letras=False); K=Cam(); X,Y=0,-1.0; zb=5.2; m=madera('MadV','#6d4a35'); tubo('Pas',[(-9,Y,zb),(0,Y,zb-.05),(9,Y,zb)],.30,m,nu=10); bl('Pt',(0,Y,zb+.26),(18,.75,.08),madera(),None,.02); [tubo('Ba',[(x,Y-.32,zb+.28),(x,Y-.32,zb+4)],.03,pinta('Soga','#d8b06a',.9),nu=6) for x in(-3.4,-1.6,1.9,3.6)]; l=lia(); dm=Domingo(); farolito(l,1,(.36,-.24,-.04),22); punto((X-1.5,Y-3.0,zb+1.2),75,'#ffd6a0',.5)
    def an(t):
        A(t); a=ss(.75,1.05,t); x=-1.1+1.15*min(t,.85); l.root.location=(x,Y,zb+.30); l.root.rotation_euler[2]=R(80-72*a)
        if t<.85: camina(l,t,2.8,.17,.08)
        else: camina(l,.85,2.8,.17*(1-a),.0); vida(l,t)
        l.tor.rotation_euler=(R(22*a),0,0); l.cab.rotation_euler=(R(14*a),0,0); l.mira(0,-.8*a); l.cejas(.2+.9*a,-.4*a); l.boc(.4-.5*a,.9*a,.05); l.mano(1,(.36,-.26,.10)); l.mano(-1,(-.30,-.22-.1*a,.10+.2*a)); dm.root.location=(x-.85,Y+.10,zb+.30); dm.root.rotation_euler[2]=R(80-60*a); gcamina(dm,min(t,.85),6); dm.cab.rotation_euler=(R(26*a),0,0); dm.mira(0,-.9*a); K.va(t/d,((.5,Y-4.8,zb-.35),(-.25,Y,zb+.95),34),((.35,Y-4.0,zb-.45),(-.15,Y,zb+.98),35),(x,Y-.3,zb+1.2),4,t=t,mano=.01)
    an.ex=.45; return an
# ---- la carta en la espalda del cielo ----
def polvareda():
    """polvo acumulado que tapa las tres últimas líneas"""
    X=np.linspace(-8.2,8.2,83); Y=np.linspace(-10.6,-2.75,42); r=np.random.default_rng(4); v=[]
    for y in Y:
        for x in X: bo=min(1,max(0,min((8.2-abs(x)-.9*abs(sn(y*1.7)))/1.2,(y+10.6)/.9,(-2.75-y+.35*sn(x*1.4)-.2)/.6))); v.append((x+r.normal(0,.03),y+r.normal(0,.03),zt(x,y)-.05+bo*(.19+.10*sn(x*1.3+y)*sn(y*1.9)+.05*r.random())))
    m=pinta('PolvoG','#ab9577',1,.16,1.6,.8); o=malla('Pol',v,rejilla(len(X),len(Y),False),m); b=np.array(v); return o,b
def limpia(o,b,P,t):
    """quita el polvo cerca de lo ya barrido; P(t)->(x,y)"""
    h=np.zeros(len(b))
    for q in np.linspace(0,max(t,1e-3),max(2,int(t*60))):
        x,y=P(q); h=np.maximum(h,1-np.clip((np.hypot((b[:,0]-x)*.9,b[:,1]-y)-1.25)/.35,0,1))
    c=b.copy(); c[:,2]-=h*.6; o.data.vertices.foreach_set('co',c.ravel()); o.data.update()
def carta(tapa=False): 
    tras(True,tapa=tapa); C=[candil(None,(x,y,zt(x,y)),1.6,luz=110,gas=.2) for x,y in((-9.6,6),(9.6,3.4),(-9.6,-3),(9.4,-6.5),(-9.0,10.6),(8.9,10.4))]; return polvareda()
@toma('T36')
def _(d):
    o,b=carta(); K=Cam(); l=lia(); dm=Domingo(); l.root.location=(3.6,8.0,zt(3.6,8)); dm.root.location=(4.6,7.9,zt(4,8)); dm.root.scale=(1.1,)*3; g0=voz('T36')[1][0]
    def an(t):
        x=3.4-1.1*t; l.root.location=(x,8.2,zt(x,8.2)+.03); l.root.rotation_euler[2]=R(-90); camina(l,t,2.8,.17,.08); l.cab.rotation_euler=(R(18),0,0); dm.root.location=(x+1.0,8.1,zt(x,8)+.03); dm.root.rotation_euler[2]=R(-90); gcamina(dm,t,6); u=t/d; K.va(u,((2.2,1.4,4.6),(1.4,8.8,.2),30),((0,-2.6,27.5),(0,.35,0),31),(x,8.2,.5),9,t=t)
    an.ex=.35; return an
@toma('T37')
def _(d):
    o,b=carta(True); K=Cam(); l=lia(); X,Y=-.2,2.0; z=zt(X,Y); l.root.location=(X,Y,z-.10); l.pie(-1,(-.29,-.26,.10)); l.pie(1,(.29,-.28,.10)); l.cad.location[2]=.29; dm=Domingo(); dm.root.location=(X+.95,Y+.1,z+.02); dm.root.rotation_euler[2]=R(-30); punto((X-1.6,Y-2.6,z+1.8),70,'#ffd6a0',.5)
    def an(t):
        vida(l,t); l.root.rotation_euler[2]=R(-12); l.tor.rotation_euler=(R(20),0,0); l.cab.rotation_euler=(R(8),R(-5),0); l.mira(-.1,-.7); l.cejas(.6,-.9); l.boc(.7,.0,.05); l.mano(-1,(-.16+.08*sn(t*2.4),-.60,.17),(-1,.1,.1)); l.mano(1,(.26,-.32,.30)); gvida(dm,t); dm.cab.rotation_euler=(R(14),0,R(14)); K.va(t/d,((X-1.2,Y-4.4,z+1.0),(X+.18,Y,z+.62),38),((X-.9,Y-3.7,z+1.0),(X+.18,Y,z+.66),39),(X,Y-.4,z+.7),4,t=t,mano=.008)
    an.ex=.4; return an
def invierno():
    cielo_grad([(0,'#dfe6f6'),(.10,'#b9c9ea'),(.45,'#6f8ac4'),(1,'#4a63a4')],.75); sol((.5,.45,-.6),1.5,'#ffe9d2',8); X=np.linspace(-120,120,61); Y=np.linspace(-20,220,61); v=[(x,y,hv(x,y+60)*.6) for y in Y for x in X]; malla('Ti',v,rejilla(61,61,False),pinta('NieveB','#f4f7fc',.9,.04,2,.3))
@toma('T38')
def _(d):
    invierno(); K=Cam(); r=random.Random(5); h=lambda x,y:hv(x,y+60)*.6
    for i in range(120):
        x,y=r.uniform(-46,46),r.uniform(8,110)
        if abs(x)<6+y*.10: continue
        pino(None,(x,y,h(x,y)-.1),r.uniform(1.5,2.6),i,1)
    g=vac('Cs'); casa(-2.6,15,R(24),4.6,3.4,2.8,'#d98a78','#2f7f7a',3,True,g); q=vac('Tnv',(-2.6,15,2.8+3.4*.32),g); q.rotation_euler[2]=R(24); an_=math.atan2(3.4*.32,3.4/2+.35); L_=math.hypot(3.4*.32,3.4/2+.35)
    for s_ in(0,math.pi): q2=vac('Tnv',(0,0,0),q); q2.rotation_euler=(0,0,s_); q3=vac('Tnv',(0,0,0),q2); q3.rotation_euler=(an_,0,0); bl('Nt',(0,-L_*.44,.17),(5.15,L_*.90,.24),pinta('NieveB','#f4f7fc'),q3,.11)
    esfera('Nt',(0,0,.10),(2.60,.26,.20),pinta('NieveB','#f4f7fc'),q); g.location[2]=h(-2.6,15)-.7; a=abuelo(True); a.root.location=(1.6,7.6,h(1.6,7.6)); C=copos(420,(13,16,9),(0,6,4.5),vel=(-5.5,-1.0,-3.2),r0=(.012,.04))
    ic=mat('Hielo','#cfe6ff',.08,coat=1)
    def an(t):
        C(t); a.root.location=(1.7-.5*t,7.6-.25*t,h(1.6,7.5)-.14); a.root.rotation_euler[2]=R(-62); camina(a,t,1.8,.13,.08,.4,20); a.mano(-1,(-.10,-.34,.34)); a.mano(1,(.10,-.36,.28)); a.parp(.55); a.cejas(-.2,-.8); a.boc(-.8,.1); a.cab.rotation_euler=(R(12),0,0); K.va(t/d,((.4,-.6,h(0,0)+1.5),(-.1,9,h(0,9)+2.0),30),((.5,1.2,h(0,0)+1.5),(-.0,9,h(0,9)+1.75),31),(1,7.4,1),5,t=t,mano=.03)
    an.ex=.25; return an
@toma('T39')
def _(d):
    invierno(); K=Cam(); z=hv(0,65)*.6; c=cartel(None,(-.2,5.2,z-.1),'CHOLUTECA',4.3); bl('Nc',(-.2,5.18,z+2.13),(4.4,.34,.20),pinta('NieveB','#f4f7fc'),None,.10,(0,R(-1),0)); g,g2=palmera(None,(1.75,6.8,z-.1),1.25,2,1); palmera(None,(-3.0,9.6,z-.2),1.3,5,1); muneco_nieve(None,(-.9,3.7,z-.12),.72,R(12)); C=copos(300,(9,9,7),(0,2.5,z+3),vel=(-.9,-.2,-1.5),r0=(.010,.028)); ic=mat('Hielo','#cfe6ff',.08,coat=1)
    for i in range(12): cil('Ic',(-2.1+.36*i,5.0,z+1.06-.0),.028,.20+.12*(i%3),ic,None,r2=.004,rot=(math.pi,0,0),nu=8)
    def an(t): C(t); g2.rotation_euler=(R(3*sn(t*2)),R(4*sn(t*1.6)),0); K.va(t/d,((.9,-3.0,z+1.5),(-.05,5,z+1.75),36),((.35,-2.0,z+1.4),(-.1,5,z+1.62),36),(-.5,4.2,z+1),6,t=t,mano=.012)
    an.ex=.25; return an
@toma('T40')
def _(d):
    dia([(-3.1,3.0,1.1,.8),(3.8,4.2,1.2,1.0)],False); X,Y=(0,-1.5); H,B=pinta_cielo((X,Y)); B.reverse(); z=H-2.35; g=pintor(X,Y,z); g.root.location=(X+.1,Y+.22,z+.03); br=brocha(1); K=Cam(); spot((X-2,Y-3.4,H-3.2),(X,Y,H),300,'#ffe2ba',60,.1); P_=[vecino(i,X-1.5+.95*i,Y-3.2-.3*(i%2),0,180,.95+.1*(i%3)) for i in range(4)]
    def an(t):
        f,h=pinta_con(g,B,.62+.36*min(1,t/d*1.05),X,Y,t); g.boc(1.1,.4); br.location=h; br.rotation_mode='QUATERNION'; br.rotation_quaternion=(f-h).to_track_quat('Z','Y')
        K.va(t/d,((X+1.5,Y-4.0,H-4.6),(X,Y+.4,H-1.5),25),((X+.7,Y-3.5,H-3.0),(X,Y+.4,H-1.0),25),(X,Y,H-1.4),5,t=t,mano=.012)
    an.ex=.05; return an
def barrepiso(l,E,t,w=13):
    s=sn(t*w); l.tor.rotation_euler=(R(16),0,R(10*s)); l.mano(1,(.10+.05*s,-.45,.24)); l.mano(-1,(-.10+.10*s,-.52,.02)); E.parent=l.tor; a,b=V((.10+.05*s,-.46,.27)),V((-.16+.42*s,-.74,-.62)); d=(b-a).normalized(); E.location=a+d*.42; E.rotation_mode='QUATERNION'; E.rotation_quaternion=d.to_track_quat('Z','Y')
@toma('T41')
def _(d):
    o,b=carta(); K=Cam(); l=lia(); E=escoba(); dm=Domingo(); dm.root.scale=(1.1,)*3; v=voz('T41')[0]; P_=polvo((0,0,0),50,(1.7,1.85,2.0,2.2),esp=.35,cae=1.2,c='#ab9577',r0=(.02,.05))
    def an(t):
        u=ss(v[1]-.1,d,t); x=4.6-1.6*min(t,1.7); y=-2.2-.6*ss(.6,1.5,t); l.root.location=(x,y,zt(x,y)+.05); l.root.rotation_euler[2]=R(-62); k=min(t,1.7); camina(l,k,2.6,.16,.07) if t<1.7 else vida(l,t); barrepiso(l,E,max(0,t-1.55),12); l.cab.rotation_euler=(R(20),0,0); dm.root.location=(x+1.1,y+.4,zt(x,y)+.03); dm.root.rotation_euler[2]=R(-70); gcamina(dm,k,6); P_(t,(x-.6,y-.4,zt(x,y)+.15)); K.va(t/d,((0,-1.2,15.5),(0,1.6,0),31),((.9,-8.6,6.2),(.9,-1.8,0),30),(x,y,.6),8,t=t)
    an.ex=.35; return an
@toma('T42')
def _(d):
    o,b=carta(); K=Cam(); l=lia(); E=escoba(); dm=Domingo(); dm.root.scale=(1.1,)*3; v=voz('T42')[0]; ys=(-4.0,-6.2,-8.5); w=[palabra('T42',q) for q in('hasta','yo','tres')]+[v[1]+.05]; w[0]=0
    def P(q):
        i=max(k for k in range(3) if q>=w[k]); f=min(1,(q-w[i])/((w[i+1]-w[i])*.92)); e=f*f*(3-2*f)*.4+f*.6; s=1 if i%2==0 else -1; return (s*(7.0-14*e),ys[i]+.35*sn(f*9))
    r=random.Random(4); m=pinta('PolvoG','#ab9577'); G=[(esfera('Nb',(0,0,-99),1,m,nu=12,nv=8),r.uniform(0,w[3]),r.uniform(.5,1.2),V((r.gauss(0,.8),r.gauss(0,.8),r.uniform(.5,1.4)))) for _ in range(90)]
    def an(t):
        q=min(t,w[3]); x,y=P(q); x2,_=P(min(w[3],q+.03)); limpia(o,b,P,q); l.root.location=(x+.5*(1 if x2<=x else -1),y+.25,zt(x,y)+.05); l.root.rotation_euler[2]=R(-90 if x2<x else 90) if t<w[3] else R(-30+30*ss(w[3],w[3]+.3,t)); fin=t>=w[3]
        camina(l,q,6,.22,.10); l.tor.rotation_euler=(0,0,0); barrepiso(l,E,q if not fin else 0,26)
        if fin: vida(l,t); l.cab.rotation_euler=(R(12),0,0)
        for ob,t0,k,ve in G:
            a=(t-t0)/.7
            if 0<=a<1: X_,Y_=P(t0); s=.42*k*min(1,a*5)*(1-a)**.7; ob.location=V((X_,Y_,.2))+ve*(1-(1-a)**2); ob.scale=(s,)*3
            else: ob.location=(0,0,-99); ob.scale=(1e-4,)*3
        dm.root.location=(5.2,-1.9,zt(5,-2)+.03); dm.root.rotation_euler[2]=R(20); gvida(dm,t); palas(dm,40*abs(sn(t*14))); K.va(t/d,((.2,-12.5,13.5),(0,-5.3,0),29),((0,-11.0,18.5),(0,-3.9,0),30),(0,-6,0),9,t=t)
    an.ex=.35; return an
@toma('T43')
def _(d):
    tras(True); K=Cam(); l=lia(); E=escoba(); E.parent=l.tor; X,Y=.2,-7.1; z=zt(X,Y); l.root.location=(X,Y,z+.02); dm=Domingo(); dm.root.location=(X+.9,Y+.15,z+.02); dm.root.rotation_euler[2]=R(-25); punto((X-1.6,Y-2.4,z+2.2),85,'#ffd6a0',.5); [candil(None,(x,y,zt(x,y)),1.4,luz=90) for x,y in((-6.5,-2),(6.5,-1),(-5,4))]
    def an(t):
        vida(l,t); a=ss(.9,1.35,t); E.location=(-.53,-.24,.30); E.rotation_euler=(R(4),R(-11),0); l.mano(-1,(-.51,-.23,.20)); l.mano(1,V((.30,-.12,.06)).lerp(V((.13,-.36,.60)),a),(1,-.1,-.6)); l.root.rotation_euler[2]=R(-6); l.cab.rotation_euler=(R(10-16*a),0,R(5*sn(t*2))); l.mira(kf(t,(0,-.6),(.45,.6,.2),(.95,0,.15)),-.6+.6*a); l.cejas(.4+.8*a,-.5); l.boc(.1,.9*a,.055); gvida(dm,t); dm.cab.rotation_euler=(R(10-14*a),0,R(-20*a)); K.va(t/d,((X-.5,Y-3.9,z+1.5),(X+.22,Y,z+1.0),40),((X-.25,Y-2.9,z+1.35),(X+.10,Y,z+1.12),42),(X,Y-.3,z+1.15),3.2,t=t,mano=.008)
    an.ex=.4; return an
TOP=11.9
def domo_afuera(cups=False,pinos=260,abre=0,k=1): afuera(cups,pinos,k); cupula(0,0,None,z=-.4,escot=False,alto=1); return escotilla(None,(0,0,TOP),abre)
@toma('T44')
def _(d):
    g,h=domo_afuera(pinos=160); K=Cam(); a=abuelo(); a.root.location=(2.06,.2,TOP+.06); a.root.rotation_euler[2]=R(-72); a.pie(-1,(-.16,.26,.02)); a.pie(1,(.16,-.18,.02)); a.cad.location[2]=.24; m=martillo(a.tor); v=voz('T44')[0]; ts=(.55,1.0,1.45); P_=polvo((.55,-.05,TOP+.25),50,ts,esp=.14,cae=3,c='#f4f7fb',r0=(.01,.028)); area((3,-9,16),(1,0,12.5),260,5,'#ffe0c0')
    def an(t):
        x=sum(pul(t,q-.02,q+.03,.18,.20) for q in ts); a.tor.rotation_euler=(R(18+12*x),0,0); a.cab.rotation_euler=(R(14),0,0); p=V((-.30,-.44,.50)).lerp(V((-.27,-.62,.06)),x); a.mano(-1,p,(-1,.3,.1)); m.location=p+V((0,-.02,.0)); m.rotation_euler=(R(20+86*x),0,0); a.mano(1,(.24,-.42,.17)); a.parp(.2); P_(t); h.rotation_euler[0]=R(-.8*abs(golpes(t,ts,9,8))); a.barba.rotation_euler=(R(-30-8*x),0,0); a.barba.scale=(1,1,.58); K.va(t/d,((-1.7,-4.4,TOP+.85),(1.02,.0,TOP+.42),50),((-1.4,-3.9,TOP+.8),(1.08,.0,TOP+.45),51),(1.2,0,TOP+.5),4,t=t,mano=.01)
    an.ex=.0; return an
@toma('T45')
def _(d):
    g,h=domo_afuera(pinos=220); K=Cam(); X,Y=-1.3,-2.3; esfera('Mt',(X,Y,TOP-.05),(1.1,.8,.30),pinta('NieveB','#f4f7fc',.9,.04,2,.3)); F=[flor(None,(X+x,Y+y,TOP+z),c,e) for x,y,z,c,e in((0,-.12,.18,'#f06a7c',1.5),(.38,.02,.15,'#f2b63c',1.15),(-.40,.0,.15,'#b58ae0',1.2),(.16,-.42,.12,'#ffffff',.95))]; go=[esfera('Go',(0,0,-9),(.012,.012,.018),mat('Agua','#cfe6ff',.05,coat=1),nu=12,nv=9) for _ in range(5)]; area((-2,-9,15),(X,Y,12.3),200,4,'#ffe6cc'); ma=Guara(.0001)
    def an(t):
        for i,(f,q) in enumerate(F): u=ss(.10+.24*i,.85+.24*i,t); e=(1.5,1.15,1.2,.95)[i]; f.scale=(e*max(.01,u),)*2+(e*max(.01,u**.7),); q.scale=(max(.05,ss(.5+.24*i,1.15+.24*i,t)),)*3; f.rotation_euler=(R(5*sn(t*3+i)),R(6*sn(t*2.4+i)),0)
        for i,o in enumerate(go): q=(t+i*.31)%1.2; o.location=(X-.7+.36*i,Y-.75,TOP+.22-.9*q*q*.6) if q<.55 else (0,0,-9)
        K.va(t/d,((X-.5,Y-3.4,TOP+.55),(X+.05,Y+.6,TOP+.62),36),((X-.15,Y-2.9,TOP+.62),(X+.05,Y+.6,TOP+.72),36),(X,Y-.1,TOP+.5),2.6,t=t,mano=.008)
    an.ex=.05; return an
@toma('T46')
def _(d):
    c,S=noche([(-.6,-3.0)],nubes=((-3.2,1.6,1.5,.95),(4.0,3.6,1.7,1.1)),luzp=60); K=Cam(); o=S[0][2]; o.scale=(1.6,)*3; H=zc(-.6,-3); P_=[vecino(i,(-3.5,-1.95,-.55,.75,2.25,3.6)[i],-.6-.5*(i%3),0,180+20*sn(i*2),None,som=i%3==1) for i in range(6)]; ve=[]
    for i,g in enumerate(P_): f=farolito(g,1,(.42,-.42,.12),14); ve.append([q for q in f.children if q.type=='LIGHT'][0]); g.mano(1,(.42,-.41,.31)); g.root.rotation_euler[2]=R(10*sn(i*2.4))
    td=voz('T46')[0][1]-.35; W=lib.S.world.node_tree.nodes['Background'].inputs[1]; L_=[q for q in D.objects if q.type=='LIGHT' and q.data.type=='SUN'][0]; e0=L_.data.energy; w0=W.default_value; lu=lib._M.get('LuzN'); hu=lib._M.get('HuecoN'); ci=lib._M['CieloTrue'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength']; c0=ci.default_value; B=bocanada((-.6,-3.05,H-.25),(td,),6,'#8d8aa0',.12,vel=.15,sube=.5)
    def an(t):
        f=1 if t<td-.6 else (.25+.75*(sn(t*17)>-.1)) if t<td else 0; emi(S[0][0],9*f); S[0][1].data.energy=60*f; k=1-.72*ss(td,td+.25,t); W.default_value=w0*k; L_.data.energy=e0*k; ci.default_value=c0*(1-.75*ss(td,td+.25,t)); emi(hu,2.2*(1-ss(td,td+.3,t))); B(t)
        for i,g in enumerate(P_): vida(g,t,i); a=ss(td+.05,td+.35,t); g.cab.rotation_euler=(R(-34+10*a),0,R(10*sn(i*2+t))); g.mira(0,.9); g.cejas(.5,-.9*a); g.boc(.2-a,.3+.5*a,.05)
        K.va(ss(td-.05,d+.2,t),((.5,-7.0,H-.70),(-.15,-1.2,H-3.2),24),((.35,-6.8,H-1.8),(-.1,-1.0,H-6.4),24),(-.4,-2.6,H-2.5),8,t=t,mano=.01)
    an.ex=.45; return an
def caracol(z0=-.2,n=34,r=2.0,paso=.27,giro=22):
    m=madera(); P_=[]; cil('Eje',(0,0,z0+n*paso/2),.32,n*paso+3,madera('MadV','#6d4a35'))
    for i in range(n): a=R(giro*i); g=vac('Es',(0,0,z0+i*paso)); g.rotation_euler[2]=a; bl('Pe',(r*.62,0,0),(r*.98,.62,.09),m,g,.02); cil('Bh',(r*1.06,0,.42),.03,.84,mat('Laton','#d9a441',.3,metal=.9),g,nu=8); P_.append((r*.66*cs(a),r*.66*sn(a),z0+i*paso+.05))
    tubo('Pas',[(r*1.06*cs(R(giro*i)),r*1.06*sn(R(giro*i)),z0+i*paso+.86) for i in range(n)],.045,m,nu=7); return P_
@toma('T47')
def _(d):
    tras(False,luzf=.75); K=Cam(); P_=caracol(); l=lia(); dm=Domingo(); dm.root.scale=(1.05,)*3; farolito(l,1,(.40,-.36,.38),55); lz=punto((0,0,0),120,'#ffb870',.4)
    def pos(k): i=int(k); f=k-i; a,b=V(P_[i]),V(P_[i+1]); q_=a.lerp(b,f); q_.z=a.z+(b.z-a.z)*(1+ss(.60,.95,f)); return q_,R(22*k)
    def an(t):
        k=8+5.2*t; p,a=pos(k); l.root.location=p+V((0,0,.02)); l.root.rotation_euler[2]=a+math.pi; camina(l,t,5.2,.17,.12,.8,14); l.mano(1,(.40,-.35,.57)); l.cab.rotation_euler=(R(-22),0,R(-8)); l.boc(.2,.7,.05); q,b=pos(k-2.0); dm.root.location=q+V((0,0,.07+.20*abs(sn(t*8.2)))); dm.root.rotation_euler[2]=b+math.pi; gcamina(dm,t,8); palas(dm,45*abs(sn(t*16))); c=a-R(6)+.0; K.pon((6.4*cs(c-.25),6.4*sn(c-.25),p.z+.35),(p.x*.55,p.y*.55,p.z+.85),30,p+V((0,0,1)),4); lz.location=(3.4*cs(c),3.4*sn(c),p.z+1.7)
    an.ex=.55; return an
def ultima():
    """arriba: la última puerta, por debajo"""
    mundo('#5a66a8',.34); fondo_camara('#0d0f22'); spot((-2.6,-3.6,2.0),(0,0,1.4),620,'#ffcf9a',50,.4); spot((3.2,-2.6,1.2),(.2,0,1.6),260,'#8fa2ff',50,.4); z=2.35; m=pinta('Boveda','#4a4c63',.95,.2,.6,.6); K_=64; v=[]
    for r in(1.32,9):
        for i in range(K_): v.append((r*cs(tau*i/K_),r*sn(tau*i/K_),z+(0 if r<2 else -1.4)))
    malla('Te',v,rejilla(K_,2),m,None,None,False); g,h=escotilla(None,(0,0,z),0); h.rotation_euler[0]=0; la=mat('Laton','#d9a441',.3,metal=.9); toro('Rm',(0,0,z-.02),1.38,.13,la,nu=56); ti=vac('Tir',(0,-1.35,-.03),h)
    for y in(-.6,.6): bl('Trv',(0,-1.35+y*1.2,-.03),(2.0,.16,.07),madera('MadV','#6d4a35'),h,.02)
    toro('Ag',(.0,-2.15,-.10),.15,.03,la,h,(R(20),0,0),nu=20,nv=8); fu=mat('Rendija','#ffe9b8',.5,em=3); toro('Rn',(0,0,z+.03),1.335,.022,fu,nu=64,nv=6)
    for i in range(6): a=tau*i/6+.3; tubo('Cs',[(1.5*cs(a),1.5*sn(a),z-.10),(5*cs(a),5*sn(a),z-.9),(8.5*cs(a),8.5*sn(a),z-2)],.16,madera('MadV','#6d4a35'),nu=7)
    bl('Plat',(0,0,-.06),(3.2,2.4,.12),madera(),None,.03); return g,h,z,fu
@toma('T48')
def _(d):
    g,h,z,fu=ultima(); K=Cam(); l=lia(); dm=Domingo(); e=.30; bl('Cj',(-.1,0,.15+.17),(.9,.7,.62),madera('MadCa','#b9834e'),None,.03); l.root.location=(-.1,0,.64); l.root.rotation_euler[2]=R(20); dm.root.location=(.95,-.15,0); dm.root.rotation_euler[2]=R(-50); dm.root.scale=(1.1,)*3; farolito(l,1,(.34,-.20,-.06),26); v=voz('T48')[0][1]; A=[v+.20,v+.58,v+.96]; B=[A[2]+.95,A[2]+1.33,A[2]+1.71]; P1=polvo((-.42,-.12,z-.05),26,A,esp=.10,cae=2,c='#a8977c'); P2=polvo((-.1,0,z-.05),80,B,esp=.55,cae=2,c='#d9cbb0'); punto((-1.5,-2.0,1.9),30,'#ffcf98',.4); lb=punto((0,-.2,z-.25),0,'#ffe9b8',.4)
    def an(t):
        x=sum(pul(t,q-.02,q+.02,.11,.13) for q in A); y=sum(pul(t,q-.01,q+.03,.02,.16) for q in B); l.mano(-1,V((-.34,-.16,.52)).lerp(V((-.36,-.12,1.02)),max(x,.25*ss(.2,.8,t))),(-1,.3,0)); l.mano(1,(.34,-.20,.12)); a=ss(B[0]-.02,B[0]+.12,t); vida(l,t); l.cab.rotation_euler=(R(-26-4*a+4*y),0,R(6)); l.mira(-.1,.9); l.cejas(.4+.8*a,-.6); l.boc(-.2+1.4*ss(B[1],B[2]+.2,t),.1+.9*a,.05+.02*a); gvida(dm,t); dm.cab.rotation_euler=(R(-34),0,0); dm.mira(0,.9); palas(dm,50*y); P1(t); P2(t); emi(fu,3+9*y); lb.data.energy=60*y; h.rotation_euler[0]=R(-.7*y); u=t/d
        if A[2]+.30<t<B[0]-.10: w=(t-A[2]-.30)/max(.1,B[0]-A[2]-.40); l.boc(-.1,.05,.05); l.cab.rotation_euler=(R(-15),0,R(8)); K.va(w,((-.75,-1.75,1.55),(-.10,0,1.60),42),((-.68,-1.62,1.56),(-.10,0,1.62),42),(-.15,-.35,1.65),4.5,t=t,mano=.006)
        elif t<A[2]+.31: K.va(t/(A[2]+.3),((-1.0,-4.6,1.0),(.10,0,1.45),30),((-.80,-4.0,1.02),(.06,0,1.52),31),(-.1,-.2,1.75),3.6,t=t,mano=.008)
        else: K.va((t-B[0]+.1)/(d-B[0]+.1),((-.62,-3.5,1.0),(.05,0,1.62),30),((-.45,-3.0,1.05),(.02,0,1.70),31),(-.1,-.2,1.75),3.6,t=t,mano=.010)
    an.ex=.6; return an
@toma('T49')
def _(d):
    g,h,z,fu=ultima(); K=Cam(); l=lia(); bl('Cj',(-.1,0,.32),(.9,.7,.62),madera('MadCa','#b9834e'),None,.03); l.root.location=(-.1,0,.64); l.root.rotation_euler[2]=R(176); ci=mat('CielA','#ffe2b0',1,em=2.4); esfera('Afu',(0,0,z+14),13.6,ci,nu=32,nv=20).visible_shadow=False; lz=spot((.2,1.2,z+7),(0,0,0),0,'#ffe0a8',26,.5); ry=rayo((0,0,z+.1),(0,-.3,-.1),1.25,1.9,'#ffe2ae',.3,'RayoP'); mk=[k for k in lib._M['RayoP'].node_tree.nodes if k.type=='MATH' and k.operation=='MULTIPLY'][0]; ta=voz('T49')[0][0]; dm=Domingo(); dm.root.location=(.9,-.1,0); dm.root.rotation_euler[2]=R(200)
    def an(t):
        u=ss(ta,ta+.85,t); h.rotation_euler[0]=R(-112*u); lz.data.energy=5200*u; mk.inputs[1].default_value=.10*u; emi(ci,1.2+2.2*u); l.root.location[2]=.64; 
        for s in(-1,1): l.mano(s,V((s*.47,-.12,.78)).lerp(V((s*.50,-.24,.80)),u),(s,.2,0))
        l.cab.rotation_euler=(R(-34+10*u),0,0); gvida(dm,t); dm.cab.rotation_euler=(R(-34),0,0); palas(dm,30*u); K.va(t/d,((.6,-3.6,.55),(.0,.2,1.9),25),((.35,-2.5,.75),(.0,.3,2.45),25),(0,0,1.8),5,t=t,mano=.01); an.ex=.45+.9*ss(ta+.55,d,t); lib.S.view_settings.exposure=an.ex
    an.ex=.45; return an
@toma('T50')
def _(d):
    g,h=domo_afuera(pinos=520,abre=108); K=Cam(); l=lia(); dm=Domingo(); dm.root.scale=(1.1,)*3; G=[Guara(1.5) for _ in range(5)]; v=voz('T50')[1][0]; l.root.location=(0,-.75,TOP-.75); area((3,-12,17),(0,0,12.5),420,6,'#ffe0c0'); h.rotation_euler[0]=R(-1); q=vac('GH'); cil('Hueco50',(0,0,TOP+.045),1.27,.02,mat('Oscuro','#0b0710',1),None,nu=48); 
    def an(t):
        h.rotation_euler[0]=R(-170); h.location=(0,1.35,.12); u=ss(.0,1.1,t); l.root.location=(-.1+.32*ss(1.0,1.8,t),-.45-1.60*ss(1.0,1.8,t),TOP-1.0+1.10*u+.42*sn(math.pi*ss(1.0,1.8,t))); l.root.rotation_euler[2]=R(180); vida(l,t); a=ss(v-.1,v+.6,t); 
        for s in(-1,1): l.mano(s,V((s*.40,-.18,.10)).lerp(V((s*.52,-.06,.34)),a),(s,.3,-.5))
        l.cab.rotation_euler=(R(-6-6*a),0,R(6*sn(t*1.2))); w=t*6; l.buf.pon([(.08,.13,.45),(.18,.22,.43+.02*sn(w)),(.33,.30,.42+.04*sn(w-1)),(.50,.36,.42+.06*sn(w-2))],[.045,.055,.06,.062]); k=ss(1.15,1.95,t); dm.root.location=(.78+.62*k,.05-2.30*k,TOP-1.5*(1-k)+1.15*sn(math.pi*k)+.06); dm.root.rotation_euler[2]=R(172); gvida(dm,t); palas(dm,60*sn(math.pi*k)); dm.cab.rotation_euler=(R(-6),0,R(8*sn(t)))
        for i,b in enumerate(G): b.r.location=(-16+7.5*t+2.6*i,16+3*i,TOP+4.2+1.1*sn(i*2)+.9*t*.4); b.r.rotation_euler=(0,0,R(86)); b.vuela(t,i*1.3)
        K.va(t/d,((.35,-4.6,TOP+1.7),(-.1,20,TOP+.9),26),((.9,-8.4,TOP+3.9),(-.4,40,TOP-.4),22),(0,-1,TOP+1),8,t=t,mano=.012)
    an.ex=.02; return an
@toma('T51')
def _(d):
    g,h=domo_afuera(pinos=300); K=Cam(); dm=Domingo(); dm.root.location=(0,-4.3,TOP+.1); dm.root.scale=(1.4,)*3; o=dm.root; area((-4,-10,14),(0,-4,12.8),260,3,'#ffd9a0'); so=spot((-6,-9.0,15),(0,-4.3,12.6),700,'#ffb45a',20,.3); l=lia(); l.root.location=(-.95,-2.52,TOP+.03); l.root.rotation_euler[2]=R(24)
    def an(t):
        a=ss(.75,1.15,t); dm.root.rotation_euler[2]=R(-30+4*sn(t)); gvida(dm,t,2.2); dm.cab.rotation_euler=(R(-6-12*a),0,R(-6)); dm.mira(-.4,.1+.4*a)
        for s,e,pu in dm.ojos: e.scale=(1+.22*a,1,1+.22*a)
        dm.cola.rotation_euler=(R(4*sn(t*5)),R(9*sn(t*4)),0); vida(l,t,3); l.cab.rotation_euler=(R(2),0,R(8)); l.mira(.4,-.1); l.boc(1,.1,.06); K.va(t/d,((-1.5,-8.0,TOP+1.0),(.28,-4.3,TOP+.95),37),((-1.15,-7.0,TOP+1.05),(.16,-4.3,TOP+1.02),40),(0,-4.5,TOP+1),2.8,t=t,mano=.008)
    an.ex=.05; return an
@toma('T52')
def _(d):
    g,h=domo_afuera(pinos=420); K=Cam(); dm=Domingo(); dm.root.location=(0,-1.2,TOP+1.0); dm.root.scale=(1.5,)*3; bl('Ch',(0,-1.2,TOP+.5),(.7,.7,1.0),madera('MadCa','#b9834e'),None,.05); G=[Guara(1.3) for _ in range(7)]; tc=palabra('T52','cant')+.25; area((5,-9,16),(0,-1,13),240,4,'#ffd2a0'); l=lia(); l.root.location=(-2.35,-2.0,TOP+.1); l.root.rotation_euler[2]=R(112)
    def an(t):
        a=ss(tc-.55,tc,t)*(1-ss(tc+1.75,tc+2.05,t)); dm.root.rotation_euler[2]=R(112); gvida(dm,t); vi=sn(t*38)*a*(t>tc); dm.cu.rotation_euler=(R(-26*a),R(1.2*vi),0); dm.cu.scale=(1+.06*a,1+.06*a,1+.10*a); dm.cab.rotation_euler=(R(-16*a),0,0); dm.cab.location=(0,-.075-.03*a,.27+.02*a); palas(dm,65*a+5*vi); k=ss(tc-.05,tc+.05,t)*(1-ss(tc+1.7,tc+1.85,t)); pico(dm,(34+8*vi)*k); dm.cola.rotation_euler=(R(-12*a),R(5*sn(t*6)),0)
        for q,e,pu in dm.ojos: e.scale=(1,1,1-.9*a if t>tc else 1)
        for i,b in enumerate(G): q=max(0,t-tc-.1*i); b.r.location=(5+2.4*q*(1+.2*i)-1.2*i,13+2*i,TOP+.3+3.0*q+.7*i) if q>0 else (0,0,-90); b.r.rotation_euler=(R(-18),0,R(70)); b.vuela(t,i)
        vida(l,t); b=ss(tc+.2,tc+.5,t); l.cab.rotation_euler=(R(-8),0,R(-6)); l.boc(1.2,.9*b,.08); j=.10*b*abs(sn((t-tc)*9)); l.root.location[2]=TOP+.1+j
        for s in(-1,1): l.mano(s,V((s*.30,-.12,.10)).lerp(V((s*.54,-.16,.72)),b),(s,.2,0))
        K.va(t/d,((.9,-7.4,TOP+1.0),(-.55,2,TOP+1.95),29),((.55,-5.9,TOP+.8),(-.62,2,TOP+2.15),29),(0,-1.2,TOP+1.6),6,t=t,mano=.012)
    an.ex=-.02; return an
def abuelo_ahi(cups=False,**k):
    g,h=domo_afuera(cups,**k); a=abuelo(); a.root.location=(.4,.9-3.6,TOP+.1); m=martillo(a.tor); area((-3,-11,16),(.3,-2.7,13),430,4,'#ffe2c6'); return a,m
@toma('T53')
def _(d):
    a,m=abuelo_ahi(pinos=260); K=Cam(); p=a.root.location.copy(); v=voz('T53')
    def an(t):
        vida(a,t,2); a.root.rotation_euler[2]=R(-8); a.mano(-1,(-.38,-.14,.02)); m.location=(-.385,-.19,-.03); m.rotation_euler=(R(140),R(6),0); a.mano(1,(.34,-.10,.02)); a.barba.rotation_euler=(R(2*sn(t*2)),R(4*sn(t*1.7)),0); a.boc(1.0,.0); a.cejas(.3,-.4); a.mira(0,-.1); u=ss(.1,1.75,t); z=.28+1.10*u; w=ss(v[1][0]-.05,v[1][0]+.35,t); hx=V((-.46,-.16,.55)); al=V((.05,0,z)).lerp(V((-.02,0,.95)),w); dist=2.55+1.35*w; K.pon((p.x-.35+.1*t,p.y-dist-.35,p.z+al.z+.10),p+al,38,p+V((0,-.3,al.z)),3.6)
        if w>0: a.mano(-1,V((-.38,-.14,.02)).lerp(V((-.46,-.24,.40)),w)); q=V((-.385,-.19,-.03)).lerp(V((-.46,-.29,.44)),w); m.location=q; m.rotation_euler=(R(140-130*w),R(6),0)
    an.ex=.05; return an
@toma('T54')
def _(d):
    a,m=abuelo_ahi(pinos=260); K=Cam(); p=a.root.location.copy(); l=lia(); v=voz('T54')[0]; D.objects['CoE.010'].hide_render=True
    def an(t):
        q=habla('T54',t); vida(a,t,3); a.root.rotation_euler[2]=R(-22); a.boc(1.1,1.3*q,.07); a.cejas(.5+.3*q,-.5); a.barba.rotation_euler=(R(-3*q),R(3*sn(t*2)),0); a.mira(-.5,-.3); a.cab.rotation_euler=(R(6+3*q),0,R(-12)); u=ss(v[1]+.0,v[1]+.38,t); lx=V((p.x-1.62,p.y-.10,p.z)).lerp(V((p.x-.98,p.y-.30,p.z)),u); l.root.location=lx+V((0,0,.12*sn(math.pi*u))); l.root.rotation_euler[2]=R(108-0*u); 
        if 0<u<1: camina(l,t,5,.2,.1)
        else: vida(l,t)
        l.cab.rotation_euler=(R(-10),0,R(-10-22*0)); l.boc(1.2,.5*u,.08); [l.mano(s,V((s*.32,-.14,.20)).lerp(V((s*.33,-.42,.34)),u),(s,0,-.5)) for s in(-1,1)]; b=ss(v[1]-.14,v[1]+.12,t); a.mano(-1,V((-.50,-.22,.32)).lerp(V((-.50,.08,.03)),b)); a.mano(1,V((.36,-.14,.05)).lerp(V((.30,-.46,.24)),b)); m.location=V((-.50,-.24,.36)).lerp(V((-.50,.08,-.06)),b); m.rotation_euler=(R(12+170*b),R(-10*(1-b)),0); a.tor.rotation_euler=(R(3*b),0,0); K.va(t/d,((p.x-.75,p.y-3.6,p.z+1.25),(p.x-.10,p.y,p.z+1.12),38),((p.x-.75,p.y-3.7,p.z+1.2),(p.x-.28,p.y,p.z+1.02),37),p+V((0,-.3,1.2)),4,t=t,mano=.01)
    an.ex=.05; return an
@toma('T55')
def _(d):
    a,m=abuelo_ahi(pinos=120); K=Cam(); p=a.root.location.copy(); a.root.rotation_euler[2]=R(180); l=lia(); l.root.location=(p.x-1.10,p.y+.50,p.z+.56); l.root.rotation_euler[2]=R(0); sp=spot((p.x-2.6,p.y-3.6,p.z+3),(p.x,p.y+.5,p.z+1.4),420,'#ffd9a8',30,.3); bl('Cp',(p.x-1.10,p.y+.6,p.z+.25),(.8,.7,.62),madera('MadCa','#b9834e'),None,.03)
    def an(t):
        vida(a,t); vida(l,t,0,0); u=ss(.55,.85,t); l.parp(1-u); w=ss(1.1,1.45,t); l.cab.rotation_euler=(R(4),R(-8+8*u),R(-6)); l.mira(0,.2); l.cejas(.2+1.0*w,-.4); l.boc(.9-1.0*w,.9*w,.06); 
        for s in(-1,1): l.mano(s,(s*.28,-.50,.30),(s,.1,-.3))
        a.mano(-1,(-.26,-.50,.40)); a.mano(1,(.26,-.52,.34)); m.location=(0,0,-60); a.cab.rotation_euler=(R(4),R(-7),R(12)); K.va(t/d,((p.x-1.0,p.y-3.2,p.z+1.85),(p.x-.28,p.y+.5,p.z+1.48),40),((p.x-1.0,p.y-2.0,p.z+1.75),(p.x-.52,p.y+.5,p.z+1.62),44),(p.x-.6,p.y+.2,p.z+1.65),3,t=t,mano=.008)
    an.ex=.05; return an
@toma('T56')
def _(d):
    a,m=abuelo_ahi(True,pinos=420); K=Cam(); p=V((.4,1.6,TOP+.1)); a.root.location=p; a.root.rotation_euler[2]=R(172); l=lia(); l.root.location=p+V((-1.16,0,0)); l.root.rotation_euler[2]=R(185); dm=Domingo(); dm.root.location=p+V((-1.9,.1,0)); dm.root.rotation_euler[2]=R(180); dm.root.scale=(1.1,)*3; G=[Guara(2.4) for _ in range(5)]; m.location=(-.385,-.19,-.03); m.rotation_euler=(R(140),R(6),0)
    def an(t):
        vida(a,t); vida(l,t,2); gvida(dm,t); a.mano(-1,(-.38,-.14,.02)); a.mano(1,V((.34,-.1,.05)).lerp(V((.45,-.42,.50)),ss(.2,.7,t)),(1,.2,-.4)); u=t/d
        for i,b in enumerate(G): b.r.location=(22-9*t-3.5*i,34+5*i,TOP+9+2*sn(i*2)); b.r.rotation_euler=(0,0,R(-80)); b.vuela(t,i)
        K.va(u,((-.2,-3.4,TOP+2.4),(-.3,30,TOP+2.0),25),((1.5,-24,TOP+22),(0,95,0),24),tuple(p+V((0,0,1))) if u<.3 else (0,60,8),9,t=t)
    an.ex=.0; return an
SIT={'GRACIAS':(-52,112),'CHOLUTECA':(42,128),'ANTIGUA':(-20,215),'SUCHITOTO':(68,235),'GRANADA':(-78,285)}
def vuelo(nom,dx=(5,-2),alt=(7,8.5),dz=(26,21)):
    afuera(True,420); x,y=SIT[nom]; y0=y-36.5; z=hv(x,y0); area((x+6,y0-26,z+22),(x,y0,z+8),9000,12,'#ffe2c4'); K=Cam(); 
    if nom=='CHOLUTECA': palmera(None,(x-12.5,y0+.5,hv(x-12.5,y0)-.2),2.6,2,0); palmera(None,(x+12.8,y0+1.5,hv(x+12.8,y0)-.2),2.3,5,0); muneco_nieve(None,(x+5.2,y0-4.5,hv(x+5,y0-4.5)-.7),2.2,R(-12))
    if nom=='ANTIGUA': volcan(x+34,y+150,88,74)
    if nom=='GRANADA': palmera(None,(x+12.0,y0,hv(x+12,y0)-.2),2.5,3,0); volcan(x-46,y+150,60,64)
    r=random.Random(len(nom)); [flor(None,(x+r.uniform(-9,9),y0-r.uniform(1.5,8),hv(x,y0-4)+.0),['#f06a7c','#f2b63c','#b58ae0'][i%3],4.2) for i in range(9)]
    G=[Guara(2.6) for _ in range(3)]
    def an(t,d):
        for i,b in enumerate(G): b.r.location=(x-14+9*t+4*i,y0+4+3*i,z+15+i); b.r.rotation_euler=(0,0,R(84)); b.vuela(t,i)
        K.va(t/d,((x+dx[0],y0-dz[0],z+alt[0]),(x,y0+4,z+9.5),27),((x+dx[1],y0-dz[1],z+alt[1]),(x,y0+4,z+9.8),27),(x,y0,z+7),9,lin_=True)
    return an
for _id,_n,_k in(('T57','GRACIAS',{}),('T58','CHOLUTECA',{'dx':(-4,2)}),('T59','ANTIGUA',{'dx':(4,-1),'alt':(6,7)})):
    def _f(d,n=_n,k=_k):
        a=vuelo(n,**k); an=lambda t:a(t,d); an.ex=.05; return an
    REG[_id]=_f
@toma('T60')
def _(d):
    a=vuelo('SUCHITOTO'); x,y=SIT['GRANADA']; y0=y-36.5; z=hv(x,y0); palmera(None,(x+12.0,y0,hv(x+12,y0)-.2),2.5,3,0); volcan(x-46,y+150,60,64); area((x+6,y0-26,z+22),(x,y0,z+8),9000,12,'#ffe2c4'); tc=voz('T60')[1][0]-.04; K=Cam()
    def an(t):
        if t<tc: a(t,tc*1.0); lib.S.camera=[o for o in D.objects if o.type=='CAMERA'][0]
        else: lib.S.camera=K.o; u=(t-tc)/(d-tc); K.va(u,((x-4,y0-25,z+7),(x,y0+4,z+9.5),27),((x+2,y0-20,z+8.4),(x,y0+4,z+9.8),27),(x,y0,z+7),9,lin_=True)
    an.ex=.05; return an
@toma('T61')
def _(d):
    mundo('#6a70b8',.55); plaza(True); cielo(True,.45); arco_antigua(0,4.5); C=['#e9a37e','#f0d49a','#a9cdbb','#e8c0b4','#8fb9cc']; Po=['#2f7f7a','#c8553f','#3c6ea5','#d99a2f']
    for k,(x,y,rz) in enumerate([(-7.4,1.2,90),(-7.4,-3.8,90),(7.6,1.2,-90),(7.6,-3.8,-90),(-8,11,20),(8,11,-20),(0,14,0),(-4.6,15,0),(5,15,0)]): casa(x,y,R(rz),4.6,3.4,2.9,C[k%5],Po[k%4],k+20,True)
    sol((.35,.6,-.75),.8,'#9fabf0',8); punto((-2.6,1.4,3.4),190,'#ffcf98',.5); punto((2.8,1.4,3.4),190,'#ffcf98',.5); H=zc(.4,-2.2); lu=luna((.5,-1.6,H-1.35),1.16,(R(8),0,R(14)),.30); punto((.5,-3.6,H-1.6),60,'#ffe6b0',.4); P_=[vecino(i+j,-2.75+1.35*i+.12*sn(i*3+j),-3.1-1.15*j,0,180+14*sn(i*2+j),None,som=(i+j)%4==1) for j in(0,1) for i in range(5)]
    for i,g in enumerate(P_[:10:2]): farolito(g,1,(.44,-.40,.12),20); g.mano(1,(.44,-.39,.31))
    m=mat('Est0','#ffd98a',.5,em=9); [estrella((x,y,zc(x,y)-.42),.17,m) for x,y in((-2.6,1.2),(2.9,2.6))]; K=Cam()
    ca=vecino(2,0,-5.6,0,0,.92)
    def an(t):
        for i,g in enumerate(P_): vida(g,t,i); g.cab.rotation_euler=(R(-32),0,R(6*sn(t+i)))
        vida(ca,t,3); u=ss(1.9,2.4,t); ca.root.rotation_euler[2]=R(172-140*u*0); ca.cab.rotation_euler=(R(-34),0,0); K.va(t/d,((.9,-9.6,1.3),(.25,-1,3.6),25),((.35,-7.6,2.4),(.40,-1,6.6),25),(0,-3,1.5+5*t/d),8,t=t,mano=.01)
    an.ex=.5; return an
@toma('T62')
def _(d):
    a,m=abuelo_ahi(True,pinos=260); a.root.location=(2.7,1.4,TOP+.1); K=Cam(); l=lia(); p=V((0,-3.0,TOP+.1)); l.root.location=p; dm=Domingo(); dm.root.scale=(1.1,)*3; dm.root.location=p+V((.80,-.05,0)); dm.root.rotation_euler[2]=R(-16); h=martillo(l.tor,1.15); sm=vac('Cas',(0,0,.21),dm.cab); loft('Ca',suaviza([(0,.15,.15,0),(.03,.142,.142,0),(.10,.11,.11,0),(.14,.04,.04,0)],14),pinta('Cascoa','#f2b63c',.4),sm,24)
    m.location=(-.40,-.27,.38)
    def an(t):
        vida(l,t,1.1); u=ss(.15,.55,t); l.root.rotation_euler[2]=R(-10); ps=V((-.48,-.20,.04)).lerp(V((-.50,-.24,.28)),u); l.mano(-1,ps,(-1,.3,-.4)); h.location=ps+V((-.02,-.03,.06*u)); h.rotation_euler=(R(170-172*u),R(-14*u),0); l.mano(1,(.27,-.10,.12),(1,.6,0)); l.cab.rotation_euler=(R(-6),R(5*u),R(4)); l.cejas(.4,.5); l.boc(1.3,.0,.085); w=pul(t,1.35,1.50,.07,.08); l.ojos[1][1].scale=(1+.15*w,1,max(.08,1-w)); gvida(dm,t); palas(dm,12*u); dm.cab.rotation_euler=(R(-10),0,0); a.mano(-1,(-.40,-.22,.34)); a.mano(1,(.56,-.24,.62+.05*sn(t*9)),(1,.2,-.3)); a.root.rotation_euler[2]=R(-20); vida(a,t,3)
        K.va(t/d,((-.8,-7.2,TOP+.75),(.22,-3,TOP+1.02),36),((-.5,-6.4,TOP+.65),(.20,-3,TOP+1.08),37),tuple(p+V((0,-.2,1.2))),5,t=t,mano=.01)
    an.ex=.05; return an
def cuarto():
    """el techo del cuarto del que está viendo el video, desde la cama"""
    mundo('#39427c',.22); z=2.75; m=pinta('Techo','#c9d2d8',.95,.08,1.2,.4); v=[];K_=48
    for i in range(K_): a=tau*i/K_; k=1/max(abs(cs(a)),abs(sn(a))); v+=[(.62*cs(a),.62*sn(a),z),(2.6*k*cs(a),3.0*k*sn(a),z)]
    malla('Tec',v,[(2*i,2*((i+1)%K_),2*((i+1)%K_)+1,2*i+1) for i in range(K_)],m,None,None,False); pa=pinta('Pared','#7fa0b4',.9,.10,1,.3)
    for x,y,w,h_ in((-2.6,0,.1,6),(2.6,0,.1,6),(0,3.0,5.2,.1),(0,-3.0,5.2,.1)): bl('Pr',(x,y,z/2),(w,h_,z),pa,None,.0)
    for y in(-2.0,1.75): bl('Vg',(0,y,z-.09),(5.2,.20,.20),madera('MadV','#6d4a35'),None,.03)
    h=vac('Tp',(0,-.60,z)); cil('TpD',(0,.60,.03),.605,.05,m,h,nu=56,bev=.01); toro('TpG',(0,0,z+.0),.625,.012,pinta('Grieta','#5a6470',.9),nu=64,nv=6)
    bl('Ve',(2.52,.9,1.7),(.08,1.2,1.3),mat('VenN','#9db4ff',.5,em=1.6),None,.02); [bl('Vm',(2.48,.9,1.7+q),(.1,1.35,.07),madera(),None,.01) for q in(-.68,0,.68)]; bl('Vm',(2.48,.9,1.7),(.1,.07,1.35),madera(),None,.01); cor=mat('Cort','#fff',.9,img=T+'cuadros.png',esc=(1.5,1.5)); 
    for s in(-1,1): vv=[(2.40+.05*sn(q*2.2),.9+s*(.55+.035*q),2.45-1.7*j/6) for j in range(7) for q in range(12)]; malla('Co',vv,rejilla(12,7,False),cor,None,[(q/11,j/6) for j in range(7) for q in range(12)])
    bl('Rop',(-2.05,1.9,1.05),(.9,1.6,2.1),madera('MadR','#8a5a3c'),None,.04); area((2.2,.9,1.7),(-.5,0,1.8),42,1.1,'#9db4ff')
    for i,(x,y) in enumerate([(-1.2,.9),(1.15,-1.1),(-1.3,-1.0),(1.3,.75),(.2,1.35),(-.5,-1.45)]): estrella((x,y,z-.02),.09,mat('Pega','#d8f5a0',.6,em=.7),None,(R(90),0,i))
    fo=vac('Foco',(-.95,-.25,z)); tubo('Fc',[(0,0,0),(0,0,-.45)],.012,mat('Neg','#26302f',.5),fo,nu=6); esfera('Fb',(0,0,-.53),(.055,.055,.075),mat('Bulbo','#e9e4d4',.15,coat=1),fo,nu=18,nv=12); return h,z,fo
@toma('T63')
def _(d):
    h,z,fo=cuarto(); K=Cam(); ts=tocs('T63',.22,.42); P_=polvo((0,0,z-.03),90,ts,esp=.42,cae=.9,c='#cfd2d4',r0=(.004,.012)); bl('Cob',(0,-1.6,.08),(1.9,1.4,.30),mat('Cobi','#fff',.9,img=T+'flores.png',esc=(1.5,1.5)),None,.12)
    def an(t):
        x=golpes(t,ts,15,10); h.location[2]=z+.018*x; h.rotation_euler[0]=R(-.8*x); fo.rotation_euler=(R(3*sn(t*2)+7*golpes(t,ts,3,2.2)),R(4*sn(t*1.6)),0); P_(t); s=.012*x; K.va(t/d,((.05,-1.55,.55),(.02,.30,z),20),((.03+s,-1.15,.62+s),(0,.12,z),22),(0,0,z),6,t=t,mano=.010)
    an.ex=.75; return an
@toma('T64')
def _(d):
    h,z,fo=cuarto(); K=Cam(); l=lia(); dm=Domingo(); hm=martillo(None,1); v=voz('T64'); ci=mat('CielB','#ffc684',1,em=1.05); esfera('Afu',(0,0,z+11),8.6,ci,nu=32,nv=20).visible_shadow=False; lz=spot((.1,.25,z+3.4),(0,-.2,0),0,'#ffd28a',34,.3); fr=punto((0,-.7,z-.55),0,'#ffd9a8',.3); ry=rayo((0,0,z),(0,-.1,.6),.60,.95,'#ffd590',.2,'RayoC'); mk=[k for k in lib._M['RayoC'].node_tree.nodes if k.type=='MATH' and k.operation=='MULTIPLY'][0]; l.root.rotation_mode='XYZ'
    def an(t):
        a=ss(.0,.42,t); h.rotation_euler[0]=R(118*a); lz.data.energy=900*a; fr.data.energy=26*a; mk.inputs[1].default_value=.20*a; u=ss(.28,.75,t); w=ss(v[1][0]-.1,v[1][0]+.15,t); q=ss(v[1][1]+.45,v[1][1]+.75,t)
        l.root.location=(.0,1.16-.10*u+.55*(1-u),z+.62-.44*u+.012*sn(t*2.5)); l.root.rotation_euler=(R(84),0,0); vida(l,t,1.6); l.cab.rotation_euler=(R(-4+4*w),R(7*sn(t*1.6)+9*q),R(4*sn(t*1.3))); l.boc(1.3,.75*pul(t,v[0][0]+.0,v[0][1],.1)*0,.09); l.cejas(.6+.5*w,.0); l.mira(0,.1); wi=pul(t,v[1][1]+.70,v[1][1]+.86,.07,.09); l.ojos[1][1].scale=(1+.15*wi,1,max(.08,1-wi))
        for s in(-1,1): l.mano(s,V((s*.50,-.20,.70)).lerp(V((s*.52,-.25,1.02)),u),(s,.3,-.3))
        for s,tr in l.trenzas: tr.rotation_euler=(R(-86+6*sn(t*3+s)),R(-s*6),0)
        k=ss(.8,1.15,t); dm.root.scale=(.95,)*3; dm.root.location=(.36,.92+.35*(1-k),z+.34-.16*k); dm.root.rotation_euler=(R(86),0,R(0)); gvida(dm,t); dm.cab.rotation_euler=(0,0,R(10*sn(t*2.2))); hm.location=(0,0,-50); fo.rotation_euler=(R(5*sn(t*2)),R(4*sn(t*1.6)),0); K.va(t/d,((.02,-1.15,.62),(0,.12,z),22),((.0,-.72,1.02),(0,.10,z),24),(0,0,z-.35),5,t=t,mano=.010)
    an.ex=.55; return an
