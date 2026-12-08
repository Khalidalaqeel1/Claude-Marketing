NAVY="#00006D"
items=[("١","علبة المكسرات","nut tin","على رف المطبخ"),("٢","كيس المكسرات","stand-up pouch","على رخام المطبخ"),
("٣","كيس التسوق","shopping bag","قدام المحل في الرياض"),("٤","كوب القهوة","coffee cup","على طاولة الكافيه"),
("٥","كرت العمل","business cards","مع فنجال القهوة"),("٦","القرطاس","paper cone","في المحمصة")]
cards="".join(f'''<figure class="ph"><div class="img" style="background-image:url(_web_{k+1}.jpg)"><span class="num">{n}</span></div>
<figcaption><span class="ar">{a}</span><span class="en">{e}</span></figcaption><div class="note">{t}</div></figure>''' for k,(n,a,e,t) in enumerate(items))
html=f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>Baja · Mushakkal · mockups</title>
<link href="https://fonts.googleapis.com/css2?family=Baloo+Bhaijaan+2:wght@800&family=Readex+Pro:wght@300;400;500&display=swap" rel="stylesheet">
<style>
@page{{size:2000px 1414px;margin:0}} *{{box-sizing:border-box}}
html,body{{margin:0;width:2000px;height:1414px}}
body{{background:#F1EEE6;background-image:radial-gradient(#D6D1C4 1.4px,transparent 1.6px);background-size:28px 28px;font-family:'Readex Pro',sans-serif;color:{NAVY};position:relative;overflow:hidden}}
.head{{position:absolute;top:52px;right:84px;left:84px;height:150px;border-bottom:2px solid #BDB8AC}}
h1{{margin:0;position:absolute;right:0;top:0;font-family:'Baloo Bhaijaan 2',sans-serif;font-weight:800;font-size:64px;line-height:1.2}}
h1 .hl{{background:linear-gradient(transparent 62%,rgba(254,219,0,.65) 62%,rgba(254,219,0,.65) 88%,transparent 88%)}}
.sub{{position:absolute;right:0;top:90px;font-size:26px;font-weight:500}}
.en-head{{position:absolute;left:0;top:10px;direction:ltr;text-align:left;color:#8C8A9A;font-size:30px;font-weight:300;line-height:1.6}}
.body{{position:absolute;top:236px;right:84px;left:84px;display:flex;gap:30px}}
.side{{width:330px;flex:none;display:flex;flex-direction:column;gap:16px}}
.tile{{width:330px;height:330px;border-radius:22px;background:url(_tile.jpg) center/cover}}
.side h2{{margin:6px 0 0;font-family:'Baloo Bhaijaan 2',sans-serif;font-weight:800;font-size:34px}}
.side p{{margin:0;font-size:20px;line-height:1.75}}
.sw{{display:flex;gap:10px;margin-top:6px}} .sw span{{flex:1;height:54px;border-radius:12px;display:flex;align-items:flex-end;padding:6px 10px;font-size:14px;direction:ltr}}
.grid{{flex:1;display:grid;grid-template-columns:repeat(3,1fr);gap:16px 24px}}
.ph{{margin:0}} .img{{position:relative;width:100%;aspect-ratio:1/1;border-radius:14px;background-size:cover;background-position:center;box-shadow:0 10px 24px rgba(0,0,60,.14)}}
.num{{position:absolute;top:12px;right:12px;width:44px;height:44px;border-radius:50%;background:#FEDB00;display:flex;align-items:center;justify-content:center;font-family:'Baloo Bhaijaan 2',sans-serif;font-weight:800;font-size:24px}}
figcaption{{display:flex;justify-content:space-between;align-items:baseline;margin-top:10px}}
.ar{{font-family:'Baloo Bhaijaan 2',sans-serif;font-weight:800;font-size:28px}} .en{{direction:ltr;color:#8C8A9A;font-size:18px;font-weight:300}}
.note{{font-size:17px;color:#2B2B7A}}
.foot{{position:absolute;bottom:18px;right:84px;left:84px;display:flex;justify-content:space-between;font-size:18px;color:#8C8A9A}} .foot .en2{{direction:ltr}}
</style></head><body>
<div class="head"><h1>نمط <span class="hl">«المشكّل»</span> على أرض الواقع</h1>
<div class="sub">موكأبات واقعية: العلبة، الأكياس، الكوب، الكرت، والقرطاس</div>
<div class="en-head">Baja · Mushakkal pattern · mockups<br>six sections around the logo dot</div></div>
<div class="body">
<div class="side"><div class="tile" role="img" aria-label="وحدة نمط المشكّل"></div>
<h2>النمط المختار</h2>
<p>ستة أشكال من أقسام باجة: البذور، المكسرات، الفواكه المجففة، القهوة، الشاي، والحلويات. مرتبة في دائرة حول نقطة الشعار، وحولها أثر التقليب، كأنها مشكّل واحد.</p>
<div class="sw"><span style="background:#00006D;color:#fff">#00006D</span><span style="background:#FEDB00;color:#00006D">#FEDB00</span><span style="background:#fff;color:#00006D;border:1px solid #CFCABD">#FFFFFF</span></div>
</div>
<div class="grid">{cards}</div></div>
<div class="foot"><span>الصور موكأبات توضيحية للعرض فقط</span><span class="en2">Baja · Mushakkal · 2026</span></div>
</body></html>'''
open('sheet_real.html','w',encoding='utf-8').write(html)
