"""Cartão de visita da VK: frente e verso, 9 x 5 cm, fundo preto.

Uso (a partir desta pasta):  python3 gerar.py
Gera:
  VK-cartao-de-visita-grafica.pdf   2 páginas (frente, verso), 96 x 56 mm = 9 x 5 cm + 3 mm de sangria
  VK-cartao-frente.png / VK-cartao-verso.png   300 dpi, já no tamanho final (sem sangria)
  VK-cartao-mockup.png              os dois cartões numa mesa, para mostrar ao cliente
"""
import subprocess, pathlib, numpy as np, cv2

AQUI = pathlib.Path(__file__).resolve().parent
MARCA = AQUI.parent
LINK = "https://instagram.com/vkstore.sinop"   # o QR antigo (do Instagram) leva ao perfil @vkstore.sinop
ITENS = ["iPhone", "AirPods", "MacBook", "Starlink", "Outros"]
CONTATO = ["@vkstore.sinop", "(66) 99262-7559"]

P, L, CINZA = "#0B0B0C", "#FF7A1A", "#A1A1AA"
FONTE = MARCA / "fontes/Montserrat-VF.ttf"   # Montserrat: versão gratuita (OFL) no estilo da Gotham, pedida pelo Matheus


def qr_svg(texto, cor):
    """QR em quadrados retos, sem logo no meio (lê melhor), cor da marca."""
    p = cv2.QRCodeEncoder_Params(); p.correction_level = cv2.QRCodeEncoder_CORRECT_LEVEL_M
    img = cv2.QRCodeEncoder_create(p).encode(texto)
    ys, xs = np.where(img < 128)
    m = img[ys.min():ys.max() + 1, xs.min():xs.max() + 1] < 128
    # confere: o QR gerado precisa ser lido de volta com o mesmo texto
    teste = cv2.copyMakeBorder(cv2.resize(np.where(m, 0, 255).astype(np.uint8), None, fx=12, fy=12,
                               interpolation=cv2.INTER_NEAREST), 60, 60, 60, 60, cv2.BORDER_CONSTANT, value=255)
    assert cv2.QRCodeDetector().detectAndDecode(teste)[0] == texto, "QR não leu de volta"
    n = m.shape[0]
    olho = lambda i, j: (i < 7 and j < 7) or (i < 7 and j >= n - 7) or (i >= n - 7 and j < 7)
    d = "".join(f"M{j+.07:.2f} {i+.07:.2f}h.86v.86h-.86z" for i in range(n) for j in range(n) if m[i, j] and not olho(i, j))
    olhos = ""
    for (i, j) in [(0, 0), (0, n - 7), (n - 7, 0)]:   # olhos desenhados à parte: moldura fina + miolo
        olhos += (f'<path d="M{j} {i}h7v7h-7zM{j+1} {i+1}v5h5v-5z" fill-rule="evenodd"/>'
                  f'<rect x="{j+2}" y="{i+2}" width="3" height="3"/>')
    return (f'<svg viewBox="0 0 {n} {n}" fill="{cor}" '
            f'xmlns="http://www.w3.org/2000/svg"><path d="{d}"/>{olhos}</svg>'), n


def logo(cor="#FFFFFF"):
    s = (MARCA / "logo/vk-simbolo-branco.svg").read_text()
    return s.replace('fill="#FFFFFF"', f'fill="{cor}"').replace('width="1516" height="770"', 'width="100%"')


def pagina(*corpos, sangria=True):
    """Páginas de 96 x 56 mm (com sangria) ou 90 x 50 mm (sem), uma por corpo."""
    w, h, s = (96, 56, 3) if sangria else (90, 50, 0)
    fontes = "".join(f"@font-face{{font-family:I;font-weight:{w};src:url('{(FONTE.parent/f'Montserrat-{n}.ttf').as_uri()}')}}"
                     for w, n in [(300, "Light"), (400, "Regular"), (600, "SemiBold"), (700, "Bold")])   # pesos fixos: o PDF sai com fonte TrueType comum
    return f"""<!doctype html><meta charset="utf-8"><style>{fontes}
@page{{size:{w}mm {h}mm;margin:0}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{w}mm;background:{P};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{position:relative;width:{w}mm;height:{h}mm;overflow:hidden;break-after:page}}
.c{{position:absolute;left:{s}mm;top:{s}mm;width:90mm;height:50mm;font-family:I;color:{L}}}
</style>""" + "".join(f'<div class="pg"><div class="c">{c}</div></div>' for c in corpos)


