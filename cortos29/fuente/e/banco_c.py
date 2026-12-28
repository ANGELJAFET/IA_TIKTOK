"""banco_c.py toma cuadro carpeta: segundos por cuadro con distintos ajustes"""
import sys; n,f,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]; sys.argv=['x']
from tomas_c import *; import base3,time,render as RR
os.makedirs(out,exist_ok=True); limpiar(); random.seed(1); an=REG[n](DU[n]); S=lib.S; S.render.use_persistent_data=True; ex=getattr(an,'ex',0); c=S.cycles
CF=[('ref',16,.03,(5,3,2,2),'HIGH','ACCURATE'),('ref',16,.03,(5,3,2,2),'HIGH','ACCURATE'),('reb',16,.03,(3,2,1,2),'HIGH','ACCURATE'),('umb',16,.08,(3,2,1,2),'HIGH','ACCURATE'),('m8',8,.05,(3,2,1,2),'HIGH','ACCURATE'),('m8bal',8,.05,(3,2,1,2),'BALANCED','FAST'),('m6',6,.05,(3,2,1,2),'BALANCED','FAST'),('m1',1,.05,(3,2,1,2),'BALANCED','FAST')]
an(f/24); listo=RR.listo; src=open('render.py').read()
for k,(nm,sp,th,bo,ql,pf) in enumerate(CF):
    g=(f+(k%2))/24; an(f/24); S.frame_current=1; bpy.context.view_layer.update(); w,h=720,1280
    c.samples=sp; S.render.engine='CYCLES'
    body=src[src.index('def listo'):src.index('def spot')].replace('.03;',f'{th};').replace('c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=2; c.transmission_bounces=2',f'c.max_bounces={bo[0]}; c.diffuse_bounces={bo[1]}; c.glossy_bounces={bo[2]}; c.transmission_bounces={bo[3]}; c.denoising_quality="{ql}"; c.denoising_prefilter="{pf}"'); ns=dict(vars(RR)); exec(body,ns); t=time.time(); ns['listo'](f'{out}/{n}_{k}{nm}.png',w,h,sp,ex); print('BANCO',n,nm,sp,th,bo,ql,round(time.time()-t,1),flush=True)
