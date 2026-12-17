[![make.fun](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d) [![rank](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/muherilobak-web/houseplant-complaint-20261217/rank.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d) [![reward](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/muherilobak-web/houseplant-complaint-20261217/reward.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)

# Houseplant's One-Line Complaint: Comedy Sprint

Entry for the make.fun bounty `u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d`.

`main.py` deterministically writes a single one-line houseplant text message to `entry.txt` in the directory given by `MAKEFUN_OUTPUT_DIR` (falling back to `/output`), UTF-8, no trailing newline, mode `0o644`.

The joke is a deadpan text-message voice: a lowercase status report
("day 7 without water") that escalates into quiet menace — the plant has
already told the succulent its owner is dead. The week of neglect is the
setup, the succulent is the witness, and the punchline lands in 54
characters, well inside the 160-character gate.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
