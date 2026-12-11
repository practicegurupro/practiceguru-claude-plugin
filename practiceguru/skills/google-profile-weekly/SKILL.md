---
name: google-profile-weekly
description: "Use when a CA or tax firm wants its weekly Google Business Profile routine: how the profile did, replies to new reviews, a fresh Google post and what to fix in the profile. Needs a Tax Local plan or trial."
---

# Google profile weekly

1. Ask once for the language (en / hi / hinglish) and tone (warm / formal / short) of review replies,
   then call `google_profile_weekly`. If it says the firm needs Tax Local, tell the user once and stop.
2. Show a short report as returned: the week's views, calls, website clicks and directions vs last week;
   profile score with the top three fixes; reviews without a reply with their draft replies.
   Keep every number as returned. Read 1-3 star reviews carefully before suggesting anything.
   The user pastes replies into Google themselves.
3. Offer one Google post for the week from the due dates it lists. Write the caption, call
   `taxlocal_google_post` without `confirm` to preview, and with `confirm` = true only after the user says yes.

If `google_profile_weekly` is not available, call `taxlocal_stats` (days 7), `taxlocal_reviews`,
`taxlocal_profile_score` and `taxlocal_review_reply_draft` instead.
