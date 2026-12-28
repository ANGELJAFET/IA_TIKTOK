import sys,re
src=open('escenas_c.py').read(); esc=sys.argv[1]
i=src.index("if __name__") if "if __name__" in src else None
exec(compile(src[:i],'escenas_c.py','exec'))
limpiar(); random.seed(1); lib.FALDA=True; globals()['e_'+esc](); trenzas_libres()
bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
def arr(o):
    L=[]
    while o: L.append(o.name.split('.')[0]); o=o.parent
    return L
T=[];O=[]
for o in lib.S.collection.objects:
    if o.type!='MESH' or o.hide_render: continue
    L=arr(o)
    if not any(q.startswith('Lia') or q in('Tre','CamaC') for q in L): continue
    e=o.evaluated_get(dg); me=e.to_mesh(); M=o.matrix_world; b=BVHTree.FromPolygons([M@v.co for v in me.vertices],[tuple(p.vertices) for p in me.polygons]); e.to_mesh_clear()
    (T if 'Tre' in L else O).append((o.name,L,b))
print(esc,'trenzas',len(T),'resto',len(O))
for a,_,x in T:
    for c,L,y in O:
        k=x.overlap(y)
        if k and not(c in('Cas',) or c.startswith('Ore') or (c.startswith('Cab') and a in('Tz','Tz.001','Tz.006','Tz.007'))): print('CRUCE',esc,a,c,L[1:4],len(k))
