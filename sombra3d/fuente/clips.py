"""clips.py carpeta_cuadros salida [crf]: un mp4 por toma, repitiendo el cuadro más cercano si falta alguno"""
import sys,glob,os,json,subprocess
C,S=sys.argv[1:3]; crf=sys.argv[3] if len(sys.argv)>3 else '14'; os.makedirs(S,exist_ok=True); falta=0
for T,a,b in json.load(open('tiempos.json'))['tomas']:
    L={int(os.path.basename(f)[:4]):f for f in glob.glob(f'{C}/{T}/[0-9][0-9][0-9][0-9].png')}
    if not L: print('SIN',T); continue
    k=sorted(L); q=[min(k,key=lambda x:abs(x-n)) for n in range(a,b)]; falta+=sum(x!=n for x,n in zip(q,range(a,b))); d=f'/tmp/cl/{T}'; subprocess.run(['rm','-rf',f'/tmp/cl/{T}']); os.makedirs(d)
    for i,x in enumerate(q): os.symlink(L[x],f'{d}/{i:04d}.png')
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',f'{d}/%04d.png','-c:v','libx264','-preset','fast','-crf',crf,'-pix_fmt','yuv420p',f'{S}/{T}.mp4'],check=True)
print('repetidos',falta)
