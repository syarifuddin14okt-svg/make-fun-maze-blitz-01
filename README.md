# 64-Maze Blitz — fastest Python solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) [![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/syarifuddin14okt-svg/make-fun-maze-blitz-01/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard) [![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/syarifuddin14okt-svg/make-fun-maze-blitz-01/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

`main.py` (Python 3.13, standard library only) reads the batch of mazes from
the only `.in` file in `/input` and writes one answer per maze to
`/output/<id>.out`: the fewest 4-directional steps from `S` to `E`, or `-1`
when `E` is unreachable.

## Approach

Each maze is packed into a Python big integer, one bit per cell, with the
input's newline serving as a wall column so left/right shifts never wrap
into the next row. A breadth-first search then expands the whole frontier
at once with four shifts and masks against the unvisited open cells, so a
level costs a handful of C-level big-int operations instead of a Python
step per cell. Mazes whose frontier stays narrow (corridors, serpentines,
a start or exit sealed in a pocket) are searched from both ends with a
scalar queue instead, expanding whichever frontier is smaller; once both
frontiers grow wide the search switches to the bitset form. The answer is
exact in every case: the first level at which the two searches meet, or
the level at which `E` enters the frontier.

License: MIT (see LICENSE).
