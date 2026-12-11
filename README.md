# A Time You'd Remember

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/ST221/a-time-youd-remember/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/ST221/a-time-youd-remember/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

One honest update popup, shown the moment real work begins:

> Restart required. We waited until you finally started working. Your 40 unsaved tabs will be restored afterward (we have never once done this). [Restart now] [Restart in 5 minutes]

It confesses its timing, confesses its broken promise, and then offers the only choice it ever offers: restart now, or restart a little later.

## Run

```
MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```

`main.py` checks that the popup is one line of at most 199 characters and writes it to `entry.txt`. It uses only the standard library.
