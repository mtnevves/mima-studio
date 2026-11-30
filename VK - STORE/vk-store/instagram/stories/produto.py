"""Story de um aparelho com foto real do cliente.
Uso (dentro de instagram/stories): python3 produto.py produtos/<nome>.json  ->  produtos/<nome>.png (1080x1920)
destaque = 2 linhas de chamada no rodapé (sem número de WhatsApp, pedido do cliente em 30/11).
foto = arquivo em fotos/cliente (vertical 9:16); descer = pixels que a foto desce para abrir espaço ao título."""
import json,sys,subprocess,pathlib,tempfile,html
from PIL import Image,ImageFilter,ImageOps
b=pathlib.Path(__file__).resolve().parent; raiz=b.parent.parent
arq=pathlib.Path(sys.argv[1]).resolve(); d=json.loads(arq.read_text()); e=html.escape
f=lambda *p: raiz.joinpath(*p).as_uri()
# foto: amplia, dá nitidez leve (sem mexer na cor do aparelho) e completa o topo espelhando a parede
im=Image.open(raiz/"fotos/cliente"/d["foto"]).convert("RGB")
im=ImageOps.fit(im,(1080,1920),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.6,percent=60,threshold=2))
g=d.get("descer",0); base=Image.new("RGB",(1080,1920))
if g: base.paste(ImageOps.flip(im.crop((0,0,1080,g))),(0,0))
base.paste(im,(0,g))
foto=b/"produtos"/"_foto.jpg"; base.save(foto,quality=95)
fontes="".join(f"@font-face{{font-family:U;font-weight:{w};src:url({f('marca/fontes',f'unbounded-latin-{w}-normal.woff2')})}}" for w in (600,800))
col="".join(f'''<div style="position:static"><div style="position:static;font-size:30px;line-height:40px;font-weight:600;color:#D4D4D8">{e(r)}</div>
<div class=u style="position:static;margin-top:8px;font-weight:800;font-size:60px;line-height:72px">{e(v)}</div></div>''' for v,r in d["dados"])
pag=f'''<!doctype html><meta charset=utf-8><style>{fontes}
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@500;600;700&display=swap');
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:#0B0B0C;color:#fff;font-family:Inter,sans-serif}}div,img.a{{position:absolute}}
.u{{font-family:U;letter-spacing:-.035em}}</style>
<img class=a src="{foto.as_uri()}" style="left:0;top:0;width:1080px">
<div style="left:0;top:0;width:1080px;height:700px;background:linear-gradient(to bottom,rgba(11,11,12,1) 0%,rgba(11,11,12,.95) 40%,rgba(11,11,12,.76) 68%,rgba(11,11,12,.32) 86%,rgba(11,11,12,0))"></div>
<div style="left:0;bottom:0;width:1080px;height:660px;background:linear-gradient(to top,rgba(11,11,12,1) 0%,rgba(11,11,12,.97) 55%,rgba(11,11,12,.9) 74%,rgba(11,11,12,.7) 82%,rgba(11,11,12,.25) 91%,rgba(11,11,12,0))"></div>
<img class=a src="{f("marca/logo/vk-simbolo-laranja.svg")}" style="left:80px;top:208px;width:128px">
<div style="right:80px;top:224px;font-size:30px;font-weight:600;letter-spacing:.2em">SINOP · MT</div>
<div style="left:80px;right:80px;top:336px">
<div style="position:static;font-size:30px;line-height:40px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#FF7A1A">{e(d["chamada"])}</div>
<div class=u style="position:static;margin-top:16px;font-weight:800;font-size:128px;line-height:144px;white-space:nowrap">{e(d["titulo"])}</div>
<div style="position:static;margin-top:8px;font-size:48px;line-height:64px;font-weight:600">{e(d["apoio"])}</div></div>
<div style="left:80px;right:80px;top:1368px;display:flex;justify-content:space-between">{col}</div>
<div class=u style="left:80px;right:80px;bottom:168px;font-weight:800;font-size:96px;line-height:112px;white-space:nowrap">
<div style="position:static">{e(d["destaque"][0])}</div><div style="position:static;color:#FF7A1A">{e(d["destaque"][1])}</div></div>
<div style="right:80px;bottom:112px;font-size:30px;line-height:40px;font-weight:500;color:#A1A1AA">@vkstore.sinop</div>'''
with tempfile.NamedTemporaryFile("w",suffix=".html",delete=False,dir=b) as tmp: tmp.write(pag)
out=arq.with_suffix(".png")
subprocess.run(["google-chrome","--headless=new","--disable-gpu","--no-sandbox","--allow-file-access-from-files","--hide-scrollbars","--virtual-time-budget=5000","--window-size=1080,2100",f"--screenshot={out}",pathlib.Path(tmp.name).as_uri()],check=True,capture_output=True)
Image.open(out).convert("RGB").crop((0,0,1080,1920)).save(out); pathlib.Path(tmp.name).unlink(); foto.unlink(); print(out)
