# Self-Incriminating Bug Lines v2 - internal variants

Gate: 200 characters (from v1). Target 82-140 bytes, margin >= 5.
All variants are plain ASCII, so byte count = character count.
Premise avoided: smart lock / Halloween mask (v1).

| # | Mechanism | Chars | Bytes | Line |
|---|-----------|-------|-------|------|
| 1 | Test blast to everyone | 104 | 104 | 40,000 users got my 2 a.m. 'test test ignore' push - I set audience to Everyone just to check one emoji. |
| 2 | Hardcoded personal ID | 100 | 100 | BUG: Search returns only my ex's profile - I hardcoded her user ID to test the block button in June. |
| 3 | Price lowered for own test | 104 | 104 | Invoices charge $0.01 because I lowered the price to test checkout with my own card, then went to lunch. |
| 4 | Muted the alerts | 92 | 92 | No alerts fired during the 3-hour outage: I muted PagerDuty for my nap and never unmuted it. |
| 5 | Tested destructive op on prod | 109 | 109 | Delete-all works perfectly on production - I tested it there to save time, and the backups were my test data. |
| 6 | Hardcoded own inbox | 100 | 100 | Password reset emails all come to me; I hardcoded my inbox while debugging and shipped it on Friday. |
| 7 | Deleted real copy | 99 | 99 | BUG: Pricing page says 'Lorem ipsum' - I deleted the real copy to win an argument about whitespace. |
| 8 | Past self via git blame | 86 | 86 | Git blame says the bug is from March, by me, in a commit titled 'quick fix, trust me'. |
| 9 | Works as coded wrong | 100 | 100 | The feature works exactly as coded: I typed >= instead of <=, so only billionaires get the discount. |
| 10 | Disabled validation | 95 | 95 | Every signup is auto-approved because I disabled email validation to pass my own demo in April. |
| 11 | Copied script, wrong number | 112 | 112 | BUG: The cron job deletes yesterday's orders nightly - I copied the cleanup script and changed one number wrong. |
| 12 | Placeholder image shipped | 104 | 104 | Users see my dog as their avatar since I swapped the default image to test uploads and forgot him there. |
| 13 | Personal data in template | 101 | 101 | Checkout emails every buyer my home address; I pasted it into the template as a placeholder in March. |
| 14 | Feature flag dragged to 100% | 107 | 107 | The site went down at 100% rollout because I dragged the feature flag slider to the end to see if it stuck. |
| 15 | Hardcoded timezone | 106 | 106 | BUG: Times are 7 hours off for everyone - I hardcoded my timezone and called it 'server time' in the docs. |
| 16 | Deleted the evidence/inbox | 99 | 99 | Support tickets vanished because I marked the whole inbox as spam while hunting for one newsletter. |
| 17 | Reversed backup direction | 103 | 103 | The backup overwrote production at midnight: I reversed source and target in the rsync command I wrote. |
| 18 | chmod 777 shortcut | 100 | 100 | Everyone is an admin now - I ran chmod 777 on the permissions table to fix one login before standup. |
| 19 | Mock data shipped | 98 | 98 | BUG: The app congratulates users on their pregnancy - I shipped the mock data from my design file. |
| 20 | Blind autocomplete accept | 98 | 98 | I accepted the autocomplete suggestion without reading it, so refunds now go to the company's CEO. |

## Winner: #1

> 40,000 users got my 2 a.m. 'test test ignore' push - I set audience to Everyone just to check one emoji.

104 characters / 104 bytes (gate 200, margin 96).

Why it wins: one concrete scene (a 2 a.m. push blast), two hard specifics
(40,000 users, 2 a.m.) plus quoted evidence ('test test ignore') that proves
the reporter sent it, and a short reversing closer - the whole disaster was
just to check one emoji. Reads like a real incident subject line, and the
self-incrimination is undeniable: the reporter chose "Everyone" himself.
Runners-up: #8 (git blame, punchiest but no victim/scale) and #3 ($0.01
invoices, strong but the lunch closer is softer than the emoji).
