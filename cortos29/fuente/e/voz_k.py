"""Corta las voces grabadas por tomas; saca tiempos.json y voz.wav. python voz_k.py"""
import json,subprocess,numpy as np,wave,re,sys,unicodedata,difflib,os
from guion_c import G as GU
SRC='/mnt/project-files/mundo-raro/largo-3/voz/'; SR=48000; FPS=24; oido=json.load(open(SRC+'oido.json')); H=.01
def fuente(id_,q): return q if q!='lia' else 'lia_'+('h' if id_[0]=='H' else 'a' if id_[0] in 'AB' else 'b' if id_[0] in 'CDE' else 'c')
VEL={'lia_h':1.0,'lia_a':1.0,'lia_b':1.0,'lia_c':1.0,'berta':1.05,'panadero':1.0,'chente':1.0}; TONO={'berta':.97,'lia_h':1.02,'lia_a':1.02,'lia_b':1.02,'lia_c':1.02}
P=[(q[0],.10,q[2],q[3]) for q in GU if len(q)==4]
EXTRA={'D06':.5,'D09':.4,'E02':.5,'D04':.15,'C08':.4,'C09':.3,'D02':.5,'G02':.3,'G03':.3,'G06':.1,'G07':.1,'G08':.1,'F07':.5,'I01':.5,'I02':.4,'E08':.3,'E06':.3,'D10':.3,'A03':.2,'C04':.3}
IGU={'amanecia':'amanecien','dunchente':'donchente','robando':'arropando','alli':'ahi','frente':'enfrente'}
def nz(w): k=re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',w.lower()).encode('ascii','ignore').decode()); return IGU.get(k,k)
W={};EN={}
for q in VEL:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',SRC+q+'_g0.wav','-af',f'aresample={SR},rubberband=pitch={TONO.get(q,1.)}:tempo={VEL[q]}:formant=preserved:pitchq=quality,highpass=f=70','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy(); W[q]=x; EN[q]=np.convolve(np.array([np.sqrt((x[i:i+480]**2).mean()) for i in range(0,len(x)-480,480)]),np.ones(3)/3,'same')
ORD={};TX={}
for i,_,L,_ in P:
    for k,(q,tx) in enumerate(L): ORD.setdefault(fuente(i,q),[]).append((i,k)); TX[(i,k)]=tx
RG={}
for a,O in ORD.items():
    Ga=[(nz(w),c) for c in O for w in TX[c].split()]; Oi=oido[a+'_g0']; sm=difflib.SequenceMatcher(None,[g[0] for g in Ga],[nz(w[0]) for w in Oi],False); par={}
    for i,j,n in sm.get_matching_blocks(): par.update({i+u:j+u for u in range(n)})
    for c in O:
        I=[k for k,g in enumerate(Ga) if g[1]==c]; J=[par.get(k) for k in I]; ok=[j for j in J if j is not None]
        if not ok: print('SIN',c,TX[c]); continue
        ant=max([par[k] for k in par if k<I[0]]+[-1]); sig=min([par[k] for k in par if k>I[-1]]+[len(Oi)])
        j0=J[0] if J[0] is not None else max(ant+1,ok[0]-1-[k for k,z in enumerate(J) if z is not None][0]+0); j1=J[-1] if J[-1] is not None else min(sig-1,ok[-1]+[k for k,z in enumerate(J[::-1]) if z is not None][0])
        RG[c]=(Oi[j0][1],Oi[j1][2],j0,j1)
        if len(ok)<len(J): print('parcial',c,TX[c],'| oído:',' '.join(w[0] for w in Oi[j0:j1+1]))
def corta(q,t,dir,lim):
    """desde t, en dirección dir, hasta el silencio más cercano; no pasa de lim"""
    v=VEL[q]; e=EN[q]; u=e.max()*.028; k=int(t/v/H); f=int(lim/v/H)
    while 0<k<len(e)-1 and (k>f if dir<0 else k<f):
        if e[k]<u: return k*H*v
        k+=dir
    lo,hi=sorted((int(t/v/H),max(0,min(len(e)-1,f)))); return (lo+int(np.argmin(e[lo:hi+1])))*H*v
