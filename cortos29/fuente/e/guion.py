"""Tomas de Mi gallo se tragó el sol. (toma, antes, [(quién, texto)], después)"""
import json,re
L='lia'; B='berta'
P=[('B01',.0,[(L,'Mi gallo se tragó el sol.')],.18),('B02',.05,[(L,'Bueno…'),(L,'eso dijeron todos.')],.22),
('B03',.05,[(L,'Ayer el sol bajó…')],.15),('B04',.05,[(L,'y siguió bajando.')],.45),
('B05',.05,[(L,'Llegó a mi calle.'),(L,'Del tamaño de un huevo.')],.20),('B06',.05,[(L,'Domingo lo miró…')],.25),('B07',.10,[(L,'y se hizo de noche.')],.45),
('B08',.12,[(B,'¡O lo escupe, o hay sopa!')],.20),('B09',.05,[(L,'Le dieron hasta el amanecer.')],.12),('B10',.10,[(L,'¿Cuál amanecer?')],.45),
('B11',.05,[(L,'Mientras tanto,'),(L,'le tendieron la ropa.')],.10),('B12',.05,[(L,'Le calentaron las tortillas.')],.12),('B13',.05,[(L,'Y los girasoles…'),(L,'se voltearon a verlo.')],.35),
('B14',.05,[(L,'Yo probé con cosquillas.')],.12),('B15',.05,[(L,'Con un susto.')],.36),('B16',.05,[(L,'Con pimienta.')],.75),('B17',.20,[(L,'Nada.')],.40),
('B18',.05,[(L,'Pero Domingo andaba raro.')],.08),('B19',.05,[(L,'No comía.'),(L,'No cantaba.')],.15),('B20',.05,[(L,'Caminaba con las patas juntas.')],.15),('B21',.05,[(L,'Y se arrancaba las plumas del pecho.')],.30),
('B22',.05,[(L,'Y cada hora brillaba menos.')],.35),('B23',.10,[(B,'¡Se acabó el tiempo!')],.25),
('B24',.10,[(L,'Lo abracé.')],.20),('B25',.05,[(L,'Y entonces lo oí.')],1.45),('B26',.05,[(L,'No venía del buche.'),(L,'Venía de más abajo.')],.30),
('B27',.10,[(L,'Domingo…'),(L,'levántese.')],.35),('B28',1.15,[],.0),('B29',.15,[(L,'No se lo había tragado.')],.20),('B30',.05,[(L,'Lo estaba empollando.')],.45),
('B31',.05,[(L,'El sol viejo venía frío.'),(L,'Y alguien tenía que darle calor.')],.25),
('B32',.05,[(L,'Hay un pingüino que hace lo mismo:'),(L,'dos meses con el huevo en las patas, sin comer.')],.10),('B33',.05,[(L,'Y es el papá.')],.35),
('B34',.10,[(L,'Y a las tres de la mañana…')],.55),('B35',.25,[(L,'amaneció.')],.60),('B36',1.05,[],.0),
('B37',.10,[(L,'No sabía volar.')],.25),('B38',.05,[(L,'Domingo tampoco.')],.55),('B39',.10,[(L,'Pero le enseñó.')],.60),('B40',2.1,[],.0),('B41',1.7,[],.0),
('B42',.05,[(L,'Ahora sale todos los días.')],.20),('B43',.10,[(L,'Los domingos se queda un ratito más.')],.30),
('B44',.05,[(L,'Así que si un día amanece tarde…'),(L,'no hagas bulla.')],.35),('B45',.10,[(L,'Está con su papá.')],3.0)]
def estima():
    t=0; to=[];fr=[];pa=[]
    for id_,a,Q,d in P:
        t0=t; t+=a
        for k,(q,tx) in enumerate(Q):
            if k: t+=.22
            w=tx.split(); n=[.10+.052*len(re.sub(r'\W','',x)) for x in w]; u=t
            for x,m in zip(w,n): pa.append((round(u,3),round(u+m,3),x,q)); u+=m
            fr.append((q,round(t,3),round(u,3),tx,id_)); t=u
        t+=d; t=round(t*24)/24; to.append((id_,round(t0*24),round(t*24)))
    return dict(dur=t,tomas=to,palabras=pa,frases=fr)
if __name__=='__main__':
    d=estima(); json.dump(d,open('tiempos.json','w'),ensure_ascii=False); print(d['dur'],len(P)); import wave; w=wave.open('voz.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes(b'\0\0'*int(48000*d['dur'])); w.close()