def frente():
    return f"""
<div style="position:absolute;left:28mm;top:14mm;width:34mm">{logo(L)}</div>
<div style="position:absolute;left:0;right:0;top:34.2mm;text-align:center;font-weight:300;
  font-size:2.5mm;letter-spacing:1.3mm;padding-left:1.3mm">store</div>"""


def verso():
    """Como o exemplo do Matheus (14/12): QR grande à esquerda ocupando a altura do cartão, margem pequena.
    À direita, na mesma altura do QR: logo vk laranja / PRODUTOS + lista / contatos em negrito."""
    qr, n = qr_svg(LINK, L)
    M, q = 5, 38            # margem (mm) e lado do QR (mm)
    topo = (50 - q) / 2
    rot = f"font-weight:600;font-size:1.45mm;line-height:1.8mm;letter-spacing:.32mm;color:{CINZA};margin-bottom:1.6mm"
    lis = "".join(f'<div style="font-size:2.15mm;line-height:3.05mm">{t}</div>' for t in ITENS)
    contato = lambda rotulo, valor: (f'<div style="display:flex;align-items:baseline;gap:1.6mm;line-height:3mm">'
        f'<span style="font-size:1.45mm;letter-spacing:.2mm;color:{CINZA};width:10.5mm;font-weight:600">{rotulo}</span>'
        f'<span style="font-size:2.15mm;font-weight:700;color:#FFFFFF;letter-spacing:.03mm">{valor}</span></div>')
    return f"""
<div style="position:absolute;left:{M}mm;top:{topo}mm;width:{q}mm;height:{q}mm">{qr}</div>
<div style="position:absolute;left:{M+q+7}mm;right:{M}mm;top:{topo}mm;height:{q}mm;
  display:flex;flex-direction:column;justify-content:space-between;font-weight:400">
  <div style="width:13mm">{logo(L)}</div>
  <div><div style="{rot}">PRODUTOS</div>{lis}</div>
  <div>{contato("WHATSAPP", CONTATO[1])}{contato("INSTAGRAM", CONTATO[0])}</div>
</div>"""


def chrome(*args):
    subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
                    "--allow-file-access-from-files", "--no-pdf-header-footer", "--virtual-time-budget=4000",
                    *args], check=True, capture_output=True)


def main():
    tmp = AQUI / "_tmp"; tmp.mkdir(exist_ok=True)
    # PDF de gráfica: frente e verso no mesmo arquivo
    h = tmp / "pdf.html"; h.write_text(pagina(frente(), verso()))
    chrome(f"--print-to-pdf={AQUI/'VK-cartao-de-visita-grafica.pdf'}", h.as_uri())
    # PNGs 300 dpi no tamanho final (90 x 50 mm = 1063 x 591 px)
    esc = 300 / 96
    for nome, corpo in [("frente", frente()), ("verso", verso())]:
        h = tmp / f"{nome}.html"; h.write_text(pagina(corpo, sangria=False))
        chrome("--window-size=341,189", f"--force-device-scale-factor={esc}",
               f"--screenshot={AQUI/f'VK-cartao-{nome}.png'}", h.as_uri())
    # mockup
    h = tmp / "mockup.html"
    h.write_text(f"""<!doctype html><style>
*{{margin:0}} body{{width:1600px;height:1200px;overflow:hidden;
 background:radial-gradient(120% 90% at 30% 20%,#e9e7e3 0%,#d8d5cf 55%,#c9c5be 100%)}}
.k{{position:absolute;width:820px;height:456px;background-size:cover;
 box-shadow:0 2px 3px rgba(0,0,0,.25),0 30px 60px -10px rgba(0,0,0,.35),0 60px 120px -20px rgba(0,0,0,.25)}}
</style>
<div class="k" style="left:210px;top:150px;transform:rotate(-8deg);background-image:url('{(AQUI/'VK-cartao-frente.png').as_uri()}')"></div>
<div class="k" style="left:560px;top:600px;transform:rotate(-8deg);background-image:url('{(AQUI/'VK-cartao-verso.png').as_uri()}')"></div>
""")
    chrome("--window-size=1600,1200", f"--screenshot={AQUI/'VK-cartao-mockup.png'}", h.as_uri())
    for f in tmp.iterdir(): f.unlink()
    tmp.rmdir()
    print("ok")


if __name__ == "__main__":
    main()
