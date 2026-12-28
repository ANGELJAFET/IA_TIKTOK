"""En la laptop los dibujos ya vienen hechos (mallas_*.npz): estas funciones solo ocupan el lugar."""
import math, numpy as np
KK=7.9/790; KM=8.2/1080
class Nada:
    it=(1,)
    def __getattr__(s,n):
        if n.startswith('__'): raise AttributeError(n)
        return s
    def __call__(s,*a,**k): return s
NA=Nada(); PO=A=Dib=box=elip=Polygon=LineString=unary_union=frente_=corre_f=espalda=robot=bulto=polvo_b=polvo_r=guerra=bruma=masc=masc_atras=koki=NA; EX={}
def E(**k): return {}
def pista(*a,**k): return {}
def habla(e,*a,**k): return {}
RB=[('caldera',11.4),('radio',11.0),('faro',22.0),('grua',18.5)]
