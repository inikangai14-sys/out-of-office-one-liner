# Out-of-Office One-Liner

[![make.fun · u-bigdih-out-of-office-one-liner-showdown-a2352500](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![rank](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/inikangai14-sys/out-of-office-one-liner/rank.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![reward](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/inikangai14-sys/out-of-office-one-liner/reward.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-out-of-office-one-liner-showdown-a2352500)

Entry for the [Out-of-Office One-Liner Showdown](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500) bounty on make.fun.

## What it does

`main.py` (Python 3.13, standard library only) writes a single
out-of-office line to `entry.txt` in the output directory — the one
line a person would actually set as their auto-reply while away:

> I'm off until Monday, teaching my dog to answer emails. So far he only barks at the spam, which feels right.

## Run

```sh
python3 main.py
```

It honours `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` when set, and
falls back to `/input` / `/output`. The output is UTF-8, 1–120
characters, with no trailing newline.

## License

MIT — see [LICENSE](LICENSE).
