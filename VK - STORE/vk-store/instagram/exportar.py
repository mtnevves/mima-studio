"""Uso: python3 exportar.py semanas/AAAA-MM-DD
Lê posts.html da pasta (cada <section id> com um .post 360x450) e grava png/<id>.png em 1080x1350.
O estilo vem de ../posts.html (modelos da marca)."""
import re,sys,subprocess,pathlib,tempfile
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
base=pathlib.Path(__file__).resolve().parent
pasta=(base/sys.argv[1]).resolve()
css=re.search(r"<style>(.*?)</style>",(base/"posts.html").read_text(),re.S)[1].replace("../marca",(base.parent/"marca").as_uri())
extra="body{background:#000;padding:0;margin:0;display:block}.post{zoom:3}"
src=(pasta/"posts.html").read_text()
own="".join(re.findall(r"<style>(.*?)</style>",src,re.S))
(pasta/"png").mkdir(exist_ok=True)
def um(par):
    id_,body=par
    body=body.replace("../../../renders",(base.parent/"renders").as_uri()).replace("../../../fotos",(base.parent/"fotos").as_uri())
    with tempfile.NamedTemporaryFile("w",suffix=".html",delete=False) as f:
        f.write(f"<!doctype html><meta charset=utf-8><style>{css}{own}{extra}</style>{body}")
    out=pasta/"png"/f"{id_}.png"
    subprocess.run(["google-chrome","--headless=new","--disable-gpu","--no-sandbox","--allow-file-access-from-files","--hide-scrollbars","--virtual-time-budget=4000","--window-size=1080,1600",f"--screenshot={out}","file://"+f.name],check=True,capture_output=True)
    Image.open(out).convert("RGB").crop((0,0,1080,1350)).save(out); pathlib.Path(f.name).unlink(); print(out.name)
with ThreadPoolExecutor(6) as ex: list(ex.map(um,re.findall(r'<section id="([^"]+)">(.*?)</section>',src,re.S)))
