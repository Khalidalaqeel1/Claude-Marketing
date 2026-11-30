#!/usr/bin/env python3
"""Builds The Key (Suitiee's monthly investor letter) from the content below.

Outputs, next to this file:
  the-key.html   the page (Arabic + English, published as the artifact)
  email-ar.html  inline-styled body for the Arabic email
  email-en.html  inline-styled body for the English email

Blocks: ("p", html) ("h2", text) ("ul", [html]) ("ol", [html]) ("hr",)
        ("img", file, alt, caption, max_width_px) ("sign", html)
"""
from pathlib import Path

HERE = Path(__file__).parent

AR = {
    "lang": "ar", "dir": "rtl", "brand": "سويتي",
    "other": ("#en", "English"),
    "meta": "المفتاح · رسالة سويتي الشهرية للمستثمرين · العدد 1 · نوفمبر 2026",
    "title": "وش صار في سويتي في نوفمبر؟",
    "dek": "أربعة أدلّة استخدام، برنامج للوسطاء، وتأهّل لمعرض «سيف».",
    "fine": "هذه الرسالة للتعريف بمستجدات سويتي، ولا تتضمن معلومات مالية أو سرّية، ولا تُعد عرضًا أو دعوة للاستثمار. شركة سويتي مانجمنت · الرياض",
    "blocks": [
        ("p", "السلام عليكم،"),
        ("p", "هذي أول رسالة من «المفتاح». بأرسلها لكم مطلع كل شهر، وفيها ثلاثة أشياء: وش سوّينا، وش تعلّمنا، ووش ناوين عليه. ما فيها أرقام مالية ولا تفاصيل الجولة، هذي لها وقتها ومكانها. الهدف إنكم تعرفون وين وصلنا بدون ما تحتاجون تسألون."),
        ("p", "ولمن يعرفنا لأول مرة: سويتي منصة سعودية لتشغيل الوحدات المفروشة والإيجار قصير المدى. نجمع حجوزات الوحدة من Airbnb وBooking.com وغيرها في تقويم واحد، ونرتّب تنظيفها وصيانتها، ونعرض للمالك دخلها ومصاريفها في مكان واحد. ونشتغل اليوم مع مجموعة أوكتري · عالية هومز، وهوما، وقطون."),
        ("hr",),
        ("h2", "نوفمبر باختصار"),
        ("ul", [
            "أصدرنا النسخة 1.0 من أدلّة الاستخدام لأربعة أطراف: المضيف، شركة التنظيف، عامل النظافة، وفريقنا. كلها بالعربي والإنجليزي.",
            "اعتمدنا الهوية البصرية الجديدة، وطلع الملف التعريفي الجديد في 25 صفحة.",
            "بدأنا برنامج إحالة مع الوسطاء العقاريين: الوسيط يعرّفنا على المالك، وإحنا نشغّل.",
            "بدأنا نتواصل مع مطوّرين عقاريين لتشغيل وحداتهم اللي ما انباعت كشقق مفروشة، لين تنباع.",
            "تأهّل مشروع سويتي لمعرض ومسابقة «سيف 2026» في الرياض، من 24 إلى 26 نوفمبر.",
            "صوّرنا يومين، 24 و30 نوفمبر، وخطة النشر لشهر ديسمبر جاهزة.",
        ]),
        ("hr",),
        ("h2", "أهم شي هذا الشهر: الأدلّة"),
        ("p", "الخبر شكله بسيط: كم ملف PDF. لكنه عندي أهم شي سوّيناه في نوفمبر."),
        ("p", "تشغيل الشقة المفروشة فيه أربعة أطراف: المالك، وشركة التنظيف، وعامل النظافة، وفريقنا. كل واحد منهم يستخدم سويتي بطريقة غير الثاني، وقبل نوفمبر ما كان عندنا دليل مكتوب لأي واحد منهم. الحين صار عندنا، خطوة بخطوة وبالصور."),
        ("p", "المضيف يحتاج تقريبًا ربع ساعة: يفتح حسابه ويربط Airbnb وBooking.com وقاذرن. شركة التنظيف تحتاج عشرين دقيقة: تسجّل، تضيف عمّالها، وتبدأ تستقبل المهام. وعامل النظافة خمس دقائق: توصله رسالة فيها الوقت والوحدة ورابط، يفتحه من جواله، يصوّر قبل وبعد، ويضغط «إنهاء»."),
        ("img", "product-channels.jpg", "صفحة قنوات البيع في منصة سويتي", "صفحة «قنوات البيع» في سويتي، من دليل المضيف.", 600),
        ("p", "ليش يهمّكم؟ لأن كل وحدة جديدة وكل شركة تنظيف جديدة صارت تدخل بنفس الطريقة، بدون ما نشرح لكل واحد من الصفر."),
        ("hr",),
        ("h2", "وش سمعنا من المضيفين"),
        ("p", "قرأنا 1,188 رسالة من قروبات مضيفين سعوديين، من سبتمبر إلى نوفمبر. أربعة أشياء تتكرر:"),
        ("ol", [
            "<strong>الجوال بالليل.</strong> مضيف كتب إن ضيفه قال ما بيجي وما ألغى الحجز، ورجع الفجر يطلب رمز الدخول.",
            "<strong>«تسوى ولا ما تسوى؟»</strong> سؤال الشهور الهادية. الرقم اللي يطلع في المنصة غير اللي يبقى بعد الإيجار والعمولة والتنظيف.",
            "<strong>«لا تكنسل أي حجز».</strong> أكثر نصيحة تتكرر بينهم، والحجز المكرر بين المنصات هو اللي يجيب الكنسلة غالبًا.",
            "<strong>واللي يمشي صح.</strong> الضيف اللي يرجع، والتقييم اللي يذكر تفصيل بعينه.",
        ]),
        ("p", "حوّلنا هذا كله إلى «سلسلة المضيفين» على حساباتنا. وثلاثة من الأربعة لها شي مباشر في المنصة: تقويم واحد ينبّه عند التعارض، ومتابعة الضيوف، وتقرير دخل ومصروف لكل وحدة."),
        ("p", "وعلى مستوى السوق، رقمين من الهيئة العامة للإحصاء. مرافق الضيافة المرخّصة زادت 22.7% في الربع الأول 2026 عن نفس الفترة من السنة اللي قبلها. وإشغال الشقق المخدومة في الربع الثاني كان 46.5%، مقابل 50.2% قبل سنة. المعروض يزيد والإشغال ينزل، واللي يشغّل وحدته أحسن هو اللي يكسب."),
        ("hr",),
        ("h2", "ديسمبر"),
        ("img", "shoot-30nov.jpg", "لقطة من تصوير محتوى سويتي", "من يوم التصوير، 30 نوفمبر.", 300),
        ("ul", [
            "النشر المنتظم على إنستقرام وتيك توك يبدأ 1 ديسمبر.",
            "نختبر إرسال رسالة الدخول للضيف تلقائيًا مع الأقفال الذكية.",
            "نكمّل مع الوسطاء والمطوّرين، داخل الرياض وخارجها.",
        ]),
        ("hr",),
        ("h2", "طلب واحد"),
        ("p", "إذا تعرفون مالك عنده شقق مفروشة، أو مطوّر عنده وحدات ما انباعت، أو وسيط عقاري نشيط، عرّفوني عليه. ردّوا على هذي الرسالة أو راسلونا على info@suitiee.com، والباقي علينا."),
        ("p", "نشوفكم مطلع يناير."),
        ("sign", "خالد العقيل<br>سويتي · suitiee.com"),
    ],
}

