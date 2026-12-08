"""A4 pattern sheets with every unit as real, editable vector groups (no pattern fills)."""
import importlib.util, sys, io, math
spec=importlib.util.spec_from_file_location('b','/tmp/claude-0/s/803092208099/scratchpad/baja/build_sheet.py'); b=importlib.util.module_from_spec(spec)
_o=sys.stdout; sys.stdout=io.StringIO(); spec.loader.exec_module(b); sys.stdout=_o
N,Y,W=b.NAVY,b.YEL,b.WHITE
# A4 = 210 x 297 mm; 1 user unit = 0.1 mm
PW,PH=2100,2970
S=1.25                      # tile scale: one tile = 47.5 x 55 mm
TW,TH=380*S,440*S
UNITS=[(105,115,0),(275,115,30),(105,325,30),(275,325,0)]
NS='xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape"'

def sheet(name, bg, F, D, dot, label):
    cols=math.ceil(PW/TW)+1; rows=math.ceil(PH/TH)+1
    units=[]
    k=0
    for j in range(-1,rows):
        for i in range(-1,cols):
            for (ux,uy,rot) in UNITS:
                x=i*TW+ux*S; y=j*TH+uy*S
                if -90*S<x<PW+90*S and -90*S<y<PH+90*S:
                    k+=1
                    u=b.unit(0,0,rot,F,D,dot).replace('<g transform="translate(0,0) rotate(%d)">'%rot,
                        f'<g id="unit-{k:03d}" transform="translate({x:.1f},{y:.1f}) scale({S}) rotate({rot})">',1)
                    units.append(u)
    return f'''<svg {NS} width="210mm" height="297mm" viewBox="0 0 {PW} {PH}">
<title>Baja · Mushakkal pattern · A4 · {label}</title>
<defs><clipPath id="page"><rect width="{PW}" height="{PH}"/></clipPath></defs>
<g id="layer-background" inkscape:groupmode="layer" inkscape:label="Background"><rect id="background" width="{PW}" height="{PH}" fill="{bg}"/></g>
<g id="layer-pattern" inkscape:groupmode="layer" inkscape:label="Pattern ({k} units)"><g clip-path="url(#page)">
{chr(10).join(units)}
</g></g>
</svg>''', k

def tile():
    us="\n".join(b.unit(x,y,r,Y,N,W).replace('<g transform=',f'<g id="unit-{i+1}" transform=',1) for i,(x,y,r) in enumerate(UNITS))
    return f'''<svg {NS} width="38mm" height="44mm" viewBox="0 0 380 440">
<title>Baja · Mushakkal pattern · repeat tile 380 x 440 (place edge to edge)</title>
<g id="layer-background" inkscape:groupmode="layer" inkscape:label="Background"><rect width="380" height="440" fill="{N}"/></g>
<g id="layer-units" inkscape:groupmode="layer" inkscape:label="Units">
{us}
</g></svg>'''

out='/tmp/claude-0/s/803092208099/scratchpad/baja/edit/'
for name,bg,F,D,dot,label in [
    ("Baja-Mushakkal-Pattern-A4-01-Navy",N,Y,N,W,"navy ground, yellow shapes"),
    ("Baja-Mushakkal-Pattern-A4-02-Yellow",Y,N,Y,W,"yellow ground, navy shapes"),
    ("Baja-Mushakkal-Pattern-A4-03-White",W,N,W,Y,"white ground, navy shapes"),
]:
    svg,k=sheet(name,bg,F,D,dot,label)
    open(out+name+'.svg','w',encoding='utf-8').write(svg); print(name,k,'units')
open(out+'Baja-Mushakkal-Pattern-Tile.svg','w',encoding='utf-8').write(tile())
