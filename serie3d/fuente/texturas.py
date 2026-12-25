import numpy as np, random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os; os.makedirs('tex',exist_ok=True)
LI='LilitaOne-Regular.ttf'; PO='Poppins-ExtraBold.ttf'; LO='Lobster-Regular.ttf'
F=lambda n,z: ImageFont.truetype(n,z)
def cuadros(n,base,l1,l2):
    im=Image.new('RGB',(256,256),base); a=np.array(im).astype(float)
    def fr(x0,x1,c,k,ej):
        s=[slice(None)]*2; s[ej]=slice(x0,x1); a[tuple(s)]=a[tuple(s)]*(1-k)+np.array(c)*k
    for ej in(0,1): fr(0,90,l1,.45,ej); fr(128,140,l2,.55,ej); fr(200,208,l2,.45,ej)
    a*=(1+np.random.default_rng(1).normal(0,.035,(256,256,1))); Image.fromarray(np.clip(a,0,255).astype('uint8')).save(f'tex/{n}.png')
cuadros('cuadros',(196,178,146),(122,72,50),(66,60,62))
cuadros('cuadros2',(226,214,190),(170,90,60),(80,70,72))
# paja
rng=np.random.default_rng(3); a=np.zeros((512,512,3))
for y in range(0,512,16):
    for x in range(0,512,32):
        o=16 if (y//16)%2 else 0; c=np.array([222,186,118])*(.86+.22*rng.random()); ix=(np.arange(32)+x+o)%512; a[y:y+16,ix]=c; a[y:y+16,ix[:2]]*=.75
    a[y:y+2]*=.72
Image.fromarray(np.clip(a,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(1)).save('tex/paja.png')
# madera
def madera(n,c,w=512,h=512,tab=4):
    r=np.random.default_rng(5); y,x=np.mgrid[0:h,0:w]; a=np.ones((h,w,3))*np.array(c); t=x//(w//tab); of=r.random(tab)*50; g=np.sin((x%(w//tab))/9+np.sin(y/60+of[t])*2.2+of[t])*.06+np.sin((x)/2.3+np.sin(y/90)*3)*.025; br=(.9+.2*r.random(tab))[t]
    a*=(br*(1+g)+r.normal(0,.012,(h,w)))[...,None]; a[(x%(w//tab))<3]*=.55; Image.fromarray(np.clip(a,0,255).astype('uint8')).save(f'tex/{n}.png')
madera('madera',(168,108,64)); madera('madera_o',(112,70,44)); madera('madera_t',(60,140,150))
# piso de mosaico hidráulico
im=Image.new('RGB',(512,512),(214,186,150)); d=ImageDraw.Draw(im)
for i in range(2):
    for j in range(2):
        x,y=i*256,j*256; d.rectangle([x+3,y+3,x+252,y+252],fill=(224,200,164) if (i+j)%2 else (178,84,62)); c=(178,84,62) if (i+j)%2 else (224,200,164)
        d.polygon([(x+128,y+50),(x+206,y+128),(x+128,y+206),(x+50,y+128)],outline=c,width=10); d.ellipse([x+100,y+100,x+156,y+156],fill=c)
im.filter(ImageFilter.GaussianBlur(.8)).save('tex/piso.png')
# letreros
def letrero(n,w,h,fondo,lineas,borde=None):
    im=Image.new('RGB',(w,h),fondo); d=ImageDraw.Draw(im)
    if borde: d.rounded_rectangle([14,14,w-14,h-14],24,outline=borde,width=10)
    for t,f,z,x,y,c,so in lineas:
        fo=F(f,z)
        while fo.getlength(t)>w*.9: z-=2; fo=F(f,z)
        if so: d.text((x*w+z*.05,y*h+z*.05),t,font=fo,fill=so,anchor='mm')
        d.text((x*w,y*h),t,font=fo,fill=c,anchor='mm')
    a=np.array(im).astype(float); a*=(1+np.random.default_rng(2).normal(0,.02,(h,w,1))); Image.fromarray(np.clip(a,0,255).astype('uint8')).save(f'tex/{n}.png')
letrero('rotulo',1800,520,(250,236,200),[('PULPERÍA',LI,190,.5,.29,(196,52,44),(120,30,30)),('Doña Mercedes',LO,220,.5,.71,(28,92,140),(200,190,160))],(28,92,140))
letrero('fio',700,460,(252,248,232),[('HOY NO SE FÍA,',LI,92,.5,.35,(190,44,40),None),('MAÑANA SÍ',LI,112,.5,.68,(28,84,60),None)],(190,44,40))
letrero('abierto',500,220,(30,110,80),[('ABIERTO',LI,120,.5,.5,(255,250,235),None)],(255,250,235))
# etiquetas de productos (inventadas)
rng=random.Random(4); P=[('CAFÉ','DEL CERRO',(96,48,28),(250,214,120)),('ARROZ','LA MILPA',(240,240,232),(190,40,40)),('FRIJOL','ROJITO',(150,30,40),(255,240,210)),('AZÚCAR','DULCE SOL',(250,206,60),(30,80,150)),('SAL','LA MARINA',(40,110,180),(255,255,255)),('HARINA','EL MAÍZ',(248,226,150),(40,110,60)),('JABÓN','LUNA',(70,170,190),(255,255,255)),('GALLETAS','TÍA CHELA',(230,110,50),(255,246,220))]
for i,(a,b,c,t) in enumerate(P):
    im=Image.new('RGB',(512,512),c); d=ImageDraw.Draw(im); d.rectangle([0,330,512,420],fill=t); fo=F(LI,130)
    z=130
    for k in range(2):
        cx=128+256*k; z=110
        while F(LI,z).getlength(a)>225: z-=2
        d.text((cx,215),a,font=F(LI,z),fill=t,anchor='mm'); z=50
        while F(LI,z).getlength(b)>225: z-=2
        d.text((cx,375),b,font=F(LI,z),fill=c,anchor='mm'); d.ellipse([cx-34,70,cx+34,138],fill=t)
    im.save(f'tex/prod{i}.png')
for i,(c,t,n) in enumerate([((226,50,50),(255,230,90),'CHURRITOS'),((60,140,70),(255,255,255),'TAJADITAS'),((250,160,40),(120,30,30),'MAICITOS'),((120,70,170),(255,230,120),'YUQUITAS')]):
    im=Image.new('RGB',(300,400),c); d=ImageDraw.Draw(im); d.ellipse([30,150,270,300],fill=t); z=60
    while F(LI,z).getlength(n)>210: z-=2
    d.text((150,225),n,font=F(LI,z),fill=c,anchor='mm'); d.rectangle([0,0,300,26],fill=t); d.rectangle([0,374,300,400],fill=t); im.save(f'tex/chu{i}.png')
# pantalla del celular
im=Image.new('RGB',(300,600),(20,24,40)); d=ImageDraw.Draw(im)
for i in range(6): d.rounded_rectangle([30+(60 if i%2 else 0),40+i*88,210+(60 if i%2 else 0),104+i*88],20,fill=(60,170,120) if i%2 else (235,235,240))
im.save('tex/cel.png')
# cerros y cielo
W,H=2048,1024; y,x=np.mgrid[0:H,0:W]; k=(y/H)[...,None]; a=np.array([92,170,226])*(1-k)+np.array([244,226,196])*k
rng=np.random.default_rng(8)
def nube(cx,cy,s):
    global a
    m=np.zeros((H,W))
    for q in range(16): xx=cx+rng.normal(0,s*1.3); yy=cy+rng.normal(0,s*.22); r=s*(.35+.4*rng.random()); m=np.maximum(m,np.clip(1.4*(1-(((x-xx)/r)**2+((y-yy)/(r*.62))**2)**.5),0,1))
    a=a*(1-m[...,None]*.9)+np.array([255,252,246])*m[...,None]*.9
for q in((300,230,120),(900,150,90),(1500,260,140),(1900,120,80)): nube(*q)
for n,(b,am,c) in enumerate([(640,90,(120,168,178)),(730,70,(92,146,120)),(820,50,(74,128,72))]):
    z=b-am*(np.sin(x[0]/(260-40*n)+n*2)+.5*np.sin(x[0]/(97-10*n)+n)+.18*np.sin(x[0]/31.+n)); m=y>z[None]; col=np.array(c)*(1+.05*np.sin(x/83.+y/47.)*(n>0))[...,None]; a=np.where(m[...,None],col,a)
Image.fromarray(np.clip(a,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(2)).save('tex/cerros.png')
