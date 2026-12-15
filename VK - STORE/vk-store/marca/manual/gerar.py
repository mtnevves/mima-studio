"""Manual da marca VK (identidade visual + briefing). Uso: python3 gerar.py
Grava ../VK-manual-da-marca.pdf (páginas 1280x720). O texto em .md está em ../VK-manual-da-marca.md: mudou um, mude o outro."""
import subprocess,pathlib
v=pathlib.Path(__file__).resolve().parent.parent.parent; U=v.as_uri()
ff="".join(f"@font-face{{font-family:U;font-weight:{w};src:url({U}/marca/fontes/unbounded-latin-{w}-normal.woff2)}}" for w in(600,700,800))
im=lambda p,s="":f'<img src="{U}/{p}" style="{s}">'
LG="marca/logo/"; PO="instagram/semanas/2026-12-07/png/"; ST="instagram/stories/png/"; FO="fotos/estudio/"
O,K,C,E="#FF7A1A","#0B0B0C","#F4F4F5","#C2410C"
def lum(h):
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)]; c=[x/12.92 if x<=.03928 else ((x+.055)/1.055)**2.4 for x in c]
    return .2126*c[0]+.7152*c[1]+.0722*c[2]
def ctr(a,b): a,b=sorted((lum(a),lum(b)),reverse=True); return f"{(a+.05)/(b+.05):.1f}".replace(".",",")
rgb=lambda h:", ".join(str(int(h[i:i+2],16)) for i in(1,3,5))
N=[0]
def pg(cls,tit,body,rot=""):
    N[0]+=1
    cab=f'<div class=cab><span>{rot}</span><span>{N[0]:02d}</span></div>' if tit else ""
    return f'<section class="p {cls}">{cab}{f"<h1>{tit}</h1>" if tit else ""}{body}</section>'
def bloco(t,txt): return f'<div class=bl><div class=k>{t}</div><p>{txt}</p></div>'
B=""
# 1 capa
B+=pg("d","",f'''<div style="position:absolute;left:80px;top:72px">{im(LG+"vk-simbolo-laranja.svg","width:96px")}</div>
<div style="position:absolute;inset:0;background:radial-gradient(circle at 78% 70%,rgba(255,122,26,.28),rgba(255,122,26,0) 55%)"></div>
<div style="position:absolute;left:80px;bottom:96px"><div class=k style="color:#A1A1AA">VK · SINOP · MT</div>
<div style="font:700 88px/96px U;letter-spacing:-.035em;margin-top:24px">Manual<br>da marca.</div>
<p style="margin-top:24px;color:#D4D4D8;font-size:22px">Identidade visual e briefing · dezembro de 2026</p></div>
<div style="position:absolute;right:80px;bottom:96px;text-align:right;color:#A1A1AA;font-size:16px">MIMA Studio</div>''')
# 2 briefing
B+=pg("l","Briefing da marca",'<div class=g3 style="margin-top:32px">'+
 bloco("Quem é","Revenda de iPhone e produtos Apple em Sinop-MT. Vende só pelo WhatsApp e não tem loja física.")+
 bloco("O que vende","iPhone, Mac, iPad e AirPods, novos e seminovos. Também acessórios e Starlink. O novo segue lacrado; o seminovo é conferido por completo.")+
 bloco("Mais procurados","iPhone 17 Pro Max prateado e iPhone 18 Pro Max, em todas as cores.")+
 bloco("Para quem","Classe média, usuário Apple, principalmente de iPhone. Quase todos chegam pelo celular, pelo Instagram, e fecham no WhatsApp.")+
 bloco("Posicionamento","Comprar iPhone com segurança e atendimento direto, sem sair de casa. Visual de produto premium: escuro, limpo, foto como protagonista.")+
 bloco("Atendimento",f'WhatsApp <b>(66) 99262-7559</b><br>Segunda a sábado, das 9h às 19h<br>Instagram <b>@vkstore.sinop</b>')+'</div>',"BRIEFING")
