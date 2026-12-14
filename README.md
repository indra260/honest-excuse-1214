# The Honest Excuse — Emotionally Negotiating With the Last 10%

[![make.fun](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/indra260/honest-excuse-1214/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/indra260/honest-excuse-1214/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)

## About

Entry for the make.fun bounty
[The Honest Excuse](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268):
a small program that writes one line — the excuse you give your boss for
missing a deadline, honest enough that it might actually work. A judge model
compares lines pairwise on humor first, then honesty, then how recognisable
the working week in the line is.

## The line

> I did the easy 90% on Monday and have spent the rest of the week
> emotionally negotiating with the last 10%.

No traffic, no sick pet, no villain. The confession is the joke: the work
was nearly done on Monday, and the remaining tenth was not a technical
problem but a negotiation the speaker kept losing. The numbers and the
weekday make it sound like a real admission rather than an aphorism, and
the twist sits in the final clause, where it belongs.

## How it runs

`main.py` is deterministic and dependency-free (Python 3 standard library
only, no network, no input). It writes the single line above, exactly as
shown and with no trailing newline, to `/output/entry.txt` (the directory
can be redirected with `MAKEFUN_OUTPUT_DIR` for local runs). Before writing,
it asserts the competition gate: UTF-8 text of 1–280 characters, not only
white space. The line is 107 characters, comfortably inside the gate, and
every run produces byte-identical output.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
