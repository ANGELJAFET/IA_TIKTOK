import sys
from lib import *; import lib
S=limpiar(); lib.S=S; import personajes,criatura,real; personajes.S=criatura.S=real.S=S
from colibri import *; import calle as K,elenco
q,sal,w,spp=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
mundo('#d5e9f5',.6); area((-2.4,-3.4,3.4),(0,0,1.0),150,1.6,'#fff0d8'); area((3,-2.4,2),(0,0,1.0),55,2,'#d6e4ff'); area((1.5,2.0,3.0),(0,0,1.1),110,1.2,'#ffe2b8')
v=[];N=40
for i in range(N): a=R(90)*i/(N-1); v+=[(-9,2+1.5*sn(a),1.5-1.5*cs(a)),(9,2+1.5*sn(a),1.5-1.5*cs(a))]
v=[(-9,-8,0),(9,-8,0)]+v+[(-9,3.5,10),(9,3.5,10)]; malla('Cic',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(v)//2-1)],mat('Fondo','#f4d9b4',.9))
cam=D.cameras.new('C'); cam.sensor_fit='VERTICAL'; cam.sensor_height=36; CO=D.objects.new('C',cam); S.collection.objects.link(CO); S.camera=CO
def C(l,a,f): CO.location=l; CO.rotation_euler=(V(a)-V(l)).to_track_quat('-Z','Y').to_euler(); cam.lens=f
H=w*16//9; S.frame_set(5)
if q=='coli':
    a=Colibri(1.6); a.pon((-.30,0,.02,-14),mira=(4,2),pico=.6,ceja=(.008,-8)); b=Colibri(1.6); b.pon((.34,.1,.55,20),lean=(-14,0,0),cab=(10,0,0),mira=(-4,0),pico=.3,ceja=(.008,-8),vuela=1,t=5/24,f=5); C((.05,-4.4,.85),(.03,0,.62),80); S.render.use_motion_blur=True; S.render.motion_blur_shutter=.35
elif q=='novia': g=novia(); g.pon(1,(0,0,0,5),cab=(0,3,-4),mira=(2,0),boca=(.0,.9,0,0),ceja=(.004,-4)); C((0,-5.4,1.2),(0,0,.90),78)
elif q=='chepe': g=elenco.chepe(); domingo(g); r_=ramo(1.2); g.pon(1,(0,0,0,5),mira=(2,0),boca=(.2,.8,0,0),ceja=(.004,-4),R_=dict(pos=(-.05,-.33,.20),dedos=(.7,-.5,.4),palma=(.5,.8,.1),forma='toma',polo=(-1,.3,-.6))); T,de,pa=g.mw[-1]; r_.location=T+de*.07+pa*.05; r_.rotation_euler=(R(12),0,0); C((0,-5.4,1.2),(0,0,.95),78)
elif q=='moto': K.mototaxi(); C((-2.6,-4.6,1.7),(0,0,.95),60)
S.render.engine='CYCLES'; c=S.cycles; c.samples=spp; c.use_denoising=True; r=S.render; r.resolution_x=w; r.resolution_y=H if q!='moto' else w; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.42; r.filepath=sal; bpy.ops.render.render(write_still=True); print('LISTO')
