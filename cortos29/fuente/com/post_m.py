"""lluvia, brillo, viñeta, letras y texto final. python post_m.py carpeta_video carpeta_cuadros salida.mp4 [paso] [grande] [mezcla.wav]
la carpeta del video tiene tiempos_p.py y cfg.py: LLUVIA{toma:cuánta}, ROJAS(palabras amarillas), CIERRE_T (segundo del texto final), IMAN[(t,k)] relámpagos, ALTO{toma:y de las letras}, extra(im,t,W,H)"""
import sys,glob,subprocess,numpy as np,cv2,os; from PIL import Image,ImageDraw,ImageFont; from multiprocessing import Pool
AQ=os.path.dirname(os.path.abspath(__file__)); VD=os.path.abspath(sys.argv[1]); sys.path[:0]=[VD,AQ]; import cfg; from tiempos_p import *
SRC,OUT=sys.argv[2],sys.argv[3]; PS=int(sys.argv[4]) if len(sys.argv)>4 else 1; MZ=next((a for a in sys.argv[5:] if a.endswith('.wav')),None)
F=sorted(glob.glob(SRC+'/????.jpg')); H,W=(1920,1080) if 'grande' in sys.argv else cv2.imread(F[0]).shape[:2]; K=W/1080; LL=cfg.LLUVIA; RAY=getattr(cfg,'RAY',[]); TF=cfg.CIERRE_T
fo=lambda s:ImageFont.truetype(f'{AQ}/Poppins-ExtraBold.ttf',max(4,int(s*K)))
P_=[list(q) for q in PAL]
for a_,b_ in getattr(cfg,'JUNTA',[('mundo','raro')]):
    j=0
    while j<len(P_)-1:
        if P_[j][2].lower().strip('.,…')==a_ and P_[j+1][2].lower().strip('.,…')==b_: P_[j]=[P_[j][0],P_[j+1][1],P_[j][2].strip('.,…')+' '+P_[j+1][2]]; del P_[j+1]
        j+=1
def letras(im,t,n_):
    d=ImageDraw.Draw(im)
    for n,(a,b,w) in enumerate(P_):
        fi=P_[n+1][0] if n+1<len(P_) and P_[n+1][0]-b<.35 else b+.25
        if n==len(P_)-1: fi=min(fi,TF+.1)
        if a<=t<fi:
            w=w.strip('.,…«»').upper(); u=min(1,(t-a)/.10); e=(1.25-.25*u) if u<1 else 1; ro=w.strip('¡!¿?') in cfg.ROJAS; s=(150 if ro else 122)*e; f=fo(s)
            while d.textlength(w,font=f)>W*.86: s*=.95; f=fo(s)
            d.text((W/2,H*getattr(cfg,'ALTO',{}).get(n_,.80)),w,font=f,anchor='mm',fill='#ffd02e' if ro else 'white',stroke_width=int(13*K),stroke_fill='#08080c')
def cierre(im,t):
    d=ImageDraw.Draw(im); u=min(1,(t-TF)/.14); e=1.18-.18*u
    if u<0: return
    for k,(w,c) in enumerate((('SUSCRÍBETE','#ffd02e'),('DALE LIKE Y ACTIVA','white'),('LA CAMPANA','white'))): d.text((W/2,H*(.745,.808,.855)[k]),w,font=fo((128,82,82)[k]*e),anchor='mm',fill=c,stroke_width=int(12*K),stroke_fill='#08080c')
GO=np.random.default_rng(5).random((2600,5))
def lluvia(sh,t,i,den):
    c=np.zeros(sh,np.uint8); q=.2
    for k in range(int(520*den)):
        a,b,z,_,s=GO[(k+i*131)%2600]; l=(28+95*z**2)*K; v=(1.6+2.2*z); y=((b+v*t)%1.15-.08)*H; x=((a-.20*v*t*.5+s*np.floor(b+v*t))%1.1-.05)*W; cv2.line(c,(int(x),int(y)),(int(x-l*q),int(y+l)),int(70+120*z),max(1,int(round((.9+1.9*z*z)*K))),cv2.LINE_AA)
    return c
yy,xx=np.mgrid[0:H,0:W]; VI=1-getattr(cfg,'VIN',.42)*np.clip(((xx/W-.5)**2*1.3+(yy/H-.5)**2*1.5)*2.1-.12,0,1)
def uno(arch):
    f=int(os.path.basename(arch)[:4]); t=f/24; i,n,_,_=toma(t); x=cv2.imread(arch); x=(x if x.shape[1]==W else np.clip(cv2.resize(x,(W,H),interpolation=cv2.INTER_LANCZOS4),0,255)).astype(np.float32)/255
    fl=max([k*np.exp(-(t-a)*7) for a,k in RAY if 0<=t-a<.6]+[0]); br=np.clip(x-.66,0,1); p=cv2.resize(br,(W//6,H//6),interpolation=cv2.INTER_AREA); p=cv2.GaussianBlur(p,(0,0),W/6/38)+.7*cv2.GaussianBlur(p,(0,0),W/6/12); x=x+cv2.resize(p,(W,H))*getattr(cfg,'BRILLO',.5)
    x=x*(1+.35*fl)+.06*fl
    if LL.get(n,0): r=lluvia((H,W),t,i,LL[n]).astype(np.float32)/255; r=cv2.GaussianBlur(r,(0,0),.7*K+.2)[...,None]; x=x+(np.array([1.,.93,.84])-x)*r*(.34+.35*fl)
    x*=VI[...,None]
    if n in getattr(cfg,'NEGRO',()): x=x*0
    if t>=TF: v=t-TF; x*=1-(.30*np.clip((yy/H-.60)/.12,0,1)*min(1,v/.2))[...,None]
    x+=np.random.default_rng(f).normal(0,.012,(-(-H//2),-(-W//2),1)).repeat(2,0).repeat(2,1)[:H,:W]
    im=Image.fromarray((np.clip(x,0,1)**getattr(cfg,'GAMMA',.88)*255).astype(np.uint8)[...,::-1]); getattr(cfg,'extra',lambda *a:None)(im,t,W,H); letras(im,t,n); t>=TF and cierre(im,t); return np.asarray(im).tobytes()
if __name__=='__main__':
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(24/PS),'-i','-']+(['-i',MZ,'-c:a','aac','-b:a','192k'] if MZ else [])+['-r','24','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    with Pool(4) as P:
        for b in P.imap(uno,F,4): p.stdin.write(b)
    p.stdin.close(); p.wait(); print('ok',OUT,len(F))
