#!/usr/bin/env python3
"""Builds The Key, Suitiee's monthly investor summary, from the content below.

  python3 build.py            writes the-key.html (Arabic + English page)
  node render.js              then renders the PDFs and the email image slices

The page is one responsive layout: narrow (email slices, phone) and A4 (PDF).
Every figure here is public: the company profile, the user guides, Suitiee's
own published content, and GASTAT market statistics. No financials.
"""
from pathlib import Path

HERE = Path(__file__).parent

AR = dict(
    lang="ar", dir="rtl", brand="سويتي", other=("#en", "English"),
    mast="المفتاح", mast_sub="ملخص المستثمرين الشهري", pill="العدد 1 · نوفمبر 2026",
    h1="نوفمبر بالأرقام", dek="ملخص تنفيذي: المنتج، السوق، والقادم.",
    kpi_title="الشهر في ستة أرقام",
    kpis=[("8", "أدلّة استخدام", "4 فئات × لغتان"),
          ("1,188", "رسالة مضيفين حلّلناها", "سبتمبر – نوفمبر"),
          ("3", "أيام في معرض «سيف 2026»", "<span class='ltr'>24–26</span> نوفمبر · الرياض"),
          ("5", "مقاطع جاهزة لديسمبر", "من يومي تصوير"),
          ("25", "صفحة في الملف التعريفي", "مع الهوية المعتمدة"),
          ("2", "مسارات نمو جديدة", "الوسطاء والمطوّرون")],
    tl_title="نوفمبر على خط واحد", tl_month="نوفمبر 2026",
    timeline=[("11", "اعتماد الهوية البصرية"), ("11", "اتفاقية إحالة الوسطاء"),
              ("12", "التأهّل لمعرض «سيف 2026»"), ("24–26", "معرض «سيف 2026»"),
              ("24 · 30", "يوما التصوير"), ("26", "أدلّة الاستخدام 1.0"),
              ("27", "الملف التعريفي الجديد")],
    prod_title="المنتج: دقائق للبدء", prod_sub="من أدلّة الاستخدام 1.0 · بالعربية والإنجليزية",
    unit="دقيقة",
    bars=[("عامل النظافة", 5), ("المضيف", 15), ("شركة التنظيف", 20), ("فريق سويتي", 30)],
    cycle_title="دورة التشغيل",
    cycle=["حجز", "تقويم", "ضيف", "تنظيف", "توثيق", "تقرير"],
    glance_title="سويتي في خمسة أرقام",
    glance=[("5", "خدمات في منصة واحدة"), ("4", "نماذج عمل"), ("3", "شركاء تشغيل"),
            ("2", "ربط مباشر: Airbnb و Booking.com"), ("14", "يوم تجربة مجانية")],
    partners="أوكتري · عالية هومز  |  هوما  |  قطون",
    mkt_title="السوق",
    mkt_tiles=[("+22.7%", "مرافق ضيافة مرخّصة", "الربع الأول 2026، مقارنة بالعام السابق"),
               ("197", "ريال · متوسط السعر اليومي للشقق المخدومة", "الربع الثاني 2026 <span class='ltr'>(−2.1%)</span>")],
    chart_title="نسبة الإشغال · الربع الثاني", y1="2025", y2="2026",
    groups=[("الفنادق", 53.2, 51.0), ("الشقق المخدومة", 50.2, 46.5)],
    mkt_take="المعروض يزيد والإشغال ينزل. الفرق صار في التشغيل.",
    mkt_src="المصدر: الهيئة العامة للإحصاء. أرقام الربع الثاني نقلًا عن «أرقام».",
    host_title="صوت المضيف", host_stat=("1,188", "رسالة من قروبات المضيفين · 3 أشهر"),
    hosts=[("الجوال بالليل", "رمز الدخول والقفل بعد منتصف الليل"),
           ("«تسوى ولا ما تسوى؟»", "كم يبقى بعد الإيجار والعمولة"),
           ("«لا تكنسل أي حجز»", "الحجز المكرر بين المنصات"),
           ("اللي يمشي صح", "الضيف اللي يرجع")],
    meter="3 من 4 لها حل مباشر في المنصة",
    dec_title="ديسمبر",
    dec=[("نشر منتظم على إنستقرام وتيك توك", "يبدأ 1 ديسمبر", "go"),
         ("رسالة الدخول التلقائية مع الأقفال الذكية", "قيد الاختبار", "wip"),
         ("الوسطاء والمطوّرون، داخل الرياض وخارجها", "مستمر", "on")],
    ask_label="طلب واحد", ask="عرّفونا على مالك، أو مطوّر، أو وسيط عقاري.",
    sign="خالد العقيل",
    fine="للتعريف بمستجدات سويتي. لا يتضمن معلومات مالية أو سرّية، ولا يُعد عرضًا أو دعوة للاستثمار. شركة سويتي مانجمنت · الرياض",
)

