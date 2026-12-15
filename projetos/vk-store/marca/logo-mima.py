from pathlib import Path
from PIL import Image
import numpy as np
i=Image.open(str(Path(__file__).resolve().parents[3]/"mima/carrosseis/por-que-mima/assets/logo_claro.png")).convert("RGB").crop((0,0,348,64)).resize((2784,512),Image.LANCZOS)
a=np.asarray(i).astype(float); l=a.max(2)
al=np.clip((l-100)/60,0,1)*255
g=(a[...,1]-a[...,2])>60
o=np.zeros(a.shape[:2]+(4,),np.uint8); o[...,:3]=np.where(g[...,None],(183,243,74),(244,244,240)); o[...,3]=al
im=Image.fromarray(o); im.crop(im.getchannel("A").getbbox()).save("marca/mima-assinatura.png")
