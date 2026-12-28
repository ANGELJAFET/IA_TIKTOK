"""Todo cuelga de la voz (tiempos.json)"""
import json,os,re
_AQ=os.path.dirname(os.path.abspath(__file__)); TI=json.load(open(os.path.join(_AQ,'tiempos.json'))); PAL=TI['palabras']; FR=[(a,b,t) for a,b,_,t in TI['frases']]; q24=lambda t:round(t*24)/24
F0={i:(a,b) for a,b,i,_ in TI['frases']}; ini=[f[0] for f in FR]; fin=[f[1] for f in FR]; NF=round(TI['dur']*24); DUR=NF/24
def W(x,i,n=0):
    a,b=(F0[i] if isinstance(i,str) else (ini[i],fin[i])); L=[p for p in PAL if re.sub(r'[^\wáéíóúñ]','',p[2].lower())==x and a-.02<=p[0]<=b]; assert L,(x,i); return L[n][0]
f=lambda i:F0[i][0]; g_=lambda i:F0[i][1]
C=[('hola',0),('campo',f('m2')-.14),('atras',f('m2b')-.16),('mirada',f('m3')-.16),('koki',W('el','m3')-.08),('llega',f('m4')-.22),('mascara',W('con','m4')-.06),('saca',g_('m4')+.06),('corazon',W('corazón','m4b')-.02),('luz',f('m5')-.18),('cuantico',W('al','m5')-.08)]
NOM=[n for n,_ in C]; CORTES=[q24(a) for _,a in C]+[DUR]; T0=dict(zip(NOM,CORTES)); T1=dict(zip(NOM,CORTES[1:])); LUGAR=dict(hola='b',campo='b',atras='b',mirada='a',koki='a',llega='b',mascara='b',corazon='a',saca='a',luz='b',cuantico='c')
def toma(t): i=max(k for k in range(len(NOM)) if t>=CORTES[k]-1e-6); return i,NOM[i],CORTES[i],CORTES[i+1]
CAE=f('m4')+.04; SACA=W('sacó','m4b')+.02; METE=SACA-.32; COLUMNA=W('pasaron','m1')-.10; GOLCOL=COLUMNA+1.0; BOOM0=.12; BOOM1=W('extrañas','m1'); BOOM2=W('batalla','m2'); BOOM3=W('hablando','m2'); BRINCO=T1['luz']-.26; PISA=T0['cuantico']+1.25
RIT=.80; VR=2.1; PISR=sorted((round(T0['campo']+(m/2-fr)/RIT,3),j) for j,fr in enumerate((.0,-.02)) for m in range(1,9) if T0['campo']<=T0['campo']+(m/2-fr)/RIT<T1['atras'])

_l=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'letras.json'); PAL_BOCA=json.load(open(_l)) if __import__('os').path.exists(_l) else PAL   # la boca y las letras siguen la voz escogida; los cortes no se mueven
