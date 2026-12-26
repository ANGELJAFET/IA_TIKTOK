import sys,time
from lib import *; import lib
S=limpiar(); lib.S=S; import personajes,criatura,real; personajes.S=criatura.S=real.S=S
from real import *
q,sal,w,h,spp=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]); t0=time.time(); EX=.2
cam=D.cameras.new('C'); cam.sensor_fit='VERTICAL'; cam.sensor_height=36; CO=D.objects.new('C',cam); S.collection.objects.link(CO); S.camera=CO; cam.clip_end=9000
def C(l,a,f): CO.location=l; CO.rotation_euler=(V(a)-V(l)).to_track_quat('-Z','Y').to_euler(); cam.lens=f
exec(open('pruebas/'+q+'.py').read())
S.render.engine='CYCLES'; c=S.cycles; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.max_bounces=5; c.diffuse_bounces=2; c.glossy_bounces=2; c.transparent_max_bounces=12; c.sample_clamp_indirect=4; r=S.render; r.resolution_x=w; r.resolution_y=h; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=EX; r.filepath=sal; print('armado',round(time.time()-t0,1),flush=True); bpy.ops.render.render(write_still=True); print('LISTO',round(time.time()-t0,1))