EN = dict(
    lang="en", dir="ltr", brand="Suitiee", other=("#ar", "العربية"),
    mast="The Key", mast_sub="Monthly investor summary", pill="No. 1 · November 2026",
    h1="November in numbers", dek="Executive summary: product, market, and what is next.",
    kpi_title="The month in six numbers",
    kpis=[("8", "user guides", "4 audiences × 2 languages"),
          ("1,188", "host messages analysed", "September – November"),
          ("3", "days at SAIF 2026", "24–26 November · Riyadh"),
          ("5", "reels ready for December", "from two shoot days"),
          ("25", "pages in the new profile", "with the approved identity"),
          ("2", "new growth tracks", "brokers and developers")],
    tl_title="November on one line", tl_month="November 2026",
    timeline=[("11", "Visual identity approved"), ("11", "Broker referral agreement"),
              ("12", "Qualified for SAIF 2026"), ("24–26", "SAIF 2026 fair"),
              ("24 · 30", "Two shoot days"), ("26", "User guides 1.0"),
              ("27", "New company profile")],
    prod_title="Product: minutes to start", prod_sub="From the 1.0 user guides · Arabic and English",
    unit="min",
    bars=[("Cleaner", 5), ("Host", 15), ("Cleaning company", 20), ("Suitiee team", 30)],
    cycle_title="The operating cycle",
    cycle=["Booking", "Calendar", "Guest", "Cleaning", "Proof", "Report"],
    glance_title="Suitiee in five numbers",
    glance=[("5", "services on one platform"), ("4", "ways to work with us"), ("3", "operating partners"),
            ("2", "direct links: Airbnb and Booking.com"), ("14", "day free trial")],
    partners="Oaktree · Aliya Homes  |  HOMA  |  Qotoon",
    mkt_title="The market",
    mkt_tiles=[("+22.7%", "licensed hospitality facilities", "Q1 2026, year on year"),
               ("197", "SAR · average daily rate, serviced apartments", "Q2 2026 (−2.1%)")],
    chart_title="Occupancy rate · second quarter", y1="2025", y2="2026",
    groups=[("Hotels", 53.2, 51.0), ("Serviced apartments", 50.2, 46.5)],
    mkt_take="Supply is rising and occupancy is falling. Operations now make the difference.",
    mkt_src="Source: General Authority for Statistics. Q2 figures as reported by Argaam.",
    host_title="The host’s voice", host_stat=("1,188", "messages from host groups · 3 months"),
    hosts=[("The phone at night", "door codes and locks after midnight"),
           ("“Is it worth it?”", "what is left after rent and commission"),
           ("“Never cancel a booking”", "double bookings across platforms"),
           ("What goes right", "the guest who comes back")],
    meter="3 of 4 have a direct answer in the platform",
    dec_title="December",
    dec=[("Regular posting on Instagram and TikTok", "Starts 1 December", "go"),
         ("Automatic check-in messages with smart locks", "In testing", "wip"),
         ("Brokers and developers, in Riyadh and beyond", "Ongoing", "on")],
    ask_label="One request", ask="Introduce us to an owner, a developer or a property broker.",
    sign="Khalid Alaqeel",
    fine="Shares Suitiee’s news. Contains no financial or confidential information and is not an offer or invitation to invest. Suitiee Management Company · Riyadh",
)

ACTIVE_DAYS = {11, 12, 24, 25, 26, 27, 30}

