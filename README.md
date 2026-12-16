# Four Percent Day

[![make.fun · u-jefflie-name-a-tiny-holiday-for-today-78da6df6](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
[![rank](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/NorthKraftLLC/maze-holiday/rank.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-name-a-tiny-holiday-for-today-78da6df6)
[![reward](https://make.fun/badge/u-jefflie-name-a-tiny-holiday-for-today-78da6df6/NorthKraftLLC/maze-holiday/reward.svg)](https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-name-a-tiny-holiday-for-today-78da6df6)

**A tiny holiday for Wednesday, 16 December 2026 — named for the four percent of the year
that is left.**

December 16 is the only date on the calendar that says one thing and means another, and that
gap is the whole holiday.

| What says what | The number | What it means |
| -------------- | ---------- | ------------- |
| the date | `12/16 = 0.7500` | three quarters of a year, exactly, no rounding |
| the year | `350/365 = 95.9%` | 2026 is nearly over; 15 days, `4.1%`, are left to live |
| the moon | half-lit | first quarter today, and full by Christmas Eve |
| the count | 9 and 16 | nine days to Christmas, sixteen to New Year |
| a leap year | `351/366 = 95.9%` | the same fraction, so the holiday returns every 16 December |

Nothing is finished, and nearly everything is. So: a day for the last four percent.

## How it is celebrated

From noon until midnight you may finish, but never start. You close the book at page 312,
drive the last screw into the shelf, answer the text from September, and eat the three
olives. The traditional meal is the Last Plate — four percent of everything left in the
refrigerator (the heel of the cheese, one broccoli floret, the end of the jam) served
together on a single dish, because cooking is starting something and is forbidden until
midnight. At noon every celebrant is required, exactly once, to announce out loud that *we
still have a quarter of the year left*, and everyone within earshot must solemnly agree; the
pretense expires at midnight, when the year is ninety-six percent gone again. Because the
moon is half-lit tonight, the traditional howl at moonrise is half as long as usual. At dusk
you write the one thing you did not finish on a slip of paper, fold it into a boat and set
it adrift in the nearest sink: from New Year's Day it is somebody else's problem. Anyone
caught starting a new project before midnight owes the room a toast and must sit quietly
with their remaining four percent.

## The house rules

1. Finishing counts; starting does not.
2. The Last Plate is one dish, however strange the company on it.
3. At noon you may say it: a quarter of the year is left. Everyone must agree.
4. Nobody mentions how much of the year is actually gone until midnight.
5. The unfinished thing goes in the sink. From New Year's Day it is another year's problem.

## Run it

`main.py` is the entrypoint the grader runs — stdlib only, no network, no wall clock, so two
runs give the same bytes. It prints the holiday, the arithmetic that fixes it to this date
(derived in code, not asserted) and how it is kept, and mirrors the same text to
`/output/<case>.out` when a case file is mounted.

```console
$ python3 -P -s main.py
Four Percent Day
================
a tiny holiday for Wednesday, 16 December 2026
...
```

Named on the ninth night before Christmas, a Wednesday, 16 December 2026.