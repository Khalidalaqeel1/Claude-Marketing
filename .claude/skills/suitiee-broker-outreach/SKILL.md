---
name: suitiee-broker-outreach
description: Run Suitiee's cold-email outreach to Saudi real-estate brokers (Dealapp leads) from business@clean-basket.com. Covers sourcing new leads, sending batches of 200 "شقة مفروشة فاضية؟" emails, follow-ups to non-repliers, replacing bounced emails with new leads, asking interested replies for their phone number, and the daily Arabic report. Use whenever the user says "cont", "another 200", "do follow up", "send batch", or asks about broker outreach, replies, bounces or phone numbers.
---

# Suitiee broker outreach (Dealapp → Gmail)

Sender: **business@clean-basket.com** (Gmail MCP). Always reply to the user **in Arabic**.

Signature (used in every email):
```
مع التحية،
خالد العقيل
المؤسس والرئيس التنفيذي، سويتي
suitiee.com
```
Calendly link: `https://calendly.com/business-clean-basket/30min`

## Standing rules (never break)

- One email per organization. Never email the same address twice. Always check `in:sent {to:a to:b ...}` (≈30 addresses per query) before sending a batch.
- Exclude: hotels, hotel chains, booking platforms, banks/finance, valuation firms, government, large developers (تطوير/مطور), holdings (قابضة), compounds, contractors (مقاولات), investment firms (استثمار), universities (.edu), competitors.
- Skip bad/typo addresses (gmali, gmaul, gmaail, htmail, hormail, icluod, .con, temp-mail domains like zozaco/kslaka, generic placeholders such as brb@hotmail.com).
- **Bounce rule:** for every email that bounces, send one replacement email to a brand-new lead. Add bounced addresses to the exclude list.
- **Interested replies ("مهتم") without a phone number:** reply in the same thread asking for their mobile (template below). Replies that already include a number → record it, no reply needed.
- Do not share collected phone numbers with anyone (e.g. a team member) unless the user explicitly says so in the current conversation.
- Never ask for passwords. No WhatsApp sending (no tool). Do not post to Slack. Apollo credits need explicit user confirmation.
- The daily scheduled trigger "متابعة ردود حملة المكاتب العقارية" must NOT send emails; it only creates calendar events for agreed times (no duplicates; Calendly creates its own) and reports.
- If a classifier/safety block happens, stop and ask the user.
- Send in rounds of ~12 parallel `send_message` calls; log after each round so a crash doesn't cause duplicates.

## Which mode? (decide first)

| User says | Do |
|---|---|
| "cont", "another 200", "send batch", "do follow up" | **Mode A – Send run**: sections 1→5 below, in this order: replies → bounces+replacements → 200 new → 200 follow-ups → report. |
| Daily scheduled trigger fires, or "check replies", "any news?" | **Mode B – Daily check** (section 8): read-only except calendar events. Sends nothing. |
| "report", "md" | Section 7 report; write an `.md` file in the scratchpad and send it with SendUserFile. |

### Mode A step by step (what a full "cont" run looks like)
1. Read `progress.txt` (if it exists) to see where the last run stopped. If the work dir is empty, rebuild state (last section).
2. **Replies first** (section 4): answer every "مهتم" without a number with the phone-request template; record numbers.
3. **Bounces** (section 5): log them, then send the same number of replacement emails to brand-new leads.
4. **200 new emails**: run `select.py`; if fewer than ~220 candidates, crawl more (section 1). Take the top 200 after review, dedupe with `in:sent {to:…}`, send in rounds of 12, log every round.
5. **200 follow-ups** (section 3) to threads ≥2 days old with no reply.
6. Re-check bounces from today's sends (they arrive within minutes–hours) and send replacements.
7. Report in Arabic (section 7).

## Work directory

Use a scratch work dir (e.g. `$SCRATCH/outreach`). Files:
- `exclude_emails.txt` — every address ever emailed or bounced (lowercase, one per line). Rebuild from Gmail if missing (see "Rebuilding state").
- `exclude_domains.txt` — blocked company domains.
- `seen_ids.txt` — Dealapp profile IDs already crawled.
- `prof*.jsonl` — parsed Dealapp profiles.
- `sent_<batch>.txt`, `followup_<round>.tsv` (threadId \t email), `bounced.txt`, `leads_phones.txt` (name \t email \t phone \t note).
- `progress.txt` — append a line after every round (what was sent, indices). Read it first when resuming.

Run Python with `-I`. Scripts live in this skill's `scripts/` folder.

## 1. Source leads (Dealapp)

