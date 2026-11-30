import subprocess,pathlib,shutil,tempfile
from PIL import Image
b=pathlib.Path(__file__).resolve().parent; r=b.parent.parent
I={"iphone":'<rect x="6.5" y="2" width="11" height="20" rx="2.6"/><path d="M10.5 5h3"/>',
"seminovos":'<path d="M20 11a8 8 0 0 0-14.5-3.5L3.5 10M3.5 5v5h5M4 13a8 8 0 0 0 14.5 3.5l2-2.500M20.500 19v-5h-5"/>',
"duvidas":'<path d="M4 4h16v12H11l-5 4v-4H4z"/><path d="M9.800 8.300a2.300 2.300 0 1 1 3.300 2.100c-.8.4-1.100.8-1.100 1.400M12 13.700v.05"/>',
"promocoes":'<path d="M3 3h8.500L21 12.500 12.500 21 3 11.500z"/><circle cx="7.600" cy="7.600" r="1.300"/>',
"entregas":'<path d="M3 7.500 12 3l9 4.500v9L12 21l-9-4.500z"/><path d="M3 7.500 12 12l9-4.500M12 12v9"/>',
"indique":'<circle cx="9" cy="8" r="3.600"/><path d="M2.500 20c0-3.800 2.900-6 6.500-6s6.500 2.200 6.500 6M19 8v6M16 11h6"/>'}
for k,(n,s) in enumerate(I.items(),1):
    h=f'<body style="margin:0;background:#0B0B0C;width:1080px;height:1920px;display:flex;align-items:center;justify-content:center"><svg width=400 height=400 viewBox="0 0 24 24" fill=none stroke="#FF7A1A" stroke-width=2 stroke-linecap=round stroke-linejoin=round>{s}</svg>'
    f=pathlib.Path(tempfile.mktemp(suffix=".html")); f.write_text(h); o=b/"destaques"/f"{k}-{n}.png"
    subprocess.run(["google-chrome","--headless=new","--no-sandbox","--hide-scrollbars","--window-size=1080,2100",f"--screenshot={o}",f.as_uri()],check=True,capture_output=True); f.unlink()
    Image.open(o).convert("RGB").crop((0,0,1080,1920)).save(o)
shutil.copy(r/"marca/logo/vk-perfil-instagram-1080.png",b/"foto-de-perfil.png")
shutil.copy(r/"marca/VK-identidade-visual.pdf",b)
