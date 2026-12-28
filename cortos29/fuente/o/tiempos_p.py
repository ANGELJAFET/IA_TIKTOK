"""Todo cuelga de la voz. Cambiar de voz = cambiar tiempos.json"""
import json,os,re
AQ=os.path.dirname(os.path.abspath(__file__)); TI=json.load(open(os.environ.get('TIEMPOS') or os.path.join(AQ,'tiempos.json'))); PAL=TI['palabras']; FR=TI['frases']; q24=lambda t:round(t*24)/24
ini=[f[0] for f in FR]; fin=[f[1] for f in FR]; NF=round(TI['dur']*24); DUR=NF/24
def W(x,i=0,n=0):
    L=[p for p in PAL if re.sub(r'[^\wáéíóúñ]','',p[2].lower())==x and p[0]>=ini[i]-.02]; assert L,(x,i); return L[n][0]
BLK=W('no',4,2)                       # el parpadeo
C=[('gancho',0),('presenta',ini[1]-.12),('guardia',ini[2]-.10),('turno',W('hoy',2)-.08),('relevo',ini[3]-.08),('mosquito',W('y',3)-.10),('arruga',ini[4]-.10),('pum1',ini[5]-.14),('sal',ini[6]-.10),('avisar',ini[7]-.10),('volteo',W('pero',7)-.08),('espejo',ini[8]-.16),('corre',W('corro',8)-.10),('funciona',ini[9]-.10),('empana',ini[10]-.10),('pum2',ini[11]-.12),('limpia',ini[12]-.10),('frente',W('le',12)-.08),('cierro',W('y',12)-.10),('negro',ini[13]-.30),('abre',ini[14]-.55),('viendo',W('se',14,1)-.10),('vanidosa',ini[15]-.10),('llega',ini[16]-.10)]
NOM=[n for n,_ in C]; CORTES=[q24(a) for _,a in C]+[DUR]
def toma(t):
    i=max(k for k in range(len(NOM)) if t>=CORTES[k]-1e-6); return i,NOM[i],CORTES[i],CORTES[i+1]
