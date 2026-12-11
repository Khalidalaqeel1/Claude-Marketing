"""A4 pattern sheets for «حبة البن» and «حرارة التحميص»: every motif is a real, editable vector group."""
import math
from motifs import *
PW,PH=2100,2970   # A4, 1 unit = 0.1 mm
NS='xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape"'
NAMES={'bean':'bean','flower':'bean-flower','steam':'steam'}
def sheet(T,S,bg,F,D,W,title):
    w,h,items=T; tw,th=w*S,h*S; out=[]; k=0
    for j in range(-1,math.ceil(PH/th)+1):
        for i in range(-1,math.ceil(PW/tw)+1):
            for x,y,r,kind in items:
                X=i*tw+x*S; Y=j*th+y*S
                if -140*S<X<PW+140*S and -140*S<Y<PH+140*S:
                    k+=1; out.append(place(X,Y,r,kind,F,D,W,S,f"{NAMES[kind]}-{k:03d}"))
    return f'''<svg {NS} width="210mm" height="297mm" viewBox="0 0 {PW} {PH}">
<title>{title}</title>
<defs><clipPath id="page"><rect width="{PW}" height="{PH}"/></clipPath></defs>
<g id="layer-background" inkscape:groupmode="layer" inkscape:label="Background"><rect id="background" width="{PW}" height="{PH}" fill="{bg}"/></g>
<g id="layer-pattern" inkscape:groupmode="layer" inkscape:label="Pattern ({k} motifs)"><g clip-path="url(#page)">
{chr(10).join(out)}
</g></g></svg>'''
def tile(T,bg,F,D,W,title):
    w,h,items=T
    # draw neighbours too, clipped, so the tile repeats seamlessly when placed edge to edge
    out=[place(x+dx*w,y+dy*h,r,k,F,D,W,1,f"{NAMES[k]}-{n+1}" if dx==dy==0 else "") for n,(x,y,r,k) in enumerate(items) for dx in (-1,0,1) for dy in (-1,0,1)]
    return f'''<svg {NS} width="{w/10}mm" height="{h/10}mm" viewBox="0 0 {w} {h}"><title>{title}</title>
<defs><clipPath id="t"><rect width="{w}" height="{h}"/></clipPath></defs>
<g id="layer-background" inkscape:groupmode="layer" inkscape:label="Background"><rect width="{w}" height="{h}" fill="{bg}"/></g>
<g id="layer-motifs" inkscape:groupmode="layer" inkscape:label="Motifs"><g clip-path="url(#t)">{"".join(out)}</g></g></svg>'''
WAYS=[("01-Navy",NAVY,YEL,NAVY,WHITE),("02-Yellow",YEL,NAVY,YEL,WHITE),("03-White",WHITE,NAVY,WHITE,YEL)]
for key,T,S,label in [("Coffee",COFFEE,2.0,"حبة البن · coffee bean"),("Heat",HEAT,2.0,"حرارة التحميص · roasting heat")]:
    for way,bg,F,D,W in WAYS:
        n=f"Baja-{key}-Pattern-A4-{way}"
        open(n+'.svg','w',encoding='utf-8').write(sheet(T,S,bg,F,D,W,f"Baja · {label} · A4 · {way}")); print(n)
    open(f"Baja-{key}-Pattern-Tile.svg",'w',encoding='utf-8').write(tile(T,NAVY,YEL,NAVY,WHITE,f"Baja · {label} · repeat tile"))
