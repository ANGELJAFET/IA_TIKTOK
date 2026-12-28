"""brazos y trenzas de cada toma: python calc_k.py ID ...  → calc/ID.json"""
import sys,json,os
import motor_k
from motor_k import *
for f in ('tomas_k1','tomas_k2','tomas_k3','tomas_k4','tomas_k5'): __import__(f)
os.makedirs('calc',exist_ok=True)
D_={a:(c-b)/24 for a,b,c in json.load(open('tiempos.json'))['tomas']}
for id_ in sys.argv[1:]:
    try:
        motor_k.BRAZ_K.pop(id_,None); motor_k.TREN_K.pop(id_,None); limpiar(); random.seed(1); lib.FALDA=True; bn=REG[id_](D_[id_]); b=TC.calcula_brazos(bn.crudo,D_[id_],bn.GN); motor_k.BRAZ_K[id_]=b; T=bn.T_; T.calcula(); json.dump({'b':b,'t':{k:list(map(float,v)) for k,v in T.of.items()}},open(f'calc/{id_}.json','w')); print(id_,{k:{s:v[4:] for s,v in q.items()} for k,q in b.items()},T.of,flush=True)
    except Exception as e:
        import traceback; print('ERR',id_,traceback.format_exc()[-400:],flush=True)
