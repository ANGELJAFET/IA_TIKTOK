"""define dónde corta cada toma, amarrado a las palabras"""
import json; T=json.load(open('tiempos.json')); F=T['frases']; f=lambda t:next(q for q in F if q[3].startswith(t)); a=lambda t:f(t)[1]; b=lambda t:f(t)[2]
C=[('S01',0),('S02',a('Y la culpa')-.05),('S03',a('Juanchi escribe')-.12),('S04',a('Ayer')-.05),('S05',a('Uno bonito')-.02),('S06',a('y otro')-.02),('S07',a('¡Listo')-.12),('S08',a('Ella contest')-.05),
('S09',a('Y desde ent')-.18),('S10',a('Crucé')-.35),('S11',a('Cruzó')-.18),('S12',a('Me subí')-.22),('S13',b('Me subí')+.05),('S14',b('¿Para')-.02),('S15',a('Corrí')-.22),('S16',b('Corrí')+.05),('S17',b('Corrí')+.70),('S17b',a('¡Le juro')-.12),
('S18',a('Juanchi…')-.55),('S19',a('Uy… eso')-.15),('S20',a('¿Y por')-.08),('S21',a('Cuando')-.08),('S21b',a('¡lo inv')-.04),('S22',a('¡Pero')-.22),('S23',b('¡Pero')+.05),('S24',b('¡Pero')+1.72),('S25',b('¡Pero')+2.95),('S26',b('¡Pero')+4.15),
('S27',a('¡Arreg')-.10),('S28',a('¿Quién')-.10),('S29',a('Uy… no')-.18),('S30',a('Y el que')-.80),('S31',a('era don')-.12),('S32',a('Con flores')-.06),('S33',a('Mijo')-.30),('S34',a('Dice que')-.06),('S35',b('Dice que')+.10),('S36',a('Yo sé')-.20),('S37',a('Por eso')-.03),
('S38',a('Y se hizo')-.25),('S39',a('A mí me')-.40),('S40',b('A mí me')+.08),('S41',a('Hoy es')-.12),('S42',a('A mí tam')-.35),('S43',a('La próx')-.35),('S44',b('La próx')+.12)]
n=[round(t*24) for _,t in C]+[round(T['dur']*24)]; T['tomas']=[(C[i][0],n[i],n[i+1]) for i in range(len(C))]; json.dump(T,open('tiempos.json','w'),ensure_ascii=False)
for i,x,y in T['tomas']: print(i,round((y-x)/24,2),end=' | ')
print(len(C),n[-1])
