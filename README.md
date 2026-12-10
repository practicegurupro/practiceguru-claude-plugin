# PracticeGuru plugin for Claude

For Indian CAs and tax practitioners. It connects Claude to PracticeGuru's due date calendar and adds one command for the monthly client round.

## What you get

Without a sign-in, the PracticeGuru connector gives Claude three free tools: upcoming GST, income tax and TDS due dates, ready client messages (WhatsApp and email, in English, Hindi or Hinglish), and a link to make a free due date poster with your firm name (first 3 posters free).

If you sign in with your PracticeGuru account, Claude also gets tools that change things in your accounts: posting to your social media, publishing articles on your WebifyTax website, editing your Google Business Profile, adding leads and tasks in Nexus CRM, and sending WhatsApp messages to clients through TaxPostman if you connect it. The sign-in page lists each one before you allow it. Claude shows you a preview and acts only after you say yes. You can remove access at any time by disconnecting the connector in Claude.

It also adds five commands:

- `/practiceguru:weekly-due-dates` lists what is due this week.
- `/practiceguru:client-reminder` writes a WhatsApp message and email: a due date reminder, a documents list, a fee reminder or festival wishes.
- `/practiceguru:due-date-poster` gives the poster link and caption for a date this month.
- `/practiceguru:circular-to-clients` turns a circular you paste in into a short client message, with the numbers and dates taken from the circular.
- `/practiceguru:month-pack` does the monthly round in one go: the dates, then a reminder and poster for each date you pick.

The five commands only draft. They never send, post or publish anything.

No sign-up is needed for due dates, messages or posters.

## Install

In Claude Code:

```
/plugin marketplace add practicegurupro/practiceguru-claude-plugin
/plugin install practiceguru@practiceguru
```

Then ask: "Make this month's due date pack for my firm."

## Links

- See how it works: https://practiceguru.pro/free/ai-app/
- Full due date calendar: https://practiceguru.pro/duedateglobal.php
- Privacy: https://practiceguru.pro/privacypolicy.php
