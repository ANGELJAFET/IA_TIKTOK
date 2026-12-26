import sys
from elenco3 import *
def cam(loc,al,lens=30,f=None,ap=2.8,roll=0):
    S=lib.S; c=D.cameras.new('C'); o=D.objects.new('C',c); S.collection.objects.link(o); o.location=loc; q=(V(al)-V(loc)).to_track_quat('-Z','Y'); o.rotation_euler=(q.to_matrix()@Matrix.Rotation(R(roll),3,'Z')).to_euler(); c.sensor_fit='VERTICAL'; c.clip_end=6000; c.clip_start=.03; c.sensor_height=36; c.lens=lens; S.camera=o
    if f: c.dof.use_dof=True; c.dof.focus_distance=(V(f)-V(loc)).length; c.dof.aperture_fstop=ap
    return o
def listo(sal,w,h,n,ex=0,look='AgX - Medium High Contrast'):
    S=lib.S; S.render.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=n; c.use_adaptive_sampling=True; c.adaptive_threshold=.05; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=3; c.diffuse_bounces=2; c.glossy_bounces=1; c.transmission_bounces=2; c.caustics_reflective=c.caustics_refractive=False; c.sample_clamp_indirect=4
    if S.world: S.world.cycles.sampling_method='MANUAL'; S.world.cycles.sample_map_resolution=256   # sin esto recalcula el cielo entero en cada cuadro
    S.render.resolution_x,S.render.resolution_y=w,h; S.render.resolution_percentage=100; S.view_settings.view_transform='AgX'; S.view_settings.look=look; S.view_settings.exposure=ex; S.render.filepath=os.path.abspath(sal); S.render.image_settings.file_format='PNG'
    import time; t=time.time(); bpy.ops.render.render(write_still=True); print('LISTO',sal,round(time.time()-t,1),flush=True)
def spot(loc,al,e,c,ang=50,r=.3,mezcla=.6):
    l=D.lights.new('Sp','SPOT'); l.energy=e; l.color=lin(c)[:3]; l.spot_size=R(ang); l.spot_blend=mezcla; l.shadow_soft_size=r; o=D.objects.new('Sp',l); lib.S.collection.objects.link(o); o.location=loc; o.rotation_euler=(V(al)-V(loc)).to_track_quat('-Z','Y').to_euler(); return o
def punto(loc,e,c,r=.1,p=None):
    l=D.lights.new('Pt','POINT'); l.energy=e; l.color=lin(c)[:3]; l.shadow_soft_size=r; o=D.objects.new('Pt',l); lib.S.collection.objects.link(o); o.location=loc; o.parent=p; return o
