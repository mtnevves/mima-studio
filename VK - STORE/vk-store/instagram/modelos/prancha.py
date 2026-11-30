"""Catálogo: modelos-vk-N.png, 9 por folha, com o código embaixo de cada um."""
from PIL import Image,ImageDraw,ImageFont
import glob,pathlib
b=pathlib.Path(__file__).resolve().parent; f=sorted(glob.glob(str(b/"exemplos/png/m*.png")))
fonte=ImageFont.load_default(size=28)
for n in range((len(f)+8)//9):
    c=Image.new("RGB",(1680,2235),"#E4E4E7");d=ImageDraw.Draw(c)
    for k,p in enumerate(f[n*9:n*9+9]):
        x,y=15+k%3*555,15+k//3*740
        c.paste(Image.open(p).resize((540,675),Image.LANCZOS),(x,y))
        cod,nome=pathlib.Path(p).stem.split("-",1); d.text((x,y+688),f"{cod.upper()}  {nome}",fill="#0B0B0C",font=fonte)
    c.save(b/f"modelos-vk-{n+1}.png")
