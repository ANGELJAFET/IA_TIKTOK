"""Tomas nuevas del video largo: el paso del gancho al cielo pintado y el puente entre las dos historias."""
from base3 import *
from tomas_c import dia_,pon,domi,lia_nota,paloma
from tomas_b import domo_afuera,TOP
def piso_domo(x,y,de=16):
    """altura real del domo en ese punto"""
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); z=-99
    for o in lib.S.collection.objects:
        if o.type=='MESH' and o.name.startswith('CuT'):
            M=o.matrix_world.inverted(); ok,p,_,_=o.evaluated_get(dg).ray_cast(M@V((x,y,de)),(M.to_3x3()@V((0,0,-1))).normalized())
            if ok: z=max(z,(o.matrix_world@p).z)
    return z
TT=[voz('N02')[-1][1]+.25+.42*k for k in range(3)]   # golpes de N02, después de la frase
@toma('N01')
def _(d):
    dia(); K=Cam(); l=lia(); l.root.location=(-1.55,-4.3,0); l.root.rotation_euler[2]=R(24); dm=Domingo(); dm.root.location=(-2.55,-4.0,0); dm.root.rotation_euler[2]=R(30); dm.root.scale=(1.1,)*3; P_=[vecino(1,2.3,-1.2,0,-60),vecino(3,3.2,-1.7,0,100)]
    def an(t):
        a=ss(.5,1.3,t); vida(l,t); l.cab.rotation_euler=(R(-30*a),0,R(-8*a)); l.mira(.1*a,.9*a); l.cejas(.3+.5*a,-.3); l.boc(.8,.25*a,.06); gvida(dm,t); dm.cab.rotation_euler=(R(-26*a),0,0)
        for i,g in enumerate(P_): vida(g,t,i+2); g.cab.rotation_euler=(R(3*sn(t*2+i)),0,R(6*sn(t*1.4+i)))
        K.va(ss(.35,d*.92,t),((-.35,-7.7,1.25),(-.55,0,1.70),30),((-.1,-8.0,2.6),(.1,-.5,8.2),25),(-1.4,-4.3,1.2),5,t=t,mano=.008,lin_=True)
    an.ex=.08; return an
@toma('N02')
def _(d):
    g,h=domo_afuera(pinos=300); volcan(70,330,100,84); cartel(None,(2.55,.75,TOP-.18),'ANTIGUA',2.6,R(-10)); K=Cam(); l=lia(); X=(-1.98,.05); l.root.location=(X[0],X[1],piso_domo(*X)+.02); l.root.rotation_euler[2]=R(68); l.pie(-1,(-.15,.24,.02)); l.pie(1,(.15,-.20,.02)); l.cad.location[2]=.25; m=martillo(l.tor,.9); dm=Domingo(); zd=piso_domo(-2.35,-1.15)+.02; dm.root.location=(-2.35,-1.15,zd); dm.root.rotation_euler[2]=R(38); dm.root.scale=(1.1,)*3; area((-3,-9,16),(-1,0,12.5),260,5,'#ffe0c0'); P_=polvo((-1.30,.2,TOP+.22),40,TT,esp=.12,cae=3,c='#f4f7fb',r0=(.008,.022))
    def an(t):
        x=sum(pul(t,q-.02,q+.03,.18,.20) for q in TT); vida(l,t); l.tor.rotation_euler=(R(14+13*x),0,0); l.cab.rotation_euler=(R(8),0,R(-4)); l.mira(0,-.5); l.cejas(.3,.3); l.boc(.7,.1,.06); p=V((.25,-.38,.50)).lerp(V((.13,-.50,.0)),x); l.mano(1,p,(1,.3,.1)); m.location=p+V((0,-.02,0)); m.rotation_euler=(R(18+84*x),0,0); l.mano(-1,(-.24,-.36,.02),(-1,.2,-.2)); P_(t); h.rotation_euler[0]=R(-.8*abs(golpes(t,TT,9,8))); gvida(dm,t); j=sum(pul(t,q,q+.05,.04,.16) for q in TT); palas(dm,30*j); dm.root.location[2]=zd+.05*j; dm.cab.rotation_euler=(R(4),0,R(-8)); K.va(t/d,((-2.0,-6.6,TOP+1.25),(.30,.2,TOP+.80),34),((-1.6,-5.6,TOP+1.1),(.15,.2,TOP+.76),35),(-1.4,0,TOP+.7),4,t=t,mano=.01)
    an.ex=.0; return an
