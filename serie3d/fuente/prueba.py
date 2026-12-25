from lib import *; import lib,time
S=limpiar(); lib.S=S; import elenco; elenco.S=S
from elenco import *
q=sys.argv[1]; vista=sys.argv[2] if len(sys.argv)>2 else 'f'
g={'chepe':chepe,'maynor':maynor,'karla':karla,'mercedes':mercedes}[q]()
rz={'f':0,'t':-35,'p':-90}[vista]; ex=sys.argv[3] if len(sys.argv)>3 else 'neutro'
K={'neutro':dict(),'habla':dict(boca=(.8,.2,0,0),lid=(0,0,0),ceja=(.008,-6),R_=dict(pos=(-.12,-.34,.22),dedos=(.2,-.6,1),palma=(1,0,.2),forma='suelta')),'enojo':dict(boca=(.7,-.8,0,0),lid=(-14,6,-14),ceja=(-.012,18),R_=dict(pos=(-.30,-.38,.32),dedos=(-.5,-1,.1),palma=(0,0,-1),forma='punta')),'triste':dict(boca=(0,-.8,0,0),lid=(-12,0,14),ceja=(.004,-20),mira=(0,-12))}[ex]
g.pon(1,(0,0,0,rz),**K)
mundo('#cfe4f5',.5); area((-2,-3,3.4),(0,0,1.3),110,1.4,'#fff0d8'); area((2.6,-2,2),(0,0,1.3),40,2,'#cfe0ff'); area((1.5,2.2,2.8),(0,0,1.5),70,1,'#ffe2b8'); plano('F',(0,3,1),14,10,mat('Fondo','#8fc9bd',.9)); plano('S',(0,0,0),14,14,mat('Suelo','#c9b18a',.9),rot=(0,0,0))
def cam(loc,al,lens):
    c=D.cameras.new('c'); o=D.objects.new('c',c); S.collection.objects.link(o); c.lens=lens; o.location=loc; o.rotation_euler=(V(al)-V(loc)).to_track_quat('-Z','Y').to_euler(); S.camera=o
S.render.engine='CYCLES'; S.cycles.samples=24; S.cycles.use_denoising=True; S.cycles.max_bounces=3; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.render.resolution_x=480; S.render.resolution_y=640; S.render.film_transparent=False
if '--cuerpo' in sys.argv: cam((0,-5.2,1.1),(0,0,.98),62)
else: cam((0,-2.6,1.55),(0,0,1.47),75)
a=time.time(); S.render.filepath=f'/home/user/s3d/p_{q}_{vista}_{ex}.png'; bpy.ops.render.render(write_still=True); print('T',time.time()-a)
