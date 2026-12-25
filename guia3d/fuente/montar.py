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
L=[]; pal=TI['palabras']; Y=1555
for f in TI['frases']:
    if f[3].startswith('Pero mira'): f[1]+=.63; [p.__setitem__(0,f[1]) for p in pal if p[2]=='Pero' and p[3]=='juanchi']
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
L.append(f"Dialogue: 1,{ts(0)},{ts(2.9)},T,,0,0,0,,{{\\pos(540,300)\\fs96\\fad(0,200)}}Le pedí a mi IA\\Nla mejor {{\\c&H3CD4FF&}}PLAYA")
for a,b,tx in((3.5,5.9,'Puente de Choluteca'),(X['S3'][0]+.1,X['S3'][0]+2.4,'Camino a Copán'),(X['S5'][0]+.15,X['S6'][0]+1.2,'Ruinas de Copán'),(X['S13'][0]+.15,X['S13'][0]+3.2,'Playa de Cedeño')):
    L.append(f"Dialogue: 1,{ts(a)},{ts(b)},T,,0,0,0,,{{\\an8\\fs60\\bord6\\move(540,215,540,235,0,160)\\fad(140,200)}}{tx}")
e=fin('Esta')+.50
L.append(f"Dialogue: 1,{ts(e)},{ts(D)},T,,0,0,0,,{{\\pos(540,330)\\fs88\\fad(100,0)\\fscx80\\fscy80\\t(0,160,\\fscx100\\fscy100)}}¿Qué te ha {{\\c&H3CD4FF&}}INVENTADO{{\\c&HFFFFFF&}}\\Na ti la IA?")
L.append(f"Dialogue: 1,{ts(e+.35)},{ts(D)},T,,0,0,0,,{{\\pos(540,1540)\\fs62\\fad(150,0)}}Cuéntame en los comentarios")
open('subs.ass','w').write(cab+'\n'.join(L)+'\n')
open('../lista.txt','w').write(''.join(f"file '{os.path.abspath(C)}/{i}.mp4'\n" for i,_,_ in TI['tomas']))
import numpy as np
from PIL import Image
yy,xx=np.mgrid[0:1920,0:1080]; d=np.hypot((xx-770)/1.0,(yy-1310)/1.15); al=np.exp(-(d/680)**2)*.95+.30; Image.fromarray(np.dstack([np.full_like(d,255),np.full_like(d,246),np.full_like(d,222),np.clip(al,0,1)*255]).astype('uint8'),'RGBA').save('/tmp/flash.png')
bu=X['S7'][0]+1.52
vf=f"[0:v]scale=1080:1920:flags=lanczos,unsharp=5:5:.40:5:5:0,eq=contrast=1.03:saturation=1.10:gamma=1.05,vignette=PI/9[a];[2:v]format=rgba,fade=in:st={bu-.13:.3f}:d=0.12:alpha=1,fade=out:st={bu+.04:.3f}:d=0.34:alpha=1[f];[a][f]overlay=enable='between(t,{bu-.14:.3f},{bu+.40:.3f})':shortest=1,ass=subs.ass:fontsdir=.,format=yuv420p[v]"
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','../lista.txt','-i','../mezcla.wav','-loop','1','-framerate','24','-i','/tmp/flash.png','-filter_complex',vf,'-map','[v]','-map','1:a','-r','24','-c:v','libx264','-preset','medium','-crf',crf,'-c:a','aac','-b:a','192k','-t',f'{D:.3f}','-movflags','+faststart',SAL],check=True)
