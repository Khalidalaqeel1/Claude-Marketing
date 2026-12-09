import base64
from roast import *
W,H=2400,1100; S=1.25
logo=base64.b64encode(open('logo_crop.png','rb').read()).decode()
L=fill(0,0,W/2,H,YEL,NAVY,S); R=fill(W/2,0,W/2,H,NAVY,YEL,S)
lw,lh=1180*0.62,295*0.62; bx,by=W/2-lw/2-60,H/2-lh/2-40; bw,bh=lw+120,lh+80
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<title>Baja · الجهة المختارة · طالعة من المحمصة</title>
<defs><clipPath id="l"><rect width="{W/2}" height="{H}"/></clipPath><clipPath id="r"><rect x="{W/2}" width="{W/2}" height="{H}"/></clipPath></defs>
<g id="navy-side"><rect width="{W/2}" height="{H}" fill="{NAVY}"/><g clip-path="url(#l)">{"".join(L)}</g></g>
<g id="yellow-side"><rect x="{W/2}" width="{W/2}" height="{H}" fill="{YEL}"/><g clip-path="url(#r)">{"".join(R)}</g></g>
<g id="logo-label"><rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="44" fill="{NAVY}" stroke="{WHITE}" stroke-width="16"/>
<image x="{bx+60}" y="{by+40}" width="{lw}" height="{lh}" xlink:href="data:image/png;base64,{logo}"/></g>
</svg>'''
open('Baja-Selected-Roast-Banner.svg','w').write(svg)
