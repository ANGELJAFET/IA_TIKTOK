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
Style: S,{P},92,&H00FFFFFF,&H00FFFFFF,&H00100A08,&H90000000,0,0,0,0,100,100,0,0,1,8,3,5,60,60,0,1
Style: T,Lilita One,82,&H00FFFFFF,&H00FFFFFF,&H00201410,&H90000000,0,0,0,0,100,100,1,0,1,8,4,5,50,50,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
COL={'teo':r'{\c&H4FC8FF&}','bruno':r'{\c&H5A5AFF&}','ismael':r'{\c&HFFC79A&}'}; FUER={'monstruo','cuarto','él','despierta','animal','despertó','apagado','cadejo','ciudad','mejor','conmigo','temblando','recto','tijera','talón','hambre','cabía','tijeras','callejón','cuida','luces','mí','cuidaba','plata','tuya','miedo','corté','buscando','encajó','arrodillaron','quité','detrás','tocó','lloró','sombra','quince','jaguar','venado','apártate'}
L=[]; pal=TI['palabras']; Y=1395; lim=lambda w:w.strip('¿?¡!.,…:').lower()
for q,a,b,tx,id_ in TI['frases']:
    W=[p for p in pal if p[3]==q and a-.01<=p[0]<b]; G=[];cur=[]
    for p in W:
        if cur and (len(cur)>=3 or len(' '.join(x[2] for x in cur+[p]))>15 or p[0]-cur[-1][0]>.75): G.append(cur); cur=[]
        cur.append(p)
        if p[2][-1] in '…,:!?' : G.append(cur); cur=[]
    if cur: G.append(cur)
    k=0
    while k<len(G)-1:                                   # palabras sueltas muy cortas se unen a la siguiente
        if len(' '.join(x[2] for x in G[k]))<=4 and G[k][-1][2][-1] not in '…,:!?' and len(' '.join(x[2] for x in G[k]+G[k+1]))<=18: G[k:k+2]=[G[k]+G[k+1]]
        else: k+=1
    sg=min([f[1] for f in TI['frases'] if f[1]>=b]+[D])
    for i,g in enumerate(G):
        t0=g[0][0]; fin_=G[i+1][0][0] if i+1<len(G) else min(b+.25,sg); t1=min(fin_,g[-1][0]+1.05) if i+1<len(G) else fin_
        t=' '.join((COL[q]+x[2]+r'{\c&HFFFFFF&}') if lim(x[2]) in FUER else x[2] for x in g); L.append(f"Dialogue: 0,{ts(t0)},{ts(t1)},S,,0,0,0,,{{\\pos(540,{Y})\\fscx82\\fscy82\\t(0,70,\\fscx106\\fscy106)\\t(70,130,\\fscx100\\fscy100)}}{t}")
def tit(a,b,y,fs,tx,ex='\\fad(120,180)'): L.append(f"Dialogue: 1,{ts(a)},{ts(b)},T,,0,0,0,,{{\\pos(540,{y})\\fs{fs}{ex}}}{tx}")
# cierre: texto que pidió él, sobre la última toma, debajo de los ojos de la sombra
A=D-2.30; FIN='\\fscx70\\fscy70\\t(0,110,\\fscx106\\fscy106)\\t(110,190,\\fscx100\\fscy100)'
def cierre(t0,y,tx): L.append(f"Dialogue: 2,{ts(A+t0)},{ts(D+.1)},S,,0,0,0,,{{\\pos(540,{y})\\fs76{FIN}}}{tx}")
AM=r'{\c&H4FC8FF&}'; BL=r'{\c&HFFFFFF&}'
cierre(0,1330,AM+'Suscríbete,'+BL+' dale like'); cierre(.18,1432,'y activa la '+AM+'campana')
mece=''.join(f"\\t({k*150},{k*150+150},\\frz{v})" for k,v in enumerate((16,-14,12,-10,8,-6,4,0),2))
camp="m 60 0 b 68 0 74 6 74 14 l 74 20 b 98 28 108 48 108 74 l 108 104 b 108 116 114 124 122 132 l -2 132 b 6 124 12 116 12 104 l 12 74 b 12 48 22 28 46 20 l 46 14 b 46 6 52 0 60 0 m 42 142 l 78 142 b 78 154 70 162 60 162 b 50 162 42 154 42 142"
L.append(f"Dialogue: 2,{ts(A+.30)},{ts(D+.1)},S,,0,0,0,,{{\\an8\\pos(540,1120)\\org(540,1120)\\c&H3CC4FF&\\bord6\\shad2{mece}\\p1}}{camp}")
open('subs.ass','w').write(cab+'\n'.join(L)+'\n')
os.makedirs('/tmp/mt',exist_ok=True); open('/tmp/mt/lista.txt','w').write(''.join(f"file '{os.path.abspath(C)}/{i}.mp4'\n" for i,_,_ in TI['tomas']))
vf="scale=1080:1920:flags=lanczos,unsharp=5:5:.40:5:5:0,eq=contrast=1.04:saturation=1.10:gamma=1.07,vignette=PI/9,ass=subs.ass:fontsdir=.,format=yuv420p"
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','/tmp/mt/lista.txt','-i','mezcla.wav','-vf',vf,'-map','0:v','-map','1:a','-r','24','-c:v','libx264','-preset','medium','-crf',crf,'-c:a','aac','-b:a','192k','-t',f'{D:.3f}','-movflags','+faststart',SAL],check=True)
