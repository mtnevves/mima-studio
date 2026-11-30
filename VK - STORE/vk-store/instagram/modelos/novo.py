"""Monta a semana pelo código dos modelos (ver modelos-vk-1..4.png).
Uso (dentro de instagram/): python3 modelos/novo.py 2026-11-30 m01 m02 m03 m04 m05 m06
Cria semanas/<data>/ com posts.json (preencher o que está entre [ ]), pedir-ao-cliente.txt e legendas.md.
Depois: python3 modelos/gerar.py semanas/<data>   (--rascunho para ver antes de ter os dados)"""
import json,sys,pathlib
b=pathlib.Path(__file__).resolve().parent.parent
if len(sys.argv)<3: sys.exit(__doc__)
alvo=sys.argv[1]; p=pathlib.Path(alvo) if "/" in alvo else b/"semanas"/alvo
if (p/"posts.json").exists(): sys.exit(f"já existe {p/'posts.json'}; não sobrescrevo")
M={d["id"][:3]:d for d in json.loads((b/"modelos/exemplos/posts.json").read_text())}
cods=[c.lower() for c in sys.argv[2:]]
falta=[c for c in cods if c not in M]
if falta: sys.exit("código inexistente: "+", ".join(falta))
dias=["Segunda","Segunda","Quarta","Quarta","Sexta","Sexta"] if len(cods)==6 else [f"Post {i+1}" for i in range(len(cods))]
posts=[]; pedir=["Para os posts da semana, preciso disto:",""]; leg=[f"# Legendas · semana de {p.name}",""]
for n,(c,dia) in enumerate(zip(cods,dias),1):
    d=dict(M[c]); nome=d["id"][4:]; d["id"]=f"{n}-{c}-{nome}"; posts.append(d)
    if not d["precisa"].startswith("nada"): pedir.append(f"*{dia}* ({nome.replace('-',' ')}): {d['precisa']}.")
    leg+=[f"## {dia} · {nome.replace('-',' ')} ({c.upper()})","[gancho]","","[motivo]","","[ação]","","#vk #sinopmt #sinop",""]
p.mkdir(parents=True,exist_ok=True)
(p/"posts.json").write_text(json.dumps(posts,ensure_ascii=False,indent=1))
(p/"pedir-ao-cliente.txt").write_text("\n".join(pedir)+"\n")
(p/"legendas.md").write_text("\n".join(leg))
print(p)
