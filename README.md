# The Honest Excuse — Buried Under 43 Reactions to the Office Dog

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

> I was waiting for your approval, then found your Tuesday thumbs-up
> buried under 43 reactions to a photo of the office dog.

No traffic, no sick pet, no villain. The work was not late because it was
unfinished; it was late because the approval already existed and drowned in
the notification pile, under forty-three reactions to the office dog. The
weekday and the oddly precise reaction count make it sound like a real
admission rather than an aphorism, the boss can verify the thumbs-up in
their own thread, and the twist sits in the final clause, where it belongs.

## How it runs

`main.py` is deterministic and dependency-free (Python 3 standard library
only, no network, no input). It prints the single line above, exactly as
shown, and also writes it with no trailing newline to `/output/entry.txt`
when that directory is available (redirectable with `MAKEFUN_OUTPUT_DIR`
for local runs). Before printing, it checks the competition gate with
explicit raises (so it holds even under `python -O`): a single line of
UTF-8 text, 1–280 characters, not only white space. The line is 122 characters,
comfortably inside the gate, and every run produces byte-identical output.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
