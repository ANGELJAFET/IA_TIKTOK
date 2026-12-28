"""python voz_m.py CARPETA audio.wav oido.json clave [cola]: usa la grabación TAL CUAL (sin acelerar, sin eco); solo mide dónde cae cada palabra"""
import json,sys,os,wave,subprocess,re,unicodedata,difflib,numpy as np
V,A,O,K=sys.argv[1:5]; COLA=float(sys.argv[5]) if len(sys.argv)>5 else 1.9; SR=48000; O=json.load(open(O))[K]
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',A,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
F=[f[2] for f in json.load(open(V+'/guion_frases.json'))]; NU={'diez':'10','cuarenta':'40'}
def nz(w): w=re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',w.lower()).encode('ascii','ignore').decode()); return NU.get(w,w)
GW=[(i,w) for i,f in enumerate(F) for w in f.split()]; a_=[nz(w) for _,w in GW]; b_=[nz(q[0]) for q in O]; par={}
for i,j,n in difflib.SequenceMatcher(None,a_,b_,False).get_matching_blocks(): par.update({i+u:j+u for u in range(n)})
T=[[O[par[k]][1],O[par[k]][2]] if k in par else None for k in range(len(GW))]
for k in range(len(T)):
    if T[k] is None:
        j=k
        while j<len(T) and T[j] is None: j+=1
        l=T[k-1][1] if k else 0; h=T[j][0] if j<len(T) else l+.4*(j-k); print('sin oír:',[GW[m][1] for m in range(k,j)],round(l,2),round(h,2))
        for m in range(k,j): T[m]=[l+(h-l)*(m-k)/(j-k),l+(h-l)*(m-k+1)/(j-k)]
en=np.array([np.sqrt((x[i:i+240]**2).mean()) for i in range(0,len(x)-240,240)]); um=np.percentile(en,98)*.055; so=en>um; x*=.13/np.sqrt((x[np.abs(x)>.012]**2).mean())
I=[[k for k,(i,_) in enumerate(GW) if i==j] for j in range(len(F))]; SG=[]; i=0
while i<len(so):
    if so[i]:
        j=i
        while j<len(so) and so[j:j+20].any(): j+=1
        if j-i>=6: SG.append((i*.005,j*.005))
        i=j
    i+=1
FIX=json.load(open(V+'/fija.json')) if os.path.exists(V+'/fija.json') else {}
for k,v in FIX.items(): T[int(k)]=v
# cada palabra que abre un pedazo de voz empieza donde empieza el sonido
for a,b in SG:
    q=[k for k in range(len(T)) if str(k) not in FIX and T[k][1]>a+.02 and T[k][0]<b and (k==0 or T[k-1][0]<a-.02)]
    if q and abs(T[q[0]][0]-a)<.32: T[q[0]][0]=a
ini=[];fin=[]
for p in I:
    a=min(SG,key=lambda q:min(abs(q[0]-T[p[0]][0]),9)); s_=a[0] if abs(a[0]-T[p[0]][0])<.35 else T[p[0]][0]
    b=[q for q in SG if q[1]>s_ and q[0]<T[p[-1]][1]-.03]; e_=min(b,key=lambda q:abs(q[1]-T[p[-1]][1]))[1] if b else T[p[-1]][1]; ini.append(int(round(s_*200))); fin.append(int(round(e_*200))+3)
for k in range(len(fin)-1): fin[k]=min(fin[k],ini[k+1])
d0=ini[0]*.005-.10; pal=[];fr=[]
for f,p,s,e in zip(F,I,ini,fin):
    s,e=s*.005-d0,e*.005-d0; st=[s]+[min(max(T[k][0]-d0,s+.04*z),e-.04) for z,k in enumerate(p) if z]; en_=[min(e,max(st[z]+.05,T[k][1]-d0)) for z,k in enumerate(p)]
    pal+=[(round(st[z],3),round(st[z+1] if z+1<len(p) else e,3),GW[k][1]) for z,k in enumerate(p)]; fr.append((round(s,3),round(e,3),f))
dur=np.ceil((fr[-1][1]+COLA)*24)/24; m=int(d0*SR); y=x[m:] if m>=0 else np.r_[np.zeros(-m),x]; y=np.r_[y,np.zeros(int(dur*SR))][:int(dur*SR)]; tt=[];gg=[]
for a,b,_ in fr: q=y[int(a*SR):int(b*SR)]; r=np.sqrt((q[np.abs(q)>.006]**2).mean()); k=float(np.clip((.13/r)**.8,.6,3.2)); tt+=[a-.03,b+.03]; gg+=[k,k]
y=(y*np.interp(np.arange(len(y))/SR,tt,gg)).astype(np.float32); json.dump({'dur':float(dur),'palabras':pal,'frases':fr},open(V+'/tiempos.json','w'),ensure_ascii=False)
with wave.open(V+'/voz.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(np.tanh(y*1.1)/1.1,-.98,.98)*32767).astype('<i2').tobytes())
print(V,dur); [print('%.2f-%.2f %s'%f) for f in fr]