LOGO = ('<svg viewBox="0 0 48 60" aria-hidden="true"><path d="M4 23a20 20 0 0 1 40 0v29a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4z" fill="#C2703D"/>'
        '<circle cx="24" cy="25" r="7" fill="#2B1D14"/><path d="M20.4 29h7.2l2.4 17H18z" fill="#2B1D14"/>'
        '<path d="m31.5 12 1.5 4 4 1.5-4 1.5-1.5 4-1.5-4-4-1.5 4-1.5z" fill="#E0A33D"/></svg>')


def lattice(stroke, op):
    """Mashrabiya-style lattice tile used behind bands and pages.

    Drawn as a small PNG rather than inline SVG: a vector tile is repeated
    thousands of times in the PDF and makes the file many megabytes.
    """
    import base64, io
    from PIL import Image, ImageDraw
    S, k = 44, 8                      # tile size in CSS px, supersampling factor
    n = S * k
    r, g, bl = (int(stroke[i:i + 2], 16) for i in (1, 3, 5))
    col = (r, g, bl, round(255 * float(op)))
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    w = round(1.2 * k)
    for cx, cy in ((22, 22), (0, 0), (44, 0), (0, 44), (44, 44)):
        d.ellipse([(cx - 13) * k, (cy - 13) * k, (cx + 13) * k, (cy + 13) * k], outline=col, width=w)
    d.line([(22 * k, 15 * k), (29 * k, 22 * k), (22 * k, 29 * k), (15 * k, 22 * k), (22 * k, 15 * k)], fill=col, width=w, joint="curve")
    im = im.resize((S * 2, S * 2), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return 'url("data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode() + '")'


def frieze(fill):
    f = fill.replace("#", "%23")
    return ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='44' height='22' viewBox='0 0 44 22'%3E"
            f"%3Cpath d='M0 22 11 3l11 19zM22 22 33 3l11 19z' fill='{f}'/%3E"
            "%3Cpath d='M6 22l5-9 5 9zM28 22l5-9 5 9z' fill='%232B1D14'/%3E%3C/svg%3E\")")


