"""En la laptop: cada lugar se arma igual y los dibujos salen de mallas_*.npz"""
import os,json; AQ=os.path.dirname(os.path.abspath(__file__)); import numpy as np, bpy, base_m as B, plano
from mathutils import Vector as V, Matrix; Z=[]
class M: S=None
def desempaca(z,q):
    es,z0=z[q+'e']; S=lambda k:np.cumsum(z[q+k].astype(np.int64)); v=np.c_[S('x')*es,S('y')*es,S('z')*.0005+z0]; a=S('a'); return v,np.c_[a,a+z[q+'b'],a+z[q+'d']].astype(np.int32),z[q+'p'][S('c')]
def pon(s,dib,pie,cam,girar=0,esc=1.,eps=.0005,eje=None):
    if not Z:
        for k in range(4): z=np.load(os.path.join(AQ,f'mallas_{k}.npz')); Z.append((z,set(z.files)))
    q=f'{plano.Dib.CU[0]}|{s.o.name}|'; z=next((z for z,n in Z if q+'z' in n),None)
    if z is None: s.fuera(); return
    v,t,c=desempaca(z,q); vie=s.o.data; me=bpy.data.meshes.new('Mu'); me.vertices.add(len(v)); me.vertices.foreach_set('co',v.astype(np.float32).ravel()); me.loops.add(len(t)*3); me.loops.foreach_set('vertex_index',t.ravel()); me.polygons.add(len(t)); me.polygons.foreach_set('loop_start',np.arange(len(t))*3); a=me.color_attributes.new('col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[c,np.ones(len(c))].astype(np.float32).ravel()); me.update(); me.materials.append(s.m); s.o.data=me; bpy.data.meshes.remove(vie)
    r=cam.matrix_world.to_3x3()@V((1,0,0)); r.z=0; r.normalize(); u=V((0,0,1)); n=r.cross(u); s.o.matrix_world=Matrix.Translation(pie)@Matrix((r,u,n)).transposed().to_4x4()@Matrix.Scale(esc,4); s.o.hide_render=False
B.Plano3.pon=pon; import tomas_b as T
class Pel:
    def __init__(s,f0): J=json.load(open(os.path.join(AQ,'trabajo.json'))); s.p=T.Pel((J['ancho'],J['alto'],J['muestras'])); plano.Dib.CU[:]=[f0,0]; s.p.cuadro(f0); M.S=B.G.S; M.S.cycles.adaptive_threshold=J['umbral']; M.S.cycles.denoising_quality='HIGH'; M.S.render.image_settings.file_format='PNG'; M.S.render.image_settings.compression=20
    def cuadro(s,f): s.p.cuadro(f)
