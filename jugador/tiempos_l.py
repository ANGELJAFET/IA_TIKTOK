"""Tiempos del largo. Mientras no haya voces son provisionales: 3.67 palabras por segundo más la acción de cada toma."""
import re,os,json
AQ=os.path.dirname(os.path.abspath(__file__)); src=open(os.path.join(AQ,'hacer_guion.py')).read(); ns={}; exec(src[:src.index('\nt=0;W=0')],ns); S=ns['S']; FPS=24
# segundos antes de la primera palabra, cuando la acción va primero
PRE=dict(A04=.9,B01=1.2,B03=1.2,B04=1.3,B05=.7,B05b=1.5,B08=1.0,B09=2.6,B10=1.0,C04=.5,C05b=1.6,C07=1.1,C09=2.0,C10=1.2,C11=.9,C12=.5,C13=.6,D04=.5,D06=.6,D07=.7,D08=.7,D09=.7,D11=.6,E02=.5,E07=.4,E08=.9,E10=.7,T02=.8,T04=.7,T05=.9,T06=1.6,T07=.9,T08=1.5,F01=.8,F02=.8,F07=1.3,F08=.9,F10=1.0,G02=.4,G05=1.0,G06=.8,G07=.8,G08=.8,G11=.9,G12=.9,G13=.9,G14=.8,H02=.5,H04=.5,H06=.6,H07=.8,I01=.7,I02=1.0,I04=1.0,I06=.7,I08=.5,I11=.6,I13b=.4,I14=.7,J01=.6,J02=1.2,J04=1.0,J05=1.0,N02=.8,N03=1.0,N05=.9,N06=.8,N07=1.4,K01b=1.0,K01c=.7,K01d=.8,K01e=1.1,K02b=1.2,K05=1.2,K06=.6,K07b=.9,K07c=1.4,K08=1.1,K10=.4,K14=1.0,L01=1.0,L02=.8,L03=.6,L05=.9,L06=.8,L07=1.0,L08=.7,L09=.6,L10=.9,L11=1.2)
TOMAS=[]; t=0.
for sec,T in S:
    for id_,vis,v,x in T:
        L=[]; u=PRE.get(id_,min(.35,x*.3))
        for l in [q for q in v.split('|') if q]:
            q,tx=l.split(': ',1); w=len(re.findall(r'\w+',tx)); d=max(.45,w/3.67); L.append((q,tx,u,u+d)); u+=d+.35
        D=max(1.5,(L[-1][3] if L else 0)+(max(.25,x-PRE.get(id_,min(.35,x*.3))) if v else x)); D=round(D*FPS)/FPS; TOMAS.append(dict(id=id_,sec=sec,vis=vis,L=L,t=t,D=D)); t+=D
# TIEMPOS_FIJOS: si está tiempos_l.json (lo escribe la voz real, o el paquete), manda ese
FJ=os.path.join(AQ,'tiempos_l.json')
if os.path.exists(FJ): TOMAS=[dict(q,L=[tuple(x) for x in q['L']]) for q in json.load(open(FJ))]; t=TOMAS[-1]['t']+TOMAS[-1]['D']
DUR=t; NF=round(DUR*FPS); POR={q['id']:q for q in TOMAS}
if __name__=='__main__': print(len(TOMAS),f'{int(DUR//60)}:{DUR%60:04.1f}',NF)
