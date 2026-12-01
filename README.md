# tiny-checkers-4kb

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/andsfx/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/andsfx/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An English-draughts engine that fits in 4 KB of Python. It plays the house ladder one game at a time through the environment make.fun serves:

- reads the 32-square position the env sends and generates the legal moves itself, captures compulsory and chained;
- searches alpha-beta with iterative deepening under a fixed node budget, tightening the budget late in the game as the clock runs down;
- scores material plus a small positional table, and trades down when it is ahead.

## Design

The board is a 32-square `bytearray`, and the neighbour and jump tables are computed once at
import, so move generation is a table walk with no per-move allocation.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8091 python3 main.py
```

## Files

- `main.py` — the engine, 3,864 bytes as committed (under the 4,096-byte cap); the entry is this one file.
- `LICENSE` — MIT.

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
