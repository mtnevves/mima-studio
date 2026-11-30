"""Uso (dentro de instagram/stories): python3 gerar.py
Lê stories.json e grava png/<id>.png em 1080x1920. Faixa livre: topo até 200 px e base a partir de 1760 px (interface do Instagram).
quadro = [left, top, largura, altura, posição x %, posição y %]; sombra = [altura em cima, altura embaixo]."""
import json,subprocess,pathlib,tempfile,html
from PIL import Image
b=pathlib.Path(__file__).resolve().parent; raiz=b.parent.parent
f=lambda *p: raiz.joinpath(*p).as_uri()
e=lambda s: html.escape(s).replace("\n","<br>")
fontes="".join(f"@font-face{{font-family:U;font-weight:{w};src:url({f('marca/fontes',f'unbounded-latin-{w}-normal.woff2')})}}" for w in (600,800))
(b/"png").mkdir(exist_ok=True)
for d in json.loads((b/"stories.json").read_text()):
    claro=d.get("claro")
    bg,tx,sub,ac,logo=("#F4F4F5","#0B0B0C","#27272A","#C2410C","preto") if claro else ("#0B0B0C","#FFFFFF","#E4E4E7","#FF7A1A","laranja")
    rgb=lambda a: f"rgba({int(bg[1:3],16)},{int(bg[3:5],16)},{int(bg[5:7],16)},{a})"
    l,t,w,h,fx,fy=d["quadro"]; ca,cb=d["sombra"]
    som=lambda alt,lado: f'<div style="left:0;{lado}:0;width:1080px;height:{alt}px;background:linear-gradient(to {"bottom" if lado=="top" else "top"},{rgb(1)} 0%,{rgb(.97)} 34%,{rgb(.82)} 56%,{rgb(.45)} 76%,{rgb(0)})"></div>'
    luz="" if claro else '<div style="inset:0;mix-blend-mode:screen;background:radial-gradient(circle at 70% 56%,rgba(255,122,26,.16),rgba(255,122,26,0) 46%)"></div>'
    pag=f'''<!doctype html><meta charset=utf-8><style>{fontes}
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@500;600&display=swap');
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:{bg};color:{tx};font-family:Inter,sans-serif}}div,img.a{{position:absolute}}
.u{{font-family:U;letter-spacing:-.035em}}</style>
<div style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;background:url({f("fotos/estudio",d["foto"])}) {fx}% {fy}%/cover no-repeat;-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 14%,#000 86%,transparent 100%)"></div>
{luz}{som(ca,"top")}{som(cb,"bottom")}
<img class=a src="{f(f"marca/logo/vk-simbolo-{logo}.svg")}" style="left:80px;top:232px;width:136px">
<div style="right:80px;top:248px;font-size:30px;font-weight:600;letter-spacing:.2em">SINOP · MT</div>
<div style="left:80px;right:80px;top:392px"><div class=u style="position:static;font-weight:800;font-size:{d.get("corpo",124)}px;line-height:136px">{e(d["titulo"])}</div>
<div style="position:static;margin-top:24px;font-size:44px;line-height:64px;font-weight:500;color:{sub};max-width:860px">{e(d["apoio"])}</div></div>
<div style="left:80px;right:80px;bottom:176px">
<div style="position:static;font-size:30px;font-weight:600;letter-spacing:.2em;color:{sub}">WHATSAPP →</div>
<div class=u style="position:static;margin-top:16px;font-weight:800;font-size:76px;line-height:88px;color:{ac};white-space:nowrap">(66) 99215-8231</div>
<div style="position:static;margin-top:24px;font-size:38px;line-height:56px;font-weight:600">Segunda a sábado, das 9h às 19h</div>
<div style="position:static;font-size:36px;line-height:56px;font-weight:500;color:{sub}">@vkstore.sinop</div></div>'''
    with tempfile.NamedTemporaryFile("w",suffix=".html",delete=False,dir=b) as tmp: tmp.write(pag)
    out=b/"png"/f'{d["id"]}.png'
    subprocess.run(["google-chrome","--headless=new","--disable-gpu","--no-sandbox","--allow-file-access-from-files","--hide-scrollbars","--virtual-time-budget=5000","--window-size=1080,2100",f"--screenshot={out}",pathlib.Path(tmp.name).as_uri()],check=True,capture_output=True)
    Image.open(out).convert("RGB").crop((0,0,1080,1920)).save(out); pathlib.Path(tmp.name).unlink(); print(out.name)
# folha para conferir
ps=sorted((b/"png").glob("*.png")); W,H=360,640
c=Image.new("RGB",(24+(W+24)*4,24+(H+24)*2),"#DCDCE0")
for n,p in enumerate(ps): c.paste(Image.open(p).resize((W,H),Image.LANCZOS),(24+n%4*(W+24),24+n//4*(H+24)))
c.save(b/"folha-stories.png")
