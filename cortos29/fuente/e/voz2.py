"""Corta la narración por tomas y saca tiempos.json y voz.wav"""
import json,subprocess,numpy as np,wave,re
SRC='/mnt/project-files/aventura-3d-2/voz/'; SR=48000; FPS=24; oido=json.load(open(SRC+'oido.json')); oido['liab_g0']=json.load(open(SRC+'oido_g1.json'))['lia_g0']; VEL={'liab':1.20,'lia':1.20,'nina':1.10,'berta':1.12}; TONO={'liab':1.03,'lia':1.03,'nina':.97,'berta':.97}
def leer(q): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',SRC+('lia_g1.wav' if q=='liab' else q+'_g0.wav'),'-af',f'aresample={SR},rubberband=pitch={TONO[q]}:tempo={VEL[q]}:formant=preserved:pitchq=quality,highpass=f=75','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
W={q:leer(q) for q in VEL}; 
H=.01; EN={q:np.convolve(np.array([np.sqrt((x[i:i+480]**2).mean()) for i in range(0,len(x)-480,480)]),np.ones(3)/3,'same') for q,x in W.items()}
def pega(q,t,lo,hi):  # al silencio más cercano
    v=VEL[q]; e=EN[q]; i0=max(0,int((t+lo)/v/H)); i1=min(len(e)-1,int((t+hi)/v/H)); i0=min(i0,i1); k=np.arange(i0,i1+1); c=e[i0:i1+1]/e.max()+.02*np.abs(k*H*v-t); return k[c.argmin()]*H*v
from guion import P as P0
RG={'A01': [(0, 1.72)], 'A02': [(2.22, 3.05)], 'A03': [(3.6, 6.15)], 'A04': [(6.36, 7.95)], 'A05': [(8.44, 10.05)], 'A06': [(10.78, 11.86), (11.9, 13.2)], 'A07': [(0, 2.36)], 'A08': [(3.52, 4.62)], 'A09': [(17.56, 18.75)], 'A10': [(19.34, 20.6)], 'A11': [(21.16, 22.28)], 'A12': [(22.7, 24.6)], 'A13': [(25.42, 26.36), (26.5, 27.4)], 'A14': [(0, 2.85)], 'A15': [(27.9, 30.75)], 'A16': [(31.18, 32.5)], 'A17': [(32.74, 35.3)], 'A18': [(35.6, 37.5)], 'A19': [(38.0, 40.75)], 'A20': [(41.38, 42.72)], 'A21': [(43.3, 44.68)], 'A22': [(44.86, 46.6)], 'A23': [(47.12, 48.05)], 'A24': [(48.44, 49.6)], 'A25': [(50.14, 51.15)], 'A26': [(51.94, 53.25)], 'A27': [(53.5, 55.5)], 'A28': [(55.8, 56.8)], 'A29': [(57.1, 59.9)], 'A30': [(60.12, 60.85)], 'A31': [(61.2, 62.42)], 'A32': [(62.6, 63.7), (63.72, 64.85)], 'A33': [(65.34, 66.72)], 'A34': [(66.9, 67.98), (68.54, 69.5)], 'A35': [(0, 2.2)], 'A36': [(70.08, 71.6)], 'A37': [(71.7, 74.62)], 'A38': [(4.34, 5.72)], 'A39': [(7.16, 8.35)], 'A40': [(9.2, 10.35), (10.94, 11.75)], 'A41': [(75.44, 77.7)], 'A42': [(77.95, 79.5)], 'A43': [(79.9, 80.35), (81.02, 81.95)], 'A44': [(82.4, 84.5)], 'A45': [(85.14, 87.4), (88.08, 89.3)], 'A46': [(89.82, 90.5)], 'A47': [(91.26, 92.0), (92.1, 93.3)], 'A49': [(6.2, 6.95)], 'A50': [(8.42, 10.42), (11.36, 12.55)]}
P=[(i,an,[(q,tx,RG[i][k][0],RG[i][k][1],.0 if k==0 else (.50 if i=='A40' else .16)) for k,(q,tx) in enumerate(L)],de) for i,an,L,de in P0]
def recorta(q,a,b):
    v=VEL[q]; x=W[q][int(a/v*SR):int(b/v*SR)]; h=int(.01*SR); e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); u=np.where(e>max(.004,e.max()*.035))[0]; i=max(0,u[0]-4)*h; j=min(len(x),(u[-1]+8)*h); return x[i:j].copy(),a/v+i/SR,e[0]/e.max(),e[-1]/e.max()
t=0; pista=np.zeros(SR*200,np.float32); pal=[]; tomas=[]; frases=[]
for id_,antes,fr,desp in P:
    a0=t; t+=antes
    for q,tx,a,b,g in fr:
        q0=q; q='liab' if id_ in('A07','A08','A49','A50') else q; t+=g; a=pega(q,a,-.32,.10) if a else 0; b=pega(q,b,-.06,.34); x,o0,e0,e1=recorta(q,a,b); 
        if e0>.06 or e1>.06: print('CORTE',id_,tx,round(e0,3),round(e1,3))
        n=int(.012*SR); x[:n]*=np.linspace(0,1,n); m=int(.05*SR); x[-m:]*=np.linspace(1,0,m); s=np.sqrt((x[np.abs(x)>.015]**2).mean()); x*=.13/s; i=int(t*SR); pista[i:i+len(x)]+=x; d=len(x)/SR; v=VEL[q]; to=tx.split(); c=[w for w in oido[q+'_g0'] if a-.05<(w[1]+w[2])/2<b+.05]
        if len(c)==len(to): ti=[(min(d,max(0,w[1]/v-o0)),min(d,max(.02,w[2]/v-o0))) for w in c]; ti=[(ti[k][0] if k else 0,max(ti[k][1],ti[k][0]+.05)) for k in range(len(ti))]
        else: LL=np.cumsum([0]+[len(re.sub(r'\W','',w))+1 for w in to]); ti=[(d*LL[k]/LL[-1],d*LL[k+1]/LL[-1]) for k in range(len(to))]; print('repartido',tx,len(c),len(to))
        q=q0; frases.append((q,round(t,3),round(t+d,3),tx,id_)); [pal.append((round(t+u,3),round(t+w_,3),w,q)) for w,(u,w_) in zip(to,ti)]; t+=d
    t+=desp*(.72 if desp<.7 else 1); t=np.ceil(t*FPS-1e-6)/FPS; tomas.append((id_,round(a0*FPS),round(t*FPS)))
pista=pista[:int(t*SR)]; json.dump({'dur':t,'tomas':tomas,'palabras':pal,'frases':frases},open('tiempos.json','w'),ensure_ascii=False)
with wave.open('voz.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(pista,-1,1)*32767).astype('<i2').tobytes())
print(' '.join(f'{x[0][1:]}:{(x[2]-x[1])/24:.1f}' for x in tomas)); print(t,round(t*24))