EN = {
    "lang": "en", "dir": "ltr", "brand": "Suitiee",
    "other": ("#ar", "العربية"),
    "meta": "The Key · Suitiee’s monthly letter to investors · No. 1 · November 2026",
    "title": "What happened at Suitiee in November?",
    "dek": "Four user guides, a referral program for brokers, and a place at SAIF.",
    "fine": "This letter shares Suitiee’s news. It contains no financial or confidential information and is not an offer or invitation to invest. Suitiee Management Company · Riyadh",
    "blocks": [
        ("p", "Hello,"),
        ("p", "This is the first issue of The Key. I will send it at the start of every month with three things: what we did, what we learned, and what we plan next. It has no financials and no round details; those have their own time and place. The aim is that you know where we stand without having to ask."),
        ("p", "If we are new to you: Suitiee is a Saudi platform for running furnished and short-term rental units. We bring a unit’s bookings from Airbnb, Booking.com and other sites into one calendar, arrange its cleaning and maintenance, and show the owner its income and costs in one place. Today we work with Oaktree Group · Aliya Homes, HOMA and Qotoon."),
        ("hr",),
        ("h2", "November in brief"),
        ("ul", [
            "We released version 1.0 of our user guides for four groups: hosts, cleaning companies, cleaners and our own team. All of them in Arabic and English.",
            "We approved the new visual identity and published a new 25-page company profile.",
            "We started a referral program with property brokers: the broker introduces the owner, and we run the unit.",
            "We began talking to property developers about running their unsold units as furnished rentals until they sell.",
            "Suitiee’s project qualified for the SAIF 2026 fair and competition in Riyadh, 24 to 26 November.",
            "We filmed on two days, 24 and 30 November, and the December posting plan is ready.",
        ]),
        ("hr",),
        ("h2", "The most important thing this month: the guides"),
        ("p", "It looks like small news: a few PDF files. For me it is the most important thing we did in November."),
        ("p", "Running a furnished apartment involves four parties: the owner, the cleaning company, the cleaner and our team. Each of them uses Suitiee differently, and before November we had no written guide for any of them. Now we do, step by step, with pictures."),
        ("p", "A host needs about fifteen minutes: open an account and connect Airbnb, Booking.com and Gathern. A cleaning company needs twenty: sign up, add its cleaners and start receiving jobs. A cleaner needs five: a text arrives with the time, the unit and a link; they open it on their phone, take before and after photos, and press Finish."),
        ("img", "product-channels.jpg", "The Sales channels page in the Suitiee platform", "The Sales channels page in Suitiee, from the host guide.", 600),
        ("p", "Why does it matter to you? Because every new unit and every new cleaning company now comes in the same way, without us explaining it from zero each time."),
        ("hr",),
        ("h2", "What we heard from hosts"),
        ("p", "We read 1,188 messages from Saudi host groups, from September to November. Four things keep coming up:"),
        ("ol", [
            "<strong>The phone at night.</strong> One host wrote that a guest said he was not coming, did not cancel, and turned up at dawn asking for the door code.",
            "<strong>“Is it worth it?”</strong> The quiet-month question. The number the platform shows is not what is left after rent, commission and cleaning.",
            "<strong>“Never cancel a booking.”</strong> The advice they repeat most, and double bookings across platforms are what usually cause a cancellation.",
            "<strong>What goes right.</strong> The guest who comes back, and the review that names a specific detail.",
        ]),
        ("p", "We turned all of this into the Host Series on our social accounts. Three of the four have a direct answer in the platform: one calendar that warns on a conflict, guest follow-up, and an income and cost report for each unit."),
        ("p", "On the market, two figures from the General Authority for Statistics. Licensed hospitality facilities grew 22.7% in the first quarter of 2026, year on year. Occupancy of serviced apartments in the second quarter was 46.5%, against 50.2% a year earlier. Supply is rising and occupancy is falling, so the owner who runs a unit better is the one who wins."),
        ("hr",),
        ("h2", "December"),
        ("img", "shoot-30nov.jpg", "A frame from Suitiee’s content shoot", "From the shoot on 30 November.", 300),
        ("ul", [
            "Regular posting on Instagram and TikTok starts on 1 December.",
            "We are testing automatic check-in messages with smart locks.",
            "We continue with brokers and developers, in Riyadh and beyond.",
        ]),
        ("hr",),
        ("h2", "One request"),
        ("p", "If you know an owner with furnished apartments, a developer with unsold units, or an active property broker, introduce me. Reply to this message or write to info@suitiee.com, and we will take it from there."),
        ("p", "See you in early January."),
        ("sign", "Khalid Alaqeel<br>Suitiee · suitiee.com"),
    ],
}

