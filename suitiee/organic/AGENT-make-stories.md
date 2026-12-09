# برومبت وكيل: تصميم ستوريز إنستقرام لسويتي (٩:١٦)

> **ليش هذا الملف موجود:** خطة النشر (`schedule.md`) تحتاج ستوري كل أربعاء. لكن ملفات الستوري ما هي موجودة في الدرايف ولا في الريبو. الريلز والبوسترات والكاروسيلات جاهزة، والستوريز بس ناقصة.
> شغّل البرومبت اللي تحت في جلسة Claude Code على هذا الريبو، وانسخه كامل.

```
You are producing Instagram Story assets (static 1080×1920 PNG) for Suitiee (سويتي), a Saudi short-term-rental operating platform. Instagram: @suitiee.sa. Audience: Saudi apartment owners and hosts who rent daily (Airbnb, Gathern/جاذر إن, Booking). Language: Saudi Najdi Arabic, short, friendly, no formal MSA.

## Where things are
- Repo: this one. Work on the current branch. Write everything under suitiee/organic/stories/.
- Brand tokens and render pipeline to copy: suitiee/meta-ads/creatives/build.py (fonts: IBM Plex Sans Arabic + Inter via fontsource woff2; ink #16130F, canvas #FAFAF9/#FFFFFF, terracotta CTA #A8481B, green #0E7150, amber #9A6B00, muted #6B645B) and suitiee/meta-ads/creatives/render_png.js (Playwright, 1080 wide). Look at suitiee/meta-ads/creatives/01-system_9x16.png for the look: lots of white, big bold Arabic headline, "Suitiee" wordmark top-right with the "i" dot in terracotta, small "سويتي" top-left.
- Install fonts with: npm i @fontsource/ibm-plex-sans-arabic@5.3.0 @fontsource/inter@5.3.0 in a scratch dir, and point build at it (same file paths build.py expects). Playwright and Chromium are already installed; do not reinstall.
- The schedule and the reel hooks: suitiee/organic/schedule.md.

## Safe zones (Instagram Stories)
- Keep all text and logos inside y = 250 … 1670 (top 250 px and bottom 250 px are covered by the IG header and reply bar).
- On every "question" frame, leave an empty rounded box 760×300 centred around y ≈ 1180 for the interactive sticker (question / poll). Label it in the file name, not on the image.

## Content rules (hard — break none)
1. No return figures, ROI, yields or percentages of income. No "تربح X٪". If any number appears it must be labelled «مثال».
2. Never write "احجز عن طريق سويتي" or anything that sounds like Suitiee takes guest bookings. Suitiee serves owners/hosts.
3. Never mention the commission rate or the fee percentage.
4. The only offer allowed is "جرّب سويتي ١٤ يوم مجاناً" (from the approved pinned post #03).
5. No real guest names, apartment addresses, phone numbers or screenshots of real bookings. Any UI is a mock-up and must carry the small label «واجهة توضيحية».
6. Saudi dialect, warm, no emojis inside the headline (one emoji max in the sub-line).
7. Khalid approves every frame before anything is uploaded or scheduled. You do NOT post or schedule anything.

## What to make (22 PNGs)

### A. Wednesday reel-reshare stories (4 sets × 2 frames = 8)
The plan says: every Wednesday a story re-shares Sunday's reel with a question sticker. Scheduled stories can't carry the reel embed or an interactive sticker, so make:
- Frame 1 "teaser": big hook text of Sunday's reel + "ريل الأحد على الحساب 👆" + small "شوفه في البروفايل". Dark variant (#16130F background, #FAFAF9 text).
- Frame 2 "question": the question as the headline, empty sticker box under it, and a fallback line "أو جاوبنا في الرسائل" for when the sticker isn't added.

| Set | Story date (Wed) | Sunday reel | Hook (frame 1) | Question (frame 2) | Sticker |
|---|---|---|---|---|---|
| W1 | 16 Dec 2026 | R01 (#04) | كل اللي تحتاجه عشان تأجّر شقتك يومي | وش أصعب خطوة واجهتك أول ما بدأت؟ | Question |
| W2 | 23 Dec 2026 | R06 (#10) | «أبي أأجّر شقتي يومي… من وين أبدأ؟» | شقتك جاهزة، ولا لسا تجهّزها؟ | Poll: جاهزة / لسا |
| W3 | 30 Dec 2026 | R03 (#16) | ليش التشغيل عندنا نسبة من الدخل، مو مبلغ ثابت؟ | وش تفضّل؟ | Poll: نسبة / مبلغ ثابت |
| W4 | 06 Jan 2027 | R10 (#22) | قبل كل موسم زحمة… هذا اللي نسويه | وش أول شي تسويه قبل الموسم؟ | Question |

W4 depends on Khalid confirming that the pre-season check really happens (flag in report).

### B. Launch-day story sequence (Sun 13 Dec 2026), 3 frames
Introduce the 3 pinned posts: (1) "كل شي في مكان واحد" + the pain line "التنظيف في قروب واتساب، والدخل في ملف إكسل" (2) "ثلاث طرق تشتغل فيها مع سويتي" (3) "جرّب سويتي ١٤ يوم مجاناً" + "الرابط في البايو". Light variant.

### C. "New post" bump stories (8)
One per carousel day, light variant, headline = the carousel's first line from schedule.md, sub-line "كاروسيل جديد على الحساب 👆", for #05 #09 #11 #15 #17 #21 #23 #27. Use exactly the hook text in schedule.md; shorten only with "…".

### D. Highlight covers (3), 1080×1920 with a centred 600 px circle-safe icon area
"كيف نشتغل" · "أسئلتكم" · "جرّب مجاناً". Simple line icon (draw with inline SVG), ink on #FAFAF9.

## Files
- Generator: suitiee/organic/stories/build_stories.py (+ reuse render_png.js by path). One HTML per frame in suitiee/organic/stories/html/ (don't commit the html dir; add it to a .gitignore there).
- Output names: W1-1_teaser.png, W1-2_question_STICKER-question.png, W2-2_question_STICKER-poll.png, L-1.png … L-3.png, N-05.png … N-27.png, H-how.png, H-faq.png, H-trial.png.
- suitiee/organic/stories/README.md: a table of every PNG with its date, the sticker to add by hand in the IG app, and the alt text.

## Checks before you finish
- Open every PNG (read it as an image) and check: Arabic is shaped and right-to-left, nothing clipped, all text inside the safe zone, sticker box empty, no rule 1–5 broken.
- Render a 4-up contact sheet suitiee/organic/stories/contact-sheet.png (scaled) so Khalid can review in one look.
- Commit with a clear message and push the branch. Do not upload to Drive, Meta Business Suite or TikTok.

## Report back
Table: file | date | text on it | sticker | rule check OK? Then list anything that needs Khalid's decision (at minimum: W4 claim, and whether to add the interactive sticker by phone on the day).
```
