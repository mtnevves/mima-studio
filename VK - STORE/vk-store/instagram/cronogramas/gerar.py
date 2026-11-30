"""Uso: python3 gerar.py AAAA-MM-DD.json  -> AAAA-MM-DD.pdf (uma página, para WhatsApp).
JSON: {"semana":"...","prazo":"...","posts":[{"dia","data","tema","formato","titulo","resumo","preciso"}]}"""
import json,sys,subprocess,pathlib,html,tempfile
b=pathlib.Path(__file__).resolve().parent; j=pathlib.Path(sys.argv[1]).resolve(); d=json.loads(j.read_text()); e=lambda x:html.escape(x or "")
ft=(b.parent.parent/"marca/fontes").as_uri(); H=480+400*len(d["posts"])
cards="".join(f'''<div class=c><div class=d><b>{e(p["dia"])}</b><span>{e(p["data"])}</span></div><div class=t><i>{e(p["tema"])} · {e(p["formato"])}</i><h2>{e(p["titulo"])}</h2><p>{e(p["resumo"])}</p>{f'<p class=n>Precisamos de você: {e(p["preciso"])}</p>' if p.get("preciso") else ""}</div></div>''' for p in d["posts"])
s=f'''<!doctype html><meta charset=utf-8><style>@font-face{{font-family:U;font-weight:700;src:url({ft}/unbounded-latin-700-normal.woff2)}}@font-face{{font-family:U;font-weight:800;src:url({ft}/unbounded-latin-800-normal.woff2)}}
@page{{size:1080px {H}px;margin:0}}*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:{H}px;background:#0B0B0C;color:#fff;font-family:Inter;padding:72px;-webkit-print-color-adjust:exact;overflow:hidden}}
.k{{font:800 56px U;color:#FF7A1A;letter-spacing:-.04em}}h1{{font:700 52px/1.15 U;letter-spacing:-.03em;margin:28px 0 12px}}.s{{font-size:30px;color:#D4D4D8;margin-bottom:40px}}
.c{{background:#F4F4F5;color:#18181B;border-radius:32px;display:flex;margin-bottom:28px;overflow:hidden;min-height:340px}}.d{{background:#FF7A1A;color:#0B0B0C;width:200px;flex-shrink:0;padding:36px 28px;display:flex;flex-direction:column;gap:8px}}.d b{{font:700 34px U}}.d span{{font-size:26px;font-weight:600;white-space:nowrap}}
.t{{padding:34px 36px}}i{{font-style:normal;font-size:26px;font-weight:600;color:#C2410C}}h2{{font:700 36px/1.2 U;letter-spacing:-.03em;margin:10px 0 14px}}p{{font-size:28px;line-height:1.4;color:#3F3F46}}.n{{margin-top:16px;font-weight:600;color:#18181B}}.f{{font-size:30px;line-height:1.45;margin-top:36px}}</style>
<div class=k>vk</div><h1>Posts da semana</h1><div class=s>{e(d["semana"])}</div>{cards}<div class=f>{e(d["prazo"])}</div>'''
with tempfile.NamedTemporaryFile("w",suffix=".html",delete=False) as f: f.write(s)
subprocess.run(["google-chrome","--headless=new","--disable-gpu","--no-sandbox","--allow-file-access-from-files","--no-pdf-header-footer","--virtual-time-budget=4000",f"--print-to-pdf={j.with_suffix('.pdf')}","file://"+f.name],check=True,capture_output=True); pathlib.Path(f.name).unlink()
