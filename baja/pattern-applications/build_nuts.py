import sys; sys.path.insert(0,'..')
NAVY="#00006D"; YEL="#FEDB00"; WHITE="#FFFFFF"
def nuts(F,D,s=1.15,r=40):
    sh=[
     # almond
     f'<path d="M0,-17 C9,-8 10,6 0,15 C-10,6 -9,-8 0,-17 Z" fill="{F}"/><path d="M0,-11 C2,-3 2,4 0,9" fill="none" stroke="{D}" stroke-width="1.8" stroke-linecap="round" opacity=".7"/>',
     # cashew
     f'<path d="M-2,-16 C10,-16 15,-4 11,7 C8,15 -2,18 -8,13 C-11,10 -9,5 -5,5 C-1,5 2,2 1,-3 C0,-7 -4,-8 -7,-9 C-10,-11 -7,-16 -2,-16 Z" fill="{F}"/>',
     # walnut
     f'<circle r="13.5" fill="{F}"/><path d="M0,-13.5 C-4,-7 4,-3 0,2 C-4,7 3,10 0,13.5" fill="none" stroke="{D}" stroke-width="2.2" stroke-linecap="round"/><path d="M-8,-5 C-5,-3 -7,1 -4,3 M8,-5 C5,-3 7,1 4,3" fill="none" stroke="{D}" stroke-width="1.6" stroke-linecap="round" opacity=".7"/>',
     # hazelnut
     f'<path d="M0,-5 C10,-5 13,5 9,11 C6,16 -6,16 -9,11 C-13,5 -10,-5 0,-5 Z" fill="{F}"/><path d="M-12,-3 C-9,-15 9,-15 12,-3 C6,-6 -6,-6 -12,-3 Z" fill="{F}"/>',
     # pistachio
     f'<ellipse rx="10.5" ry="15" fill="{F}"/><path d="M-1,-15 C5,-6 5,6 -1,15" fill="none" stroke="{D}" stroke-width="2.6"/>',
     # peanut
     f'<path d="M0,-17 C8,-17 10,-8 5,-2 C10,4 8,17 0,17 C-8,17 -10,4 -5,-2 C-10,-8 -8,-17 0,-17 Z" fill="{F}"/><g fill="{D}" opacity=".55"><circle cx="-3" cy="-10" r="1.3"/><circle cx="3" cy="-7" r="1.3"/><circle cx="-3" cy="8" r="1.3"/><circle cx="3" cy="11" r="1.3"/></g>',
    ]
    return "".join(f'<g transform="rotate({i*60}) translate(0,-{r}) scale({s})">{p}</g>' for i,p in enumerate(sh))
ARCS=lambda F:f'<g fill="none" stroke="{F}" stroke-width="5" stroke-linecap="round"><path d="M-38.6,46 A60,60 0 0 1 -59.1,-10.4" opacity="0.16"/><path d="M46,38.6 A60,60 0 0 1 -20.5,56.4" opacity="0.36"/><path d="M30,-52 A60,60 0 0 1 56.4,20.5" opacity="0.6"/></g>'
def unit_nuts(x,y,rot,F,D,W,arcs=False):
    return f'<g transform="translate({x},{y}) rotate({rot})">{ARCS(F) if arcs else ""}{nuts(F,D)}<circle r="9" fill="{W}"/></g>'
def pat(pid,F,D,W,scale,arcs=False):
    u="".join(unit_nuts(x,y,r,F,D,W,arcs) for x,y,r in [(105,115,0),(275,115,30),(105,325,30),(275,325,0)])
    return f'<pattern id="{pid}" width="380" height="440" patternUnits="userSpaceOnUse" patternTransform="scale({scale})">{u}</pattern>'
