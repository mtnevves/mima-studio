"""Uso (dentro de instagram/): python3 modelos/gerar.py <pasta> [--rascunho]
Lê <pasta>/posts.json, escreve posts.html e exporta PNG 1080x1350.
Regras VK: sem canto arredondado, sem caixa, sem linha; degradê integrado à foto. Medidas em px da arte final (múltiplos de 8).
Campos: id, modelo, tema (preto|claro|brasa|laranja), foto, foto2, x, y, zoom, sombra, titulo, apoio, preco, itens, acao, rotulo"""
import json,sys,subprocess,pathlib,html
b=pathlib.Path(__file__).resolve().parent.parent; p=b/sys.argv[1]
e=lambda s:html.escape(str(s or "")).replace("\n","<br>")
F="../../../fotos/estudio/"; LOGO="../../../fotos/../marca/logo/vk-simbolo-"
P,C,L,BR="#0B0B0C","#F4F4F5","#FF7A1A","#8F3206"
TEMAS={"preto":dict(bg=P,tx="#FFFFFF",sub="#D4D4D8",ac=L,logo="laranja"),
 "claro":dict(bg=C,tx=P,sub="#3F3F46",ac="#C2410C",logo="preto"),
 "brasa":dict(bg=BR,tx="#FFFFFF",sub="#FFE4D3",ac="#FFFFFF",logo="branco"),
 "laranja":dict(bg=L,tx=P,sub="#18181B",ac=P,logo="preto")}
# modelo: (rótulo, tema padrão)
M=dict(produto=("Produto","preto"),duvida=("Dúvida","preto"),dicafoto=("Dica","preto"),novidade=("Novidade","claro"),curiosidade=("Curiosidade","claro"),
 seminovo=("Seminovo","claro"),promocao=("Promoção","brasa"),chegou=("Chegou","preto"),dica=("Dica","laranja"),indique=("Indique e ganhe","laranja"),
 comparacao=("Comparação","preto"),qual=("Qual é o seu?","claro"),mito=("Mito ou verdade","laranja"),numero=("Você sabia?","preto"),enquete=("Enquete","claro"),
 depoimento=("Quem comprou","claro"),troca=("Troca","preto"),lista=("Disponíveis","preto"),
 frase=("VK","preto"),topo=("Produto","preto"),precao=("Oferta","preto"),ficha=("Ficha","preto"),combo=("Combo","preto"),passos=("Como comprar","preto"),
 horario=("Atendimento","laranja"),contato=("Contato","preto"),qa=("Pergunta","claro"),checklist=("Seminovo","claro"),palavra=("Produto","preto"),
 duelo=("Qual dos dois?","preto"),lados=("Comparação","preto"),data=("Natal","brasa"),blackfriday=("Black Friday","preto"),contagem=("Faltam","brasa"),
 parceria=("Novidade","brasa"),revista=("Produto","claro"),bloco=("Destaque","brasa"),
 vertical=("Modelo","preto"),metade=("Presente","claro"),trio=("Três ideias","preto"),paraquem=("Para quem","claro"),agenda=("Fim de ano","laranja"),obrigado=("VK","preto"),
 festas=("Boas festas","brasa"),atalho=("Atalho","preto"),cores=("Cores","claro"),recorte=("Retrospectiva","preto"),mosaico=("Na VK","preto"),depara=("Presente","preto"))
U="font-family:Unbounded;letter-spacing:-.03em;"
def rgb(c,a): return f"rgba({int(c[1:3],16)},{int(c[3:5],16)},{int(c[5:7],16)},{a})"
def A(s,x=""): return f'<div style="position:absolute;{s}">{x}</div>'
def foto(d,s="left:0;top:0;width:1080px;height:1350px",k="foto",x="x",y="y",z="zoom"):
    t=f'{d[z]}%' if z in d else "cover"
    if d.get("subir") and k=="foto": s=s.replace("top:0",f'top:-{d["subir"]}px',1)
    return A(f'{s};background:url({F}{d[k]}) {d.get(x,50)}% {d.get(y,50)}%/{t} no-repeat')
def veu(c,h,lado="bottom",desfoque=True):
    """Cor e desfoque que crescem da foto até a borda, sem caixa."""
    para="top" if lado=="bottom" else "bottom"; base=f"left:0;right:0;{lado}:0;height:{h}px"; x=""
    if desfoque:
        for blur,ate in ((3,62),(10,46),(24,32)):
            m=f"linear-gradient(to {para},#000 {ate//2}%,transparent {ate}%)"
            x+=A(f"{base};backdrop-filter:blur({blur}px);-webkit-mask-image:{m}")
    paradas=[(0,.98),(18,.95),(32,.87),(46,.73),(60,.54),(72,.34),(84,.16),(93,.05),(100,0)]
    return x+A(f"{base};background:linear-gradient(to {para},"+",".join(f"{rgb(c,a)} {q}%" for q,a in paradas)+")")