`scripts/crawl.sh <workdir> <queries.txt>` crawls list pages and profile pages:
- List page: `https://dealapp.sa/ar/tabs/marketplace/brokers?cityName=<url-encoded city>&falAgentType=<CITIZEN|OFFICE|ENTITY>&page=N`
- Profile: `https://dealapp.sa/en/profile/<24-hex id>?x=1` → parsed by `scripts/dprof.py` (JSON-LD `real-estate-agent-profile`).
- `queries.txt` lines: `<url-encoded city> <TYPE> <page> <unique-key>`. Generate with `scripts/make_queries.py`.
- Most CITIZEN pages for big cities (الرياض ~1000 pages, جدة ~540) are already exhausted; when the pool runs dry, try ENTITY/OFFICE pages beyond earlier ranges, or smaller cities. Pages that return no IDs mean the end of that city/type.

Then `scripts/select.py <workdir> > /dev/null` builds `cand.json`: filters (valid email, not excluded, not developer/bank/etc., one per non-free domain/org), scores furnished/rental brokers higher, and writes the greeting for each lead.

**Greeting rules** (implemented in select.py): strip punctuation; Latin-only names, names with digits, or generic words (وسيط/مسوق/مكتب) → `السلام عليكم،`; otherwise `السلام عليكم <up to 3 Arabic words>،` dropping trailing آل/ال/بن/ابن/أبو/ابو/بنت/عبد/أم/ام. For a company/office name use the plural "team" template (`السلام عليكم فريق <الجهة>،`).

Review the candidate list by eye before sending (drop odd names, typo domains, institutions).

## 2. New-email template

Subject: `شقة مفروشة فاضية؟` — htmlBody (replace `{GREET}`):
```html
<div dir="rtl" style="text-align:right;font-family:Arial,sans-serif;font-size:14px"><p>{GREET}</p><p>بحكم شغلك في العقار، أكيد يمرّ عليك ملاك عندهم شقق مفروشة فاضية ويدوّرون أحد يشغّلها لهم، وممكن عندك شقق أنت بعد.</p><p>في سويتي نشغّل الشقق المفروشة بالتأجير اليومي والقصير على Airbnb وBooking وجاذر إن، ونتولى كل شي: التسعير، والتواصل مع النزلاء، والتنظيف والتجهيز، وتقارير الدخل للمالك. ولدينا اليوم أكثر من 1,000 وحدة ضمن اتفاقيات موقّعة.</p><p>إذا عندك شقة مفروشة فاضية، نشغّلها لك مباشرة. وإذا رشّحت لنا مالك وتعاقد معنا، تحصل على عمولة مستمرة طول فترة تعاقده، وتبقى علاقتك معه كما هي (للوسطاء اللي عندهم رخصة فال سارية).</p><p>إذا يهمك، ردّ على هذا البريد بكلمة &quot;مهتم&quot; وأرسل لك التفاصيل، أو احجز مكالمة قصيرة من الرابط:<br><a href="https://calendly.com/business-clean-basket/30min">https://calendly.com/business-clean-basket/30min</a></p><p>مع التحية،<br>خالد العقيل<br>المؤسس والرئيس التنفيذي، سويتي<br><a href="http://suitiee.com">suitiee.com</a></p></div>
```
Team/office version: same text in plural — شغلكم / يمرّ عليكم / عندكم / أنتم / لكم / رشّحتوا / تحصلون / علاقتكم / يهمكم / ردّوا / احجزوا.

After a batch: append all sent addresses to `exclude_emails.txt`, write `sent_<batch>.txt`, update `progress.txt`.

## 3. Follow-up (to non-repliers, ≥2 days after first email)

Find candidates:
`in:sent subject:"شقة مفروشة فاضية" -subject:Re after:<unix> before:<unix>` with `THREAD_VIEW_METADATA_ONLY`, `pageSize` 50, paging with `pageToken`. Keep threads with `messageCount == 1` (only our message). Skip bounces, replies, and threads already in previous `followup_*.tsv` files. Then verify no reply in a separate thread with `{from:a from:b ...}` (≈24 per query) — must return empty.

Send with `send_message(to, subject="Re: شقة مفروشة فاضية؟", replyThreadId=<threadId>, htmlBody=…)`:
```html
<div dir="rtl" style="text-align:right;font-family:Arial,sans-serif;font-size:14px"><p>السلام عليكم،</p><p>أتابع معك رسالتي السابقة: إذا عندك شقة مفروشة فاضية، أو مالك عنده شقة ما تتأجر، نقدر في سويتي نشغّلها بالتأجير اليومي والقصير على Airbnb وBooking وجاذر إن ونتولى كل شي. وإذا رشّحت لنا مالك وتعاقد معنا، تحصل على عمولة مستمرة طول فترة تعاقده.</p><p>يكفي ترد على هذا البريد بكلمة &quot;مهتم&quot; مع رقم جوالك ونتواصل معك، أو تحجز مكالمة قصيرة من الرابط:<br><a href="https://calendly.com/business-clean-basket/30min">https://calendly.com/business-clean-basket/30min</a></p><p>مع التحية،<br>خالد العقيل<br>المؤسس والرئيس التنفيذي، سويتي<br><a href="http://suitiee.com">suitiee.com</a></p></div>
```
Team version: أتابع معكم / عندكم / رشّحتوا / تحصلون / تردون / مع رقم الجوال ونتواصل معكم / تحجزون. Use it when the original greeting was "فريق …" or the lead name is an office/company.

