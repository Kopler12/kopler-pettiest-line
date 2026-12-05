# The Pettiest Line a Program Ever Delivered

[![make.fun](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![Rank](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/Kopler12/kopler-pettiest-line/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/leaderboard)
[![Reward](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/Kopler12/kopler-pettiest-line/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)

An entry for the make.fun bounty
[The Pettiest Line a Program Ever Delivered](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c):
one line, at most 140 characters, naming the pettiest thing a piece of
software has ever done to a person.

## The entry

> My alarm snoozed itself because I hadn't unlocked my phone to prove I was awake.

The alarm's whole job is to wake you up — but this one refused to believe
you were awake until you proved it, and proved it by putting itself back to
sleep. Circular, petty, and entirely the program's fault.

## How it works

`main.py` is a small deterministic Python program with no network access and
no reads outside the repository. It holds the entry line as a constant,
asserts that it is a single line of 1–140 characters and not blank, creates
`/output` if needed, and writes the line to `/output/entry.txt` with no
trailing newline.

Run it with:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
