../v/bin/python - <<'P'
import json,glob,os
B={};T={}
for f in glob.glob('calc/*.json'): j=json.load(open(f)); i=os.path.basename(f)[:-5]; B[i]=j['b']; T[i]=j['t']
C={os.path.basename(f)[:-5]:json.load(open(f)) for f in glob.glob('calc/*.cama')}; json.dump(C,open('cama_k.json','w')); json.dump(B,open('brazos_k.json','w')); json.dump(T,open('trenzas_k.json','w')); print(len(B),'tomas')
P