Only one follow-up per thread. Log each round to `followup_<round>.tsv`.

## 4. Replies

Search `is:unread subject:"شقة مفروشة فاضية" -from:mailer-daemon -from:me` and `in:inbox newer_than:1d`. Read each with `get_message` (MINIMAL; PLAIN_TEXT for long ones). Unread status doesn't mean unanswered — use `get_thread` to see whether we already replied.
- "مهتم" without number → reply in thread:
```html
<div dir="rtl" style="text-align:right;font-family:Arial,sans-serif;font-size:14px"><p>أهلاً {FIRST_NAME}، شكراً لاهتمامك.</p><p>ممكن تزودنا برقم جوالك عشان نتواصل معك ونشرح لك التفاصيل؟</p><p>مع التحية،<br>خالد العقيل<br>المؤسس والرئيس التنفيذي، سويتي<br><a href="http://suitiee.com">suitiee.com</a></p></div>
```
  (If they asked for *our* number, ask for theirs and include the Calendly link.)
- Number given → add to `leads_phones.txt` and report.
- Detailed questions (investment, pricing, specific buildings) → don't answer; list for the user.
- "لا شكرا" / not interested → note only.

## 5. Bounces

`from:mailer-daemon newer_than:<N>h "Failure"` (also `postmaster@` "Undeliverable"). Read each snippet to get the address. Add to `bounced.txt` + `exclude_emails.txt`, then send the same number of replacement new emails (rule above).

## 6. Calendly / calendar

Calendly "New Event" emails create calendar events automatically — just list them (name, time, phone from the event description) via `list_events` (params `startTime`/`endTime`; large output → read the saved file with jq). For a reply proposing a specific time, create "اجتماع سويتي × <الجهة>" (30 min, Asia/Riyadh, Meet link, invite them) after checking for duplicates.

## 7. Report to the user (Arabic)

Short sections: what was sent (new / follow-ups / replacements), new Calendly bookings, new phone numbers (table: name, number, note), replies needing the user's action, declines, bounced addresses, and still-pending decisions. Offer an `.md` copy if asked.

## 8. Daily check (Mode B — sends nothing)

Used by the scheduled trigger "متابعة ردود حملة المكاتب العقارية" and when the user asks for news. **Never send email or WhatsApp in this mode**, even for bounces or "مهتم" replies — list them and offer to do it.

1. Search (pageSize 50, `THREAD_VIEW_SUMMARY`):
   - `in:inbox newer_than:2d -from:business@clean-basket.com -from:mailer-daemon -from:calendly -from:airbnb.com -from:hatif.io`
   - `from:calendly newer_than:2d` (New Event / Canceled)
   - `{from:mailer-daemon from:postmaster} newer_than:2d`
2. For every outreach reply, `get_thread` (MINIMAL) and look at the **last** message: if it's ours, we already answered (just "waiting for number"); if it's theirs, classify (number / مهتم without number / question / decline / proposed time).
3. Calendly: read the email (PLAIN_TEXT) for name, time and phone; confirm the event exists with `list_events` (Calendly creates it). Don't duplicate.
4. A reply that proposes a **specific future** date/time → create "اجتماع سويتي × <الجهة>" (30 min, Asia/Riyadh, Meet, invite them) after checking the calendar. Vague ("عصر الأحد") or already past → don't create; list it for the user.
5. Bounces: get the address from each snippet. "Inbox full" (452 4.2.2) and "server did not accept" both count as bounces. "Delay" notices are not bounces yet. Append to `bounced.txt` + `exclude_emails.txt`; list them and offer replacements.
6. Append new numbers to `leads_phones.txt`.
7. Non-campaign mail on the same inbox (Clean Basket customer complaints, invoices) → one line each under "خارج الحملة".
8. Report (section 7). If nothing is new, one line: "ما فيه جديد اليوم."

## Lessons learned

- Gmail search previews show at most a few messages; the newest may be missing. Always `get_thread` before saying a reply is unanswered.
- Unix-timestamp `after:` sometimes returns nothing; use `newer_than:Nd` or `after:YYYY/MM/DD`.
- Large `list_events` output gets saved to a file — read it with `jq`.
- The user often answers replies manually from the phone ("زودني برقم جوالك"); check before replying so they don't get two messages.
- Keep a `progress.txt` line after every round; sessions can be cut off mid-batch.

## Rebuilding state in a new session

If the work dir is empty: page through `in:sent subject:"شقة مفروشة فاضية"` (METADATA_ONLY) to rebuild `exclude_emails.txt` from `toRecipients`, and rely on per-batch `in:sent {to:…}` checks as the final guard. Re-crawl Dealapp with `crawl.sh`.
