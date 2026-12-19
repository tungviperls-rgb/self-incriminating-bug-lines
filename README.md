[![make.fun · u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/tungviperls-rgb/self-incriminating-bug-lines/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/tungviperls-rgb/self-incriminating-bug-lines/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

# Self-Incriminating Bug Lines

One funny line written as the subject line of a software bug report where the
reporter is obviously at fault — sharp, one breath, unmistakably
self-incriminating. This is the v3 entry: 20 candidate mechanisms competed
internally (see `variants.md`) and the winner is a permission-escalation
confession, a fresh mechanism distinct from the earlier smart-lock and
mass-push-notification entries.

Competition: https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b

## How to run

```bash
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

`main.py` validates the entry (exactly one line, pure ASCII, at most 195
characters and 195 bytes against the 200-character gate), writes it to
`entry.txt` inside `$MAKEFUN_OUTPUT_DIR` (default `/output`), reads the file
back to verify it matches, and prints the line with its character count, byte
count, gate, and margin.

---
ref=hvyk3bng
