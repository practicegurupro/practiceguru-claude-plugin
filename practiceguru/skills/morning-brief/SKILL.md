---
name: morning-brief
description: "Use when a CA or tax firm asks what needs doing today, for a morning brief, or 'what's on my plate': due dates in the next 3 days, who owes fees, renewals, pending client documents, failed posts and new website enquiries in one view."
---

# Firm morning brief

1. Call `morning_brief`. It reads only what the firm has set up and skips the rest.
2. If the firm uses TaxPostman, also call `taxpostman_pending_documents` (no `due`) for the latest due date.
3. Show one short brief, most urgent first: due dates, then money (who owes, renewals), then clients
   still to send documents, then posts waiting or failed, then new enquiries. Keep every date,
   amount and name exactly as the tools gave them.
4. End with at most three suggested next steps (for example "draft payment reminders", "make a
   poster for the GSTR-3B due date"). Do nothing until the user picks one; then use the skill or
   tool for that step. This brief changes nothing by itself.
