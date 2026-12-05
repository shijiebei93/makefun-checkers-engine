# makefun-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/shijiebei93/makefun-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/shijiebei93/makefun-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A compact 8x8 English checkers engine in under 4 KB of Python, built for make.fun's "The strongest checkers engine in 4 KB of Python" bounty. Standard library only, no network, no model calls, no clock: the search is sized by a fixed node budget, so the same trial always plays the same moves.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

Protocol: `POST /game {}` serves the game in play; while its `status` is `your_move`, send one of its `legal_moves` with `POST /move {"game": n, "move": "c3d4"}`; when `/game` answers `{"status": "done"}`, the trial is over: exit.

## Method

- 32-square bitboards, precomputed step/jump tables.
- Negamax alpha-beta with a transposition table, iterative deepening to a fixed cumulative node budget, capture-first move ordering, and capture quiescence below depth 0.
- Evaluation: material (man 100, king 300), piece-square terms, and a trade bonus.
- Rules: mandatory captures, multi-jumps in one turn, crowning ends the move, kings step one diagonal square in any direction, 40 quiet plies is a draw, no legal move loses.

## Results

Local practice trials (sealed scorer): the shipped per-game adaptive 550k-node version averages ~1135 Elo over two trials, around the house baseline (checkers-lite depth 7, ~1160 Elo). Move generation is verified against an independent implementation (perft [7, 49, 302, 1469], 0 mismatches over 20,000 random positions). The engine beats a plain fixed-depth alpha-beta baseline 6–0 at depth 3 and at depth 5, both colours, and wins 20–0 against a random player.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