# 3 nome e tom
B+=pg("d","Nome, perfil e tom",'<div class=g2 style="margin-top:32px;gap:72px"><div>'+
 bloco("Nome","A marca é só <b>vk</b>, em minúsculas no logo. VK quer dizer <b>Vision & Knowledge</b> (visão e conhecimento). Não usar “Apple Store” no nome nem a maçã como marca.")+
 bloco("Nome do perfil","VK · iPhone e produtos Apple")+
 '<div class=bl><div class=k>Bio</div><pre>iPhone, Mac, iPad e AirPods\nNovos e seminovos\nAcessórios e Starlink\nSinop-MT · Seg a sáb, 9h às 19h\nChame no WhatsApp ↓</pre></div></div><div>'+
 bloco("Tom de voz","Direto, seguro e próximo. Frases curtas que dizem o que é, o que a pessoa ganha e o que fazer agora.")+
 bloco("Usar","Fato concreto (modelo, memória, cor, condição). Uma ação só no fim: “Chame no WhatsApp”.")+
 bloco("Evitar","Emoji, “imperdível”, “corra”, “incrível”, “últimas unidades” sem número real, citar concorrente, prometer prazo ou garantia sem confirmação, divulgar quantas vendas fez.")+'</div></div>',"BRIEFING")
# 4 logo
B+=pg("l","Logo",'<div class=g3 style="margin-top:40px;align-items:end">'+"".join(f'<figure>{im(LG+f,"height:250px" if "perfil" in f or "invertida" in f else "width:320px;margin-bottom:60px")}<figcaption><b>{t}</b><br>{s}</figcaption></figure>' for f,t,s in [("vk-perfil.svg","Principal","Círculo preto, vk laranja. Foto de perfil e assinatura."),("vk-invertida.svg","Invertida","Círculo laranja, vk preto. Destaques e capas."),("vk-simbolo-preto.svg","Só as letras","Preto no claro, laranja ou branco no escuro.")])+
 '</div><p style="margin-top:40px;max-width:980px">Letras “vk” em Unbounded ExtraBold, desenhadas em curvas (não dependem de fonte instalada). Funciona em uma cor e a partir de 16 px.</p>',"IDENTIDADE VISUAL")
# 5 uso do logo
nao=lambda s,t,bg=C:f'<figure><div style="height:150px;background:{bg};display:flex;align-items:center;justify-content:center">{im(LG+"vk-simbolo-laranja.svg","width:120px;"+s)}</div><figcaption>{t}</figcaption></figure>'
B+=pg("d","Uso do logo",'<div class=g2 style="margin-top:32px;gap:64px;grid-template-columns:420px 1fr"><div>'+
 f'<div style="background:#18181B;height:250px;display:flex;align-items:center;justify-content:center"><div style="outline:1px dashed #A1A1AA;outline-offset:28px">{im(LG+"vk-simbolo-laranja.svg","width:200px;display:block")}</div></div>'+
 '<p style="font-size:17px;color:#D4D4D8;margin-top:16px">Espaço livre em volta: pelo menos a altura do “v”. Tamanho mínimo: 16 px na tela; 96 px de largura nos posts.</p><div style="height:24px"></div>'+
 bloco("Nos posts e stories","Sempre no canto superior esquerdo, a 72 px das bordas (80 px nos stories). Laranja no fundo escuro, preto no fundo claro. Do outro lado, um rótulo em maiúsculas espaçadas.")+
 '</div><div><div class=k style="color:#FF7A1A">NÃO FAZER</div><div class=g4 style="margin-top:16px;gap:16px">'+
 nao("transform:scaleX(1.3);width:96px","Esticar ou achatar")+nao("filter:hue-rotate(160deg)","Trocar a cor")+nao("filter:drop-shadow(0 6px 6px #000) drop-shadow(0 0 12px #fff)","Sombra ou brilho")+nao("","Caixa ou fundo arredondado","radial-gradient(circle,#3F3F46 0 66%,#F4F4F5 67%)")+
 '</div><p style="font-size:17px;color:#D4D4D8;margin-top:16px">Também não: escrever “Apple Store” junto, pôr a maçã ao lado, usar sobre foto poluída sem a sombra escura que a linha de posts aplica.</p></div></div>',"IDENTIDADE VISUAL")