if __name__=="__main__":
    from build_sheet import unit
    cell=lambda inner,t,sub:f'<div class="c"><svg viewBox="-80 -80 160 160" width="300" height="300"><rect x="-80" y="-80" width="160" height="160" rx="18" fill="{NAVY}"/>{inner}</svg><h3>{t}</h3><p>{sub}</p></div>'
    html=f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Baloo+Bhaijaan+2:wght@800&family=Readex+Pro:wght@400;600&display=swap" rel="stylesheet"><style>
body{{margin:0;width:2000px;height:1414px;background:#F4F1EA;font-family:'Readex Pro';color:{NAVY};padding:70px 84px;box-sizing:border-box}}
h1{{font-family:'Baloo Bhaijaan 2';font-size:60px;margin:0}} .sub{{font-size:24px;margin:6px 0 30px}}
.row{{display:flex;gap:40px;align-items:flex-start}} .c{{text-align:center;width:300px}} .c h3{{font-size:26px;margin:14px 0 4px}} .c p{{font-size:17px;margin:0;color:#3a3a80}}
.big{{flex:1}} .tag{{display:inline-block;background:{YEL};padding:4px 14px;border-radius:20px;font-weight:600;font-size:16px}}
.legend{{display:flex;gap:26px;margin-top:22px;font-size:17px}} .legend span{{display:flex;align-items:center;gap:8px}}
</style></head><body><h1>«المشكّل» — تركيز على المكسرات</h1><div class="sub">الأشكال الست صارت كلها مكسرات: لوز، كاجو، عين جمل، بندق، فستق، فول سوداني — بدون أوراق أو أغصان</div>
<div class="row">
{cell(unit(0,0,0,YEL,NAVY,WHITE),"الحالي","أقسام باجة: بذور، لوز، فواكه، قهوة، ورق شاي، حلا")}
{cell(unit_nuts(0,0,0,YEL,NAVY,WHITE,True),"مكسرات + أثر التقليب","نفس الحركة، الأشكال كلها مكسرات")}
{cell(unit_nuts(0,0,0,YEL,NAVY,WHITE,False),"مكسرات فقط <span class=tag>مقترح</span>","أنظف وأوضح — المكسرات هي البطل")}
<div class="big"><svg width="740" height="300"><defs>{pat("pn",YEL,NAVY,WHITE,.5)}{pat("py",NAVY,YEL,WHITE,.5)}</defs><rect width="360" height="300" rx="18" fill="{NAVY}"/><rect width="360" height="300" rx="18" fill="url(#pn)"/><rect x="380" width="360" height="300" rx="18" fill="{YEL}"/><rect x="380" width="360" height="300" rx="18" fill="url(#py)"/></svg><h3 style="font-size:26px;margin:14px 0 4px">النمط المكرر (المقترح)</h3><p style="font-size:17px;margin:0">كحلي/أصفر — نفس الشبكة والدوران ٠°/٣٠°</p></div>
</div>
<div class="row" style="margin-top:50px">
<svg viewBox="-80 -80 960 200" width="1832" height="380"><rect x="-80" y="-80" width="960" height="200" rx="20" fill="{NAVY}"/>
{"".join(f'<g transform="translate({i*160},20) scale(1.7)">'+f'<g transform="translate(0,0)"><g transform="scale(1.15)">'+p+'</g></g></g>' for i,p in enumerate([x.split('scale(1.15)">')[1].rsplit('</g>',1)[0] for x in nuts(YEL,NAVY).split('<g transform="rotate(')[1:]]))}
{"".join(f'<text x="{i*160}" y="100" text-anchor="middle" font-family="Readex Pro" font-size="17" fill="{WHITE}">{n}</text>' for i,n in enumerate(["لوز","كاجو","عين جمل","بندق","فستق","فول سوداني"]))}
</svg></div>
<div style="position:absolute;bottom:40px;left:84px;font-size:16px;color:#8C8A9A">Baja · Mushakkal · nuts focus · preview</div>
</body></html>'''
    open('nuts_preview.html','w').write(html)
