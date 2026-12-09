from roast import *
PW,PH=2100,2970
NS='xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape"'
S=2.0
for way,bg,F in [("01-Navy",NAVY,YEL),("02-Yellow",YEL,NAVY),("03-White",WHITE,NAVY)]:
    g=fill(0,0,PW,PH,F,bg,S,True)
    svg=f'''<svg {NS} width="210mm" height="297mm" viewBox="0 0 {PW} {PH}"><title>Baja · طالعة من المحمصة · A4 · {way}</title>
<defs><clipPath id="page"><rect width="{PW}" height="{PH}"/></clipPath></defs>
<g id="layer-background" inkscape:groupmode="layer" inkscape:label="Background"><rect id="background" width="{PW}" height="{PH}" fill="{bg}"/></g>
<g id="layer-pattern" inkscape:groupmode="layer" inkscape:label="Pattern ({len(g)} motifs)"><g clip-path="url(#page)">
{chr(10).join(g)}
</g></g></svg>'''
    open(f'Baja-Roast-Pattern-A4-{way}.svg','w',encoding='utf-8').write(svg); print(way,len(g))
tw,th,items=TILE
t=[place(ux+dx*tw,uy+dy*th,kd,YEL,NAVY,1,f"roast-{n+1}" if dx==dy==0 else "") for n,(ux,uy,kd) in enumerate(items) for dx in(-1,0,1) for dy in(-1,0,1)]
open('Baja-Roast-Pattern-Tile.svg','w',encoding='utf-8').write(f'''<svg {NS} width="36mm" height="45mm" viewBox="0 0 {tw} {th}"><title>Baja · طالعة من المحمصة · repeat tile 360 x 450</title>
<defs><clipPath id="t"><rect width="{tw}" height="{th}"/></clipPath></defs>
<g id="layer-background" inkscape:groupmode="layer" inkscape:label="Background"><rect width="{tw}" height="{th}" fill="{NAVY}"/></g>
<g id="layer-motifs" inkscape:groupmode="layer" inkscape:label="Motifs"><g clip-path="url(#t)">{"".join(t)}</g></g></svg>''')