def T(t,s=80,c="inherit",w=700): return f'<div style="{U}font-weight:{w};font-size:{s}px;line-height:{round(s*1.1/8)*8}px;color:{c}">{e(t)}</div>'
def S(t,c,m=24,s=40,w=400): return f'<div style="font-size:{s}px;line-height:{round(s*1.4/8)*8}px;margin-top:{m}px;color:{c};font-weight:{w}">{e(t)}</div>' if t else ""
def preco(t,c,s=72,m=24): return T(t,s,c).replace('style="',f'style="margin-top:{m}px;white-space:nowrap;',1) if t else ""
def acao(d,c,m=40): return f'<div style="margin-top:{m}px;font-size:40px;line-height:48px;font-weight:600;color:{c}">{e(d["acao"])} →</div>' if d.get("acao") else ""
def pe(x,bot=72): return A(f"left:64px;right:64px;bottom:{bot}px",x)
def alto(x,top=200): return A(f"left:64px;right:64px;top:{top}px",x)
def topo(r,logo,c): return A("left:64px;right:64px;top:64px;height:56px;display:flex;justify-content:space-between;align-items:center",f'<img src="{LOGO}{logo}.svg" style="width:112px"><span style="font-size:36px;font-weight:600;color:{c}">{e(r)}</span>')
def grade(its,t,n=3,v=32):
    return f'<div style="display:grid;grid-template-columns:repeat({n},{"auto" if n==3 else "1fr"});justify-content:space-between;gap:{v}px 40px;margin-top:40px">'+"".join(f'<div><div style="{U}font-weight:700;font-size:44px;line-height:48px">{e(a)}</div><div style="font-size:36px;line-height:48px;margin-top:8px;color:{t["sub"]}">{e(z)}</div></div>' for a,z in its)+'</div>'
def passos(its,s=44):
    return "".join(f'<div style="display:flex;gap:40px;align-items:baseline;margin-top:40px"><span style="{U}font-weight:700;font-size:64px;line-height:64px;width:64px;flex-shrink:0">{n}</span><span style="font-size:{s}px;line-height:56px;font-weight:500">{e(i)}</span></div>' for n,i in enumerate(its,1))
