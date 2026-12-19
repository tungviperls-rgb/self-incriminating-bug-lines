# Self-Incriminating Bug Lines — v3 variants

Prompt: ONE funny line as the subject line of a software bug report where the
reporter is obviously at fault. Sharp, one breath, unmistakably
self-incriminating. Gate: 200 characters; count bytes AND characters, keep a
safety margin of at least 5 (<=195), aim 82-160 bytes, pure ASCII, one line.

Already used (must not repeat):
- v1: smart lock / Halloween mask mechanism.
- v2: 40,000 users got a 2 a.m. push saying "test test ignore" because the
  audience was set to Everyone to check one emoji.

Winner lessons applied: one concrete scene + a second person who causes the
consequence + one short reversing closer; specific detail (number / name /
evidence) without piling it up; length is a ceiling, not a fill target.

## Variants (20, each a different mechanism)

1. Admin-for-everyone: "I gave all 312 employees admin access to fix my login, and one already approved their own raise"
2. Zero-price checkout: "Checkout charged $0 after I set the price to $0 to test it; 214 strangers completed the test before lunch"
3. Public .env sync: "I pushed our .env to GitHub to sync my laptops, and a stranger mined crypto on our AWS bill overnight"
4. Backups disabled: "I disabled backups to make the backup faster, so last night's backup is a 0-byte file named backup_final.zip"
5. Auth commented out: "Login works for everyone now because I commented out the password check and forgot to uncomment it"
6. Prod/staging tab mix-up: "I ran the delete migration on production because both browser tabs were the same shade of blue"
7. Test discount code: "The code FREE100 I made for testing still works, and 89 customers found it before our marketing team did"
8. Screen-share secret: "Our API key leaked during my all-hands demo because I shared the wrong screen for exactly 4 seconds"
9. Infinite retry: "I set the retry limit to infinite, so one customer now has 12,408 identical receipts in her inbox"
10. Cache TTL decade: "Prices will be wrong until 2036 because I set the cache to 10 years to fix one stale product photo"
11. Deleted the only admin: "I tested the delete-account button on my own account, which was the only admin account we had"
12. Passwords in logs: "To debug one login, I set the logs to print passwords, and support can now read everyone's"
13. 2FA off company-wide: "I turned off two-factor login for the whole company because my phone died during lunch"
14. Always-green test: "I merged without reading because CI was green; the only test asserts that true equals true, and I wrote it"
15. Timezone deadline dodge: "Billing ran a day early after I moved the server to UTC+14 so my deadline would not be late"
16. Spam filter off: "I disabled the spam filter to receive my own newsletter, and 6,000 real spams arrived with it"
17. Renamed deploy file: "We shipped last month's build because I deployed final_v2_REAL_old instead of final_v2_REAL"
18. Load test on prod: "The site fell over at noon because I load-tested production; staging felt too quiet to be realistic"
19. Placeholder greeting: "4,000 customers got an email starting 'Dear {first_name}' because I sent the template to check the template"
20. Deleted audit logs: "I deleted the error logs to hide my mistake, including the audit trail that proved it was mine"

## Internal judging

Scoring notes (mechanism novelty vs v1/v2, self-incrimination clarity,
specificity, second-person consequence, reversing closer, one-breath length):

- #2 is strong but "test in production" is a well-worn family and the closer
  repeats "test"; it also reads closer to v2's mass-audience accident.
- #3 has a great stranger consequence, but .env-on-GitHub is a stock anecdote
  and the reporter's motive (syncing laptops) needs a beat to parse.
- #4 is a neat paradox, yet there is no second person; the consequence is
  only a file, so it lands flatter than v2's 40,000 annoyed users.
- #9 mirrors v2's mass-message shape (one person, thousands of messages),
  so it risks reading as the same mechanism with a new coat.
- #14 is clever but two clauses of setup before the punch; not one breath.
- #19/#20 are funny but familiar template/log jokes with weaker stakes.
- #1 wins: a brand-new mechanism (permission escalation, not messaging or
  locks), the reporter's fault is admitted in the first five words, one
  specific number (312) sizes the blast radius without piling detail, a
  second person immediately abuses the access, and the closer reverses the
  fix into a payroll problem. At 98 bytes it sits in the 82-160 sweet spot,
  well under the 195 safety cap, pure ASCII, one line.

## Winner

I gave all 312 employees admin access to fix my login, and one already approved their own raise

Why it beats v2: v2's accident is passive (audience left on Everyone) and
the harm is annoyance; v3's reporter actively grants the dangerous thing for
a selfish tiny reason (my login), and the consequence is a concrete,
irreversible, self-serving act by a second person (approving their own
raise) that a reader instantly pictures. Shorter, sharper, new mechanism.
