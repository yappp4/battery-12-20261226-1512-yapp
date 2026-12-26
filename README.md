# Battery at 12 Percent: The Funniest One-Line Excuse

[![make.fun](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![rank](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/yappp4/battery-12-20261226-1512-yapp/rank.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![reward](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/yappp4/battery-12-20261226-1512-yapp/reward.svg)](https://make.fun/bounty/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)

A make.fun entry: a tiny Python program that writes one short excuse
from a phone battery dying at 12 percent to `entry.txt` in the output
directory (`MAKEFUN_OUTPUT_DIR`, default `/output`).

## The line

> You spent 88% on 47 open tabs; my last 12% is severance, and severance doesn't do overtime.

88 + 12 = 100: the arithmetic is the joke's spine, the 47 tabs name
where the charge went, and severance turns the last 12 percent from a
failure into a resignation the battery is entitled to.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

No dependencies; Python 3.13 standard library only. The output path is
resolved from the environment, never from the current directory, and
the written file is left world-readable for the grader.

## License

MIT — see `LICENSE`.
