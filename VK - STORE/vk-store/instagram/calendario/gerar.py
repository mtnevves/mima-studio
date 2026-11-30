"""Uso (dentro de instagram/calendario/): python3 gerar.py
Lê 2026-12.py e grava CALENDARIO-2026-12.md e CALENDARIO-2026-12.pdf (interno, nunca vai ao cliente)."""
import pathlib, runpy, subprocess, html, tempfile
b = pathlib.Path(__file__).resolve().parent
d = runpy.run_path(str(b / "2026-12.py")); S, T = d["SEMANAS"], d["TAREFAS"]
e = html.escape
NOME = dict(pronto="Pronto para fazer", conferir="Conferir na semana", cliente="Depende dele")
posts = [x for s in S for _, _, ps in s[3] for x in ps]
conta = {k: sum(x["base"] == k for x in posts) for k in NOME}

md = ["# Calendário interno VK · 30/11/2026 a 01/01/2027", "",
      "Só MIMA. O cliente recebe apenas a semana. Para mudar, editar `2026-12.py` e rodar `gerar.py`.", "",
      f"{len(posts)} posts: " + ", ".join(f"{conta[k]} {NOME[k].lower()}" for k in NOME) + ".", ""]
for n, (nome, _, montar, dias) in enumerate(S, 1):
    md += [f"## Semana {n} · {nome} (montar em {montar})", "", f"**Foco para o cliente:** {d['FOCOS'][n - 1]}", "", "| Dia | Modelo | Tema | Base | Pedir ao cliente | Plano B | Situação |", "|---|---|---|---|---|---|---|"]
    for dia, marco, ps in dias:
        for x in ps:
            md.append(f'| {dia}{" · " + marco if marco else ""} | {x["cod"]} | {x["tema"]} | {NOME[x["base"]]} | {x["pedir"]} | {x["planob"]} | {x["sit"]} |')
    md.append("")
md += ["## Tarefas da MIMA", ""] + [f"- **{a}:** {t}" for a, t in T]
(b / "CALENDARIO-2026-12.md").write_text("\n".join(md) + "\n")

fontes = (b.parent.parent / "marca/fontes").as_uri()
arq = [b.parent.parent / f"marca/fontes/unbounded-latin-{w}-normal.woff2" for w in (700, 800)]
peso = lambda f: "800" if "800" in f.name else "700"
faces = "".join(f'@font-face{{font-family:U;font-weight:{peso(f)};src:url({f.as_uri()})}}' for f in arq)
css = faces + """
@page{size:A4 landscape;margin:0}*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter,'Noto Sans',sans-serif;color:#0B0B0C;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:297mm;height:209.6mm;padding:9mm 10mm;overflow:hidden;page-break-after:always;display:flex;flex-direction:column}
h1{font:800 19pt U;letter-spacing:-.03em}h1 b{color:#C2410C}
.topo{display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:5mm}
.leg{display:flex;gap:6mm;font-size:8.5pt;color:#3F3F46}.leg i{display:inline-block;width:3mm;height:3mm;margin-right:1.5mm;vertical-align:-.3mm}
.pronto{background:#0B0B0C}.conferir{background:#A1A1AA}.cliente{background:#FF7A1A}
.lin{flex:1;display:grid;grid-template-columns:34mm 1fr 1fr 1fr;gap:2mm;margin-bottom:2mm;min-height:0}
.cab{display:grid;grid-template-columns:34mm 1fr 1fr 1fr;gap:2mm;font:700 9pt U;margin-bottom:2mm}
.sem{font:700 9.5pt/1.3 U;padding-top:2mm}.sem span{display:block;font:400 8pt Inter,sans-serif;color:#52525B;margin-top:1.5mm}
.dia{background:#F4F4F5;padding:2mm 2.5mm;display:flex;flex-direction:column;gap:1.6mm}
.data{display:flex;justify-content:space-between;align-items:baseline}.data b{font:800 11pt U}.data em{font:600 7.5pt Inter,sans-serif;color:#C2410C}
.post{display:grid;grid-template-columns:2mm 8.5mm 1fr;gap:1.8mm;font-size:8.6pt;line-height:1.25}
.post u{text-decoration:none;display:block}.post s{text-decoration:none;font-weight:700;color:#52525B}
table{border-collapse:collapse;width:100%;font-size:8.2pt;line-height:1.28}
th{text-align:left;font:700 8pt U;padding:0 2mm 2mm 0}td{padding:1.15mm 3mm 1.15mm 2mm;vertical-align:top}
tr:nth-child(even) td{background:#F4F4F5}
h2{font:700 11pt U;margin:7mm 0 3mm}.tar{font-size:8.4pt}.tar div{display:grid;grid-template-columns:22mm 1fr;padding:.8mm 0}.tar b{color:#C2410C}
"""
leg = "".join(f'<span><i class="{k}"></i>{NOME[k]} ({conta[k]})</span>' for k in NOME)
p1 = f'<div class="pg"><div class="topo"><h1><b>vk</b> · dezembro 2026</h1><div class="leg">{leg}</div></div><div class="cab"><div></div><div>Segunda</div><div>Quarta</div><div>Sexta</div></div>'
for n, (nome, _, montar, dias) in enumerate(S, 1):
    p1 += f'<div class="lin"><div class="sem">{e(nome)}<span>Montar no sábado, {montar}</span></div>'
    for dia, marco, ps in dias:
        p1 += f'<div class="dia"><div class="data"><b>{dia}</b><em>{e(marco)}</em></div>' + "".join(
            f'<div class="post"><u class="{x["base"]}"></u><s>{x["cod"]}</s><span>{e(x["tema"])}</span></div>' for x in ps) + "</div>"
    p1 += "</div>"
p1 += "</div>"
linhas = "".join(f'<tr><td><b>{dia}</b></td><td>{x["cod"]}</td><td>{e(x["pedir"])}</td><td>{e(x["planob"])}</td></tr>'
                 for s in S for dia, _, ps in s[3] for x in ps if x["base"] == "cliente")
p2 = (f'<div class="pg"><div class="topo"><h1>O que pedir e <b>plano B</b></h1><div class="leg"><span>Uso interno MIMA</span></div></div>'
      f'<table><tr><th style="width:17mm">Dia</th><th style="width:14mm">Post</th><th style="width:112mm">Pedir ao cliente</th><th>Se não chegar</th></tr>{linhas}</table>'
      '<h2>Tarefas da MIMA</h2><div class="tar">' + "".join(f"<div><b>{a}</b>{e(t)}</div>" for a, t in T) + "</div></div>")
with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
    f.write(f"<!doctype html><meta charset=utf-8><style>{css}</style>{p1}{p2}")
pdf = b / "CALENDARIO-2026-12.pdf"
subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox", "--allow-file-access-from-files", "--no-pdf-header-footer", "--virtual-time-budget=4000", f"--print-to-pdf={pdf}", "file://" + f.name], check=True, capture_output=True)
pathlib.Path(f.name).unlink()
# conferência das regras
from datetime import date
for nome, _, _, dias in S:
    cods = [x["cod"] for _, _, ps in dias for x in ps]
    if len(cods) != 6 or len(set(cods)) != 6: print("revisar semana:", nome, cods)
for _, _, _, dias in S:
    for (dia, _, _), wd in zip(dias, (0, 2, 4)):
        dd, mm = map(int, dia.split("/"))
        if date(2027 if mm == 1 else 2026, mm, dd).weekday() != wd: print("dia errado:", dia)
print(len(posts), "posts", conta)
