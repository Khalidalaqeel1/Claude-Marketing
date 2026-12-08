"""Realistic mockups sheet as an editable SVG: vector layout, live text, vector pattern tile, photos embedded."""
import importlib.util, sys, io, base64
from PIL import Image
spec=importlib.util.spec_from_file_location('b','/tmp/claude-0/s/803092208099/scratchpad/baja/build_sheet.py'); b=importlib.util.module_from_spec(spec)
_o=sys.stdout; sys.stdout=io.StringIO(); spec.loader.exec_module(b); sys.stdout=_o
N,Y,W=b.NAVY,b.YEL,b.WHITE
AR="'Baloo Bhaijaan 2'"; RX="'Readex Pro'"
items=[("١","علبة المكسرات","nut tin","على رف المطبخ"),("٢","كيس المكسرات","stand-up pouch","على رخام المطبخ"),
("٣","كيس التسوق","shopping bag","قدام المحل في الرياض"),("٤","كوب القهوة","coffee cup","على طاولة الكافيه"),
("٥","كرت العمل","business cards","مع فنجال القهوة"),("٦","القرطاس","paper cone","في المحمصة")]
def img64(i):
    im=Image.open(f'/tmp/claude-0/s/803092208099/scratchpad/baja/hf/life_{i}.png').convert('RGB').resize((1600,1600),Image.LANCZOS)
    buf=io.BytesIO(); im.save(buf,'JPEG',quality=90); return base64.b64encode(buf.getvalue()).decode()
P=[]
P.append(f'<rect id="paper" width="2000" height="1414" fill="#F1EEE6"/>')
P.append(f'<g id="header"><text x="1916" y="110" text-anchor="end" font-family="{AR}" font-weight="800" font-size="64" fill="{N}">نمط «المشكّل» على أرض الواقع</text>')
P.append(f'<rect x="1255" y="92" width="270" height="24" fill="{Y}" opacity="0.65"/>' if False else '')
P.append(f'<text x="1916" y="168" text-anchor="end" font-family="{RX}" font-weight="500" font-size="26" fill="{N}">موكأبات واقعية: العلبة، الأكياس، الكوب، الكرت، والقرطاس</text>')
P.append(f'<text x="84" y="98" font-family="{RX}" font-weight="300" font-size="30" fill="#8C8A9A">Baja · Mushakkal pattern · mockups</text>')
P.append(f'<text x="84" y="146" font-family="{RX}" font-weight="300" font-size="30" fill="#8C8A9A">six sections around the logo dot</text>')
P.append(f'<rect x="84" y="200" width="1832" height="2" fill="#BDB8AC"/></g>')
# side panel: vector tile
sx=1586; sy=236; S=330/380*1.0
units="\n".join(b.unit(x,y,r,Y,N,W) for (x,y,r) in [(105,115,0),(275,115,30),(105,325,30),(275,325,0)])
P.append(f'''<g id="pattern-panel"><defs><clipPath id="tileclip"><rect x="{sx}" y="{sy}" width="330" height="330" rx="22"/></clipPath></defs>
<g clip-path="url(#tileclip)"><rect x="{sx}" y="{sy}" width="330" height="330" fill="{N}"/>
<g id="pattern-tile" transform="translate({sx},{sy-20}) scale({330/380:.4f})">{units}</g></g>
<text x="1916" y="{sy+380}" text-anchor="end" font-family="{AR}" font-weight="800" font-size="34" fill="{N}">النمط المختار</text>''')
para=["ستة أشكال من أقسام باجة: البذور،","المكسرات، الفواكه المجففة، القهوة،","الشاي، والحلويات. مرتبة في دائرة","حول نقطة الشعار، وحولها أثر التقليب،","كأنها مشكّل واحد."]
for k,l in enumerate(para): P.append(f'<text x="1916" y="{sy+426+k*35}" text-anchor="end" font-family="{RX}" font-size="20" fill="{N}">{l}\u200f</text>')
for k,(c,tc,lab) in enumerate([(N,W,"#00006D"),(Y,N,"#FEDB00"),(W,N,"#FFFFFF")]):
    x=1916-(k+1)*103.3-k*10+ (10 if k==0 else 0)
    x=1916-103.3*(k+1)-10*k
    P.append(f'<rect x="{x:.1f}" y="{sy+620}" width="103.3" height="54" rx="12" fill="{c}" stroke="#CFCABD" stroke-width="{1 if c==W else 0}"/><text x="{x+10:.1f}" y="{sy+666}" font-family="{RX}" font-size="14" fill="{tc}">{lab}</text>')
P.append('</g>')
# photo grid
gx0=84; cw=(1472-48)/3; rowh=cw+74
for k,(n,a,e,t) in enumerate(items):
    col=k%3; row=k//3
    x=1556-(col+1)*cw-col*24; y=236+row*(rowh+16)
    P.append(f'''<g id="mockup-{k+1}"><defs><clipPath id="ph{k}"><rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{cw:.1f}" rx="14"/></clipPath></defs>
<image clip-path="url(#ph{k})" x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{cw:.1f}" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/jpeg;base64,{img64(k+1)}"/>
<circle cx="{x+cw-34:.1f}" cy="{y+34}" r="22" fill="{Y}"/><text x="{x+cw-34:.1f}" y="{y+43}" text-anchor="middle" font-family="{AR}" font-weight="800" font-size="24" fill="{N}">{n}</text>
<text x="{x+cw:.1f}" y="{y+cw+40:.1f}" text-anchor="end" font-family="{AR}" font-weight="800" font-size="28" fill="{N}">{a}</text>
<text x="{x:.1f}" y="{y+cw+38:.1f}" font-family="{RX}" font-weight="300" font-size="18" fill="#8C8A9A">{e}</text>
<text x="{x+cw:.1f}" y="{y+cw+66:.1f}" text-anchor="end" font-family="{RX}" font-size="17" fill="#2B2B7A">{t}</text></g>''')
P.append(f'<text x="1916" y="1390" text-anchor="end" font-family="{RX}" font-size="18" fill="#8C8A9A">الصور موكأبات توضيحية للعرض فقط</text><text x="84" y="1390" font-family="{RX}" font-size="18" fill="#8C8A9A">Baja · Mushakkal · 2026</text>')
svg='<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="2000" height="1414" viewBox="0 0 2000 1414">\n'+"\n".join(x for x in P if x)+'\n</svg>'
open('/tmp/claude-0/s/803092208099/scratchpad/baja/edit/Baja-Mushakkal-Mockups.svg','w',encoding='utf-8').write(svg); print('ok',len(svg)//1024,'KB')
