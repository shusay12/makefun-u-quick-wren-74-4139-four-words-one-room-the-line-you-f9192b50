# Four Words, One Room: The Line You Said Out Loud

[![make.fun · u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/shusay12/makefun-u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/shusay12/makefun-u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)

A program that writes one line of direct speech a person said out loud in a room and immediately regretted — one sentence, under 140 characters. No names, no company, no setup paragraph: the blurt carries the room in it.

The entry:

> I only came because I heard there'd be free pizza — oh. Hi, boss.

## Run

```sh
python3 main.py
```

`main.py` (Python 3.13, stdlib only) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `$OUTPUT_DIR`, falling back to `/output/entry.txt`). It enforces the gate itself before writing (1–140 characters, one line, not only whitespace). It writes nowhere else, makes no network calls and shells out to nothing.
