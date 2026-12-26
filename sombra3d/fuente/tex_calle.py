"""Rótulos y carteles inventados, pintados a mano (nada de marcas reales)."""
from PIL import Image,ImageDraw,ImageFont,ImageFilter; import numpy as np, random
F={'l':'LilitaOne-Regular.ttf','p':'Poppins-ExtraBold.ttf','c':'Lobster-Regular.ttf'}
def gasta(im,s,k=1.):
    a=np.asarray(im.convert('RGB'),float); h,w=a.shape[:2]; r=np.random.default_rng(s); n=lambda e:np.asarray(Image.fromarray((r.random((max(2,h//e),max(2,w//e)))*255).astype('uint8')).resize((w,h),3),float)/255
    m=(n(6)*.3+n(20)*.4+n(70)*.3); a=a*(1-.30*k*np.clip((m-.45)*3,0,1))[...,None]+np.array([150,132,105])*(.22*k*np.clip((n(90)-.4)*2,0,1))[...,None]; e=np.asarray(Image.fromarray((r.random((3,max(8,w//14)))*255).astype('uint8')).resize((w,h),3),float)/255; a*=(1-.25*k*np.clip((e-.6)*2.5,0,1))[...,None]
    q=(n(3)*.5+n(9)*.5)>(.80-.02*k); a[q]=a[q]*.35+np.array([190,184,170])*.65; return Image.fromarray(np.clip(a,0,255).astype('uint8'))
def rot(n,w,h,fondo,L,borde=None,s=1,k=1.):
    im=Image.new('RGB',(w,h),fondo); d=ImageDraw.Draw(im)
    if borde: d.rectangle((10,10,w-11,h-11),outline=borde,width=10)
    for t,f,sz,x,y,c,som in L:
        fo=ImageFont.truetype(F[f],sz); b=d.textbbox((0,0),t,font=fo); X=int(x*w-(b[2]-b[0])/2-b[0]); Y=int(y*h-(b[3]-b[1])/2-b[1])
        if som: d.text((X+sz//16,Y+sz//16),t,font=fo,fill=som)
        d.text((X,Y),t,font=fo,fill=c)
    gasta(im,s,k).save(f'tex/{n}.png')
rot('r_pulp',1400,300,'#f4ead0',[('PULPERÍA','l',130,.5,.30,'#c0271d','#e8b83a'),('Don Chepe','c',120,.5,.72,'#14507e',None)],'#1d6a63',1)
rot('r_comedor',1300,240,'#ffd23f',[('COMEDOR','l',95,.27,.5,'#b51d1d',None),('La Bendición','c',105,.70,.5,'#17407a',None)],None,2)
rot('r_ferre',1500,240,'#1c4fa0',[('FERRETERÍA EL SURCO','l',125,.5,.5,'#ffffff','#0a2450')],'#f3c622',3)
rot('r_varie',1200,260,'#e3316f',[('Variedades','c',120,.5,.36,'#ffffff','#7a0f35'),('ROPA · ZAPATOS · JUGUETES','p',48,.5,.80,'#ffe36b',None)],None,4)
rot('r_repu',1300,230,'#f2f2ec',[('REPUESTOS','l',105,.30,.5,'#c81f1f',None),('El Sureño','c',110,.74,.5,'#1b1b1b',None)],'#c81f1f',5)
rot('r_farma',1100,240,'#f7fbf7',[('FARMACIA','l',120,.42,.5,'#0c7a43',None),('+','p',170,.86,.44,'#0c7a43',None)],'#0c7a43',6)
rot('r_zapa',1200,230,'#0f7f74',[('ZAPATERÍA','l',95,.30,.5,'#ffe9a8',None),('El Buen Paso','c',100,.72,.5,'#ffffff',None)],None,7)
rot('r_copias',900,230,'#f5f0dc',[('INTERNET','l',90,.5,.32,'#1a55b5',None),('copias · recargas','p',58,.5,.74,'#333333',None)],None,8)
rot('r_barber',800,240,'#20242c',[('Barbería','c',120,.5,.38,'#ffffff',None),('EL ESTILO','p',56,.5,.80,'#ff5b4a',None)],None,9)
rot('r_lico',1100,230,'#d8432a',[('GOLOSINAS','l',95,.30,.5,'#fff3d0',None),('Doña Tina','c',110,.74,.5,'#ffe14a',None)],None,10)
rot('m_baleada',900,900,'#fff6e0',[('BALEADAS','l',150,.5,.20,'#c4291c',None),('sencilla','c',100,.5,.42,'#27506e',None),('con huevo','c',100,.5,.57,'#27506e',None),('con todo','c',100,.5,.72,'#27506e',None),('¡PASE ADELANTE!','p',62,.5,.90,'#1c7a4a',None)],'#c4291c',11)
Ca=[('#f8f24a',['HAY','HIELO']),('#ff8fc0',['RECARGAS','AQUÍ']),('#9bf06a',['SE HACEN','FLETES']),('#ffb03a',['OFERTA','2 x 1']),('#7fe3ff',['HAY','TOPOGIGIOS']),('#f8f24a',['SE FÍA','MAÑANA'])]
for i,(c,t) in enumerate(Ca): rot('k%d'%i,420,300,c,[(t[0],'l',78,.5,.32,'#16161c',None),(t[1],'l',66 if len(t[1])>7 else 84,.5,.70,'#b0141c',None)],None,20+i,.35)
rot('placa',400,200,'#f4f6f4',[('HONDURAS','p',34,.5,.18,'#1a55b5',None),('HAB 2731','p',84,.5,.62,'#15151a',None)],None,31,.6)

rot('r_moto',1000,230,'#1b1c22',[('EL VELOZ DEL SUR','l',96,.5,.5,'#ffd23f','#c8201c')],None,33,.5)