# 6 ícones
B+=pg("l","Ícones e foto de perfil",'<div class=g4 style="margin-top:40px;align-items:end;gap:40px">'+"".join(f'<figure>{im(LG+f,s)}<figcaption><b>{t}</b><br>{d}</figcaption></figure>' for f,s,t,d in [
 ("vk-perfil-instagram-1080.png","width:220px;border-radius:50%","Perfil do Instagram","Quadrado preto 1080 px; o Instagram recorta em círculo."),
 ("vk-perfil-natal.svg","width:220px","Perfil de Natal","Gorro sobre o “v”. Só em dezembro."),
 ("app-icon-512.png","width:160px","Ícone de app","512 px, para atalhos e destaques."),
 ("favicon.svg","width:64px","Favicon","16 a 32 px, navegador.")])+'</div><p style="margin-top:40px">Os arquivos estão em <b>marca/logo/</b>, em SVG (vetor) e PNG.</p>',"IDENTIDADE VISUAL")
# 7 cores
def sw(h,n,u,c="#fff",lg=False):
    return f'<div><div style="background:{h};color:{c};height:{150 if lg else 80}px;padding:20px;border:1px solid #E4E4E7;font:700 {22 if lg else 17}px U;letter-spacing:-.02em">{h}</div><div style="margin-top:12px;font-size:16px;line-height:1.45"><b>{n}</b><br><span style="color:#52525B">RGB {rgb(h)}<br>{u}</span></div></div>'
B+=pg("l","Cores",'<div class=g4 style="margin-top:28px;gap:24px">'+sw(O,"Laranja vk","Marca, preços e destaques no escuro",K,1)+sw(K,"Preto","Fundo principal dos posts",lg=1)+sw(C,"Cinza claro","Fundo claro (novidade, seminovo)",K,1)+sw(E,"Laranja escuro","Laranja sobre fundo claro",lg=1)+'</div>'+
 '<div class=g6 style="margin-top:28px">'+sw("#FFFFFF","Branco","Texto no escuro",K)+sw("#E4E4E7","Cinza borda","Divisões no claro",K)+sw("#D4D4D8","Cinza texto 1","Apoio no escuro",K)+sw("#A1A1AA","Cinza texto 2","Rótulos no escuro",K)+sw("#52525B","Cinza texto 3","Apoio no claro")+sw("#3F3F46","Cinza texto 4","Texto no claro")+'</div>'+
 f'<p style="margin-top:20px;font-size:16px;color:#52525B">Contraste: laranja no preto {ctr(O,K)}:1 · laranja escuro no claro {ctr(E,C)}:1 · laranja no claro só {ctr(O,C)}:1, por isso no fundo claro o laranja de texto é o #C2410C.</p>',"IDENTIDADE VISUAL")
# 8 tipografia
B+=pg("d","Tipografia",'<div class=g2 style="margin-top:28px;gap:72px"><div>'+
 '<div class=k>UNBOUNDED · TÍTULOS, PREÇOS, NÚMEROS</div><div style="font:600 64px/72px U;letter-spacing:-.035em;margin-top:16px">Presente<br>de Natal.</div><div style="font:800 44px U;color:#FF7A1A;letter-spacing:-.03em;margin-top:16px">R$ 2.200,00</div>'+
 '<p style="color:#D4D4D8;font-size:16px;margin-top:16px">Pesos 600 (títulos dos posts), 700 e 800 (logo e preços). Espaçamento entre letras −0,035em. Licença OFL, livre. Arquivos em marca/fontes/.</p></div><div>'+
 '<div class=k>INTER · TEXTOS DE APOIO E LEGENDAS</div><div style="font-size:34px;line-height:48px;font-weight:500;margin-top:16px;color:#E4E4E7">Bateria, tela, câmeras e Face ID.</div><div style="font-size:24px;font-weight:600;color:#FF7A1A;margin-top:16px">Chame no WhatsApp →</div>'+
 '<p style="color:#D4D4D8;font-size:16px;margin-top:16px">Pesos 400, 500 e 600. Google Fonts, licença OFL.</p>'+
 '<div class=k style="margin-top:32px">ESCALA NOS POSTS (1080 × 1350)</div><table><tr><td>Título</td><td>56 a 80 px · Unbounded 600</td></tr><tr><td>Preço</td><td>64 a 96 px · Unbounded 800</td></tr><tr><td>Apoio</td><td>32 a 34 px · Inter 400/500</td></tr><tr><td>Chamada</td><td>34 px · Inter 600, laranja, com →</td></tr><tr><td>Rótulo</td><td>24 a 28 px · Inter 600, maiúsculas, +0,2em</td></tr></table></div></div>',"IDENTIDADE VISUAL")