def corpo(d):
    m=d["modelo"]; rot,tema=M[m]; nome=d.get("tema",tema); t=TEMAS[nome]; r=d.get("rotulo",rot)
    bg,tx,sub,ac=t["bg"],t["tx"],t["sub"],t["ac"]; h=topo(r,t["logo"],tx); H=d.get("sombra")
    base=lambda alt: foto(d)+veu(bg,H or alt)+h
    if m in("produto","duvida","dicafoto","novidade","curiosidade"):
        x=base(820)+pe(T(d["titulo"])+S(d.get("apoio"),sub)+preco(d.get("preco"),ac)+acao(d,ac))
    elif m=="seminovo": x=base(900)+pe(T(d["titulo"],72)+preco(d["preco"],ac,72,8)+grade(d["itens"],t))
    elif m=="promocao":
        x=foto(d)+veu(bg,H or 880)+topo(r,d.get("logo","laranja"),"#fff")+pe(S(d["titulo"],tx,0,44,600)+preco(d["preco"],tx,104,16)+S(d.get("apoio"),sub,16,36)+acao(d,tx))
    elif m=="chegou":
        x=foto(d)+veu(bg,H or 720)+veu(bg,520,"top",False)+h+alto(T(d["titulo"],128,ac,800),176)+pe(T(d["apoio"],64)+S(d.get("preco"),sub,16)+acao(d,ac))
    elif m=="dica": x=h+alto(T(d["titulo"],96),216)+pe(passos(d["itens"]))
    elif m=="indique": x=h+alto(T(d["titulo"],128,tx,800),216)+pe(S(d["apoio"],tx,0,44)+acao(d,tx))
    elif m=="comparacao":
        x=A(f"left:0;top:0;width:540px;height:1350px;background:{C}")+A("left:64px;top:68px",f'<img src="{LOGO}preto.svg" style="width:112px">')+A("right:64px;top:64px;height:56px;line-height:56px;font-size:36px;font-weight:600",e(r))
        for n,(lx,cor,tc) in enumerate([(64,"#3F3F46",P),(588,"#fff",L)]):
            a,its=d["itens"][n]; x+=A(f"left:{lx}px;width:428px;top:264px",T(a,64,tc)); x+=A(f"left:{lx}px;width:428px;bottom:72px;display:flex;flex-direction:column;gap:48px","".join(f'<div style="font-size:44px;line-height:56px;min-height:112px;color:{cor}">{e(i)}</div>' for i in its))
    elif m=="qual":
        cols="".join(f'<div>{T(n,44,(tx,ac)[k])}'+"".join(S(i,sub,16,36) for i in its)+'</div>' for k,(n,its) in enumerate(d["itens"]))
        x=base(900)+pe(T(d["titulo"],72)+f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:56px">{cols}</div>')
    elif m=="mito":
        x=A(f"inset:0;background:linear-gradient(to bottom,{L} 0%,{L} 36%,#E4630F 48%,{BR} 60%,#3A1604 71%,{P} 82%)")+topo(r,"preto",P)+alto(T(d["titulo"],96,P),264)+pe(T(d["preco"],128,L,800)+S(d["apoio"],"#fff",24,44))
    elif m=="numero": x=base(920)+pe(T(d["preco"],d.get("corpo",216),ac,800)+'<div style="height:24px"></div>'+T(d["titulo"],56)+S(d.get("apoio"),sub,16))
    elif m=="enquete":
        op="".join(f'<div><div style="{U}font-weight:800;font-size:96px;line-height:104px;color:{(tx,ac)[k]}">{"AB"[k]}</div>{S(v,(tx,ac)[k],8,48,600)}</div>' for k,v in enumerate(d["itens"]))
        x=base(920)+pe(T(d["titulo"])+f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:40px;margin-top:48px">{op}</div>'+acao(d,sub))
    elif m=="depoimento": x=h+alto(T("“"+d["titulo"]+"”",88),280)+pe(S(d["apoio"],tx,0,44,600)+S(d.get("preco"),sub,0))
    elif m=="troca": x=base(840)+pe(T(d["titulo"],72)+S(d["apoio"],sub)+acao(d,ac))
    elif m=="lista":
        k="".join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;gap:32px;margin-top:48px"><div><div style="{U}font-weight:700;font-size:44px;line-height:56px">{e(a)}</div>{S(q,sub,0,36)}</div><div style="{U}font-weight:700;font-size:44px;color:{ac};white-space:nowrap">{e(v)}</div></div>' for a,q,v in d["itens"])
        x=h+alto(T(d["titulo"],96),216)+pe(k+S(d.get("apoio"),sub,48,36))
    elif m=="frase": x=h+pe(T(d["titulo"],112,tx,800)+S(d.get("apoio"),sub,40,44)+acao(d,ac,56),96)
    elif m=="topo": x=foto(d,"left:0;top:360px;width:1080px;height:990px")+A(f"left:0;right:0;top:359px;height:360px;background:linear-gradient(to bottom,{bg},{rgb(bg,.7)} 40%,{rgb(bg,0)})")+veu(bg,360)+h+alto(T(d["titulo"])+S(d.get("apoio"),sub),200)+pe(preco(d.get("preco"),ac,72,0)+acao(d,ac,16))
    elif m=="precao": x=foto(d)+veu(bg,520,"top")+veu(bg,H or 640)+h+alto(T(d["titulo"],72)+S(d.get("apoio"),sub,16),176)+pe(S(d.get("rotulo_preco"),sub,0,40)+preco(d["preco"],ac,120,8)+acao(d,tx,24))
    elif m=="ficha": x=foto(d)+veu(bg,H or 980)+veu(bg,340,"top",False)+h+pe(T(d["titulo"],72)+grade(d["itens"],t,2,48)+preco(d.get("preco"),ac,64,48))
    elif m=="combo":
        k="".join(f'<div style="font-size:44px;line-height:64px;font-weight:500;color:{sub}">{"+ " if n else ""}{e(i)}</div>' for n,i in enumerate(d["itens"]))
        x=base(940)+pe(T(d["titulo"],72)+f'<div style="margin-top:32px">{k}</div>'+preco(d["preco"],ac,96,32)+S(d.get("apoio"),sub,8,36))
    elif m=="passos": x=base(1100)+pe(T(d["titulo"],80)+passos(d["itens"])+acao(d,ac,56))
    elif m=="horario": x=h+alto(S(d["apoio"],tx,0,56,600)+T(d["titulo"],168,tx,800),360)+pe(acao(d,tx,0))
    elif m=="contato": x=(base(980) if d.get("foto") else h)+pe(S(d.get("apoio"),sub,0,44)+T(d["titulo"],104,ac,800).replace('style="','style="margin-top:16px;',1)+acao(d,tx))
    elif m=="qa": x=h+alto(S("Pergunta",ac,0,40,600)+T(d["titulo"],80).replace('style="','style="margin-top:16px;',1),240)+pe(S("Resposta",ac,0,40,600)+S(d["apoio"],tx,16,52,500))
    elif m=="checklist":
        k="".join(f'<div style="font-size:44px;line-height:56px;font-weight:500;margin-top:32px">{e(i)}</div>' for i in d["itens"])
        x=base(1040)+pe(T(d["titulo"],72)+k+S(d.get("apoio"),sub,48,36))
    elif m=="palavra": x=base(640)+pe(T(d["titulo"],d.get("corpo",144),tx,800)+S(d.get("apoio"),sub,16,44)+acao(d,ac))
    elif m=="duelo":
        (a,pa),(bb,pb)=d["itens"]
        x=foto(d,"left:0;top:0;width:1080px;height:675px")+foto(d,"left:0;top:675px;width:1080px;height:675px","foto2","x2","y2","zoom2")
        x+=A(f"left:0;right:0;top:395px;height:560px;background:linear-gradient(to bottom,{rgb(bg,0)},{rgb(bg,.75)} 30%,{bg} 44%,{bg} 56%,{rgb(bg,.75)} 70%,{rgb(bg,0)})")+veu(bg,360)+veu(bg,240,"top",False)+h
        x+=A("left:64px;right:64px;top:627px",f'<div style="text-align:center">{T(d["titulo"],80,tx)}</div>')
        x+=A("left:64px;top:488px",T(a,48)+S(pa,ac,0,40,600))+pe(T(bb,48)+S(pb,ac,0,40,600))
    elif m=="lados":
        x=foto(d,"left:0;top:0;width:540px;height:1350px")+foto(d,"left:540px;top:0;width:540px;height:1350px","foto2","x2","y2","zoom2")+A(f"left:460px;top:0;width:160px;height:1350px;background:linear-gradient(to right,{rgb(bg,0)},{rgb(bg,.85)} 50%,{rgb(bg,0)})")+veu(bg,H or 900)+veu(bg,420,"top",False)+h
        cols="".join(f'<div>{T(n,44,(tx,ac)[k])}'+"".join(S(i,sub,16,36) for i in its)+'</div>' for k,(n,its) in enumerate(d["itens"]))
        x+=pe(T(d["titulo"],72)+f'<div style="display:grid;grid-template-columns:428px 428px;gap:96px;margin-top:56px">{cols}</div>')
    elif m=="data": x=base(900)+pe(T(d["titulo"],112,tx,800)+S(d.get("apoio"),sub,32,44)+acao(d,ac))
    elif m=="blackfriday": x=foto(d)+veu(bg,H or 700)+veu(bg,680,"top",False)+h+alto(T("BLACK\nFRIDAY",144,tx,800),184)+pe(S(d["titulo"],sub,0,44,600)+preco(d["preco"],L,104,8)+S(d.get("apoio"),sub,16,36))
    elif m=="contagem": x=(foto(d)+veu(bg,H or 1100) if d.get("foto") else "")+h+pe(T(d["preco"],360,ac,800)+T(d["titulo"],80)+S(d.get("apoio"),sub,24,44))
    elif m=="parceria":
        assinatura=f'<div style="margin-top:48px;font-size:36px;line-height:48px;color:{sub}">{e(d["apoio"])}</div><img src="../../../fotos/../marca/mima-assinatura.png" style="display:block;width:320px;margin-top:16px">'
        x=foto(d)+veu(bg,H or 840)+topo(r,d.get("logo","laranja"),"#fff")+pe(T(d["titulo"],128,tx,800)+assinatura)
    elif m=="revista": x=h+foto(d,"left:64px;top:184px;width:952px;height:720px")+pe(T(d["titulo"],72)+S(d.get("apoio"),sub,16)+preco(d.get("preco"),ac,64,24))
    elif m=="bloco": x=foto(d,"left:0;top:430px;width:1080px;height:920px")+A(f"left:0;right:0;top:0;height:900px;background:linear-gradient(to bottom,{bg} 0%,{bg} 48%,{rgb(bg,.85)} 60%,{rgb(bg,.45)} 80%,{rgb(bg,0)})")+h+alto(T(d["titulo"],96,tx,800)+S(d.get("apoio"),sub,24,44),216)+(veu(bg,300)+pe(preco(d.get("preco"),tx,72,0)+acao(d,tx,16)) if d.get("preco") or d.get("acao") else "")
    elif m=="vertical":
        x=foto(d)+A(f"left:0;top:0;width:640px;height:1350px;background:linear-gradient(to right,{rgb(bg,.94)},{rgb(bg,.6)} 45%,{rgb(bg,0)})")+veu(bg,H or 480)+h
        x+=A("left:56px;bottom:72px",f'<div style="{U}font-weight:800;font-size:200px;line-height:200px;white-space:nowrap;writing-mode:vertical-rl;transform:rotate(180deg);color:{ac}">{e(d["titulo"])}</div>')
        x+=A("left:320px;right:64px;bottom:72px",S(d.get("apoio"),tx,0,44,600)+preco(d.get("preco"),tx,64,16)+acao(d,ac,24))
    elif m=="metade":
        x=foto(d,"left:0;top:0;width:700px;height:1350px")+A(f"left:300px;top:0;width:400px;height:1350px;background:linear-gradient(to right,{rgb(bg,0)},{rgb(bg,.7)} 55%,{bg})")+h
        x+=A("left:536px;right:64px;bottom:72px",T(d["titulo"],64)+S(d.get("apoio"),sub,32)+preco(d.get("preco"),ac,56,32)+acao(d,ac))
    elif m=="trio":
        x=""
        for n,k in enumerate(("foto","foto2","foto3")):
            x+=foto(d,f"left:360px;top:{n*450}px;width:720px;height:450px",k,f"x{n+1}",f"y{n+1}",f"zoom{n+1}")
            x+=A(f"left:359px;top:{n*450}px;width:420px;height:450px;background:linear-gradient(to right,{bg},{rgb(bg,.75)} 35%,{rgb(bg,0)})")
        for n in (1,2): x+=A(f"left:0;top:{n*450-96}px;width:1080px;height:192px;background:linear-gradient(to bottom,{rgb(bg,0)},{bg} 50%,{rgb(bg,0)})")
        x+=veu(bg,240,"top",False)+h+"".join(A(f"left:64px;right:64px;bottom:{(2-n)*450+72}px",T(a,56)+S(v,ac,8,40,600)) for n,(a,v) in enumerate(d["itens"]))
    elif m=="paraquem":
        k="".join(f'<div style="margin-top:56px">{S(q,sub,0,40)}{T(pr,96,(tx,ac)[n%2],800)}</div>' for n,(q,pr) in enumerate(d["itens"]))
        x=h+alto(T(d["titulo"],72),216)+pe(k+acao(d,ac,64))
    elif m=="agenda":
        k="".join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;gap:32px;margin-top:56px"><span style="{U}font-weight:800;font-size:64px;line-height:72px">{e(a)}</span><span style="font-size:48px;line-height:64px;font-weight:600;text-align:right">{e(v)}</span></div>' for a,v in d["itens"])
        x=h+alto(T(d["titulo"],112,tx,800),216)+pe(k+S(d.get("apoio"),sub,72,40))
    elif m=="obrigado":
        x=foto(d)+A(f"inset:0;background:linear-gradient(to bottom,{rgb(bg,.8)},{rgb(bg,.7)} 40%,{rgb(bg,.92)})")+h
        x+=A("left:64px;right:64px;top:480px",f'<div style="text-align:center">{T(d["titulo"],d.get("corpo",128),ac,800)}{S(d.get("apoio"),tx,40,48)}</div>')+(pe(f'<div style="text-align:center">{acao(d,tx,0)}</div>') if d.get("acao") else "")
    elif m=="festas":
        x=A(f"inset:0;background:radial-gradient(circle at 50% 46%,{L} 0%,#D45A0C 22%,{BR} 46%,#2A0F02 92%)")+topo(r,"branco","#fff")
        x+=A("left:64px;right:64px;top:432px",f'<div style="text-align:center">{T(d["titulo"],168,"#fff",800)}{S(d.get("apoio"),"#FFE4D3",56,48)}</div>')+(pe(f'<div style="text-align:center">{acao(d,"#fff",0)}</div>') if d.get("acao") else "")
    elif m=="atalho":
        k="".join(T(("→ " if n else "")+i,112,ac if n==len(d["itens"])-1 else tx,800).replace('style="','style="margin-top:32px;',1) for n,i in enumerate(d["itens"]))
        x=A(f"inset:0;background:radial-gradient(circle at 100% 62%,rgba(255,122,26,.24),rgba(255,122,26,0) 60%)")+h+alto(T(d["titulo"],72)+S(d.get("apoio"),sub),216)+pe(k+acao(d,sub,56))
    elif m=="cores":
        k="".join(f'<div style="{U}font-weight:800;font-size:88px;line-height:104px;color:{c}">{e(n)}</div>' for n,c in d["itens"])
        x=base(980)+pe(S(d["titulo"],sub,0,44,600)+'<div style="height:16px"></div>'+k+S(d.get("apoio"),sub,32,36)+acao(d,ac))
    elif m=="recorte":
        cheio=f'<div style="{U}font-weight:800;font-size:{d.get("corpo",288)}px;line-height:360px;text-align:center;white-space:nowrap;background:url({F}{d["foto"]}) {d.get("x",50)}% {d.get("y",50)}%/cover;-webkit-background-clip:text;background-clip:text;color:transparent">{e(d["preco"])}</div>'
        k="".join(f'<div style="{U}font-weight:700;font-size:56px;line-height:72px;margin-top:16px">{e(i)}</div>' for i in d["itens"])
        x=h+A("left:0;right:0;top:352px",cheio)+pe(S(d["titulo"],sub,0,44)+k+acao(d,ac,56))
    elif m=="mosaico":
        x="".join(foto(d,f"left:{n%2*540}px;top:{n//2*675}px;width:540px;height:675px",k,f"x{n+1}",f"y{n+1}",f"zoom{n+1}") for n,k in enumerate(("foto","foto2","foto3","foto4")))
        x+=A(f"inset:0;background:radial-gradient(ellipse 100% 34% at 50% 50%,{rgb(bg,.98)} 0%,{rgb(bg,.94)} 45%,{rgb(bg,.6)} 68%,{rgb(bg,0)} 100%)")+veu(bg,280,"top",False)+veu(bg,280,"bottom",False)+h
        x+=A("left:64px;right:64px;top:564px",f'<div style="text-align:center">{T(d["titulo"],80,tx,800)}{S(d.get("apoio"),ac,24,44,600)}</div>')+(pe(f'<div style="text-align:center">{acao(d,tx,0)}</div>') if d.get("acao") else "")
    elif m=="depara":
        k="".join(S(a,ac,40,40,600)+T(v,72) for a,v in d["itens"])
        x=base(980)+pe(k+acao(d,ac,56))
    return bg,tx,x
# ---------- linha "estúdio" (28/11/2026): foto como protagonista, título 600, rótulo espaçado ----------
FONTE600=(b.parent/"marca/fontes/unbounded-latin-600-normal.woff2").as_uri()
def H1(txt,s=80,c="#fff",w=600): return f'<div style="font-family:U6,Unbounded;font-weight:{w};font-size:{s}px;line-height:{round(s*1.16/8)*8}px;letter-spacing:-.035em;color:{c}">{e(txt)}</div>'
def P_(txt,c,s=32,m=0,w=400): return f'<div style="font-size:{s}px;line-height:{round(s*1.45/8)*8}px;margin-top:{m}px;color:{c};font-weight:{w}">{e(txt)}</div>' if txt else ""
def marca(r,logo,c): return A("left:72px;right:72px;top:72px;height:48px;display:flex;justify-content:space-between;align-items:center",f'<img src="{LOGO}{logo}.svg" style="width:96px"><span style="font-size:28px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:{c}">{e(r)}</span>')
def obj(d,l,t_,w,h_,fx=10,fy=14,k="foto"):
    """Foto posicionada livremente, com as bordas dissolvidas no fundo."""
    mx=f"linear-gradient(to right,transparent 0%,#000 {fx}%,#000 {100-fx}%,transparent 100%)" if fx else "none"
    my=f"linear-gradient(to bottom,transparent 0%,#000 {fy}%,#000 {100-fy}%,transparent 100%)"
    return A(f"left:{l}px;top:{t_}px;width:{w}px;height:{h_}px;-webkit-mask-image:{mx}",A(f"inset:0;background:url({F}{d[k]}) 50% 50%/cover no-repeat;-webkit-mask-image:{my}"))
def luz(x,y,a=.22,r=62): return A(f"inset:0;mix-blend-mode:screen;background:radial-gradient(circle at {x}% {y}%,rgba(255,122,26,{a}),rgba(255,122,26,0) {r}%)")
def sombra(h_,c="#0B0B0C",lado="bottom"):
    para="top" if lado=="bottom" else "bottom"
    return A(f"left:0;right:0;{lado}:0;height:{h_}px;background:linear-gradient(to {para},{rgb(c,.97)} 0%,{rgb(c,.9)} 30%,{rgb(c,.6)} 60%,{rgb(c,.2)} 82%,{rgb(c,0)} 100%)")
def colunas(its,g=False):
    """g=True (13/12, Matheus): número e texto maiores, mais espaço entre as colunas."""
    n_,t_,m_,gap=(44,38,16,40) if g else (32,30,16,32)
    return f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:{gap}px">'+"".join(f'<div><div style="font-family:U6,Unbounded;font-weight:600;font-size:{n_}px;line-height:{n_+8}px;color:{L}">0{n}</div>{P_(i,"#fff" if g else "#E4E4E7",t_,m_,500)}</div>' for n,i in enumerate(its,1))+'</div>'
def caminho(its,rot="Passo a passo"):
    """05/12 (Matheus): passo a passo com seta entre as etapas, uma por linha; a última em laranja."""
    k="".join(f'<div style="font-family:U6,Unbounded;font-weight:600;font-size:48px;line-height:72px;letter-spacing:-.03em;color:{L if n==len(its)-1 else "#fff"};white-space:nowrap">{"<span style=\'color:"+L+";margin-right:24px\'>→</span>" if n else ""}{e(i)}</div>' for n,i in enumerate(its))
    return P_(rot.upper(),"#A1A1AA",24,0,600).replace("font-weight:600","font-weight:600;letter-spacing:.2em",1)+f'<div style="margin-top:16px">{k}</div>'
def estudio(d):
    m=d["modelo"][2:]; r=d["rotulo"]; bg,tx=P,"#fff"
    topo_=lambda x: A("left:72px;right:72px;top:200px",x); base_=lambda x: A("left:72px;right:72px;bottom:72px",x)
    if m=="dica":
        x=obj(d,*d.get("quadro",[-270,330,1440,960,0,16]))+luz(88,30,.18)+sombra(620 if d.get("setas") else 380)+sombra(640,P,"top")+marca(r,"laranja",tx)+topo_(H1(d["titulo"],80)+P_(d.get("apoio"),"#E4E4E7",36,24))+base_(caminho(d["itens"]) if d.get("setas") else colunas(d["itens"]))
    elif m=="oferta":
        if d.get("recorte"):
            # 15/12 (Matheus): aparelho real do cliente, recortado (sem a mão), em pé no centro e sem texto por cima
            cx,cy,hh=d.get("aparelho",[540,704,580])
            x=A(f"inset:0;background:radial-gradient(ellipse 70% 46% at 50% {cy/13.5:.0f}%,#3A3634 0%,#1E1C1C 48%,{P} 100%)")
            x+=A(f"left:{cx-400}px;top:{cy-400}px;width:800px;height:800px;background:radial-gradient(circle,rgba(255,122,26,.42) 0%,rgba(255,122,26,.14) 42%,rgba(255,122,26,0) 70%)")
            x+=A(f"left:{cx-230}px;top:{cy+hh//2-20}px;width:460px;height:48px;background:radial-gradient(ellipse,rgba(0,0,0,.8) 0%,rgba(0,0,0,0) 70%)")
            x+=f'<img src="{F}{d["foto"]}" style="position:absolute;left:{cx}px;top:{cy}px;height:{hh}px;transform:translate(-50%,-50%);filter:drop-shadow(0 24px 40px rgba(0,0,0,.6))">'+marca(r,"laranja",tx)
        else:
            x=obj(d,*d.get("quadro",[0,-20,1080,1620,0,6]))+luz(62,56,.26,52)+sombra(d.get("sombra",640))+sombra(520,P,"top")+marca(r,"laranja",tx)
        x+=topo_(H1(d["titulo"],d.get("corpo",128),tx,800))+base_(P_(d.get("apoio"),"#E4E4E7",d.get("corpo_apoio",36),0,500)+f'<div style="margin-top:8px">{H1(d["preco"],d.get("corpo_preco",96),L,800)}</div>'+P_(d.get("validade"),"#E4E4E7",30,8)+P_(d["acao"]+" →",tx,34,32,600))
    elif m=="passos":
        # 13/12: com "quadro", foto na largura toda (sem a faixa escura à direita)
        x=(obj(d,*d["quadro"]) if "quadro" in d else obj(d,0,-64,960,1440,0,8)+A(f"left:760px;top:0;width:202px;height:1350px;background:linear-gradient(to right,{rgb(P,0)},{P})"))+luz(8,78,.18)+sombra(420)+sombra(520,P,"top")+marca(r,"laranja",tx)+topo_(H1(d["titulo"],72))+base_(colunas(d["itens"],True))
    elif m=="duelo":
        # 28/11: tudo centralizado, eixo no meio, um valor de cada lado
        x=obj(d,*d.get("quadro",[0,-180,1080,1440,0,0]))+A(f"left:0;right:0;top:360px;height:990px;background:linear-gradient(to bottom,{rgb(P,0)} 0%,{rgb(P,.7)} 11%,{P} 21%,{P} 100%)")+luz(50,22,.16,34)+sombra(200,P,"top")+marca(r,"laranja",tx)
        def linha(y,h_,a,b_,s_,rot_=""):
            cel=lambda l,v,c: A(f"left:{l}px;top:{y}px;width:400px;height:{h_}px;display:flex;justify-content:center;align-items:center;white-space:nowrap",H1(v,s_,c,800 if s_>80 else 600))
            meio=A(f"left:440px;top:{y}px;width:200px;height:{h_}px;display:flex;justify-content:center;align-items:center;font-size:28px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:#A1A1AA",e(rot_)) if rot_ else ""
            return cel(72,a,"#fff")+cel(608,b_,L)+meio
        (n1,t1,v1),(n2,t2,v2)=d["itens"]
        x+=A("left:0;right:0;top:512px;text-align:center",H1(d["titulo"],64))
        r1,r2=d.get("linhas",["Tela","Vídeo"]); s1,s2=d.get("tamanhos",[120,64])  # 13/12: linhas e tamanhos ajustáveis (ex.: Memória e Preço)
        x+=linha(712,48,n1,n2,36)+linha(776,176,t1,t2,s1,r1)+linha(992,96,v1,v2,s2,r2)
        x+=A("left:72px;right:72px;top:1104px;text-align:center",P_(d.get("nota"),"#A1A1AA",28))
        x+=base_('<div style="text-align:center">'+P_(d["apoio"],"#fff",36,0,600)+'</div>')
    elif m=="lista":
        bg,tx=C,P
        x=obj(d,*d.get("quadro",[0,400,1080,720,0,10]))+marca(r,"preto",tx)+topo_(H1(d["titulo"],96,P))+base_(P_(d["apoio"],"#3F3F46",36,0,500)+P_(d["acao"]+" →","#C2410C",34,24,600))
    elif m=="par":
        x=obj(d,*d.get("quadro",[-170,390,1420,947,6,14]))+luz(80,64,.22,54)+sombra(d.get("sombra",360))+(sombra(560,P,"top") if "quadro" in d else "")+marca(r,"laranja",tx)+topo_(H1(d["titulo"],104))+base_(P_(d["apoio"],"#E4E4E7",36,0,500)+P_(d["acao"]+" →",L,34,24,600))
    elif m=="alem":
        # 05/12: lista de categorias como protagonista tipográfico, foto à direita
        k="".join(H1(i,72,L if n==len(d["itens"])-1 else "#fff") for n,i in enumerate(d["itens"]))
        x=obj(d,*d.get("quadro",[440,140,760,1140,16,10]))+luz(80,50,.2,46)+A(f"left:0;top:0;width:640px;height:1350px;background:linear-gradient(to right,{P} 0%,{P} 55%,{rgb(P,.6)} 80%,{rgb(P,0)})")+sombra(300)+marca(r,"laranja",tx)
        x+=topo_(H1(d["titulo"],56,"#A1A1AA"))+A("left:72px;top:376px",k)+base_(P_(d.get("apoio"),"#E4E4E7",34,0,500)+P_(d["acao"]+" →",L,34,16,600))
    elif m=="versus":
        # 13/12 (Matheus): comparação clara, os dois aparelhos em destaque e os dados embaixo de cada um
        bg,tx=C,P
        x=obj(d,*d.get("quadro",[131,300,818,1090,0,8]))+sombra(420,C)+sombra(300,C,"top")+marca(r,"preto",tx)+topo_(H1(d["titulo"],72,P))
        def col(nome,mem,preco,cor):
            rot=lambda s: P_(s.upper(),"#52525B",22,24,600).replace("font-weight:600","font-weight:600;letter-spacing:.2em",1)
            return f'<div>{H1(nome,44,cor)}{rot("Memória")}{H1(mem,48,P)}{rot("Preço")}{H1(preco,48,cor,800)}</div>'
        (n1,m1,p1),(n2,m2,p2)=d["itens"]
        x+=base_(f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:48px">{col(n1,m1,p1,P)}{col(n2,m2,p2,"#C2410C")}</div>'+P_(d["apoio"]+" →","#C2410C",34,40,600))
    elif m=="natal":
        # 13/12 (Matheus): fundo de Natal desfocado e o iPhone no centro
        if d.get("recorte"):
            # 13/12 (Matheus): versão limpa. Aparelho recortado, nítido e em pé no centro; Natal escuro e desfocado atrás; brilho laranja da marca
            cx,cy,hh=d.get("aparelho",[540,730,520])
            x=A(f"inset:-40px;background:url({F}{d['foto2']}) 50% 50%/cover no-repeat;filter:blur(5px) brightness(.68) saturate(1.3)")
            x+=A(f"inset:0;background:radial-gradient(ellipse 75% 55% at 50% 54%,{rgb(P,0)} 0%,{rgb(P,.3)} 55%,{rgb(P,.9)} 100%)")
            x+=A(f"left:{cx-340}px;top:{cy-340}px;width:680px;height:680px;background:radial-gradient(circle,rgba(255,122,26,.5) 0%,rgba(255,122,26,.16) 42%,rgba(255,122,26,0) 70%)")
            x+=A(f"left:{cx-200}px;top:{cy+hh//2-24}px;width:400px;height:56px;background:radial-gradient(ellipse,rgba(0,0,0,.75) 0%,rgba(0,0,0,0) 70%)")
            x+=f'<img src="{F}{d["foto"]}" style="position:absolute;left:{cx}px;top:{cy}px;height:{hh}px;transform:translate(-50%,-50%);filter:drop-shadow(0 32px 48px rgba(0,0,0,.7))">'
            x+=sombra(d.get("sombra",440))+sombra(480,P,"top")+marca(r,"laranja",tx)
        else:
            x=A(f"inset:-40px;background:url({F}{d['foto2']}) 50% 50%/cover no-repeat;filter:blur(14px) brightness(.8)")
            x+=A(f"left:{d.get('quadro',[0,-100,1080,1620])[0]}px;top:{d.get('quadro',[0,-100,1080,1620])[1]}px;width:{d.get('quadro',[0,-100,1080,1620])[2]}px;height:{d.get('quadro',[0,-100,1080,1620])[3]}px;background:url({F}{d['foto']}) 50% 50%/cover no-repeat;-webkit-mask-image:radial-gradient(ellipse {d.get('mascara','34% 30%')} at {d.get('centro','52% 52%')},#000 {d.get('nucleo',40)}%,transparent 100%)")
            x+=luz(50,52,.18,40)+sombra(d.get("sombra",520))+sombra(560,P,"top")+marca(r,"laranja",tx)
        x+=topo_(H1(d["titulo"],d.get("corpo",128),tx,800))+base_(P_(d.get("apoio"),"#E4E4E7",36,0,500)+f'<div style="margin-top:8px">{H1(d["preco"],d.get("corpo_preco",96),L,800)}</div>'+P_(d.get("validade"),"#E4E4E7",30,8)+P_(d["acao"]+" →",tx,34,32,600))
    elif m=="historia":
        x=obj(d,*d.get("quadro",[240,-40,1080,1620,22,6]))+luz(74,58,.17,42)+sombra(340)+marca(r,"laranja",tx)+A("left:72px;top:344px;width:640px",H1(d["titulo"],80))+base_(P_(d["apoio"],"#E4E4E7",40,0,500)+P_(d.get("acao") and d["acao"]+" →",L,34,24,600))
    return bg,tx,f'<style>@font-face{{font-family:U6;font-weight:600;src:url({FONTE600})}}@font-face{{font-family:U6;font-weight:800;src:url({FONTE600.replace("600","800")})}}</style>'+x
def post(d):
    bg,tx,c=estudio(d) if d["modelo"].startswith("e_") else corpo(d)
    return f'<section id="{d["id"]}"><div class="post" style="background:{bg};color:{tx}"><div style="position:absolute;left:0;top:0;width:1080px;height:1350px;overflow:hidden;zoom:.3333333">{c}</div></div></section>'
L_=json.loads((p/"posts.json").read_text())
def textos(v):
    if isinstance(v,str): yield v
    elif isinstance(v,list):
        for i in v: yield from textos(i)
erros=[]
for d in L_:
    for k,v in d.items():
        if k.startswith("foto"):
            if not (b.parent/"fotos/estudio"/v).exists(): erros.append(f'{d["id"]}: foto não existe: {v}')
        elif k!="precisa" and "--rascunho" not in sys.argv and "exemplos" not in str(p):
            erros+=[f'{d["id"]}: falta preencher "{k}": {s}' for s in textos(v) if "[" in s]
if erros: sys.exit("\n".join(erros))
usadas=[v for d in L_ for k,v in d.items() if k.startswith("foto")]
# Matheus (28/11): não repetir imagem entre semanas, nem foto muito parecida (mesma sessão)
SERIE={"marca-17pro-laranja":"34624326","34624327":"34624326","claro-pro-branco":"31059294","airpods-preto":"9204671","iphone-airpods-preto":"13387311","ipad-preto":"13570174",
 "iphone-preto-brilho":"14660026","macbook-preto":"129208","airpods-estojo-preto":"10885667","iphone-preto":"13469799","iphone-dupla-preto":"36267875","watch-claro":"9142237",
 "watch-milanes-claro":"12307366","airpods-claro":"4812934","iphone-teclado-claro":"37889435","36503099":"36503100","36503100-azul":"36503100","38504699":"38504700","34797540-recorte":"34797540"}
def serie(f): n=pathlib.Path(f).stem.removesuffix("-hd"); return SERIE.get(n,n)  # -hd = mesma foto, tratada
if p.parent.name=="semanas" and p.name[:4].isdigit():
    antes={}
    for o in sorted(p.parent.glob("*/posts.json")):
        n=o.parent.name
        if n!=p.name and (not n[:4].isdigit() or n<p.name):
            for d in json.loads(o.read_text()):
                for k,v in d.items():
                    if k.startswith("foto"): antes.setdefault(serie(v),f'{n}/{d["id"]}')
    rep=[f"{f}: igual ou parecida com {antes[serie(f)]}" for f in usadas if serie(f) in antes]
    if rep and "--repetir" not in sys.argv: sys.exit("foto já usada:\n"+"\n".join(sorted(set(rep))))
if "exemplos" not in str(p):
    for f in sorted({f for f in usadas if usadas.count(f)>1}): print("aviso: foto repetida na semana:",f)
(p/"posts.html").write_text("\n".join(post(d) for d in L_))
subprocess.run([sys.executable,str(b/"exportar.py"),str(p)],check=True,cwd=b)
