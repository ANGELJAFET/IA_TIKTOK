import sys,subprocess,os; sys.path.insert(0,'/root/g/src'); import numpy as np; from PIL import Image as I; from brillo32 import brillo
n=sys.argv[1]; o=f'/root/g/out/bri/{n}.mkv'
if os.path.exists(o): sys.exit()
r=subprocess.Popen(['ffmpeg','-v','error','-threads','1','-i',f'/root/g/out/fin/{n}.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
w=subprocess.Popen(['ffmpeg','-v','error','-y','-threads','1','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-c:v','libx264rgb','-preset','ultrafast','-crf','4','-f','matroska',o+'.t'],stdin=subprocess.PIPE)
N=1080*1920*3; k=0
while len(b:=r.stdout.read(N))==N: w.stdin.write(brillo(I.frombytes('RGB',(1080,1920),b)).tobytes()); k+=1
w.stdin.close(); w.wait(); os.rename(o+'.t',o); print(n,k,flush=True)
