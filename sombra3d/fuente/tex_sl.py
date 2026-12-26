"""Rótulos propios de San Lucero"""
import sys; exec(open('tex_calle.py').read().split("rot('r_pulp'")[0])
rot('r_colegio',1300,250,'#8c2f2a',[('COLEGIO SAN LUCERO','l',118,.5,.40,'#ffe9b8','#4a1512'),('despierta tu sombra','c',70,.5,.80,'#ffd36b',None)],'#ffd36b',41,.6)
rot('placa',400,200,'#f4f6f4',[('SAN LUCERO','p',40,.5,.18,'#8c2f2a',None),('SL 2731','p',88,.5,.62,'#15151a',None)],None,31,.6)
rot('r_pulp',1400,300,'#f4ead0',[('PANADERÍA','l',130,.5,.30,'#c0271d','#e8b83a'),('La Aurora','c',120,.5,.72,'#14507e',None)],'#1d6a63',1)
rot('af0',640,900,'#1f4a5a',[('¿YA TIENES','l',84,.5,.12,'#ffe9b8',None),('15?','l',190,.5,.30,'#ffc23c',None),('Tu sombra','c',96,.5,.70,'#ffffff',None),('está por despertar','c',72,.5,.82,'#ffffff',None)],'#ffc23c',42,.5)
rot('af1',640,900,'#e8dcc0',[('SE BUSCA','l',120,.5,.12,'#a01f1f',None),('EL CADEJO','l',104,.5,.76,'#1b1b22',None),('No se acerque','c',74,.5,.90,'#1b1b22',None)],'#a01f1f',43,.8)
im=Image.open('tex/af1.png'); d=ImageDraw.Draw(im); d.polygon([(170,590),(190,380),(150,250),(230,330),(300,300),(390,330),(470,240),(450,390),(470,590)],fill='#14141a'); [d.ellipse((x-34,400,x+34,456),fill='#ffb01c') for x in(262,378)]; [d.ellipse((x-12,408,x+12,448),fill='#14141a') for x in(262,378)]; im.save('tex/af1.png')
im=Image.open('tex/af0.png'); d=ImageDraw.Draw(im); d.polygon([(220,540),(230,430),(200,380),(250,400),(280,360),(290,410),(400,415),(440,370),(430,540),(400,540),(390,470),(280,470),(270,540)],fill='#0a141c'); im.save('tex/af0.png')
