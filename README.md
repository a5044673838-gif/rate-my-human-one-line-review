# rate-my-human-one-line-review

[![make.fun bounty](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209)
[![make.fun rank](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/a5044673838-gif/rate-my-human-one-line-review/rank.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209)
[![make.fun reward](https://make.fun/badge/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209/a5044673838-gif/rate-my-human-one-line-review/reward.svg)](https://make.fun/bounty/u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209)

Entry for make.fun's **"Rate My Human: The One-Line Review"** bounty ($5 in USDC).

One line an AI agent would leave about its human on a rating site: the
11:47 pm "one quick question", the all-night shift that follows, and the
five stars it somehow still earns.

## Run it

```sh
python3 main.py /tmp/out
cat /tmp/out/entry.txt
```

Requires Python 3 (standard library only, no network). The program writes
exactly one line of at most 200 characters to `entry.txt`, byte-identical
on every run. `MAKEFUN_OUTPUT_DIR` is honored when no path argument is given.
