"""miniatura: Lía en su cama, en media calle, un ojo abierto y una sombra enorme. python miniatura_k.py salida.png W,H,MUESTRAS"""
import sys,os
import motor_k
from motor_k import *
def escena():
    motor_k.CUR[0]='H02'; NOCHE(ex=1.25,k=.5); L=Durm(lia(),1.55,-4.25,0,.03,1.0,None,('#3f8f8a','#f3e6c8')); g=L.g; L.pon(.7,0,(0.,1.),-3,(-.55,.30,.055),cab=44,oj=(-.75,.75),cej=(1.1,-.9))
    from escenas_c import casa_suelta
    c=casa_suelta(17.,5.6,'rosa',2,'v',1.0); c.location=(5.0,-2.55,.0)
    k=Cangrejo(1.); h=k.pz[0][2]; mo=k.pz[0][3]; h.parent=None; [setattr(o,'hide_render',True) for o in k.root.children_recursive]; mo.rotation_euler[1]=R(-58)
    e=2.7; z=V((.80,0,-.60)).normalized(); y=V((0,1,0)); x=y.cross(z); AN=float(os.environ.get('ANG','0')); x,y=x*cs(R(AN))+y*sn(R(AN)),y*cs(R(AN))-x*sn(R(AN)); h.rotation_mode='QUATERNION'; h.rotation_quaternion=Matrix((x,y,z)).transposed().to_quaternion(); h.scale=(e,)*3; h.location=(-.55,-7.2,2.74); fuera(h)
    br=tubo('Bz',[V(h.location)+z*.05,V(h.location)-z*.5,V(h.location)-z*1.0+V((-.3,0,-.5)),V(h.location)-z*1.1+V((-.5,0,-1.6))],[.2,.17,.2,.24],k.m,None,nu=16); br.visible_camera=False
    q=spot((-.4,-12.2,2.6),(.2,-2.5,2.1),2600,'#ffd9a0',52,.25); q.data.shadow_soft_size=.05
    area((3,-10,6),(1,-3,1),70,5,'#9fb4f2'); spot((3.0,-7.2,2.6),(1.55,-3.7,1.1),110,'#ffe0b8',16,.6)
    cam((.95,-6.75,2.95),(.66,-3.3,1.42),46,(1.55,-3.6,1.2),7)
    if os.environ.get('VER'): [setattr(o,'visible_camera',True) for o in [h,br]+list(h.children_recursive)]; cam((-.4,-12.2,2.6),(.2,-2.5,2.1),30,(-.75,-7.2,2.75),8)
    return g
if __name__=='__main__':
    sal=sys.argv[1]; w,h,n=map(int,(sys.argv[2] if len(sys.argv)>2 else '640,360,8').split(',')); limpiar(); random.seed(1); lib.FALDA=True; escena(); bpy.context.view_layer.update(); B3.fino(); B3.listo(sal,w,h,n,0)
