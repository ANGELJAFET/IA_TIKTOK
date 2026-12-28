"""la foto vieja de doña Berta y don Julián, jóvenes"""
from motor_e import *
limpiar(); random.seed(1); lib.FALDA=True; mundo('#d9c9a8',.9); bl('Pared',(0,1.2,1.5),(6,.1,5),pinta('ParF','#bfae88',.95,.1,2,.3),None,0); area((-2,-4,3.5),(0,0,1.2),260,2,'#fff0d8'); area((3,-3,2),(0,0,1.),80,3,'#ffe2c0')
b=berta(); [setattr(o,'hide_render',True) for o in b.root.children_recursive if o.name.split('.')[0] in('Lla','Lk','Lt','Len')]; b.root.location=(.47,0,0); b.cejas(.5,-.3); b.boc(1.,.25,.085); b.cab.rotation_euler=(0,R(-7),R(-8)); b.mano(-1,(-.34,-.18,.02)); b.mano(1,(.40,-.10,.0)); b.parp(.0)
j=julian(); j.root.location=(-.56,.05,0); j.cejas(.6,-.4); j.boc(1.,.1,.08); j.cab.rotation_euler=(0,R(7),R(8)); j.mano(1,(.38,-.16,.10)); j.mano(-1,(-.33,-.05,.0))
c=cam((0,-4.6,1.25),(-.02,0,1.0),62); fino(); EXA[0]=.2; MK._R.listo('foto_c.png',560,720,24,.2,'AgX - Base Contrast')
from PIL import Image; import numpy as np
x=np.asarray(Image.open('foto_c.png').convert('L')).astype(float)/255; x=np.clip((x-.05)*1.12,0,1)**.9; h,w=x.shape; yy,xx=np.mgrid[0:h,0:w]; v=1-.45*np.clip(((xx/w-.5)**2+(yy/h-.5)**2)*2.6-.15,0,1); x=x*v; a=np.array([.17,.10,.05]); b_=np.array([.98,.90,.74]); o=a+(b_-a)*x[...,None]; o+=np.random.default_rng(1).normal(0,.02,(h,w,1)); Image.fromarray((np.clip(o,0,1)*255).astype('uint8')).save('tex/foto_eco.png')
