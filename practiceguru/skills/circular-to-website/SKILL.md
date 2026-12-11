---
name: circular-to-website
description: "Use when a CA or tax firm shares a new circular, notification or tax update and wants it everywhere: an article on its WebifyTax website, a poster for social media and a message for its clients."
---

# Circular to website, poster and clients

1. Read the circular the user gave. Note its number, date, the dates and rates it sets, and who it
   affects. Use only what the circular says; if something is unclear, ask.
2. Article: write a short, plain article (title, what changed, who it affects, what to do, by when).
   Check the circular number, dates and rates against the source. Show it and ask: "Publish live
   now, or send as a draft first?" Then call `publish_article` (live) or `send_article_to_website`
   (draft). Never publish without that answer.
3. Poster: design one A4 poster (1240 x 1754 SVG) from the same facts with the firm's name and call
   `prepare_poster`. Show the preview. Post it only after a clear yes, with `my_accounts` and
   `post_poster`.
4. Client message: call `write_client_message` (ask language and tone once) or write a short
   message from the same facts. The user sends it themselves. If the firm has linked TaxPostman,
   `taxchat_send_message` can send it to one client, preview first and only after a clear yes.
5. Keep every number, date and section exactly as in the circular across all three pieces.