LOGO = ('<svg viewBox="0 0 48 60" aria-hidden="true"><path d="M4 23a20 20 0 0 1 40 0v29a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4z" fill="#C2703D"/>'
        '<circle cx="24" cy="25" r="7" fill="#2B1D14"/><path d="M20.4 29h7.2l2.4 17H18z" fill="#2B1D14"/>'
        '<path d="m31.5 12 1.5 4 4 1.5-4 1.5-1.5 4-1.5-4-4-1.5 4-1.5z" fill="#E0A33D"/></svg>')

CSS = """
/* Layout: one plain reading column, like a letter. The only colour is the Suitiee mark and its link tone. */
:root{--page:#FFFFFF;--ink:#2B1D14;--muted:#7A6657;--line:#E7DED2;--link:#A85A30;
  --ar:"IBM Plex Sans Arabic","Thmanyah Sans",Tahoma,Arial,sans-serif;
  --en:"IBM Plex Sans","Helvetica Neue",Arial,sans-serif}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--page:#17110D;--ink:#F1E9DD;--muted:#B5A392;--line:#3A2C22;--link:#E0915F;color-scheme:dark}}
:root[data-theme="dark"]{--page:#17110D;--ink:#F1E9DD;--muted:#B5A392;--line:#3A2C22;--link:#E0915F;color-scheme:dark}
*{box-sizing:border-box}
body{background:var(--page);color:var(--ink);margin:0}
.letter{max-width:660px;margin-inline:auto;padding-block:36px 64px;
  padding-left:max(20px,env(safe-area-inset-left,0px));padding-right:max(20px,env(safe-area-inset-right,0px));
  font-size:18px;line-height:1.85}
.letter[lang="ar"]{font-family:var(--ar)}
.letter[lang="en"]{font-family:var(--en);line-height:1.7}
.top{display:flex;justify-content:space-between;align-items:center;gap:16px;margin-bottom:44px}
.brand{display:flex;align-items:center;gap:10px;font-weight:600;font-size:1.15rem}
.brand svg{width:24px;height:30px;flex:none}
.top a{color:var(--muted);font-size:.9rem}
.meta{color:var(--muted);font-size:.9rem;margin:0 0 10px}
h1{font-size:clamp(1.8rem,5.4vw,2.4rem);line-height:1.3;font-weight:600;margin:0 0 10px;text-wrap:balance}
.dek{color:var(--muted);font-size:1.12rem;margin:0}
h2{font-size:1.35rem;line-height:1.4;font-weight:600;margin:0 0 14px}
p{margin:0 0 18px}
ul,ol{margin:0 0 18px;padding-inline-start:1.3em}
li{margin-bottom:10px}
strong{font-weight:600}
hr{border:0;border-top:1px solid var(--line);margin:34px 0}
figure{margin:26px 0}
figure img{display:block;width:100%;height:auto;border:1px solid var(--line);border-radius:4px}
figcaption{color:var(--muted);font-size:.86rem;margin-top:8px}
.sign{margin-top:26px}
.fine{color:var(--muted);font-size:.8rem;line-height:1.6;margin:0}
a{color:var(--link)}
a:focus-visible{outline:2px solid var(--link);outline-offset:3px}
@media print{.top a{display:none}figure,li{break-inside:avoid}h2{break-after:avoid}}
"""