# 9 elementos
el=lambda inner,t,d:f'<figure><div style="height:230px;background:{K};position:relative;overflow:hidden">{inner}</div><figcaption><b>{t}</b><br>{d}</figcaption></figure>'
B+=pg("l","Elementos gráficos",'<div class=g4 style="margin-top:32px;gap:24px">'+
 el('<div style="position:absolute;inset:0;background:radial-gradient(circle at 60% 45%,rgba(255,122,26,.5),rgba(255,122,26,.12) 38%,rgba(255,122,26,0) 70%)"></div>',"Luz laranja","Brilho suave atrás do produto. Discreto, nunca uma mancha forte.")+
 el(f'<div style="position:absolute;inset:0;background:url({U}/{FO}36267875-hd.jpg) center 40%/cover;-webkit-mask-image:linear-gradient(to bottom,#000 30%,transparent 92%)"></div>',"Foto que dissolve","A foto se funde ao fundo com degradê. Sem moldura, sem recorte aparente.")+
 el('<div style="position:absolute;left:24px;bottom:28px"><div style="font-size:13px;font-weight:600;letter-spacing:.2em;color:#A1A1AA">PASSO A PASSO</div><div style="font:600 22px/34px U;color:#fff;margin-top:8px">Ajustes<br><span style="color:#FF7A1A">→</span> Bateria<br><span style="color:#FF7A1A">→ 80%</span></div></div>',"Rótulo e seta","Rótulo espaçado em cima; seta laranja guia a leitura; o último item fica laranja.")+
 el('<div style="position:absolute;left:24px;bottom:28px"><div style="font-size:18px;color:#E4E4E7">Garanta modelo e cor.</div><div style="font-size:20px;font-weight:600;color:#FF7A1A;margin-top:8px">Chame no WhatsApp →</div></div>',"Chamada em texto","A ação é texto laranja com seta. Nada de botão.")+'</div>'+
 '<div class=bl style="margin-top:28px"><div class=k>REGRA DA MARCA</div><p>Sem cantos arredondados, sem botão em pílula, sem cartão, caixa, faixa ou linha divisória nos posts. Espaços em múltiplos de 8 px. Separar com espaço, destacar com cor e degradê.</p></div>',"IDENTIDADE VISUAL")
# 10 fotografia
B+=pg("d","Fotografia",'<div class=g2 style="margin-top:28px;grid-template-columns:1fr 420px;gap:56px"><div class=g3 style="gap:16px">'+"".join(f'<div style="height:440px;background:url({U}/{FO}{f}) {p}/cover"></div>' for f,p in [("37889435-hd.jpg","50% 45%"),("40595639.jpg","50% 40%"),("13570174-hd.jpg","60% 50%")])+'</div><div>'+
 bloco("Como é a foto da VK","Produto real, com qualidade de estúdio, grande e como protagonista. Fundo escuro ou neutro, luz quente e suave.")+
 bloco("Prioridade","1. Fotos do próprio cliente, dos aparelhos em estoque. 2. Banco de imagens com licença livre (Pexels), com o crédito anotado.")+
 bloco("Não usar","Foto oficial da Apple ou de imprensa, render 3D ou aparelho fictício, foto encenada ou artificial, reflexo de quem fotografou, a mesma foto em semanas diferentes.")+
 bloco("Tema","Post de data (Natal, presente) pede contexto: produto com presente, árvore, mão. Oferta pede o produto isolado.")+'</div></div>',"IDENTIDADE VISUAL")
# 11 posts
B+=pg("l","Posts do feed",'<div class=g2 style="margin-top:24px;grid-template-columns:auto 1fr;gap:40px"><div style="display:flex;gap:16px">'+"".join(im(PO+f,"height:450px") for f in ["2-seg-airpods-pro-3.png","4-qua-presente-cedo.png"])+'</div><div>'+
 bloco("Formato","1080 × 1350 (4:5), imagem única. 6 por semana: 2 na segunda, 2 na quarta, 2 na sexta.")+
 bloco("Grade","Margem de 72 px. Topo: logo e rótulo. Meio: a foto. Base: título, apoio e chamada. Texto nunca em cima do produto.")+
 bloco("Texto","Título de até 2 ou 3 linhas curtas, um apoio com fato concreto e uma ação.")+'</div></div>',"APLICAÇÕES")
