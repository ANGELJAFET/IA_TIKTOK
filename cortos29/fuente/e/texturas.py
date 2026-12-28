import numpy as np, random, math
from PIL import Image, ImageDraw, ImageFilter
random.seed(4); T='tex/'
def pinceladas(W,base,var,n,largo,ancho,f=None,seed=1):
    r=random.Random(seed); im=Image.new('RGB',(W,W),base); 
    for k in range(3):
        d=ImageDraw.Draw(im,'RGBA')
        for _ in range(n):
            x,y=r.random()*W,r.random()*W; a=(f(x/W,y/W) if f else 0)+r.gauss(0,.22); L=largo*r.uniform(.5,1.3); w=int(ancho*r.uniform(.5,1.3)); s=r.uniform(-1,1)
            c=tuple(int(max(0,min(255,b+v*s+r.uniform(-5,5)))) for b,v in zip(base,var)); al=r.randint(40,120)
            for h in range(-3,4):
                ox,oy=-math.sin(a)*h*w/7,math.cos(a)*h*w/7; j=r.uniform(-.12,.12)*L
                p=[(x+ox+math.cos(a+.25*t)*L*t+j,y+oy+math.sin(a+.25*t)*L*t) for t in np.linspace(-.5,.5,7)]; d.line(p,fill=c+(al,),width=max(2,w//6),joint='curve')
        im=im.filter(ImageFilter.GaussianBlur(1.2))
    return im
giro=lambda x,y: math.atan2(y-.5,x-.5)+math.pi/2+.5*math.sin(7*x+3)*math.cos(6*y)
def degrade(im,cen,ori,k=.75):  # centro -> orilla (horizonte)
    a=np.asarray(im,float)/255; W=a.shape[0]; y,x=np.mgrid[0:W,0:W]/W-.5; r=np.clip(np.hypot(x,y)*2,0,1)[...,None]**1.6; c=np.array(cen)/255*(1-r)+np.array(ori)/255*r; m=a.mean((0,1)); return Image.fromarray((np.clip(c*(1-k*0)+ (a-m)*1.0,0,1)*255).astype('uint8'))
W=4096
p=pinceladas(W,(120,185,225),(34,24,16),5200,300,60,giro,1)
degrade(p,(92,168,222),(214,232,226)).save(T+'cielo_dia.png')
p=pinceladas(W,(40,52,110),(20,22,34),5200,300,60,giro,2); degrade(p,(26,34,84),(92,74,138)).save(T+'cielo_noche.png')
pinceladas(1024,(255,240,205),(16,18,26),700,120,40,None,3).save(T+'luna0.png')
im=Image.open(T+'luna0.png'); d=ImageDraw.Draw(im,'RGBA'); r=random.Random(8)
for _ in range(17):
    x,y,q=r.random()*1024,r.random()*1024,r.uniform(18,80); d.ellipse((x-q,y-q,x+q,y+q),fill=(226,202,160,150)); d.ellipse((x-q*.85,y-q*.75,x+q*.95,y+q),fill=(240,222,184,170))
im.filter(ImageFilter.GaussianBlur(3)).save(T+'luna.png')
# tela a rayas, parches
def rayas(n,a,b,k=8):
    im=Image.new('RGB',(256,256),a); d=ImageDraw.Draw(im); 
    for i in range(k): d.rectangle((0,i*256/k,256,(i+.5)*256/k),fill=b)
    im.filter(ImageFilter.GaussianBlur(1)).save(T+n)
rayas('rayas.png',(250,238,214),(226,120,86),6); rayas('rayas2.png',(248,240,224),(84,150,160),5)
def tela(n,a,b,t):
    im=Image.new('RGB',(512,512),a); d=ImageDraw.Draw(im)
    for i in range(9):
        for j in range(9):
            x,y=i*64+(j%2)*32-16,j*64-16
            if t=='p': d.ellipse((x-13,y-13,x+13,y+13),fill=b)
            if t=='c': d.rectangle((x-32,y-32,x,y),fill=b)
            if t=='f': [d.ellipse((x+13*math.cos(k*1.257)-9,y+13*math.sin(k*1.257)-9,x+13*math.cos(k*1.257)+9,y+13*math.sin(k*1.257)+9),fill=b) for k in range(5)]
    im.save(T+n)
tela('puntos.png',(231,170,66),(255,240,205),'p'); tela('cuadros.png',(244,232,214),(206,92,84),'c'); tela('flores.png',(120,170,160),(252,236,206),'f')
# empedrado
im=Image.new('RGB',(2048,2048),(150,128,112)); d=ImageDraw.Draw(im); r=random.Random(5)
for j in range(34):
    x=-60
    while x<2100:
        w=r.uniform(46,92); y=j*62+r.uniform(-4,4); g=r.uniform(-14,14); c=r.choice([(206,184,160),(196,172,152),(214,196,170),(186,166,156)]); d.rounded_rectangle((x+4,y+4,x+w-4,y+58),20,fill=tuple(int(q+g) for q in c)); x+=w
im=im.filter(ImageFilter.GaussianBlur(1.5)); im.save(T+'piedra.png')