CSS = """
/* Layout: an executive summary in stacked bands. Espresso bands carry the hero numbers,
   sand pages carry the charts, and the mashrabiya lattice sits quietly behind both. */
:root{
  --page:#FAF7F0; --card:#FFFFFF; --ink:#2B1D14; --muted:#6F5848; --line:#E2D6C4;
  --accent:#A85A30; --s1:#C2703D; --s2:#2A78B5; --track:#EDE3D3; --palm:#3E6B4F;
  --band:#2B1D14; --band-ink:#FAF7F0; --band-sub:#E3B08C; --band-line:#4A3426; --saffron:#E0A33D;
  --ar-display:"Thmanyah Sans","Alexandria","IBM Plex Sans Arabic",sans-serif;
  --ar-body:"Thmanyah Sans","IBM Plex Sans Arabic","Alexandria",sans-serif;
  --en-display:"Playfair Display",Georgia,serif; --en-body:"IBM Plex Sans",Arial,sans-serif;
  --num:"Playfair Display",Georgia,serif;
  --lat-page:LATPAGE; --lat-band:LATBAND;
}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){
  --page:#1A120C; --card:#241810; --ink:#F3EBDD; --muted:#B9A593; --line:#3D2C20;
  --accent:#E0915F; --s1:#D9824A; --s2:#4B9AD6; --track:#33251B; --palm:#7FB493; color-scheme:dark}}
:root[data-theme="dark"]{
  --page:#1A120C; --card:#241810; --ink:#F3EBDD; --muted:#B9A593; --line:#3D2C20;
  --accent:#E0915F; --s1:#D9824A; --s2:#4B9AD6; --track:#33251B; --palm:#7FB493; color-scheme:dark}
*{box-sizing:border-box}
body{background:var(--page);color:var(--ink);margin:0}
h1,h2,h3,p,ul,ol,figure{margin:0} ul,ol{padding:0;list-style:none}
.doc{max-width:794px;margin-inline:auto;font-size:16px;line-height:1.6;background:var(--page)}
.doc[lang="ar"]{font-family:var(--ar-body)} .doc[lang="en"]{font-family:var(--en-body)}
.doc[lang="ar"] :is(h1,h2,.disp){font-family:var(--ar-display);font-weight:800;line-height:1.3}
.doc[lang="en"] :is(h1,h2,.disp){font-family:var(--en-display);font-weight:800;line-height:1.15}
.n{font-family:var(--num);font-weight:800;line-height:1;direction:ltr;unicode-bidi:isolate;font-variant-numeric:lining-nums}
.ltr{direction:ltr;unicode-bidi:isolate}
.sec{padding-block:26px;padding-left:max(20px,env(safe-area-inset-left,0px));padding-right:max(20px,env(safe-area-inset-right,0px));
  background-color:var(--page);background-image:var(--lat-page);background-size:44px 44px}
.band{background-color:var(--band);background-image:var(--lat-band);background-size:44px 44px;color:var(--band-ink)}
.frieze{height:22px;background:var(--band) FRZ repeat-x;background-size:44px 22px}
h2{font-size:1.5rem;margin-bottom:16px;display:flex;align-items:center;gap:10px}
h2::before{content:"";width:10px;height:22px;border-radius:10px 10px 2px 2px;background:var(--s1);flex:none}
.band h2::before{background:var(--saffron)}
.sub{color:var(--muted);font-size:.86rem;margin:-10px 0 16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:18px}

/* header */
.head{padding-block:22px 30px}
.top{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:26px}
.brand{display:flex;align-items:center;gap:10px;font-weight:600;font-size:1.2rem}
.brand svg{width:26px;height:32px;flex:none}
.top a{color:var(--band-sub);font-size:.84rem;text-decoration:none;border:1px solid var(--band-line);border-radius:999px;padding:.2em .9em}
.mast{font-size:3.6rem;color:var(--saffron);line-height:1.1}
.doc[lang="ar"] .mast{font-weight:900}
.mast-sub{color:var(--band-sub);font-size:.95rem;margin-bottom:14px}
.pill{display:inline-block;background:var(--s1);color:#fff;border-radius:999px;padding:.25em 1em;font-weight:600;font-size:.86rem}
.head h1{font-size:2.2rem;margin-top:18px}
.dek{color:var(--band-sub);font-size:1.02rem;margin-top:4px}

/* KPI tiles */
.kpis{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.kpi{background:var(--card);border:1px solid var(--line);border-top:4px solid var(--s1);border-radius:8px;padding:14px 14px 12px;min-width:0}
.kpi .n{font-size:2.9rem;display:block;color:var(--ink)}
.kpi b{display:block;font-weight:600;margin-top:8px;line-height:1.35}
.kpi span.s{display:block;color:var(--muted);font-size:.8rem;margin-top:2px}

/* month strip + timeline */
.strip{display:grid;grid-template-columns:repeat(30,minmax(0,1fr));gap:2px;direction:ltr;margin-bottom:6px}
.strip i{height:22px;border-radius:3px;background:var(--track)}
.strip i.on{background:var(--s1)}
.strip-ax{display:flex;justify-content:space-between;direction:ltr;color:var(--muted);font-size:.74rem;margin-bottom:14px}
.tl{display:grid;grid-template-columns:1fr;gap:0}
.tl li{display:grid;grid-template-columns:5.2em minmax(0,1fr);gap:10px;align-items:baseline;padding-block:8px;border-bottom:1px solid var(--line)}
.tl .n{font-size:1.3rem;color:var(--accent);text-align:start;direction:ltr;unicode-bidi:isolate}
.doc[dir="rtl"] .tl .n{text-align:right}

/* bars */
.bars{display:grid;gap:12px}
.bar{display:grid;grid-template-columns:7.4em minmax(0,1fr);gap:10px;align-items:center}
.bar .lab{font-weight:600;font-size:.92rem;line-height:1.25}
.bar .trk{display:flex;align-items:center;gap:8px;min-width:0}
.bar .fill{height:18px;background:var(--s1);border-radius:0 4px 4px 0;flex:none}
.doc[dir="rtl"] .bar .fill{border-radius:4px 0 0 4px}
.bar .val{font-size:.9rem;white-space:nowrap}
.bar .val .n{font-size:1.25rem}
.cycle-t{font-weight:600;margin:20px 0 10px;font-size:.92rem;color:var(--muted)}
.cycle{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.cycle li{display:flex;align-items:center;gap:8px;background:var(--page);border:1px solid var(--line);border-radius:999px;padding:6px 10px;font-weight:600;font-size:.9rem;min-width:0}
.cycle .n{width:24px;height:24px;border-radius:50%;background:var(--ink);color:var(--page);display:grid;place-items:center;font-size:.86rem;flex:none}

/* glance band */
.glance{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px 14px}
.glance li{min-width:0}
.glance .n{font-size:3.2rem;color:var(--saffron);display:block}
.glance span{display:block;color:var(--band-ink);font-size:.9rem;margin-top:6px;line-height:1.4}
.glance li:last-child{grid-column:1/-1}
.partners{margin-top:20px;padding-top:14px;border-top:1px solid var(--band-line);color:var(--band-sub);font-size:.9rem;font-weight:600;white-space:pre-wrap}

/* market */
.mkt{display:grid;grid-template-columns:1fr;gap:12px}
.stat{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px}
.stat .n{font-size:3rem;display:block;color:var(--ink)}
.stat b{display:block;font-weight:600;margin-top:8px;line-height:1.35}
.stat span{display:block;color:var(--muted);font-size:.8rem;margin-top:2px}
.chart h3{font-size:.95rem;font-weight:600;margin-bottom:6px}
.legend{display:flex;gap:16px;font-size:.82rem;color:var(--muted);margin-bottom:12px}
.legend i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-inline-end:6px}
.plot{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;align-items:end;border-bottom:1.5px solid var(--ink);height:176px;padding-inline:6px}
.grp{display:flex;justify-content:center;align-items:flex-end;gap:2px;height:100%}
.col{display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%;width:44%;max-width:64px}
.col .v{font-size:.84rem;font-weight:600;margin-bottom:4px;direction:ltr}
.col i{display:block;width:100%;border-radius:4px 4px 0 0}
.xlab{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;text-align:center;font-weight:600;font-size:.88rem;margin-top:8px;padding-inline:6px}
.take{margin-top:14px;font-weight:600;font-size:1.02rem}
.src{color:var(--muted);font-size:.74rem;margin-top:6px}

/* hosts */
.hstat{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin-bottom:12px}
.hstat .n{font-size:2.8rem;color:var(--accent)}
.hstat span{color:var(--muted);font-size:.9rem}
.hosts{display:grid;grid-template-columns:1fr;gap:8px}
.hosts li{display:grid;grid-template-columns:auto minmax(0,1fr);gap:2px 12px;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px 14px}
.hosts .n{grid-row:span 2;font-size:1.5rem;color:var(--s1);align-self:center}
.hosts b{font-weight:600}
.hosts span{color:var(--muted);font-size:.84rem}
.meter{display:flex;align-items:center;gap:12px;margin-top:14px;font-weight:600;font-size:.94rem}
.dots{display:flex;gap:5px;direction:ltr}
.dots i{width:16px;height:16px;border-radius:50%;border:2px solid var(--s1)}
.dots i.f{background:var(--s1)}

/* december + close */
.dec li{display:flex;justify-content:space-between;align-items:center;gap:12px;padding-block:11px;border-bottom:1px solid var(--band-line);flex-wrap:wrap}
.dec li span:first-child{flex:1 1 220px;min-width:0;font-weight:600}
.chip{font-size:.78rem;font-weight:600;border-radius:999px;padding:.2em .9em;white-space:nowrap;border:1.5px solid var(--band-sub);color:var(--band-sub)}
.chip.go{background:var(--saffron);border-color:var(--saffron);color:#2B1D14}
.ask{margin-top:22px;background:var(--saffron);color:#2B1D14;border-radius:10px;padding:16px 18px}
.ask small{display:block;font-weight:600;font-size:.8rem;opacity:.8}
.ask p{font-size:1.2rem}
.close{display:flex;justify-content:space-between;gap:10px 20px;flex-wrap:wrap;margin-top:18px;font-weight:600}
.close .c{color:var(--saffron);font-family:var(--en-body);user-select:all}
.fine{margin-top:14px;padding-top:12px;border-top:1px solid var(--band-line);font-size:.72rem;color:#B9A593;line-height:1.6}

@media (min-width:700px){
  .sec{padding:24px 44px}
  .head{padding-block:26px 30px}
  .head-grid{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:end;gap:30px}
  .mast{font-size:4.4rem}
  .head h1{font-size:2.4rem;margin-top:0}
  .kpis{grid-template-columns:repeat(3,minmax(0,1fr))}
  .kpi .n{font-size:2.7rem}
  .two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;align-items:start}
  .tl{grid-template-columns:repeat(2,minmax(0,1fr));gap:0 28px}
  .cycle{grid-template-columns:repeat(6,minmax(0,1fr))}
  .cycle li{flex-direction:column;border-radius:10px;padding:8px 4px;text-align:center;gap:4px;font-size:.84rem}
  .glance{grid-template-columns:repeat(5,minmax(0,1fr))}
  .glance li:last-child{grid-column:auto}
  .mkt{grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:16px;align-items:stretch}
  .mkt .stats{display:grid;gap:12px}
  .hosts{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media (max-width:699px){.mkt .stats{display:grid;gap:12px}}
@media print{
  body,.sec,.band,.frieze,.kpi,.card,.stat,.pill,.chip,.ask,.strip i,.col i,.bar .fill,.dots i,.cycle .n,h2::before{-webkit-print-color-adjust:exact;print-color-adjust:exact}
  .top a{display:none}
}
"""


