# checkers-engine

[![competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ssjeje998-afk/checkers-engine/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ssjeje998-afk/checkers-engine/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python for the [tiny-checkers-01-run-20261201](https://make.fun/c/tiny-checkers-01-run-20261201) competition: 8x8 English draughts, OpenSpiel dialect.

`main.py` is the whole engine (stdlib only, deterministic, no model calls): negamax alpha-beta with a transposition table, capture-only quiescence, iterative deepening under a fixed 32,000-node budget per move, and an evaluation of material (man 100, king 300) plus advancement, centre and back-rank piece-square terms. It plays the env protocol (`POST /game`, `/move`) and never sizes a search from the clock, so a replay plays the same moves.

Verify locally with the kit: `node cli/makefun.mjs grade-local --kit . --bot <repo> --driver process`.

Design: alpha-beta + transposition table + capture quiescence + fixed node budget,
evaluated by material and piece-square terms.
