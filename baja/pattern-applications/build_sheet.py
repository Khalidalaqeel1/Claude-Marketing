"""Baja · Mushakkal pattern applied to the packaging & stationery.
Builds sheet.html (2000x1414 CSS px, same frame as the earlier sketch sheets)."""

NAVY = "#00006D"
NAVY_D = "#00004A"
YEL = "#FEDB00"
WHITE = "#FFFFFF"
METAL = "#B9BCD3"


def unit(x, y, rot, F, D, W):
    """One Mushakkal unit: six section shapes on a r38 circle round the logo dot, plus the stir trail."""
    return f'''<g transform="translate({x},{y}) rotate({rot})">
<g fill="none" stroke="{F}" stroke-width="5" stroke-linecap="round">
<path d="M-38.6,46 A60,60 0 0 1 -59.1,-10.4" opacity="0.16"/>
<path d="M46,38.6 A60,60 0 0 1 -20.5,56.4" opacity="0.36"/>
<path d="M30,-52 A60,60 0 0 1 56.4,20.5" opacity="0.6"/>
</g>
<g transform="rotate(0) translate(0,-38)"><path d="M0,-16 C7,-7 7,7 0,13 C-7,7 -7,-7 0,-16 Z" fill="{F}"/></g>
<g transform="rotate(60) translate(0,-38)"><path d="M0,-15 C8,-8 11,4 6,10 C3,14 -3,14 -6,10 C-11,4 -8,-8 0,-15 Z" fill="{F}"/></g>
<g transform="rotate(120) translate(0,-38)"><circle r="11" fill="{F}"/><circle r="4" fill="{D}"/></g>
<g transform="rotate(180) translate(0,-38)"><ellipse rx="9" ry="13" fill="{F}"/><path d="M1.5,-13 C-5,-4.5 5,4.5 -1.5,13" fill="none" stroke="{D}" stroke-width="2.5"/></g>
<g transform="rotate(240) translate(0,-38)"><path d="M0,-16 C10,-6 10,6 0,16 C-10,6 -10,-6 0,-16 Z" fill="{F}"/><path d="M0,-10 L0,10" fill="none" stroke="{D}" stroke-width="2"/></g>
<g transform="rotate(300) translate(0,-38)"><rect x="-10" y="-10" width="20" height="20" rx="5" transform="rotate(45)" fill="{F}"/></g>
<circle r="9" fill="{W}"/>
</g>'''


def pattern(pid, F, D, W, scale):
    units = "\n".join([
        unit(105, 115, 0, F, D, W), unit(275, 115, 30, F, D, W),
        unit(105, 325, 30, F, D, W), unit(275, 325, 0, F, D, W),
    ])
    return (f'<pattern id="{pid}" width="380" height="440" patternUnits="userSpaceOnUse" '
            f'patternTransform="scale({scale})">\n{units}\n</pattern>')


def defs(prefix, scale=0.3):
    # n = yellow on navy (the main look), y = navy on yellow, w = navy on white (light use)
    return "<defs>" + "\n".join([
        pattern(f"{prefix}n", YEL, NAVY, WHITE, scale),
        pattern(f"{prefix}y", NAVY, YEL, WHITE, scale),
        pattern(f"{prefix}w", NAVY, WHITE, YEL, scale),
    ]) + "</defs>"


LOGO_FONT = "font-family=\"'Baloo Bhaijaan 2', sans-serif\" font-weight=\"800\""