def html_doc(c, hidden):
    T = c
    kp = "".join(f'<li class="kpi"><span class="n">{n}</span><b>{l}</b><span class="s">{s}</span></li>' for n, l, s in T["kpis"])
    strip = "".join(f'<i class="{"on" if d in ACTIVE_DAYS else ""}" title="{d}"></i>' for d in range(1, 31))
    tl = "".join(f'<li><span class="n">{d}</span><span>{t}</span></li>' for d, t in T["timeline"])
    mx = max(v for _, v in T["bars"])
    bars = "".join(
        f'<div class="bar" title="{l}: {v} {T["unit"]}"><span class="lab">{l}</span><span class="trk">'
        f'<span class="fill" style="width:{v / mx * 78:.1f}%"></span><span class="val"><span class="n">{v}</span> {T["unit"]}</span></span></div>'
        for l, v in T["bars"])
    cyc = "".join(f'<li><span class="n">{i}</span>{t}</li>' for i, t in enumerate(T["cycle"], 1))
    gl = "".join(f'<li><span class="n">{n}</span><span>{l}</span></li>' for n, l in T["glance"])
    st = "".join(f'<div class="stat"><span class="n">{n}</span><b>{l}</b><span>{s}</span></div>' for n, l, s in T["mkt_tiles"])
    H = 150.0  # plot height in px for 60%
    grp = "".join(
        f'<div class="grp"><div class="col" title="{g} {T["y1"]}: {a}%"><span class="v">{a}%</span><i style="height:{a / 60 * H:.0f}px;background:var(--s2)"></i></div>'
        f'<div class="col" title="{g} {T["y2"]}: {b}%"><span class="v">{b}%</span><i style="height:{b / 60 * H:.0f}px;background:var(--s1)"></i></div></div>'
        for g, a, b in T["groups"])
    xl = "".join(f"<span>{g}</span>" for g, _, _ in T["groups"])
    hs = "".join(f'<li><span class="n">{i}</span><b>{t}</b><span>{s}</span></li>' for i, (t, s) in enumerate(T["hosts"], 1))
    dc = "".join(f'<li><span>{t}</span><span class="chip {k}">{s}</span></li>' for t, s, k in T["dec"])
    href, label = T["other"]
    L = T["lang"]
    return f"""<main class="doc" id="issue-{L}" lang="{L}" dir="{T['dir']}"{' hidden' if hidden else ''}>
<header class="sec band head" data-slice="1">
  <div class="top"><span class="brand">{LOGO}{T['brand']}</span><a href="{href}">{label}</a></div>
  <div class="head-grid">
    <div><div class="disp mast">{T['mast']}</div><div class="mast-sub">{T['mast_sub']}</div><span class="pill">{T['pill']}</span></div>
    <div><h1>{T['h1']}</h1><p class="dek">{T['dek']}</p></div>
  </div>
</header>
<div class="frieze" aria-hidden="true" data-slice="1b"></div>
<section class="sec" data-slice="2"><h2>{T['kpi_title']}</h2><ul class="kpis">{kp}</ul></section>
<div class="two-wrap sec" data-slice="3"><div class="two">
  <div><h2>{T['tl_title']}</h2><div class="strip" role="img" aria-label="{T['tl_month']}">{strip}</div>
    <div class="strip-ax"><span>1</span><span>{T['tl_month']}</span><span>30</span></div><ul class="tl" style="grid-template-columns:1fr">{tl}</ul></div>
  <div class="card" style="margin-top:0"><h2>{T['prod_title']}</h2><p class="sub">{T['prod_sub']}</p><div class="bars">{bars}</div>
    <p class="cycle-t">{T['cycle_title']}</p><ol class="cycle" style="grid-template-columns:repeat(3,minmax(0,1fr))">{cyc}</ol></div>
</div></div>
<section class="sec band p2" data-slice="4"><h2>{T['glance_title']}</h2><ul class="glance">{gl}</ul><p class="partners">{T['partners']}</p></section>
<section class="sec" data-slice="5"><h2>{T['mkt_title']}</h2><div class="mkt">
  <div class="stats">{st}</div>
  <div class="card chart"><h3>{T['chart_title']}</h3>
    <div class="legend"><span><i style="background:var(--s2)"></i>{T['y1']}</span><span><i style="background:var(--s1)"></i>{T['y2']}</span></div>
    <div class="plot">{grp}</div><div class="xlab">{xl}</div></div>
  </div><p class="take">{T['mkt_take']}</p><p class="src">{T['mkt_src']}</p></section>
<section class="sec" data-slice="6" style="padding-top:6px"><h2>{T['host_title']}</h2>
  <div class="hstat"><span class="n">{T['host_stat'][0]}</span><span>{T['host_stat'][1]}</span></div>
  <ol class="hosts">{hs}</ol>
  <div class="meter"><span class="dots" aria-hidden="true"><i class="f"></i><i class="f"></i><i class="f"></i><i></i></span><span>{T['meter']}</span></div></section>
<div class="frieze" aria-hidden="true" data-slice="7a" style="transform:scaleY(-1)"></div>
<footer class="sec band" data-slice="7"><h2>{T['dec_title']}</h2><ul class="dec">{dc}</ul>
  <div class="ask"><small>{T['ask_label']}</small><p class="disp">{T['ask']}</p></div>
  <div class="close"><span>{T['sign']} · {T['brand']}</span><span class="c">info@suitiee.com · suitiee.com</span></div>
  <p class="fine">{T['fine']}</p></footer>
</main>"""


def build_page():
    css = (CSS.replace("LATPAGE", lattice("#C2703D", "0.09")).replace("LATBAND", lattice("#E0A33D", "0.10"))
           .replace("FRZ", frieze("#E0A33D")))
    return f"""<title>The Key · Suitiee No. 1</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alexandria:wght@600;800;900&family=IBM+Plex+Sans+Arabic:wght@400;600&family=IBM+Plex+Sans:wght@400;600&family=Playfair+Display:wght@800&display=swap">
<style>{css}</style>
{html_doc(AR, False)}
{html_doc(EN, True)}
<script>
(function(){{
  var ar=document.getElementById('issue-ar'), en=document.getElementById('issue-en');
  function show(){{var e=(location.hash||'')==='#en'; en.hidden=!e; ar.hidden=e; document.documentElement.lang=e?'en':'ar'; window.scrollTo(0,0);}}
  window.addEventListener('hashchange',show); show();
}})();
</script>
"""


if __name__ == "__main__":
    (HERE / "the-key.html").write_text(build_page(), encoding="utf-8")
    print("built the-key.html")
