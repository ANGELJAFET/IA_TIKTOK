"""los tiempos de un corto 3D en el formato que usa son_m.py"""
import json,os,re
AQ=os.path.dirname(os.path.abspath(__file__)); TI=json.load(open(AQ+'/tiempos.json')); PAL=TI['palabras']; FR=[(f[1],f[2],f[3]) for f in TI['frases']]; ini=[f[0] for f in FR]; fin=[f[1] for f in FR]; NF=round(TI['dur']*24); DUR=NF/24; NOM=[t[0] for t in TI['tomas']]; CORTES=[t[1]/24 for t in TI['tomas']]+[DUR]
def W(x,i=0,n=0): L=[p for p in PAL if re.sub(r'[^\wáéíóúñ]','',p[2].lower())==x and p[0]>=ini[i]-.02]; assert L,(x,i); return L[n][0]
def F(id_,k=0): return [f for f in TI['frases'] if f[4]==id_][k][1]
def FF(id_,k=-1): return [f for f in TI['frases'] if f[4]==id_][k][2]
def P(id_,x): a,b=dict((t[0],(t[1]/24,t[2]/24)) for t in TI['tomas'])[id_]; return next(p[0] for p in PAL if a-.01<=p[0]<b and x in p[2].lower())
def toma(t): i=max(k for k in range(len(NOM)) if t>=CORTES[k]-1e-6); return i,NOM[i],CORTES[i],CORTES[i+1]
