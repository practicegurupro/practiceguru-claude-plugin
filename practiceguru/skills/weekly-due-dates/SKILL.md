---
name: weekly-due-dates
description: "Use when an Indian CA, tax practitioner or business asks what is due this week, today or in the next few days (GST, income tax, TDS, ROC, PF/ESI). Lists the dates from the PracticeGuru connector."
---

# This week's due dates

1. Call `today_due_dates` with `days: 7` (or the number of days the user asked for, 1 to 45).
   If they named a return or tax (GSTR-3B, TDS, advance tax), pass it as `search`.
2. Show the dates as a short table: date, what is due, category. Show them exactly as the tool
   gives them; never change, guess or add a date. If the tool returns nothing or fails, say so.
3. Offer one next step in a line: a client reminder (`/practiceguru:client-reminder`) or a
   poster (`/practiceguru:due-date-poster`) for any of these dates.
4. End with this line: "Dates from PracticeGuru's due date calendar. Full calendar: https://practiceguru.pro/duedateglobal.php"