@toma('N03')
def _(d):
    dia_(hora=4.35); K=Cam(); l=lia(); b=berta(); dm=domi(0,0); y0=3.25; V_=[vecino(1,-1.85,5.6,.13,20),vecino(4,1.95,7.2,.13,-30)]
    def an(t):
        y=y0-.80*t; pon(l,-.15,y,0); camina(l,t,2.7,.18,.08); l.cab.rotation_euler=(R(-4),0,R(10*sn(t*1.5))); l.mira(.5*sn(t*1.5),.2); l.boc(1.1,.3,.075); l.cejas(.5,-.3); l.parp(pul(t,1.6,1.67,.06)); pon(b,1.34,y+.45,0); camina(b,t+.25,2.2,.16,.07,manos=False); [b.mano(s,(s*.60,-.04+.05*s*sn(t*7),.16)) for s in(-1,1)]; b.cab.rotation_euler=(R(-3),0,R(-12)); b.boc(.8,.1,.085); b.cejas(.3,.2); pon(dm,-1.05,y-.15,0); gcamina(dm,t,6); dm.cab.rotation_euler[2]=R(14*sn(t*2)); palas(dm,8+6*abs(sn(t*9)))
        for i,q in enumerate(V_): vida(q,t,i); q.mano(-1,(-.56,-.14,.66+.06*sn(t*9+i)),(-1,.2,0)); q.boc(1,.3,.07)
        K.va(t/d,((.9,-5.8,1.5),(.10,1.6,1.25),32),((.5,-5.4,1.35),(.06,0,1.22),32),(0,y,1.1),6,t=t,mano=.01)
    return an
@toma('N04')
def _(d):
    dia_(hora=1.2,luz=1.05); K=Cam(); l=pon(lia(),-.95,-3.6,172); dm=domi(-.05,-3.35,176); W=[voz('N04')[0][1],voz('N04')[-1][0]]; P_=[paloma((0,0,-60),0,30,1) for _ in range(6)]; so=[o for o in lib.S.collection.objects if o.name.startswith('Sol')][0]; e0=so.data.energy; bg=lib.S.world.node_tree.nodes['Background']; b0=bg.inputs[1].default_value
    def an(t):
        a=ss(.2,.8,t); vida(l,t); l.cab.rotation_euler=(R(-28*a),0,R(6*sn(t))); [l.mano(s,V((s*.33,-.05,.05)).lerp(V((s*.46,-.10,.40)),a),(s,.3,-.4)) for s in(-1,1)]; gvida(dm,t); dm.cab.rotation_euler=(R(-28*a),0,R(6*sn(t*2)))
        for i,(p,A) in enumerate(P_): q=t-.35-.13*i; p.location=(-2.6+1.7*q+.4*(i%3),.8+.7*i,4.7+.30*i+.45*q) if q>0 else (0,0,-60); p.rotation_euler=(R(10),0,R(76)); [setattr(o,'rotation_euler',(0,R(-s*(20+42*sn(t*24+i*2))),0)) for s,o in A]
        k=1-.45*ss(W[1]+.0,W[1]+.55,t); so.data.energy=e0*k; bg.inputs[1].default_value=b0*(.45+.55*k); K.va(t/d,((.55,-7.6,1.0),(.1,0,2.4),25),((.35,-7.0,.95),(.05,0,3.7),24),(-.8,-3.6,1.3),6,t=t,mano=.006)
    return an
@toma('N05')
def _(d):
    dia_(hora=2.5); K=Cam(); g=pon(lia(),-.55,-3.9,14); lia_nota(g,al=.05); dm=domi(.45,-3.6,-40); dm.mira(-.8,.2)
    def an(t):
        vida(g,t,2); u=ss(.7,1.1,t); pon(g,-.55,-3.9,14,.045,(20-22*u,-4,-4),(0,-.9+1.0*u),(1.0,-.9),(-.5,.1+.3*u,.04)); gvida(dm,t); dm.cab.rotation_euler=(R(-4),0,R(-34)); K.va(t/d,((.75,-7.0,1.5),(-.12,-3.8,1.06),40),((.55,-6.4,1.42),(-.18,-3.8,1.08),42),(-.5,-4.35,1.1),3.4,t=t,mano=.006)
    return an
