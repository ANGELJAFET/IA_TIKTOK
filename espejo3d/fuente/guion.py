"""Tomas y tiempos. Sin voz grabada usa duraciones calculadas; voz2.py las cambia por las reales."""
import json,re
# (toma, antes, [(quién, texto)], después)
P=[('A01',.0,[('lia','Esta nota la escribí yo.')],.12),('A02',.05,[('lia','Y no me acuerdo.')],.35),
('A03',.05,[('lia','En mi pueblo hay una sola regla:')],.05),('A04',.05,[('lia','cuando la campana da las tres,')],.05),('A05',.0,[('lia','todos cerramos los ojos.')],.40),
('A06',.10,[('lia','Los abrimos…'),('lia','y ya son las cuatro.')],.30),('A07',.05,[('lia','Cada día nos falta una hora.')],.08),('A08',.05,[('lia','Y nadie pregunta.')],.25),
('A09',.05,[('lia','Pero yo me fijo.')],.12),('A10',.05,[('lia','Ayer mi casa era azul.')],.05),('A11',.05,[('lia','Hoy es rosada.')],.28),
('A12',.05,[('lia','El panadero apareció en el techo.')],.15),('A13',.05,[('lia','Y doña Berta…'),('lia','con bigote.')],.30),('A14',.05,[('berta','¡Las preguntas se hacen a las cuatro!')],.35),
('A15',.10,[('lia','Esa noche encontré más notas debajo de mi cama.')],.12),('A16',.05,[('lia','Todas con mi letra.')],.25),('A17',.05,[('lia','Día doce: se te volvió a olvidar.')],.20),('A18',.05,[('lia','Día noventa: ya casi.')],.22),('A19',.05,[('lia','Y la última: no mires hacia arriba.')],.55),
('A20',.35,[('lia','Así que a las tres…')],.30),('A21',.05,[('lia','cerré solo un ojo.')],.55),
('A22',.15,[('lia','Todo se quedó quieto.')],.15),('A23',.05,[('lia','Hasta las palomas.')],.30),('A24',.10,[('lia','Y algo tapó el sol.')],.45),
('A25',.35,[('lia','Era una mano.')],.20),('A26',.05,[('lia','Más grande que mi casa.')],.25),('A27',.05,[('lia','Movió al panadero.')],.12),('A28',.05,[('lia','Pintó una pared.')],.12),('A29',.05,[('lia','Y agarró a Domingo, mi gallo.')],.12),
('A30',.05,[('lia','¡Suéltalo!')],.35),('A31',.10,[('lia','La mano se detuvo.')],.20),('A32',.05,[('lia','Y yo…'),('lia','miré hacia arriba.')],.45),
('A33',.45,[('lia','Era una niña.')],.15),('A34',.05,[('lia','Con mis trenzas.'),('lia','Con mi cara.')],.40),('A35',.15,[('nina','Otra vez me descubriste.')],.35),
('A36',.05,[('lia','Tenía una pierna enyesada,')],.05),('A37',.05,[('lia','y una ventana por donde veía jugar a los demás.')],.25),
('A38',.05,[('nina','Yo no puedo salir.')],.25),('A39',.05,[('nina','Por eso te hice a ti.')],.30),('A40',.05,[('nina','De tres a cuatro…'),('nina','salgo contigo.')],.40),
('A41',.05,[('lia','Me borraba la memoria para no asustarme.')],.20),('A42',.05,[('lia','Le di la mano.')],.15),('A43',.10,[('lia','Bueno…'),('lia','un dedo.')],.35),('A44',.05,[('lia','Y prometió no borrarme nunca más.')],.35),
('A45',.05,[('lia','Pero entonces, en su cuarto…'),('lia','sonó una campana.')],1.35),('A46',.05,[('lia','Eran las tres.')],.25),('A47',.10,[('lia','Y ella…'),('lia','cerró los ojos.')],.55),('A48',2.6,[],.0),
('A49',.10,[('lia','Dime la verdad.')],.20),('A50',.05,[('lia','¿A ti nunca se te ha ido una hora…'),('lia','sin saber en qué?')],1.5)]
def estima():
    t=0; to=[];fr=[];pa=[]
    for id_,a,L,d in P:
        t0=t; t+=a
        for k,(q,tx) in enumerate(L):
            if k: t+=.22
            w=tx.split(); n=[.10+.052*len(re.sub(r'\W','',x)) for x in w]; u=t
            for x,m in zip(w,n): pa.append((round(u,3),round(u+m,3),x,q)); u+=m
            fr.append((q,round(t,3),round(u,3),tx,id_)); t=u
        t+=d; t=round(t*24)/24; to.append((id_,round(t0*24),round(t*24)))
    return dict(dur=t,tomas=to,palabras=pa,frases=fr)
if __name__=='__main__':
    d=estima(); json.dump(d,open('tiempos.json','w'),ensure_ascii=False); print(d['dur'],len(P)); import wave; w=wave.open('voz.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes(b'\0\0'*int(48000*d['dur'])); w.close()
