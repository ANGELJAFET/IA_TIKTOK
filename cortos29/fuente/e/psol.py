import sys
from tomas_g import *
i=int(sys.argv[1]); a,b,c,em=[('#ffc400','#ffe000','#ff9000',2.0),('#ffd800','#fff000','#ffa000',2.4),('#ffd000','#ffee00','#ff8a00',1.2),('#ffe000','#fff600','#ffb000',4.)][i]
import tomas_g
limpiar(); N(.9,.5,.70); s=Solecito((0,-4.4,.06),.3,em,60)
for m in D.materials:
    if m.name.startswith('SolH'):
        t=m.node_tree; mx=[n for n in t.nodes if n.type=='MIX']; 
        for n in mx:
            for k,h in((6,None),(7,None)):
                v=tuple(round(x,3) for x in n.inputs[k].default_value)
                for o,h in(('#ffa200',a),('#ffbe14',b),('#ff6a00',c)):
                    if v==tuple(round(x,3) for x in lin(o)): n.inputs[k].default_value=lin(h)
K=Cam(); K.pon((0,-7,.7),(0,-4,.45),45); tomas_g._listo(f'../out/ps{i}.png',300,360,12)
