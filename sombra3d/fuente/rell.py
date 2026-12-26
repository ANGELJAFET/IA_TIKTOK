import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
T=json.load(open('/root/m/src/tiempos.json'))
def h(x):
    i,a,b=x; L=[int(q[:4]) for q in open(f'/root/m/clips/{i}.txt').read().split()]; ix=[max([k for k,f in enumerate(L) if f<=g] or [0]) for g in range(a,b)]
    # duplica el cuadro anterior donde falta
    d=[ix.count(k) for k in range(len(L))]; ex='+'.join(f"gt(N,{k})*{c-1}" for k,c in enumerate(d) if c>1) or '0'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'/root/m/clips/{i}.mp4','-vf',f"setpts='(N+{ex})/(24*TB)',fps=24",'-frames:v',str(b-a),'-c:v','libx264','-preset','ultrafast','-crf','16',f'/root/m/rell/{i}.mp4'],stdin=subprocess.DEVNULL); return i,subprocess.run(['ffprobe','-v','error','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',f'/root/m/rell/{i}.mp4'],capture_output=True,text=True).stdout.strip(),b-a
with ThreadPoolExecutor(3) as p: print(list(p.map(h,T['tomas'])))
