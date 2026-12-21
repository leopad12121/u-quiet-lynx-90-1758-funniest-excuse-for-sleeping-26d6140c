# Funniest Excuse for Sleeping Through Your Alarm

[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/leopad12121/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/leopad12121/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)

A small program that writes exactly one short line — the funniest excuse
for sleeping through your alarm — to `entry.txt`.

## Approach

Eight candidate one-liners were drafted in `CANDIDATES.md` and judged
against the brief: a single line someone could mutter half asleep, with
a believable detail that makes the lie funnier. The pick follows the
known one-liner winning shape — first-person voice, a huge specific
number (312), a short twist (being your own alarm's manager), and a
named concrete detail (signing off on the snooze) — then was revised
once to tighten the setup and sharpen the bureaucratic detail.

Final line:

> It went off all 312 times, but in the dream I was its manager and signed off on the snooze.

`main.py` writes that line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR`
(falling back to `/output`), reads it back, and asserts an exact match
with no newline and a length between 1 and 140 characters.

## Run it

```bash
python3 main.py
```

Or with an explicit output directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/sleep-alarm-out python3 main.py
```