t=0; pista=np.zeros(SR*420,np.float32); pal=[]; tomas=[]; frases=[]
for id_,antes,L,desp in P:
    a0=t; t+=antes
    for k,(p,tx) in enumerate(L):
        if k: t+=.24
        q=fuente(id_,p); a,b,j0,j1=RG[(id_,k)]; Oi=oido[q+'_g0']; v=VEL[q]; pa=Oi[j0-1][2] if j0 else 0; pb=Oi[j1+1][1] if j1+1<len(Oi) else b+.8
        a1=corta(q,a+.04,-1,max(pa-.05,a-.45)); b1=corta(q,b-.04,1,min(pb+.05,b+.6)); x=W[q][int(a1/v*SR):int(b1/v*SR)].copy(); h=480; e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); u=np.where(e>max(.004,e.max()*.03))[0]; i0=max(0,u[0]-3)*h; j_=min(len(x),(u[-1]+9)*h); x=x[i0:j_]; o0=a1/v+i0/SR
        if e[u[0]]>.25*e.max() or e[u[-1]]>.25*e.max(): print('BORDE',id_,tx,round(float(e[u[0]]/e.max()),2),round(float(e[u[-1]]/e.max()),2))
        to=tx.split(); c=Oi[j0:j1+1]; d=len(x)/SR
        if len(c)==len(to): ti=[(min(d,max(0,w[1]/v-o0)),min(d,max(.02,w[2]/v-o0))) for w in c]; ti=[(ti[z][0] if z else 0,max(ti[z][1],ti[z][0]+.05)) for z in range(len(ti))]
        else: LL=np.cumsum([0]+[len(nz(w))+1+(4 if w[-1] in'….,:' else 0) for w in to]); ti=[(d*LL[z]/LL[-1],d*LL[z+1]/LL[-1]) for z in range(len(to))]; print('repartido',id_,tx,len(c),len(to))
        # pausas largas dentro de la frase: se recortan a .34 s
        y=[];q0=0;corr=[]
        for z in range(1,len(ti)):
            g0,g1=ti[z-1][1],ti[z][0]; s=np.where(np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(int(g0*SR),max(int(g0*SR)+h,int(g1*SR)),h)])>.008)[0]
            if g1-g0>.42: m0=g0+.17; m1=g1-.17; y.append(x[q0:int(m0*SR)]); q0=int(m1*SR); corr.append((z,m1-m0))
        y.append(x[q0:]); x=np.concatenate(y); d=len(x)/SR
        for z,c_ in corr: ti=[(p0-c_,p1-c_) if n>=z else (p0,p1) for n,(p0,p1) in enumerate(ti)]
        n=int(.010*SR); x[:n]*=np.linspace(0,1,n); m=int(.05*SR); x[-m:]*=np.linspace(1,0,m); s=np.sqrt((x[np.abs(x)>.015]**2).mean()); x*=(.13 if tx!='¡Ladrón!' else .19)/s; i=int(t*SR); pista[i:i+len(x)]+=x
        frases.append((p,round(t,3),round(t+d,3),tx,id_)); [pal.append((round(t+u_,3),round(t+w_,3),w,p)) for w,(u_,w_) in zip(to,ti)]; t+=d
    t+=desp*1.12+EXTRA.get(id_,0); t=max(t,a0+1.2 if L else a0+desp); t=np.ceil(t*FPS-1e-6)/FPS; tomas.append((id_,round(a0*FPS),round(t*FPS)))
pista=np.clip(pista[:int(t*SR)],-.98,.98)
json.dump({'dur':t,'tomas':tomas,'palabras':pal,'frases':frases},open('tiempos.json','w'),ensure_ascii=False)
with wave.open('voz.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((pista*32767).astype('<i2').tobytes())
print(' '.join(f'{x[0]}:{(x[2]-x[1])/24:.1f}' for x in tomas)); print(t,round(t*24),len(tomas))
