"""Mockup sheets for the «حبة البن» and «حرارة التحميص» patterns: vector layout, live text, vector tile, photos embedded."""
import io, base64, sys
from PIL import Image
from motifs import *
AR="'Baloo Bhaijaan 2'"; RX="'Readex Pro'"; N,Y,W=NAVY,YEL,WHITE
HERE='/tmp/claude-0/s/803092208099/scratchpad/baja/ch/'
def img64(path):
    im=Image.open(path).convert('RGB').resize((1400,1400),Image.LANCZOS); buf=io.BytesIO(); im.save(buf,'JPEG',quality=88)
    return base64.b64encode(buf.getvalue()).decode()
LIFE=[("علبة المكسرات","nut tin","على رف المحمصة"),("كيس المكسرات","stand-up pouch","على رخام المطبخ"),
      ("القرطاس","paper cone","على كاونتر المحمصة"),("كوب القهوة","coffee cup","على طاولة الكافيه")]
STUDIO=[(1,"العلبة","studio"),(2,"الكيس","studio"),(4,"الكوب","studio")]
SHEETS={'coffee':dict(T=COFFEE,ar="حبة البن",en="Coffee bean pattern",key="c",
                      sub="من لوحة الإلهام «حبة البن»: ست حبات بن حول نقطة الشعار، وحبة مفردة بينها",
                      en2="six beans around the logo dot"),
        'heat':dict(T=HEAT,ar="حرارة التحميص",en="Roasting heat pattern",key="h",
                    sub="من لوحة الإلهام «حرارة التحميص»: بخار يطلع من حبة محمّصة، ويخف كل ما ارتفع",
                    en2="steam rising from a roasted bean")}
def build(name):
    s=SHEETS[name]; P=[]; cw=(1832-72)/4
    P.append('<rect id="paper" width="2000" height="1414" fill="#F1EEE6"/>')
    P.append(f'<g id="header"><text x="1916" y="110" text-anchor="end" font-family="{AR}" font-weight="800" font-size="64" fill="{N}">نمط «{s["ar"]}» على أرض الواقع</text>'
             f'<text x="1916" y="168" text-anchor="end" font-family="{RX}" font-weight="500" font-size="26" fill="{N}">{s["sub"]}‏</text>'
             f'<text x="84" y="98" font-family="{RX}" font-weight="300" font-size="30" fill="#8C8A9A">Baja · {s["en"]} · mockups</text>'
             f'<text x="84" y="146" font-family="{RX}" font-weight="300" font-size="30" fill="#8C8A9A">{s["en2"]}</text>'
             f'<rect x="84" y="200" width="1832" height="2" fill="#BDB8AC"/></g>')
    def card(k,x,y,path,ar,en,note,num):
        return f'''<g id="mockup-{k}"><defs><clipPath id="ph{k}"><rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{cw:.1f}" rx="14"/></clipPath></defs>
<image clip-path="url(#ph{k})" x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{cw:.1f}" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/jpeg;base64,{img64(path)}"/>
<circle cx="{x+cw-34:.1f}" cy="{y+34}" r="22" fill="{Y}"/><text x="{x+cw-34:.1f}" y="{y+43}" text-anchor="middle" font-family="{AR}" font-weight="800" font-size="24" fill="{N}">{num}</text>
<text x="{x+cw:.1f}" y="{y+cw+40:.1f}" text-anchor="end" font-family="{AR}" font-weight="800" font-size="28" fill="{N}">{ar}</text>
<text x="{x:.1f}" y="{y+cw+38:.1f}" font-family="{RX}" font-weight="300" font-size="18" fill="#8C8A9A">{en}</text>
<text x="{x+cw:.1f}" y="{y+cw+66:.1f}" text-anchor="end" font-family="{RX}" font-size="17" fill="#2B2B7A">{note}</text></g>'''
    AN="١٢٣٤٥٦٧"
    y1=236; y2=y1+cw+94
    for k,(ar,en,note) in enumerate(LIFE):
        x=1916-(k+1)*cw-k*24
        P.append(card(k+1,x,y1,f'{HERE}hf/{s["key"]}_life_{k+1}.png',ar,en,note,AN[k]))
    for k,(i,ar,en) in enumerate(STUDIO):
        x=1916-(k+1)*cw-k*24
        P.append(card(k+5,x,y2,f'{HERE}hf/{s["key"]}_studio_{i}.png',ar,en,"لقطة استوديو",AN[k+4]))
    # vector pattern panel (left slot of row 2)
    x=84; w,h,items=s['T']; sc=cw/(w*(1.5 if name=='coffee' else 2.2))
    tiles=[]
    for j in range(-1,int(cw/(h*sc))+2):
        for i in range(-1,int(cw/(w*sc))+2):
            for ux,uy,r,kd in items: tiles.append(place(x+i*w*sc+ux*sc,y2+j*h*sc+uy*sc+(0 if name=='coffee' else 40),r,kd,Y,N,W,sc))
    P.append(f'''<g id="pattern-panel"><defs><clipPath id="tileclip"><rect x="{x}" y="{y2}" width="{cw:.1f}" height="{cw:.1f}" rx="14"/></clipPath></defs>
<g clip-path="url(#tileclip)"><rect x="{x}" y="{y2}" width="{cw:.1f}" height="{cw:.1f}" fill="{N}"/><g id="pattern-vector">{"".join(tiles)}</g></g>
<text x="{x+cw:.1f}" y="{y2+cw+40:.1f}" text-anchor="end" font-family="{AR}" font-weight="800" font-size="28" fill="{N}">النمط فكتور</text>
<text x="{x:.1f}" y="{y2+cw+38:.1f}" font-family="{RX}" font-weight="300" font-size="18" fill="#8C8A9A">pattern</text>''')
    for k,(c,tc,lab) in enumerate([(N,W,"#00006D"),(Y,N,"#FEDB00"),(W,N,"#FFFFFF")]):
        sx=x+cw-(k+1)*100-k*8
        P.append(f'<rect x="{sx:.1f}" y="{y2+cw+52:.1f}" width="100" height="30" rx="8" fill="{c}" stroke="#CFCABD" stroke-width="{1 if c==W else 0}"/><text x="{sx+50:.1f}" y="{y2+cw+72:.1f}" text-anchor="middle" font-family="{RX}" font-size="13" fill="{tc}">⁦{lab}⁩</text>')
    P.append('</g>')
    P.append(f'<text x="1916" y="1390" text-anchor="end" font-family="{RX}" font-size="18" fill="#8C8A9A">الصور موكأبات توضيحية للعرض فقط</text><text x="84" y="1390" font-family="{RX}" font-size="18" fill="#8C8A9A">Baja · {s["en"]} · 2026</text>')
    svg='<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="2000" height="1414" viewBox="0 0 2000 1414">\n'+"\n".join(P)+'\n</svg>'
    fn=f'{HERE}Baja-{"Coffee" if name=="coffee" else "Heat"}-Mockups.svg'; open(fn,'w',encoding='utf-8').write(svg); print(fn,len(svg)//1024,'KB')
for n in sys.argv[1:]: build(n)
