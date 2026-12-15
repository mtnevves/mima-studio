# Recorte do iPhone laranja (13/12). Uso, dentro de fotos/estudio: python3 recortar-34797540.py 4 190  (borda, raio do canto)
import sys
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
off=int(sys.argv[1]); rad=int(sys.argv[2])
im=Image.open("34797540.jpg").convert("RGB")
a=np.asarray(im).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
o=(r>150)&(r-g>60)&(b<110)
rows=np.nonzero(o.sum(1)>400)[0]; cols=np.nonzero(o.sum(0)>600)[0]
y0,y1=rows.min(),rows.max(); x0,x1=cols.min(),cols.max()
ys=np.arange(y0+300,y1-250,8)
pL=np.polyfit(ys,[np.nonzero(o[y])[0].min() for y in ys],1); pR=np.polyfit(ys,[np.nonzero(o[y])[0].max() for y in ys],1)
xs=np.arange(x0+450,x1-200,8)
pT=np.polyfit(xs,[np.nonzero(o[:,x])[0].min() for x in xs],1); pB=np.polyfit(xs,[np.nonzero(o[:,x])[0].max() for x in xs],1)
X0=int(min(np.polyval(pL,[y0,y1]))-off-2); Y0=int(min(np.polyval(pT,[x0,x1]))-off-2)
X1=int(max(np.polyval(pR,[y0,y1]))+off+2); Y1=int(max(np.polyval(pB,[x0,x1]))+off+2)
W,H=X1-X0,Y1-Y0; S=3
yy,xx=np.mgrid[0:H*S,0:W*S]/S; yy=yy+Y0; xx=xx+X0
band=(xx>=np.polyval(pL,yy)-off)&(xx<=np.polyval(pR,yy)+off)&(yy>=np.polyval(pT,xx)-off)&(yy<=np.polyval(pB,xx)+off)
rr=Image.new("L",(W*S,H*S),0); ImageDraw.Draw(rr).rounded_rectangle((0,0,W*S-1,H*S-1),radius=rad*S,fill=255)
m=np.minimum(band.astype(np.uint8)*255,np.asarray(rr))
mk=Image.fromarray(m).resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(.7))
c=im.crop((X0,Y0,X1,Y1)).convert("RGBA"); c.putalpha(mk); c=c.crop(mk.getbbox()); c.save("34797540-recorte.png")
w,h=c.size; bg=Image.new("RGB",c.size,"#202024"); bg.paste(c,(0,0),c)
z=Image.new("RGB",(1280,300),"#888")
for n,(x,y) in enumerate([(0,0),(w-300,0),(0,h-300),(w-300,h-300)]): z.paste(bg.crop((x,y,x+300,y+300)),(n*320,0))
z.save("/tmp/claude-1000/s/541897747681/scratchpad/edge5.png"); print(c.size)
