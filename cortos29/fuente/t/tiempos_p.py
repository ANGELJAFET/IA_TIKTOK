"""Todo cuelga de la voz. Cambiar de voz = cambiar tiempos.json"""
import json,os,re
AQ=os.path.dirname(os.path.abspath(__file__)); TI=json.load(open(os.environ.get('TIEMPOS') or os.path.join(AQ,'tiempos.json'))); PAL=TI['palabras']; FR=TI['frases']; q24=lambda t:round(t*24)/24
ini=[f[0] for f in FR]; fin=[f[1] for f in FR]; NF=round(TI['dur']*24); DUR=NF/24
def W(x,i=0,n=0):
    """segundo en que empieza la n-ésima palabra x desde la frase i"""
    L=[p for p in PAL if re.sub(r'[^\wáéíóúñ]','',p[2].lower())==x and p[0]>=ini[i]-.02]; assert L,(x,i); return L[n][0]
C=[('gancho',0),('soyyo',W('y')-.10),('presenta',ini[1]-.12),('monte',ini[2]-.08),('pies',ini[3]-.06),('sienta',W('yo',3)-.10),('luz',ini[4]-.10),('corre',W('corro',4)-.12),('cabina',W('nadie',4)-.10),('puente',ini[5]-.10),('puerta',ini[6]-.12),('jala',ini[7]-.08),('zafa',W('se',7)-.06),('pie',ini[8]-.10),('yasoy',W('ah',8)-.06),('salto',ini[9]-.22),('lodo',ini[10]-.14),('cae',ini[11]-.08),('oigo',ini[12]-.10),('ventana',ini[13]-.10),('salta',ini[14]-.10),('terco',ini[15]-.10)]
NOM=[n for n,_ in C]; CORTES=[q24(a) for _,a in C]+[DUR]
def toma(t):
    i=max(k for k in range(len(NOM)) if t>=CORTES[k]-1e-6); return i,NOM[i],CORTES[i],CORTES[i+1]
