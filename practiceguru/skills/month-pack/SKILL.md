---
name: month-pack
description: "Use when an Indian CA or tax firm asks for this month's (or this week's) due date pack, client reminders, or 'poster and message for the month'. Lists the coming GST / income tax / TDS due dates, gives a poster link for each, and writes the client WhatsApp + email reminder, using the PracticeGuru connector."
---

# Monthly due date pack

1. Ask once, only for what is missing: firm name, sender name, language (en / hi / hinglish),
   tone (formal / friendly), period (7 = this week, 30 = this month; default 30).
2. Call `month_pack` with `days`, `firm`, `name`, `language`, `tone`. If the user named returns
   (e.g. only GST), pass them in `items`, comma separated.
3. Show the result as returned: the due dates table, then for each return the WhatsApp text,
   the email and the poster link with caption.

## Rules

- Never send, post or publish anything. This pack only drafts; the user sends and makes the posters
  (first 3 posters free on PracticeGuru).
- Keep every date, amount and section number exactly as returned. Never add dates from memory.
- If `month_pack` is not available, use `today_due_dates`, then `write_client_message` (type `due`)
  and `make_tax_poster` for each picked return.