def page_blocks(c):
    out = []
    for b in c["blocks"]:
        k = b[0]
        if k == "p":
            out.append(f"<p>{b[1]}</p>")
        elif k == "h2":
            out.append(f"<h2>{b[1]}</h2>")
        elif k in ("ul", "ol"):
            out.append(f"<{k}>" + "".join(f"<li>{i}</li>" for i in b[1]) + f"</{k}>")
        elif k == "hr":
            out.append("<hr>")
        elif k == "img":
            out.append(f'<figure style="max-width:{b[4]}px"><img src="img/{b[1]}" alt="{b[2]}"><figcaption>{b[3]}</figcaption></figure>')
        elif k == "sign":
            out.append(f'<p class="sign">{b[1]}</p>')
    return "\n".join(out)


def page_main(c, hidden):
    href, label = c["other"]
    return f"""<main class="letter" id="issue-{c['lang']}" lang="{c['lang']}" dir="{c['dir']}"{' hidden' if hidden else ''}>
<div class="top"><span class="brand">{LOGO}{c['brand']}</span><a href="{href}">{label}</a></div>
<p class="meta">{c['meta']}</p>
<h1>{c['title']}</h1>
<p class="dek">{c['dek']}</p>
<hr>
{page_blocks(c)}
<hr>
<p class="fine">{c['fine']}</p>
</main>"""


