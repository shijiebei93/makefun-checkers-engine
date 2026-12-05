# Tiny checkers engine

A compact 8x8 English checkers engine in under 4 KB of Python, built for
make.fun's "The strongest checkers engine in 4 KB of Python" bounty
(`tiny-checkers-01-run-20261201`). Standard library only, no network, no
model calls, no clock: the search is sized by a fixed node budget, so the
same trial always plays the same moves.

## Method

- 32-square bitboards, precomputed step/jump tables.
- Negamax alpha-beta with a transposition table, iterative deepening to a
  fixed cumulative node budget (15,000 nodes per move), capture-first move
  ordering, and capture quiescence below depth 0.
- Evaluation: material (man 100, king 300), piece-square terms (man
  advancement, centre, edge, back-rank guard; king centrality) and a trade
  bonus, mirroring the house eval's shape with a stronger king value.
- Rules: mandatory captures, multi-jumps in one turn, crowning ends the
  move, kings step one diagonal square in any direction, 40 quiet plies
  is a draw, no legal move loses.

## Run

`main.py` plays a whole trial through the env:

```sh
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

Protocol: `POST /game {}` serves the game in play; while its `status`
is `your_move`, send one of its `legal_moves` with
`POST /move {"game": n, "move": "c3d4"}`; when `/game` answers
`{"status": "done"}`, the trial is over: exit.

## Grade it locally

From inside the competition kit:

```sh
node cli/makefun.mjs grade-local --kit . --bot <repo> --driver process
```

## Results

Local practice trials (sealed scorer, `grade-local` equivalent run by hand
— no Docker / no python3.13 on this machine, so the env server + engine +
scorer were run directly):

| version | trial | W–D–L | Elo | engine CPU | time losses |
|---|---|---|---|---|---|
| fixed 15k nodes/move | trial-0 | 8–9–7 | 1105 | ~140 s | 0 |
| fixed 30k nodes/move | trial-0 | 6–9–9 | 1166 | ~340 s | 4 (trial clock) |
| trial-level tiers | trial-0 | 2–16–6 | 1086 | 150 s | 0 |
| per-game adaptive 550k (shipped) | trial-0 | 5–14–5 | 1164 | 185 s | 0 |
| per-game adaptive 550k (shipped) | trial-1 | 6–11–7 | 1105 | 181 s | 0 |
| per-game adaptive 650k | trial-0 | 3–16–5 | 1089 | 222 s | 0 |

Two-trial mean for the shipped version: ~1135 Elo. The 650k cap was tried
and reverted — it scored lower on trial-0 (1089 vs 1164), so the 550k cap
stayed.

The shipped version sizes each move by nodes already spent in the game
(`min(30000, max(3000, (550000 - spent) // 20))`), so early moves search
deep while the 15 s/game and 360 s/trial clocks stay safe. Strength is
around the house baseline (checkers-lite depth 7, ~1160 Elo) — a mid-table
entry, not a favourite.

Move generation is verified against an independent implementation
(perft [7, 49, 302, 1469] from the start position, 0 mismatches over
20,000 random positions). The engine beats a plain fixed-depth alpha-beta
baseline 6–0 at depth 3 and at depth 5, both colours, and wins 20–0
against a random player.
