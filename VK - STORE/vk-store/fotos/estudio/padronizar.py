"""Deixa todas as fotos com o mesmo tom da marca: tom/<nome>.jpg (escuras: preto neutro; claras: cinza #F4F4F5; laranja fica)."""
import numpy as np
from PIL import Image
D={"airpods-preto":9204671,"iphone-airpods-preto":13387311,"ipad-preto":13570174,"iphone-preto-brilho":14660026,"macbook-preto":129208,"airpods-estojo-preto":10885667,"iphone-preto":13469799,"iphone-dupla-preto":36267875}
C={"watch-claro":9142237,"watch-milanes-claro":12307366,"airpods-claro":4812934,"iphone-teclado-claro":37889435}
def g(n): return np.asarray(Image.open(f"{n}.jpg").convert("L")).astype(float)
def sv(a,n,k): 
    i=Image.fromarray(np.clip(a,0,255).astype("uint8")); i.save(f"tom/{n}.jpg",quality=93)
for n,i in D.items():
    a=g(i); lo=np.percentile(a,15); hi=np.percentile(a,99.7); t=np.clip((a-lo)/(hi-lo),0,1)**1.12
    sv(t[...,None]*(np.array([240,240,243])-np.array([11,11,12]))+np.array([11,11,12]),n,0)
for n,i in C.items():
    a=g(i); hi=np.percentile(a,75); t=np.clip(a/hi,0,1.02)
    sv(t[...,None]*np.array([244,244,245]),n,0)
