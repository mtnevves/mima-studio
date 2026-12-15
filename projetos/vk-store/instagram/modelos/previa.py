"""Uso (dentro de instagram/): python3 modelos/previa.py semanas/AAAA-MM-DD   (data da segunda; artes já geradas)
Grava <pasta>/previa.png: os 6 posts em colunas de segunda, quarta e sexta, para o cliente aprovar."""
import sys,pathlib,subprocess,tempfile,datetime
from PIL import Image
b=pathlib.Path(__file__).resolve().parent.parent; p=b/sys.argv[1]; f=b.parent/"marca/fontes"
seg=datetime.date.fromisoformat(p.name); dia=lambda n:(seg+datetime.timedelta(n)).strftime("%d/%m")
pngs=sorted((p/"png").glob("[1-6]-*.png"))
if len(pngs)!=6: sys.exit(f"esperava 6 artes numeradas, achei {len(pngs)}")
falta="[" in "".join(l for l in (p/"posts.json").read_text().splitlines() if '": "' in l and '"precisa"' not in l and "[ " not in l)
nota="Prévia para aprovar. O que está entre colchetes entra quando você mandar." if falta else "Prévia para aprovar."
css="".join(f"@font-face{{font-family:U;font-weight:{w};src:url({(f/f'unbounded-latin-{w}-normal.woff2').as_uri()})}}" for w in (700,800))
css+="body{margin:0;background:#DCDCE0;color:#0B0B0C;font-family:Inter,sans-serif;width:1440px;height:1412px;position:relative}div,img{position:absolute}"
h=f'<img src="{(b.parent/"marca/logo/vk-simbolo-preto.svg").as_uri()}" style="left:40px;top:44px;width:112px"><div style="left:184px;top:40px;font:800 40px/56px U;letter-spacing:-.03em">Semana de {dia(0)} a {dia(4)}</div><div style="left:40px;top:120px;font-size:28px;color:#3F3F46">{nota}</div>'
for c,(nome,n) in enumerate([("Segunda",0),("Quarta",2),("Sexta",4)]):
    h+=f'<div style="left:{40+c*464}px;top:200px;font:700 28px/40px U;color:#C2410C">{nome}, {dia(n)}</div>'
    for l,img in enumerate(pngs[c*2:c*2+2]):
        h+=f'<img src="{img.as_uri()}" style="left:{40+c*464}px;top:{256+l*576}px;width:432px;height:540px">'
t=tempfile.NamedTemporaryFile("w",suffix=".html",delete=False); t.write(f"<!doctype html><meta charset=utf-8><style>{css}</style><body>{h}"); t.close()
out=p/"previa.png"
subprocess.run(["google-chrome","--headless=new","--disable-gpu","--no-sandbox","--allow-file-access-from-files","--hide-scrollbars","--virtual-time-budget=4000","--window-size=1440,1700",f"--screenshot={out}","file://"+t.name],check=True,capture_output=True)
Image.open(out).convert("RGB").crop((0,0,1440,1412)).save(out); pathlib.Path(t.name).unlink(); print(out)