# 12 stories
B+=pg("d","Stories",'<div class=g2 style="margin-top:24px;grid-template-columns:auto 1fr;gap:48px"><div style="display:flex;gap:16px">'+"".join(im(ST+f,"height:470px") for f in ["story-1-bom-dia.png","story-5-seu-iphone.png","story-6-sabado.png"])+'</div><div>'+
 bloco("Formato","1080 × 1920. Topo livre até 200 px e base a partir de 1760 px, onde fica a interface do Instagram.")+
 bloco("Estrutura","Logo e “SINOP · MT” no topo; saudação curta; foto; na base, WhatsApp em destaque, horário e @.")+
 bloco("Versões","Escura e clara, alternando. Story de produto traz modelo, condição e um destaque (“Peça única. Sai hoje.”).")+'</div></div>',"APLICAÇÕES")
# 13 arquivos
B+=pg("l","Onde estão os arquivos",'<table class=arq style="margin-top:28px">'+"".join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in [
 ("marca/logo/","Logo em SVG e PNG: principal, invertida, só letras (laranja, preto, branco), perfil, Natal, favicon, ícone"),
 ("marca/fontes/","Unbounded 600, 700 e 800 (woff2) e a licença OFL"),
 ("marca/VK-manual-da-marca.pdf e .md","Este manual"),
 ("instagram/modelos/gerar.py","Gera os posts da linha estúdio a partir do posts.json da semana"),
 ("instagram/stories/","Stories do dia a dia (gerar.py) e de produto (produto.py)"),
 ("instagram/COPY.md","Regras de texto e legenda"),
 ("APRENDIZADOS.md","Histórico de correções e checklist antes de entregar"),
 ("fotos/estudio/LICENCAS.md","Origem e licença de cada foto")])+'</table>'+
 '<p style="margin-top:28px;color:#52525B;font-size:16px">Caminhos a partir da pasta VK - STORE/vk-store. Dados da loja confirmados pelo cliente até 08/12/2026.</p>',"REFERÊNCIA")
css=f"""@page{{size:1280px 720px;margin:0}}.p{{width:1280px;height:720px;padding:64px 80px;position:relative;overflow:hidden;break-after:page}}.p:last-child{{break-after:auto}}
.d{{background:{K};color:#fff}}.l{{background:{C};color:#18181B}}h1{{font:700 44px U;letter-spacing:-.035em}}
.cab{{position:absolute;left:80px;right:80px;top:28px;display:flex;justify-content:space-between;font-size:12px;font-weight:600;letter-spacing:.2em;color:#A1A1AA}}
p{{font-size:19px;line-height:1.5}}.k{{font-size:13px;font-weight:600;letter-spacing:.2em;color:#71717A}}.d .k{{color:#A1A1AA}}
.bl{{margin-bottom:22px}}.bl p{{margin-top:6px;font-size:18px}}.d .bl p{{color:#E4E4E7}}b{{font-weight:600}}
pre{{font:500 18px/1.55 Inter;margin-top:6px;color:#E4E4E7}}
.g2{{display:grid;grid-template-columns:1fr 1fr}}.g3{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:40px}}.g4{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}}.g6{{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:16px}}
figure{{margin:0}}figcaption{{font-size:16px;line-height:1.45;margin-top:14px}}.d figcaption{{color:#D4D4D8}}.l figcaption{{color:#3F3F46}}
table{{border-collapse:collapse;margin-top:12px;font-size:16px}}td{{padding:6px 24px 6px 0;color:#E4E4E7}}td:first-child{{color:#A1A1AA}}
.arq td{{font-size:18px;color:#18181B;padding:10px 40px 10px 0;border-bottom:1px solid #E4E4E7}}.arq td:first-child{{font-weight:600;color:{E};white-space:nowrap}}"""
h=v/"marca/manual/_t.html"; h.write_text(f"<!doctype html><meta charset=utf-8><style>{ff}*{{box-sizing:border-box;margin:0}}body{{font-family:Inter;-webkit-print-color-adjust:exact}}{css}</style>{B}")
out=v/"marca/VK-manual-da-marca.pdf"
subprocess.run(["google-chrome","--headless=new","--disable-gpu","--no-sandbox","--allow-file-access-from-files","--no-pdf-header-footer","--virtual-time-budget=8000",f"--print-to-pdf={out}",h.as_uri()],check=True,capture_output=True); h.unlink()
print(out, N[0], "páginas")
