import importlib.util, sys, io
spec=importlib.util.spec_from_file_location('b','build_sheet.py'); b=importlib.util.module_from_spec(spec)
_o=sys.stdout; sys.stdout=io.StringIO(); spec.loader.exec_module(b); sys.stdout=_o
N,Y,W=b.NAVY,b.YEL,b.WHITE
AR="'Baloo Bhaijaan 2', sans-serif"; RX="'Readex Pro', sans-serif"

# 1) the pattern tile on its own (editable open file)
tile=f'''<svg xmlns="http://www.w3.org/2000/svg" width="380" height="440" viewBox="0 0 380 440">
<title>Baja · Mushakkal pattern tile (380 x 440, repeat edge to edge)</title>
<rect width="380" height="440" fill="{N}"/>
{b.unit(105,115,0,Y,N,W)}
{b.unit(275,115,30,Y,N,W)}
{b.unit(105,325,30,Y,N,W)}
{b.unit(275,325,0,Y,N,W)}
</svg>'''
open('Baja-Mushakkal-Pattern-Tile.svg','w',encoding='utf-8').write(tile)

# 2) the whole applications sheet as one vector SVG
L,TOP,GAP,CH=84,236,26,532
CW=(2000-2*L-3*GAP)/4
parts=[f'<rect width="2000" height="1414" fill="#F1EEE6"/>',
 f'<text x="1916" y="110" text-anchor="end" font-family="{AR}" font-weight="800" font-size="64" fill="{N}">نمط «المشكّل» على كل شي</text>',
 f'<text x="1916" y="168" text-anchor="end" font-family="{RX}" font-weight="500" font-size="26" fill="{N}">تطبيقات النمط المختار: العلبة، الأكياس، القرطاس، الكوب، والقرطاسية</text>',
 f'<text x="84" y="98" font-family="{RX}" font-weight="300" font-size="30" fill="#8C8A9A">Baja · Mushakkal pattern · applications</text>',
 f'<text x="84" y="146" font-family="{RX}" font-weight="300" font-size="30" fill="#8C8A9A">six sections around the logo dot</text>',
 f'<rect x="84" y="200" width="1832" height="2" fill="#BDB8AC"/>']
for i,(num,ar,en,note,scene) in enumerate(b.CARDS):
    col,row=i%4,i//4
    x=2000-L-(col+1)*CW-col*GAP; y=TOP+row*(CH+GAP)
    sw=CW-36; sh=sw*0.9
    parts.append(f'<g id="card-{i+1}"><rect x="{x:.1f}" y="{y}" width="{CW:.1f}" height="{CH}" fill="#FFFFFF" fill-opacity="0.42" stroke="#CFCABD" stroke-width="1.5"/>')
    parts.append(f'<text x="{x+CW-20:.1f}" y="{y+44}" text-anchor="end" font-family="{AR}" font-weight="800" font-size="30" fill="{N}">{num}</text>')
    parts.append(f'<svg x="{x+18:.1f}" y="{y+24}" width="{sw:.1f}" height="{sh:.1f}" viewBox="0 0 400 360">{scene(f"s{i}")}</svg>')
    parts.append(f'<text x="{x+CW-18:.1f}" y="{y+sh+66:.1f}" text-anchor="end" font-family="{AR}" font-weight="800" font-size="32" fill="{N}">{ar}</text>')
    parts.append(f'<text x="{x+18:.1f}" y="{y+sh+64:.1f}" font-family="{RX}" font-weight="300" font-size="20" fill="#8C8A9A">{en}</text>')
    parts.append(f'<text x="{x+CW-18:.1f}" y="{y+sh+100:.1f}" text-anchor="end" font-family="{RX}" font-size="18" fill="#2B2B7A">{note}</text></g>')
parts.append(f'<text x="1916" y="1380" text-anchor="end" font-family="{RX}" font-size="18" fill="#8C8A9A">الأرضية كحلي ⁦#00006D⁩ · الأشكال صفراء ⁦#FEDB00⁩ · نقطة الشعار بيضاء</text>')
parts.append(f'<text x="84" y="1380" font-family="{RX}" font-size="18" fill="#8C8A9A">tile 380 × 440 · units at 0° / 30°</text>')
svg='<svg xmlns="http://www.w3.org/2000/svg" width="2000" height="1414" viewBox="0 0 2000 1414">\n'+"\n".join(parts)+'\n</svg>'
open('Baja-Mushakkal-Applications.svg','w',encoding='utf-8').write(svg)
print('ok')
