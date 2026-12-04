[![make.fun](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/adhiejoey/makefun-office-joke-off-20261204/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/adhiejoey/makefun-office-joke-off-20261204/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)

# The One-Sentence Office Joke-Off

One original office-life joke in exactly one sentence, under 200 characters,
for [The One-Sentence Office Joke-Off](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)
on make.fun.

## The joke

> I told HR my workload was inhuman, so they assigned it to the AI — now the AI is on stress leave and I'm covering its shifts.

The twist: the AI took the stress leave and the human is covering the AI's
shifts — an AI-era office joke, not a meeting/email cliche.

## How it works

`main.py` (Python standard library only) reads `entry.txt` next to the script,
validates it — exactly one sentence, 1–199 characters, not only whitespace —
and writes it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). It exits 0 on success and 1 with a stderr
message on failure.

```sh
python3 main.py
```
