"""«طالعة من المحمصة»: a coffee bean with the roasting heat fading upward (exact geometry from the design canvas, Pattern2)."""
NAVY="#00006D"; YEL="#FEDB00"; WHITE="#FFFFFF"
def heat(F):
    return "".join(f'<rect x="-26" y="{y}" width="52" height="20" rx="6" fill="{F}" opacity="{o}"/>' for y,o in [(-124,.12),(-100,.26),(-76,.42),(-52,.6)])
def bean(F,D):
    return f'<circle r="26" fill="{F}"/><path d="M4,-26 C-12,-9 12,9 -4,26" fill="none" stroke="{D}" stroke-width="5"/>'
# tile 360 x 450: (x, y, kind) kind: full = heat + bean, heat = heat only, bean = bean only
TILE=(360,450,[(55,100,'full'),(55,550,'heat'),(70,325,'full'),(185,215,'full'),(172,440,'full'),(172,-10,'bean'),
               (300,40,'full'),(300,490,'heat'),(292,265,'full')])
def motif(kind,F,D):
    return (heat(F) if kind in('full','heat') else '')+(bean(F,D) if kind in('full','bean') else '')
def place(x,y,kind,F,D,s=1,ident=""):
    i=f' id="{ident}"' if ident else ''
    return f'<g{i} transform="translate({x:.1f},{y:.1f}) scale({s})">{motif(kind,F,D)}</g>'
def fill(x0,y0,w,h,F,D,s=1,ids=False,pad=140):
    """Tile the pattern over a rectangle; returns list of groups."""
    tw,th,items=TILE; out=[]; k=0
    import math
    for j in range(-1,math.ceil(h/(th*s))+2):
        for i in range(-1,math.ceil(w/(tw*s))+2):
            for ux,uy,kd in items:
                X=x0+(i*tw+ux)*s; Y=y0+(j*th+uy)*s
                if x0-pad*s<X<x0+w+pad*s and y0-pad*s<Y<y0+h+pad*s:
                    k+=1; out.append(place(X,Y,kd,F,D,s,f"roast-{k:03d}" if ids else ""))
    return out
