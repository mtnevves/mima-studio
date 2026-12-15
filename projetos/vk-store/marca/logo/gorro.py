"""Gera vk-perfil-natal.svg: gorro sobre o V."""
import math,pathlib
def pelos(x0,x1,y,r,n): return "".join(f'<circle cx="{x0+(x1-x0)*i/n:.1f}" cy="{y+(2.5 if i%2 else -1.5):.1f}" r="{r+(1.5 if i%3==0 else 0)}"/>' for i in range(n+1))
banda=f'<path d="M-84-24H84V20H-84Z"/>'+pelos(-82,82,-23,11,13)+pelos(-82,82,19,11,13)+'<circle cx="-84" cy="-2" r="23"/><circle cx="84" cy="-2" r="23"/>'
pompom='<circle r="27"/>'+"".join(f'<circle cx="{25*math.cos(a/14*6.283):.1f}" cy="{25*math.sin(a/14*6.283):.1f}" r="8"/>' for a in range(14))
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" width="1080" height="1080" role="img" aria-label="vk com gorro de Natal">
<defs><linearGradient id="r" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E8303E"/><stop offset="1" stop-color="#9E0E1D"/></linearGradient>
<linearGradient id="b" x1="0" y1="-36" x2="0" y2="32" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#D9D9DE"/></linearGradient>
<radialGradient id="p" cx="-8" cy="-10" r="44" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#CFCFD5"/></radialGradient>
<filter id="s" x="-40%" y="-40%" width="180%" height="190%"><feDropShadow dx="0" dy="10" stdDeviation="9" flood-color="#000" flood-opacity=".4"/></filter></defs>
<rect width="1080" height="1080" fill="#0B0B0C"/>
<g transform="translate(0 40)"><g fill="#FF7A1A" transform="translate(205.44 710.15) scale(0.44195 -0.44195)"><path d="M397 207 545 573H788L524 0H263L-1 573H252Z"/><path transform="translate(743 0)" d="M281 277 521 573H757L561 349L772 0H516L414 180L256 0H52V770H281Z"/></g>
<g transform="translate(270 450) rotate(-11) scale(1.08)" filter="url(#s)">
<path d="M72-14C68-96 22-146-38-140C-104-134-142-80-140 22L-110 20C-108-40-86-70-62-78C-70-56-73-34-72-14Z" fill="url(#r)"/>
<path d="M-62-78C-46-104-18-116 14-112C-16-104-40-88-52-62Z" fill="#7E0916" opacity=".55"/>
<g fill="url(#b)">{banda}</g>
<g transform="translate(-126 30)" fill="url(#p)">{pompom}</g></g></g></svg>'''
pathlib.Path(__file__).with_name("vk-perfil-natal.svg").write_text(svg)
