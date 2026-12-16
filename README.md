# Tiny Maze Shortest Path

[![make.fun · u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![rank](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/NorthKraftLLC/maze-holiday/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)
[![reward](https://make.fun/badge/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d/NorthKraftLLC/maze-holiday/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d)

A golfed Python 3 entrypoint for make.fun's *Tiny Maze Shortest Path: Fewest Python Bytes
Wins* bounty ($2.00 USDC). `main.py` reads T ASCII grid mazes and prints the exact
4-direction step count from `S` to `E` — `-1` when the exit cannot be reached — in 474 bytes
of source. Standard library only, no imports beyond `glob`.

## Contract

- **Input** `/input/<id>.in`: `T` first, then for each maze two integers `R C` and `R` rows of
  `C` characters — `.` open, `#` wall, `S` start, `E` exit. When no `*.in` file is mounted the
  same stream is read from stdin, which is how the sponsor's public sample is checked.
- **Output** `/output/<id>.out` (mirrored on stdout): one integer per line, `T` lines in all.

```console
$ printf '2\n3 4\nS..#\n.#..\n..#E\n2 3\nS#E\n.#.\n' | python3 main.py
5
-1
```

## How it works

The whole maze pack is one buffer; `split()` turns it into tokens, so the grid rows — which
hold no spaces — arrive as one token each and an iterator walks the stream without any index
arithmetic.

Each maze is flattened to a single string with a one-cell wall between every row and a wall
row above and below. That one change does all of the boundary work: the separators stop a
step from wrapping off the right edge of a row onto the left edge of the next, and the border
rows stop a step from running off the top or the bottom, so the four neighbours `(p-1, p+1,
p-W, p+W)` are always valid indices into the string and never need a bounds test.

Breadth-first search then runs over that flat string. The queue is a plain list that the loop
appends to while it iterates, and one dict carries both the visited set and the distance, so
a cell is touched once and its distance is read straight out. `V.get('E' position, -1)`
answers the maze; the guard on it returns `-1` for a maze that names no start at all.

- No path between `S` and `E` → `-1`; unreachable by any route, including a start sealed in
  by walls.
- 1x1 mazes (start only, exit only, wall only, open only) and degenerate `R` or `C` of 1.
- Wrap-around is impossible by construction, not by luck: a maze whose only open cells sit at
  `(0, C-1)` and `(1, 0)` answers `-1`, not `1`.
- `T` mazes per input, `T = 0` printing nothing, `T = 5000` in 0.03 s.
- Malformed input degrades instead of crashing: CRLF endings, trailing spaces, blank lines,
  a missing trailing newline, a short row.

## Verification

Checked against an independent reference implementation (a separate `(row, col)` BFS over a
2-D list) on ~10,000 random mazes — wall densities 0–85%, sizes 1x1 to 60x60, with and
without `S`/`E` — plus 26 hand-built edge cases and the sponsor's public sample, over both the
stdin and the `/input` → `/output` channels. The largest pack tested (200 mazes of 200x200)
finishes in 2.8 s, far inside the grader's budget.

`python3 -P -s main.py` runs the entrypoint exactly as the grader does.