def build_page():
    return f"""<title>The Key · Suitiee No. 1</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;600&family=IBM+Plex+Sans:wght@400;600&display=swap">
<style>{CSS}</style>
{page_main(AR, False)}
{page_main(EN, True)}
<script>
(function(){{
  var ar=document.getElementById('issue-ar'), en=document.getElementById('issue-en');
  function show(){{var e=(location.hash||'')==='#en'; en.hidden=!e; ar.hidden=e; document.documentElement.lang=e?'en':'ar'; window.scrollTo(0,0);}}
  window.addEventListener('hashchange',show); show();
}})();
</script>
"""


def build_email(c):
    """Inline-styled body. Images are referenced as cid:att0, cid:att1 in order of appearance."""
    font = "Tahoma, Arial, sans-serif" if c["lang"] == "ar" else "Arial, Helvetica, sans-serif"
    ink, muted, line = "#2B1D14", "#7A6657", "#E7DED2"
    P = f'margin:0 0 16px;font-size:16px;line-height:1.8;color:{ink}'
    out, n = [], 0
    out.append(f'<p style="margin:0 0 6px;font-size:13px;color:{muted}">{c["meta"]}</p>')
    out.append(f'<h1 style="margin:0 0 8px;font-size:26px;line-height:1.35;color:{ink}">{c["title"]}</h1>')
    out.append(f'<p style="margin:0 0 20px;font-size:17px;color:{muted}">{c["dek"]}</p>')
    HR = f'<hr style="border:0;border-top:1px solid {line};margin:26px 0">'
    out.append(HR)
    for b in c["blocks"]:
        k = b[0]
        if k == "p":
            out.append(f'<p style="{P}">{b[1]}</p>')
        elif k == "h2":
            out.append(f'<h2 style="margin:0 0 12px;font-size:20px;line-height:1.4;color:{ink}">{b[1]}</h2>')
        elif k in ("ul", "ol"):
            items = "".join(f'<li style="margin:0 0 8px;font-size:16px;line-height:1.8;color:{ink}">{i}</li>' for i in b[1])
            out.append(f'<{k} style="margin:0 0 16px;padding:0 22px">{items}</{k}>')
        elif k == "hr":
            out.append(HR)
        elif k == "img":
            out.append(f'<p style="margin:20px 0 6px"><img src="cid:att{n}" alt="{b[2]}" width="{min(b[4], 560)}" style="max-width:100%;height:auto;border:1px solid {line}"></p>'
                       f'<p style="margin:0 0 18px;font-size:13px;color:{muted}">{b[3]}</p>')
            n += 1
        elif k == "sign":
            out.append(f'<p style="{P};margin-top:22px">{b[1]}</p>')
    out.append(HR)
    out.append(f'<p style="margin:0;font-size:12px;line-height:1.6;color:{muted}">{c["fine"]}</p>')
    return f'<div dir="{c["dir"]}" lang="{c["lang"]}" style="max-width:600px;font-family:{font};text-align:{"right" if c["dir"] == "rtl" else "left"}">' + "".join(out) + "</div>"


if __name__ == "__main__":
    (HERE / "the-key.html").write_text(build_page(), encoding="utf-8")
    (HERE / "email-ar.html").write_text(build_email(AR), encoding="utf-8")
    (HERE / "email-en.html").write_text(build_email(EN), encoding="utf-8")
    print("built")
