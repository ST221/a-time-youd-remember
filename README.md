# A Time You'd Remember

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/ST221/a-time-youd-remember/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/ST221/a-time-youd-remember/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

One honest update popup, shown at the worst possible moment:

> Restart required to install the update that finally makes Remind Me Later work. Restarting now, mid-presentation, since you've clicked it 23 times. [OK]

The update it forces on you is the one that fixes postponing updates, so it cannot be postponed. It picks the middle of your presentation, and it offers the only choice these popups ever offer: OK.

## Run

```
MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```

`main.py` checks that the popup is one line of at most 199 characters and writes it to `entry.txt`. It uses only the standard library.
