"""ver.py lugar salida ancho muestras x,y,z ax,ay,az lente [rap]"""
import sys,time
from lib import *; import lib
S=limpiar(); lib.S=S
import personajes,lugares,criatura,real; personajes.S=lugares.S=criatura.S=real.S=S
import calle as K; from real import *
lug,sal,w,spp=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); a=[[float(x) for x in q.split(',')] for q in sys.argv[5:7]]; le=float(sys.argv[7]); rap='rap' in sys.argv
t=time.time()
if lug=='calle': K.calle(rap); cielo(34,128,.13,.62,1.0,2.2,4.6,'#ffdcb0'); EX=-.15
if lug=='cedeno':
    import cedeno2 as C2; C2.cedeno2(rap); C2.luz_tarde(); area((-1.9,-4.0,2.6),(-.05,0,1.0),120,2.6,'#ffe2c8'); EX=.05
if lug=='puente':
    import puente_real as PR; PR.puente_real(rap); cielo(30,140,.13,.6,1.0,2.2,4.6,'#ffdcb0'); EX=-.1
print('armado',round(time.time()-t,1),len(S.collection.objects),flush=True)
cam=D.cameras.new('Cam'); cam.sensor_fit='VERTICAL'; cam.sensor_height=36; cam.clip_end=30000; CO=D.objects.new('Cam',cam); S.collection.objects.link(CO); S.camera=CO; CO.location=a[0]; CO.rotation_euler=(V(a[1])-V(a[0])).to_track_quat('-Z','Y').to_euler(); cam.lens=le
S.render.engine='CYCLES'; c=S.cycles; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.max_bounces=5; c.diffuse_bounces=2; c.glossy_bounces=3; c.transparent_max_bounces=8; c.sample_clamp_indirect=4
r=S.render; r.resolution_x=w; r.resolution_y=w*16//9; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - High Contrast'; S.view_settings.exposure=EX; r.filepath=sal; r.image_settings.file_format='PNG'
bpy.ops.render.render(write_still=True); print('LISTO',round(time.time()-t,1),flush=True)
