"""montar_f.py carpeta_clips salida.mp4 [crf] [alto]: une las tomas (16:9), corrige color, pone subtítulos, título, cierre y sonido."""
import json,subprocess,sys,os
TI=json.load(open('tiempos.json')); D=TI['dur']; C,SAL=sys.argv[1:3]; crf=sys.argv[3] if len(sys.argv)>3 else '17'; HH=int(sys.argv[4]) if len(sys.argv)>4 else 1080; WW=HH*16//9; M=os.path.expanduser('~/c/m/'); EX=0
ts=lambda s:f"{int(s//3600)}:{int(s%3600//60):02d}:{s%60:05.2f}"
P='Poppins ExtraBold'
cab=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,{P},70,&H00FFFFFF,&H00FFFFFF,&H00140C08,&H90000000,0,0,0,0,100,100,0,0,1,5.5,2.5,5,60,60,0,1
Style: C,Lilita One,82,&H00FFFFFF,&H00FFFFFF,&H00201410,&H90000000,0,0,0,0,100,100,1,0,1,8,4,5,50,50,0,1
Style: B,Lilita One,20,&H0033C4FF,&H0033C4FF,&H00201410,&H90000000,0,0,0,0,100,100,0,0,1,7,3,5,0,0,0,1
Style: T,Lilita One,150,&H00FFFFFF,&H00FFFFFF,&H00281A0C,&H90000000,0,0,0,0,100,100,2,0,1,9,5,5,50,50,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
L=[]; pal=TI['palabras']; Y=968; CS={'berta':'F0A8D8','panadero':'A8D8FF','chente':'E8D090'}; FR=TI['frases']
for nf,(q,a,b,tx,id_) in enumerate(FR):
    W=[p for p in pal if p[3]==q and a-.01<=p[0]<b]; G=[];cur=[]
    for p in W:
        if cur and (len(cur)>=4 or len(' '.join(x[2] for x in cur+[p]))>21 or cur[-1][2][-1] in '.…:?!'): G.append(cur); cur=[]
        cur.append(p)
    G.append(cur)
    if len(G)>1 and len(G[-1])==1 and G[-2][-1][2][-1] not in '.…:?!' and len(G[-2])>2: G[-1]=[G[-2].pop()]+G[-1]
    sg=FR[nf+1][1] if nf+1<len(FR) else D
    for i,g in enumerate(G):
        t0=g[0][0]; t1=G[i+1][0][0] if i+1<len(G) else min(b+.28,sg)
        for k,p in enumerate(g):
            u=p[0] if k else t0; v=g[k+1][0] if k+1<len(g) else t1
            if v-u<.02: continue
            t=' '.join((r'{\c&H'+(CS.get(q) or '3CD4FF')+'&}'+x[2]+r'{\c&HFFFFFF&}') if j==k else x[2] for j,x in enumerate(g)); pop=r'\fscx92\fscy92\t(0,90,\fscx100\fscy100)' if k==0 else ''
            L.append(f"Dialogue: 0,{ts(u)},{ts(v)},S,,0,0,0,,{{\\pos(960,{Y}){pop}}}{t}")
X={i:(a/24,b/24) for i,a,b in TI['tomas']}; Am=r'{\c&H3CD4FF&}'; Bl=r'{\c&HFFFFFF&}'
a=X['H05'][0]+1.42; b=X['A01'][0]+1.55; L.append(f"Dialogue: 1,{ts(a)},{ts(b)},T,,0,0,0,,{{\\pos(960,300)\\fad(120,300)\\fscx90\\fscy90\\t(0,180,\\fscx100\\fscy100)}}Alguien se robó\\N{Am}mi casa")
po=r'\fscx70\fscy70\t(0,130,\fscx106\fscy106)\t(130,210,\fscx100\fscy100)'
I0=X['I11'][0]
def cta(a,x,y,fs,tx): L.append(f"Dialogue: 2,{ts(I0+a)},{ts(D)},C,,0,0,0,,{{\\pos({x},{y})\\fs{fs}{po}}}{tx}")
cta(.55,690,330,132,f"{Am}Suscríbete{Bl},"); cta(.91,690,480,104,'dale like'); cta(1.27,640,615,92,f"y activa la {Am}campana")
bell='m 50 8 b 43 8 41 16 41 19 b 26 23 20 36 20 52 b 20 72 14 80 6 90 l 94 90 b 86 80 80 72 80 52 b 80 36 74 23 59 19 b 59 16 57 8 50 8 m 37 97 b 38 108 45 112 50 112 b 55 112 62 108 63 97 l 37 97'
gi=''.join(f"\\t({140+90*k},{230+90*k},\\frz{v})" for k,v in enumerate((16,-14,12,-10,7,-4,0)))
L.append(f"Dialogue: 2,{ts(I0+1.4)},{ts(D)},B,,0,0,0,,{{\\pos(1075,610)\\org(1075,545)\\fscx40\\fscy40\\t(0,120,\\fscx130\\fscy130){gi}\\p1}}{bell}")
open('subs.ass','w').write(cab+'\n'.join(L)+'\n')
if SAL=='-': sys.exit()
open(M+'lista.txt','w').write(''.join(f"file '{os.path.abspath(C)}/{i}.mp4'\n" for i,_,_ in TI['tomas']))
vf=f"scale={WW}:{HH}:flags=lanczos,unsharp=5:5:.35:5:5:0,eq=contrast=1.03:saturation=1.10:gamma=1.06,vignette=PI/10,ass=subs.ass:fontsdir=.,format=yuv420p"
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',M+'lista.txt','-i',M+'mezcla.wav','-vf',vf,'-map','0:v','-map','1:a','-r','24','-c:v','libx264','-preset','medium','-crf',crf,'-c:a','aac','-b:a','192k','-t',f'{D:.3f}','-movflags','+faststart',SAL],check=True)
