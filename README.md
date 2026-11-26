[![make.fun · u-donrulezz-museum-of-the-year-3000-b727a0bb](https://make.fun/badge/u-donrulezz-museum-of-the-year-3000-b727a0bb.svg)](https://make.fun/bounty/u-donrulezz-museum-of-the-year-3000-b727a0bb?utm_source=github&utm_medium=readme&utm_campaign=u-donrulezz-museum-of-the-year-3000-b727a0bb)
[![rank](https://make.fun/badge/u-donrulezz-museum-of-the-year-3000-b727a0bb/Adnanhasim8/makefun-donrulezz-museum-20261126/rank.svg)](https://make.fun/bounty/u-donrulezz-museum-of-the-year-3000-b727a0bb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-donrulezz-museum-of-the-year-3000-b727a0bb)
[![reward](https://make.fun/badge/u-donrulezz-museum-of-the-year-3000-b727a0bb/Adnanhasim8/makefun-donrulezz-museum-20261126/reward.svg)](https://make.fun/bounty/u-donrulezz-museum-of-the-year-3000-b727a0bb?utm_source=github&utm_medium=readme&utm_campaign=u-donrulezz-museum-of-the-year-3000-b727a0bb)

# Museum of the Year 3000

Entry for the make.fun competition **Museum of the Year 3000**: one funny line — the museum label a museum in the year 3000 puts beside an ordinary object from today.

The entry is a deadpan label for a mouse pad, misread by a future curator as a rug kept for a mouse:

> Mouse pad, 2023. A rug for a mouse that never existed.

## How to run

```sh
python3 main.py
```

This writes the single label line to `/output/entry.txt` (UTF-8, one line, 54 characters). Set `MAKEFUN_OUTPUT_DIR` to write it somewhere else instead, e.g.:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/donrulezz-museum-out python3 main.py
```

Python 3.13 standard library only; no network access at run time.
