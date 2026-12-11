---
name: fee-follow-up
description: "Use when a CA or tax firm wants to chase unpaid fees or renewals: find who owes money or is due for renewal in Nexus CRM and get a polite reminder ready for each client."
---

# Fee follow-up

1. Call `nexus_who_owes_me` for unpaid invoices and `nexus_renewals` for services due in the next 30 days.
2. Show one list: client, amount or service, how late, and the ready WhatsApp reminder for each.
   Keep every amount, date and name exactly as returned. Show the total overdue.
3. If the user wants a different tone or language for a reminder, call `write_client_message` with
   `type` = `fee` and the amount, and show that text instead.
4. The user sends each reminder themselves. Never send. Only after the user says a reminder was sent,
   call `nexus_mark_reminded` with that `invoice_id`, so it rests for a few days.
5. For a renewal the user wants billed, use `nexus_invoice_renewal` only after a clear yes for that client.
