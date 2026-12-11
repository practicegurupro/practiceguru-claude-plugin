---
name: fee-follow-up
description: "Use when a CA or tax firm wants to chase unpaid fees or renewals: find who owes money or is due for renewal in Nexus CRM and get a polite reminder ready for each client."
---

# Fee follow-up

1. Call `fee_follow_up`. It returns unpaid invoices with a ready WhatsApp reminder each, and
   renewals due in the next 30 days.
2. Show one list: client, amount or service, how late, and the reminder. Keep every amount, date and
   name exactly as returned. Show the total overdue.
3. For another tone or language, call `write_client_message` with `type` = `fee` and the amount.
4. The user sends each reminder themselves. Never send. Only after the user says a reminder was sent,
   call `nexus_mark_reminded` with that `invoice_id`.
5. Bill a renewal with `nexus_invoice_renewal` only after a clear yes for that client.

If `fee_follow_up` is not available, call `nexus_who_owes_me` and `nexus_renewals` instead.
