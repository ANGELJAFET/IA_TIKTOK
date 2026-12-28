"""python uno.py i N salida : dibuja una de cada N de la lista cuadros.json"""
import sys,os,json,time; AQ=os.path.dirname(os.path.abspath(__file__)); i,N,S=int(sys.argv[1]),int(sys.argv[2]),os.path.abspath(sys.argv[3]); L=json.load(open(AQ+'/cuadros.json'))[i::N]; os.chdir(AQ); sys.path.insert(0,AQ); os.makedirs(S,exist_ok=True)
import tomas2 as m,plano,bpy; P=None; t=time.time()
for f in L:
    P=P or m.Pel(f); s=m.M.S; s.cycles.device='CPU'; plano.Dib.CU[:]=[f,0]; P.cuadro(f); bpy.context.view_layer.update(); s.render.filepath=f'{S}/{f:04d}.png'; bpy.ops.render.render(write_still=True); print('LISTO',f,round(time.time()-t),flush=True)
