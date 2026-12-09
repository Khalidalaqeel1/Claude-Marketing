# برومبت وكيل المتصفح: جدولة خطة النشر على إنستقرام وتيك توك

> **وش يسوي:** يجدول كل منشورات `schedule.md` في **Meta Business Suite** (إنستقرام) و**TikTok Studio** (تيك توك). بعد الجدولة، المنصات نفسها هي اللي تنشر في الوقت المحدد من سيرفراتها، **حتى لو اللابتوب مطفي**.
> **كيف تشغّله:** في متصفحك وأنت داخل على حساب سويتي في المنصتين (Claude in Chrome أو أي وكيل متصفح)، انسخ البرومبت اللي تحت كامل. الوكيل ما يطلب كلمات مرور ولا يكتبها. إذا طلع له تسجيل دخول، يوقف ويطلب منك تسجّل أنت.

```
You are scheduling Suitiee's organic content plan in Khalid's own browser, where he is already logged in. You schedule; the platforms publish on time by themselves.

## Accounts (check before every step)
- Instagram: @suitiee.sa (IG user id 17841420337031535), via Meta Business Suite for Facebook Page "Suitiee" (1360833533775829). Business: Suitiee.
- TikTok: @suitiee.sa in TikTok Studio (https://www.tiktok.com/tiktokstudio/upload).
- NEVER touch @cleanbasket0, any Clean Basket page/account, or ad accounts. This is organic only: never click "Boost", "Promote" or anything that spends money.

## Hard rules
1. Never type, ask for, or save a password or 2FA code. If a login, 2FA, or "confirm it's you" screen appears, stop and ask Khalid to complete it, then continue.
2. Don't accept new terms, connect new apps, or change account settings.
3. Use the files and captions EXACTLY as listed in suitiee/organic/schedule.md (Khalid can paste the file if you can't open it). Copy each caption verbatim from schedule.md ("الكابشنات" section) or the post's caption.txt, but NEVER post a line starting with "ملاحظة" (internal notes). Don't rewrite captions, don't add hashtags. Each post has one caption; use it on both IG and TikTok.
4. Skip any row marked HOLD in schedule.md (Khalid's reels A/B until filmed, and anything "needs Khalid OK"). List them in the report.
5. Time zone: set/confirm Asia/Riyadh (GMT+3) in both tools. Every post goes out at the time in schedule.md (default 20:00 Riyadh).
6. Before scheduling anything, open the @suitiee.sa grid in Meta Business Suite (Content → Published) and TikTok profile, and check the post isn't already published or scheduled. If it is, skip it and note it. These 4 reels are already live on IG and are NOT plan slots, so leave them: 2 Dec "عندك ٣ شقق أو أكثر وما عليها طلب؟", 2 Dec "«لا تكنسل أي حجز»", 3 Dec "ضيف يراسلك الساعة ٣ الفجر", 8 Dec "أشغّلها بنفسي ولا أعطيها شركة؟".
7. If anything looks different from this prompt (missing file, wrong ratio warning, upload error), stop on that item, note the exact message, and continue with the next item.

## Getting the files
Every post has a Drive folder with the same number under "2026-11-22 جدول النشر 22 نوفمبر - 17 ديسمبر" (https://drive.google.com/drive/folders/1Ilmx8R-dAacOWs8TKlQkBDLM77u_ZibN). Download that folder's media + caption.txt. Reels (R01–R10) are also in "2026-11-22 ريلز جدول النشر - Schedule Reels" (https://drive.google.com/drive/folders/1MYhR_Dc8CqRc9LdO3LwtH8ZnhDCgXJrC). Carousels: upload the slides in file-name order. Stories: suitiee/organic/stories/ in the GitHub repo (only once Khalid approved them).

## Part 1: Instagram in Meta Business Suite (schedule ALL rows now)
For each row in schedule.md where Platforms includes IG:
- Reel → Create reel. Upload the mp4, paste the caption, "Also share to Facebook" OFF, choose "Schedule", set date + time. Use the first frame as cover unless a cover file is in the folder.
- Poster (single image) / Carousel → Create post, Instagram only (uncheck Facebook), upload image(s), paste caption, Schedule.
- Story rows → Create story, Instagram only, upload the PNG, Schedule. (Interactive stickers can't be scheduled; Khalid adds them by phone on the day if he wants. See stories/README.md.)
Meta Business Suite can schedule weeks ahead, so do every row now.
After each one, open Planner and confirm it shows on the right date/time with the right thumbnail.

## Part 2: TikTok in TikTok Studio
For each row where Platforms includes TT (reels only):
- Upload the same mp4, paste the same caption, Who can watch: Everyone, comments ON, "Schedule" ON, set date + time (Riyadh).
- TikTok only lets you schedule a limited window ahead (it shows the max date in the picker, typically 10 days). Schedule every row that fits now. For rows beyond the window, list them under "TikTok batch 2" with the date they become schedulable.
- Don't add TikTok music; the videos have their own audio.

## Part 3: After publishing (tell Khalid, don't do it now)
- Pin #01, #02, #03 on the IG grid once they're live (pinning can't be scheduled).
- Comments get a reply within 24 hours (plan rule).

## Report back (tables)
1. Instagram: # | type | date/time | status (scheduled / skipped-already-live / HOLD / error + exact message) | Planner screenshot OK?
2. TikTok: # | date/time | status | batch (1 now / 2 later + date)
3. Anything skipped or blocked, with the exact message.
```
