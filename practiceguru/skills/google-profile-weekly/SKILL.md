---
name: google-profile-weekly
description: "Use when a CA or tax firm wants its weekly Google Business Profile routine: how the profile did, replies to new reviews, a fresh Google post and what to fix in the profile. Needs a Tax Local plan or trial."
---

# Google profile weekly

1. Call `taxlocal_stats` with `days` = 7, `taxlocal_reviews`, and `taxlocal_profile_score`.
   If a tool says the firm needs Tax Local, tell the user that once and stop.
2. Show a short report: views, calls, website clicks and direction requests vs last week; top search
   words; profile score with the top three fixes. Keep every number as returned.
3. For each review without a reply, call `taxlocal_review_reply_draft` (ask once for language and
   tone). Show the drafts; read 1-3 star reviews carefully before suggesting anything. The user
   pastes replies into Google themselves.
4. Offer one Google post for the week (a coming due date is a good topic). Write the caption, then
   call `taxlocal_google_post` without `confirm` to show what will happen. Call it again with
   `confirm` = true only after the user says yes.
