"""montar.py carpeta_clips salida.mp4 [crf]: une las tomas, corrige color, pone subtítulos y sonido."""
import json,subprocess,sys,os
TI=json.load(open('tiempos.json')); D=TI['dur']; C,SAL=sys.argv[1:3]; crf=sys.argv[3] if len(sys.argv)>3 else '17'
ts=lambda s:f"{int(s//3600)}:{int(s%3600//60):02d}:{s%60:05.2f}"
P='Poppins ExtraBold'
cab=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,{P},82,&H00FFFFFF,&H00FFFFFF,&H00140C08,&H90000000,0,0,0,0,100,100,0,0,1,7,3,5,60,60,0,1
Style: T,Lilita One,82,&H00FFFFFF,&H00FFFFFF,&H00201410,&H90000000,0,0,0,0,100,100,1,0,1,8,4,5,50,50,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
L=[]; pal=TI['palabras']; Y=1480
for q,a,b,tx,id_ in TI['frases']:
    W=[p for p in pal if p[3]==q and a-.01<=p[0]<b]; G=[];cur=[]
    for p in W:
        if cur and (len(cur)>=4 or len(' '.join(x[2] for x in cur+[p]))>20): G.append(cur); cur=[]
        cur.append(p)
    G.append(cur)
    if len(G)>1 and len(G[-1])==1 and len(' '.join(x[2] for x in G[-2][1:]+G[-1]))<=20 and len(G[-2])>2: G[-1]=[G[-2].pop()]+G[-1]
    sg=min([f[1] for f in TI['frases'] if f[1]>=b]+[D])
    for i,g in enumerate(G):
        t0=g[0][0]; t1=G[i+1][0][0] if i+1<len(G) else min(b+.22,sg)
        for k,p in enumerate(g):
            u=p[0] if k else t0; v=g[k+1][0] if k+1<len(g) else t1
            if v-u<.02: continue
            t=' '.join((r'{\c&H3CD4FF&}'+x[2]+r'{\c&HFFFFFF&}') if j==k else x[2] for j,x in enumerate(g)); pop=r'\fscx90\fscy90\t(0,90,\fscx100\fscy100)' if k==0 else ''
            L.append(f"Dialogue: 0,{ts(u)},{ts(v)},S,,0,0,0,,{{\\pos(540,{Y}){pop}}}{t}")
fin=lambda t:next(f[2] for f in TI['frases'] if f[3].startswith(t)); X={i:(a/24,b/24) for i,a,b in TI['tomas']}
def tit(a,b,y,fs,tx,ex='\\fad(0,180)',an=''): L.append(f"Dialogue: 1,{ts(a)},{ts(b)},T,,0,0,0,,{{{an}\\pos(540,{y})\\fs{fs}{ex}}}{tx}")
Am=r'{\c&H3CD4FF&}'; Bl=r'{\c&HFFFFFF&}'
PP=lambda w,d=0: next(p[0] for p in TI['palabras'] if p[2].strip('¿?¡!.,…').lower()==w and p[0]>=d)
tit(0,2.95,300,96,f"La llamada más\\N{Am}RARA{Bl} de mi vida")
su=r'\fad(100,0)\fscx80\fscy80\t(0,160,\fscx100\fscy100)'
a=next(f[1] for f in TI['frases'] if f[3].startswith('Cuelga')); b=PP('clave',40)-.45; e=X['B11'][1]
tit(a+.1,e,265,66,f"1. Cuelga y {Am}llámala tú",su); tit(b,e,360,66,f"2. Palabra {Am}clave{Bl} familiar",su)
tit(X['C1'][0]+.15,X['C1'][0]+1.9,235,60,'Más tarde, en Cedeño',r'\fad(140,200)')
z=fin('Sí. Pero')+.40
tit(z,D,330,92,f"Mándaselo a\\Ntu {Am}MAMÁ",su); tit(z+.35,D,1480,62,'¿A ti ya te han llamado así?',r'\fad(150,0)')
open('subs.ass','w').write(cab+'\n'.join(L)+'\n')
open('/root/m/lista.txt','w').write(''.join(f"file '{os.path.abspath(C)}/{i}.mp4'\n" for i,_,_ in TI['tomas']))
vf="scale=1080:1920:flags=lanczos,unsharp=5:5:.45:5:5:0,eq=contrast=1.03:saturation=1.10:gamma=1.05,vignette=PI/9,ass=subs.ass:fontsdir=.,format=yuv420p"
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/root/m/lista.txt','-i','/root/m/mezcla.wav','-vf',vf,'-map','0:v','-map','1:a','-r','24','-c:v','libx264','-preset','medium','-crf',crf,'-c:a','aac','-b:a','192k','-t',f'{D:.3f}','-movflags','+faststart',SAL],check=True)
