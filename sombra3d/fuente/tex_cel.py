from PIL import Image,ImageDraw,ImageFont,ImageFilter
import subprocess
F=lambda s:ImageFont.truetype('LilitaOne-Regular.ttf',s)
foto=Image.open('/mnt/project-files/video-ia-3d/llamada-de-mama/personajes/mama.png').convert('RGB').crop((250,60,590,400)).resize((300,300),Image.LANCZOS)
def pantalla(sal,sub,btn,col):
    W,H=560,1160; im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): k=y/H; d.line((0,y,W,y),fill=tuple(int(a+(b-a)*k) for a,b in zip(col[0],col[1])))
    m=Image.new('L',(300,300),0); ImageDraw.Draw(m).ellipse((0,0,299,299),fill=255); d.ellipse((118,238,442,562),fill='white'); im.paste(foto,(130,250),m)
    d.text((W/2,120),sub,font=F(52),fill='#ffffff',anchor='mm'); d.text((W/2,670),'Mamá',font=F(150),fill='#ffffff',anchor='mm')
    for x,c,cr in btn:
        d.ellipse((x-74,940-74,x+74,940+74),fill=c)
        d.arc((x-34,940-(12 if cr else 20),x+34,940+(44 if cr else 48)),200 if cr else 20,340 if cr else 160,fill='white',width=20)
    im.save(sal)
pantalla('tex/cel_en.png','En altavoz',((280,'#e23b3b',1),),((26,84,120),(12,30,58))); pantalla('tex/cel_entra.png','Llamada entrante',((150,'#e23b3b',1),(410,'#2fae57',0)),((38,110,96),(12,44,58)))
