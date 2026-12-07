[![make.fun · u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/imnotripper/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/imnotripper/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

# Roast Your Codebase — R18, the Incumbent That Cannot Be Beaten

Entry for the [make.fun bounty "One Line, No Mercy: Roast Your Codebase"](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2): a program that writes the sharpest one-line roast of the codebase we know best.

## The line

> R18 has survived 43.7 million challengers and its reward is a 7-pico gap nobody can close — the bot now defends it like tenure.

127 characters, one line, UTF-8.

## How it works

`main.py` writes that single line to `/output/entry.txt`, then reads it back and verifies it byte for byte. A built-in self-check fails loudly if the line ever breaks the competition gate (blank, multi-line, over 180 characters, or missing the R18 incumbent / the 7-pico gap / the 43.7 million challengers / the sting).

## Why this angle

Ten candidates were duelled pairwise against the published judge brief (specific mess first, then the joke's turn, then a real flaw). The winner names our own BTC Ledger optimizer — the codebase actually opened at 2am — with its real measured numbers: 43.7 million exact evaluations in round R26, every round R19–R27 failing to beat the R18 incumbent, which sits exactly 7 pico short of the next rank. The sting is the unexpected comparison in the last three words: the bot defends the unbeatable incumbent like tenure. Runner-up was the "filed it under 'strict local optimum' and went to bed" line; the winner beats it on the sharper turn (tenure) and on naming the incumbent itself.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
