"""Baja patterns from the mood board: «حبة البن» (coffee bean) and «حرارة التحميص» (roasting heat)."""
NAVY="#00006D"; YEL="#FEDB00"; WHITE="#FFFFFF"

def bean(F, D, s=1.0):
    return (f'<g transform="scale({s})"><ellipse rx="14" ry="20" fill="{F}"/>'
            f'<path d="M2.5,-19 C-8,-7 8,7 -2.5,19" fill="none" stroke="{D}" stroke-width="3.2" stroke-linecap="round"/></g>')

def wisp(F, h=1.0):
    # one rising S-curve in three pieces that fade upward (same language as the Mushakkal stir arcs)
    segs=[("M0,0 C-10,-12 -10,-24 0,-36",1),("M0,-36 C10,-48 10,-60 0,-72",.55),("M0,-72 C-10,-84 -10,-96 0,-108",.22)]
    return (f'<g transform="scale(1,{h})" fill="none" stroke="{F}" stroke-width="7" stroke-linecap="round">'
            + "".join(f'<path d="{d}" opacity="{o}"/>' for d,o in segs) + '</g>')

def steam(F, D, W):
    # roasting heat: three wisps rising from a bean
    return (f'<g transform="translate(-22,-26)">{wisp(F,.85)}</g><g transform="translate(0,-30)">{wisp(F,1.1)}</g>'
            f'<g transform="translate(22,-26)">{wisp(F,.75)}</g><g transform="rotate(90)">{bean(F,D,1.15)}</g>')

def flower(F, D, W):
    # coffee: six beans radiating round the logo dot (same circle idea as the Mushakkal)
    return "".join(f'<g transform="rotate({a}) translate(0,-36)">{bean(F,D,.95)}</g>' for a in range(0,360,60)) + f'<circle r="10" fill="{W}"/>'

COFFEE=(300, 300, [(75,75,0,'flower'),(225,225,30,'flower'),(225,75,-35,'bean'),(75,225,35,'bean')])
HEAT=(220, 300, [(55,200,0,'steam'),(165,50,0,'steam'),(165,350,0,'steam')])

def motif(kind, F, D, W):
    if kind=='bean': return bean(F, D, 1.25)
    if kind=='flower': return flower(F, D, W)
    if kind=='steam': return steam(F, D, W)

def place(x,y,rot,kind,F,D,W,s=1,ident=""):
    idattr=f' id="{ident}"' if ident else ""
    return f'<g{idattr} transform="translate({x:.1f},{y:.1f}) scale({s}) rotate({rot})">{motif(kind,F,D,W)}</g>'
