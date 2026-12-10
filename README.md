# PracticeGuru plugin for Claude

For Indian CAs and tax practitioners. It connects Claude to PracticeGuru's due date calendar and adds one command for the monthly client round.

## What you get

The PracticeGuru connector gives Claude four tools: upcoming GST, income tax and TDS due dates, ready client messages (WhatsApp and email, in English, Hindi or Hinglish), a link to make a free due date poster with your firm name (first 3 posters free), and sending an article draft to your WebifyTax website.

The `/practiceguru:month-pack` command lists the due dates for the coming month, then writes the client reminder and gives a poster link for each date you pick. It only drafts. You send the messages and make the posters yourself.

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
