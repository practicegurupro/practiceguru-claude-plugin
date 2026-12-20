# Agentix by PracticeGuru: plugin for Claude

For Indian CAs and tax practitioners. It connects Claude to PracticeGuru's due date calendar and adds one command for the monthly client round.

## What you get

Without a sign-in, the PracticeGuru connector gives Claude three free tools: upcoming GST, income tax and TDS due dates, ready client messages (WhatsApp and email, in English, Hindi or Hinglish), and a link to make a free due date poster with your firm name (first 3 posters free).

If you sign in with your PracticeGuru account, Claude also gets tools that change things in your accounts: posting to your social media, publishing articles on your WebifyTax website, editing your Google Business Profile, adding leads and tasks in Nexus CRM, and sending WhatsApp messages to clients through TaxPostman if you connect it. The sign-in page lists each one before you allow it. Claude shows you a preview and acts only after you say yes. You can remove access at any time by disconnecting the connector in Claude.

It also adds nine commands. The first five need no sign-up:

- `/practiceguru:weekly-due-dates` lists what is due this week.
- `/practiceguru:client-reminder` writes a WhatsApp message and email: a due date reminder, a documents list, a fee reminder or festival wishes.
- `/practiceguru:due-date-poster` gives the poster link and caption for a date this month.
- `/practiceguru:circular-to-clients` turns a circular you paste in into a short client message, with the numbers and dates taken from the circular.
- `/practiceguru:month-pack` does the monthly round in one go: the dates, then a reminder and poster for each date you pick.

These four need you to sign in with PracticeGuru and use the products you already have:

- `/practiceguru:morning-brief` shows today's work in one place: due dates in the next 3 days, who owes fees, renewals, clients still to send documents, posts waiting or failed, and new website enquiries.
- `/practiceguru:fee-follow-up` lists unpaid fees and renewals from Nexus CRM with a reminder ready for each client. You send them; Claude notes in Nexus which ones went.
- `/practiceguru:google-profile-weekly` covers the weekly Google profile round with Tax Local: last week's numbers, reply drafts for new reviews, one Google post and the top fixes.
- `/practiceguru:circular-to-website` turns one circular into an article for your WebifyTax website, a poster and a client message.

The first five commands only draft. The last four show a preview and ask before they post, publish or bill anything.

No sign-up is needed for due dates, messages or posters.

## Links to our own products in answers

Answers from the three free tools end with links to PracticeGuru. The due dates answer links to our free due date calendar. The client message answer links to our free message writer and to TaxChat, our paid service for sending one WhatsApp message to all your clients. The poster answer links to our poster page, where the first 3 posters are free and more need a paid PracticeGuru plan. There are no ads and no links from other companies.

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
