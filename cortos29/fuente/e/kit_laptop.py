"""guarda la toma A03 (la calle completa) como .blend con todo adentro"""
import sys; sys.argv=['x']
from tomas_c import *; from render import listo
limpiar(); random.seed(1); an=REG['A03'](DU['A03']); S=lib.S
listo('/tmp/kit_prueba.png',90,160,1,0)
cam=S.camera
for k,t in enumerate((.9,1.0,1.1)):
    an(t); bpy.context.view_layer.update(); f=k+1
    cam.keyframe_insert('location',frame=f); cam.keyframe_insert('rotation_euler',frame=f)
S.frame_start,S.frame_end=1,3; S.frame_set(2); S.render.resolution_x,S.render.resolution_y=1080,1920; S.cycles.samples=8; S.render.use_persistent_data=True; S.render.filepath='//cuadro_'
for i in D.images:
    if i.source=='FILE' and not i.packed_file:
        try: i.pack()
        except Exception as e: print('NOPACK',i.name,e)
for f in D.fonts:
    if f.filepath not in('','<builtin>'): f.pack()
bpy.ops.wm.save_as_mainfile(filepath='/mnt/project-files/prueba-laptop/calle_prueba.blend',compress=True); print('KIT ok')