def logo(x, y, size, fill, anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" {LOGO_FONT} font-size="{size}" fill="{fill}">باجة</text>'


def shadow_ellipse(cx, cy, rx, ry=10):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{NAVY}" opacity="0.12"/>'


# ---------- the eight scenes (each drawn in a 400 x 360 box) ----------

def scene_tile(p):
    return f'''{defs(p, 0.62)}
<rect x="40" y="10" width="320" height="340" rx="34" fill="{NAVY}"/>
<rect x="40" y="10" width="320" height="340" rx="34" fill="url(#{p}n)"/>'''


def scene_tin(p):
    return f'''{defs(p, 0.42)}
{shadow_ellipse(200, 344, 104)}
<rect x="104" y="44" width="192" height="296" rx="14" fill="{NAVY}"/>
<rect x="104" y="44" width="192" height="296" rx="14" fill="url(#{p}n)"/>
<rect x="104" y="150" width="192" height="92" fill="{WHITE}"/>
<rect x="104" y="150" width="192" height="5" fill="{YEL}"/>
<rect x="104" y="237" width="192" height="5" fill="{YEL}"/>
{logo(200, 205, 54, NAVY)}
<text x="200" y="230" text-anchor="middle" font-family="'Readex Pro', sans-serif" font-size="15" fill="{NAVY}">مكسرات مشكّلة</text>
<rect x="96" y="30" width="208" height="26" rx="9" fill="{METAL}"/>
<rect x="96" y="30" width="208" height="8" rx="4" fill="#D4D6E6"/>
<rect x="100" y="330" width="200" height="14" rx="7" fill="{METAL}"/>
<rect x="104" y="56" width="10" height="274" fill="{WHITE}" opacity="0.12"/>'''


def scene_pouch(p):
    body = "M118,52 L282,52 L290,300 Q292,334 258,336 L142,336 Q108,334 110,300 Z"
    return f'''{defs(p, 0.42)}
{shadow_ellipse(200, 342, 96)}
<path d="{body}" fill="{NAVY}"/>
<path d="{body}" fill="url(#{p}n)"/>
<rect x="116" y="40" width="168" height="22" rx="4" fill="{NAVY_D}"/>
<path d="M120,76 L280,76" stroke="{YEL}" stroke-width="3" stroke-dasharray="6 6"/>
<ellipse cx="200" cy="196" rx="78" ry="58" fill="{YEL}"/>
{logo(200, 208, 50, NAVY)}
<text x="200" y="232" text-anchor="middle" font-family="'Readex Pro', sans-serif" font-size="15" fill="{NAVY}">مكسرات مشكّلة</text>
<path d="M120,300 Q200,318 280,300" fill="none" stroke="{NAVY_D}" stroke-width="3" opacity="0.6"/>'''


def scene_bag(p):
    return f'''{defs(p, 0.44)}
{shadow_ellipse(200, 344, 120)}
<path d="M156,96 C156,30 244,30 244,96" fill="none" stroke="{YEL}" stroke-width="9" stroke-linecap="round"/>
<polygon points="282,88 312,104 312,338 282,338" fill="{NAVY_D}"/>
<rect x="88" y="88" width="194" height="250" fill="{NAVY}"/>
<rect x="88" y="88" width="194" height="250" fill="url(#{p}n)"/>
<rect x="88" y="88" width="194" height="16" fill="{NAVY_D}" opacity="0.5"/>
<circle cx="185" cy="214" r="62" fill="{WHITE}"/>
{logo(185, 230, 46, NAVY)}
<circle cx="185" cy="250" r="7" fill="{YEL}"/>'''


def scene_cone(p):
    cone = "M118,92 L282,92 L200,338 Z"
    return f'''{defs(p, 0.36)}
<g fill="{YEL}">
<ellipse cx="160" cy="84" rx="16" ry="11"/><ellipse cx="196" cy="74" rx="15" ry="11"/>
<ellipse cx="236" cy="82" rx="16" ry="11"/><ellipse cx="178" cy="62" rx="13" ry="10"/>
<ellipse cx="218" cy="60" rx="13" ry="10"/>
</g>
<path d="M162,84 C166,80 166,88 160,86 M234,82 C238,78 238,86 232,84" stroke="{NAVY}" stroke-width="2" fill="none"/>
<path d="{cone}" fill="{NAVY}"/>
<path d="{cone}" fill="url(#{p}n)"/>
<path d="M118,92 L282,92 L270,128 L130,128 Z" fill="{WHITE}"/>
{logo(200, 122, 32, NAVY)}
<path d="M200,128 L200,338" stroke="{NAVY_D}" stroke-width="2" opacity="0.5"/>'''


def scene_cup(p):
    return f'''{defs(p, 0.34)}
{shadow_ellipse(200, 344, 80)}
<path d="M128,86 L272,86 L254,338 L146,338 Z" fill="{WHITE}"/>
<path d="M134,160 L266,160 L258,276 L142,276 Z" fill="{YEL}"/>
<path d="M134,160 L266,160 L258,276 L142,276 Z" fill="url(#{p}y)"/>
<circle cx="200" cy="218" r="36" fill="{NAVY}"/>
{logo(200, 228, 26, YEL)}
<rect x="116" y="62" width="168" height="28" rx="10" fill="{NAVY}"/>
<rect x="132" y="50" width="136" height="16" rx="8" fill="{NAVY}"/>
<path d="M128,86 L272,86 L254,338 L146,338 Z" fill="none" stroke="#D9DAEA" stroke-width="3"/>'''


def scene_card(p):
    return f'''{defs(p, 0.28)}
<g transform="translate(48,40) rotate(-6 150 90)">
<rect x="6" y="8" width="300" height="180" fill="{NAVY}" opacity="0.15"/>
<rect width="300" height="180" fill="{WHITE}"/>
<polygon points="0,0 300,0 150,92" fill="{NAVY}"/>
<polygon points="0,0 300,0 150,92" fill="url(#{p}n)"/>
{logo(70, 150, 36, NAVY)}
</g>
<g transform="translate(166,206)">
<rect x="6" y="8" width="210" height="124" fill="{NAVY}" opacity="0.2"/>
<rect width="210" height="124" fill="{NAVY}"/>
<rect width="210" height="124" fill="url(#{p}n)"/>
<rect x="0" y="80" width="210" height="44" fill="{NAVY}"/>
{logo(105, 114, 36, YEL)}
</g>'''


def scene_letter(p):
    return f'''{defs(p, 0.28)}
<g transform="translate(62,22)">
<rect x="8" y="10" width="240" height="330" fill="{NAVY}" opacity="0.15"/>
<rect width="240" height="330" fill="{WHITE}"/>
<rect width="240" height="330" fill="url(#{p}w)" opacity="0.12"/>
<rect y="268" width="240" height="62" fill="{NAVY}"/>
<rect y="268" width="240" height="62" fill="url(#{p}n)"/>
{logo(216, 54, 40, NAVY, "end")}
<g fill="{NAVY}" opacity="0.28">
<rect x="24" y="96" width="192" height="6" rx="3"/><rect x="24" y="114" width="192" height="6" rx="3"/>
<rect x="24" y="132" width="160" height="6" rx="3"/><rect x="24" y="160" width="192" height="6" rx="3"/>
<rect x="24" y="178" width="120" height="6" rx="3"/>
</g>
</g>'''


CARDS = [
    ("١", "وحدة النمط", "the Mushakkal tile", "ستة أقسام حول نقطة الشعار", scene_tile),
    ("٢", "علبة المكسرات", "nut tin", "الأرضية كحلي والأشكال صفراء", scene_tin),
    ("٣", "كيس المكسرات", "stand-up pouch", "ملصق أصفر في الوسط", scene_pouch),
    ("٤", "كيس التسوق", "shopping bag", "يدين صفراء ونقطة الشعار", scene_bag),
    ("٥", "القرطاس", "paper cone", "من قصة باجة", scene_cone),
    ("٦", "كوب القهوة", "coffee cup", "حزام أصفر والأشكال كحلي", scene_cup),
    ("٧", "الكرت والظرف", "card & envelope", "النمط على الغطاء والوجه", scene_card),
    ("٨", "الورق الرسمي", "letterhead", "النمط خفيف في الخلفية", scene_letter),
]


def card_html(i, num, ar, en, note, scene):
    p = f"c{i}"
    return f'''<div class="card">
<div class="num">{num}</div>
<svg viewBox="0 0 400 360" width="400" height="360" role="img" aria-label="{ar} بنمط المشكّل">{scene(p)}</svg>
<div class="lab"><span class="ar">{ar}</span><span class="en">{en}</span></div>
<div class="note">{note}</div>
</div>'''


html = f'''<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<title>Baja · Mushakkal · applications</title>
<link href="https://fonts.googleapis.com/css2?family=Baloo+Bhaijaan+2:wght@600;800&family=Readex+Pro:wght@300;400;500&display=swap" rel="stylesheet">
<style>
@page {{ size: 2000px 1414px; margin: 0 }}
* {{ box-sizing: border-box }}
html,body {{ margin:0; width:2000px; height:1414px }}
body {{ background:#F1EEE6; background-image: radial-gradient(#D6D1C4 1.4px, transparent 1.6px); background-size: 28px 28px;
  font-family:'Readex Pro',sans-serif; color:{NAVY}; position:relative; overflow:hidden }}
.head {{ position:absolute; top:52px; right:84px; left:84px; height:150px; border-bottom:2px solid #BDB8AC }}
h1 {{ margin:0; position:absolute; right:0; top:0; font-family:'Baloo Bhaijaan 2',sans-serif; font-weight:800; font-size:64px; line-height:1.2 }}
h1 .hl {{ background: linear-gradient(transparent 62%, rgba(254,219,0,.65) 62%, rgba(254,219,0,.65) 88%, transparent 88%) }}
.sub {{ position:absolute; right:0; top:90px; font-size:26px; font-weight:500 }}
.en-head {{ position:absolute; left:0; top:10px; direction:ltr; text-align:left; color:#8C8A9A; font-size:30px; font-weight:300; line-height:1.6 }}
.grid {{ position:absolute; top:236px; right:84px; left:84px; display:grid; grid-template-columns:repeat(4, 1fr); gap:26px }}
.card {{ position:relative; background:rgba(255,255,255,.42); border:1.5px solid #CFCABD; height:532px; padding:18px 18px 16px; display:flex; flex-direction:column; align-items:center }}
.card svg {{ display:block; width:100%; height:auto; margin-top:6px }}
.num {{ position:absolute; top:12px; right:20px; font-family:'Baloo Bhaijaan 2',sans-serif; font-weight:800; font-size:30px }}
.lab {{ width:100%; display:flex; justify-content:space-between; align-items:baseline; margin-top:10px }}
.lab .ar {{ font-family:'Baloo Bhaijaan 2',sans-serif; font-weight:800; font-size:32px }}
.lab .en {{ direction:ltr; color:#8C8A9A; font-size:20px; font-weight:300 }}
.note {{ width:100%; font-size:18px; margin-top:2px; color:#2B2B7A }}
.foot {{ position:absolute; bottom:40px; right:84px; left:84px; display:flex; justify-content:space-between; font-size:18px; color:#8C8A9A }}
.foot .en {{ direction:ltr }}
</style></head>
<body>
<div class="head">
<h1>نمط <span class="hl">«المشكّل»</span> على كل شي</h1>
<div class="sub">تطبيقات النمط المختار: العلبة، الأكياس، القرطاس، الكوب، والقرطاسية</div>
<div class="en-head">Baja · Mushakkal pattern · applications<br>six sections around the logo dot</div>
</div>
<div class="grid">
{"".join(card_html(i, *c) for i, c in enumerate(CARDS))}
</div>
<div class="foot"><span>الأرضية كحلي <span dir="ltr">#00006D</span> · الأشكال صفراء <span dir="ltr">#FEDB00</span> · نقطة الشعار بيضاء</span><span class="en">tile 380 × 440 · units at 0° / 30°</span></div>
</body></html>'''

open("sheet.html", "w", encoding="utf-8").write(html)
print("ok", len(html))
